"""Banc de bout en bout sur le mini-corpus synthétique, avec le fournisseur simulé.

Ni clé, ni réseau : la BAN est remplacée par un double. Ce test vérifie la chaîne (lecture,
envoi, réception, calculs, sorties), pas la qualité d'un fournisseur.
"""

from __future__ import annotations

import ast
import asyncio
import csv
from dataclasses import replace
from pathlib import Path

import pytest
from bench.__main__ import main
from bench.ban import ResultatBAN
from bench.config import CONFIG_PAR_DEFAUT, lire_config
from bench.execution import charger_corpus, executer_banc, masquer_jetons
from bench.rapport import calculer_rapport, latences
from bench.synthese import generer_corpus

RACINE = Path(__file__).resolve().parents[2]

TEXTES = [
    "bonjour j'ai une fuite sous mon évier",
    # « bis » oublié et commune mal comprise : l'adresse est fausse avant la BAN
    "c'est au cinquante-trois rue de fontenay à vincent quatre-vingt-quatorze trois cents",
    "madame lefèvre",
    "ma chaudière affiche le code f28",
    "au dix rue de la paix à paris",
    "le zéro six trente-neuf quatre-vingt-dix-huit quarante et un vingt-sept",
]


class FausseBAN:
    def __init__(self) -> None:
        self.requetes: list[str] = []

    def __call__(self, requete: str) -> ResultatBAN | None:
        self.requetes.append(requete)
        if "fontenay" in requete:
            return ResultatBAN("53 bis Rue de Fontenay 94300 Vincennes", 0.93)
        if "paix" in requete:
            return ResultatBAN("10 Rue de la Paix 75002 Paris", 0.88)
        return None


def lire_csv(chemin: Path) -> list[dict[str, str]]:
    with chemin.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def execution(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path]:
    dossier = tmp_path_factory.mktemp("banc")
    corpus, sortie = dossier / "corpus", dossier / "sortie"
    generer_corpus(corpus)
    config = lire_config()
    simulation = replace(config.fournisseurs["simulation"], options={"textes": TEXTES})
    config = replace(config, fournisseurs={**config.fournisseurs, "simulation": simulation})
    asyncio.run(executer_banc(corpus, sortie, config, [simulation], acceleration=20))
    calculer_rapport(charger_corpus(corpus), sortie, config, FausseBAN(), corpus)
    return corpus, sortie


def test_sorties_produites(execution: tuple[Path, Path]) -> None:
    _, sortie = execution
    for nom in ("appels.csv", "enonces.csv", "entites.csv", "rapport.md"):
        assert (sortie / nom).exists()
    assert sorted(p.name for p in (sortie / "sessions" / "simulation").iterdir()) == [
        "C901.json",
        "C902.json",
    ]


def test_metriques_par_appel(execution: tuple[Path, Path]) -> None:
    _, sortie = execution
    appels = {ligne["id_appel"]: ligne for ligne in lire_csv(sortie / "appels.csv")}
    c901 = appels["C901"]
    assert c901["statut"] == "ok"
    assert c901["frequence_source_hz"] == "16000" and c901["reechantillonne"] == "oui"
    # référence C901 : 8 + 11 + 2 = 21 mots ; « bis » supprimé, « vincennes » → « vincent »
    assert (c901["mots_ref"], c901["substitutions"], c901["suppressions"]) == ("21", "1", "1")
    assert c901["insertions"] == "0"
    assert c901["adresse_erreurs"] == "1" and c901["adresse_entites_exactes"] == "0/1"
    assert c901["commune_erreurs"] == "1" and c901["cp_erreurs"] == "0"
    # l'adresse est fausse avant la BAN, juste après (le double de la BAN la corrige)
    assert c901["adresse_ok_avant_ban"] == "non"
    assert c901["adresse_ok_apres_ban"] == "oui"
    assert c901["adresse_ok_apres_ban_reference"] == "oui"
    assert c901["requete_ban"] == "53 rue de fontenay 94300 vincent"
    c902 = appels["C902"]
    assert c902["wer"] == "0.0"
    assert c902["adresse_ok_avant_ban"] == "oui"
    assert c902["tel_entites_exactes"] == "1/1"
    # pas de code postal dit : la BAN renvoie 75002, comparé au libellé attendu complet
    assert c902["adresse_ok_apres_ban"] == "oui"


def test_latences_presentes(execution: tuple[Path, Path]) -> None:
    """Bout en bout : chaque énoncé reçoit ses deux latences.

    L'exécution est accélérée 20 fois : 1 ms de retard de l'ordonnanceur y compte pour 20 ms,
    les valeurs dépendent donc de la charge de la machine (recette 1, m3). Leur calcul est
    vérifié sur des instants fixés dans ``test_latences_calculees_a_la_main``, et la cadence
    réelle dans ``test_audio_cadence.py``.
    """
    _, sortie = execution
    enonces = lire_csv(sortie / "enonces.csv")
    assert len(enonces) == 6  # 3 tours APP par appel, un énoncé chacun
    for e in enonces:
        assert int(e["latence_premier_mot_ms"]) >= 0
        assert int(e["latence_finale_ms"]) >= 0


