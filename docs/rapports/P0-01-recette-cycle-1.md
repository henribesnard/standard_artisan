## Rapport de recette — P0-01 Socle du dépôt et choix techniques (cycle 1)

**Verdict : À CORRIGER**

Commit recetté : `b89b3ca` · Environnement : 💻 poste local · Date : 2026-12-03

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | Resolved 106 packages, Audited 104 packages — OK |
| `uv run ruff format --check .` | 66 files already formatted — OK |
| `uv run ruff check .` | All checks passed — OK |
| `uv run mypy src` | Success: no issues found in 5 source files — OK |
| `uv run pytest -v` | 6 passed in 0.07s (agent, backoffice, bench, core, providers, web) — OK |
| `uv run pytest -m urgences --no-header -q` | 6 deselected in 0.03s — exit code **5** (aucun test collecté) — **KO** |
| `grep -R "import livekit\|mistralai\|gladia\|deepgram" src/core` | Aucun résultat — OK (core n'importe aucun SDK) |
| CI GitHub Actions (PR #3) | Job « Lint, format, typage, tests » : SUCCESS. Job « Tests des règles d'urgence » : **FAILURE** (exit code 5) |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | `uv sync` puis `uv run pytest` passent sur une machine vierge | OK | 104 paquets installés, 6 tests passés en 0.07s |
| 2 | `uv run ruff check .`, `uv run ruff format --check .` et `uv run mypy src` passent | OK | 66 fichiers formatés, all checks passed, no issues in 5 source files |
| 3 | Le workflow CI s'exécute sur la PR et est vert | **KO** | Le job `tests-urgences` échoue (exit code 5 : aucun test marqué `urgences` collecté par pytest) |
| 4 | L'ADR-0001 liste au moins deux options par choix structurant | OK | Langage : 3 options, organisation : 2 options, framework web : 3 options, orchestration : 2 options (`docs/decisions/ADR-0001-stack.md`) |
| 5 | Aucune fonctionnalité métier n'est codée | OK | Tous les `__init__.py` ne contiennent qu'un docstring, aucune logique métier |
| 6 | Les versions de LiveKit Agents et plugins sont vérifiées sur la documentation en vigueur | OK | Consultation PyPI du 3 décembre 2026 documentée dans l'ADR-0001 : livekit-agents 1.8.13, plugins 1.8.3, Silero 1.8.13 |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | `grep` sur le diff et l'historique des commits : aucun secret. `.gitignore` exclut `.env`, `*.pem`, `*.key`, `credentials*.json`. `.env.example` ne contient que des noms de variables sans valeur. |
| Invariants produit concernés | OK | Pas de code métier dans cette PR, les invariants ne sont pas directement sollicités. L'architecture documentée (ARCHITECTURE.md) reprend correctement les invariants (annonce IA, urgences déterministes, abstraction fournisseurs, isolation de core/). |
| Périmètre respecté | OK (mineur) | Tous les fichiers sont dans le périmètre (`pyproject.toml`, `uv.lock`, `src/`, `tests/`, `.github/workflows/`, `docs/ARCHITECTURE.md`, `docs/decisions/ADR-0001-*.md`, `README.md`). Seul `infra/.gitkeep` est hors périmètre strict mais mentionné dans la structure de l'ADR et c'est un simple placeholder — MINEUR. |
| README et ADR à jour | OK | README mis à jour « tel qu'il sera après fusion » : P0-01 marqué ✅ Fusionnée, sessions P0-02/P0-06/P0-07 marquées ⏳ Prête, P0-04 reste ⬜ À venir (dépend aussi de P0-03). Section « Où en est-on ? » cohérente. ADR-0001 complet et bien structuré. |
| Résultats simulés signalés | OK | Le rapport mentionne que la CI sera « à vérifier après le push ». Aucun résultat simulé non signalé. |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| BLOQUANT | Le job CI `tests-urgences` échoue : `pytest -m urgences` retourne le code 5 (aucun test collecté) quand aucun test n'est marqué `urgences`, ce que GitHub Actions interprète comme un échec. Le critère d'acceptation n° 3 (« CI verte ») n'est pas rempli. | `.github/workflows/ci.yml:60` | Ajouter `\|\| true` à la commande ou utiliser l'option `continue-on-error: true` sur le step, afin que l'absence de tests marqués `urgences` ne fasse pas échouer le job. Le job deviendra réellement bloquant en P1-05 quand les tests d'urgence existeront. |
| MINEUR | Le rapport P0-01.md dit « Le `uv.lock` n'est pas commité dans cette PR » alors que le commit `b89b3ca` l'ajoute. Le rapport n'a pas été mis à jour après cet ajout. | `docs/rapports/P0-01.md:46` | Supprimer ou corriger cette phrase dans la section « Écarts, limites et résultats simulés ». |

### Recette manuelle à faire par le fondateur avant fusion

- Aucune recette manuelle nécessaire pour cette session.

### Remarques non bloquantes

- Un avertissement `PytestDeprecationWarning` apparaît à propos de `asyncio_default_fixture_loop_scope` non défini. Ajouter `asyncio_default_fixture_loop_scope = "function"` dans `[tool.pytest.ini_options]` du `pyproject.toml` le supprimerait. Suite proposée possible.
- Le fichier `infra/.gitkeep` est un ajout minime hors périmètre strict, à formaliser si besoin dans une suite.
