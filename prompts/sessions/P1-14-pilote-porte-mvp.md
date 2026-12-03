# P1-14 — Pilote 10 artisans et revue de la porte MVP

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S10 (et suivi sur 2 à 4 semaines) |
| **Environnement** | ☁️ Session cloud pour l'analyse et la documentation ; 👤 le fondateur fait la mise en service des artisans |
| **Clés API** | Aucune (les indicateurs sont exportés en CSV anonymisé depuis l'écran d'administration par le fondateur) |
| **Domaines réseau** | Aucun en plus |
| **Dépend de** | P1-13 |
| **Tâches manuelles prérequises** | **H-06** (pilotes identifiés), DPA signés avec chaque pilote (H-12), mise en service de chaque artisan par le fondateur |
| **Débloque** | Phase 2 (nouvelle planification) |
| **Branche** | `session/P1-14-pilote` (une PR par revue hebdomadaire, puis une PR finale pour la porte) |
| **Périmètre de fichiers** | `docs/pilote/`, `docs/resultats/pilote/`, `docs/portes/PORTE-MVP.md`, `docs/ROADMAP.md`, `README.md` |

## Contexte

Porte MVP : 10 artisans pilotes, au moins 50 % d'appels qualifiés exploitables parmi les appels légitimes, p95 < 1,5 s, 0 urgence mal orientée. Le premier facteur de churn est l'abandon pendant la configuration : la mise en service accompagnée doit tenir en moins de 10 minutes.

## Objectif

Outiller la mise en service et le suivi des pilotes, analyser les résultats chaque semaine, puis rédiger la porte MVP et proposer le découpage de la phase 2.

## Livrables

1. `docs/pilote/mise-en-service.md` : script d'appel de 10 minutes avec l'artisan (création du compte, réglages, activation du renvoi, appel de test), chronométré.
2. `docs/pilote/suivi.md` : rituel hebdomadaire (revue des appels en échec avec `docs/exploitation/revue-hebdo.md`, appel de 5 minutes à chaque pilote), questionnaire de satisfaction.
3. `docs/resultats/pilote/semaine-N.md` : indicateurs anonymisés, échecs classés, actions décidées (une PR par semaine).
4. `docs/portes/PORTE-MVP.md` : critères, mesures, proposition GO / NO GO, case « Décision du fondateur » vide.
5. Proposition de découpage de la **phase 2** (facturation, mise en service en moins de 10 minutes, récapitulatif quotidien, Axonaut, Calendly, exports) au format des sessions de ce dépôt, dans une section de `docs/ROADMAP.md` (les fichiers de session de la phase 2 feront l'objet d'une PR de planification dédiée).

## Critères d'acceptation

- [ ] Chaque critère de la porte cite sa source dans `docs/resultats/pilote/`.
- [ ] Aucune donnée personnelle des pilotes ni de leurs clients dans le dépôt (codes anonymes).
- [ ] La durée réelle de mise en service est mesurée pour chaque pilote.
- [ ] La proposition de phase 2 reprend les critères de la porte de commercialisation (50 clients payants, churn < 5 % par mois).

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-14 — Pilote 10 artisans et revue de la porte MVP.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ROADMAP.md, docs/portes/, docs/exploitation/revue-hebdo.md, docs/recette/, docs/resultats/, puis prompts/sessions/P1-14-pilote-porte-mvp.md en entier.
2. Vérifie que P1-13 est fusionnée et que le service est en production.
3. Si c'est le premier lancement : rédige mise-en-service.md et suivi.md, et ouvre la PR.
   Sinon : demande-moi l'export CSV anonymisé de la semaine, rédige docs/resultats/pilote/semaine-N.md et ouvre la PR de la semaine.
4. Quand j'indique que le pilote est terminé : rédige docs/portes/PORTE-MVP.md et la proposition de phase 2 dans docs/ROADMAP.md.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-14-<objet>.md` (`-mise-en-service` pour la première PR, puis une PR par semaine `-semaine-N`, puis `-porte-mvp` ; la recette nomme le sien `P1-14-<objet>-recette-cycle-<N>.md`), au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion, PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recalculer les critères de la porte à partir des fichiers hebdomadaires.
- Vérifier l'anonymisation de chaque fichier de résultats.
