"""Normalisation (FORMAT.md § 3)."""

from __future__ import annotations

import pytest
from bench.normalisation import lire_nombre, normaliser, normaliser_etiquetes


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("Bonjour, MADAME!", ["bonjour", "madame"]),
        ("J\u2019ai un cœur", ["j'", "ai", "un", "coeur"]),
        ("goutte-à-goutte", ["goutte", "à", "goutte"]),
        ("jusqu'à l'évier", ["jusqu'", "à", "l'", "évier"]),
        ("0,5 bar et 0.5 bar", ["0,5", "bar", "et", "0,5", "bar"]),
        ("euh oui hum", ["oui"]),
        ("le 1er étage", ["le", "premier", "étage"]),
        ("un radiateur, une fuite", ["un", "radiateur", "une", "fuite"]),
    ],
)
def test_normaliser(texte: str, attendu: list[str]) -> None:
    assert normaliser(texte) == attendu


@pytest.mark.parametrize(
    ("texte", "attendu"),
    [
        ("cinquante-trois bis", ["53", "bis"]),
        ("quatre-vingt-quatorze trois cents", ["94300"]),
        ("quatre-vingt-quatorze mille trois cents", ["94300"]),
        ("94 300", ["94300"]),
        ("zéro six trente-neuf quatre-vingt-dix-huit quarante et un vingt-sept", ["0639984127"]),
        ("06 39 98 41 27", ["0639984127"]),
        ("soixante et onze", ["71"]),
        ("soixante-dix-sept", ["77"]),
        ("quatre-vingts", ["80"]),
        ("quatre-vingt-un", ["81"]),
        ("vingt et une", ["21"]),
        ("deux mille vingt-six", ["2026"]),
        ("cent un", ["101"]),
        ("dix-sept heures trente", ["17", "heures", "30"]),
        ("le douze non le quatorze", ["le", "12", "non", "le", "14"]),
    ],
)
def test_nombres(texte: str, attendu: list[str]) -> None:
    assert normaliser(texte) == attendu


def test_lire_nombre_glouton() -> None:
    assert lire_nombre(["trois", "cent", "vingt", "rue"], 0) == (320, 3)
    assert lire_nombre(["rue"], 0) is None


def test_etiquettes_non_fusionnees() -> None:
    # « 53 » (adresse) puis « 94 300 » (cp) : la fusion des chiffres ne franchit pas l'entité
    mots = [("au", None), ("53", 0), ("94", 1), ("300", 1)]
    assert normaliser_etiquetes(mots) == [("au", None), ("53", 0), ("94300", 1)]
