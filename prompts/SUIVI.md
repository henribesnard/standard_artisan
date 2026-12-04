# Prompt de mise à jour du journal (ROADMAP.md)

| Fiche | |
| --- | --- |
| **Environnement** | 💻 poste local (il faut pouvoir pousser sur `main`) |
| **Clés API** | Aucune. GitHub CLI connecté (`gh auth status`) |
| **Quand** | Après chaque fusion de PR, et au moins une fois par jour de travail quand des sessions cloud ont tourné |
| **Durée** | Quelques minutes |
| **Écrit** | Seulement `ROADMAP.md`, directement sur `main` |

Les sessions cloud ne peuvent pas écrire sur `main` : elles laissent leur entrée en commentaire « Entrée de suivi » sur leur PR. Ce prompt les reporte, ajoute les fusions, et remet « État actuel » en accord avec la réalité.

## Prompt à lancer

```text
Tu travailles en français sur le projet standard_artisan, sur mon poste local. Ta seule tâche est de mettre à jour le journal ROADMAP.md. Tu ne modifies aucun autre fichier.

1. Synchronise le dépôt selon l'étape 0 de CLAUDE.md (aucune modification de fichier suivi selon git status --porcelain --untracked-files=no, les fichiers non suivis comme .claude/ ne bloquent pas ; git fetch origin, git checkout main, git pull --ff-only ; arrêt sur toute erreur, jamais de reset ni de --force).
2. Lis la section « Journal de suivi » de CLAUDE.md et ROADMAP.md.
3. Liste les PR : gh api "repos/henribesnard/standard_artisan/pulls?state=all&per_page=100&page=1" (puis page=2… tant que la page est pleine). Pour chacune, lis ses commentaires (gh api repos/henribesnard/standard_artisan/issues/<n>/comments) et ses rapports dans docs/rapports/ (sur main ou sur la branche de la PR).
4. Ajoute en bas du « Journal des passes », dans l'ordre chronologique :
   - chaque commentaire « Entrée de suivi » pas encore reporté ;
   - chaque passe visible dans une PR (commits de développement ou de correction, rapports ou commentaires de recette) qui n'a ni ligne ni entrée de suivi, en la marquant « reconstituée » ;
   - ensuite seulement, chaque fusion ou fermeture qui n'a toujours pas de ligne FUSION (date = merged_at, acteur = Fondateur faute d'entrée qui dise autre chose). Jamais deux lignes FUSION pour la même PR : une fusion faite par l'agent de recette arrive par son « Entrée de suivi », qui fait foi.
   Ne modifie aucune ligne existante, sauf pour rendre relatifs des liens vers une branche fusionnée.
5. Mets à jour « 1. État actuel » : sessions en vol, prochaine étape (à faire avant la session suivante, dans l'ordre), sessions fusionnées, prêtes à lancer (d'après docs/ROADMAP.md et le README), tâches du fondateur, points d'attention, date et auteur de la mise à jour.
6. Committe ROADMAP.md seul (« [suivi] Mise à jour du journal ») et pousse-le sur main avec la méthode worktree de CLAUDE.md. Si le push est refusé, recommence à l'étape 1 (3 essais au plus).
7. Résume-moi en 5 lignes : ce qui a été ajouté, l'état actuel, la prochaine action et qui doit la faire.
```
