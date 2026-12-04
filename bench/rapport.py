"""Calcul des métriques à partir des sessions enregistrées, et écriture des sorties.

Sorties (détail dans ``docs/resultats/banc-stt/FORMAT.md``) :

- ``appels.csv`` : une ligne par couple (fournisseur, appel) ;
- ``enonces.csv`` : une ligne par énoncé de l'appelant (latences) ;
- ``entites.csv`` : une ligne par entité balisée (erreurs par entité) ;
- ``rapport.md`` : rapport agrégé par fournisseur.
"""

from __future__ import annotations

import csv
import json
import math
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from bench.ban import Geocodeur
from bench.config import ConfigBanc
from bench.execution import Appel
from bench.metriques import ZERO, Comptes, aligner, centile, compter, erreurs_sur_plage
from bench.normalisation import normaliser, normaliser_etiquetes
from bench.reference import TYPES_ENTITE, ban_absente

TYPES_ADRESSE = ("adresse", "cp", "commune")
MARQUEUR_SYNTHETIQUE = "CORPUS_SYNTHETIQUE"


# --- Analyse d'une session --------------------------------------------------------------------


def texte_hypothese(evenements: Sequence[dict[str, Any]]) -> str:
    complets = [e["texte"] for e in evenements if e["kind"] == "complet"]
    if complets:
        return str(complets[-1])
    return " ".join(str(e["texte"]) for e in evenements if e["kind"] == "final")


