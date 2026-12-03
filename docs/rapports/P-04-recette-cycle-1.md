## Rapport de recette — [P-04] Dossier .claude ignoré et vérification du dépôt propre (cycle 1)

**Verdict : ACCEPTÉ**

Commit recetté : `b22818e` · Environnement : ☁️ · Date : 2026-12-03

PR de documentation pure (`.gitignore` et prompts) : l'étape 4 se réduit au contrôle du comportement réel de git, des liens et de la cohérence des tableaux. Les essais ont été faits dans un clone jetable, supprimé ensuite ; la copie de travail est restée propre.

### Exécution
| Commande | Résultat |
| --- | --- |
| `mkdir .claude && echo '{}' > .claude/settings.local.json && git status --porcelain --untracked-files=no` | vide |
| `git status --porcelain` (même état) | vide : `.claude/` est ignoré |
| `git check-ignore -v .claude/settings.local.json` | `.gitignore:21:.claude/` |
| `echo >> README.md && git status --porcelain --untracked-files=no` | ` M README.md` : l'arrêt est conservé |
| `git checkout -- README.md && git status --porcelain --untracked-files=no` | vide |
| `touch autre.txt` puis les deux `git status --porcelain` | `-uno` : vide ; sans option : `?? autre.txt` |
| `git merge --ff-only` de `8710840` vers `b22818e` avec `.claude/` présent | avance rapide OK |
| idem avec un fichier non suivi `docs/rapports/P-04.md` en conflit | refusé (« Please move or remove them… Aborting »), fichier local intact : aucune perte possible |
| `git ls-files \| grep -i claude` · `git ls-files -ci --exclude-standard` | seul `CLAUDE.md` (racine, non concerné) · aucun fichier versionné ignoré |
| `grep -rn "git status" CLAUDE.md prompts` | 4 occurrences : les 3 modifiées et P0-05 l. 54 (contrôle d'indexation, sans rapport) |
| Check-runs sur `b22818e` | « Lint, format, typage, tests » et « Tests des règles d'urgence » : success |

### Critères d'acceptation
| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Un dossier `.claude/` non suivi n'arrête plus la synchronisation | OK | essais 1 à 3 ci-dessus |
| 2 | Une modification non commitée d'un fichier suivi l'arrête toujours | OK | ` M README.md` |
| 3 | CLAUDE.md étape 0, SUIVI.md étape 1 et DEMARRAGE_POSTE.md (2 prompts) cohérents | OK | `CLAUDE.md:11`, `prompts/SUIVI.md:18`, `prompts/DEMARRAGE_POSTE.md:27` et `:44` : même commande, même règle, `pull --ff-only` maintenu |
| 4 | Plus aucun prompt (recette, correction, fiches) n'exige un dépôt entièrement vide | OK | `prompts/recette/RECETTE.md` et le prompt de correction renvoient à CLAUDE.md ; aucune autre occurrence |

### Invariants et sécurité
| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | diff et 2 commits relus ; aucun fichier versionné caché par la nouvelle règle |
| Invariants produit concernés | Sans objet | aucun code produit |
| Périmètre respecté | OK | 6 fichiers : `.gitignore`, `CLAUDE.md`, `README.md`, `prompts/SUIVI.md`, `prompts/DEMARRAGE_POSTE.md`, rapport |
| README et ADR à jour | OK | ligne P-04 « ✅ Fusionnée · #6 », lien relatif valide ; « Où en est-on ? » inchangé à juste titre ; pas d'ADR attendu |
| Résultats simulés signalés | Sans objet | rapport de l'auteur conforme au modèle et exact |

### Défauts
| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR | « signale-les seulement s'ils ne sont pas ignorés » : la commande prescrite (`--untracked-files=no`) ne montre jamais les fichiers non suivis ; il faut un `git status` sans option pour les voir. | `CLAUDE.md:11` | Suite proposée : préciser « (visibles avec `git status --porcelain`) » ou retirer la demande de signalement. |

### Fusion
- Garde-fous : verdict ACCEPTÉ / CI à vérifier sur le commit de ce rapport / sans conflit (`mergeable_state` clean) / tête inchangée depuis `b22818e` à part ce rapport / aucune décision du fondateur en attente → résultat dans le commentaire « Entrée de suivi ».
- Résultat : voir l'entrée de suivi de la PR #6.

### Recette manuelle à faire par le fondateur avant fusion
- Aucune.

### Remarques non bloquantes
- Ignorer tout `.claude/` empêchera de versionner plus tard une configuration partagée (`.claude/settings.json`, `.claude/skills/`) sans `git add -f`. Si le besoin apparaît, remplacer par `.claude/settings.local.json` et les fichiers locaux.
- Au poste, faire `git pull` sur `main` avant de relancer `prompts/SUIVI.md` : l'ancienne règle reste lue tant que la copie locale n'est pas à jour (déjà dit dans le rapport de l'auteur).
