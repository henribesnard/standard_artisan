"""Métriques calculées à la main (les mêmes exemples figurent dans FORMAT.md § 4)."""

from __future__ import annotations

import pytest
from bench.metriques import aligner, centile, erreurs_sur_plage, wer
from bench.normalisation import normaliser


def test_wer_identique_et_vide() -> None:
    assert wer(["a", "b"], ["a", "b"]).wer == 0
    assert wer([], ["a"]).wer is None
    c = wer(["a", "b"], [])
    assert (c.sup, c.wer) == (2, 1.0)


def test_wer_classique() -> None:
    # « le chat est sur le tapis » / « le chat sur le grand tapis » :
    # suppression de « est », insertion de « grand » : 2 erreurs sur 6 mots
    c = wer(
        ["le", "chat", "est", "sur", "le", "tapis"], ["le", "chat", "sur", "le", "grand", "tapis"]
    )
    assert (c.sub, c.sup, c.ins, c.n_ref) == (0, 1, 1, 6)
    assert c.wer == pytest.approx(2 / 6)


def test_cas_main_1_adresse() -> None:
    """Cas 1 de FORMAT.md : « bis » oublié.

    Référence « C'est au {adresse|53 bis rue de Fontenay} » → c' est au 53 bis rue de fontenay
    (8 mots). Hypothèse « c'est au cinquante-trois rue de Fontenay » → c' est au 53 rue de
    fontenay (7 mots). Une suppression : WER = 1/8 = 12,5 %. L'entité (mots 3 à 7, 5 mots) a
    1 erreur : 20 %, non exacte.
    """
    ref = normaliser("C'est au 53 bis rue de Fontenay")
    hyp = normaliser("c'est au cinquante-trois rue de Fontenay")
    assert ref == ["c'", "est", "au", "53", "bis", "rue", "de", "fontenay"]
    assert hyp == ["c'", "est", "au", "53", "rue", "de", "fontenay"]
    ops = aligner(ref, hyp)
    c = wer(ref, hyp)
    assert (c.sub, c.sup, c.ins) == (0, 1, 0)
    assert c.wer == pytest.approx(0.125)
    entite = erreurs_sur_plage(ops, hyp, 3, 7)
    assert entite.comptes.n_ref == 5 and entite.comptes.erreurs == 1
    assert entite.comptes.wer == pytest.approx(0.2)
    assert not entite.exacte
    assert entite.mots_hyp == ("53", "rue", "de", "fontenay")


def test_cas_main_2_telephone() -> None:
    """Cas 2 de FORMAT.md : numéro dit en lettres, dernier groupe faux.

    Référence « Le {tel|06 39 98 41 27|0639984127} » → le 0639984127 (2 mots). Hypothèse
    « le zéro six trente-neuf quatre-vingt-dix-huit quarante et un vingt-huit » → le 0639984128.
    Une substitution : WER = 1/2 = 50 % ; l'entité tel (1 mot) a 1 erreur : 100 %.
    """
    ref = normaliser("Le 06 39 98 41 27")
    hyp = normaliser("le zéro six trente-neuf quatre-vingt-dix-huit quarante et un vingt-huit")
    assert hyp == ["le", "0639984128"]
    c = wer(ref, hyp)
    assert (c.sub, c.sup, c.ins, c.wer) == (1, 0, 0, 0.5)
    entite = erreurs_sur_plage(aligner(ref, hyp), hyp, 1, 1)
    assert entite.comptes.erreurs == 1 and entite.comptes.wer == 1.0
    # le même numéro juste, dit en lettres : aucune erreur
    hyp_ok = normaliser("le zéro six trente-neuf quatre-vingt-dix-huit quarante et un vingt-sept")
    assert wer(ref, hyp_ok).erreurs == 0


def test_insertions_dans_et_autour_d_une_entite() -> None:
    ref = ["a", "b", "c", "d"]
    hyp = ["x", "a", "b", "y", "c", "d", "z"]
    ops = aligner(ref, hyp)
    # entité = « b c » (indices 1 à 2) : seule l'insertion de « y » est intérieure
    entite = erreurs_sur_plage(ops, hyp, 1, 2)
    assert entite.comptes.ins == 1 and entite.comptes.erreurs == 1
    assert entite.mots_hyp == ("b", "y", "c")
    assert wer(ref, hyp).ins == 3


def test_centile_rang_le_plus_proche() -> None:
    valeurs = [float(v) for v in range(1, 21)]  # 1 à 20
    assert centile(valeurs, 50) == 10
    assert centile(valeurs, 95) == 19
    assert centile(valeurs, 100) == 20
    assert centile([300.0, 100.0, 200.0], 50) == 200
    assert centile([], 95) is None
