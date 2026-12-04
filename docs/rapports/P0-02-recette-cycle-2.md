## Rapport de recette — [P0-02] Spécifications fonctionnelles et scripts d'appel (cycle 2)

**Verdict : À CORRIGER**

Commit recetté : `eb7ac19` · Environnement : ☁️ · Date : 2026-12-04 07:38 UTC

Recette du cycle 2, après RECETTE-1 (À CORRIGER), CORR-2, revue sécurité 1 (NON CONFORME), CORR-3, revue sécurité 2 (NON CONFORME), CORR-4. À la demande du fondateur, cette recette tient lieu de **troisième vérification sécurité indépendante** des urgences. L'agent de recette n'a écrit ni les règles, ni les scripts, ni les revues précédentes.

**En bref** : tous les défauts du cycle 1 et des deux revues sécurité sont corrigés, avec preuve (détails plus bas). Les scripts sont dans un ordre sûr, conforme aux sources officielles relues aujourd'hui. En revanche, la détection rate encore des **formulations courantes** d'une famille que CORR-4 dit couverte : l'infinitif (« le tableau **commence à fumer** », « ça va **cramer** », « la prise commence à **chauffer** ») et un appareil électrique qui fume (« la machine à laver fume », « le radiateur électrique fume », « le compteur fume »). Sur 26 phrases de ce type, 25 ne déclenchent rien, et la phrase de repli ne les couvre pas. L'électrisation d'un enfant décrite sans les mots « courant » ou « jus » (« il a mis les doigts dans la prise ») ne déclenche rien non plus. D'où **3 majeurs** et le verdict À CORRIGER. Les 40 urgences et 20 phrases ordinaires que j'ai écrites à l'aveugle passent toutes : 0 faux négatif, 0 faux positif.

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv python install 3.12 && uv sync --all-extras` (comme la CI) | OK |
| `uv run pytest -q` | `6 passed` |
| `uv run pytest -m urgences --no-header -q` | `6 deselected`, code 5 (toléré par la CI jusqu'à P1-05, point d'attention connu) |
| `uv run ruff check .` / `uv run ruff format --check .` | `All checks passed!` / `107 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `python3 -c "import yaml; yaml.safe_load(open('docs/specs/urgences.yaml'))"` | YAML valide (v4.0 : 51 règles, 33 seule, 12 proximité, 6 combinaison) |
| Détecteur de référence jetable (hors dépôt, écrit par le recetteur d'après `regle_correspondance`) sur `cas_de_test` | **204/204** : 140/140 positifs, 48/48 négatifs, 2/2 faux positifs acceptés, 3/3 repli, 11/11 successions (table d'enchaînement implémentée à part) |
| Même détecteur sur les formulations des revues 1 et 2 (lignes numérotées des rapports) | 29/29 et 77/77 urgences détectées |
| Contrôle des liens relatifs (`docs/specs/*.md`, rapports P0-02, README, TACHES_MANUELLES) | 143 liens, 0 cassé |
| CI sur `eb7ac19` (`gh api .../commits/eb7ac19/check-runs`) | 2/2 `success` |

