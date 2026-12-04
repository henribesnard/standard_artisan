"""Configuration du banc (fichier TOML) : paramètres communs et fournisseurs.

Les identifiants de modèle, les paramètres de latence, les tarifs et le nom de la variable
d'environnement de chaque clé sont en configuration ; la clé elle-même n'y est jamais.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

CONFIG_PAR_DEFAUT = Path(__file__).with_name("config.toml")


class ConfigInvalide(ValueError):
    pass


@dataclass(frozen=True)
class Fournisseur:
    nom: str
    adaptateur: str
    modele: str
    cle_env: str | None
    prix_minute: float | None
    devise: str
    source_prix: str
    actif: bool
    options: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class ConfigBanc:
    langue: str = "fr"
    frequence_hz: int = 8000
    duree_bloc_ms: int = 20
    attente_apres_audio_s: float = 15.0
    seuil_dbfs: float = -40.0
    silence_min_ms: int = 500
    parole_min_ms: int = 100
    ban_url: str = "https://data.geopf.fr/geocodage/search"
    ban_index: str = "address"
    ban_score_min: float = 0.0
    ban_pause_s: float = 0.05
    fournisseurs: dict[str, Fournisseur] = field(default_factory=dict)

    def selection(self, noms: list[str] | None) -> list[Fournisseur]:
        if not noms:
            return [f for f in self.fournisseurs.values() if f.actif]
        inconnus = [n for n in noms if n not in self.fournisseurs]
        if inconnus:
            raise ConfigInvalide(f"fournisseur(s) inconnu(s) : {', '.join(inconnus)}")
        return [self.fournisseurs[n] for n in noms]


def _section(donnees: dict[str, Any], nom: str) -> dict[str, Any]:
    valeur = donnees.get(nom, {})
    if not isinstance(valeur, dict):
        raise ConfigInvalide(f"[{nom}] doit être une table")
    return valeur


def lire_config(chemin: Path | str = CONFIG_PAR_DEFAUT) -> ConfigBanc:
    with open(chemin, "rb") as f:
        donnees = tomllib.load(f)
    banc = _section(donnees, "banc")
    parole = _section(donnees, "detection_parole")
    ban = _section(donnees, "ban")
    fournisseurs: dict[str, Fournisseur] = {}
    for nom, table in _section(donnees, "fournisseurs").items():
        if not isinstance(table, dict):
            raise ConfigInvalide(f"[fournisseurs.{nom}] doit être une table")
        for cle in ("adaptateur", "modele"):
            if not table.get(cle):
                raise ConfigInvalide(f"[fournisseurs.{nom}] : « {cle} » obligatoire")
        prix = table.get("prix_minute")
        fournisseurs[nom] = Fournisseur(
            nom=nom,
            adaptateur=str(table["adaptateur"]),
            modele=str(table["modele"]),
            cle_env=str(table["cle_env"]) if table.get("cle_env") else None,
            prix_minute=float(prix) if prix is not None else None,
            devise=str(table.get("devise", "")),
            source_prix=str(table.get("source_prix", "")),
            actif=bool(table.get("actif", True)),
            options=dict(table.get("options", {})),
        )
    duree_bloc = int(banc.get("duree_bloc_ms", 20))
    if duree_bloc <= 0:
        raise ConfigInvalide("duree_bloc_ms > 0 attendu")
    return ConfigBanc(
        langue=str(banc.get("langue", "fr")),
        frequence_hz=int(banc.get("frequence_hz", 8000)),
        duree_bloc_ms=duree_bloc,
        attente_apres_audio_s=float(banc.get("attente_apres_audio_s", 15.0)),
        seuil_dbfs=float(parole.get("seuil_dbfs", -40.0)),
        silence_min_ms=int(parole.get("silence_min_ms", 500)),
        parole_min_ms=int(parole.get("parole_min_ms", 100)),
        ban_url=str(ban.get("url", "https://data.geopf.fr/geocodage/search")),
        ban_index=str(ban.get("index", "address")),
        ban_score_min=float(ban.get("score_min", 0.0)),
        ban_pause_s=float(ban.get("pause_s", 0.05)),
        fournisseurs=fournisseurs,
    )
