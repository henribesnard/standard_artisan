## Rapport de recette — [P0-02] Spécifications fonctionnelles et scripts d'appel (cycle 1)

**Verdict : À CORRIGER**

Commit recetté : `e42e185` · Environnement : ☁️ · Date : 2026-12-04

PR #7, branche `session/P0-02-specifications`. Agent de recette distinct, sans le contexte du développeur.

### Périmètre après la correction de branche (CORR-1)

Le commit P0-06 `26f5d47`, arrivé par erreur, est bien annulé par `e42e185` : `git diff 26f5d47^ e42e185 --stat` ne montre plus que `docs/rapports/P0-02.md` (le commit `a2dc874` du numéro de PR). Aucun fichier `docs/renvoi/`, `docs/resultats/matrice-renvoi.md` ni `docs/rapports/P0-06.md` ne reste dans le diff de la PR. Le diff final touche 12 fichiers : `docs/specs/` (9), `README.md`, `docs/TACHES_MANUELLES.md` et `docs/rapports/P0-02.md`.

**Mais il reste du contenu P0-07** : le commit `424a675` (P0-02 DEV-1) modifie aussi les lignes H-06 et H-07 de `docs/TACHES_MANUELLES.md` avec des liens vers les livrables P0-07 (défaut M5).

### Exécution