def latences(
    enonces: Sequence[dict[str, Any]], evenements: Sequence[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Latences par énoncé, en millisecondes, mesurées côté client.

    - premier mot : du départ de la première trame de parole de l'énoncé jusqu'au premier
      événement avec du texte (partiel ou final) reçu dans la fenêtre de l'énoncé ;
    - finale : du départ de la dernière trame de parole jusqu'au dernier événement « final »
      reçu dans la fenêtre [fin de l'énoncé ; début de l'énoncé suivant[.
    La fenêtre d'un énoncé court de son début au début de l'énoncé suivant (ou sans limite
    pour le dernier). Sans événement dans la fenêtre, la latence est vide.
    """
    lignes: list[dict[str, Any]] = []
    avec_texte = [e for e in evenements if e["kind"] in ("partiel", "final") and e["texte"].strip()]
    for k, enonce in enumerate(enonces):
        debut, fin = enonce["debut_envoi_s"], enonce["fin_envoi_s"]
        limite = enonces[k + 1]["debut_envoi_s"] if k + 1 < len(enonces) else math.inf
        premiers = [e["recu_s"] for e in avec_texte if debut <= e["recu_s"] < limite]
        finals = [
            e["recu_s"] for e in avec_texte if e["kind"] == "final" and fin <= e["recu_s"] < limite
        ]
        lignes.append(
            {
                "enonce": k + 1,
                "debut_audio_s": enonce["debut_audio_s"],
                "fin_audio_s": enonce["fin_audio_s"],
                "latence_premier_mot_ms": round((min(premiers) - debut) * 1000)
                if premiers
                else None,
                "latence_finale_ms": round((max(finals) - fin) * 1000) if finals else None,
            }
        )
    return lignes


@dataclass
class AnalyseAppel:
    fournisseur: str
    id_appel: str
    statut: str
    erreur: str
    comptes: Comptes
    par_type: dict[str, Comptes]
    exactes: dict[str, tuple[int, int]]  # type -> (exactes, total)
    entites: list[dict[str, Any]]
    adresse_avant_ok: bool | None
    adresse_apres_ok: bool | None
    adresse_apres_ref_ok: bool | None
    requete_ban: str
    libelle_ban: str
    score_ban: float | None
    enonces: list[dict[str, Any]]
    duree_audio_s: float
    cout: float | None
    session: dict[str, Any] = field(repr=False, default_factory=dict)


def _apres_ban(
    requete: str, attendu: str, geocodeur: Geocodeur | None, score_min: float
) -> tuple[bool | None, str, float | None]:
    if geocodeur is None or attendu == "aucune" or ban_absente(attendu):
        return None, "", None
    if not requete.strip():
        return False, "", None
    resultat = geocodeur(requete)
    if resultat is None or resultat.score < score_min:
        return False, resultat.libelle if resultat else "", resultat.score if resultat else None
    return normaliser(resultat.libelle) == normaliser(attendu), resultat.libelle, resultat.score


def analyser_appel(
    appel: Appel,
    session: dict[str, Any],
    geocodeur: Geocodeur | None,
    prix_minute: float | None,
    score_min: float = 0.0,
) -> AnalyseAppel:
    reference = appel.reference
    mots_ref = normaliser_etiquetes((m.texte, m.entite) for m in reference.mots_appelant())
    ref = [m for m, _ in mots_ref]
    hyp = normaliser(texte_hypothese(session["evenements"])) if session["statut"] == "ok" else []
    ops = aligner(ref, hyp)
    comptes = compter(ops, len(ref))

    positions: dict[int, list[int]] = defaultdict(list)
    for i, (_, etiquette) in enumerate(mots_ref):
        if etiquette is not None:
            positions[etiquette].append(i)
    par_type: dict[str, Comptes] = {t: ZERO for t in TYPES_ENTITE}
    exactes: dict[str, tuple[int, int]] = {t: (0, 0) for t in TYPES_ENTITE}
    entites: list[dict[str, Any]] = []
    mots_hyp_type: dict[str, list[str]] = defaultdict(list)
    mots_ref_type: dict[str, list[str]] = defaultdict(list)
    for rang, entite in enumerate(reference.entites_appelant()):
        plage = positions.get(rang)
        if not plage:
            continue  # entité sans mot mesurable (hésitations seules)
        resultat = erreurs_sur_plage(ops, hyp, plage[0], plage[-1])
        par_type[entite.type] = par_type[entite.type] + resultat.comptes
        ok, total = exactes[entite.type]
        exactes[entite.type] = (ok + int(resultat.exacte), total + 1)
        mots_hyp_type[entite.type].extend(resultat.mots_hyp)
        mots_ref_type[entite.type].extend(ref[plage[0] : plage[-1] + 1])
        entites.append(
            {
                "rang": rang + 1,
                "type": entite.type,
                "reference": " ".join(ref[plage[0] : plage[-1] + 1]),
                "reconnu": " ".join(resultat.mots_hyp),
                "mots": resultat.comptes.n_ref,
                "erreurs": resultat.comptes.erreurs,
                "exacte": resultat.exacte,
            }
        )

    attendu = reference.entete["adresse_attendue"]
    avant: bool | None = None
    if exactes["adresse"][1] > 0:
        avant = all(exactes[t][0] == exactes[t][1] for t in TYPES_ADRESSE)
    requete = " ".join(w for t in TYPES_ADRESSE for w in mots_hyp_type[t])
    requete_ref = " ".join(w for t in TYPES_ADRESSE for w in mots_ref_type[t])
    apres, libelle, score = (None, "", None)
    apres_ref: bool | None = None
    if avant is not None:
        apres, libelle, score = _apres_ban(requete, attendu, geocodeur, score_min)
        apres_ref = _apres_ban(requete_ref, attendu, geocodeur, score_min)[0]

    duree = float(session["duree_audio_s"])
    return AnalyseAppel(
        fournisseur=session["fournisseur"],
        id_appel=session["id_appel"],
        statut=session["statut"],
        erreur=session["erreur"],
        comptes=comptes,
        par_type=par_type,
        exactes=exactes,
        entites=entites,
        adresse_avant_ok=avant,
        adresse_apres_ok=apres,
        adresse_apres_ref_ok=apres_ref,
        requete_ban=requete,
        libelle_ban=libelle,
        score_ban=score,
        enonces=latences(session["enonces"], session["evenements"]),
        duree_audio_s=duree,
        cout=None if prix_minute is None else duree / 60 * prix_minute,
        session=session,
    )


# --- Écriture des sorties ---------------------------------------------------------------------


def _pct(x: float | None) -> str:
    return "—" if x is None else f"{100 * x:.1f} %".replace(".", ",")


def _ms(x: float | None) -> str:
    return "—" if x is None else f"{x:.0f}"


def _taux_ko(valeurs: Iterable[bool | None]) -> tuple[float | None, int]:
    evaluees = [v for v in valeurs if v is not None]
    if not evaluees:
        return None, 0
    return sum(not v for v in evaluees) / len(evaluees), len(evaluees)


def _bool(v: bool | None) -> str:
    return "" if v is None else ("oui" if v else "non")


def ecrire_csv(chemin: Path, lignes: list[dict[str, Any]]) -> None:
    if not lignes:
        chemin.write_text("", encoding="utf-8")
        return
    with chemin.open("w", encoding="utf-8", newline="") as f:
        ecrivain = csv.DictWriter(f, fieldnames=list(lignes[0].keys()), lineterminator="\n")
        ecrivain.writeheader()
        ecrivain.writerows(lignes)


def lignes_appels(analyses: list[AnalyseAppel], appels: dict[str, Appel]) -> list[dict[str, Any]]:
    lignes = []
    for a in analyses:
        manifeste = appels[a.id_appel].ligne
        s = a.session
        ligne: dict[str, Any] = {
            "fournisseur": a.fournisseur,
            "modele": s.get("modele", ""),
            "id_appel": a.id_appel,
            "scenario": manifeste["scenario"],
            "metier": manifeste["metier"],
            "conditions": manifeste["conditions"],
            "statut": a.statut,
            "erreur": a.erreur,
            "duree_audio_s": a.duree_audio_s,
            "frequence_source_hz": s["frequence_source_hz"],
            "reechantillonne": _bool(s["reechantillonne"]),
            "mots_ref": a.comptes.n_ref,
            "substitutions": a.comptes.sub,
            "suppressions": a.comptes.sup,
            "insertions": a.comptes.ins,
            "wer": "" if a.comptes.wer is None else round(a.comptes.wer, 4),
        }
        for t in TYPES_ENTITE:
            ligne[f"{t}_mots"] = a.par_type[t].n_ref
            ligne[f"{t}_erreurs"] = a.par_type[t].erreurs
            ligne[f"{t}_entites_exactes"] = f"{a.exactes[t][0]}/{a.exactes[t][1]}"
        latences_pm = [e["latence_premier_mot_ms"] for e in a.enonces]
        latences_f = [e["latence_finale_ms"] for e in a.enonces]
        ligne.update(
            {
                "adresse_ok_avant_ban": _bool(a.adresse_avant_ok),
                "adresse_ok_apres_ban": _bool(a.adresse_apres_ok),
                "adresse_ok_apres_ban_reference": _bool(a.adresse_apres_ref_ok),
                "requete_ban": a.requete_ban,
                "libelle_ban": a.libelle_ban,
                "score_ban": "" if a.score_ban is None else round(a.score_ban, 4),
                "enonces": len(a.enonces),
                "latence_premier_mot_p50_ms": _ms(
                    centile([x for x in latences_pm if x is not None], 50)
                ).replace("—", ""),
                "latence_finale_p50_ms": _ms(
                    centile([x for x in latences_f if x is not None], 50)
                ).replace("—", ""),
                "cout": "" if a.cout is None else round(a.cout, 6),
                "hypothese": texte_hypothese(s["evenements"]),
            }
        )
        lignes.append(ligne)
    return lignes


def rapport_markdown(
    analyses: list[AnalyseAppel],
    config: ConfigBanc,
    corpus: Path,
    synthetique: bool,
) -> str:
    par_fournisseur: dict[str, list[AnalyseAppel]] = defaultdict(list)
    for a in analyses:
        par_fournisseur[a.fournisseur].append(a)
    accelerations = {a.session.get("acceleration", 1.0) for a in analyses}
    n_appels = len({a.id_appel for a in analyses})
    md: list[str] = ["# Banc d'essai STT : rapport comparatif", ""]
    if synthetique:
        md += [
            "> **Corpus synthétique : ce rapport n'est pas une mesure de qualité.** Il vérifie "
            "seulement que la chaîne fonctionne (lecture, envoi, réception, calculs).",
            "",
        ]
    if accelerations != {1.0}:
        md += [
            "> **Envoi accéléré (tests) : les latences de ce rapport ne sont pas des mesures.**",
            "",
        ]
    md += [
        f"- Corpus : `{corpus.name}`, {n_appels} appel(s).",
        "- Calculé à partir des sessions enregistrées (`sessions/`) : relancer `rapport` "
        "redonne le même fichier.",
        f"- Audio envoyé : PCM 16 bits mono à {config.frequence_hz} Hz, blocs de "
        f"{config.duree_bloc_ms} ms à cadence réelle. Langue : `{config.langue}`.",
        "- Normalisation, définitions et limites : `docs/resultats/banc-stt/FORMAT.md`.",
        "",
        "## Synthèse par fournisseur",
        "",
        "| Fournisseur | Modèle | Appels OK | WER global | Erreur d'adresse avant BAN "
        "| Erreur d'adresse après BAN | Plafond BAN (référence) | Premier mot p50 / p95 (ms) "
        "| Finale p50 / p95 (ms) | Coût | Coût par minute |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    detail_types: list[str] = []
    for nom, liste in par_fournisseur.items():
        ok = [a for a in liste if a.statut == "ok"]
        total = sum((a.comptes for a in ok), ZERO)
        avant, n_av = _taux_ko(a.adresse_avant_ok for a in ok)
        apres, n_ap = _taux_ko(a.adresse_apres_ok for a in ok)
        plafond, _ = _taux_ko(a.adresse_apres_ref_ok for a in ok)
        pm = [e["latence_premier_mot_ms"] for a in ok for e in a.enonces]
        fi = [e["latence_finale_ms"] for a in ok for e in a.enonces]
        pm_ok = [x for x in pm if x is not None]
        fi_ok = [x for x in fi if x is not None]
        duree = sum(a.duree_audio_s for a in liste)
        couts = [a.cout for a in liste if a.cout is not None]
        fournisseur = config.fournisseurs.get(nom)
        devise = fournisseur.devise if fournisseur else ""
        cout = f"{sum(couts):.4f} {devise}" if couts else "—"
        cout_min = (
            f"{fournisseur.prix_minute:.4f} {devise}"
            if fournisseur and fournisseur.prix_minute is not None
            else "—"
        )
        modele = liste[0].session.get("modele", "")
        md.append(
            f"| {nom} | `{modele}` | {len(ok)}/{len(liste)} | {_pct(total.wer)} "
            f"| {_pct(avant)} (n={n_av}) | {_pct(apres)} (n={n_ap}) | {_pct(plafond)} "
            f"| {_ms(centile(pm_ok, 50))} / {_ms(centile(pm_ok, 95))} "
            f"| {_ms(centile(fi_ok, 50))} / {_ms(centile(fi_ok, 95))} | {cout} | {cout_min} |"
        )
        sans_finale = len(fi) - len(fi_ok)
        detail_types += [
            f"### {nom}",
            "",
            f"- Audio envoyé : {duree / 60:.2f} min ; énoncés : {len(fi)}, dont {sans_finale} "
            "sans transcription finale dans leur fenêtre.",
            f"- Mots de référence : {total.n_ref} ; substitutions {total.sub}, suppressions "
            f"{total.sup}, insertions {total.ins}.",
            "",
            "| Entité | Mots | Erreurs | Taux d'erreur | Entités exactes |",
            "| --- | --- | --- | --- | --- |",
        ]
        for t in TYPES_ENTITE:
            c = sum((a.par_type[t] for a in ok), ZERO)
            ex = sum(a.exactes[t][0] for a in ok)
            n = sum(a.exactes[t][1] for a in ok)
            detail_types.append(f"| {t} | {c.n_ref} | {c.erreurs} | {_pct(c.wer)} | {ex}/{n} |")
        echecs = [a for a in liste if a.statut != "ok"]
        if echecs:
            detail_types += ["", "Appels en échec :", ""]
            detail_types += [f"- {a.id_appel} : {a.erreur}" for a in echecs]
        detail_types.append("")
    md += ["", "## Détail par fournisseur", "", *detail_types]
    return "\n".join(md).rstrip() + "\n"


def calculer_rapport(
    appels: list[Appel],
    sortie: Path,
    config: ConfigBanc,
    geocodeur: Geocodeur | None,
    corpus: Path,
) -> list[AnalyseAppel]:
    par_id = {a.ligne.id_appel: a for a in appels}
    analyses: list[AnalyseAppel] = []
    dossier_sessions = sortie / "sessions"
    for chemin in sorted(dossier_sessions.glob("*/*.json")):
        session = json.loads(chemin.read_text(encoding="utf-8"))
        appel = par_id.get(session["id_appel"])
        if appel is None:
            continue
        fournisseur = config.fournisseurs.get(session["fournisseur"])
        prix = fournisseur.prix_minute if fournisseur else None
        analyses.append(analyser_appel(appel, session, geocodeur, prix, config.ban_score_min))
    ecrire_csv(sortie / "appels.csv", lignes_appels(analyses, par_id))
    ecrire_csv(
        sortie / "enonces.csv",
        [
            {"fournisseur": a.fournisseur, "id_appel": a.id_appel, **e}
            for a in analyses
            for e in a.enonces
        ],
    )
    ecrire_csv(
        sortie / "entites.csv",
        [
            {"fournisseur": a.fournisseur, "id_appel": a.id_appel, **e}
            for a in analyses
            for e in a.entites
        ],
    )
    synthetique = (corpus / MARQUEUR_SYNTHETIQUE).exists()
    (sortie / "rapport.md").write_text(
        rapport_markdown(analyses, config, corpus, synthetique), encoding="utf-8"
    )
    return analyses
