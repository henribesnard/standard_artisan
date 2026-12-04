"""Lecture du manifeste du corpus (``manifest.csv``, format du modèle de P0-03)."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

COLONNES = (
    "id_appel",
    "fichier_audio",
    "fichier_reference",
    "scenario",
    "metier",
    "intention",
    "urgence_attendue",
    "piege",
    "conditions",
    "duree_s",
    "mode",
    "nb_canaux",
    "canal_appelant",
    "frequence_hz",
    "operateur_appelant",
    "terminal",
    "locuteur",
    "accent",
    "tranche_age",
    "consentement",
    "date_enregistrement",
    "statut_annotation",
    "notes",
)


class ManifesteInvalide(ValueError):
    pass


@dataclass(frozen=True)
class LigneManifeste:
    numero: int
    valeurs: dict[str, str]

    def __getitem__(self, cle: str) -> str:
        return self.valeurs[cle]

    @property
    def id_appel(self) -> str:
        return self.valeurs["id_appel"]


def lire_manifeste(chemin: Path | str) -> list[LigneManifeste]:
    chemin = Path(chemin)
    brut = chemin.read_bytes()
    if brut.startswith(b"\xef\xbb\xbf"):
        raise ManifesteInvalide(f"{chemin}:1 : BOM UTF-8 interdit")
    texte = brut.decode("utf-8")
    lecteur = csv.DictReader(texte.splitlines(), strict=True)
    entete = tuple(lecteur.fieldnames or ())
    manquantes = [c for c in COLONNES if c not in entete]
    if manquantes:
        raise ManifesteInvalide(f"{chemin}:1 : colonnes absentes : {', '.join(manquantes)}")
    lignes: list[LigneManifeste] = []
    vus: set[str] = set()
    for numero, valeurs in enumerate(lecteur, start=2):
        if None in valeurs or any(v is None for v in valeurs.values()):
            raise ManifesteInvalide(f"{chemin}:{numero} : nombre de colonnes incorrect")
        vides = [c for c in COLONNES if c != "notes" and not valeurs[c]]
        if vides:
            raise ManifesteInvalide(f"{chemin}:{numero} : valeur vide : {', '.join(vides)}")
        if valeurs["id_appel"] in vus:
            raise ManifesteInvalide(f"{chemin}:{numero} : id_appel en double")
        if valeurs["canal_appelant"] not in ("1", "2"):
            raise ManifesteInvalide(f"{chemin}:{numero} : canal_appelant 1 ou 2 attendu")
        vus.add(valeurs["id_appel"])
        lignes.append(LigneManifeste(numero, dict(valeurs)))
    return lignes
