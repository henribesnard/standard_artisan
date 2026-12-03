# ADR-0001 — Stack technique et organisation du code

- **Statut :** Proposé
- **Date :** 2026-12-03
- **Session :** P0-01

## Contexte

Le projet standard_artisan est un standard téléphonique IA pour artisans du bâtiment. L'étude avant développement impose : orchestration voix via LiveKit Agents (Python), back-office PostgreSQL, fournisseurs STT / LLM / TTS interchangeables, hébergement dans l'UE, développement par un seul développeur assisté d'agents IA. Le dépôt ne contient pour l'instant que de la documentation. Il faut poser un socle minimal, outillé et testé, avant d'écrire la moindre fonctionnalité métier.

Contraintes structurantes issues de l'étude et des invariants (CLAUDE.md) :

- `src/core/` ne doit importer aucun SDK de fournisseur (interchangeabilité, tests rapides).
- Les urgences sont détectées par des règles déterministes, jamais par le LLM.
- Couche d'abstraction pour STT / TTS / LLM / SMS / e-mail / agenda.
- Aucun secret dans le dépôt.

## Options étudiées

### Langage et gestionnaire de paquets

| Option | Pour | Contre |
| --- | --- | --- |
| **Python 3.12 + uv** | LiveKit Agents est en Python ; uv est rapide, gère le lock, les groupes de dépendances, les envs virtuels ; Python 3.12 est stable et supporté par LiveKit (≥ 3.10) | uv est relativement récent (mais adopté largement en 2026) |
| Python 3.13 + uv | Dernières optimisations | Quelques bibliothèques peuvent manquer de roues ; gain marginal |
| Python 3.12 + Poetry | Écosystème mature | Plus lent que uv, résolution parfois capricieuse, moins bien intégré aux groupes optionnels |

**Choix : Python 3.12 + uv.** Python 3.12 offre le meilleur compromis stabilité / compatibilité pour l'écosystème LiveKit. uv est nettement plus rapide que Poetry et gère nativement les groupes de dépendances optionnels.

### Organisation du code

| Option | Pour | Contre |
| --- | --- | --- |
| **Mono-dépôt avec paquets sous `src/`** | Un seul dépôt, CI simple, refactoring facile pour un développeur seul | Risque de couplage si on ne discipline pas les imports |
| Multi-dépôts (agent, backoffice, web) | Isolation forte | Surcoût de CI, de versioning et de synchronisation disproportionné pour un développeur seul |

**Choix : mono-dépôt.** La discipline des imports (core n'importe aucun SDK externe) remplace l'isolation physique des dépôts.

### Structure des paquets

La fiche de session recommande la structure suivante, confirmée après analyse :

| Paquet | Rôle |
| --- | --- |
| `src/agent/` | Worker LiveKit Agents (orchestration voix, SIP, VAD) |
| `src/core/` | Logique métier pure (urgences, qualification, fiche) — aucune dépendance réseau |
| `src/providers/` | Interfaces (protocoles Python) STT / TTS / LLM / SMS / e-mail / agenda et adaptateurs |
| `src/backoffice/` | API FastAPI, SQLAlchemy 2, Alembic, PostgreSQL |
| `src/web/` | Application de l'artisan, rendu serveur (Jinja2 + HTMX), mobile d'abord |
| `bench/` | Banc d'essai STT (phase 0, hors src/) |
| `infra/` | Docker Compose et scripts de déploiement |

### Framework web pour l'application artisan

| Option | Pour | Contre |
| --- | --- | --- |
| **FastAPI + Jinja2 + HTMX** | Même framework que le backoffice (une seule compétence), rendu serveur léger, mobile d'abord sans SPA, peu de JS | Moins riche en interactions côté client qu'une SPA |
| FastAPI + React/Vue SPA | Interactions riches | Deux stacks (Python + JS), build frontend, surcoût pour un seul développeur, SEO plus complexe |
| Django + HTMX | Batteries incluses (admin, ORM, auth) | Deux ORM (Django + SQLAlchemy), conventions différentes du reste du projet |

**Choix : FastAPI + Jinja2 + HTMX.** Cohérence avec le backoffice (FastAPI partout), rendu serveur adapté au mobile, complexité minimale. L'application artisan est un tableau de bord simple, pas une SPA riche.

### Framework d'orchestration voix

| Option | Pour | Contre |
| --- | --- | --- |
| **LiveKit Agents** | Support SIP natif, gestion DTMF, interruption vocale, plugins STT/TTS/LLM, Apache-2.0, adopté par l'étude | Limite d'appels simultanés en offre Cloud (passage à l'auto-hébergement prévu) |
| Pipecat | BSD-2, léger | Pas de support SIP natif, moins de plugins, communauté plus petite |

**Choix : LiveKit Agents**, conformément à l'étude. L'auto-hébergement est prévu dès les premiers clients (ADR-0005, session P1-01).

### Versions LiveKit vérifiées

Consultation PyPI le 3 décembre 2026 :

| Paquet | Version stable | Pré-version |
| --- | --- | --- |
| `livekit-agents` | 1.8.13 | 2.0.0b2 |
| `livekit-plugins-silero` (VAD) | 1.8.13 | 2.0.0b2 |
| `livekit-plugins-mistralai` | 1.8.3 | — |
| `livekit-plugins-deepgram` | 1.8.3 | — |

Python supporté par LiveKit Agents : ≥ 3.10, < 3.15.

**Choix : versions stables 1.8.x.** La branche 2.0 est en bêta ; on ne l'adopte pas avant sa stabilisation.

## Décision

Le socle technique retenu est :

- **Python 3.12**, gestionnaire **uv**, mono-dépôt.
- **LiveKit Agents 1.8.x** pour l'orchestration voix.
- **FastAPI** pour le backoffice et l'application web (Jinja2 + HTMX pour le rendu).
- **SQLAlchemy 2 + Alembic + PostgreSQL** pour la persistance.
- **Ruff** (lint + format), **mypy** (typage), **pytest + pytest-asyncio** (tests).
- Structure : `src/agent/`, `src/core/`, `src/providers/`, `src/backoffice/`, `src/web/`, `bench/`, `infra/`.
- `src/core/` ne dépend d'aucun SDK externe : les fournisseurs sont interchangeables via des interfaces définies dans `src/providers/`.

## Conséquences

- Toutes les sessions de code suivantes partent de ce socle.
- Changer de fournisseur STT / TTS / LLM revient à écrire un nouvel adaptateur dans `src/providers/` sans toucher `src/core/`.
- Si LiveKit 2.0 se stabilise et apporte des gains significatifs, un ADR de migration sera ouvert (signal : publication de la version stable et migration documentée).
- Le passage de LiveKit Cloud à l'auto-hébergement est prévu en P1-01 (ADR-0005).

## Preuves

- [PyPI livekit-agents](https://pypi.org/project/livekit-agents/) — consulté le 3 décembre 2026.
- [PyPI livekit-plugins-mistralai](https://pypi.org/project/livekit-plugins-mistralai/) — consulté le 3 décembre 2026.
- [PyPI livekit-plugins-deepgram](https://pypi.org/project/livekit-plugins-deepgram/) — consulté le 3 décembre 2026.
- [PyPI livekit-plugins-silero](https://pypi.org/project/livekit-plugins-silero/) — consulté le 3 décembre 2026.
- [Étude avant développement](../etude/etude-avant-developpement.md) — section Architecture technique.
