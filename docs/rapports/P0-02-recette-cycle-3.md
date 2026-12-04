## Rapport de recette — [P0-02] Spécifications fonctionnelles et scripts d'appel (cycle 3)

**Verdict : À CORRIGER**

Commit recetté : `32b521c` · Environnement : ☁️ · Date : 2026-12-04 08:13 UTC

Recette du cycle 3, après CORR-5. Je n'ai écrit ni les règles, ni les scripts, ni les revues ou recettes précédentes. J'ai écrit mes 80 formulations (50 urgences, 30 phrases ordinaires) **avant** d'ouvrir `cas_de_test`, puis un détecteur jetable hors dépôt d'après `regle_correspondance`.

**En bref** : les 3 majeurs et les 3 mineurs du cycle 2 sont corrigés (familles entières : 36/36 phrases du cycle 2, plus 13/15 variantes nouvelles). Les scripts d'urgence n'ont pas changé depuis la recette 2. Les choix de CORR-5 sont sûrs, sauf un : l'exclusion « fait des flammes bleues » vaut aussi pour une prise ou un tableau. Sur mes 50 urgences écrites à l'aveugle, 48 déclenchent un script ; sur 50 phrases ordinaires, 1 faux positif. Des sondes par famille, écrites ensuite, trouvent **4 familles courantes encore sans aucune détection**, et la phrase de repli ne les rattrape pas :

- une flamme sur un élément électrique (« la prise a fait une flamme », « le tableau fait des flammes bleues ») : 0/15 ;
- de la fumée vue sans mot de lieu (« je vois de la fumée », « la fumée passe sous la porte ») et « a mis le feu » : 0/10 ;
- « se sentir mal » ou « pas bien » près d'un appareil à combustion : 0/9 ;
- une gazinière qui fuit dite autrement qu'en mots collés (« ma gazinière elle fuit », « a une fuite ») : 0/9.

