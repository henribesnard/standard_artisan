# P0-05 — Banc d'essai STT : exécution et décision

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S3 |
| **Environnement** | 💻 **Poste local** du fondateur (le corpus audio contient des voix réelles et ne quitte pas le poste) |
| **Clés API** | `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY` dans le `.env` local |
| **Domaines réseau** | `api.mistral.ai`, `api.gladia.io`, `api.deepgram.com`, API Adresse |
| **Dépend de** | P0-04 |
| **Tâches manuelles prérequises** | **H-01** (comptes), **H-04** (corpus enregistré et annoté, dans `corpus/` ignoré par git ou hors dépôt) |
| **Débloque** | P0-08, P1-04 |
| **Branche** | `session/P0-05-banc-stt-resultats` |
| **Périmètre de fichiers** | `docs/resultats/banc-stt/`, `docs/decisions/ADR-0002-stt.md`, `bench/` (corrections mineures seulement), `README.md` |

## Contexte

Le banc est prêt (P0-04) et le fondateur a enregistré le corpus (H-04). Il faut maintenant mesurer et décider. Critère de la porte 0 : **taux d'erreur sur les adresses inférieur à 10 % après vérification BAN**.

## Objectif

Exécuter le banc sur le corpus réel, produire un rapport chiffré et rédiger l'ADR-0002 (fournisseur STT principal et de repli).

## Livrables

1. Exécution complète sur les trois fournisseurs (et variantes de réglage de latence pour Voxtral si disponibles).
2. `docs/resultats/banc-stt/rapport.md` : tableau comparatif (WER, erreurs par entité avant et après BAN, latence p50 / p95, coût par minute), analyse des erreurs typiques **anonymisées** (exemples reformulés, jamais d'extrait audio ni de vraie adresse de personne), limites du corpus (taille, représentativité).
3. Les CSV agrégés (sans transcription brute nominative).
4. `docs/decisions/ADR-0002-stt.md` : fournisseur principal, fournisseur de repli, réglages, signal de réévaluation.
5. Verdict sur le critère de la porte 0 (atteint / non atteint / non concluant), avec l'intervalle d'incertitude lié à la taille du corpus.

## Critères d'acceptation

- [ ] Le rapport indique le nombre d'appels, la durée totale et la répartition des conditions.
- [ ] Les chiffres du rapport sont reproductibles avec la commande documentée.
- [ ] Le critère « adresses < 10 % après BAN » est évalué explicitement pour chaque fournisseur.
- [ ] L'ADR-0002 justifie le choix par les mesures et prévoit un repli.
- [ ] Aucune donnée personnelle (audio, transcription brute nominative, adresse de particulier) n'est dans la PR.

## Points de vigilance

- Si le corpus a moins de 30 appels, le dire et qualifier le résultat de « indicatif ».
- Si un fournisseur échoue techniquement (quota, panne), le noter : ne pas extrapoler.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français, sur le poste local du fondateur.
Tu exécutes la session P0-05 — Banc d'essai STT : exécution et décision.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/resultats/banc-stt/FORMAT.md, docs/corpus/, puis prompts/sessions/P0-05-banc-stt-execution.md en entier.
2. Vérifie : P0-04 fusionnée ; le dossier de corpus existe et est ignoré par git (git check-ignore) ; les trois clés sont présentes dans .env (sans afficher leur valeur). Demande-moi le chemin du corpus s'il n'est pas dans corpus/.
3. Lance le banc sur les trois fournisseurs. Surveille les erreurs de quota et relance si besoin.
4. Rédige le rapport, les CSV agrégés anonymisés et l'ADR-0002. Évalue explicitement le critère de la porte 0.
5. Avant de committer, vérifie qu'aucun audio, aucune transcription brute nominative et aucune adresse de particulier n'est indexé (git status, git diff --cached).
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-05.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-05 ✅, P0-08 ⏳ si H-05, H-06 et H-07 sont faits), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recette en ☁️ possible (pas besoin du corpus) : relire la cohérence entre CSV agrégés, rapport et ADR.
- Recalculer une moyenne et un p95 à partir des CSV.
- Chercher toute trace de donnée personnelle dans le diff.
