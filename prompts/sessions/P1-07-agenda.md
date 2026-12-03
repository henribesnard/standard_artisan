# P1-07 — Agenda : Google et créneaux types

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S5 |
| **Environnement** | ☁️ Session cloud pour le code, puis 💻 **poste local** pour le parcours de consentement OAuth dans un navigateur |
| **Clés API** | `GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET` ; option `MS_GRAPH_CLIENT_ID`, `MS_GRAPH_CLIENT_SECRET` |
| **Domaines réseau** | `oauth2.googleapis.com`, `www.googleapis.com` ; option `login.microsoftonline.com`, `graph.microsoft.com` |
| **Dépend de** | P1-03 |
| **Tâches manuelles prérequises** | **H-11** (projet Google Cloud, écran de consentement, compte de test) |
| **Débloque** | P1-06 (intégration des créneaux au dialogue), P1-10, P1-13 |
| **Branche** | `session/P1-07-agenda` |
| **Périmètre de fichiers** | `src/providers/agenda/`, `src/core/creneaux/`, routes OAuth dans `src/backoffice/`, `tests/agenda/`, `README.md`. **Hors périmètre** : `src/agent/` et `src/core/qualification/` (l'intégration au dialogue est faite par P1-06) |

## Contexte

L'agenda de l'artisan est souvent vide ou tenu sur papier. L'étude prévoit Google Agenda ou Outlook pour ceux qui en ont un, et sinon des **créneaux de devis types** que l'artisan valide en un clic par SMS. La part d'agendas numériques mesurée en entretiens (P0-08) peut avoir modifié la priorité d'Outlook.

## Objectif

Proposer des créneaux de devis à l'appelant et poser un rendez-vous « confirmé » (agenda connecté) ou « à confirmer » (créneaux types), sans jamais révéler le contenu de l'agenda.

## Livrables

1. Interface `Agenda` (créneaux libres, création d'événement, annulation) et adaptateur Google Agenda (OAuth, jetons chiffrés au repos, renouvellement).
2. Adaptateur Outlook (Microsoft Graph) si retenu par P0-08, sinon interface prête et note dans la PR.
3. `src/core/creneaux/` : génération de créneaux à partir des horaires de l'artisan, des créneaux types, du temps de trajet approximatif (optionnel), et des règles (délai minimal, plage horaire).
4. Mode « à confirmer » : rendez-vous provisoire, demande de validation à l'artisan (lien en un clic, envoi via l'interface de notification de P1-08 ou double), expiration et relance.
5. Fonction de service `proposer_creneaux(artisan, contraintes) -> liste de (début, fin, statut)` : c'est le **seul** point d'entrée qu'utilisera le dialogue (P1-06). Elle ne renvoie jamais de titre, de lieu ni de participant d'un événement existant.

## Critères d'acceptation

- [ ] Tests avec doubles de l'API Google : créneaux libres, création, jeton expiré renouvelé.
- [ ] Parcours OAuth réel fait sur le poste local avec le compte de test ; événement créé visible (capture sans donnée personnelle).
- [ ] `proposer_creneaux` ne renvoie que des débuts, des fins et un statut : aucun titre, lieu ou participant d'événement existant (test).
- [ ] Le mode « à confirmer » fonctionne sans aucun agenda connecté.
- [ ] Les jetons OAuth sont chiffrés au repos et jamais journalisés.

## Prompt à lancer

Étape ☁️ :

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-07 — Agenda : Google et créneaux types, partie cloud.

1. Lis CLAUDE.md (invariant 6) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/portes/PORTE-0.md (part d'agendas numériques), docs/specs/, le code de src/backoffice/, puis prompts/sessions/P1-07-agenda.md en entier.
2. Vérifie que P1-03 est fusionnée.
3. Consulte la documentation en vigueur de l'API Google Calendar (freeBusy, events, OAuth) et, si Outlook est retenu, de Microsoft Graph. Note la date.
4. Implémente l'interface, les adaptateurs, les créneaux types et le mode « à confirmer », avec tests sur doubles.
5. Pousse et ouvre la PR en brouillon. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

Étape 💻 :

```text
Tu poursuis la session P1-07 sur le poste local du fondateur, sur la branche de la PR.
1. Synchronise la branche de la PR (CLAUDE.md, étape 0), annonce ta passe dans ROADMAP.md (règle « Journal de suivi »). Vérifie que GOOGLE_OAUTH_CLIENT_ID et GOOGLE_OAUTH_CLIENT_SECRET sont dans .env (sans afficher leur valeur).
2. Lance le back-office en local, fais-moi suivre le parcours OAuth avec le compte Google de test, puis crée un rendez-vous de test et vérifie qu'il apparaît.
3. Joins à la PR la preuve (sans donnée personnelle), termine selon CLAUDE.md « Fin de session » : rédige, committe et pousse le rapport de fin de session `docs/rapports/P1-07.md` au format de docs/rapports/MODELE.md, mets le README à jour tel qu'il sera après fusion (P1-07 ✅, P1-10 ⏳ ; P1-06 ⏳ si P1-04 est aussi fusionnée), passe la PR en prête pour revue, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Vérifier par test que `proposer_creneaux` ne laisse sortir aucune information d'un événement existant.
- Vérifier le chiffrement des jetons et la gestion de leur révocation.
