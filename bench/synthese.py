"""Mini-corpus synthétique pour tester le banc : aucune voix réelle.

Le corpus est **généré à la volée** dans un dossier choisi (jamais dans le dépôt) :
``manifest.csv``, références ``ref/1`` fictives, fichiers WAV et un fichier témoin
``CORPUS_SYNTHETIQUE`` qui fait afficher dans le rapport que ce n'est pas une mesure.

Deux sources d'audio :

- ``signal`` (par défaut) : pour chaque tour, un signal harmonique modulé comme une syllabe
  (pas de parole) ; il sert à vérifier l'envoi, la détection des énoncés et les latences ;
- ``espeak`` : la voix de synthèse ``espeak-ng`` lit les tours de l'appelant (si l'outil est
  installé au poste) ; elle sert au test de fumée réel avec les clés.

L'audio est écrit en 16 kHz stéréo (appelant sur le canal 1, agent sur le canal 2) pour que
le banc exerce le choix du canal et le rééchantillonnage vers 8 kHz.
"""

from __future__ import annotations

import csv
import shutil
import subprocess
import tempfile
import wave
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from bench.audio import lire_wav, reechantillonner
from bench.manifeste import COLONNES
from bench.rapport import MARQUEUR_SYNTHETIQUE

FREQUENCE = 16000


@dataclass(frozen=True)
class AppelSynthetique:
    id_appel: str
    scenario: str
    metier: str
    adresse: str
    tours: tuple[tuple[str, str], ...]


APPELS = (
    AppelSynthetique(
        "C901",
        "S01",
        "plombier",
        "53 bis Rue de Fontenay 94300 Vincennes",
        (
            ("AGT", "Bonjour, je suis l'assistant virtuel de votre plombier."),
            ("APP", "Bonjour, j'ai une fuite sous mon {metier|évier}."),
            ("AGT", "Quelle est l'adresse?"),
            (
                "APP",
                "C'est au {adresse|53 bis rue de Fontenay} à {commune|Vincennes}, "
                "{cp|94 300|94300}.",
            ),
            ("AGT", "Votre nom?"),
            ("APP", "Madame {nom|Lefèvre}."),
        ),
    ),
    AppelSynthetique(
        "C902",
        "S21",
        "chauffagiste",
        "10 Rue de la Paix 75002 Paris",
        (
            ("AGT", "Bonjour, je suis l'assistant virtuel de votre chauffagiste."),
            ("APP", "Ma {metier|chaudière} affiche le code {metier|F28}."),
            ("AGT", "À quelle adresse?"),
            ("APP", "Au {adresse|10 rue de la Paix} à {commune|Paris}."),
            ("AGT", "Et votre numéro?"),
            ("APP", "Le {tel|06 39 98 41 27|0639984127}."),
        ),
    ),
)


def _texte_sans_balises(texte: str) -> str:
    import re

    return re.sub(r"\{[a-z]+\|([^|}]+)(?:\|[^}]*)?\}", r"\1", texte)


def _signal_tour(nb_mots: int, graine: int) -> np.ndarray:
    """Signal harmonique (100 à 250 Hz et harmoniques), enveloppe syllabique à 4 Hz."""
    rng = np.random.default_rng(graine)
    duree = 0.35 * max(nb_mots, 1)
    t = np.arange(int(duree * FREQUENCE)) / FREQUENCE
    f0 = 120 + 80 * rng.random()
    voix = sum(np.sin(2 * np.pi * f0 * k * t) / k for k in range(1, 6))
    enveloppe = 0.55 + 0.45 * np.sin(2 * np.pi * 4 * t) ** 2
    return np.asarray(0.25 * voix * enveloppe / 2.3, dtype=np.float64)


def _espeak(texte: str) -> np.ndarray:
    executable = shutil.which("espeak-ng") or shutil.which("espeak")
    if executable is None:
        raise RuntimeError("espeak-ng introuvable : installer l'outil ou utiliser --voix signal")
    with tempfile.TemporaryDirectory() as dossier:
        chemin = Path(dossier) / "tour.wav"
        subprocess.run(
            [executable, "-v", "fr", "-s", "150", "-w", str(chemin), texte],
            check=True,
            capture_output=True,
        )
        donnees, frequence = lire_wav(chemin)
    return reechantillonner(donnees[:, 0], frequence, FREQUENCE)


