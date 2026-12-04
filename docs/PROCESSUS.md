# Processus : session, recette, fusion

Ce document décrit comment une session d'agent passe de « Prête » à « Fusionnée ». Il s'applique à toutes les sessions, y compris celles de documentation.

## Les rôles

| Rôle | Qui | Fait | Ne fait pas |
| --- | --- | --- | --- |
| **Agent de développement** | Une session d'agent lancée avec le prompt de la session | Produit les livrables sur une branche, ouvre la PR avec le rapport de session | Ne fusionne pas, ne se recette pas lui-même |
| **Agent de recette** | Une **autre** session d'agent, neuve, sans le contexte du développeur, lancée avec [prompts/recette/RECETTE.md](../prompts/recette/RECETTE.md) | Vérifie la PR, exécute les tests, pousse son rapport dans `docs/rapports/` et le poste en commentaire avec un verdict | **Fusionne la PR** quand son verdict est ACCEPTÉ et que les garde-fous sont remplis (§ 5) ; sinon laisse la fusion au fondateur | Ne modifie rien d'autre que son propre rapport et `ROADMAP.md` |
| **Fondateur** | Besnard | Lance les sessions, fait les tâches `H-xx`, la recette téléphonique, prend les décisions, et fusionne quand l'agent de recette ne le peut pas | — |

L'indépendance de la recette est le point clé : l'agent de recette part d'un contexte vide, lit seulement le dépôt, la PR et le fichier de session. Il ne fait pas confiance au rapport du développeur, il le vérifie.

## Le cycle d'une session

```mermaid
sequenceDiagram
  participant F as Fondateur
  participant D as Agent de développement
  participant R as Agent de recette
  F->>D: Lance le prompt de la session (env. + clés prêts)
  D->>D: Branche session/ID-slug, travail, tests
  D->>F: PR vers main + rapport de session (README mis à jour)
  F->>R: Lance RECETTE.md avec le numéro de PR
  R->>R: Lit, exécute, vérifie critères et invariants
  R->>F: Rapport de recette poussé dans docs/rapports/ et en commentaire de PR : ACCEPTÉ / À CORRIGER / REFUSÉ
  alt À CORRIGER
    F->>D: Lance CORRECTION.md avec le lien du rapport
    D->>F: Commits de correction sur la même PR
    F->>R: Nouvelle recette (session neuve)
  end
  alt ACCEPTÉ et garde-fous remplis
    R->>R: Fusion dans main, ligne FUSION dans ROADMAP.md
  else Recette manuelle 📱, décision attendue ou fusion refusée par l'environnement
    F->>F: Recette manuelle ou décision, puis fusion dans main
  end
```

### 1. Préparer (fondateur)

- La session est « ⏳ Prête » dans le README : toutes ses dépendances sont fusionnées.
- L'environnement indiqué existe (voir [ENVIRONNEMENTS.md](ENVIRONNEMENTS.md)) et les clés listées sont configurées.
- Les tâches manuelles prérequises (`H-xx`) sont faites.

### 2. Développer (agent de développement)

- Lancer une nouvelle session d'agent et coller le bloc « Prompt à lancer » du fichier de session.
- Branche : `session/<ID>-<slug>`, par exemple `session/P1-05-urgences`. Si l'environnement impose un autre nom de branche, l'utiliser et l'indiquer dans la PR.
- Commits en français, petits et lisibles.
- **Rapport de fin de session** obligatoire : `docs/rapports/<ID>.md` ([modèle](rapports/MODELE.md)), commité et poussé sur la branche avant l'ouverture de la PR. C'est la trace de suivi qui reste dans le dépôt après la fusion.
- La PR suit [le modèle](../.github/pull_request_template.md) : objectif, livrables, comment vérifier, critères d'acceptation cochés, écarts, suites proposées.
- Le README est mis à jour **tel qu'il sera après fusion** (la PR fusionnée rend le README vrai).

### 3. Recetter (agent de recette)

Lancer une **nouvelle** session d'agent (jamais celle du développeur) avec [prompts/recette/RECETTE.md](../prompts/recette/RECETTE.md) et le numéro de PR. L'agent de recette :

1. lit le fichier de session, ses critères d'acceptation et sa section « Recette spécifique » ;
2. récupère la branche, installe, exécute **tous** les tests et la CI en local ;
3. vérifie chaque critère d'acceptation avec une preuve (commande, sortie, extrait de fichier) ;
4. vérifie les invariants de [CLAUDE.md](../CLAUDE.md), l'absence de secret et de donnée personnelle, et la mise à jour du README ;
5. liste ce qui exige une **recette manuelle** du fondateur (téléphone, compte réel) ;
6. **committe et pousse son rapport** dans `docs/rapports/<ID>-recette-cycle-<N>.md` sur la branche de la PR, puis le poste aussi en commentaire de la PR avec un verdict. Il ne modifie que ce rapport et `ROADMAP.md` (ou, en session cloud, poste une « Entrée de suivi »), et **fusionne la PR** au verdict ACCEPTÉ si les garde-fous du § 5 sont remplis ;

### Verdicts

| Verdict | Signification | Suite |
| --- | --- | --- |
| **ACCEPTÉ** | Tous les critères sont prouvés, aucun défaut bloquant | L'agent de recette fusionne si les garde-fous du § 5 sont remplis ; sinon recette manuelle ou décision du fondateur, puis fusion par lui |
| **À CORRIGER** | Défauts bloquants identifiés et corrigeables dans le périmètre | [CORRECTION.md](../prompts/recette/CORRECTION.md), puis nouvelle recette |
| **REFUSÉ** | Hors périmètre, approche à revoir, ou risque sur un invariant | Le fondateur décide : relancer la session, la scinder ou revoir le plan |

