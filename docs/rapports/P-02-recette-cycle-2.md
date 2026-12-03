## Rapport de recette — [P-02] Journal de suivi commun ROADMAP.md (cycle 2)

**Verdict : À CORRIGER** (aucun bloquant, 1 majeur, 3 mineurs)

Commit recetté : `238afb4` (corrections de `10389ef`, base `2746a61`). Environnement : ☁️. Date : 2026-12-03. Agent de recette distinct de l'auteur. Aucun fichier modifié, rien de poussé ni de posté. Seul `git fetch` a mis à jour les références distantes.

Le majeur ne vient pas des corrections, qui sont toutes faites. Il vient d'un fait survenu pendant le cycle : la PR #3 a été fusionnée à 16:44:33Z, une minute avant le commit `238afb4` (16:45:41Z), et ROADMAP.md ne le montre pas.

### Exécution
| Commande | Résultat |
| --- | --- |
| `git diff --stat 10389ef 238afb4` | 10 fichiers, documentation uniquement, dont le nouveau `prompts/SUIVI.md` |
| `gh api pulls?state=all` | #1 et #2 fusionnées. **#3 fusionnée le 2026-12-03T16:44:33Z** (commit `42e2d2b`, par henribesnard). #4 ouverte, `mergeable=false`, `dirty` |
| `git merge-tree origin/main 238afb4` | Conflit dans README.md (bandeau et tableau Documentation de #4 face au bloc « Démarrer en local », à la ligne P0-01 ✅ et à ARCHITECTURE.md de #3). Résolution : garder les deux côtés |
| Commentaires des PR #3 et #4 | Recettes de P0-01 (cycle 1 à 15:09Z, cycle 2 à 16:31Z) et de P-02 (cycle 1 à 16:45:46Z). Aucune « Entrée de suivi » pour l'instant |
| Liens relatifs (`/tmp/recette_p02/links.py` sur `git archive 238afb4`) | 118 liens, 0 cassé |
| Recherche de secrets (`git log -p 2746a61..238afb4`) | Aucun. Seuls des noms de variables apparaissent |
| Cellules par ligne des tableaux de ROADMAP.md | ROADMAP.md:22 a 8 cellules pour un en-tête de 7 |

### Vérification des corrections du cycle 1
| Défaut du cycle 1 | Verdict | Preuve |
| --- | --- | --- |
| MAJEUR : repli cloud, qui reporte les entrées | **OK** | **Repli sans ROADMAP.md dans la branche :** CLAUDE.md:51 (« ne **pas** toucher `ROADMAP.md` dans la branche », commentaire « Entrée de suivi » recopié dans le rapport, cas sans PR prévu) et CLAUDE.md:53 (« ne modifient jamais `ROADMAP.md` dans leur PR », l'exception a disparu).<br>**Relevé sur toutes les PR :** CLAUDE.md:31, ouvertes comprises.<br>**Qui reporte :** CLAUDE.md:51, le premier agent qui peut écrire sur `main`, ou le fondateur avec `prompts/SUIVI.md`.<br>**Ailleurs :** même règle dans PROCESSUS.md:91, ROADMAP.md:47 et prompts/README.md:8 |
| MINEUR : commit recetté de RECETTE-2 de P0-01 | OK | ROADMAP.md:21 et :74 donnent `e602493` (rapport `588e746`) |
| MINEUR : heures postérieures au commit | **Partiel** | DEV-1 est à 16:41, ce qui correspond au commit `10389ef` (16:41:13). En revanche, ROADMAP.md:15 et la ligne CORR-1 (ROADMAP.md:77) indiquent **16:46**, alors que le commit qui les contient date de **16:45:41** (voir M2) |
| MINEUR : droits de la recette | OK | RECETTE.md:8 couvre réconciliation, annonce, ligne de journal ou repli. RECETTE.md:32 aussi |
| MINEUR : calcul du cycle N | OK | RECETTE.md:20 compte les rapports et les commentaires, puis recoupe avec le journal |
| MINEUR : ordre annonce et vérification | OK | CLAUDE.md:33 annonce après vérification, sinon BLOCAGE. DEMARRAGE_POSTE.md:31 et :48 font de même. Au poste, la recette ne fait que réconcilier (DEMARRAGE_POSTE.md:56) puis annonce une seule fois (RECETTE.md:20) |
| MINEUR : ambiguïté dans P0-08 | OK | P0-08-revue-porte-0.md:48 écrit « docs/ROADMAP.md (le plan) » |
| MINEUR : push refusé | OK | CLAUDE.md:49 réapplique la ligne et « État actuel » sans écraser les autres, 3 essais au plus, jamais de `--force` |

### Critères
| Critère | Verdict |
| --- | --- |
| Corrections du cycle 1 | OK, sauf les heures (M2) |
| Cohérence de CLAUDE.md, PROCESSUS.md, RECETTE.md, DEMARRAGE_POSTE.md, SUIVI.md, prompts/README.md | OK. Les 22 fiches portent toutes la consigne de fin : « directement sur main : règle « Journal de suivi » de CLAUDE.md » (25 occurrences identiques) |
| Cohérence de CORRECTION.md | Mineur (M3) |
| ROADMAP.md exact face aux sources | **KO** : la fusion de #3 manque (MAJ-1). Le journal reconstitué de P-00, P-01 et P0-01 est par ailleurs exact (commits et heures recoupés avec `git log`) |
| ROADMAP.md reflète l'état réel quel que soit l'état des branches | **KO** au moment de la recette (MAJ-1) |
| `prompts/SUIVI.md` sûr et exécutable | OK. N'écrit que ROADMAP.md (SUIVI.md:16, :25, :27), arbre de travail séparé, `--ff-only`, ni reset ni `--force`, 3 essais au plus, commandes `gh` valides |
| Secrets, liens | OK |

### Défauts
| Gravité | Description | Correction attendue |
| --- | --- | --- |
| MAJEUR (MAJ-1) | ROADMAP.md est périmé. La PR #3 a été fusionnée le 2026-12-03T16:44:33Z (`42e2d2b`). Pourtant, à `238afb4` (16:45:41Z) :<br>- P0-01 est encore « en attente de fusion » dans les sessions en vol (ROADMAP.md:21) ;<br>- la tâche « Fusionner la PR #3 » reste ouverte (ROADMAP.md:39) ;<br>- aucune ligne FUSION P0-01 ;<br>- P0-01 manque dans « Sessions fusionnées ».<br>C'est précisément l'exigence du fondateur. En plus, la PR #4 est en conflit avec `main` (README.md) | Fusionner `origin/main` dans la branche (pas de rebase forcé). Résoudre le conflit README en gardant les deux côtés. Dans ROADMAP.md :<br>- ajouter `2026-12-03 16:44 \| P0-01 \| FUSION \| Fondateur \| 42e2d2b \| #3` ;<br>- passer P0-01 dans « Sessions fusionnées » ;<br>- clore la tâche de fusion ;<br>- rendre relatifs les liens `blob/session/P0-01-socle/...` (lignes 71 à 74), car les fichiers sont maintenant sur `main`.<br>Autre voie, avec l'accord du fondateur : fusionner #4 puis lancer aussitôt `prompts/SUIVI.md` |
| MINEUR (M2) | ROADMAP.md:15 et :77 indiquent 16:46, une heure postérieure au commit (16:45:41). Le défaut du cycle 1 est donc répété | Heure réelle, 16:45 au plus. La mention « (ce commit) » peut rester, faute de pouvoir citer son propre hash |
| MINEUR (M3) | CORRECTION.md:25 dit « directement sur main » sans renvoyer au repli « Entrée de suivi ». Or les corrections cloud sont le cas courant. RECETTE.md:32 a reçu ce complément, pas CORRECTION.md | Ajouter « (ou par le repli « Entrée de suivi » si le push sur main t'est interdit : règle « Journal de suivi » de CLAUDE.md) » |
| MINEUR (M4) | La description de la PR #4 ne reprend pas la section « Corrections du cycle 1 », pourtant exigée par CORRECTION.md:24 | Copier la table de `docs/rapports/P-02.md` dans la description |

### Recette manuelle avant fusion
- [ ] Résoudre le conflit README avec `main` (garder les deux côtés).
- [ ] Après fusion, lancer `prompts/SUIVI.md` au poste pour ajouter RECETTE-2 et FUSION de P-02 (les entrées des sessions cloud sont reportées par ce moyen).

### Remarques
- ROADMAP.md:22 contient une cellule de trop : « Agent dev, puis agent de recette », un reste de la version précédente. Le rendu GitHub la masque, mais elle est à supprimer.
- ROADMAP.md:33 donne « ☁️ ou 💻 » pour P0-02, P0-06 et P0-07, alors que leurs fiches et le README indiquent ☁️.
- La table « Corrections » de `docs/rapports/P-02.md` ne cite pas de commit. Tout est dans `238afb4`.
- SUIVI.md:20 utilise `per_page=30` sans pagination. Il faudra paginer au-delà de 30 PR, ce qui arrivera avec les PR hebdomadaires de P1-14.
- P-02 modifie ROADMAP.md dans sa propre PR. C'est contraire à CLAUDE.md:53, mais justifié : le fichier est créé ici (amorçage), et le rapport le dit.
- Le cycle 1 du rapport est daté du commit 16:45:41 et le commentaire posté à 16:45:46. La ligne RECETTE-1 à 16:44 est plausible.
