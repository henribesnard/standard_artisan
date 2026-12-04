"""Ligne de commande du banc d'essai STT.

Exemples (depuis la racine du dépôt) ::

    uv run python -m bench synthese --sortie /tmp/corpus-synthetique
    uv run python -m bench valider --corpus /chemin/du/corpus
    uv run python -m bench executer --corpus /chemin/du/corpus --sortie /chemin/des/resultats
    uv run python -m bench rapport --corpus /chemin/du/corpus --sortie /chemin/des/resultats

``executer`` envoie chaque appel à cadence réelle à chaque fournisseur actif de la
configuration, enregistre les sessions, puis calcule le rapport. ``rapport`` le recalcule à
partir des sessions enregistrées, sans rappeler les fournisseurs.
"""

from __future__ import annotations

import argparse
import asyncio
import logging
import sys
from pathlib import Path

from bench.ban import GeocodeurBAN
from bench.config import CONFIG_PAR_DEFAUT, ConfigBanc, lire_config
from bench.execution import charger_corpus, executer_banc
from bench.manifeste import ManifesteInvalide
from bench.rapport import calculer_rapport
from bench.reference import ReferenceInvalide
from bench.synthese import generer_corpus
from providers.stt.base import CleManquante


def _geocodeur(args: argparse.Namespace, config: ConfigBanc, sortie: Path) -> GeocodeurBAN | None:
    if args.sans_ban:
        return None
    return GeocodeurBAN(
        config.ban_url, config.ban_index, sortie / "cache_ban.json", config.ban_pause_s
    )


def _rapport(args: argparse.Namespace, config: ConfigBanc) -> int:
    appels = charger_corpus(args.corpus)
    analyses = calculer_rapport(
        appels, args.sortie, config, _geocodeur(args, config, args.sortie), args.corpus
    )
    print(f"{len(analyses)} session(s) analysée(s) ; rapport : {args.sortie / 'rapport.md'}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m bench", description="Banc d'essai STT")
    parser.add_argument("--config", type=Path, default=CONFIG_PAR_DEFAUT)
    parser.add_argument("-v", "--verbeux", action="store_true")
    sous = parser.add_subparsers(dest="commande", required=True)

    p = sous.add_parser("synthese", help="générer le mini-corpus synthétique")
    p.add_argument("--sortie", type=Path, required=True)
    p.add_argument("--voix", choices=("signal", "espeak"), default="signal")

    p = sous.add_parser("valider", help="valider le manifeste et les références")
    p.add_argument("--corpus", type=Path, required=True)

    for nom, aide in (
        ("executer", "transcrire le corpus et produire les sorties"),
        ("rapport", "recalculer les sorties à partir des sessions enregistrées"),
    ):
        p = sous.add_parser(nom, help=aide)
        p.add_argument("--corpus", type=Path, required=True)
        p.add_argument("--sortie", type=Path, required=True)
        p.add_argument("--sans-ban", action="store_true", help="ne pas interroger la BAN")
        if nom == "executer":
            p.add_argument(
                "--fournisseurs",
                help="liste séparée par des virgules (défaut : fournisseurs actifs)",
            )

    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbeux else logging.WARNING,
        format="%(levelname)s %(name)s : %(message)s",
    )
    config = lire_config(args.config)
    try:
        if args.commande == "synthese":
            ids = generer_corpus(args.sortie, args.voix)
            print(f"Corpus synthétique écrit dans {args.sortie} : {', '.join(ids)}")
            return 0
        if args.commande == "valider":
            appels = charger_corpus(args.corpus)
            print(f"{len(appels)} appel(s) valide(s) dans {args.corpus}")
            return 0
        if args.commande == "executer":
            noms = args.fournisseurs.split(",") if args.fournisseurs else None
            fournisseurs = config.selection(noms)
            if not fournisseurs:
                print("Aucun fournisseur sélectionné.", file=sys.stderr)
                return 2
            args.sortie.mkdir(parents=True, exist_ok=True)
            asyncio.run(executer_banc(args.corpus, args.sortie, config, fournisseurs))
            return _rapport(args, config)
        return _rapport(args, config)
    except (ReferenceInvalide, ManifesteInvalide, CleManquante, ValueError, OSError) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
