# Prompts des sessions d'agents

## Contenu

- [`sessions/`](sessions/) : un fichier par session, de `P0-01` à `P1-14`. Chaque fichier contient une fiche (environnement, clés, dépendances, tâches manuelles), l'objectif, les livrables, les critères d'acceptation, le **prompt à lancer** et les points de **recette spécifique**.
- [`recette/RECETTE.md`](recette/RECETTE.md) : le prompt de l'agent de recette, commun à toutes les sessions.
- [`recette/CORRECTION.md`](recette/CORRECTION.md) : le prompt qui relance un agent de développement sur les défauts d'un rapport de recette.
- [`SUIVI.md`](SUIVI.md) : prompt court de mise à jour du journal `ROADMAP.md` (fusions et entrées des sessions cloud), à lancer au poste après chaque fusion.
- [`DEMARRAGE_POSTE.md`](DEMARRAGE_POSTE.md) : prérequis du poste local et prompt de démarrage (synchronisation du dépôt, puis exécution du prompt de session).

## Lancer une session (pas à pas)

1. Dans le [README](../README.md), choisir une session « ⏳ Prête ».
2. Ouvrir son fichier et lire la fiche : **environnement**, **clés**, **domaines réseau**, **tâches manuelles prérequises**.
3. Préparer l'environnement ([ENVIRONNEMENTS.md](../docs/ENVIRONNEMENTS.md)) :
   - ☁️ : nouvelle session Claude Code sur le web dans le projet, secrets et domaines configurés ;
   - 💻 : Claude Code sur le poste, `.env` rempli avec les seules clés de la session.
4. Coller le bloc « Prompt à lancer » tel quel.
5. L'agent termine par son rapport de fin de session dans `docs/rapports/<ID>.md`, poussé avec la PR.
6. À l'ouverture de la PR, lancer la recette dans une **nouvelle** session avec [RECETTE.md](recette/RECETTE.md). L'agent de recette pousse aussi son rapport dans `docs/rapports/` et, s'il rend ACCEPTÉ et que les garde-fous sont remplis, **fusionne la PR** ([PROCESSUS.md § 5](../docs/PROCESSUS.md)).

## Structure d'un fichier de session

```markdown
# PX-YY — Titre
| Fiche | … environnement, clés, domaines, dépendances, tâches manuelles, branche, périmètre de fichiers |
## Contexte
## Objectif
## Livrables
## Critères d'acceptation
## Points de vigilance
## Prompt à lancer
## Recette spécifique
```

Les critères d'acceptation sont la base de la recette : ils doivent être vérifiables par un autre agent, avec une commande ou un fichier à l'appui.
