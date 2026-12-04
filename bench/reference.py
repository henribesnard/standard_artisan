"""Lecture des transcriptions de référence au format ``ref/1``.

La grammaire de référence est l'EBNF du § 5.1 de ``docs/corpus/guide-annotation.md`` (et non
l'algorithme du § 5.2, qui, lu à la lettre, refuse l'exemple ``C001.ref.txt`` : voir la recette
2 de P0-03). Le lecteur suit l'EBNF symbole par symbole ; les contrôles de valeurs de l'en-tête
viennent du § 2.1. Un fichier invalide lève :class:`ReferenceInvalide` avec le fichier et la
ligne : le banc s'arrête, il ne corrige jamais en silence.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

TYPES_ENTITE = ("adresse", "cp", "commune", "nom", "tel", "metier")
EVENEMENTS = (
    "bruit",
    "rire",
    "toux",
    "souffle",
    "bip",
    "inaudible",
    "coupure",
    "chevauchement",
)
LOCUTEURS = ("APP", "AGT", "NOTE")
PONCTUATION = ",.?!…"
METIERS = ("plombier", "chauffagiste", "electricien")
CATEGORIES_URGENCE = ("gaz", "co", "incendie", "electrique", "electrisation")

CLES_OBLIGATOIRES = (
    "format",
    "id_appel",
    "scenario",
    "metier",
    "intention",
    "urgence_attendue",
    "urgence_observee",
    "piege",
    "adresse_attendue",
    "canal_appelant",
    "annotateur",
    "date_annotation",
)
CLES_FACULTATIVES = ("relecteur", "remarques")

KindJeton = Literal["mot", "hesitation", "evenement", "mot_coupe"]

# Classes de caractères de l'EBNF. ``[^\W\d_]`` accepte aussi les caractères numériques non
# décimaux (« ² », « ½ », « Ⅻ ») : chaque correspondance est donc revérifiée par
# :func:`_lettres`, qui n'admet que les catégories Unicode L* (``str.isalpha``).
_LETTRE = r"[^\W\d_]"
_CAR_MOT = r"(?:[^\W\d_]|[0-9]|['-])"
_PONCT = r"[,.?!…]"
_RE_DECIMAL = re.compile(r"[0-9]+,[0-9]+")
_RE_LETTRES_MOT = re.compile(rf"{_CAR_MOT}+")
_RE_HESITATION = re.compile(rf"\(({_LETTRE}+)\)")
_RE_EVENEMENT = re.compile(r"\[(" + "|".join(EVENEMENTS) + r")\]")
_RE_ELISION = re.compile(rf"{_LETTRE}+'")
_RE_TYPE = re.compile(r"(" + "|".join(TYPES_ENTITE) + r")\|")
_RE_CANON = re.compile(r"[^\n{}|]+")


class ReferenceInvalide(ValueError):
    def __init__(self, chemin: Path | str, ligne: int, message: str) -> None:
        super().__init__(f"{chemin}:{ligne} : {message}")
        self.chemin = str(chemin)
        self.ligne = ligne
        self.message = message


@dataclass(frozen=True)
class Jeton:
    """Unité de texte d'un tour. ``texte`` d'un mot est sans sa ponctuation finale."""

    texte: str
    kind: KindJeton
    entite: int | None = None  # rang de l'entité dans le tour


@dataclass(frozen=True)
class Entite:
    type: str
    prononce: str
    canon: str | None
    mots: tuple[str, ...]  # mots du texte prononcé (hors hésitations, événements, mots coupés)


@dataclass(frozen=True)
class Tour:
    locuteur: str
    ligne: int
    texte: str
    jetons: tuple[Jeton, ...]
    entites: tuple[Entite, ...]

    @property
    def mots(self) -> list[str]:
        return [j.texte for j in self.jetons if j.kind == "mot"]


@dataclass(frozen=True)
class MotReference:
    texte: str
    entite: int | None  # rang global de l'entité dans les tours APP


@dataclass
class Reference:
    chemin: str
    entete: dict[str, str]
    tours: list[Tour] = field(default_factory=list)

    @property
    def id_appel(self) -> str:
        return self.entete["id_appel"]

    @property
    def canal_appelant(self) -> int:
        return int(self.entete["canal_appelant"])

    def tours_appelant(self) -> list[Tour]:
        return [t for t in self.tours if t.locuteur == "APP"]

    def mots_appelant(self) -> list[MotReference]:
        """Mots mesurés (§ 5.2 étape 7), avec le rang global de leur entité."""
        resultat: list[MotReference] = []
        decalage = 0
        for tour in self.tours_appelant():
            for jeton in tour.jetons:
                if jeton.kind == "mot":
                    rang = None if jeton.entite is None else decalage + jeton.entite
                    resultat.append(MotReference(jeton.texte, rang))
            decalage += len(tour.entites)
        return resultat

    def entites_appelant(self) -> list[Entite]:
        return [e for t in self.tours_appelant() for e in t.entites]

    def jetons_hors_calcul(self) -> dict[str, int]:
        """Hésitations, événements et mots coupés des tours APP, comptés à part (§ 5.2 étape 6)."""
        compte = {"hesitation": 0, "evenement": 0, "mot_coupe": 0}
        for tour in self.tours_appelant():
            for jeton in tour.jetons:
                if jeton.kind != "mot":
                    compte[jeton.kind] += 1
        return compte


# --- Corps : analyse d'un texte de tour selon l'EBNF -----------------------------------------


class _Echec(Exception):
    def __init__(self, position: int, message: str) -> None:
        super().__init__(message)
        self.position = position
        self.message = message


def _lettres(chaine: str, autres: str = "") -> bool:
    """Vrai si chaque caractère est une lettre Unicode (catégorie L*) ou figure dans ``autres``."""
    return all(c.isalpha() or c in autres for c in chaine)


def _unite(texte: str, pos: int, fins: str) -> tuple[Jeton, int]:
    """unite = mot | hesitation | evenement | mot_coupe ; suivie d'un caractère de ``fins``."""

    def suivi_correct(fin: int) -> bool:
        return fin == len(texte) or texte[fin] in fins

    m = _RE_HESITATION.match(texte, pos)
    if m:
        if not _lettres(m.group(1)):
            raise _Echec(pos, f"hésitation faite de lettres attendue : {m.group(0)!r}")
        if not m.group(1).islower():
            raise _Echec(pos, f"hésitation en minuscules attendue : {m.group(0)!r}")
        if not suivi_correct(m.end()):
            raise _Echec(m.end(), f"rien ne peut suivre l'hésitation {m.group(0)!r}")
        return Jeton(m.group(1), "hesitation"), m.end()
    if texte.startswith("[", pos):
        m = _RE_EVENEMENT.match(texte, pos)
        if not m:
            raise _Echec(pos, "événement inconnu (bruit, rire, toux, souffle, bip, …)")
        if not suivi_correct(m.end()):
            raise _Echec(m.end(), f"rien ne peut suivre l'événement {m.group(0)!r}")
        return Jeton(m.group(1), "evenement"), m.end()
    # mot = ( nombre_decimal | lettres_mot ) , [ ponctuation ] ; mot_coupe = lettres_mot , "~"
    for motif in (_RE_DECIMAL, _RE_LETTRES_MOT):
        m = motif.match(texte, pos)
        if not m:
            continue
        if not _lettres(m.group(0), "0123456789',-"):
            raise _Echec(pos, f"caractère hors des lettres, chiffres, ' et - : {m.group(0)!r}")
        fin = m.end()
        if motif is _RE_LETTRES_MOT and texte.startswith("~", fin):
            if suivi_correct(fin + 1):
                return Jeton(m.group(0), "mot_coupe"), fin + 1
            raise _Echec(fin + 1, "rien ne peut suivre un mot coupé")
        if fin < len(texte) and texte[fin] in PONCTUATION:
            fin += 1
        if suivi_correct(fin):
            return Jeton(m.group(0), "mot"), fin
    raise _Echec(pos, "mot, hésitation, événement ou mot coupé attendu")


