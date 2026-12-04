"""Exécution du banc : chaque appel est envoyé à cadence réelle à chaque fournisseur.

Pour chaque couple (appel, fournisseur), la session est enregistrée dans
``<sortie>/sessions/<fournisseur>/<id_appel>.json`` : énoncés détectés et événements reçus,
avec des instants relatifs au début de l'envoi. Le rapport est ensuite calculé à partir de ces
fichiers seuls (commande ``rapport``), ce qui le rend reproductible sans rappeler les API.
"""

from __future__ import annotations

import asyncio
import json
import logging
import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from bench.audio import AudioPrepare, decouper, detecter_enonces, preparer_audio
from bench.cadence import EnvoiCadence
from bench.config import ConfigBanc, Fournisseur
from bench.manifeste import LigneManifeste, lire_manifeste
from bench.reference import Reference, lire_reference
from providers.stt.base import AudioFormat, ConfigFournisseur, StreamingSTT
from providers.stt.registre import construire

journal = logging.getLogger("bench")

VERSION_SESSION = 1

_RE_JETON = re.compile(r"(?i)((?:token|key|cle|apikey|api_key)=)[^&\s'\"]+")


def masquer_jetons(message: str) -> str:
    """Masque un jeton passé en paramètre d'URL (WebSocket Gladia) si une erreur le cite."""
    return _RE_JETON.sub(r"\1***", message)


@dataclass(frozen=True)
class Appel:
    ligne: LigneManifeste
    reference: Reference
    audio: Path


def charger_corpus(dossier: Path) -> list[Appel]:
    """Lit et valide le manifeste et toutes les références ; s'arrête à la première erreur."""
    appels: list[Appel] = []
    for ligne in lire_manifeste(dossier / "manifest.csv"):
        reference = lire_reference(dossier / ligne["fichier_reference"])
        if reference.id_appel != ligne.id_appel:
            raise ValueError(
                f"manifest.csv:{ligne.numero} : id_appel {ligne.id_appel} différent de la "
                f"référence ({reference.id_appel})"
            )
        if str(reference.canal_appelant) != ligne["canal_appelant"]:
            raise ValueError(
                f"manifest.csv:{ligne.numero} : canal_appelant différent de la référence"
            )
        appels.append(Appel(ligne, reference, dossier / ligne["fichier_audio"]))
    return appels


async def executer_session(
    adaptateur: StreamingSTT,
    audio: AudioPrepare,
    config: ConfigBanc,
    *,
    acceleration: float = 1.0,
    horloge: Callable[[], float] = time.monotonic,
) -> dict[str, Any]:
    blocs = decouper(audio.pcm, audio.frequence_hz, config.duree_bloc_ms)
    enonces = detecter_enonces(
        blocs,
        config.duree_bloc_ms,
        config.seuil_dbfs,
        config.silence_min_ms,
        config.parole_min_ms,
    )
    envoi = EnvoiCadence(
        blocs, config.duree_bloc_ms / 1000, horloge=horloge, acceleration=acceleration
    )
    evenements: list[dict[str, Any]] = []
    statut, erreur = "ok", ""
    try:
        flux = adaptateur.transcrire(
            envoi, AudioFormat(sample_rate=audio.frequence_hz), config.langue
        )
        async for evenement in flux:
            evenements.append(
                {
                    "kind": evenement.kind,
                    "texte": evenement.texte,
                    "recu_a": evenement.recu_a,
                    "debut_s": evenement.debut_s,
                    "fin_s": evenement.fin_s,
                }
            )
    except Exception as exc:  # erreur d'un fournisseur : notée, le banc continue
        statut, erreur = "erreur", masquer_jetons(f"{type(exc).__name__}: {exc}")
        journal.warning("%s : %s", getattr(adaptateur, "nom", "?"), erreur)
    t0 = envoi.t0 if envoi.t0 is not None else horloge()
    for e in evenements:
        e["recu_s"] = round((e.pop("recu_a") - t0) * acceleration, 4)
    return {
        "version": VERSION_SESSION,
        "statut": statut,
        "erreur": erreur,
        "acceleration": acceleration,
        "duree_audio_s": round(audio.duree_s, 3),
        "frequence_hz": audio.frequence_hz,
        "frequence_source_hz": audio.frequence_source_hz,
        "nb_canaux_source": audio.nb_canaux_source,
        "reechantillonne": audio.reechantillonne,
        "blocs_envoyes": len(envoi.instants_envoi),
        "blocs_total": len(blocs),
        "enonces": [
            {
                "debut_audio_s": e.debut * config.duree_bloc_ms / 1000,
                "fin_audio_s": e.fin * config.duree_bloc_ms / 1000,
                "debut_envoi_s": _relatif(envoi, e.debut + 1, t0, acceleration),
                "fin_envoi_s": _relatif(envoi, e.fin, t0, acceleration),
            }
            for e in enonces
            if e.fin <= len(envoi.instants_envoi)
        ],
        "evenements": evenements,
    }


def _relatif(envoi: EnvoiCadence, indice_fin: int, t0: float, acceleration: float) -> float:
    return round((envoi.instant_audio(indice_fin) - t0) * acceleration, 4)


def construire_adaptateur(fournisseur: Fournisseur, config: ConfigBanc) -> StreamingSTT:
    options = dict(fournisseur.options)
    options.setdefault("delai_fin_s", config.attente_apres_audio_s)
    return construire(
        fournisseur.adaptateur,
        ConfigFournisseur(fournisseur.nom, fournisseur.modele, options),
        fournisseur.cle_env,
    )


async def executer_banc(
    corpus: Path,
    sortie: Path,
    config: ConfigBanc,
    fournisseurs: list[Fournisseur],
    *,
    acceleration: float = 1.0,
) -> list[Path]:
    """Lance chaque appel chez tous les fournisseurs en parallèle, appel après appel."""
    appels = charger_corpus(corpus)
    adaptateurs = {f.nom: construire_adaptateur(f, config) for f in fournisseurs}
    ecrits: list[Path] = []
    for appel in appels:
        audio = preparer_audio(appel.audio, appel.reference.canal_appelant, config.frequence_hz)
        journal.info("%s : %.1f s d'audio", appel.ligne.id_appel, audio.duree_s)
        resultats = await asyncio.gather(
            *(
                executer_session(a, audio, config, acceleration=acceleration)
                for a in adaptateurs.values()
            )
        )
        for (nom, adaptateur), resultat in zip(adaptateurs.items(), resultats, strict=True):
            resultat["fournisseur"] = nom
            resultat["modele"] = adaptateur.modele
            resultat["id_appel"] = appel.ligne.id_appel
            chemin = sortie / "sessions" / nom / f"{appel.ligne.id_appel}.json"
            chemin.parent.mkdir(parents=True, exist_ok=True)
            chemin.write_text(json.dumps(resultat, ensure_ascii=False, indent=1), "utf-8")
            ecrits.append(chemin)
    return ecrits