def _ecrire_wav(chemin: Path, canaux: list[np.ndarray]) -> None:
    longueur = max(len(c) for c in canaux)
    stereo = np.zeros((longueur, len(canaux)))
    for i, canal in enumerate(canaux):
        stereo[: len(canal), i] = canal
    pcm = np.clip(np.round(stereo * 32767), -32768, 32767).astype("<i2")
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(len(canaux))
        w.setsampwidth(2)
        w.setframerate(FREQUENCE)
        w.writeframes(pcm.tobytes())


def generer_corpus(dossier: Path, voix: str = "signal") -> list[str]:
    dossier.mkdir(parents=True, exist_ok=True)
    (dossier / MARQUEUR_SYNTHETIQUE).write_text(
        "Corpus synthétique généré par bench/synthese.py : aucune voix réelle.\n"
        "Les résultats obtenus sur ce corpus ne mesurent pas la qualité d'un fournisseur.\n",
        encoding="utf-8",
    )
    lignes_manifeste: list[dict[str, str]] = []
    for numero, appel in enumerate(APPELS):
        silence = np.zeros(int(0.8 * FREQUENCE))
        appelant: list[np.ndarray] = [np.zeros(int(0.5 * FREQUENCE))]
        agent: list[np.ndarray] = [np.zeros(int(0.5 * FREQUENCE))]
        for rang, (locuteur, texte) in enumerate(appel.tours):
            clair = _texte_sans_balises(texte)
            if voix == "espeak" and locuteur == "APP":
                segment = _espeak(clair)
            else:
                segment = _signal_tour(len(clair.split()), 1000 * numero + rang)
            vide = np.zeros(len(segment))
            appelant.append(segment if locuteur == "APP" else vide)
            agent.append(segment if locuteur == "AGT" else vide)
            appelant.append(silence)
            agent.append(silence)
        canal_app, canal_agt = np.concatenate(appelant), np.concatenate(agent)
        _ecrire_wav(dossier / f"{appel.id_appel}.wav", [canal_app, canal_agt])
        entete = [
            "#format: ref/1",
            f"#id_appel: {appel.id_appel}",
            f"#scenario: {appel.scenario}",
            f"#metier: {appel.metier}",
            "#intention: 2",
            "#urgence_attendue: aucune",
            "#urgence_observee: aucune",
            "#piege: non",
            f"#adresse_attendue: {appel.adresse}",
            "#canal_appelant: 1",
            "#annotateur: A1",
            "#date_annotation: 2026-12-04",
            f"#remarques: appel synthétique ({voix}), aucune voix réelle",
        ]
        corps = [f"{locuteur}: {texte}" for locuteur, texte in appel.tours]
        (dossier / f"{appel.id_appel}.ref.txt").write_text(
            "\n".join([*entete, "", *corps]) + "\n", encoding="utf-8"
        )
        lignes_manifeste.append(
            {
                "id_appel": appel.id_appel,
                "fichier_audio": f"{appel.id_appel}.wav",
                "fichier_reference": f"{appel.id_appel}.ref.txt",
                "scenario": appel.scenario,
                "metier": appel.metier,
                "intention": "2",
                "urgence_attendue": "aucune",
                "piege": "non",
                "conditions": "calme",
                "duree_s": f"{len(canal_app) / FREQUENCE:.1f}",
                "mode": "dialogue",
                "nb_canaux": "2",
                "canal_appelant": "1",
                "frequence_hz": str(FREQUENCE),
                "operateur_appelant": "autre",
                "terminal": "autre",
                "locuteur": "L00",
                "accent": "synthese",
                "tranche_age": "18-29",
                "consentement": "sans-objet",
                "date_enregistrement": "2026-12-04",
                "statut_annotation": "relue",
                "notes": f"synthetique {voix}",
            }
        )
    with (dossier / "manifest.csv").open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(COLONNES), lineterminator="\n")
        ecrivain.writeheader()
        ecrivain.writerows(lignes_manifeste)
    return [a.id_appel for a in APPELS]