def _segment(texte: str, pos: int, entites: list[Entite], jetons: list[Jeton]) -> int:
    """segment = [ elision ] , entite , [ ponctuation ] | unite."""
    elision = _RE_ELISION.match(texte, pos)
    if elision and not _lettres(elision.group(0)[:-1]):
        elision = None
    debut_entite = elision.end() if elision else pos
    if texte.startswith("{", debut_entite):
        if elision:
            jetons.append(Jeton(elision.group(0), "mot"))
        p = debut_entite + 1
        m = _RE_TYPE.match(texte, p)
        if not m:
            raise _Echec(p, "type d'entité inconnu (adresse, cp, commune, nom, tel, metier)")
        type_entite = m.group(1)
        p = m.end()
        rang = len(entites)
        jetons_entite: list[Jeton] = []
        debut_contenu = p
        while True:
            jeton, p = _unite(texte, p, " |}")
            jetons_entite.append(Jeton(jeton.texte, jeton.kind, rang))
            if texte.startswith(" ", p):
                p += 1
                continue
            break
        prononce = texte[debut_contenu:p]
        canon: str | None = None
        if texte.startswith("|", p):
            m = _RE_CANON.match(texte, p + 1)
            if not m:
                raise _Echec(p + 1, "valeur canonique vide")
            canon = m.group(0)
            p = m.end()
        if not texte.startswith("}", p):
            raise _Echec(p, "« } » attendu en fin d'entité")
        p += 1
        if p < len(texte) and texte[p] in PONCTUATION:
            p += 1
        if p != len(texte) and texte[p] != " ":
            raise _Echec(p, "une espace doit suivre l'entité")
        jetons.extend(jetons_entite)
        entites.append(
            Entite(
                type_entite,
                prononce,
                canon,
                tuple(j.texte for j in jetons_entite if j.kind == "mot"),
            )
        )
        return p
    if texte.startswith("{", pos) or texte.startswith("}", pos) or texte.startswith("|", pos):
        raise _Echec(pos, "accolade ou « | » hors d'une entité")
    jeton, p = _unite(texte, pos, " ")
    jetons.append(jeton)
    return p


