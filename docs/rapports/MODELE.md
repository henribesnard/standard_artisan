# Modèle de rapport de fin de session

Copier ce modèle dans `docs/rapports/<ID>.md` (par exemple `docs/rapports/P0-01.md`). Le rapport est commité et poussé sur la branche de la session **avant** l'ouverture de la PR. Il reste dans le dépôt après la fusion : c'est le journal de suivi du projet.

Règles : en français, factuel, sans secret ni donnée personnelle. Tout résultat simulé ou non exécuté est dit comme tel.

```markdown
# Rapport de fin de session — <ID> <Titre>

| | |
| --- | --- |
| **Statut** | Terminée · Terminée avec écarts · Interrompue (raison) |
| **Date** | AAAA-MM-JJ |
| **Environnement** | ☁️ / 💻 / 📱 (préciser : session cloud, poste du fondateur, Remote Control) |
| **Clés utilisées** | noms des variables seulement, ou « aucune » |
| **Branche / PR** | `session/<ID>-<slug>` · #<numéro> |
| **Dernier commit de travail** | `<sha court>` (avant le commit du rapport) |

## Résumé
Trois à cinq phrases : ce qui a été fait et ce que cela change pour le projet.

## Livrables
| Livrable (fiche de session) | Fait | Fichier(s) |
| --- | --- | --- |

## Critères d'acceptation
| Critère | Atteint | Preuve (commande + résultat, ou fichier) |
| --- | --- | --- |

## Décisions prises
ADR créés ou modifiés, et choix notables qui n'en méritent pas un.

## Écarts, limites et résultats simulés
Ce qui n'a pas été fait, ce qui a été remplacé par un double ou non exécuté, et pourquoi.

## Problèmes rencontrés
Blocages, erreurs, contournements (utile pour les sessions suivantes).

## Tâches manuelles pour le fondateur
Ce qu'il doit faire maintenant (H-xx concernées, recette manuelle).

## Suites proposées
Hors périmètre, à planifier.

## Prochaine étape
Les sessions débloquées par celle-ci, et celle à lancer ensuite.

## Journal
Lignes consignées dans ROADMAP.md pour cette session (passe, date, commit). Indiquer « repli » si le push sur `main` a été refusé.

## Corrections après recette
(Ajouté par l'agent de correction : une sous-section par cycle, défaut → commit.)
```

## Rapports de recette

L'agent de recette écrit son rapport dans `docs/rapports/<ID>-recette-cycle-<N>.md`, au format de [prompts/recette/RECETTE.md](../../prompts/recette/RECETTE.md), et le pousse sur la branche de la PR.