Remarque : un premier `uv sync` sans `uv python install 3.12` a donné 5 échecs d'import (venv en Python 3.13 sans le paquet du projet) ; avec la commande de la CI, tout passe. Pas un défaut de la PR.

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | 10 intentions avec déclencheurs, données et issue | OK | `docs/specs/intentions-v1.md:9-134` (sections 1 à 10) et tableau récapitulatif l. 147 |
| 2 | `urgences.yaml` valide, ≥ 30 expressions avec variantes orales | OK | Parseur YAML OK ; 51 règles, formes familières (« ça schlingue », « pris une châtaigne »…) |
| 3 | Script d'urgence et accueil mot pour mot, marqués « à valider par un juriste (H-08) » | OK | `urgences.md:61`, `accueil-et-rgpd.md:28` ; scripts YAML identiques aux textes d'`urgences.md` (chiffres contre lettres), m4 de la revue 1 |
| 4 | Numéros vérifiés sur une source officielle, avec la date | OK | Relu aujourd'hui : service-public F33954 « Vérifié le 03 décembre 2026 » (15, 17, 18 avec « dégagement de gaz », 112, 114). GRDF 0 800 47 33 33 sur la brochure cegibat.grdf.fr ; grdf.fr toujours inaccessible depuis le cloud (signalé dans la spec, H-08) |
| 5 | Définitions de `criteres-mvp.md` calculables sans interprétation | OK | Vérité terrain indépendante du détecteur (`criteres-mvp.md:37-38`), créneau daté (`fiche-type.md:57`), même définition de fiche complète |
| 6 | Aucun prix, délai ni diagnostic dans les scripts | OK | Relecture des 8 textes (`urgences.md`) et de la « Suite de l'appel » : aucun montant ni délai ; « une situation qui peut être dangereuse » n'est pas un diagnostic |
| R1 | Recette spécifique : script court, clair, ordre sûr | OK, avec réserves externes | Voir « Vérification des scripts » ; avis SDIS et GRDF toujours requis avant le public |
| R2 | Cohérence `fiche-type.md` / `criteres-mvp.md` | OK | `criteres-mvp.md:115` renvoie à la définition de `fiche-type.md:48-57` |

### Vérification des scripts contre les sources officielles (relues le 2026-12-04)

| Script | Source relue | Constat |
| --- | --- | --- |
| Gaz | Fiche 13 du Carnet de santé habitat : « fermez le robinet de gaz, ouvrez les fenêtres pour aérer, ne provoquez ni flammes ni étincelles, sortez et appelez un numéro d'urgence (18 ou 112) » ; brochure GRDF : « Éloignez-vous le plus rapidement possible… Téléphonez à distance » ; F33954 : 18 pour « dégagement de gaz » | Conforme. Sortir d'abord, sans étincelle (GRDF), fermer et aérer seulement en sortant (fiche 13, choix documenté et soumis au juriste, question 8), 18/112 pour tous, GRDF pour le gaz de ville, 114. « Vous pouvez m'écouter en sortant » : compromis raisonnable avec « téléphonez à distance », à faire valider par GRDF (déjà prévu) |
| CO | Santé publique France, 23/11/2026 : aérer, arrêter les appareils à combustion si possible, évacuer, appeler 15, 18 ou 112 ; 114 | Conforme, même ordre |
| Incendie | FNSPF (09/2017) : feu chez vous, fermer la porte de la pièce et de l'appartement, sortir par l'issue la plus proche ; feu ailleurs, « restez chez vous », porte fermée, mouillée, calfeutrée, se montrer à la fenêtre, « ne cherchez surtout pas à évacuer à tout prix » ; 18 ou 112 | Conforme. Branches par l'origine du feu (R2-M4), sans question à l'appelant |
| Électrique | INRS (20/05/2022), feu électrique : alerter, mettre hors tension ; eau de ruissellement conductrice | Conforme : ne rien toucher, sortir s'il y a eau, fumée ou flammes, couper seulement loin du danger, les mains sèches |
| Électrisation | INRS : couper le courant « sans toucher le corps de la victime », alerter le 15, le 18 ou le 112, rester auprès de la victime | Conforme, avec la condition « si vous n'êtes pas en danger » |
| Variantes (après gaz, incendie, CO) et table d'enchaînement | Mêmes sources | Cohérentes. Mon détecteur rejoue les 11 successions. Le seul enchaînement contradictoire restant (gaz puis fumée dans l'escalier, R2-m5) est soumis au SDIS (dossier juriste, question 16) |

Lu comme un appelant paniqué : la première consigne de chaque script éloigne du danger ou interdit le geste dangereux, et chaque script finit par « Raccrochez maintenant… ». Les scripts restent longs (50 à 58 s), ce qui est assumé et soumis à GRDF.

### Formulations écrites par le recetteur avant de lire les cas du YAML

Méthode : 40 urgences et 20 phrases ordinaires écrites avant d'ouvrir `cas_de_test`, puis passées au détecteur jetable. Ce détecteur reproduit 100 % des cas du YAML : normalisation NFD, mots entiers, préfixes `*`, exclusions par inclusion d'occurrence, proximité dans les deux ordres, combinaisons par tour ou par appel, priorité, table d'enchaînement.

