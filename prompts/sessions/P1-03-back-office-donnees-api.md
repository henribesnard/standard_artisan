# P1-03 — Back-office : données, API, rétention

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S4 |
| **Environnement** | ☁️ Session cloud (Postgres dans un conteneur de test) |
| **Clés API** | Aucune (`DATABASE_URL` local de test) |
| **Domaines réseau** | Gestionnaires de paquets, registre Docker |
| **Dépend de** | P0-08 (GO) |
| **Tâches manuelles prérequises** | Aucune |
| **Débloque** | P1-06, P1-07, P1-08, P1-09, P1-10 |
| **Branche** | `session/P1-03-back-office` |
| **Périmètre de fichiers** | `src/backoffice/`, `migrations/`, `tests/backoffice/`, `docs/specs/modele-donnees.md`, `README.md` |

## Contexte

Toutes les fonctions du MVP lisent et écrivent les mêmes objets : artisans, appels, fiches, rendez-vous, créneaux, notifications, journaux d'urgence. L'artisan est responsable de traitement, l'éditeur sous-traitant : il faut séparer les données par artisan et appliquer les durées de conservation.

## Objectif

Le modèle de données, l'API interne utilisée par l'agent vocal et l'application web, l'authentification de l'artisan et les tâches de rétention.

## Livrables

1. `docs/specs/modele-donnees.md` : entités, champs, relations, données personnelles et leur durée de conservation.
2. Modèles SQLAlchemy et migrations Alembic : `artisan` (métier, horaires, numéro 06 chiffré, réglages), `appel` (horodatages, numéro appelant haché + 4 derniers chiffres, durée, issue, latences), `fiche` (champs de `fiche-type.md`, statut complet / incomplet), `rendez_vous`, `creneau_type`, `notification` (SMS, e-mail : statut, identifiant fournisseur), `evenement_urgence`, `consentement`, `jeton_photo`, `journal_audit`.
3. API FastAPI interne (authentifiée par jeton de service) pour l'agent : créer un appel, mettre à jour la fiche, poser un rendez-vous, déclencher les notifications.
4. Authentification de l'artisan pour l'application web : lien magique par e-mail ou code SMS (interface d'envoi seulement, l'envoi réel vient en P1-08).
5. Isolation par artisan vérifiée par des tests (un artisan ne voit jamais les données d'un autre).
6. Tâche de rétention : suppression de l'audio après 30 jours (si activé), purge des jetons expirés, anonymisation après la durée définie.

## Critères d'acceptation

- [ ] Migrations montantes et descendantes testées sur un Postgres vierge.
- [ ] Tests d'isolation entre artisans sur chaque route.
- [ ] Tests de la tâche de rétention avec une horloge simulée.
- [ ] Les données sensibles (06 de l'artisan) sont chiffrées au repos ; le numéro complet de l'appelant n'est stocké que si nécessaire et justifié dans `modele-donnees.md`.
- [ ] Couverture des tests ≥ 80 % sur `src/backoffice/`.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-03 — Back-office : données, API, rétention.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ARCHITECTURE.md, docs/decisions/, docs/specs/ (surtout fiche-type.md et criteres-mvp.md), l'étude (Juridique), puis prompts/sessions/P1-03-back-office-donnees-api.md en entier.
2. Vérifie que P0-08 est fusionnée avec une décision GO.
3. Rédige d'abord docs/specs/modele-donnees.md, puis implémente modèles, migrations, API, authentification et rétention.
4. Lance Postgres dans un conteneur pour les tests. Fais passer lint, typage et tests.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-03.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-03 ✅ et sessions débloquées ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Tenter, dans un test ad hoc, de lire la fiche d'un autre artisan via chaque route.
- Vérifier la durée de conservation de chaque donnée personnelle par rapport à l'étude (audio ≤ 30 jours).