PR de documentation : contrôle des liens, de la cohérence et du YAML, plus la suite du dépôt pour s'assurer que rien n'est cassé.

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` puis `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `87 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `uv run pytest -q` | `6 passed` (au premier essai, 5 échecs `ModuleNotFoundError: No module named 'core'` dus à un `.venv` local périmé ; `uv sync --all-extras --reinstall-package standard-artisan` a réglé le problème, qui ne vient pas de la PR) |
| `uv run pytest -m urgences -q` | code 5, `6 deselected` (aucun test d'urgence, toléré jusqu'à P1-05) |
| CI GitHub sur `e42e185` (`check-runs`) | « Lint, format, typage, tests » : success · « Tests des règles d'urgence » : success |
| `yaml.safe_load(docs/specs/urgences.yaml)` | 31 expressions, 202 variantes ; identifiants uniques ; `script` = `categorie` pour chaque entrée ; 1 doublon (« ça sent le brûlé », lignes 247 et 249) |
| Contrôle des liens relatifs des `.md` modifiés (script Python) | 6 liens cassés, tous dans `docs/TACHES_MANUELLES.md` lignes 14-15 (cibles P0-07 absentes de la branche et de `main`) ; liens de `docs/specs/` et du rapport OK |
| Simulation d'un détecteur naïf (mot entier, sans casse ni accents) sur `urgences.yaml` | Déclenche l'urgence sur 8 phrases ordinaires sur 8 (voir M3) |
| Vérification web des numéros | GRDF 0 800 47 33 33 confirmé par plusieurs sources (le site grdf.fr n'a pas répondu depuis cet environnement). Consignes CO de Santé publique France : aérer, arrêter les appareils à combustion, sortir, appeler le 15, le 18 ou le 112 |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Les 10 intentions listées avec déclencheurs, données et issue | OK | `docs/specs/intentions-v1.md` : 10 sections, chacune avec « Déclencheurs », « Informations à recueillir », « Issue attendue », plus le tableau récapitulatif |
| 2 | `urgences.yaml` valide, ≥ 30 expressions dont variantes orales | OK (avec réserve M3) | 31 expressions, 202 variantes, parseur `yaml.safe_load`. Variantes orales présentes (« ça pue le gaz », « des tincelles », « je me suis pris le jus »). Réserve : les mots isolés rendent la liste inutilisable telle quelle (M3) |
| 3 | Script d'urgence et phrase d'accueil mot pour mot, marqués « à valider par un juriste (H-08) » | OK | `urgences.md:40` et `accueil-et-rgpd.md:28` portent la mention ; les textes sont mot pour mot, numéros écrits en toutes lettres |
| 4 | Numéros d'urgence vérifiés sur une **source officielle**, avec la date | **KO** | GRDF : grdf.fr, daté. **18 et 112 : matmut.fr** (`urgences.md:28`, `urgences.yaml:16,30,34`), site d'un assureur, pas une source officielle (M4) |
| 5 | Définitions de `criteres-mvp.md` calculables sans interprétation | OK avec mineurs | Formules et exemple chiffré cohérents (100 − 5 − 8 − 2 = 85, 48/85 = 56,5 %). Deux points à préciser : m1 (urgence mal orientée) et m2 (« rendez-vous posé ») |
| 6 | Aucun prix, délai d'intervention ou diagnostic promis | OK | `grep -iE "€|euros|tarif|prix|délai|minutes|diagnostic"` sur `docs/specs/*.md` : seules des interdictions (« ne donne jamais ») et un délai de silence technique (`parcours-appel.md:98`) |

**Recette spécifique de la fiche :**

- Script d'urgence relu comme un appelant paniqué : les scripts gaz et incendie sont courts, clairs et dans un ordre sûr pour une **fuite de gaz** et un **incendie**. En revanche, le script électrique n'est pas sûr dans son ordre (M1), et le CO reçoit les consignes d'une fuite de gaz (M2).
- Aucun prix, délai ni diagnostic dans les scripts : OK (critère 6).
- Cohérence `fiche-type.md` / `criteres-mvp.md` : les 6 conditions de « fiche complète » sont identiques (`fiche-type.md:50-57`, `criteres-mvp.md:24-31`). OK.

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | `git log -p origin/main..HEAD` : aucun jeton, mot de passe ni URL avec identifiants. Seul numéro de téléphone : l'exemple fictif « 06 12 34 56 78 » (`fiche-type.md`), voir remarques. `.gitignore` et `.env.example` non modifiés |
| Invariants produit concernés | Partiel | (1) annonce IA dès la première phrase : OK. (2) urgences par règles déterministes : principe OK, mais le lexique déclencherait l'urgence sur des appels ordinaires (M3). (3) le LLM ne décide ni urgence, ni prix, ni délai : OK. (4) pas d'audio par défaut, 30 jours au plus, UE : OK. (5) pas d'appel sortant : OK. (6) pas de divulgation agenda/adresse : OK (`parcours-appel.md:131`, `intentions-v1.md` § 7). (7) lien complet sur le domaine de la marque : OK (`fiche-type.md`). (8) non concerné |
| Périmètre respecté | **KO** | P0-06 bien retiré. Mais lignes H-06 et H-07 de `docs/TACHES_MANUELLES.md` réécrites avec le contenu P0-07 (M5) |
| README et ADR à jour | OK | README tel qu'après fusion : P0-02 ✅ #7, P0-03 ⏳, « Où en est-on ? » à jour, lien vers `docs/specs/`. Pas d'ADR attendu. Conflit attendu avec #8 et #9 sur « Étape actuelle / suivante » (connu, consigné dans ROADMAP.md) |
| Résultats simulés signalés | OK | Le rapport dit que les variantes orales sont une estimation, à compléter avec le corpus réel |
| Rapport de session | Partiel | `docs/rapports/P0-02.md` existe et suit le modèle. Il affirme à tort des « sources officielles » pour 18 et 112 (M4) et n'a pas trace de CORR-1 (m5) |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MAJEUR | **M1 — Script électrique : ordre non sûr.** « Ne touchez à rien » puis « coupez le disjoncteur général », et seulement ensuite « s'il y a de l'eau près du tableau, sortez ». Un appelant paniqué devant un tableau mouillé (déclencheur `elec_03`) peut toucher le disjoncteur avant d'entendre la consigne sur l'eau. L'électrocution (`elec_08`) aboutit à ce script, qui ne dit ni d'appeler le 15/112 pour une personne blessée, ni de ne pas toucher la victime | `docs/specs/urgences.md:72-82`, `urgences.yaml` `scripts.electrique` et `elec_08` (l. 369-383), `dossier-juriste.md` § 4 | Mettre le cas eau/fumée en premier (ne pas approcher le tableau, sortir, 18/112), ne proposer de couper le disjoncteur que hors présence d'eau ; traiter l'électrocution (personne touchée : ne pas la toucher, 15 ou 112). Reporter dans le YAML et le dossier juriste |
| MAJEUR | **M2 — Le CO reçoit le script d'une fuite de gaz.** Les déclencheurs CO (`gaz_04`, `gaz_05`, `gaz_12` : « mal à la tête et chaudière ») mènent au script gaz : « n'éteignez rien », GRDF en premier, pas d'aération, pas de 15. Les consignes officielles pour le CO (Santé publique France) : aérer, arrêter les appareils à combustion si possible, sortir, appeler le 15, le 18 ou le 112. GRDF ne traite pas une intoxication | `docs/specs/urgences.md:44-58`, `urgences.yaml:80-108,166-174` et `scripts.gaz_co` | Script CO distinct (catégorie `co` dans le YAML) aligné sur une source officielle datée, ou script gaz adapté qui distingue les deux cas ; mettre à jour le dossier juriste (question 8) |
| MAJEUR | **M3 — Mots isolés qui déclenchent l'urgence sur des appels ordinaires**, y compris les réponses aux questions de qualification de la même spec (« Quel type de chaudière ? gaz, fioul », `qualification-par-metier.md`). Simulation en mot entier : « entretien de ma chaudière gaz » → `gaz_03` ; « C'est au 12 rue des Lilas » → `gaz_05` (« c'est au ») ; « Il n'y a pas le feu » → `feu_02` ; « la flamme de la chaudière ne s'allume plus » → `feu_03` ; « ramoner le conduit de fumée » → `feu_01`. « ga » (`l. 72`) est pire encore en sous-chaîne. Le script d'urgence interromprait la majorité des appels de chauffagiste | `docs/specs/urgences.yaml:70,72,101-103,194,208,222` ; `urgences.md:12`, `urgences.yaml:12` (« un seul mot-clé suffit ») | Distinguer les expressions qui déclenchent seules et les mots ambigus (qui exigent un contexte : « odeur », « fuite », « sent »…), écrire la règle de correspondance (mot entier, normalisation), et ajouter au YAML une liste de **contre-exemples** qui ne doivent pas déclencher, pour les tests de P1-05. Assumer par écrit l'arbitrage entre faux positifs et faux négatifs (aucun faux négatif toléré) |
| MAJEUR | **M4 — Critère 4 KO : 18 et 112 non vérifiés sur une source officielle.** Source citée : matmut.fr (assureur). Le rapport de session affirme « vérifiés sur des sources officielles » | `urgences.md:28`, `urgences.yaml:16,30,34`, `docs/rapports/P0-02.md:14,36` | Citer une source officielle datée (par exemple service-public.gouv.fr, fiche F33954 « Quels sont les numéros en cas d'urgence »), corriger le rapport |
| MAJEUR | **M5 — Hors périmètre et liens cassés.** Les lignes H-06 et H-07 de `docs/TACHES_MANUELLES.md` portent le contenu de P0-07 (Batappli, guide d'entretien, courriels…) avec 6 liens vers des fichiers absents de la branche et de `main`. La fiche P0-02 n'autorise dans ce fichier que le lien H-08 | `docs/TACHES_MANUELLES.md:14-15` | Reprendre ces deux lignes telles qu'elles sont sur `main` ; ne garder que la modification de H-08 |
| MINEUR | **m1 — « Urgence mal orientée » mesurée par le détecteur lui-même.** Le dénominateur (« appels contenant un mot-clé ») vient de `urgence_detectee` : un mot-clé raté par le détecteur n'est jamais compté, le taux vaut 0 % par construction | `criteres-mvp.md:37-40,89` | Préciser la vérité terrain : annotation de la relecture hebdomadaire et corpus de test (P0-03), indépendants du détecteur |
| MINEUR | **m2 — « Rendez-vous posé » (étude) contre « créneau posé ou proposé, à confirmer compris »** | `criteres-mvp.md:31`, `fiche-type.md:57`, étude l. 50 | Dire explicitement si « à confirmer » compte pour l'indicateur clé |
| MINEUR | **m3 — Opposition incohérente.** La variante courte propose de s'opposer à la **transcription** ; le parcours limite l'opposition à l'audio et dit que la transcription « n'est pas conservée au-delà de l'appel », alors que la table de conservation donne 30 jours. Base légale « consentement » pour l'audio, mais mécanisme d'opposition (opt-out) | `accueil-et-rgpd.md:32,75,81`, `parcours-appel.md:141` | Aligner les trois textes et ajouter la question consentement/opt-out au dossier juriste |
| MINEUR | **m4 — Références du dossier juriste.** Le lien EUR-Lex de la directive 2024/2853 pointe vers `OJ:C_202606005` (série C, pas la série L des directives), invérifiable ici ; question 14 : « loi du 11/08/2026 » alors qu'il s'agit de la loi 2025-594, en vigueur le 11/08/2026 | `dossier-juriste.md:109,121` | Lien ELI officiel de la directive (ou la source de l'étude) ; nommer la loi 2025-594 |
| MINEUR | **m5 — Rapport de session sans la passe CORR-1** (journal limité à DEV-1, section « Corrections après recette » vide) | `docs/rapports/P0-02.md` | Ajouter CORR-1 (revert `e42e185`) et la correction de ce cycle |
| MINEUR | **m6 — Doublon** « ça sent le brûlé » dans `feu_05` | `urgences.yaml:247,249` | Supprimer le doublon |

### Fusion

- Garde-fous : verdict **KO** (À CORRIGER) / CI OK (2 check-runs success sur `e42e185`) / conflit : `mergeable` non calculé par GitHub au moment de la recette / tête inchangée OK / décision du fondateur en attente : aucune
- Résultat : **non fusionnée**, verdict À CORRIGER. Prochaine action : passe CORR-2 avec [prompts/recette/CORRECTION.md](../../prompts/recette/CORRECTION.md), puis recette cycle 2.

### Recette manuelle à faire par le fondateur avant fusion

- Aucune (session sans 📱). La relecture des scripts par un juriste (H-08) reste exigée avant tout test avec du public, pas avant la fusion.

### Remarques non bloquantes

- Les questions de qualification invitent l'appelant à manipuler (« avez-vous vérifié le disjoncteur du chauffe-eau ? », « essayé de le purger ? », « la ventouse ? »). Ce n'est pas un diagnostic, mais ces consignes pourraient être soumises au juriste avec les scripts.
- Pour les exemples, préférer une plage de numéros fictifs réservée par l'ARCEP plutôt que « 06 12 34 56 78 ».
- Intention 6 : « contacter par e-mail » suppose de donner une adresse e-mail de l'artisan ; préciser laquelle (adresse publique de l'entreprise).
- `.venv` local périmé au démarrage (Python 3.13 local, 3.12 en CI) : sans lien avec la PR.
- ROADMAP.md : les lignes CORR-1 de P0-02 et P0-07 sont datées 06:30 et 06:33, alors que le commit `e42e185` date de 06:18 et que la recette a démarré vers 06:20. Les heures du journal doivent rester celles des faits.
- Les PR #7, #8 et #9 modifient les mêmes lignes du README : après la fusion de la première, les suivantes demanderont une fusion de `main` (déjà consigné dans ROADMAP.md).
