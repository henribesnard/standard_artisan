"""Lecteur ref/1 : grammaire du § 5.1 du guide d'annotation, testée sur l'exemple C001."""

from __future__ import annotations

from pathlib import Path

import pytest
from bench.reference import ReferenceInvalide, analyser_reference, lire_reference

RACINE = Path(__file__).resolve().parents[2]
C001 = RACINE / "bench" / "corpus_template" / "C001.ref.txt"

ENTETE = """#format: ref/1
#id_appel: C001
#scenario: S01
#metier: plombier
#intention: 2
#urgence_attendue: aucune
#urgence_observee: aucune
#piege: non
#adresse_attendue: 53 bis Rue de Fontenay 94300 Vincennes
#canal_appelant: 1
#annotateur: A1
#date_annotation: 2026-12-15
"""


def ref(corps: str, entete: str = ENTETE) -> str:
    return entete + "\n" + corps


def test_c001_est_valide_et_complet() -> None:
    r = lire_reference(C001)
    assert r.id_appel == "C001"
    assert len(r.tours) == 17
    assert [t.locuteur for t in r.tours].count("APP") == 8
    entites = r.entites_appelant()
    assert len(entites) == 11  # même décompte que la recette de P0-03
    assert [e.type for e in entites] == [
        "metier",
        "metier",
        "metier",
        "metier",
        "adresse",
        "adresse",
        "commune",
        "cp",
        "nom",
        "nom",
        "tel",
    ]
    commune = entites[6]
    assert commune.mots == ("Vincennes",)  # « Vinc~ » est un mot coupé, hors calcul
    assert commune.canon == "Vincennes"
    assert entites[7].mots == ("94", "300") and entites[7].canon == "94300"
    assert entites[10].mots == ("06", "39", "98", "41", "72", "non", "pardon", "27")
    assert r.jetons_hors_calcul() == {"hesitation": 3, "evenement": 1, "mot_coupe": 1}


def test_c001_mots_mesures() -> None:
    mots = [m.texte for m in lire_reference(C001).mots_appelant()]
    assert mots[:4] == ["Oui", "bonjour", "voilà", "j'ai"]
    assert "(euh)" not in mots and "euh" not in mots and "[bruit]" not in mots
    # élision collée à l'entité : « l' » est un mot hors entité, « évier » est dans l'entité
    i = mots.index("l'")
    assert mots[i + 1] == "évier"
    assert len(mots) == 80  # 15 + 19 + 10 + 2 + 12 + 9 + 10 + 3, compté à la main
    # aucun mot des tours AGT
    assert "assistant" not in mots


def test_entites_rangees_globalement() -> None:
    r = lire_reference(C001)
    mots = r.mots_appelant()
    rangs = sorted({m.entite for m in mots if m.entite is not None})
    assert rangs == list(range(11))
    assert [m.texte for m in mots if m.entite == 4] == ["53"]


def test_lettres_unicode_acceptees() -> None:
    r = analyser_reference(ref("APP: Œuvre d'Ørsted à Île-de-Batz, Ǆemal.\n"))
    assert [m.texte for m in r.mots_appelant()] == [
        "Œuvre",
        "d'Ørsted",
        "à",
        "Île-de-Batz",
        "Ǆemal",
    ]


def test_note_ignoree_et_decimal() -> None:
    r = analyser_reference(ref("APP: La pression est à 0,5 bar, 0,5.\nNOTE: rien\n"))
    assert r.tours[1].locuteur == "NOTE"
    assert [m.texte for m in r.mots_appelant()] == [
        "La",
        "pression",
        "est",
        "à",
        "0,5",
        "bar",
        "0,5",
    ]


