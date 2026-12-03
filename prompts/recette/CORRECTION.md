# Prompt de correction après recette

| Fiche | |
| --- | --- |
| **Environnement** | Le même que la session d'origine (voir son fichier). |
| **Clés** | Les mêmes que la session d'origine. |
| **Quand** | Le dernier rapport de recette de la PR a le verdict À CORRIGER. |

## Prompt à lancer

Remplacer `<NUMÉRO_PR>` puis coller :

```text
Tu es l'agent de développement du projet standard_artisan. Tu travailles en français.

La PR #<NUMÉRO_PR> (dépôt henribesnard/standard_artisan) a reçu un rapport de recette « À CORRIGER ».

1. Lis CLAUDE.md, ROADMAP.md, docs/PROCESSUS.md, le fichier de session concerné dans prompts/sessions/, puis le DERNIER rapport de recette (docs/rapports/<ID>-recette-cycle-<N>.md sur la branche, aussi posté en commentaire de la PR).
2. Récupère la branche de la PR à jour (git fetch origin <branche> && git checkout <branche> && git pull --ff-only, car l'agent de recette y a poussé son rapport) et travaille dessus (pas de nouvelle branche, pas de réécriture d'historique).
3. Annonce ta passe dans ROADMAP.md (règle « Journal de suivi » de CLAUDE.md : réconciliation, puis session « 🚧 En cours », passe CORR-<N>, N = numéro du cycle de recette corrigé).
4. Corrige chaque défaut BLOQUANT et MAJEUR. Pour un MINEUR, corrige-le s'il est dans le périmètre, sinon ajoute-le aux « Suites proposées » de la PR.
5. Si tu contestes un défaut, ne l'ignore pas : explique pourquoi dans la description de la PR, avec une preuve.
6. Relance tous les tests. Pousse les commits sur la branche de la PR.
7. Complète ton rapport de fin de session docs/rapports/<ID>.md avec une section « Corrections du cycle N » qui liste chaque défaut et le commit qui le corrige. Committe et pousse. Reprends la même section dans la description de la PR.
8. En dernier, consigne ta passe dans ROADMAP.md, directement sur main (ou par le repli « Entrée de suivi » si le push sur main t'est interdit : règle « Journal de suivi » de CLAUDE.md) : ligne CORR-<N> (commits, défauts corrigés ou contestés), « État actuel » : prochaine action = RECETTE-<N+1>.
9. Ne fusionne pas. Une nouvelle recette sera lancée dans une session neuve ; c'est elle qui fusionnera si elle rend ACCEPTÉ.
```