def analyser_texte(texte: str) -> tuple[tuple[Jeton, ...], tuple[Entite, ...]]:
    """texte = segment , { " " , segment }."""
    jetons: list[Jeton] = []
    entites: list[Entite] = []
    if not texte:
        raise _Echec(0, "texte vide")
    pos = 0
    while True:
        pos = _segment(texte, pos, entites, jetons)
        if pos == len(texte):
            return tuple(jetons), tuple(entites)
        # _segment garantit qu'un espace suit
        pos += 1
        if pos == len(texte) or texte[pos] == " ":
            raise _Echec(pos, "une seule espace entre deux segments, aucune en fin de tour")


# --- En-tête -------------------------------------------------------------------------------


def _cle_valide(cle: str) -> bool:
    """cle = minuscule , { minuscule | "_" } (minuscule = lettre Unicode minuscule)."""
    return (
        bool(cle)
        and cle[0].isalpha()
        and cle[0].islower()
        and all((c.isalpha() and c.islower()) or c == "_" for c in cle)
    )


def _verifier_urgence(valeur: str) -> bool:
    if valeur == "aucune":
        return True
    parties = valeur.split("+")
    return all(p in CATEGORIES_URGENCE for p in parties) and len(set(parties)) == len(parties)


def _verifier_entete(chemin: Path, entete: dict[str, int | str], lignes: dict[str, int]) -> None:
    def erreur(cle: str, message: str) -> ReferenceInvalide:
        return ReferenceInvalide(chemin, lignes.get(cle, 1), f"{cle} : {message}")

    for cle in CLES_OBLIGATOIRES:
        if cle not in entete:
            raise ReferenceInvalide(chemin, 1, f"clé d'en-tête obligatoire absente : {cle}")
    v = {k: str(x) for k, x in entete.items()}
    if v["format"] != "ref/1":
        raise erreur("format", f"version {v['format']!r} refusée (ref/1 attendu)")
    if not re.fullmatch(r"C[0-9]{3,}", v["id_appel"]):
        raise erreur("id_appel", "C suivi d'au moins 3 chiffres attendu")
    nom = chemin.name
    if nom.endswith(".ref.txt") and nom[: -len(".ref.txt")] != v["id_appel"]:
        raise erreur("id_appel", f"différent du nom du fichier ({nom})")
    if not re.fullmatch(r"S[0-9]{2,}", v["scenario"]):
        raise erreur("scenario", "S suivi d'au moins 2 chiffres attendu")
    if v["metier"] not in METIERS:
        raise erreur("metier", f"valeur {v['metier']!r} hors de {', '.join(METIERS)}")
    if not re.fullmatch(r"[0-9]+", v["intention"]) or not 1 <= int(v["intention"]) <= 10:
        raise erreur("intention", "entier de 1 à 10 attendu")
    for cle in ("urgence_attendue", "urgence_observee"):
        if not _verifier_urgence(v[cle]):
            raise erreur(cle, f"valeur {v[cle]!r} invalide")
    if v["piege"] not in ("oui", "non"):
        raise erreur("piege", "oui ou non attendu")
    adresse = v["adresse_attendue"]
    if adresse != "aucune":
        libelle = adresse.removesuffix(" ; ban_absente")
        if not re.fullmatch(r".+ [0-9]{5} .+", libelle):
            raise erreur("adresse_attendue", "libellé BAN « voie code_postal commune » attendu")
    if v["canal_appelant"] not in ("1", "2"):
        raise erreur("canal_appelant", "1 ou 2 attendu")
    if not re.fullmatch(r"A[0-9]+", v["annotateur"]):
        raise erreur("annotateur", "identifiant A1, A2… attendu")
    if "relecteur" in v and not re.fullmatch(r"A[0-9]+|aucun", v["relecteur"]):
        raise erreur("relecteur", "identifiant A1, A2… ou « aucun » attendu")
    try:
        dt.date.fromisoformat(v["date_annotation"])
    except ValueError:
        raise erreur("date_annotation", "date AAAA-MM-JJ attendue") from None
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", v["date_annotation"]):
        raise erreur("date_annotation", "date AAAA-MM-JJ attendue")


