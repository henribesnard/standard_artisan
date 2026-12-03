# P1-12 — Observabilité, indicateurs et anti-fraude

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S8 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Gestionnaires de paquets |
| **Dépend de** | P1-06 |
| **Tâches manuelles prérequises** | Aucune |
| **Débloque** | P1-13 |
| **Branche** | `session/P1-12-observabilite` |
| **Périmètre de fichiers** | `src/backoffice/metriques/`, `src/web/admin/`, `src/core/antifraude/`, `infra/` (supervision), `docs/exploitation/revue-hebdo.md`, `tests/metriques/`, `README.md` |

## Contexte

Sans relecture hebdomadaire des appels en échec, la qualité se dégrade sans que personne ne le voie. Il faut suivre en continu la latence (p50, p95), l'indicateur clé (part d'appels qualifiés exploitables) et les urgences. L'étude demande aussi des protections contre la fraude : limiter les appels par numéro appelant, ne jamais divulguer l'agenda ou l'adresse, domaine propre pour les liens.

## Objectif

Rendre la qualité du service mesurable et pilotable, et protéger la plateforme contre les abus.

## Livrables

1. Calcul des indicateurs selon `docs/specs/criteres-mvp.md` : appels reçus, légitimes, qualifiés exploitables, rendez-vous posés, urgences (et leur orientation), latence p50 / p95 par tour et par appel, coût estimé par appel (minutes × tarifs, SMS).
2. Écran d'administration (fondateur uniquement) : indicateurs par artisan et global, par semaine ; liste des **appels en échec** (fiche incomplète, raccroché, erreur signalée par l'artisan, bascule de fournisseur) avec la cause probable.
3. `docs/exploitation/revue-hebdo.md` : procédure de revue hebdomadaire (30 minutes), grille de classement des échecs, comment transformer un échec en cas de test (`evals/` ou `tests/urgences/`).
4. Alertes : p95 > 1,5 s sur une heure, taux d'erreur d'un fournisseur, échec du diagnostic de renvoi, file de notifications bloquée ; envoi par e-mail au fondateur.
5. `src/core/antifraude/` : limite d'appels par numéro appelant et par période, liste de blocage, détection d'appels très courts répétés ; tests.
6. Supervision de l'infrastructure (santé des services, disque, sauvegardes) avec un outil léger documenté.

## Critères d'acceptation

- [ ] Les indicateurs sont recalculés sur un jeu de données fictif et égaux aux valeurs attendues (tests).
- [ ] L'écran d'administration n'est accessible qu'au compte fondateur (test).
- [ ] Les alertes se déclenchent sur des données simulées (tests).
- [ ] La limite par numéro appelant fonctionne et ne bloque jamais une urgence (test : un appel d'urgence passe même au-delà de la limite).
- [ ] La procédure de revue hebdomadaire est rédigée et utilisable.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-12 — Observabilité, indicateurs et anti-fraude.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/specs/criteres-mvp.md, docs/exploitation/, le code de src/backoffice/, src/agent/ et src/core/, puis prompts/sessions/P1-12-observabilite-kpi.md en entier.
2. Vérifie que P1-06 est fusionnée.
3. Implémente indicateurs, écran d'administration, alertes, anti-fraude et supervision, avec tests sur données fictives.
4. Rédige docs/exploitation/revue-hebdo.md.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-12.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-12 ✅), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recalculer à la main l'indicateur clé sur le jeu fictif.
- Vérifier qu'une urgence n'est jamais bloquée par l'anti-fraude.
