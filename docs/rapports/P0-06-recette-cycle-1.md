## Rapport de recette — [P0-06] Kit de la matrice de renvoi d'appel (cycle 1)

**Verdict : À CORRIGER**

Commit recetté : `148c0a1` · Environnement : ☁️ · Date : 2026-12-04 06:28 UTC

PR : [#8](https://github.com/henribesnard/standard_artisan/pull/8) · Branche : `session/P0-06-kit-renvoi` · Fiche : [prompts/sessions/P0-06-kit-matrice-renvoi.md](../../prompts/sessions/P0-06-kit-matrice-renvoi.md)

Cycle 1 : aucun rapport `P0-06-recette-cycle-*.md` sur la branche, aucun commentaire de recette sur la PR, aucune ligne RECETTE de P0-06 dans le journal.

### Exécution

Session de documentation. Les tests et le lint ont quand même été lancés pour vérifier que la PR ne casse rien.

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | OK. Un premier `uv sync` sans `--all-extras` avait laissé 5 tests de fumée en `ModuleNotFoundError` (paquet pas encore installé en mode éditable). Ce n'est pas lié à la PR : la CI utilise `--all-extras` |
| `uv run pytest -q` | `6 passed in 0.02s` |
| `uv run pytest -m urgences -q --no-header` | `6 deselected`, code 0 (tolérance de P0-01, sans rapport avec cette PR) |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `83 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| Contrôle des liens relatifs (script local) sur `README.md`, `docs/TACHES_MANUELLES.md`, `docs/rapports/P0-06.md`, `docs/renvoi/*.md`, `docs/resultats/matrice-renvoi.md` | `liens cassés: 0` |
| CI GitHub sur `148c0a1` | `Lint, format, typage, tests` : success · `Tests des règles d'urgence` : success |
| `git merge-tree --write-tree origin/main HEAD` | Pas de conflit avec `main` au moment de la recette |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Au moins 4 opérateurs de réseau et 1 MVNO couverts, sur iOS et Android | **KO (partiel)** | `codes-operateurs.md` couvre bien Orange/Sosh, SFR/RED, Bouygues/B&You et Free (§ 2.1 à 2.4), plus 6 MVNO (§ 2.5). La grille donne des tableaux iPhone et Android pour les 4 réseaux. Pour le MVNO, en revanche, il n'y a aucun tableau : `matrice-renvoi.md:192-196` ne contient que « *(Mêmes tableaux iPhone et Android, à remplir.)* ». Le MVNO n'est donc pas couvert sur iOS et Android dans la grille |
| 2 | Chaque code cité a une source et une date, ou la mention « non vérifié » | **KO** | (a) Le tableau des codes universels (`codes-operateurs.md:13-28`, 14 codes dont `##002#` et `##004#`) n'a ni colonne de source ni date. Le titre cite « 3GPP TS 22.030 » sans version, date ni lien. (b) `#43#`, `*43#` et `*#43#` (l. 48, 151) n'ont pas de source. La mention « non vérifié spécifiquement pour SFR/Bouygues/Free » vise le comportement, pas le code. (c) Contrôle par sondage contre les sources : `**004*N°#` pour SFR est attribué à Rappli (l. 59), mais la page Rappli SFR/RED ne contient pas `**004*` (elle donne `*61*`, `*67*`, `*62*` et `##002#`). (d) La synthèse du § 3 (l. 136-137) affirme `**004*` « Oui » et un délai maximal de 30 s pour Prixtel et NRJ Mobile, sans source, alors que le § 2.5 les marque « non vérifié » |
| 3 | La grille couvre tous les cas du protocole et se remplit sans interprétation | **KO** | Les 12 cas (1a à 12, avec 8a et 8b) figurent bien pour les 4 réseaux. Mais la règle qui transforme la grille en verdict existe en deux versions incompatibles et dépend d'un comportement contradictoire de `##002#` (défauts M1 et M2). Le MVNO n'a pas de tableau (critère 1). La valeur « partiel » du récapitulatif (`matrice-renvoi.md:204-208`) n'est pas définie |
| 4 | La règle de décision de la porte 0 est écrite | OK, avec réserve | `matrice-renvoi.md:226-260` et `protocole-tests.md:299-331` : 4 conditions et un tableau 4/4 à 0/4. Elle est écrite, mais deux fois et de façon différente (M2) |

**Recette spécifique de la fiche.**

- **Protocole suivi mentalement avec un iPhone :** chaque cas de renvoi est faisable au clavier, sans menu de renvoi : `**61*`, `**67*`, `**62*`, `**004*`, `*#61#`, `##61#`, `##002#`, `#43#` et `*43#` passent par l'app Téléphone. Seuls 8a (VoLTE), 8b (appels Wi-Fi) et 9 (mode avion) passent par des réglages iOS, et ces menus existent. Les chemins donnés sont plausibles. Verdict : OK.
- **3 codes ou valeurs vérifiés contre leur source citée** (consultation le 2026-12-04) :
  1. Free, 0,05 €/min même en illimité ([Safina](https://safina.ai/fr/guides/renvoi-appels-free-mobile/)) : **conforme** (« chaque appel renvoyé hors messagerie est facturé 0,05 €/min, même sur le forfait illimité 19,99 € »).
  2. Orange, délai de 20 s non paramétrable selon [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) : **conforme**. Le tableau de Selectra indique « Aucun : durée non paramétrable » et donne le code `**61*numéro*11#`. Précision : la page est datée du 5 septembre 2026, alors qu'elle est citée « 12/2026 » (date de consultation, non signalée comme telle).
  3. SFR, `**004*N°#` attribué à [Rappli](https://www.rappli.fr/blog/renvoi-appel-sfr-red.html) : **non conforme**, `**004*` est absent de la page.
  - En plus : l'effet de `##002#` sur la messagerie, attribué à [Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html), est **déformé**. La page dit « la messagerie opérateur se rétablit souvent automatiquement, mais ce n'est pas garanti par tous les contrats ». Elle ne cite aucun des numéros 888, 123, 660 ou 666 et conseille, en cas d'échec, l'espace client ou le numéro technique du support, et non un appel à la messagerie.

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Diff et 2 commits examinés : aucune clé, aucun jeton, aucune URL avec identifiants. Les numéros sont génériques (`09XXXXXXXX`, `0695600XXX`, numéros courts de messagerie). `.gitignore` et `.env.example` ne sont pas touchés |
| Invariants produit concernés | OK / non concerné | Documentation seulement. Le renvoi vers le 09 de la plateforme reste conforme à l'invariant 5. Aucun appel sortant ni aucune divulgation n'est prévu |
| Périmètre respecté | OK | Fichiers modifiés : `docs/renvoi/` (3), `docs/resultats/matrice-renvoi.md`, `README.md`, `docs/TACHES_MANUELLES.md` (seulement les lignes H-03 et H-05, qui sont des livrables de P0-06) et `docs/rapports/P0-06.md`. Aucune ligne H-xx d'une autre session n'est modifiée |
| README et ADR à jour | OK (mineur) | P0-06 passe à « ✅ Fusionnée » avec #8, et « Étape actuelle / suivante » est cohérente avec `main`. Pas d'ADR attendu. L'environnement passe de ☁️ à 💻 (exécution réelle au poste, déclarée). La PR #9 touche les mêmes lignes « Étape actuelle / suivante » : un conflit est attendu après la fusion de l'une des deux |
| Résultats simulés signalés | OK | Le rapport et la PR disent clairement qu'aucun test réel n'a été fait et que les sources sont secondaires |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MAJEUR (M1) | **`##002#` et la messagerie se contredisent, et la porte 0 en dépend.** Le § 1 dit que `##002#` « désactive aussi le renvoi vers la messagerie ». Les § 2.1 à 2.4 disent que `##002#` « réactive la messagerie » automatiquement, alors que la source citée dit « souvent, mais ce n'est pas garanti ». Le protocole lance `##002#` en préparation (étape 4) puis, au cas 12, attend le retour de la messagerie. La condition 4 de la règle (« la messagerie se restaure ») peut donc déclarer KO un opérateur à cause d'un comportement de contrat sans lien avec le renvoi vers le 09. Le remède proposé (« rappeler le 888/123/660/666 pour la réactiver ») n'a pas de source et ne correspond pas à la source | `codes-operateurs.md:28,47,64,81,100` ; `protocole-tests.md:31-35,249-259,308` ; `matrice-renvoi.md:237,250` | Aligner les quatre sections sur la source (rétablissement non garanti). Au cas 12, annuler avec `##61#` (le cas testé) plutôt que `##002#`. Donner un remède sourcé ou marqué « non vérifié » (par exemple reprogrammer `**61*<n° messagerie>#` ou passer par l'espace client). Dire clairement si l'échec de restauration rend l'opérateur KO ou s'il s'agit d'une limite documentée |
| MAJEUR (M2) | **Deux règles de décision différentes pour la porte 0.** Délai bloquant : « < 10 s ou > 45 s » dans le protocole, « < 10 s et non paramétrable » dans la matrice. Les deux exigent pourtant 15-30 s, si bien que les plages 10-15 s et 30-45 s restent indécidables. La condition 1 « sur au moins un des deux téléphones » n'existe que dans la matrice. La messagerie est bloquante si elle « ne peut pas être réactivée manuellement » dans le protocole, mais dès qu'elle « ne se restaure pas » dans la matrice. Les actions à 3/4 et 2/4 diffèrent. « Partiel » n'est pas défini. Résultat : la grille ne se remplit pas sans interprétation (critère 3) | `protocole-tests.md:299-331` ; `matrice-renvoi.md:204-208,226-260` | Une seule règle, dans `matrice-renvoi.md`, que le protocole cite par un lien. Plages de délai sans trou. Définition de « partiel » et du passage iPhone/Android vers « fonctionne » |
| MAJEUR (M3) | **Codes sans source ni date, et attribution erronée** (critère 2). Le tableau des codes universels n'a pas de source datée. `#43#`, `*43#` et `*#43#` n'ont pas de source. `**004*` pour SFR est attribué à Rappli, qui ne le cite pas. La synthèse affirme des valeurs (`**004*` « Oui », délai maximal de 30 s pour Prixtel et NRJ Mobile) que le § 2.5 marque « non vérifié » | `codes-operateurs.md:13-28,48,59,65,82,101,136-137,151` | Ajouter une source datée (3GPP TS 22.030 avec version et lien, ou une page d'aide d'opérateur) à chaque code universel et à `#43#`. Corriger l'attribution de `**004*` SFR, ou la marquer « non vérifié ». Aligner la synthèse sur le § 2.5 |
| MAJEUR (M4) | **MVNO sans grille** (critère 1, « sur iOS et Android »). La section MVNO de la matrice ne contient aucun tableau | `matrice-renvoi.md:192-196` | Ajouter les tableaux iPhone et Android du MVNO, avec les 12 cas |
| MINEUR (m1) | Rapport de session inexact sur des détails. Date « 2026-12-03 », alors que les commits datent du 2026-12-04 (05:57 et 05:59 UTC). « P0-03 peut avancer en parallèle » est faux : P0-03 dépend de P0-02. Le résumé cite 5 MVNO, le tableau en compte 6. Les affirmations « chaque ligne a une colonne Source · date » et « la matrice couvre iPhone et Android pour chaque opérateur » sont contredites par M3 et M4 | `docs/rapports/P0-06.md:7,25,28,82` | Corriger |
| MINEUR (m2) | Accents manquants dans le protocole : « concu pour etre », « meme », « arreter », « icone », « apparait », « peut etre » | `protocole-tests.md:3,49,53,145,214,331` | Corriger |
| MINEUR (m3) | Le matériel ne concorde pas entre les documents. Le protocole demande iOS 16+, Android 12+ et 5 SIM ; la liste d'achats demande iOS 17+, Android 13+ et 3 à 4 SIM plus un MVNO | `protocole-tests.md:13-15` ; `liste-achats.md:31-32` | Aligner |
| MINEUR (m4) | Les dates des sources sont des dates de consultation (« 12/2026 ») sans être présentées comme telles. Exemple : la page Selectra est datée du 05/09/2026. Les offres et prix de la liste d'achats (Mobicarte Mini web 2,99 €, Pass Free S 4,99 €, etc.) n'ont pas de source | `codes-operateurs.md` (colonne Source · date) ; `liste-achats.md:19-23` | Écrire « consulté le 2026-12-xx ». Marquer les prix « à vérifier en boutique » ou les sourcer |

Total : 0 bloquant, 4 majeurs, 4 mineurs.

### Fusion

- Garde-fous : verdict **KO** (À CORRIGER) · CI verte sur `148c0a1` (2/2 success) · sans conflit avec `main` à 06:28 UTC · tête inchangée · aucune recette 📱 exigée avant fusion (les tests au téléphone sont la tâche H-05, qui se fait après).
- Résultat : **non fusionnée**, verdict À CORRIGER. Prochaine action : CORR-1 avec `prompts/recette/CORRECTION.md`, puis recette cycle 2. Si la PR #9 est fusionnée entre-temps, la correction devra aussi fusionner `main` dans la branche (conflit attendu sur les lignes « Étape actuelle / suivante » du README).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune. L'exécution du protocole au téléphone est la tâche H-05, qui suit la fusion.

### Remarques non bloquantes

- Le contenu est solide dans l'ensemble. Le protocole est réellement utilisable par une personne non technique, les 12 cas demandés par la fiche sont tous présents, la contradiction sur le délai chez Orange est honnêtement signalée, et le surcoût de Free est confirmé par la source.
- Bouygues « hors forfait : 0,50 €/min » et Lycamobile « Bouygues (puis SFR selon zone) » mériteraient d'être revérifiés, ou marqués « non vérifié ».
- Le dernier commit (`148c0a1`) ne fait que renseigner le numéro de PR et le SHA dans le rapport et le README.