def test_latences_calculees_a_la_main() -> None:
    """Instants fixés (s depuis t0) : aucune dépendance à l'horloge de la machine.

    Énoncé 1 : parole de 1,00 s à 3,00 s ; énoncé 2 : de 5,00 s à 6,00 s.
    - énoncé 1 : premier texte reçu à 1,25 s → 250 ms ; dernier final de la fenêtre
      [3,00 ; 5,00[ reçu à 3,42 s → 420 ms (le final de 2,50 s, avant la fin, ne compte pas) ;
    - énoncé 2 : le partiel de 5,30 s → 300 ms ; aucun final après 6,00 s → latence vide.
    """
    enonces = [
        {"debut_audio_s": 1.0, "fin_audio_s": 3.0, "debut_envoi_s": 1.0, "fin_envoi_s": 3.0},
        {"debut_audio_s": 5.0, "fin_audio_s": 6.0, "debut_envoi_s": 5.0, "fin_envoi_s": 6.0},
    ]
    evenements = [
        {"kind": "partiel", "texte": "", "recu_s": 1.10},
        {"kind": "partiel", "texte": "bon", "recu_s": 1.25},
        {"kind": "final", "texte": "bonjour", "recu_s": 2.50},
        {"kind": "final", "texte": "madame", "recu_s": 3.20},
        {"kind": "final", "texte": "merci", "recu_s": 3.42},
        {"kind": "complet", "texte": "bonjour madame merci", "recu_s": 4.00},
        {"kind": "partiel", "texte": "au", "recu_s": 5.30},
    ]
    lignes = latences(enonces, evenements)
    assert [(ligne["latence_premier_mot_ms"], ligne["latence_finale_ms"]) for ligne in lignes] == [
        (250, 420),
        (300, None),
    ]


def test_rapport_markdown(execution: tuple[Path, Path]) -> None:
    _, sortie = execution
    rapport = (sortie / "rapport.md").read_text(encoding="utf-8")
    assert "Corpus synthétique : ce rapport n'est pas une mesure de qualité" in rapport
    assert "Envoi accéléré" in rapport
    assert "| simulation | `simulation-1` | 2/2 |" in rapport


def test_rapport_reproductible(execution: tuple[Path, Path]) -> None:
    corpus, sortie = execution
    avant = {n: (sortie / n).read_bytes() for n in ("appels.csv", "rapport.md", "entites.csv")}
    calculer_rapport(charger_corpus(corpus), sortie, lire_config(), FausseBAN(), corpus)
    for nom, contenu in avant.items():
        assert (sortie / nom).read_bytes() == contenu


def test_ligne_de_commande(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    corpus = tmp_path / "corpus"
    assert main(["synthese", "--sortie", str(corpus)]) == 0
    assert main(["valider", "--corpus", str(corpus)]) == 0
    (corpus / "C901.ref.txt").write_text(
        (corpus / "C901.ref.txt")
        .read_text(encoding="utf-8")
        .replace("APP: Madame", "APP:  Madame"),
        encoding="utf-8",
    )
    assert main(["valider", "--corpus", str(corpus)]) == 1
    assert "C901.ref.txt:20" in capsys.readouterr().err


def test_cle_manquante_arrete_le_banc(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("DEEPGRAM_API_KEY", raising=False)
    corpus = tmp_path / "corpus"
    generer_corpus(corpus)
    code = main(
        [
            "executer",
            "--corpus",
            str(corpus),
            "--sortie",
            str(tmp_path / "s"),
            "--fournisseurs",
            "deepgram",
        ]
    )
    assert code == 1
    assert "DEEPGRAM_API_KEY" in capsys.readouterr().err


def test_configuration_des_fournisseurs() -> None:
    config = lire_config(CONFIG_PAR_DEFAUT)
    assert [f.nom for f in config.selection(None)] == ["mistral", "gladia", "deepgram"]
    modeles = {f.nom: f.modele for f in config.fournisseurs.values()}
    assert modeles["mistral"] == "voxtral-mini-transcribe-realtime-3"
    assert modeles["gladia"] == "solaria-1" and modeles["deepgram"] == "nova-3"
    assert config.fournisseurs["gladia"].options["region"] == "eu-west"
    texte = CONFIG_PAR_DEFAUT.read_text(encoding="utf-8")
    assert "API_KEY =" not in texte  # seulement des noms de variables


def test_core_n_importe_aucun_adaptateur() -> None:
    for fichier in (RACINE / "src" / "core").rglob("*.py"):
        arbre = ast.parse(fichier.read_text(encoding="utf-8"))
        for noeud in ast.walk(arbre):
            if isinstance(noeud, ast.Import):
                noms = [a.name for a in noeud.names]
            elif isinstance(noeud, ast.ImportFrom):
                noms = [noeud.module or ""]
            else:
                continue
            assert not any(n.startswith(("providers", "bench")) for n in noms), fichier


def test_le_banc_n_importe_pas_les_adaptateurs() -> None:
    """Ajouter un fournisseur ne touche pas au banc : il ne cite aucun adaptateur concret."""
    for fichier in (RACINE / "bench").glob("*.py"):
        texte = fichier.read_text(encoding="utf-8")
        for module in ("providers.stt.mistral", "providers.stt.gladia", "providers.stt.deepgram"):
            assert f"import {module}" not in texte and f"from {module}" not in texte, fichier


def test_jeton_masque_dans_les_erreurs() -> None:
    message = "InvalidURI: wss://api.gladia.io/v2/live?token=abc123-secret&x=1 refusée"
    assert (
        masquer_jetons(message) == "InvalidURI: wss://api.gladia.io/v2/live?token=***&x=1 refusée"
    )