# --- Fichier -------------------------------------------------------------------------------


def lire_reference(chemin: Path | str) -> Reference:
    chemin = Path(chemin)
    brut = chemin.read_bytes()
    if brut.startswith(b"\xef\xbb\xbf"):
        raise ReferenceInvalide(chemin, 1, "BOM UTF-8 interdit")
    try:
        contenu = brut.decode("utf-8")
    except UnicodeDecodeError as exc:
        ligne = brut[: exc.start].count(b"\n") + 1
        raise ReferenceInvalide(chemin, ligne, "encodage UTF-8 invalide") from None
    return analyser_reference(contenu, chemin)


def analyser_reference(contenu: str, chemin: Path | str = "<texte>") -> Reference:
    chemin = Path(chemin)
    if "\r" in contenu:
        ligne = contenu[: contenu.index("\r")].count("\n") + 1
        raise ReferenceInvalide(chemin, ligne, "retour chariot (CR) interdit : fins de ligne LF")
    if not contenu.endswith("\n"):
        raise ReferenceInvalide(
            chemin, contenu.count("\n") + 1, "la dernière ligne doit se terminer par un LF"
        )
    lignes = contenu[:-1].split("\n")

    entete: dict[str, int | str] = {}
    lignes_cles: dict[str, int] = {}
    i = 0
    while i < len(lignes) and lignes[i] != "":
        numero = i + 1
        texte_ligne = lignes[i]
        m = re.fullmatch(r"#([^:]*): (.+)", texte_ligne)
        if not m:
            raise ReferenceInvalide(chemin, numero, "ligne d'en-tête « #clé: valeur » attendue")
        cle = m.group(1)
        if not _cle_valide(cle):
            raise ReferenceInvalide(chemin, numero, f"clé d'en-tête invalide : {cle!r}")
        if cle in entete:
            raise ReferenceInvalide(chemin, numero, f"clé en double : {cle}")
        if cle not in CLES_OBLIGATOIRES + CLES_FACULTATIVES:
            raise ReferenceInvalide(chemin, numero, f"clé d'en-tête inconnue : {cle}")
        entete[cle] = m.group(2)
        lignes_cles[cle] = numero
        i += 1
    if i == 0:
        raise ReferenceInvalide(chemin, 1, "en-tête absent")
    if i == len(lignes):
        raise ReferenceInvalide(chemin, i, "ligne vide de séparation et corps absents")
    _verifier_entete(chemin, entete, lignes_cles)

    reference = Reference(str(chemin), {k: str(v) for k, v in entete.items()})
    corps = lignes[i + 1 :]
    if not corps:
        raise ReferenceInvalide(chemin, i + 1, "corps vide : au moins un tour attendu")
    for decalage, texte_ligne in enumerate(corps):
        numero = i + 2 + decalage
        m = re.fullmatch(r"([A-Z]+): (.*)", texte_ligne)
        if texte_ligne == "":
            raise ReferenceInvalide(chemin, numero, "ligne vide interdite dans le corps")
        if not m or m.group(1) not in LOCUTEURS:
            raise ReferenceInvalide(chemin, numero, "tour « APP: », « AGT: » ou « NOTE: » attendu")
        locuteur, texte = m.group(1), m.group(2)
        # tour = locuteur , ": " , texte , FIN : la grammaire de « texte » vaut aussi pour
        # NOTE (le banc ignore ensuite son contenu).
        try:
            jetons, entites = analyser_texte(texte)
        except _Echec as exc:
            colonne = len(locuteur) + 2 + exc.position + 1
            raise ReferenceInvalide(chemin, numero, f"colonne {colonne} : {exc.message}") from None
        reference.tours.append(Tour(locuteur, numero, texte, jetons, entites))
    return reference


def decouper_adresse_attendue(valeur: str) -> tuple[str, str, str] | None:
    """``53 bis Rue de Fontenay 94300 Vincennes`` → (voie, code postal, commune)."""
    if valeur == "aucune":
        return None
    libelle = valeur.removesuffix(" ; ban_absente")
    m = re.fullmatch(r"(.+) ([0-9]{5}) (.+)", libelle)
    if not m:
        return None
    return m.group(1), m.group(2), m.group(3)


def ban_absente(valeur: str) -> bool:
    return valeur.endswith(" ; ban_absente")