@pytest.mark.parametrize(
    ("texte", "motif"),
    [
        ("APP: bonjour  merci\n", "une seule espace"),
        ("APP: bonjour \n", "une seule espace"),
        ("APP: (euh), oui\n", "rien ne peut suivre l'hésitation"),
        ("APP: [brut] oui\n", "événement inconnu"),
        ("APP: au 3'{adresse|rue}\n", "attendu"),
        ("APP: {ville|Paris}\n", "type d'entité inconnu"),
        ("APP: {nom|{nom|X}}\n", "attendu"),
        ("APP: un | deux\n", "hors d'une entité"),
        ("APP: {nom|Durand|}\n", "valeur canonique vide"),
        ("APP: {nom|Durand}x\n", "une espace doit suivre"),
        ("APP: (Euh) oui\n", "minuscules"),
        ("APP: bonjour ; merci\n", "attendu"),
        ("APP: un…… deux\n", "attendu"),
        ("APP: Vinc~, Vincennes\n", "mot coupé"),
        ("XYZ: bonjour\n", "tour"),
        ("APP: bonjour\n\n", "ligne vide"),
        ("APP:bonjour\n", "tour"),
        # lettre = catégories Unicode L* seulement (recette 1, m1)
        ("APP: 20 m²\n", "caractère hors des lettres"),
        ("APP: ½ litre\n", "caractère hors"),
        ("APP: Louis Ⅻ\n", "caractère hors"),
        ("APP: m²'{commune|Paris}\n", "caractère hors"),
        # la grammaire de « texte » vaut aussi pour NOTE (recette 1, m2)
        ("APP: oui\nNOTE: voir {nom|X.\n", "attendu"),
        ("APP: oui\nNOTE: voir: ici.\n", "attendu"),
        ("APP: oui\nNOTE: \n", "texte vide"),
    ],
)
def test_corps_invalides(texte: str, motif: str) -> None:
    with pytest.raises(ReferenceInvalide, match=motif):
        analyser_reference(ref(texte))


@pytest.mark.parametrize(
    ("contenu", "motif"),
    [
        (ref("APP: oui\n").replace("\n", "\r\n"), "CR"),
        (ref("APP: oui"), "LF"),
        (ref("APP: oui\n", ENTETE.replace("ref/1", "ref/2")), "refusée"),
        (ref("APP: oui\n", ENTETE.replace("#piege: non\n", "")), "piege"),
        (ref("APP: oui\n", ENTETE + "#piege: oui\n"), "double"),
        (ref("APP: oui\n", ENTETE + "#inconnue: x\n"), "inconnue"),
        (ref("APP: oui\n", ENTETE.replace("#metier: plombier", "#metier: maçon")), "metier"),
        (
            ref(
                "APP: oui\n", ENTETE.replace("aucune\n#urgence_observee", "feu\n#urgence_observee")
            ),
            "urgence",
        ),
        (ref("APP: oui\n", ENTETE.replace("#intention: 2", "#intention: 11")), "intention"),
        (ref("APP: oui\n", ENTETE.replace("2026-12-15", "2026-13-15")), "date"),
        (ref("APP: oui\n", ENTETE.replace("#canal_appelant: 1", "#canal_appelant: 3")), "canal"),
        (ENTETE + "APP: oui\n", "ligne d'en-tête"),
        (ENTETE, "corps absents"),
    ],
)
def test_fichiers_invalides(contenu: str, motif: str) -> None:
    with pytest.raises(ReferenceInvalide, match=motif):
        analyser_reference(contenu)


def test_erreur_nomme_fichier_et_ligne(tmp_path: Path) -> None:
    chemin = tmp_path / "C001.ref.txt"
    chemin.write_text(ref("APP: oui\nAPP: (euh), non\n"), encoding="utf-8")
    with pytest.raises(ReferenceInvalide) as exc:
        lire_reference(chemin)
    assert exc.value.ligne == 15  # 12 lignes d'en-tête, ligne vide, 2 tours
    assert str(chemin) in str(exc.value)


def test_bom_refuse(tmp_path: Path) -> None:
    chemin = tmp_path / "C001.ref.txt"
    chemin.write_bytes(b"\xef\xbb\xbf" + ref("APP: oui\n").encode())
    with pytest.raises(ReferenceInvalide, match="BOM"):
        lire_reference(chemin)


def test_id_appel_egal_au_nom_de_fichier(tmp_path: Path) -> None:
    chemin = tmp_path / "C002.ref.txt"
    chemin.write_text(ref("APP: oui\n"), encoding="utf-8")
    with pytest.raises(ReferenceInvalide, match="nom du fichier"):
        lire_reference(chemin)
