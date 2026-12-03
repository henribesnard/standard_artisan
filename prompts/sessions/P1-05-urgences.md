# P1-05 — Règles d'urgence déterministes

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S6 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune pour les tests. `BREVO_API_KEY` facultative pour un essai réel de l'alerte (sinon double) |
| **Domaines réseau** | `api.brevo.com` si essai réel |
| **Dépend de** | P1-04, P0-02 (`urgences.yaml`, script) |
| **Tâches manuelles prérequises** | **H-08** n'est pas bloquant pour coder, mais le script reste marqué « non validé » tant que le juriste n'a pas relu ; il est **bloquant pour P1-13** |
| **Débloque** | P1-13 |
| **Branche** | `session/P1-05-urgences` |
| **Périmètre de fichiers** | `src/core/urgences/`, intégration minimale dans `src/agent/`, `tests/urgences/`, `.github/workflows/` (job `tests-urgences`), `README.md` |

## Contexte

Invariant n°2 : les urgences (gaz, CO, fumée, électricité) sont détectées par des **règles déterministes**, jamais par le modèle de langage, et déclenchent un **script fixe**. Exigences de l'étude : script validé par un juriste, SMS de consignes, alerte immédiate à l'artisan, journalisation, tests automatiques avant chaque déploiement. Critère MVP : **0 urgence mal orientée**.

## Objectif

Un module pur (`src/core/urgences/`) qui analyse chaque transcription partielle et finale, et un branchement dans l'agent qui coupe la conversation LLM et joue le script dès qu'une règle se déclenche.

## Livrables

1. Moteur de règles sur `urgences.yaml` : normalisation (accents, casse, chiffres), expressions et variantes orales, tolérance aux erreurs de transcription courantes (liste issue du banc STT), règles de négation limitées et documentées (« pas d'odeur de gaz » ne doit **pas** désactiver la sécurité si le doute existe : en cas de doute, on déclenche).
2. Branchement dans l'agent : analyse **avant** l'appel au LLM sur chaque segment ; si déclenchement, le LLM n'est plus sollicité, le script est joué mot pour mot, puis :
   - alerte immédiate à l'artisan (SMS et e-mail via l'interface de notification ; double si P1-08 n'est pas fusionnée) ;
   - SMS de consignes à l'appelant si le numéro est disponible ;
   - écriture d'un `evenement_urgence` (back-office).
3. Suite de tests **bloquante** en CI (job `tests-urgences`) :
   - toutes les expressions de `urgences.yaml` et leurs variantes déclenchent ;
   - un corpus de phrases « pièges » non urgentes ne déclenche pas (mesurer, sans bloquer, le taux de faux positifs) ;
   - le texte prononcé est strictement égal au script de référence ;
   - le LLM n'est jamais appelé après déclenchement (test avec double qui échoue s'il est appelé).
4. Marque « Script non validé par le juriste » dans la configuration tant que H-08 n'est pas fait ; le déploiement en production (P1-13) refuse de démarrer avec cette marque.

## Critères d'acceptation

- [ ] 100 % des expressions et variantes déclenchent (test bloquant).
- [ ] Le job CI `tests-urgences` est requis et échoue si une seule expression ne déclenche plus.
- [ ] La tolérance « aucun test collecté » posée en P0-01 (`|| [ $? -eq 5 ]` dans `.github/workflows/ci.yml`) est **retirée** : le job échoue s'il ne trouve aucun test d'urgence.
- [ ] Le module `src/core/urgences/` n'importe aucun SDK externe ni le client LLM.
- [ ] Le taux de faux positifs sur le corpus pièges est mesuré et publié dans la PR.
- [ ] La garde « script non validé » empêche le démarrage en mode production.

## Points de vigilance

- Asymétrie des erreurs : un faux positif coûte une minute d'appel, un faux négatif peut coûter une vie. Dans le doute, déclencher.
- Ne pas laisser le LLM reformuler le script.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-05 — Règles d'urgence déterministes.

1. Lis CLAUDE.md (invariants 2 et 3) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/specs/urgences.md et urgences.yaml, docs/resultats/banc-stt/rapport.md (erreurs de transcription typiques), le code de src/agent/, puis prompts/sessions/P1-05-urgences.md en entier.
2. Vérifie que P1-04 est fusionnée.
3. Implémente le moteur de règles pur dans src/core/urgences/, puis le branchement dans l'agent, l'alerte, la journalisation et la garde « script non validé ».
4. Écris la suite de tests bloquante et branche-la sur le job CI tests-urgences, en retirant la tolérance du code 5 (`|| [ $? -eq 5 ]`) ajoutée en P0-01. Constitue un corpus de phrases pièges et mesure les faux positifs.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-05.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-05 ✅), PR vers main, sans fusionner. Indique dans la PR si H-08 (juriste) est fait. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Écrire 10 formulations d'urgence nouvelles (non présentes dans le YAML) et vérifier combien déclenchent ; signaler celles qui échouent comme défaut majeur.
- Vérifier qu'aucun chemin de code n'appelle le LLM après un déclenchement.
- Vérifier que le job CI est bien marqué requis (ou demander au fondateur de l'ajouter aux règles de protection de `main`).
