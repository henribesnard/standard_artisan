"""Chargement d'un adaptateur à partir de sa configuration (``module:fabrique``)."""

from __future__ import annotations

import importlib
import os
from collections.abc import Mapping

from providers.stt.base import CleManquante, ConfigFournisseur, FabriqueSTT, StreamingSTT


def charger_fabrique(chemin: str) -> FabriqueSTT:
    """Charge ``paquet.module:fabrique`` (par exemple ``providers.stt.mistral:fabrique``)."""
    module_nom, separateur, attribut = chemin.partition(":")
    if not separateur or not module_nom or not attribut:
        raise ValueError(f"adaptateur {chemin!r} : forme attendue « module:fabrique »")
    module = importlib.import_module(module_nom)
    fabrique = getattr(module, attribut, None)
    if not callable(fabrique):
        raise ValueError(f"adaptateur {chemin!r} : {attribut} introuvable ou non appelable")
    return fabrique  # type: ignore[no-any-return]


def construire(
    chemin: str,
    config: ConfigFournisseur,
    cle_env: str | None,
    environ: Mapping[str, str] | None = None,
) -> StreamingSTT:
    """Construit l'adaptateur ; lit la clé dans la variable ``cle_env`` sans jamais l'afficher."""
    environ = os.environ if environ is None else environ
    cle: str | None = None
    if cle_env:
        cle = environ.get(cle_env) or None
        if cle is None:
            raise CleManquante(cle_env)
    return charger_fabrique(chemin)(config, cle)