Les défauts sont classés **bloquant** (empêche la fusion), **majeur** (à corriger dans la PR sauf accord explicite du fondateur), **mineur** (peut devenir une suite proposée).

**Limite :** après 3 cycles « À CORRIGER » sur la même PR, l'agent de recette passe le verdict à REFUSÉ et le fondateur tranche.

### 4. Recette manuelle (fondateur)

Les sessions marquées 📱 exigent un essai réel avant fusion. Le rapport de recette fournit la liste à cocher. Le fondateur coche dans la PR et ajoute ses observations.

### 5. Fusionner (agent de recette, sinon fondateur)

Décision du fondateur du 2026-12-03 : **l'agent de recette fusionne lui-même la PR quand il rend ACCEPTÉ**, si tous les garde-fous sont remplis : verdict ACCEPTÉ ; CI verte sur le commit de tête actuel (tous les check-runs en `success`) ; PR fusionnable sans conflit ; tête de la PR inchangée depuis la recette, à part ton propre rapport ; aucun point en attente d'une décision ou d'une action du fondateur (recette manuelle 📱 non cochée, case « Décision du fondateur » vide pour une porte, majeur accepté sans son accord, tâche H-xx exigée avant fusion).

- Méthode : commit de fusion, en verrouillant le commit recetté : `gh api -X PUT repos/henribesnard/standard_artisan/pulls/<n>/merge -f merge_method=merge -f sha=<sha de tête>`. Si `main` a avancé et crée un conflit, ne rien résoudre soi-même : renvoyer à une passe CORR (fusion de `main` dans la branche) puis nouvelle recette.
- Après la fusion : ligne `FUSION` dans `ROADMAP.md` (acteur = agent de recette), liens du journal rendus relatifs, sessions débloquées dans « Prêtes à lancer », « Prochaine étape » mise à jour.
- Si un garde-fou manque, ou si l'environnement refuse la fusion (cas probable des sessions cloud) : ne pas insister, l'écrire dans le rapport, le commentaire et le journal (« prochaine action : fusion par le fondateur », avec la raison). Le fondateur fusionne alors lui-même.
- Après la fusion, rien d'autre à faire : le README est déjà à jour. Si une autre PR a été fusionnée entre-temps et que le tableau est en conflit, le fondateur résout en gardant les deux statuts.

## Journal de suivi en temps réel

[ROADMAP.md](../ROADMAP.md) donne l'état réel du projet à tout instant, alors que le README ne reflète que `main`. Chaque agent y consigne **chaque passe** (`DEV-n`, `RECETTE-n`, `CORR-n`, `BLOCAGE`) par un commit qui ne touche que ce fichier, poussé directement sur `main`. Les fusions faites par le fondateur sont reportées par le premier agent qui démarre ensuite (réconciliation avec les PR). Règle complète et commandes : [CLAUDE.md](../CLAUDE.md), section « Journal de suivi ».

Pourquoi directement sur `main` : un journal écrit dans les branches n'apparaîtrait qu'à la fusion, se contredirait d'une branche à l'autre et créerait des conflits entre sessions parallèles. Un fichier unique, en ajout seul, sur `main`, reste vrai quel que soit l'état des branches. Si `main` est protégée un jour, autoriser cette exception.

Les sessions cloud de ce projet ne peuvent pas pousser sur `main` : elles postent leur entrée en commentaire « Entrée de suivi » sur leur PR, sans toucher `ROADMAP.md` dans la branche. Ces entrées sont reportées sur `main` par le premier agent au poste qui démarre, ou par le fondateur avec [prompts/SUIVI.md](../prompts/SUIVI.md) (à lancer au poste après chaque fusion).

## Statuts du tableau de bord

| Statut | Qui le pose | Quand |
| --- | --- | --- |
| ⬜ À venir | Planification | Dépendances non satisfaites |
| ⏳ Prête | PR qui fusionne la dernière dépendance | Toutes les dépendances sont fusionnées |
| 🔒 Bloquée | PR qui constate le blocage | Attend une tâche `H-xx` ou une décision |
| 🚧 En cours / 🔍 En recette | Facultatif (changement hors PR possible directement par le fondateur) | Pendant le travail |
| ✅ Fusionnée | La PR de la session elle-même | Devient vrai au moment de la fusion |

## Tests et qualité attendus

- Python : `ruff` (lint et format), `pytest`, typage `mypy` sur les modules métier. Décidé dans ADR-0001 (P0-01).
- Les règles d'urgence ont une suite de tests **bloquante** en CI : aucune fusion si elle échoue.
- Les appels aux API externes sont isolés derrière des interfaces ; les tests unitaires utilisent des doubles. Les tests d'intégration réels sont marqués et lancés seulement quand les clés sont présentes.
- Un résultat obtenu avec des doubles n'est **jamais** présenté comme une mesure réelle.

## Décisions d'architecture (ADR)

Toute décision structurante (fournisseur, schéma, protocole) est un fichier `docs/decisions/ADR-XXXX-titre.md`. Les ADR prévus :

| ADR | Sujet | Session |
| --- | --- | --- |
| ADR-0001 | Stack et organisation du code | P0-01 |
| ADR-0002 | Fournisseur de transcription (STT) | P0-05 |
| ADR-0003 | Opérateur du numéro 09 et trunk SIP | P0-08 |
| ADR-0004 | Canal SMS et réponses clients | P0-08 |
| ADR-0005 | Hébergement LiveKit (VPS ou Cloud) | P1-01 |
| ADR-0006 | Synthèse vocale et voix française | P1-04 |
