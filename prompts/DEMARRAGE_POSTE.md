# Démarrer une session sur le poste local

Ce fichier sert chaque fois qu'une session est lancée avec Claude Code sur l'ordinateur du fondateur (💻), au lieu d'une session cloud.

## Prérequis du poste (une seule fois)

| Outil | Pourquoi | Vérification |
| --- | --- | --- |
| Git | Synchroniser le dépôt, créer la branche, pousser | `git --version` |
| GitHub CLI (`gh`), connecté au compte qui a les droits d'écriture sur `henribesnard/standard_artisan` | Pousser et ouvrir la PR | `gh auth status` |
| uv | Gestion de Python et des dépendances (il installe Python 3.12 si besoin) | `uv --version` |
| Claude Code (CLI ou application de bureau) | L'agent | `claude --version` |
| Docker (à partir de P1-01 / P1-03) | Postgres, LiveKit en local | `docker --version` |

Clés API : seulement celles indiquées dans la fiche de la session, dans un fichier `.env` à la racine du dépôt (copie de `.env.example`), jamais commité. **P0-01 n'en demande aucune.**

## Prompt de démarrage (générique)

Ouvrir Claude Code dans le dossier parent où le dépôt est (ou sera) cloné (après le premier clonage, on peut aussi l'ouvrir directement dans `standard_artisan/` : CLAUDE.md est alors chargé d'office), remplacer `<ID>` par l'identifiant de la session (par exemple `P0-01`), puis coller :

```text
Tu travailles en français sur le projet standard_artisan, sur mon poste local.

1. Vérifie les outils : git, gh (gh auth status doit montrer un compte connecté), uv. S'il en manque un, arrête-toi et dis-moi exactement quoi installer.
2. Synchronise le dépôt :
   - si le dossier standard_artisan n'existe pas : git clone https://github.com/henribesnard/standard_artisan.git puis cd standard_artisan ;
   - sinon : cd standard_artisan, vérifie avec git status --porcelain --untracked-files=no qu'il n'y a pas de modification locale non commitée d'un fichier suivi (s'il y en a, arrête-toi et montre-les-moi ; les fichiers non suivis, comme le dossier .claude/ de Claude Code, ne bloquent pas), puis git fetch origin, git checkout main, git pull --ff-only.
   Si une commande git échoue (pull refusé, branche divergente), arrête-toi et montre-moi l'erreur : jamais de reset, de --force ni de réécriture d'historique.
   Lis ensuite CLAUDE.md à la racine du dépôt : ses règles s'appliquent à toute la suite.
   Lis ROADMAP.md (état réel du projet) et réconcilie-le avec les PR selon la règle « Journal de suivi » de CLAUDE.md (commit sur main qui ne touche que ROADMAP.md).
3. Affiche la section « 1. État actuel » de ROADMAP.md, la section « Où en est-on ? » du README et la ligne de la session <ID> du tableau de bord. Si <ID> n'est pas « ⏳ Prête », arrête-toi et dis-moi ce qui manque (et consigne une ligne BLOCAGE dans ROADMAP.md). Sinon, annonce ta passe dans ROADMAP.md.
4. Ouvre prompts/sessions/<ID>-*.md. Vérifie que l'environnement de la fiche autorise le poste local (💻 ou ☁️), et que les clés listées sont présentes dans .env (sans jamais afficher leur valeur).
5. Exécute ensuite le bloc « Prompt à lancer » de ce fichier comme si je te l'avais collé (s'il y a deux blocs ☁️ puis 💻, exécute le bloc 💻 sur la branche de la PR déjà ouverte : git checkout <branche> puis git pull --ff-only), jusqu'au bout, y compris le rapport de fin de session dans docs/rapports/<ID>.md, le push de la branche, l'ouverture de la PR vers main avec gh, puis, en dernier, ta ligne de journal dans ROADMAP.md sur main. Ne fusionne pas.
```

## Prompt prêt à coller pour P0-01

```text
Tu travailles en français sur le projet standard_artisan, sur mon poste local.

1. Vérifie les outils : git, gh (gh auth status doit montrer un compte connecté), uv. S'il en manque un, arrête-toi et dis-moi exactement quoi installer.
2. Synchronise le dépôt :
   - si le dossier standard_artisan n'existe pas : git clone https://github.com/henribesnard/standard_artisan.git puis cd standard_artisan ;
   - sinon : cd standard_artisan, vérifie avec git status --porcelain --untracked-files=no qu'il n'y a pas de modification locale non commitée d'un fichier suivi (s'il y en a, arrête-toi et montre-les-moi ; les fichiers non suivis, comme le dossier .claude/ de Claude Code, ne bloquent pas), puis git fetch origin, git checkout main, git pull --ff-only.
   Si une commande git échoue (pull refusé, branche divergente), arrête-toi et montre-moi l'erreur : jamais de reset, de --force ni de réécriture d'historique.
   Lis ensuite CLAUDE.md à la racine du dépôt : ses règles s'appliquent à toute la suite.
   Lis ROADMAP.md (état réel du projet) et réconcilie-le avec les PR selon la règle « Journal de suivi » de CLAUDE.md (commit sur main qui ne touche que ROADMAP.md).
3. Affiche la section « 1. État actuel » de ROADMAP.md, la section « Où en est-on ? » du README et la ligne P0-01 du tableau de bord. Si P0-01 n'est pas « ⏳ Prête », arrête-toi et dis-moi ce qui manque (et consigne une ligne BLOCAGE dans ROADMAP.md). Sinon, annonce ta passe dans ROADMAP.md.
4. Ouvre prompts/sessions/P0-01-socle-depot.md. Cette session ne demande aucune clé API.
5. Crée la branche session/P0-01-socle depuis main, puis exécute le bloc « Prompt à lancer » de ce fichier jusqu'au bout : ADR-0001, socle, CI, docs/ARCHITECTURE.md, lint et tests verts, rapport de fin de session docs/rapports/P0-01.md (modèle docs/rapports/MODELE.md), README à jour tel qu'il sera après fusion, push de la branche et PR vers main avec gh, puis, en dernier, ta ligne de journal dans ROADMAP.md sur main. Ne fusionne pas.
6. Donne-moi le lien de la PR : je lancerai ensuite la recette dans une nouvelle session avec prompts/recette/RECETTE.md ; c'est l'agent de recette qui fusionnera s'il rend ACCEPTÉ.
```

## Recette au poste

La recette peut aussi se faire au poste, dans une **nouvelle** conversation Claude Code (jamais celle du développeur) : utiliser **seulement les étapes 1 et 2** du prompt de démarrage pour synchroniser le dépôt et réconcilier ROADMAP.md (l'annonce de la passe de recette est faite ensuite par RECETTE.md), puis coller le prompt de [recette/RECETTE.md](recette/RECETTE.md) avec le numéro de la PR. Au poste, l'agent de recette a normalement le droit de fusionner : s'il rend ACCEPTÉ et que les garde-fous sont remplis, il fusionne la PR et consigne la fusion dans ROADMAP.md.