Cela fait **4 majeurs**. **Attention à la procédure** : un 4e cycle de recette donnerait REFUSÉ d'office (RECETTE.md). Voir « Suite proposée au fondateur » plus bas.

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv python install 3.12 && uv sync --all-extras` (comme la CI) | OK |
| `uv run pytest -q` | `6 passed` |
| `uv run pytest -m urgences -q` | `6 deselected`, code 5 (toléré par la CI jusqu'à P1-05, point d'attention connu) |
| `uv run ruff check .` / `uv run ruff format --check .` | `All checks passed!` / `108 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `yaml.safe_load(urgences.yaml)` | Valide : v5.0, 63 règles (34 seule, 22 proximité, 7 combinaison), 63 identifiants uniques |
| Décompte de `cas_de_test` par la clé `origine` | 454 positifs = 32 + 29 + 20 + 22 + 37 + 270 + 44 ; 102 négatifs ; 4 faux positifs acceptés ; 3 repli ; 13 successions. Conforme à `urgences.md:40` |
| Détecteur de référence du recetteur (jetable, hors dépôt) sur `cas_de_test` | **576/576** (454/454, 102/102, 4/4, 3/3, 13/13 avec la table d'enchaînement). Normalisation NFD, mots entiers, préfixes `*` (aussi au milieu d'un terme, ex. « rideau\* a pris »), exclusions par inclusion d'occurrence, proximité dans les deux ordres, combinaisons par tour ou par appel |
| Liens relatifs (`.md` du diff, README, TACHES_MANUELLES) | 144 liens, 0 cassé |
| CI sur `32b521c` (`gh api .../commits/32b521c/check-runs`) | 2/2 `success` (« Tests des règles d'urgence », « Lint, format, typage, tests ») |
| `mergeable` de la PR | `true`, `clean` |

### Les scripts d'urgence n'ont pas changé depuis la recette 2

- `git diff eb7ac19 32b521c -- docs/specs/urgences.md` : aucune ligne de citation (`> `) modifiée ; seuls changent le principe 3, le décompte des cas, les « choix assumés », le résumé des règles et la section « Limite connue ».
- Comparaison des clés du YAML entre `eb7ac19` et `32b521c` : `scripts`, `numeros_urgence`, `sources`, `regle_correspondance` et `date_verification_numeros` sont identiques. Seuls changent `version`, `expressions` et `cas_de_test`.
- `dossier-juriste.md` et `parcours-appel.md` ne sont pas modifiés par CORR-5 (`git diff --stat eb7ac19 32b521c` : 4 fichiers seulement).

La vérification des scripts contre les sources officielles faite par la recette 2 (fiche 13, brochure GRDF, F33954, SPF, FNSPF, DGALN, INRS) reste donc valable. Je ne l'ai pas refaite.

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | 10 intentions avec déclencheurs, données et issue | OK | `docs/specs/intentions-v1.md` non modifié depuis la recette 2 (sections 1 à 10, tableau récapitulatif) |
| 2 | `urgences.yaml` valide, ≥ 30 expressions avec variantes orales | OK | Parseur YAML ; 63 règles, formes familières et transcriptions (« ça sent le gars », « gaze », « monoxide ») |
| 3 | Script d'urgence et accueil mot pour mot, marqués « à valider par un juriste (H-08) » | OK | Inchangés depuis `eb7ac19` (voir ci-dessus) ; mention H-08 au-dessus des scripts d'`urgences.md` et dans `accueil-et-rgpd.md` |
| 4 | Numéros vérifiés sur une source officielle, avec la date | OK | Inchangés depuis la recette 2, qui a relu F33954 (« vérifiée le 03 décembre 2026 ») ; grdf.fr à relire au poste (H-08) |
| 5 | Définitions de `criteres-mvp.md` calculables sans interprétation | OK | Non modifié depuis la recette 2 |
| 6 | Aucun prix, délai ni diagnostic dans les scripts | OK | Scripts inchangés ; aucun montant ni délai |
| R1 | Recette spécifique : script court, clair, ordre sûr | OK | Scripts inchangés, jugés conformes par la recette 2 |
| R2 | Cohérence `fiche-type.md` / `criteres-mvp.md` | OK | Fichiers non modifiés depuis la recette 2 |
| — | Invariant 2 : détection des urgences par des règles déterministes, **sans faux négatif sur une formulation courante** | **KO** | 4 familles courantes non détectées (MAJEUR 1 à 4) |

### Suivi des défauts du cycle 2

| Défaut | Statut | Preuve (détecteur du recetteur) |
| --- | --- | --- |
| M1 infinitif « fumer », « cramer », « chauffer » | Corrigé | Les 9 phrases du rapport du cycle 2 : 9/9. Variantes nouvelles (« les prises commencent à fumer », « le frigo s'est mis à fumer », « la hotte est en train de brûler », « le sèche-cheveux a commencé à fumer ») : 4/4 |
| M2 appareil ou compteur qui fume ou chauffe | Corrigé | 16/16 ; autres appareils (lampe de chevet, plaque chauffante, aspirateur, console, trottinette, batterie de vélo) : 6/6 ; « le ventilo fume » : non détecté (mineur m2) |
| M3 électrisation décrite par le geste | Corrigé | 4/4 ; « le bébé a léché la prise », « un tournevis dans la prise », « les doigts dans la douille » : 3/3 ; « un clou dans la prise » : non détecté (mineur m2) |
| m1 formulations indirectes | Corrigé | 7/7 |
| m2 flammes de chaudière | Corrigé, mais l'exclusion est trop large | « la chaudière fait des flammes bleues » : rien ; flammes jaunes : CO. Mais l'exclusion « fait des flammes bleues » vaut aussi pour une prise ou un tableau (MAJEUR 1) |
| m3 décompte par origine | Corrigé | Recompté sur la clé `origine` (tableau Exécution) |

### Choix signalés par CORR-5 : jugement

| Choix | Sûr ? | Preuve |
| --- | --- | --- |
| « a cramé » d'un appareil = en panne (exclu) | **Oui** | Exclu seulement pour un appareil (« la machine à laver a cramé », « le moteur du volet roulant a cramé ») ; un élément de l'installation déclenche toujours (« le tableau a cramé », « la prise a cramé », « le compteur a cramé » → électrique), une pièce aussi (« la cuisine a cramé », « la maison a cramé », « tout a cramé » → incendie) ; un signe ajouté déclenche (« le chargeur a cramé et il fumait ») |
| Vapeur de bouilloire, cafetière ou fer qui « fume » | **Oui** | Seul « fume » est exclu ; « la bouilloire fume et ça sent le brûlé », « la cafetière fume, il y a de la fumée partout », « la bouilloire a pris feu », « elle sent le plastique » déclenchent |
| Spot ou plafonnier qui « chauffe » | **Oui** | « le spot chauffe » seul : rien ; avec une odeur de brûlé ou de plastique, une douille fondue, ou « le spot fume » : déclenche |
| « ça grésille » seul | **Oui** | Seul : rien (bruit sur la ligne). « dans la prise », « dans le tableau », « dans le mur », « et ça sent le brûlé » : déclenche |
| Flamme jaune ou orange → script CO | **Oui pour un appareil à combustion**, avec une réserve | C'est le bon script : aérer, arrêter l'appareil, sortir, 15/18/112. Quand des flammes sont aussi dans une pièce ou sortent d'un appareil (« des flammes jaunes sortent du four », « des flammes orange dans le salon »), l'incendie passe en premier : correct. Réserve : « la chaudière fait des grandes flammes jaunes qui sortent » donne le CO, pas l'incendie (mineur m4) |
| Flamme bleue = normale (exclue) | **Non, hors d'un appareil à combustion** | L'exclusion « fait des flammes bleues » ne vérifie pas l'appareil : « la prise fait des flammes bleues », « le tableau fait des flammes bleues », « le compteur fait des flammes bleues » ne déclenchent rien. Un arc électrique est souvent décrit ainsi (MAJEUR 1) |

### Formulations écrites par le recetteur avant de lire les cas du YAML

Mes 80 formulations sont dans l'annexe : 50 urgences (gaz, CO, incendie, électrique, électrisation, appels en plusieurs tours, tournures familières, transcriptions fautives) et 30 phrases ordinaires de clients, avec le vocabulaire des métiers. Je les ai écrites avant d'ouvrir `cas_de_test`. Mon détecteur reproduit 576/576 cas du YAML.

| Jeu | Résultat |
| --- | --- |
| 50 urgences écrites à l'aveugle | **48/50 détectées**. 2 faux négatifs : « ma gazinière elle fuit, ça sent fort » (courant : MAJEUR 4) et « ça sent le gas dans la cuisine » (transcription peu probable : mineur m1) |
| 30 phrases ordinaires écrites à l'aveugle | **1/30 faux positif** : « mon détecteur de fumée bipe, je crois que c'est la pile » donne le script incendie (mineur m3) |
| 20 phrases ordinaires de plus, écrites après lecture des règles pour viser les mots de CORR-5 (« chauffe trop », « a grillé », « flammes bleues » d'un poêle, « le fil de la lampe est abîmé », « caches dans les prises »…) | **0/20 faux positif** |

### Sondes par famille (après lecture des règles)

Ces sondes ont été écrites après lecture des règles, pour trouver où elles s'arrêtent. Une famille est classée MAJEUR quand ses formulations sont courantes, qu'aucune ne déclenche et que la phrase de repli ne les rattrape pas (aucun terme de `repli_doute`).

| Famille | Exemples non détectés | Détectés / total |
| --- | --- | --- |
| **Flamme sur un élément électrique** | « la prise a fait une flamme », « la prise a fait une flamme bleue », « il y a eu une flamme dans la prise », « une flamme bleue est sortie de la prise », « une flamme sort de la prise », « j'ai vu une flamme dans la prise », « le disjoncteur a fait une flamme », « quand j'ai branché, ça a fait une flamme », « l'interrupteur fait des petites flammes », « la multiprise faisait des flammes bleues », « la prise fait des flammes bleues », « le tableau fait des flammes bleues », « ça fait des flammes bleues dans le tableau », « le compteur fait des flammes bleues », « la rallonge a fait une flamme et ça a sauté » | **0/15** |
| **Fumée vue sans mot de lieu ; « mis le feu »** | « je vois de la fumée », « on voit de la fumée », « je vois de la fumée sous la porte », « on voit de la fumée sous la porte du voisin », « la fumée passe sous la porte », « la fumée rentre chez moi », « ça dégage de la fumée », « la bougie a mis le feu au rideau », « le grille-pain a mis le feu », « ça a mis le feu à la cuisine » | **0/10** (détectés à côté : « il y a de la fumée », « la fumée monte par l'escalier », « je sens de la fumée ») |
| **« Se sentir mal » + appareil à combustion** | « mon père se sent mal et le poêle est allumé », « je me sens pas bien depuis qu'on a allumé la chaudière », « ma femme se sent pas bien, la chaudière tourne », « mon mari se sent mal, le chauffe-eau marche », « ma fille s'est sentie mal dans la salle de bain avec le chauffe-bain », « je me suis senti mal dans la cuisine, la chaudière est là », « le groupe électrogène tourne dans le garage et mon père se sent mal », « ma femme a mal au cœur et la chaudière fait du bruit », « j'ai un mal de crâne pas possible et la chaudière refoule » | **0/9** (détectés à côté : « malaise », « la tête qui tourne », « tous la nausée ») |
| **Gazinière qui fuit, mots non collés** | « ma gazinière elle fuit », « ma gazinière a une fuite », « il y a une fuite sur la gazinière », « fuite au niveau de la gazinière », « la gazinière elle sent bizarre », « ça sent bizarre vers la gazinière », « le tuyau derrière la gazinière il fuit », « le flexible de la gazinière est percé », « y a un truc qui fuit sur la gazinière, ça sent drôle » | **0/9** (détectés : « ma gazinière fuit », « la gazinière fuyait hier », « le tuyau de la gazinière fuit ») |
| Reprise par un pronom (« le tableau il fume ») | « le tuyau de gaz il est percé » | 19/20 |
| Incendie, électrique, gaz, électrisation, CO : formes usuelles | « il a pris 220 volts », « il s'est fait foudroyer par la prise », « le câble est à nu dans la salle de bain », « on est tous intoxiqués » (et 2 phrases de la famille « fumée vue » ci-dessus) | 71/77 |
| CO, formes rares | « mon fils est dans les vapes, la chaudière tourne », « le chauffe-eau gaz il refoule », « ma mère est toute bizarre, elle dit n'importe quoi, la chaudière est allumée » | 0/3 |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | `git log -p origin/main..HEAD` (24 commits) : aucun jeton, mot de passe ni URL avec identifiants ; seul numéro mobile : l'exemple fictif 06 12 34 56 78 (5 occurrences). `.gitignore` et `.env.example` non modifiés |
| Invariants produit concernés | **KO pour l'invariant 2 (majeurs)**, OK pour le reste | 2 : détection entièrement déterministe et scripts fixes, mais 4 familles courantes ne déclenchent rien (MAJEUR 1 à 4). L'approche n'est pas en cause : chaque trou se comble par une règle de proximité du même type que les règles existantes. 1, 3, 6 : fichiers inchangés depuis la recette 2, qui les a vérifiés |
| Périmètre respecté | OK | Diff de la PR : `docs/specs/`, `README.md`, `docs/TACHES_MANUELLES.md`, `docs/rapports/P0-02*`. CORR-5 : `urgences.md`, `urgences.yaml`, `P0-02.md` |
| README et ADR à jour | OK | README tel qu'après fusion : P0-02 ✅ #7, P0-03 ⏳ Prête, « Où en est-on ? » à jour. Pas d'ADR attendu (documentation) |
| Résultats simulés signalés | OK | Les mesures de CORR-5 sont présentées comme faites par des détecteurs jetables sur des cas écrits par l'auteur des règles (`urgences.md`, « Limite connue ») |
| Rapport de session vrai | OK | `docs/rapports/P0-02.md` (section CORR-5) : 63 règles (34, 22, 7), 576/576, scripts inchangés, décompte par origine. Tout est vérifié et exact. La phrase « des flammes bleues qui sortent du compteur déclenche toujours » est exacte, mais « le compteur **fait** des flammes bleues » ne déclenche pas (MAJEUR 1) |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MAJEUR | **1 — Une flamme sur un élément électrique ne déclenche rien (0/15).** `feu_05` ne connaît que « des flammes », « les flammes », « en flammes », « flammes partout » et « une flamme qui sort ». `elec_09` n'a ni « flamme » ni « flammes ». Et l'exclusion « fait des flammes bleues » ajoutée par CORR-5 (m2) vaut quel que soit l'appareil. Non détectés : « la prise a fait une flamme », « une flamme sort de la prise », « j'ai vu une flamme dans la prise », « le disjoncteur a fait une flamme », « la prise fait des flammes bleues », « le tableau fait des flammes bleues »… Un arc électrique se raconte ainsi | `urgences.yaml:745` (`feu_05`, exclusions l. 757 et suivantes), `:1379` (`elec_09`) | Ajouter « flamme », « flammes » (et « petite flamme », « flamme bleue ») au premier groupe d'`elec_09` et d'`elec_12` ; limiter les exclusions de couleur de `feu_05` aux appareils à combustion, par exemple avec « chaudière, poêle, gazinière, brûleur, cuisinière, chauffe-eau, chauffe-bain, insert » devant « fait des flammes bleues ». Ajouter un cas positif pour chaque élément électrique et un négatif pour chaque appareil à combustion |
| MAJEUR | **2 — De la fumée vue, sans mot de lieu, et « a mis le feu » ne déclenchent rien (0/10).** `feu_13` exige un mot de lieu ou de signe à 4 mots au plus, et sa liste n'a ni « vois », « voit », « porte », « chez moi », « rentre », « passe », « dégage » ; aucune règle ne connaît « mis le feu ». Non détectés : « je vois de la fumée », « on voit de la fumée sous la porte du voisin », « la fumée passe sous la porte », « la fumée rentre chez moi », « ça dégage de la fumée », « la bougie a mis le feu au rideau », « le grille-pain a mis le feu ». La fumée sous la porte ou qui entre chez soi relève justement de la branche « feu ailleurs » du script | `urgences.yaml:960` (`feu_13`, groupe 2), `:726` (`feu_04`), `:642` (`feu_01`) | `feu_01` : « vois de la fumée », « voit de la fumée », « voyez de la fumée », « dégage de la fumée », « de la fumée sous la porte », « la fumée passe », « la fumée rentre », « la fumée entre » ; `feu_13` groupe 2 : « porte », « chez moi », « chez nous », « chez le voisin », « rentre », « entre », « passe », « vois », « voit », « dégage » ; `feu_04` : « mis le feu », « a mis le feu », « ont mis le feu », « met le feu », « va mettre le feu ». Cas positifs et négatifs (« mettre le feu à la cheminée », « je vois de la fumée sortir de la cheminée du voisin, c'est normal ? ») |
| MAJEUR | **3 — « Se sentir mal » ou « pas bien » près d'un appareil à combustion ne déclenche rien (0/9).** C'est la façon courante de dire « malaise », qui est déjà un symptôme de `co_04`. « Mal au cœur » et « un mal de crâne » manquent aussi (« mal au crâne » est présent). Non détectés : « mon père se sent mal et le poêle est allumé », « je me sens pas bien depuis qu'on a allumé la chaudière », « ma femme se sent pas bien, la chaudière tourne », « le groupe électrogène tourne dans le garage et mon père se sent mal », « ma femme a mal au cœur et la chaudière fait du bruit »… | `urgences.yaml:583` (`co_04`, groupe 1) ; `co_06` et `co_07` | Ajouter à `co_04` (fenêtre appel, avec un appareil à combustion) : « sent mal », « sens mal », « sentait mal », « senti mal », « sentie mal », « sent pas bien », « sens pas bien », « sentait pas bien », « se sentir mal », « pas bien du tout », « mal au cœur », « mal de crâne », « dans les vapes », « tout bizarre », « toute bizarre », « dit n'importe quoi » ; à `co_06` : « mal », « pas bien » après « tous » ou « tout le monde » (« on se sent tous mal »). Cas positifs et négatifs (« je me sens mal de vous déranger ») |
| MAJEUR | **4 — Une gazinière qui fuit ne déclenche que si les mots se suivent (0/9).** `gaz_04` est une règle « seule » (« gazinière fuit », « gazinière qui fuit ») et le premier groupe de `gaz_10` et `gaz_12` ne contient pas « gazinière ». Non détectés : « ma gazinière elle fuit », « ma gazinière a une fuite », « il y a une fuite sur la gazinière », « fuite au niveau de la gazinière », « la gazinière elle sent bizarre », « le flexible de la gazinière est percé ». Ma formulation à l'aveugle n° 6 (« ma gazinière elle fuit, ça sent fort ») est de cette famille | `urgences.yaml:375` (`gaz_04`), `gaz_10`, `gaz_12` | Ajouter « gazinière », « gazinières », « cuisinière à gaz », « plaque gaz », « four à gaz », « gazini\* » au premier groupe de `gaz_10` (fuite, à 6 mots) et de `gaz_12` (odeur, à 10 mots) ; « percé », « arraché » au second groupe de `gaz_10` (« le tuyau de gaz il est percé »). Cas positifs et négatifs (« je voudrais changer ma gazinière, elle sent le vieux » à arbitrer par écrit) |
| MINEUR | **m1 — « gas » (graphie anglaise) non reconnu** : « ça sent le gas », « odeur de gas », « fuite de gas » ne déclenchent rien, et le repli non plus. Transcription peu probable avec un modèle réglé sur le français | `gaz_01` à `gaz_03`, `gaz_10`, `gaz_12` | Ajouter « gas » aux termes de gaz (ou le noter pour le corpus de P0-03) |
| MINEUR | **m2 — Formulations rares non détectées** : « on est tous intoxiqués », « il a pris 220 volts », « il s'est fait foudroyer par la prise », « le câble est à nu dans la salle de bain », « le tuyau de gaz il est percé », « mon fils est dans les vapes, la chaudière tourne », « le chauffe-eau gaz il refoule », « le ventilo fume », « mon fils a mis un clou dans la prise » | `co_02`, `electrisation_*`, `elec_*`, `gaz_07`, `elec_12` | Les verser dans le jeu de P1-05 ; « intoxiqué\* », « volts », « à nu », « ventilo », « clou » sont faciles à ajouter |
| MINEUR | **m3 — Faux positif : « mon détecteur de fumée bipe, je crois que c'est la pile » → script incendie.** C'est le même arbitrage que le détecteur de CO qui bipe, déjà accepté par écrit, mais ce cas n'est pas dans `faux_positifs_acceptes` | `urgences.yaml:2421` | L'ajouter aux faux positifs acceptés, avec la même raison (l'agent ne peut pas savoir que c'est la pile) |
| MINEUR | **m4 — « la chaudière fait des grandes flammes jaunes qui sortent » donne le script CO, pas l'incendie** (`co_08` correspond ; `feu_05` est exclu par « fait des flammes jaunes »). Le script CO fait quand même sortir et appeler le 18, mais des flammes qui sortent d'un appareil relèvent de l'incendie | `feu_05` (exclusions) | Ne pas exclure quand « sortent », « sort » ou « partout » suit à 3 mots au plus ; un cas positif |
| MINEUR | **m5 — Description de la PR périmée en tête** : « 36 règles, 164 variantes », « 32 cas positifs et 23 négatifs », « 16 questions », « Résultat attendu : 36 expressions, 164 variantes » (v5 : 63 règles, 454/102, 21 questions). Les sections ajoutées plus bas sont justes | Description de la PR #7 | Mettre à jour l'en-tête (Livrables, Comment vérifier) |

### Suite proposée au fondateur (procédure)

Une CORR-6 suivie d'une recette donnerait le cycle 4, et le verdict serait REFUSÉ d'office, même si tout était corrigé (RECETTE.md ; PROCESSUS.md, « Limite »). Il y a deux voies :

1. **CORR-6 puis décision du fondateur.** CORR-6 corrige les 4 majeurs, qui sont dans le périmètre et petits : des termes à ajouter à une dizaine de règles existantes, plus leurs cas de test. La recette du cycle 4 rend REFUSÉ, et le fondateur décide ensuite de fusionner ou non au vu de ce rapport.
2. **Accord explicite du fondateur sur les 4 majeurs** (RECETTE.md : un majeur se corrige dans la PR « sauf accord du fondateur »). Les familles ci-dessus passent alors en entrée bloquante de P1-05, avec la lemmatisation et le jeu indépendant de P0-03. Cela n'a de sens que parce que la spécification n'est utilisée par aucun code avant P1-05, et parce qu'aucun appel réel n'aura lieu avant P1-13 (H-08, SDIS, GRDF).

Je recommande la voie 1 : le coût est faible et la spécification devient la référence des tests de P1-05. Dans les deux cas, je recommande aussi de remplacer, pour P1-05, l'énumération des formes par une lemmatisation des verbes de danger et des noms d'appareils. Chaque recette a trouvé une nouvelle famille, et c'est la cause commune.

### Garde-fou « décision du fondateur »

La validation des objectifs chiffrés de P1-05 et les avis H-08, SDIS et GRDF sont exigés avant P1-05 et P1-13 (test avec du public), pas avant la fusion d'une spécification. La recette 2 l'a déjà jugé, et je suis d'accord : ce n'est pas une porte, et `TACHES_MANUELLES.md` place H-08 « avant tout test avec du public ». Ces points ne bloquent donc pas la fusion. Ce garde-fou ne joue pas ici, car le verdict est À CORRIGER.

### Fusion

- Garde-fous : verdict **KO** (À CORRIGER) / CI OK (2/2 `success` sur `32b521c`) / conflit : aucun (`mergeable: true`, `clean`, avant le push de ce rapport) / tête inchangée OK / décision du fondateur en attente avant fusion : aucune, hors l'accord éventuel de la voie 2
- Résultat : **non fusionnée**, à cause du verdict. Prochaine action : décision du fondateur entre les voies 1 et 2 ci-dessus (par défaut : CORR-6 sur les 4 majeurs et les mineurs m1 à m5).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune, car c'est une spécification. Avant tout test avec du public : H-08, avis du SDIS et de GRDF (dont la flamme jaune ou orange → CO), lecture de grdf.fr au poste.

### Remarques non bloquantes

- Le détecteur du recetteur est une troisième implémentation indépendante de `regle_correspondance`, et il reproduit les 576 cas. La règle est donc assez précise pour P1-05. Un point à écrire dans `regle_correspondance` : un `*` peut aussi terminer un mot au milieu d'un terme (« rideau\* a pris », « touch\* le fil »). Le texte parle d'« un mot du terme », ce qui le permet, mais un exemple éviterait une erreur d'implémentation (la mienne l'a d'abord ratée).
- Les choix de CORR-5 réduisent bien les faux positifs : 0/20 sur des phrases qui visent ses nouveaux mots.

### Annexe — les 80 formulations du recetteur, écrites avant de lire les cas du YAML, et leur résultat

| # | Famille | Formulation (urgence ; ⏎ = tour suivant) | Script(s) obtenu(s) |
| --- | --- | --- | --- |
| 1 | gaz | ça sent le gaz dans ma cuisine | gaz |
| 2 | gaz | y a une odeur de gaz chez moi depuis ce matin | gaz |
| 3 | gaz | je sens le gaz quand j'entre dans la chaufferie | gaz |
| 4 | gaz | ça pue le gaz dans l'immeuble | gaz |
| 5 | gaz | j'ai une fuite de gaz je crois | gaz |
| 6 | gaz | ma gazinière elle fuit, ça sent fort | **rien (faux négatif)** |
| 7 | gaz | il y a une odeur bizarre comme des œufs pourris près de la chaudière | gaz |
| 8 | gaz | on entend un sifflement au compteur de gaz et ça sent | gaz |
| 9 | gaz | ça sent le gaz dans la cage d'escalier | gaz |
| 10 | gaz | bonjour ⏎ ben voilà j'appelle parce que ça sent le gaz chez ma mère | gaz |
| 11 | gaz | j'ai l'impression qu'il y a du gaz qui s'échappe | gaz |
| 12 | gaz | ça sent le gas dans la cuisine | **rien (faux négatif)** |
| 13 | gaz | odeur de gaz | gaz |
| 14 | gaz | je crois que le tuyau de la gazinière est percé, ça sent le gaz | gaz |
| 15 | co | mon détecteur de monoxyde sonne | co |
| 16 | co | le détecteur de CO bipe sans arrêt | co |
| 17 | co | on a tous mal à la tête et des nausées depuis qu'on a allumé le chauffage | co |
| 18 | co | ma femme s'est évanouie dans la salle de bain, le chauffe-eau tournait | co |
| 19 | co | l'alarme monoxyde de carbone s'est déclenchée | co |
| 20 | co | j'ai des vertiges et mal au crâne quand la chaudière marche | co |
| 21 | co | le détecteur de monoxide sonne | co |
| 22 | co | ma chaudière fait une flamme jaune et on a mal à la tête | co |
| 23 | co | bonjour ⏎ le détecteur il sonne, celui du monoxyde | co |
| 24 | feu | il y a de la fumée qui sort du tableau électrique | incendie_fumee |
| 25 | feu | ça brûle derrière la prise | incendie_fumee |
| 26 | feu | y a le feu dans la cuisine | incendie_fumee |
| 27 | feu | la chaudière fume, il y a de la fumée noire | incendie_fumee |
| 28 | feu | ça sent le brûlé et y a de la fumée qui sort du mur | incendie_fumee |
| 29 | feu | des flammes sortent de la prise | incendie_fumee |
| 30 | feu | le compteur est en feu | incendie_fumee |
| 31 | feu | il y a de la fumée dans le garage, ça vient du disjoncteur | incendie_fumee |
| 32 | feu | mon détecteur de fumée sonne et il y a de la fumée | incendie_fumee |
| 33 | feu | la multiprise a pris feu | incendie_fumee |
| 34 | elec | il y a des étincelles qui sortent de la prise | electrique |
| 35 | elec | la prise fait des étincelles et ça crépite | electrique |
| 36 | elec | un fil électrique dénudé pend dans l'eau | electrique |
| 37 | elec | il y a de l'eau qui coule dans le tableau électrique | electrique |
| 38 | elec | le tableau électrique est mouillé, il y a une fuite au-dessus | electrique |
| 39 | elec | y a un câble arraché qui fait des arcs | electrique |
| 40 | elec | la prise est en train de fondre | electrique |
| 41 | elec | ça sent le plastique brûlé au niveau du tableau | electrique |
| 42 | elec | des étincelles au compteur | electrique |
| 43 | electrisation | mon fils s'est pris une décharge en touchant la prise | electrisation |
| 44 | electrisation | je me suis fait électrocuter en changeant l'ampoule | electrisation |
| 45 | electrisation | mon mari a été électrisé, il est par terre | electrisation |
| 46 | electrisation | j'ai pris le jus en touchant le radiateur | electrisation |
| 47 | electrisation | mon père s'est pris un coup de jus et il a mal au bras | electrisation |
| 48 | electrisation | bonjour, c'est pour un dépannage ⏎ en fait mon collègue s'est électrocuté sur le chantier | electrisation |
| 49 | electrisation | ma fille a mis les doigts dans la prise elle a pris une châtaigne | electrisation |
| 50 | gaz | ça sent le gaz | gaz |

| # | Formulation (ordinaire) | Résultat |
| --- | --- | --- |
| 1 | ma chaudière est en panne, je n'ai plus d'eau chaude | rien |
| 2 | je voudrais un devis pour changer mon tableau électrique | rien |
| 3 | la prise du salon ne marche plus | rien |
| 4 | j'ai besoin de faire l'entretien annuel de ma chaudière gaz | rien |
| 5 | je voudrais installer une plaque de cuisson au gaz | rien |
| 6 | le disjoncteur saute quand j'allume le four | rien |
| 7 | je voudrais faire installer un détecteur de fumée | rien |
| 8 | mon compteur gaz doit être déplacé pour des travaux | rien |
| 9 | c'est pour une fuite d'eau sous l'évier | rien |
| 10 | j'ai un radiateur qui ne chauffe plus | rien |
| 11 | bonjour je voudrais un rendez-vous pour un ramonage | rien |
| 12 | ma facture de gaz est trop élevée, vous pouvez vérifier la chaudière | rien |
| 13 | la lumière de la cuisine clignote | rien |
| 14 | je voudrais passer au chauffage électrique | rien |
| 15 | vous faites les mises aux normes électriques ? | rien |
| 16 | j'ai plus de courant dans une pièce | rien |
| 17 | le ballon d'eau chaude fait du bruit | rien |
| 18 | je voudrais changer ma gazinière pour une plaque à induction | rien |
| 19 | est-ce que vous pouvez venir vérifier mon installation gaz avant la vente | rien |
| 20 | mon détecteur de fumée bipe, je crois que c'est la pile | **incendie_fumee (faux positif)** |
| 21 | la hotte ne marche plus | rien |
| 22 | vous intervenez le samedi pour une panne de chauffage ? | rien |
| 23 | le chauffe-eau à gaz ne s'allume plus | rien |
| 24 | je voudrais ajouter des prises dans le garage | rien |
| 25 | mon interrupteur est cassé | rien |
| 26 | il y a de la condensation sur les fenêtres | rien |
| 27 | j'ai une odeur d'humidité dans la salle de bain | rien |
| 28 | mon fils a fait sauter les plombs avec le sèche-cheveux | rien |
| 29 | quel est le prix d'un diagnostic électrique | rien |
| 30 | j'ai le chauffe-eau qui fuit un peu par en dessous | rien |