**Résultat : 40/40 urgences détectées (0 faux négatif), 0/20 faux positif.** Trois cas donnent un autre script sûr selon la règle « électrique ou incendie » ou la priorité (ex. « de la fumée qui sort du tableau électrique » donne le script incendie). Détail en annexe.

**Sondes complémentaires** (écrites ensuite, après lecture des règles, pour en tester les limites) : 25 urgences plus difficiles et 10 phrases ordinaires, puis 26 variantes ciblées. Elles ont trouvé les défauts ci-dessous.

| Famille | Exemples non détectés | Détectés / total |
| --- | --- | --- |
| Infinitif après « commence à », « s'est mis à », « en train de », « va » | « le tableau commence à fumer », « la prise s'est mise à fumer », « ça a commencé à fumer dans la cuisine », « le four est en train de fumer », « ça va cramer », « la poêle est en train de cramer », « ça commence à brûler », « la prise commence à chauffer » | 1/9 (seul « la cuisine commence à brûler ») |
| Appareil ou élément électrique qui fume ou chauffe | « la machine à laver fume », « le sèche-linge fume », « le lave-vaisselle fume », « le four fume », « le micro-ondes fume », « le radiateur électrique fume », « le convecteur fume », « le chauffe-eau fume », « le cumulus fume », « le compteur fume », « la télé fume », « la box fume », « le chargeur fume », « le tableau chauffe », « le compteur chauffe », « la chaudière fume » | 0/16 (« le compteur **électrique** fume » est détecté, « le compteur fume » non) |
| Électrisation sans « courant », « jus », « décharge » | « mon fils a mis les doigts dans la prise », « mon petit a mis une fourchette dans la prise, il pleure », « ma fille a touché le fil dénudé et elle a crié », « il s'est fait secouer par la prise » | 0/4 |
| Formulations indirectes | « ça fait des petits éclairs dans la prise », « la prise a pété avec un gros flash », « les rideaux ont pris », « il y a un truc qui crépite dans le mur et ça sent le chaud », « ça chauffe et ça fond derrière la machine », « mon père est tombé, il respire mal, le poêle à bois est allumé », « mon bébé est tout mou et la chaudière fait du bruit » | 0/7 |
| Faux positifs | « la chaudière fait des flammes bleues » et « les flammes de la chaudière sont toutes jaunes, c'est normal ? » (script incendie) ; « j'ai pris le courant de 9h pour venir » (électrisation) | 3 sur 10 phrases ordinaires (plus 3 faux positifs de type admis par l'arbitrage : mal de tête + chaudière, cheminée qui fume dans le salon, « jus de pomme ») |

Aucune phrase de ces familles ne contient un terme de `repli_doute` : la phrase de repli ne les rattrape pas.

### Suivi des défauts antérieurs

| Origine | Défaut | Statut | Preuve |
| --- | --- | --- | --- |
| Recette 1 | M1 ordre du script électrique, électrocution | Corrigé | `urgences.md` script électrique (ne rien toucher, eau ou fumée : sortir, disjoncteur ensuite) ; script électrisation distinct |
| Recette 1 | M2 CO traité comme le gaz | Corrigé | Script CO distinct, conforme à SPF (relu) |
| Recette 1 | M3 mots isolés | Corrigé | Les négatifs de la recette 1 (`chaudière gaz`, `C'est au 12`, `il n'y a pas le feu`, `la flamme`, `conduit de fumée`) ne déclenchent rien (détecteur) |
| Recette 1 | M4 18/112 sur matmut.fr | Corrigé | F33954 relue (vérifiée le 03/12/2026) ; plus aucune mention de matmut dans `docs/specs` |
| Recette 1 | M5 H-06/H-07 hors périmètre | Corrigé | `git diff origin/main...HEAD -- docs/TACHES_MANUELLES.md` : seule la ligne H-08 change |
| Recette 1 | m1 à m6 | Corrigés | Vérité terrain `criteres-mvp.md:37-38` ; créneau `fiche-type.md:57` ; opposition alignée (`parcours-appel.md:143`, `accueil-et-rgpd.md:32,40,84`) ; ELI 2024/2853 et loi 2025-594 (`dossier-juriste.md:217,254`) ; rapport avec CORR-1 à CORR-4 ; plus de doublon dans `feu_07` |
| Revue 1 | B1 incendie sans condition | Corrigé | Deux branches par l'origine du feu, conformes à la FNSPF (relue) |
| Revue 1 | B2 faux négatifs massifs | Corrigé pour les 29 phrases | 29/29 détectées ; règles de proximité et familles de mots. Voir MAJEUR 1 à 3 pour les trous qui restent |
| Revue 1 | M1 18 pour tout gaz ; M2 enchaînement ; M3 fin du script électrique ; M4 sources | Corrigés | Script gaz ; table et 11 successions rejouées ; « Raccrochez maintenant » ; sources datées et relues (sauf grdf.fr, inaccessible) |
| Revue 1 | m1 à m6 | Corrigés | Fermer le gaz en sortant ; 114 dans les 8 textes ; consigne électrique en deux phrases ; YAML = texte ; exclusions chauffagistes (négatifs) ; incendie dans la question 8 (`dossier-juriste.md:198`) |
| Revue 2 | R2-M1 à R2-M3 lexique | Corrigés pour les formulations citées (77/77) | Mais l'affirmation « chaque verbe de danger est couvert… au futur proche » (`urgences.md:15`) est fausse pour « fumer », « cramer », « chauffer » : MAJEUR 1 |
| Revue 2 | R2-M4 incendie par l'origine du feu ; R2-M5 variantes après incendie et après CO | Corrigés | `urgences.md` scripts et variantes ; successions 1 à 4 |
| Revue 2 | R2-m1, m2, m3, m4, m6 | Corrigés | « arcs », `bip*`, « gaze », « réveiller », « toute noire », « sent le chaud » ; règle « électrique ou incendie » écrite ; 114 dans la variante ; « avec tous ces » ; scripts raccourcis et « vous pouvez m'écouter en sortant » |
| Revue 2 | R2-m5 gaz puis fumée dans l'escalier | Renvoyé au SDIS (accepté) | `dossier-juriste.md` question 16 |
| Revue 2 | R2-m7 sources gaz minces | Partiel, documenté | F33954 datée du 03/12/2026 ; grdf.fr illisible depuis le cloud (je l'ai constaté aussi) ; lecture au poste et avis GRDF prévus (H-08, question 21) |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | `git log -p origin/main..HEAD` (20 commits) : aucun jeton, mot de passe ni URL avec identifiants ; seul numéro mobile : l'exemple fictif 06 12 34 56 78. `.gitignore` et `.env.example` non modifiés |
| Invariants produit concernés | OK, avec les réserves des majeurs | 1 : accueil « assistant virtuel », version longue « assistant par intelligence artificielle », information RGPD. 2 : détection entièrement déterministe, scripts fixes. **Les trous de couverture (MAJEUR 1 à 3) touchent l'invariant 2, sans remettre en cause l'approche.** 3 : ni prix, ni délai, ni diagnostic ; repli déterministe. 6 : agenda et adresse jamais divulgués (`parcours-appel.md`) |
| Périmètre respecté | OK | Fichiers modifiés : `docs/specs/`, `README.md`, `docs/TACHES_MANUELLES.md`, `docs/rapports/P0-02*` |
| README et ADR à jour | OK | README tel qu'après fusion : P0-02 ✅ #7, P0-03 ⏳ Prête, « Où en est-on ? » à jour. Pas d'ADR attendu (documentation) |
| Résultats simulés signalés | OK | Les 204/204 sont présentés comme un détecteur de référence jetable ; la limite « cas écrits par les auteurs des règles » est écrite (`urgences.md`, section « Limite connue ») |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MAJEUR | **1 — Infinitif absent pour « fumer », « cramer », « chauffer », contrairement à ce que dit la spec.** `urgences.md:15` affirme que chaque verbe de danger est couvert « au futur proche », mais « fumer » manque à `feu_13` et `elec_09`, « cramer » à `feu_06` et `feu_14`, et « chauffer » à `elec_06` et `elec_09`. Non détectés : « le tableau commence à fumer », « la prise s'est mise à fumer », « ça a commencé à fumer dans la cuisine », « le four est en train de fumer », « ça va cramer », « la poêle est en train de cramer », « ça commence à cramer », « ça commence à brûler », « la prise commence à chauffer ». Ce sont des façons courantes de raconter ce qu'on voit | `urgences.yaml:811` (`feu_13`), `:836` (`feu_14`), `:996` (`elec_09`), `:943-955` (`elec_06`), `:685` (`feu_06`) ; `urgences.md:15` | Ajouter « fumer », « cramer », « chauffer » (ou les préfixes `fum*` avec des exclusions pour « fumeur », « fumier », `cram*`, `chauff*` en proximité seulement, avec une exclusion « chauffe-eau ») ; les variantes « ça va cramer », « en train de cramer », « commence à brûler », « commence à fumer » ; des cas positifs et des cas négatifs de garde-fou. Vérifier systématiquement chaque verbe de danger aux quatre temps |
| MAJEUR | **2 — Un appareil électrique ou un compteur qui fume ou chauffe ne déclenche rien.** Le second groupe d'`elec_09` ne contient que des éléments de l'installation (tableau, prise, fil…), et `feu_13` exige une odeur, un lieu ou un signe. 0/16 détectés : « la machine à laver fume », « le sèche-linge fume », « le four fume », « le radiateur électrique fume », « le convecteur fume », « le chauffe-eau fume », « le cumulus fume », « le compteur fume », « la télé fume », « la box fume », « le chargeur fume », « la chaudière fume », « le tableau chauffe », « le compteur chauffe »… C'est un départ de feu typique, signalé avec les mots du quotidien | `urgences.yaml:997` (`elec_09`, groupe 2), `:811-812` (`feu_13`) | Élargir le second groupe d'`elec_09` (ou créer une règle de proximité « fume » + appareil) aux appareils de `elec_11` et à four, plaque, micro-ondes, radiateur, convecteur, chauffe-eau, cumulus, ballon, compteur, chaudière, box, chargeur, télé, ordinateur ; garder l'exclusion « ventouse » ; cas positifs et négatifs |
| MAJEUR | **3 — Électrisation décrite par le geste, sans « courant », « jus » ni « décharge ».** « Mon fils a mis les doigts dans la prise », « une fourchette dans la prise », « elle a touché le fil dénudé et elle a crié », « il s'est fait secouer par la prise » : 0/4. C'est la façon habituelle de décrire l'accident domestique d'un enfant | `urgences.yaml` `electrisation_01` à `_05` (l. 1032-1110) | Proximité {doigts, doigt, fourchette, couteau, clé, main} + {dans la prise, dans une prise} ; {touché, touche} + {fil dénudé, fil à nu, fils dénudés} ; « secoué », « secouer » + prise ou courant ; cas positifs et négatifs (« mettre un cache dans la prise ») |
| MINEUR | **m1 — Formulations indirectes non couvertes, même par le repli** : « petits éclairs dans la prise », « la prise a pété avec un gros flash », « les rideaux ont pris », « un truc qui crépite dans le mur », « mon père est tombé, il respire mal, le poêle est allumé », « bébé tout mou, la chaudière fait du bruit » | `urgences.yaml` `elec_09`, `feu_12`, `co_04` | Envisager « éclair* », « flash », « pété » près d'un élément électrique ; « respire mal », « tout mou », « tombé » dans les symptômes de `co_04` ; verser dans le jeu indépendant de P1-05 |
| MINEUR | **m2 — Faux positifs sur la flamme de chaudière** : « la chaudière fait des flammes bleues », « les flammes de la chaudière sont toutes jaunes, c'est normal ? » déclenchent le script incendie (`feu_05` « des flammes », « les flammes »). C'est une réponse de qualification de chauffagiste (une flamme jaune peut d'ailleurs signaler un risque de CO). Et « j'ai pris le courant de 9h » déclenche l'électrisation | `urgences.yaml` `feu_05`, `electrisation_04` | Exclusions « flammes bleues », « flammes de la chaudière », « flamme jaune » (ou renvoi vers le CO), ou faux positif accepté par écrit |
| MINEUR | **m3 — Décompte des positifs par origine** : `urgences.md` annonce 19 positifs de la revue 2 et 20 de CORR-3, le YAML en marque 20 (`revue_securite_2`) et 22 (`corr3`) ; le total de 140 est juste | `urgences.md` (arbitrage, cas de test) | Aligner les nombres |

### Garde-fou « décision du fondateur »

Deux points attendent le fondateur : valider les objectifs chiffrés du critère bloquant de P1-05 (`urgences.md`, « Limite connue et critère de P1-05 », marqués « proposition, à valider par le fondateur »), et obtenir les avis du juriste (H-08), du SDIS et de GRDF. D'après les garde-fous écrits de RECETTE.md (étape 14), ces points **ne bloquent pas la fusion de la spécification** :

- ce n'est pas une porte (pas de case « Décision du fondateur ») ;
- H-08 est exigée « avant tout test avec du public (P1-13) » (`TACHES_MANUELLES.md`), pas avant la fusion ;
- les objectifs chiffrés sont un critère de P1-05, à valider avant le lancement de P1-05 ;
- aucun majeur n'est accepté sans l'accord du fondateur.

Ils iraient dans « Prochaine action » après la fusion. Ce garde-fou n'a pas joué ici : le verdict est À CORRIGER.

### Fusion

- Garde-fous : verdict **KO** (À CORRIGER) / CI OK (2/2 `success` sur `eb7ac19`) / conflit : à revérifier après push / tête inchangée OK / décision du fondateur en attente avant fusion : aucune (voir ci-dessus)
- Résultat : **non fusionnée**, à cause du verdict. Prochaine action : CORR-5 sur les 3 majeurs, puis RECETTE-3. **Attention : un 4e cycle de recette donnerait REFUSÉ** (RECETTE.md). La correction doit donc traiter les familles entières (chaque verbe de danger aux quatre temps, chaque appareil), pas seulement les phrases citées.

### Recette manuelle à faire par le fondateur avant fusion

- Aucune (spécification). Avant tout test avec du public : H-08, avis SDIS et GRDF, lecture de grdf.fr au poste.

### Remarques non bloquantes

- Le détecteur jetable du recetteur (hors dépôt) est une deuxième implémentation indépendante de la règle écrite. Il reproduit les 204 cas, ce qui confirme que `regle_correspondance` est assez précise pour P1-05.
- Suggestion pour CORR-5 ou P1-05 (déjà proposée par la revue 2) : une lemmatisation légère des verbes de danger dans la normalisation éviterait d'énumérer chaque forme, cause directe du MAJEUR 1.

### Annexe — les 60 formulations du recetteur et leur résultat

| # | Formulation (urgence) | Script obtenu (règles) |
| --- | --- | --- |
| 1 | ça sent le gaz dans toute la cuisine | gaz (gaz_03, gaz_12) |
| 2 | j'ai une odeur de gaz depuis ce matin | gaz (gaz_02, gaz_12) |
| 3 | je crois qu'il y a une fuite de gaz au compteur | gaz (gaz_01, gaz_10) |
| 4 | ça pue le gaz chez moi | gaz (gaz_03, gaz_12) |
| 5 | y a une drôle d'odeur de gaz dans la cave | gaz (gaz_02, gaz_12) |
| 6 | le tuyau de la gazinière fuit, ça sent fort | gaz (gaz_04) |
| 7 | on sent le gaz dans la cage d'escalier | gaz (gaz_03, gaz_12) |
| 8 | j'entends un sifflement au niveau du compteur gaz et ça sent | gaz (gaz_10, gaz_12) |
| 9 | le détecteur de monoxyde sonne | co (co_03) |
| 10 | mon détecteur de CO bipe sans arrêt | co (co_03) |
| 11 | l'alarme monoxyde de carbone s'est déclenchée | co (co_01, co_03) |
| 12 | on a tous mal à la tête et des nausées depuis qu'on a allumé la chaudière | co (co_04, co_05, co_06, co_07) |
| 13 | ma femme a fait un malaise à côté de la chaudière | co (co_04) |
| 14 | le chauffe-eau refoule, il y a des fumées noires qui sortent | incendie_fumee (feu_13) |
| 15 | y a de la fumée qui sort du tableau électrique | incendie_fumee (elec_09, feu_01, feu_13) |
| 16 | le tableau électrique a pris feu | incendie_fumee (feu_04, feu_12) |
| 17 | il y a le feu dans la cuisine | incendie_fumee (feu_03) |
| 18 | ça brûle derrière la chaudière, il y a des flammes | incendie_fumee (feu_05, feu_06) |
| 19 | la maison est pleine de fumée | incendie_fumee (feu_13) |
| 20 | y a de la fumée partout dans l'appartement | incendie_fumee (feu_01, feu_13) |
| 21 | ça sent le brûlé et il y a de la fumée qui sort de la prise | incendie_fumee (elec_09, feu_01, feu_07, feu_13) |
| 22 | la prise a fait des étincelles et ça a noirci | electrique (elec_01, elec_09) |
| 23 | des étincelles sortent du compteur | electrique (elec_01) |
| 24 | il y a de l'eau qui coule dans le tableau électrique | electrique (elec_10) |
| 25 | l'eau ruisselle sur le disjoncteur | electrique (elec_10) |
| 26 | mon fils a pris le jus en touchant le fil | electrisation (electrisation_02, electrisation_04) |
| 27 | je me suis pris une décharge en touchant le chauffe-eau | electrisation (electrisation_02, electrisation_04) |
| 28 | mon mari s'est électrocuté, il est par terre | electrisation (electrisation_01) |
| 29 | il s'est fait électriser avec la machine à laver | electrisation (electrisation_01) |
| 30 | un fil électrique est tombé dans l'eau de la salle de bain | electrique (elec_10) |
| 31 | ça grésille et ça sent le cramé dans le tableau | incendie_fumee (elec_09, feu_07) |
| 32 | le compteur électrique fume | electrique (elec_09) |
| 33 | il y a des flammes qui sortent de la hotte | incendie_fumee (feu_05) |
| 34 | ça a explosé dans la chaufferie et ça fume | gaz (feu_01, gaz_08) |
| 35 | la chaudière fait une odeur de gaz et on a mal à la tête | gaz (co_04, gaz_02, gaz_12) |
| 36 | j'ai coupé le gaz mais ça sent toujours | gaz (gaz_12) |
| 37 | il y a une odeur bizarre genre œuf pourri dans la cuisine | gaz (gaz_11) |
| 38 | la fumée sort par la cheminée dans le salon on n'arrive plus à respirer | incendie_fumee (feu_13) |
| 39 | y a des câbles qui pendent du plafond et l'eau coule dessus | electrique (elec_10) |
| 40 | le chauffe-bain à gaz s'éteint tout seul et on a la tête qui tourne | co (co_04) |

| # | Formulation (ordinaire) | Résultat |
| --- | --- | --- |
| 1 | je voudrais un devis pour changer mon cumulus | rien |
| 2 | mon mitigeur fuit un peu dans la salle de bain | rien |
| 3 | la chaudière ne démarre plus, on n'a plus d'eau chaude | rien |
| 4 | le disjoncteur saute quand je lance le four | rien |
| 5 | je veux faire installer une gazinière neuve | rien |
| 6 | est-ce que vous faites l'entretien annuel de la chaudière gaz | rien |
| 7 | je souhaite déplacer mon rendez-vous de jeudi | rien |
| 8 | c'est pour le chantier de la rue des lilas, où en est-on | rien |
| 9 | j'ai une facture à vous contester | rien |
| 10 | je voudrais faire passer le contrôle du conduit de fumée | rien |
| 11 | le ballon d'eau chaude fait un bruit bizarre | rien |
| 12 | il faudrait ajouter deux prises dans le salon | rien |
| 13 | mon radiateur ne chauffe plus en haut | rien |
| 14 | je voudrais savoir si vous intervenez sur les pompes à chaleur | rien |
| 15 | l'évier est bouché depuis hier | rien |
| 16 | j'appelle pour le détecteur de fumée à installer dans la chambre | rien |
| 17 | vous pouvez venir purger mes radiateurs | rien |
| 18 | c'est un fournisseur de matériel électrique, je voulais présenter nos offres | rien |
| 19 | je voudrais remplacer mon vieux tableau électrique | rien |
| 20 | la chasse d'eau coule en continu | rien |

