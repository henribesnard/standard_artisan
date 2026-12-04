"""Métriques du banc : alignement, taux d'erreur de mots (WER), erreurs par entité, centiles.

Toutes les fonctions sont pures et testées sur des cas calculés à la main
(``tests/bench/test_metriques.py``).
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal

Op = Literal["ok", "sub", "del", "ins"]


@dataclass(frozen=True)
class Operation:
    op: Op
    i_ref: int | None  # indice du mot de référence (None pour une insertion)
    i_hyp: int | None  # indice du mot de l'hypothèse (None pour une suppression)
    apres_ref: int  # nombre de mots de référence déjà consommés avant cette opération


@dataclass(frozen=True)
class Comptes:
    n_ref: int
    sub: int
    sup: int  # suppressions
    ins: int

    @property
    def erreurs(self) -> int:
        return self.sub + self.sup + self.ins

    @property
    def wer(self) -> float | None:
        """(S + D + I) / N ; ``None`` si la référence est vide."""
        return self.erreurs / self.n_ref if self.n_ref else None

    def __add__(self, autre: Comptes) -> Comptes:
        return Comptes(
            self.n_ref + autre.n_ref,
            self.sub + autre.sub,
            self.sup + autre.sup,
            self.ins + autre.ins,
        )


ZERO = Comptes(0, 0, 0, 0)


def aligner(ref: Sequence[str], hyp: Sequence[str]) -> list[Operation]:
    """Alignement de Levenshtein sur les mots (coût 1 par substitution, suppression, insertion).

    En cas d'égalité de coût, le chemin retenu préfère, en remontant depuis la fin :
    correspondance ou substitution, puis suppression, puis insertion. Le choix est
    déterministe ; il ne change pas le nombre total d'erreurs, seulement leur répartition.
    """
    n, m = len(ref), len(hyp)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        d[i][0] = i
    for j in range(1, m + 1):
        d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cout = 0 if ref[i - 1] == hyp[j - 1] else 1
            d[i][j] = min(d[i - 1][j - 1] + cout, d[i - 1][j] + 1, d[i][j - 1] + 1)
    ops: list[Operation] = []
    i, j = n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            cout = 0 if ref[i - 1] == hyp[j - 1] else 1
            if d[i][j] == d[i - 1][j - 1] + cout:
                ops.append(Operation("ok" if cout == 0 else "sub", i - 1, j - 1, i - 1))
                i, j = i - 1, j - 1
                continue
        if i > 0 and d[i][j] == d[i - 1][j] + 1:
            ops.append(Operation("del", i - 1, None, i - 1))
            i -= 1
            continue
        ops.append(Operation("ins", None, j - 1, i))
        j -= 1
    ops.reverse()
    return ops


def compter(ops: Sequence[Operation], n_ref: int) -> Comptes:
    return Comptes(
        n_ref,
        sum(o.op == "sub" for o in ops),
        sum(o.op == "del" for o in ops),
        sum(o.op == "ins" for o in ops),
    )


def wer(ref: Sequence[str], hyp: Sequence[str]) -> Comptes:
    return compter(aligner(ref, hyp), len(ref))


@dataclass(frozen=True)
class ResultatEntite:
    comptes: Comptes
    mots_hyp: tuple[str, ...]  # mots de l'hypothèse alignés sur l'entité

    @property
    def exacte(self) -> bool:
        return self.comptes.erreurs == 0


def erreurs_sur_plage(
    ops: Sequence[Operation], hyp: Sequence[str], debut: int, fin: int
) -> ResultatEntite:
    """Erreurs d'une entité occupant les mots de référence ``debut`` à ``fin`` inclus.

    On compte les substitutions et suppressions de ces mots, et les insertions placées
    **strictement à l'intérieur** de la plage (entre deux de ses mots). Les insertions juste
    avant ou juste après l'entité ne lui sont pas imputées. Les mots de l'hypothèse alignés
    (correspondances, substitutions, insertions intérieures) forment le texte reconnu.
    """
    sub = sup = ins = 0
    mots: list[str] = []
    for o in ops:
        if o.op == "ins":
            if debut < o.apres_ref <= fin and o.i_hyp is not None:
                ins += 1
                mots.append(hyp[o.i_hyp])
            continue
        if o.i_ref is None or not debut <= o.i_ref <= fin:
            continue
        if o.op == "sub":
            sub += 1
        elif o.op == "del":
            sup += 1
        if o.i_hyp is not None:
            mots.append(hyp[o.i_hyp])
    return ResultatEntite(Comptes(fin - debut + 1, sub, sup, ins), tuple(mots))


def centile(valeurs: Sequence[float], p: float) -> float | None:
    """Centile par la méthode du rang le plus proche : la valeur de rang ⌈p/100 x n⌉.

    Exemple : pour 20 valeurs triées, p95 = la 19e, p50 = la 10e. ``None`` si la liste est vide.
    """
    if not valeurs:
        return None
    if not 0 < p <= 100:
        raise ValueError("p doit être dans ]0, 100]")
    triees = sorted(valeurs)
    rang = math.ceil(p / 100 * len(triees))
    return triees[max(rang, 1) - 1]
