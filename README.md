# Standard artisan

Standard téléphonique IA pour artisans du bâtiment : quand l'artisan ne décroche pas, l'appel est renvoyé vers un numéro 09 de la plateforme. Un agent vocal s'annonce comme assistant virtuel, détecte les urgences par règles fixes, qualifie la demande (travaux, adresse vérifiée, créneau), pose un rendez-vous de devis et envoie une fiche à l'artisan.

Le dossier de référence est l'[étude avant développement](docs/etude/etude-avant-developpement.md).

> **Ce dépôt est piloté par sessions d'agents.** Chaque session a un fichier de prompt dans [`prompts/sessions/`](prompts/sessions/), produit une pull request, et n'est fusionnée qu'après une **recette par un agent distinct** ([processus](docs/PROCESSUS.md)).
>
> **État réel en temps réel, y compris les branches et PR non fusionnées : [ROADMAP.md](ROADMAP.md).** Le tableau ci-dessous décrit l'état de `main`.

---

## 📍 Où en est-on ?

| | |
| --- | --- |
| **Phase en cours** | Phase 0 — Tests de risque (S1-S3) |
| **Étape actuelle** | Spécifications fonctionnelles et scripts d'urgence rédigés (`P0-02`) ; kits de la phase 0 livrés : renvoi d'appel (`P0-06`), entretiens artisans et partenariats éditeurs (`P0-07`), corpus d'appels de test (`P0-03` : 50 scénarios, procédure d'enregistrement, format d'annotation, consentement, dans [docs/corpus/](docs/corpus/)) ; outil du banc d'essai STT (`P0-04` : adaptateurs Mistral, Gladia, Deepgram, métriques, rapport, dans [bench/](bench/) et la [procédure d'exécution](docs/resultats/banc-stt/FORMAT.md)). Le fondateur peut enregistrer le corpus (`H-04`) avec la [procédure](docs/corpus/procedure-enregistrement.md) |
| **Étape suivante** | Exécuter `H-01` (comptes Gladia et Deepgram) et `H-04` (corpus : compte Twilio, consentements, 30 à 50 appels), `H-03` (SIM) puis `H-05` (tests de renvoi), `H-06` (15 entretiens) et `H-07` (contacts éditeurs). Envoyer le dossier juriste (`H-08`). Puis lancer `P0-05` (💻, banc STT sur le corpus réel) |
| **À lancer en parallèle par le fondateur** | `H-02` Commander le numéro 09 + trunk SIP (délai de validation de plusieurs jours), `H-01` Créer les comptes Gladia et Deepgram, `H-03` Acheter les cartes SIM de test |
| **Prochaine porte** | Porte 0 : taux d'erreur sur les adresses < 10 % après BAN, renvoi fonctionnel chez ≥ 3 opérateurs sur 4 |

**Quoi faire avant la session suivante :** section « Prochaine étape » de [ROADMAP.md](ROADMAP.md).

**Comment reprendre le travail :** prends la première session « ⏳ Prête » du tableau ci-dessous, ouvre son fichier, vérifie l'environnement et les clés demandés, puis colle le bloc « Prompt à lancer » dans une nouvelle session d'agent. Sur le poste local, utilise d'abord le [prompt de démarrage](prompts/DEMARRAGE_POSTE.md). Le détail est dans [`prompts/README.md`](prompts/README.md). Ce qui a été fait, session par session, est dans [`docs/rapports/`](docs/rapports/).

---

## 🗺️ Tableau de bord des sessions

Légende des statuts : ✅ Fusionnée · 🔍 En recette · 🚧 En cours · ⏳ Prête (dépendances satisfaites) · 🔒 Bloquée (attend une session ou une tâche manuelle) · ⬜ À venir

Légende des environnements : ☁️ session cloud · 💻 poste local du fondateur · 📱 téléphone réel · 👤 action humaine. Voir [ENVIRONNEMENTS.md](docs/ENVIRONNEMENTS.md).

### Phase 0 — Tests de risque (S1-S3)

| ID | Session | Env. | Clés / comptes | Dépend de | Statut | PR |
| --- | --- | --- | --- | --- | --- | --- |
| P-00 | [Planification des sessions](docs/ROADMAP.md) | ☁️ | aucune | — | ✅ Fusionnée | #1 |
| P-01 | [Rapports de fin de session et démarrage au poste](docs/rapports/P-01.md) | ☁️ | aucune | P-00 | ✅ Fusionnée | #2 |
| P-02 | [Journal de suivi commun (ROADMAP.md)](ROADMAP.md) | ☁️ | aucune | P-01 | ✅ Fusionnée | #4 |
| P-03 | [Ordre de réconciliation du journal et droits de la recette](docs/rapports/P-03.md) | ☁️ | aucune | P-02 | ✅ Fusionnée | #5 |
| P-04 | [Dossier .claude ignoré et vérification du dépôt propre](docs/rapports/P-04.md) | ☁️ | aucune | P-03 | ✅ Fusionnée | #6 |
| P-05 | [Prochaine étape dans le journal de suivi](docs/rapports/P-05.md) | ☁️ | aucune | P-02 | ✅ Fusionnée | #14 |
| P0-01 | [Socle du dépôt et choix techniques](prompts/sessions/P0-01-socle-depot.md) | ☁️ ou 💻 | aucune | P-00 | ✅ Fusionnée | #3 |
| P0-02 | [Spécifications fonctionnelles et scripts d'appel](docs/rapports/P0-02.md) | ☁️ | aucune | P-00 | ✅ Fusionnée | #7 |
| P0-03 | [Kit du corpus d'appels de test](docs/rapports/P0-03.md) | ☁️ | aucune | P0-02 | ✅ Fusionnée | #10 |
| P0-04 | [Banc d'essai STT : outillage](docs/rapports/P0-04.md) | ☁️ | Mistral, Gladia, Deepgram (toutes facultatives) | P0-01, P0-03 | ✅ Fusionnée | #12 |
| P0-05 | [Banc d'essai STT : exécution et décision](prompts/sessions/P0-05-banc-stt-execution.md) | 💻 | Mistral, Gladia, Deepgram | P0-04, H-01, H-04 | 🔒 Bloquée (H-01, H-04) | |
| P0-06 | [Kit de la matrice de renvoi d'appel](docs/rapports/P0-06.md) | 💻 | aucune | P-00 | ✅ Fusionnée | #8 |
| P0-07 | [Kit entretiens artisans et partenariats éditeurs](docs/rapports/P0-07.md) | ☁️ | aucune | P-00 | ✅ Fusionnée | #9 |
| P0-08 | [Revue de la porte 0](prompts/sessions/P0-08-revue-porte-0.md) | ☁️ | aucune | P0-05, P0-06, P0-07, H-02, H-05, H-06, H-07 | ⬜ À venir | |

### Phase 1 — MVP (S4-S10)

| ID | Session | Env. | Clés / comptes | Dépend de | Statut | PR |
| --- | --- | --- | --- | --- | --- | --- |
| P1-01 | [Infrastructure VPS (LiveKit, SIP, Postgres)](prompts/sessions/P1-01-infrastructure-vps.md) | ☁️ puis 💻 | accès SSH VPS, DNS | P0-08, H-09 | ⬜ À venir | |
| P1-02 | [Raccordement du trunk SIP et agent écho](prompts/sessions/P1-02-trunk-sip-agent-echo.md) | 💻 + 📱 | trunk SIP, LiveKit | P1-01, H-02 | ⬜ À venir | |
| P1-03 | [Back-office : données, API, rétention](prompts/sessions/P1-03-back-office-donnees-api.md) | ☁️ | aucune | P0-08 | ⬜ À venir | |
| P1-04 | [Pipeline vocal multi-fournisseurs et latence](prompts/sessions/P1-04-pipeline-vocal.md) | ☁️ puis 💻 + 📱 | Mistral, STT retenu, LiveKit | P1-02, P0-05 | ⬜ À venir | |
| P1-05 | [Règles d'urgence déterministes](prompts/sessions/P1-05-urgences.md) | ☁️ | aucune (Brevo en option) | P1-04, P0-02 | ⬜ À venir | |
| P1-06 | [Qualification, adresse BAN et fiche](prompts/sessions/P1-06-qualification-fiche.md) | ☁️ | Mistral | P1-03, P1-04, P1-07 | ⬜ À venir | |
| P1-07 | [Agenda : Google et créneaux types](prompts/sessions/P1-07-agenda.md) | ☁️ puis 💻 | Google OAuth | P1-03, H-11 | ⬜ À venir | |
| P1-08 | [SMS, e-mail et sortie universelle](prompts/sessions/P1-08-sms-email-exports.md) | ☁️ | Brevo | P1-03, P0-08, H-10 | ⬜ À venir | |
| P1-09 | [Page d'envoi de photos](prompts/sessions/P1-09-page-photos.md) | ☁️ | aucune | P1-03, P1-08 | ⬜ À venir | |
| P1-10 | [Application web de l'artisan](prompts/sessions/P1-10-application-web.md) | ☁️ | aucune | P1-03, P1-07 | ⬜ À venir | |
| P1-11 | [Assistant d'activation du renvoi et messagerie de secours](prompts/sessions/P1-11-assistant-renvoi.md) | ☁️ puis 📱 | trunk SIP, LiveKit | P1-10, P0-08 | ⬜ À venir | |
| P1-12 | [Observabilité, indicateurs et anti-fraude](prompts/sessions/P1-12-observabilite-kpi.md) | ☁️ | aucune | P1-06 | ⬜ À venir | |
| P1-13 | [Recette bout en bout et mise en production pilote](prompts/sessions/P1-13-recette-e2e-production.md) | 💻 + 📱 | toutes | P1-05 à P1-12, H-08, H-12 | ⬜ À venir | |
| P1-14 | [Pilote 10 artisans et revue de la porte MVP](prompts/sessions/P1-14-pilote-porte-mvp.md) | ☁️ + 👤 | aucune | P1-13, H-06, H-12 | ⬜ À venir | |

### Tâches manuelles du fondateur

Les tâches `H-xx` ne peuvent pas être faites par un agent (téléphone, cartes SIM, entretiens, achats, signatures). Liste complète, ordre et statut : [docs/TACHES_MANUELLES.md](docs/TACHES_MANUELLES.md).

---

## 🚀 Démarrer en local

Prérequis : Python 3.12+, [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
# Cloner le dépôt
git clone https://github.com/henribesnard/standard_artisan.git
cd standard_artisan

# Installer les dépendances (dev + tous les extras)
uv sync --all-extras

# Vérifier le format et le lint
uv run ruff format --check .
uv run ruff check .

# Vérifier le typage
uv run mypy src

# Lancer les tests
uv run pytest
```

---

## 📚 Documentation

| Document | Contenu |
| --- | --- |
| [ROADMAP.md](ROADMAP.md) | **État réel du projet et journal de toutes les passes** (développement, recette, correction, fusion), tenu par chaque agent |
| [docs/corpus/](docs/corpus/) | **Kit du corpus d'appels de test** : 50 scénarios, procédure d'enregistrement, guide et format d'annotation, consentement ; modèle de manifeste dans [bench/corpus_template/](bench/corpus_template/) |
| [docs/specs/](docs/specs/) | **Spécifications fonctionnelles V1** : parcours d'appel, intentions, qualification, urgences, accueil RGPD, fiche type, critères MVP, dossier juriste |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | Architecture technique, schéma du parcours d'un appel, composants |
| [docs/ROADMAP.md](docs/ROADMAP.md) | Plan : phases, portes de passage, enchaînement des sessions, parallélisme |
| [docs/PROCESSUS.md](docs/PROCESSUS.md) | Cycle d'une session, recette par un agent distinct, règles de fusion, mise à jour du statut |
| [docs/ENVIRONNEMENTS.md](docs/ENVIRONNEMENTS.md) | Cloud, poste, téléphone ; catalogue des clés API et comptes ; domaines réseau |
| [docs/TACHES_MANUELLES.md](docs/TACHES_MANUELLES.md) | Ce que le fondateur doit faire lui-même, et quand |
| [docs/decisions/](docs/decisions/) | Décisions d'architecture (ADR) |
| [docs/portes/](docs/portes/) | Comptes rendus des portes de passage (GO / NO GO) |
| [docs/resultats/](docs/resultats/) | Résultats des tests terrain (renvoi, entretiens, banc STT) |
| [docs/rapports/](docs/rapports/) | **Rapports de fin de session et de recette** : le journal de suivi du projet |
| [prompts/DEMARRAGE_POSTE.md](prompts/DEMARRAGE_POSTE.md) | Lancer une session sur le poste local (prérequis, synchronisation, prompt de démarrage) |
| [prompts/](prompts/) | Un prompt par session d'agent, plus le prompt de recette |
| [CLAUDE.md](CLAUDE.md) | Règles permanentes lues par chaque agent |

## 🔐 Règle absolue

Aucun secret (clé API, mot de passe SIP, jeton OAuth, clé SSH) n'est jamais commité. Les secrets vont dans les paramètres de l'environnement cloud ou dans un `.env` local non versionné. Voir [`.env.example`](.env.example).
