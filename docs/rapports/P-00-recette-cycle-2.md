## Rapport de recette — [P-00] Planification des sessions d'agents jusqu'au MVP (cycle 2)

**Verdict : ACCEPTÉ** (aucun bloquant ni majeur, 2 mineurs)

Commit recetté : `726cd81` (comparé à `c653bf9`) · Environnement : ☁️ · Date : 2026-12-03 · Nouvel agent de recette, contexte vierge.

### Exécution
- Script de contrôle croisé README, fiches, graphe mermaid et calendrier : aucun cycle, dépendances identiques pour les 22 sessions, aucune session ne dépend d'une session plus tardive au calendrier, aucun lien relatif cassé.
- `git log -p --all` : aucun secret ni donnée personnelle.
- `.gitignore` : `/corpus/` et `/data/` ignorés à la racine seulement, ce qui laisse versionner `docs/corpus/` (P0-03).

### Corrections du cycle 1
Les 10 défauts sont vérifiés corrigés, dont le majeur : P1-07 est limité à l'interface `proposer_creneaux`, sans contenu d'événement. L'intégration au dialogue passe dans P1-06, qui dépend désormais de P1-07.

### Défauts restants (mineurs, corrigés dans `c304bea`)
| Gravité | Description | Correction |
| --- | --- | --- |
| MINEUR | La règle « périmètres disjoints » n'est jamais remplie au sens strict : toutes les sessions touchent le README | Exclure `README.md` et `docs/TACHES_MANUELLES.md` de la règle (les conflits de statut se résolvent à la fusion) |
| MINEUR | Le livrable 1 de P0-08 ne précise pas que les critères « besoin » et « pilotes » sont des propositions | Ajouter « complémentaires, à valider par le fondateur » |

### Recette manuelle avant fusion
- [ ] Valider ou modifier les critères complémentaires de la porte 0 : 8 artisans sur 15 confirment le besoin, au moins 5 pilotes.
- [ ] Valider l'arbitrage du corpus : 30 à 50 appels pour la porte 0, 200 en objectif.
- [ ] Vérifier que le numéro de PR inscrit dans la ligne P-00 du README est le bon.
