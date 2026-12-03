# P0-01 — Socle du dépôt et choix techniques

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S1 |
| **Environnement** | ☁️ Session cloud ou 💻 poste local (démarrage : [DEMARRAGE_POSTE.md](../DEMARRAGE_POSTE.md)) |
| **Clés API** | Aucune |
| **Domaines réseau** | Gestionnaires de paquets (PyPI), `docs.livekit.io` pour vérifier les versions |
| **Dépend de** | P-00 (planification fusionnée) |
| **Tâches manuelles prérequises** | Aucune |
| **Débloque** | P0-04, puis tout le code de la phase 1 |
| **Branche** | `session/P0-01-socle` |
| **Périmètre de fichiers** | `pyproject.toml`, `uv.lock`, `src/` (squelettes vides), `tests/`, `.github/workflows/`, `docs/ARCHITECTURE.md`, `docs/decisions/ADR-0001-*.md`, `README.md` |

## Contexte

Le dépôt ne contient que de la documentation. L'étude impose : LiveKit Agents (Python) pour l'orchestration voix, Postgres pour le back-office, fournisseurs STT / LLM / TTS interchangeables, hébergement dans l'UE, un seul développeur. Il faut un socle simple, outillé et testé avant d'écrire la moindre fonctionnalité.

## Objectif

Poser l'organisation du code, l'outillage qualité et la CI, et consigner la stack dans l'ADR-0001.

## Livrables

1. **ADR-0001 Stack et organisation du code.** Recommandation par défaut, à confirmer ou amender avec justification :
   - Python 3.12, gestionnaire `uv`, mono-dépôt ;
   - `src/agent/` : worker LiveKit Agents (voix) ;
   - `src/core/` : logique métier pure (urgences, qualification, fiche), sans dépendance réseau ;
   - `src/providers/` : interfaces STT / TTS / LLM / SMS / e-mail / agenda et leurs adaptateurs ;
   - `src/backoffice/` : FastAPI, SQLAlchemy 2, Alembic, Postgres ;
   - `src/web/` : application de l'artisan en rendu serveur (Jinja2 + HTMX), mobile d'abord ;
   - `bench/` : banc d'essai STT (phase 0) ;
   - `infra/` : Docker Compose et scripts de déploiement.
2. `pyproject.toml` avec groupes de dépendances (dev, agent, backoffice, bench), `ruff`, `mypy`, `pytest`, `pytest-asyncio`.
3. Squelettes de paquets vides avec un test de fumée chacun.
4. **CI GitHub Actions** : lint, format, typage, tests ; job séparé `tests-urgences` prévu (vide pour l'instant) qui deviendra bloquant en P1-05 ; marqueur `pytest -m integration` exclu par défaut.
5. `docs/ARCHITECTURE.md` : schéma (mermaid) du parcours d'un appel et des composants, en reprenant l'étude.
6. Mise à jour du README (section « Démarrer en local » : commandes d'installation et de test).

## Critères d'acceptation

- [ ] `uv sync` puis `uv run pytest` passent sur une machine vierge.
- [ ] `uv run ruff check .`, `uv run ruff format --check .` et `uv run mypy src` passent.
- [ ] Le workflow CI s'exécute sur la PR et est vert.
- [ ] L'ADR-0001 liste au moins deux options par choix structurant (framework web, rendu de l'application) avec la raison du choix.
- [ ] Aucune fonctionnalité métier n'est codée (hors périmètre).
- [ ] Les versions de LiveKit Agents et des plugins citées ont été vérifiées sur la documentation en vigueur (date indiquée dans l'ADR).

## Points de vigilance

- Garder le socle minimal : pas d'abstraction spéculative.
- `src/core/` ne doit importer aucun SDK de fournisseur : c'est ce qui rend les fournisseurs interchangeables et les tests rapides.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-01 — Socle du dépôt et choix techniques.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/etude/etude-avant-developpement.md (section Architecture technique), puis prompts/sessions/P0-01-socle-depot.md en entier : c'est ton cahier des charges.
2. Vérifie que P-00 est fusionnée. Sinon, arrête-toi et signale-le.
3. Vérifie sur la documentation en vigueur les versions de LiveKit Agents et de ses plugins (mistralai, gladia, deepgram) et la version de Python supportée. Note la date de consultation.
4. Rédige docs/decisions/ADR-0001-stack.md, en partant de la recommandation de la fiche et en la confirmant ou l'amendant avec justification.
5. Crée le socle (pyproject, squelettes, tests de fumée, CI) et docs/ARCHITECTURE.md. Reste dans le périmètre de fichiers de la fiche.
6. Fais passer lint, format, typage et tests en local.
7. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-01.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-01 ✅, P0-04 ⏳ si ses autres dépendances sont satisfaites), PR vers main avec le modèle, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Cloner dans un dossier neuf, exécuter exactement les commandes du README.
- Vérifier que `src/core/` n'importe aucun SDK externe (`grep -R "import livekit\|mistralai\|gladia\|deepgram" src/core` doit être vide).
- Vérifier que la CI de la PR est verte et que le job `tests-urgences` existe.
