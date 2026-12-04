"""Normalisation des mots avant le calcul du taux d'erreur.

Règle retenue (documentée dans ``docs/resultats/banc-stt/FORMAT.md`` § 3), appliquée **de la
même façon** à la référence et à la transcription du fournisseur :

1. minuscules ; « œ » → « oe », « æ » → « ae » ; accents conservés ;
2. apostrophes typographiques (U+2019, U+2018, U+02BC, U+00B4, U+0060) → ``'`` ;
3. ponctuation retirée (une virgule ou un point entre deux chiffres devient une virgule
   décimale : ``0,5`` et ``0.5`` donnent ``0,5``) ;
4. coupure après l'apostrophe (``j'ai`` → ``j'`` ``ai``) ; traits d'union → espace ;
5. ordinaux abrégés : ``1er`` → ``premier``, ``1re``/``1ère`` → ``première`` ;
6. nombres écrits en lettres → chiffres (``cinquante trois`` → ``53``), sauf « un » et « une »
   isolés ; chaque nombre est lu de façon gloutonne (le plus long nombre valide) ;
7. hésitations retirées (``euh``, ``heu``, ``hum``, ``hm``, ``hmm``, ``mmh``, ``mh``) : la
   référence les note ``(euh)`` et ne les compte pas ;
8. suites de nombres en chiffres collées en un seul mot (``94 300`` → ``94300``,
   ``06 39 98 41 27`` → ``0639984127``), puisque le groupement dit n'est pas une erreur de
   transcription.

Côté référence, une entité porte une étiquette ; les étapes 6 et 8 ne fusionnent jamais deux
mots d'étiquettes différentes.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence

Etiquette = int | None

HESITATIONS = frozenset({"euh", "heu", "hum", "hm", "hmm", "mmh", "mh", "euuh", "heuu"})
_APOSTROPHES = str.maketrans(dict.fromkeys("\u2019\u2018\u02bc\u00b4\u0060", "'"))
_ORDINAUX = {"1er": "premier", "1re": "première", "1ère": "première"}

UNITES = {
    "zéro": 0,
    "un": 1,
    "une": 1,
    "deux": 2,
    "trois": 3,
    "quatre": 4,
    "cinq": 5,
    "six": 6,
    "sept": 7,
    "huit": 8,
    "neuf": 9,
}
DIX_A_SEIZE = {
    "dix": 10,
    "onze": 11,
    "douze": 12,
    "treize": 13,
    "quatorze": 14,
    "quinze": 15,
    "seize": 16,
}
DIZAINES = {"vingt": 20, "trente": 30, "quarante": 40, "cinquante": 50, "soixante": 60}


def _mots_bruts(texte: str) -> list[str]:
    texte = texte.lower().replace("œ", "oe").replace("æ", "ae").translate(_APOSTROPHES)
    # séparateur décimal entre deux chiffres → virgule protégée
    texte = re.sub(r"(?<=[0-9])[.,](?=[0-9])", "\x00", texte)
    # toute ponctuation (hors apostrophe, trait d'union, virgule décimale) devient une espace
    texte = re.sub(r"[^\w'\-\x00]", " ", texte)
    texte = texte.replace("_", " ").replace("-", " ")
    mots: list[str] = []
    for mot in texte.split():
        mot = mot.replace("\x00", ",")
        # coupure après chaque apostrophe : « jusqu'à » → « jusqu' » « à »
        morceaux = re.findall(r"[^']*'|[^']+", mot)
        for morceau in morceaux:
            if morceau.strip("'"):
                mots.append(_ORDINAUX.get(morceau, morceau))
    return mots


# --- Nombres en lettres ----------------------------------------------------------------------


def _moins_de_100(m: Sequence[str], i: int) -> tuple[int, int] | None:
    if i >= len(m):
        return None
    t = m[i]
    suivant = m[i + 1] if i + 1 < len(m) else None
    if t == "quatre" and suivant in ("vingt", "vingts"):
        j = i + 2
        reste = _moins_de_20(m, j, avec_un=True)
        if reste is not None and reste[0] > 0:
            return 80 + reste[0], reste[1]
        return 80, j
    if t in DIZAINES:
        base, j = DIZAINES[t], i + 1
        if j < len(m) and m[j] == "et" and j + 1 < len(m):
            if m[j + 1] in ("un", "une"):
                return base + 1, j + 2
            if base == 60 and m[j + 1] == "onze":
                return 71, j + 2
        if base == 60:
            reste = _moins_de_20(m, j, avec_un=False)
            if reste is not None and reste[0] >= 2:
                return 60 + reste[0], reste[1]
            return 60, j
        if j < len(m) and m[j] in UNITES and UNITES[m[j]] >= 2:
            return base + UNITES[m[j]], j + 1
        return base, j
    return _moins_de_20(m, i, avec_un=True)


def _moins_de_20(m: Sequence[str], i: int, *, avec_un: bool) -> tuple[int, int] | None:
    if i >= len(m):
        return None
    t = m[i]
    if t == "dix" and i + 1 < len(m) and m[i + 1] in ("sept", "huit", "neuf"):
        return 10 + UNITES[m[i + 1]], i + 2
    if t in DIX_A_SEIZE:
        return DIX_A_SEIZE[t], i + 1
    if t in UNITES and t != "zéro" and (avec_un or UNITES[t] >= 2):
        return UNITES[t], i + 1
    return None


def _moins_de_1000(m: Sequence[str], i: int) -> tuple[int, int] | None:
    if i >= len(m):
        return None
    centaine: int | None = None
    j = i
    if m[i] in UNITES and UNITES[m[i]] >= 2 and i + 1 < len(m) and m[i + 1] in ("cent", "cents"):
        centaine, j = UNITES[m[i]] * 100, i + 2
    elif m[i] == "cent":
        centaine, j = 100, i + 1
    if centaine is None:
        return _moins_de_100(m, i)
    reste = _moins_de_100(m, j)
    if reste is not None:
        return centaine + reste[0], reste[1]
    return centaine, j


def lire_nombre(m: Sequence[str], i: int) -> tuple[int, int] | None:
    """Lit le plus long nombre en lettres qui commence en ``i`` : (valeur, indice suivant)."""
    if i >= len(m):
        return None
    if m[i] == "zéro":
        return 0, i + 1
    if m[i] == "mille":
        reste = _moins_de_1000(m, i + 1)
        return (1000 + reste[0], reste[1]) if reste else (1000, i + 1)
    debut = _moins_de_1000(m, i)
    if debut is None:
        return None
    valeur, j = debut
    if j < len(m) and m[j] == "mille" and valeur > 1:
        reste = _moins_de_1000(m, j + 1)
        if reste is not None:
            return valeur * 1000 + reste[0], reste[1]
        return valeur * 1000, j + 1
    return valeur, j


def _convertir_nombres(mots: list[str]) -> list[str]:
    sortie: list[str] = []
    i = 0
    while i < len(mots):
        lu = lire_nombre(mots, i)
        if lu is None or (lu[1] == i + 1 and mots[i] in ("un", "une")):
            sortie.append(mots[i])
            i += 1
            continue
        sortie.append(str(lu[0]))
        i = lu[1]
    return sortie


def _est_nombre(mot: str) -> bool:
    return bool(re.fullmatch(r"[0-9]+", mot))


# --- Fonctions publiques --------------------------------------------------------------------


def normaliser_etiquetes(mots: Iterable[tuple[str, Etiquette]]) -> list[tuple[str, Etiquette]]:
    """Normalise une suite de mots étiquetés ; les fusions ne franchissent pas les étiquettes."""
    eclates: list[tuple[str, Etiquette]] = [(m, e) for mot, e in mots for m in _mots_bruts(mot)]
    # étapes 6 à 8 par blocs de même étiquette
    sortie: list[tuple[str, Etiquette]] = []
    i = 0
    while i < len(eclates):
        etiquette = eclates[i][1]
        j = i
        while j < len(eclates) and eclates[j][1] == etiquette:
            j += 1
        bloc = _convertir_nombres([m for m, _ in eclates[i:j]])
        bloc = [m for m in bloc if m not in HESITATIONS]
        fusion: list[str] = []
        for mot in bloc:
            if fusion and _est_nombre(mot) and _est_nombre(fusion[-1]):
                fusion[-1] += mot
            else:
                fusion.append(mot)
        sortie.extend((m, etiquette) for m in fusion)
        i = j
    return sortie


def normaliser(texte: str) -> list[str]:
    """Normalise un texte libre (transcription d'un fournisseur)."""
    return [m for m, _ in normaliser_etiquetes([(texte, None)])]
