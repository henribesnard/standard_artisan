## Rapport de recette — P0-01 Socle du dépôt et choix techniques (cycle 2)

**Verdict : ACCEPTÉ**

Commit recetté : `e602493` · Environnement : 💻 poste local · Date : 2026-12-03

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | Resolved 106 packages, Audited 104 packages — OK |
| `uv run ruff format --check .` | 67 files already formatted — OK |
| `uv run ruff check .` | All checks passed — OK |
| `uv run mypy src` | Success: no issues found in 5 source files — OK |
| `uv run pytest -v` | 6 passed in 0.06s (agent, backoffice, bench, core, providers, web) — OK |
| `grep -R "import livekit\|mistralai\|gladia\|deepgram" src/core` | Aucun résultat — OK (core n'importe aucun SDK) |
| CI GitHub Actions (PR #3) | Job « Lint, format, typage, tests » : SUCCESS. Job « Tests des règles d'urgence » : **SUCCESS** |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | `uv sync` puis `uv run pytest` passent sur une machine vierge | OK | 104 paquets installés, 6 tests passés en 0.06s |
| 2 | `uv run ruff check .`, `uv run ruff format --check .` et `uv run mypy src` passent | OK | 67 fichiers formatés, all checks passed, no issues in 5 source files |
| 3 | Le workflow CI s'exécute sur la PR et est vert | OK | Les deux jobs (qualité + tests-urgences) sont SUCCESS (run `47150758284`, complétés le 2026-12-03 à 16:27 UTC) |
| 4 | L'ADR-0001 liste au moins deux options par choix structurant | OK | Langage : 3 options, organisation : 2 options, framework web : 3 options, orchestration : 2 options (`docs/decisions/ADR-0001-stack.md`) |
| 5 | Aucune fonctionnalité métier n'est codée | OK | Tous les `__init__.py` ne contiennent qu'un docstring, aucune logique métier |
| 6 | Les versions de LiveKit Agents et plugins sont vérifiées sur la documentation en vigueur | OK | Consultation PyPI du 3 décembre 2026 documentée dans l'ADR-0001 : livekit-agents 1.8.13, plugins 1.8.3, Silero 1.8.13 |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Aucun secret dans le diff ni l'historique. `.gitignore` exclut `.env`, `*.pem`, `*.key`, `credentials*.json`. `.env.example` ne contient que des noms de variables. |
| Invariants produit concernés | OK | Pas de code métier. L'architecture documentée (ARCHITECTURE.md) reprend correctement les invariants (annonce IA, urgences déterministes, abstraction fournisseurs, isolation de core/). |
| Périmètre respecté | OK | La correction ne touche que `.github/workflows/ci.yml` et `docs/rapports/P0-01.md`, tous deux dans le périmètre de la session. |
| README et ADR à jour | OK | README « tel qu'il sera après fusion » : P0-01 ✅ Fusionnée, P0-02/P0-06/P0-07 ⏳ Prête, P0-04 ⬜ À venir. ADR-0001 complet. |
| Résultats simulés signalés | OK | Aucun résultat simulé non signalé. |
| Rapport de session (`docs/rapports/P0-01.md`) | OK | Suit le modèle, section « Corrections après recette — Cycle 1 » ajoutée, incohérence sur `uv.lock` corrigée. |

### Défauts

Aucun défaut identifié.

### Vérification des corrections du cycle 1

| Défaut cycle 1 | Gravité | Corrigé | Vérification |
| --- | --- | --- | --- |
| Job CI `tests-urgences` échoue (exit code 5) | BLOQUANT | Oui | `.github/workflows/ci.yml:62` : commande `pytest -m urgences … \|\| [ $? -eq 5 ]`. La CI est verte (les deux jobs SUCCESS). La commande tolère le code 5 (aucun test collecté) mais échouera sur les codes 1-4 (échecs réels). |
| Rapport P0-01.md dit que `uv.lock` n'est pas commité | MINEUR | Oui | `docs/rapports/P0-01.md:46` : la phrase a été remplacée par une mention de la correction CI. La suite proposée « Ajouter le uv.lock » a été retirée. |

### Recette manuelle à faire par le fondateur avant fusion

- Aucune recette manuelle nécessaire pour cette session.

### Remarques non bloquantes

- L'avertissement `PytestDeprecationWarning` sur `asyncio_default_fixture_loop_scope` persiste. Déjà consigné dans les suites proposées du rapport P0-01.md.
- Le fichier `infra/.gitkeep` (signalé comme mineur au cycle 1) est un simple placeholder de répertoire, déjà mentionné dans la structure de l'ADR-0001. Aucune action requise.
