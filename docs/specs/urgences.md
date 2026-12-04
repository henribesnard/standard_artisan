# Urgences — spécification fonctionnelle V1

Ce document spécifie la détection d'urgence et les scripts fixes, mot pour mot. La détection est **entièrement déterministe** : elle repose sur des expressions et des règles écrites dans [urgences.yaml](urgences.yaml), sans intervention du modèle de langage.

**Invariant produit :** le modèle de langage ne décide jamais seul d'une urgence (CLAUDE.md, invariant 2). L'agent ne donne **jamais** de diagnostic ni de délai d'intervention, y compris pendant et après un script d'urgence.

## Principe de fonctionnement

1. Le module de détection surveille **en continu** les tours de parole de l'appelant pendant toute la durée de l'appel (étape 3 du [parcours d'appel](parcours-appel.md)). Les phrases de l'agent ne sont jamais analysées.
2. Chaque segment de transcription (partiel ou final) est **normalisé** : minuscules, accents retirés, apostrophes, traits d'union et ponctuation remplacés par des espaces.
3. Il est comparé aux règles de [urgences.yaml](urgences.yaml), **en mots entiers** (jamais de sous-chaîne au milieu d'un mot : « gaz » ne correspond pas à « gazinière ») :
   - règle **seule** : une expression suffit (« ça sent le gaz », « il y a de la fumée », « eau dans le tableau ») ;
   - règle **proximité** : un mot de danger et un mot de contexte, dans le même tour, à quelques mots l'un de l'autre et **dans n'importe quel ordre** (« gaz » à 6 mots au plus de « fuit », « fuite », « s'échappe », « siffle », et à 10 mots au plus de « sent », « sentait », « pue », « odeur » : « ça sent **fort** le gaz », « le gaz fuit », « ma bouteille de butane fuit », « je sens une odeur dans la cuisine, je pense que c'est le gaz ») ;
   - règle **combinaison** : il faut un terme de chaque groupe, dans le même tour de parole (« détecteur de CO » + « sonne ») ou sur l'ensemble de l'appel (symptôme « mal à la tête » + appareil « chaudière » ; « ça sent bizarre » puis, au tour suivant, « je crois que c'est le gaz ») ;
   - **temps verbaux** (deuxième revue sécurité, R2-M1 ; recette 2, majeur 1) : chaque verbe de danger est couvert au présent, à l'imparfait, au passé composé et à l'infinitif après un auxiliaire (« commence à », « s'est mis à », « est en train de », « va », « risque de », « peut »), avec ses formes familières (« ça sentait le gaz », « ça puait le gaz », « ça schlingue », « ça brûlait », « ça a cramé », « les rideaux flambaient », « il s'est pris du 220 », « le tableau commence à fumer », « ça va cramer », « la prise commence à chauffer ») ;
   - **appareils** (recette 2, majeur 2) : chaque verbe de danger (fume, fait de la fumée, brûle, crame, flambe, s'enflamme, fond, grésille, crépite, sent le chaud, chauffe ou surchauffe pour un élément électrique) est croisé avec les éléments de l'installation (tableau, prise, multiprise, rallonge, fil, câble, disjoncteur, interrupteur, compteur, Linky), les appareils électriques et l'électroménager (machine à laver, sèche-linge, four, plaque, micro-ondes, hotte, frigo, radiateur, convecteur, chauffe-eau, cumulus, box, télé, ordinateur, chargeur, lampe, batterie, trottinette…), les appareils à combustion et les objets inflammables (chaudière, poêle, insert, gazinière, casserole, friteuse, matelas, rideaux…) ;
   - **électrisation décrite par le geste** (recette 2, majeur 3) : doigts ou objet métallique dans une prise ou une douille, fil dénudé ou prise mouillée touché, « secoué », « secousse », « ça picote » près d'une prise ou d'un geste de toucher, cri, pleurs ou brûlure après avoir touché un élément électrique, fil mordu ou prise léchée ;
   - **recette du cycle 3** (CORR-6) : une flamme, une petite flamme ou un arc sur un élément de l'installation ou un appareil électrique, ou au moment de brancher (« la prise a fait une flamme », « une flamme bleue est sortie du disjoncteur », « quand j'ai branché, ça a fait une flamme ») ; de la fumée vue ou qui entre chez soi, sans mot de lieu (« je vois de la fumée », « la fumée passe sous la porte », « la fumée rentre chez moi », « ça dégage de la fumée ») ; « mettre le feu » à tous les temps (« la bougie a mis le feu au rideau », « le grille-pain a mis le feu », « ça va mettre le feu ») ; « se sentir mal », « pas bien », « mal au cœur », « mal de crâne », « dans les vapes », « dit n'importe quoi » avec un appareil à combustion sur l'ensemble de l'appel ; un appareil à gaz (gazinière, plaque gaz, four à gaz, réchaud, brûleur, détendeur) qui fuit, est percé ou sent, mots non collés (« ma gazinière elle fuit », « il y a une fuite sur la gazinière », « ça sent bizarre vers la gazinière ») ; des flammes qui sortent ou débordent ;
   - **familles de mots** : un terme qui finit par `*` couvre toutes les formes qui commencent ainsi (« électris\* » : électrisé, électrisée, électriser ; « évanoui\* ») ;
   - **exclusions** : une expression figée annule une occurrence seulement si elle la contient entièrement (« il n'y a pas le feu », « détecteur de monoxyde » dans une demande d'installation, « j'allume le feu dans l'insert », « prise d'eau »). Une autre expression de danger dans la même phrase déclenche quand même.
4. Dès qu'une règle correspond, le script de la catégorie est prononcé **immédiatement**, en interrompant le parcours normal.
5. **Priorité** quand plusieurs catégories sont détectées dans le même tour : gaz, puis incendie / fumée, puis électrisation, puis CO, puis électrique. Raison : le script gaz interdit toute étincelle, alors que les autres scripts font arrêter un appareil ou couper le disjoncteur ; le script électrisation interdit de toucher la victime, alors que le script CO fait sortir « avec toutes les personnes présentes ». **Électrique ou incendie** (deuxième revue sécurité, R2-m2) : fumée, chaleur ou fonte sur un élément électrique seul (« ma prise fume ») donne le script électrique, dont la deuxième consigne fait sortir et appeler le 18 s'il y a de la fumée ; dès qu'une règle incendie correspond aussi (flammes, « ça brûle », odeur de brûlé, fumée dans une pièce), le script incendie passe en premier et l'électrique est couverte.
6. **Urgences successives** (revue sécurité, défaut M2) : chaque catégorie détectée pendant l'appel déclenche **son script une fois**, qu'elle arrive dans le même tour qu'une autre ou plus tard, sauf si elle est **couverte** par un script déjà prononcé (table ci-dessous). Une catégorie couverte est journalisée et transmise à l'artisan. Toutes les catégories détectées figurent dans l'alerte.

### Enchaînement des scripts

| Script déjà prononcé ↓ / catégorie détectée ensuite → | Gaz | Incendie / fumée | Électrisation | CO | Électrique |
| --- | --- | --- | --- | --- | --- |
| **Gaz** | — | prononcé | variante **électrisation après gaz** (après **incendie** si le script incendie a aussi été prononcé) | couverte (arrêter un appareil contredit « aucune étincelle » ; gaz fait déjà sortir et appeler le 18) | couverte (couper le disjoncteur contredit « aucune étincelle ») |
| **Incendie / fumée** | prononcé | — | variante **électrisation après incendie** | couverte (ouvrir portes et fenêtres contredit « fermez les portes » ; incendie fait déjà sortir ou se protéger et appeler le 18) | couverte (incendie fait déjà sortir ou se protéger ; ne pas approcher le tableau près d'un feu) |
| **Électrisation** | prononcé, puis variante **électrisation après gaz** (sauf si la variante après incendie a déjà été prononcée) | prononcé, puis variante **électrisation après incendie** | — | prononcé | couverte (ne pas toucher la personne, couper seulement sans danger) |
| **CO** | prononcé | prononcé | variante **électrisation après CO** | — | prononcé |
| **Électrique** | prononcé | prononcé | prononcé | prononcé | — |

Quand plusieurs scripts sont prononcés à la suite **dans le même tour**, la dernière phrase de chacun (« Raccrochez maintenant… ») est omise sauf pour le dernier, et chaque script après le premier commence par « ATTENTION, autre danger. Voici ce que vous devez faire : » au lieu de la phrase d'ouverture. Les variantes (deuxième revue sécurité, R2-M5) retirent du script électrisation ce qui contredit le premier script : la coupure au disjoncteur (gaz, incendie) et « restez près de la personne » dans un logement en feu, enfumé ou chargé de monoxyde de carbone. Les cas de test `successions` du YAML couvrent ces enchaînements (CO puis électrisation, incendie puis électrisation, électrisation puis incendie, gaz puis incendie puis électrisation, gaz puis électrisation, électrisation puis gaz, gaz puis électrique couverte, électrique puis incendie, incendie puis CO couverte, odeur puis gaz au tour suivant, et un appel ordinaire en deux tours).

### Arbitrage entre faux positifs et faux négatifs

- **Aucun faux négatif n'est toléré** : une vraie urgence doit toujours déclencher son script (taux d'urgences mal orientées = 0 %, voir [criteres-mvp.md](criteres-mvp.md)). C'est pourquoi la correspondance ne repose plus sur des suites de mots exactes et contiguës : la revue sécurité a montré qu'elles rataient 21 formulations orales réalistes sur 29 (défaut B2).
- Un **faux positif** interrompt un appel ordinaire. Il est accepté quand le doute porte sur une vraie situation de danger (« il n'y a pas d'odeur de gaz mais… », « ça ne sent pas vraiment le gaz » déclenchent le script gaz : les négations ne sont pas traitées) ou quand la tournure ressemble à un signalement (« ma chaudière gaz fuit », qui vise souvent une fuite d'eau ; « ça sent l'œuf pourri », qui peut venir d'un chauffe-eau ; « j'ai mal à la tête avec ce bruit de chaudière »). Il est refusé quand il vient d'un mot isolé du vocabulaire courant des métiers : **aucun mot isolé comme « gaz », « CO », « feu », « flamme », « fumée », « court-circuit » ne déclenche seul**, car ce sont aussi les réponses aux questions de [qualification](qualification-par-metier.md) (« chaudière gaz ou fioul ? »). Ces mots ne déclenchent que près d'un second mot qui signale le danger.
- Le fichier YAML contient les **cas de test** (clé `cas_de_test`) : **734 positifs** (32 cas de départ sans origine, les 29 formulations de la première revue sécurité, les 20 de la deuxième revue (16 faux négatifs, 3 cas « autre catégorie », 1 enchaînement), 22 de CORR-3 (dont 2 enchaînements), 37 de CORR-4 sur les temps verbaux et les formes familières, 270 de CORR-5, 44 sondes de la recette du cycle 2, 127 sondes et formulations à l'aveugle de la recette du cycle 3 et 153 de CORR-6), **198 négatifs** (dont les faux positifs de la recette du cycle 1, des deux revues, des garde-fous des règles élargies, 50 phrases ordinaires de clients écrites par CORR-5 et 96 de CORR-6), **9 faux positifs acceptés par écrit**, **3 cas de la phrase de repli** et **19 appels en plusieurs tours** (`successions`). Les nombres par origine se recomptent avec la clé `origine` de chaque cas. Ils deviennent des tests bloquants en P1-05. Vérification le 2026-12-04 (CORR-6) avec deux détecteurs de référence jetables, hors dépôt, écrits d'après la règle du YAML (celui de CORR-5 et celui de l'agent de recette du cycle 3) : 734/734 positifs, 198/198 négatifs, 9/9 faux positifs acceptés, 3/3 repli, 19/19 successions. Les 270 positifs de CORR-5 sont un échantillon d'un **produit croisé** généré hors dépôt (10 047 phrases : chaque verbe de danger, à chaque temps et après chaque auxiliaire, avec chaque élément de l'installation, appareil électrique ou appareil à combustion ; et 1 804 phrases d'électrisation : 11 victimes × 41 gestes × 4 suites) : 100 % détectés, avec un script sûr (incendie, électrique ou gaz pour un feu ou une fumée d'origine électrique, selon la règle « électrique ou incendie »), avant comme après CORR-6. Les 153 positifs de CORR-6 sont un cas par élément électrique « fait des flammes bleues » et un échantillon d'un second produit croisé (2 982 phrases : 57 éléments ou appareils électriques × 21 tournures de flamme, d'arc ou d'étincelle ; fumée vue ou qui entre × sujets et lieux ; « mettre le feu » × 10 sujets × 9 temps × 6 objets ; 21 + 11 formes de malaise × 22 appareils à combustion, dans un tour ou deux ; 10 appareils à gaz × 23 tournures de fuite ou d'odeur) : 100 % détectés avec un script sûr (un malaise près d'un appareil de cuisson au gaz donne le script gaz, qui fait sortir et aérer, et couvre le CO). Les 105 urgences des deux revues sécurité, les 102 de la recette du cycle 2 et les 50 urgences à l'aveugle et 84 sondes de la recette du cycle 3 sont toutes détectées. Faux positifs : 0 sur 50 phrases ordinaires de CORR-5, 0 sur les 20 de la recette du cycle 2, 1 sur les 25 de la deuxième revue (détecteur de CO qui bipe, accepté par écrit), 1 sur les 50 de la recette du cycle 3 (détecteur de fumée qui bipe, accepté par écrit), et sur 85 phrases ordinaires de CORR-6 : 5/60 au premier passage puis 1/60, et 4/25 sur un second jeu écrit après les corrections puis 2/25 (les 3 restants sont acceptés par écrit).
- **Choix assumés par CORR-5** (exclusions, chacune avec un cas négatif) : « a cramé » dit d'un appareil ou d'une pièce veut dire « en panne » (« le moteur du volet roulant a cramé », comme « la résistance du chauffe-eau a cramé » déjà exclue par CORR-4) ; le présent « crame », l'imparfait et l'infinitif déclenchent ; la vapeur d'une bouilloire, d'une cafetière ou d'un fer à repasser qui « fume » ; un spot ou un plafonnier qui « chauffe » (normal pour un halogène) ; « ça grésille » seul (bruit sur la ligne téléphonique) ; la combustion normale d'un poêle ou d'une chaudière (« le poêle brûle bien », « brûle du bois ») ; la cigarette (« fumer une », « arrêter de fumer ») ; les prix qui explosent ou flambent ; « ne chauffe plus ». La flamme d'un brûleur décrite par sa couleur ne déclenche plus le script incendie : bleue, rien (normal) ; jaune ou orange, script CO (`co_08`), car c'est un signe de mauvaise combustion (à confirmer avec GRDF, H-08). « Des flammes bleues qui sortent du compteur » déclenche toujours le script incendie.
- **Choix assumés par CORR-6** (recette du cycle 3) : l'exclusion de la flamme bleue, jaune ou orange (`feu_05`) ne vaut plus que si l'appareil à combustion est nommé juste avant (« la chaudière fait des flammes bleues », « le poêle à granulés fait des flammes jaunes », « ma chaudière, elle fait des flammes bleues ») : « la prise fait des flammes bleues », « le tableau fait des flammes bleues », « ça fait des flammes bleues » déclenchent le script incendie. Une flamme ou un arc sur un élément électrique sans « des flammes » (« la prise a fait une flamme ») donne le script électrique, dont la deuxième consigne fait sortir et appeler le 18 s'il y a des flammes ; dès que les flammes sortent ou débordent, l'incendie passe en premier (`feu_19`). La flamme jaune ou orange d'un feu de bois ou de granulés est normale (exclue de `co_08`). Toute odeur attribuée à un appareil à gaz déclenche le script gaz, même « elle sent le vieux » ou « elle sent le neuf » (faux positifs acceptés : l'agent ne juge pas une odeur). Un malaise près d'un appareil de cuisson au gaz peut donner le script gaz plutôt que CO (« je me sens mal… la gazinière »), qui est sûr. Restent exclus : « mettre le feu dans la cheminée » (allumer), « je me sens mal de vous déranger », « ça va pas bien » dit d'une chose, la fumée d'une cheminée, d'une cigarette ou d'un barbecue, l'évier qui refoule, l'intoxication alimentaire, « arc de cercle ».
- **Limite connue** : voir la section [« Limite connue et critère de P1-05 »](#limite-connue-et-critère-de-p1-05) ci-dessous.

## Catégories d'urgence et sources officielles

Sources consultées le **2026-12-04** (pages lues depuis l'environnement cloud).

| Catégorie | Situations couvertes | Numéros | Source des consignes |
| --- | --- | --- | --- |
| **Gaz** | fuite ou odeur de gaz (gaz de ville, bouteille ou citerne de butane ou de propane), détecteur de gaz qui sonne | **18, 112** ; GRDF **0 800 47 33 33** pour le gaz de ville ; **114** | [Carnet de santé habitat, fiche 13 « Installation intérieure gaz »](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_13_-_Pages_de_carnet_de_sante_2015_web.pdf) (2015, renvoi vers developpement-durable.gouv.fr) : « fermez le robinet de gaz, ouvrez les fenêtres pour aérer, ne provoquez ni flammes ni étincelles, sortez et appelez un numéro d'urgence » (18 ou 112). [GRDF, brochure de prévention pour les particuliers](https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf) (non datée) : « Éloignez-vous le plus rapidement possible du lieu de l'incident. Téléphonez à distance pour éviter toute étincelle » ; 0 800 47 33 33, réseau de gaz naturel. [service-public.gouv.fr F33954](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954) : le 18 vaut pour « une explosion ou dégagement de gaz ». La page [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz) (consultée le 2026-12-03) était inaccessible depuis l'environnement cloud le 2026-12-04 : à revérifier au poste (H-08) |
| **CO** (monoxyde de carbone) | détecteur de CO qui sonne, symptômes (maux de tête, nausées, malaise, personne qui ne se réveille pas) avec un appareil à combustion, plusieurs personnes malades, intoxication | **15, 18, 112** ; **114** | [Santé publique France, communiqué du 23/11/2026](https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies) : aérer immédiatement, arrêter les appareils à combustion si possible, évacuer sans attendre, appeler le 15, le 18 ou le 112 (114 pour les personnes malentendantes). Même ordre sur [info.gouv.fr, « Intoxication au monoxyde de carbone : les gestes qui sauvent »](https://www.info.gouv.fr/actualite/intoxication-au-monoxyde-de-carbone-les-gestes-qui-sauvent) (03/11/2021) |
| **Incendie / fumée** | fumée, flammes, odeur de brûlé, feu qui a pris, début de feu, feu de cheminée, détecteur de fumée qui sonne, fumée dans l'escalier | **18, 112** ; **114** | [FNSPF, fiche « Incendie domestique »](https://www.pompiers.fr/sites/default/files/publications/file/sqv_incendiedom.pdf) (09/2017) : feu chez vous, « fermez la porte de la pièce en feu et celle de votre appartement », « sortez par l'issue la plus proche » ; feu ailleurs, « restez chez vous », fermez la porte, « mouillez-la et calfeutrez-la avec un linge humide », « manifestez-vous à la fenêtre », « ne cherchez surtout pas à évacuer à tout prix » ; « appelez les secours dès que possible en composant le 18 ou le 112 ». [Ministère du Logement (DGALN), dépliant « Détecteur de fumée »](https://www.centre-val-de-loire.developpement-durable.gouv.fr/IMG/pdf/DGALN_Depliant_detecteur_de_fumee_mars_2013_cle08fae1.pdf) (03/2013) : feu en dessous ou sur le palier, « restez chez vous, les fumées dues à l'incendie risquent d'envahir les couloirs et les escaliers » ; feu au-dessus, sortez. [Dépliant interministériel « Incendie »](https://www.indre-et-loire.gouv.fr/contenu/telechargement/2269/10860/file/incendie.pdf) (Logement, Intérieur et autres ministères, 22/07/2008) : linges mouillés en bas des portes, aller à la fenêtre, « baissez-vous vers le sol », « ne prenez jamais l'ascenseur ». Confirmé par la [Ville de Paris, « Prévention des incendies »](https://www.paris.fr/pages/prevention-des-incendies-2530) (30/05/2022) |
| **Électrique** | étincelles, arc, eau dans le tableau, les prises ou les spots, tableau trempé, tableau ou prise qui fume, grésille ou crépite, fil ou prise qui fond ou chauffe, odeur de plastique, court-circuit avec fumée ou odeur | **18, 112** (15 si une personne est touchée) ; **114** | [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) (mise à jour 20/05/2022) : feu d'origine électrique, alerter et couper l'alimentation ; « attention à l'eau de ruissellement qui peut être conductrice ». [Santé.fr, « Inondations : quels sont les bons réflexes ? »](https://sante.fr/inondations-quels-sont-les-bons-reflexes) (23/07/2025) : « couper les réseaux d'électricité, de gaz et chauffage, sans se mettre en danger ». [Carnet de santé habitat, fiche 12 « Installation électrique »](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_12_-_Pages_de_carnet_de_sante_2015_web.pdf) (2015) : pas d'appareil électrique « les mains mouillées ou les pieds dans l'eau ». [Ministère de l'Écologie et du Logement, « Inondations : guide de remise en état des bâtiments »](https://www.nouvelle-aquitaine.developpement-durable.gouv.fr/IMG/pdf/guide_de_remise_en_etat.pdf) (03/2010) : « Ne tentez pas de remettre le courant avant que votre installation ait été vérifiée ». [Enedis, « Dépannage et urgences »](https://www.enedis.fr/aide-contact/depannage-et-urgences) (11/02/2026) ne traite que du réseau public : citée comme analogie seulement |
| **Électrisation** | une personne a été touchée par le courant (« pris le jus », « pris une châtaigne », « s'est fait électriser », « reçu du courant », « resté collé à la prise ») | **15, 18, 112** ; **114** | [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) : couper le courant « sans toucher le corps de la victime », alerter le 15, le 18 ou le 112, rester avec la victime |

**Numéros d'urgence** : [service-public.gouv.fr, fiche F33954 « Quels sont les numéros en cas d'urgence (Samu, pompiers...) et les numéros d'écoute ? »](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954), « vérifiée le 03 décembre 2026 », consultée le 2026-12-04 : **15** urgence médicale (Samu), **17** police secours, **18** pompiers (« incendie », « accident domestique », « explosion ou dégagement de gaz »), **112** numéro d'urgence européen, **114** pour les personnes sourdes, malentendantes, sourdaveugles ou aphasiques (SMS, application, site).

**Le 114 dans tous les scripts** (revue sécurité, m2) : la fiche F33954 le donne pour toutes les urgences. Une phrase courte (« Personne sourde ou malentendante : le cent quatorze, par SMS. ») le cite dans chaque script, juste avant « Je préviens l'artisan » : l'appelant entend l'agent, mais une personne de son entourage peut en avoir besoin.

---

## Scripts d'urgence — mot pour mot

> *Ces scripts sont à valider par un juriste (H-08) et à faire relire par un professionnel de la sécurité (SDIS ou GRDF) avant tout test avec du public. Ils ont été corrigés après les deux revues sécurité indépendantes du 2026-12-04 ([revue 1](../rapports/P0-02-revue-securite-urgences.md), [revue 2](../rapports/P0-02-revue-securite-urgences-2.md)).*

Chaque script est prononcé par l'agent vocal **mot pour mot**, sans variation, dès la détection : l'agent interrompt ce qu'il est en train de dire. Les numéros sont écrits en toutes lettres pour la synthèse vocale. Chaque script commence par la phrase d'ouverture « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement : » (ou « ATTENTION, autre danger. Voici ce que vous devez faire : » quand il suit un autre script dans le même tour).

**Ordre des consignes.** La première consigne ne doit jamais mettre l'appelant en danger dans aucune des situations que couvre la catégorie : elle éloigne du danger, interdit un geste dangereux, ou distingue d'abord les situations dont les consignes s'opposent (incendie : sortir ou rester enfermé). Une consigne de manipulation (fermer un robinet, arrêter un appareil, couper le disjoncteur) n'arrive qu'après, et toujours avec sa condition de sécurité. Chaque script se termine par « Raccrochez maintenant… » suivi de ce que l'appelant doit faire : rester en ligne retarde la sortie ou l'appel aux secours (GRDF : téléphoner à distance).

**Durée** (deuxième revue sécurité, R2-m6) : les scripts gaz, incendie et électrique ont été raccourcis sans retirer de consigne (gaz ≈ 50 s, incendie ≈ 58 s, électrique ≈ 55 s à 150 mots par minute, phrase d'ouverture comprise, contre 58, 63 et 64 s ; le script incendie garde ses deux branches et l'exception « ne sortez que si… », qui sont des consignes de sécurité). Le script gaz dit dès la première consigne « Vous pouvez m'écouter en sortant » : l'appelant n'attend pas la fin du script dans le logement.

### Script gaz

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez tout de suite, avec tout le monde. Vous pouvez m'écouter en sortant. Aucun interrupteur, même pour éteindre la lumière, aucun appareil électrique, aucune flamme.**
>
> **Deuxièmement : en sortant, seulement si c'est sur votre passage, fermez le gaz et ouvrez une fenêtre.**
>
> **Troisièmement : une fois dehors, loin du logement, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Pour le gaz de ville, appelez aussi GRDF : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan. Ne revenez pas avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* sortir d'abord, sans aucune étincelle (GRDF : s'éloigner au plus vite, téléphoner à distance ; fiche 13 : ni flamme ni étincelle). « Vous pouvez m'écouter en sortant » fait sortir l'appelant pendant le script au lieu de l'écouter dans le logement (deuxième revue sécurité, R2-m6). « Urgence Sécurité Gaz » est abrégé en « GRDF », plus court et plus connu ; le numéro reste répété. « Fermez le gaz » remplace « le robinet de gaz ou le bouton de la cuisinière » : il couvre les deux gestes, sans étincelle (défaut M1 c). L'interdit vise les interrupteurs et appareils **électriques** : fermer le bouton mécanique d'une cuisinière restée ouverte ne produit pas d'étincelle et reste permis (défaut M1 c). Fermer le robinet et aérer (fiche 13) ne sont demandés qu'en sortant et seulement sur le passage, pour ne pas retarder la sortie (défaut m1). Le **dix-huit est donné à tous** (service-public : « dégagement de gaz ») : il couvre le gaz en bouteille ou en citerne, que le numéro GRDF, limité au réseau de gaz naturel, ne couvre pas, ainsi qu'un feu ou une personne qui se sent mal (défaut M1 a, b).

### Script CO (monoxyde de carbone)

Distinct du script gaz : le monoxyde de carbone est invisible et sans odeur, il vient d'un appareil à combustion mal réglé (chaudière, chauffe-eau, poêle, groupe électrogène) et les consignes officielles ne sont pas celles d'une fuite de gaz (aérer, arrêter l'appareil, appeler les secours médicaux).

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ouvrez grand les portes et les fenêtres.**
>
> **Deuxièmement : si vous le pouvez, arrêtez la chaudière, le chauffe-eau, le poêle ou tout appareil de chauffage qui brûle du gaz, du fioul, du bois ou du charbon.**
>
> **Troisièmement : sortez du logement avec toutes les personnes présentes.**
>
> **Quatrièmement : une fois dehors, appelez les secours : le quinze, le dix-huit ou le cent douze.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* c'est l'ordre de Santé publique France et du Gouvernement (aérer, arrêter les appareils si possible, évacuer, appeler 15, 18 ou 112 ; 114). Si une odeur de gaz est aussi signalée, la priorité fait prononcer le script gaz, et le CO est couvert. Si une personne a été électrisée, le script électrisation passe avant (ne pas la toucher).

### Script incendie / fumée

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Si le feu est chez vous : sortez tout de suite, avec tout le monde. Fermez la porte de la pièce en feu et la porte d'entrée. Pas d'ascenseur.**
>
> **Si le feu est ailleurs dans l'immeuble, ou s'il y a de la fumée dans l'escalier : restez chez vous. Fermez la porte, mouillez-la, mettez des linges mouillés en bas, et montrez-vous à la fenêtre. Ne sortez que si le feu ou la fumée entre chez vous et que l'escalier est sans fumée.**
>
> **Dans la fumée, baissez-vous.**
>
> **Dès que vous êtes dehors ou à l'abri, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan. Une fois sorti, ne rentrez pas.**
>
> **Raccrochez maintenant et appelez le dix-huit. »**

*Pourquoi cet ordre :* les branches sont fondées sur **l'origine du feu**, comme les trois sources officielles (deuxième revue sécurité, R2-M4). Feu chez soi : sortir, fermer la porte de la pièce en feu et la porte d'entrée pour retarder la propagation, jamais l'ascenseur (FNSPF : « sortez par l'issue la plus proche » ; DGALN ; Ville de Paris). Feu ailleurs dans l'immeuble (autre logement, parties communes, étage du dessous, palier) ou fumée dans l'escalier : **rester chez soi**, porte fermée, mouillée et calfeutrée, se montrer à la fenêtre (FNSPF : « feu ailleurs… restez chez vous », « ne cherchez surtout pas à évacuer à tout prix » ; DGALN : feu en dessous ou sur le palier, « restez chez vous, les fumées risquent d'envahir les couloirs et les escaliers » ; Ville de Paris : feu hors du logement, « rester dans son appartement »). L'ancienne condition « ou si l'escalier est sans fumée : sortez » est retirée : un escalier libre au moment de l'appel peut s'enfumer pendant la descente. La sortie n'est permise dans la seconde branche que si le feu ou la fumée entre dans le logement **et** que l'escalier est sans fumée ; sinon l'appelant reste, se baisse sous la fumée et se montre à la fenêtre (FNSPF : « là où il y a de la fumée, il ne faut pas aller »). Le cas du feu **au-dessus** avec un escalier libre, où le DGALN conseille de sortir, entre dans la seconde branche (rester), comme le disent la FNSPF et la Ville de Paris pour tout feu hors du logement : rester porte fermée n'expose pas l'appelant ; ce choix est soumis au SDIS (dossier juriste, question 16). L'appel au dix-huit ne dépend pas de la sortie : « dès que vous êtes dehors, ou à l'abri derrière votre porte ». Les deux branches sont données dès le début, sans question à l'appelant.

### Script électrique (installation dangereuse)

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez à rien, et n'approchez pas du tableau, des fils ni de l'appareil.**
>
> **Deuxièmement : s'il y a de l'eau, de la fumée, des flammes ou une odeur de brûlé, sortez tout de suite et appelez de dehors le dix-huit ou le cent douze.**
>
> **Troisièmement : sinon, et seulement si le disjoncteur général est loin du danger, coupez-le, les mains sèches. Dans le doute, n'y touchez pas.**
>
> **Si quelqu'un a été touché par le courant, ne le touchez pas et appelez le quinze.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan. Ne remettez pas le courant avant la vérification d'un électricien.**
>
> **Raccrochez maintenant. S'il y a de l'eau ou de la fumée, sortez. »**

*Pourquoi cet ordre :* ne rien toucher d'abord. Le cas eau ou fumée passe avant toute manipulation : l'eau qui ruisselle peut être conductrice (INRS), l'appelant sort sans approcher le tableau. Couper le disjoncteur n'est proposé qu'ensuite, hors eau ou fumée, loin du danger, les mains sèches (Santé.fr : « sans se mettre en danger » ; fiche 12 : jamais les mains mouillées), en deux phrases courtes (défaut m3) ; « sinon » renvoie à la deuxième consigne (ni eau, ni fumée, ni flammes, ni odeur de brûlé), ce qui raccourcit le script sans retirer de condition (R2-m6). « Ne remettez pas le courant » reprend le guide de remise en état du ministère : ce n'est ni un diagnostic ni un délai. La question finale « Est-ce que vous êtes en sécurité ? », qui gardait en ligne un appelant à qui l'on venait de dire de sortir, est remplacée par « Raccrochez maintenant » (défaut M3).

### Script électrisation (personne touchée par le courant)

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez pas la personne tant qu'elle peut encore être en contact avec le courant.**
>
> **Deuxièmement : seulement si vous pouvez le faire sans danger, sans toucher la personne et sans eau autour de vous, coupez le courant au disjoncteur général.**
>
> **Troisièmement : appelez tout de suite le quinze, le dix-huit ou le cent douze.**
>
> **Si vous n'êtes pas en danger, restez près de la personne jusqu'à l'arrivée des secours.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan. Raccrochez maintenant et appelez le quinze. »**

*Pourquoi cet ordre :* l'INRS place la coupure du courant « sans toucher le corps de la victime » avant l'alerte, puis demande de rester avec la victime. La coupure reste conditionnelle : si elle n'est pas possible sans danger, l'appelant passe directement à l'appel des secours. « Rester près de la personne » est conditionné (« si vous n'êtes pas en danger ») : se protéger avant de secourir est la règle de base du secourisme (deuxième revue sécurité, R2-M5). Après un script gaz, incendie ou CO, une variante est prononcée à la place (ci-dessous).

### Variante « électrisation après gaz »

Prononcée quand une électrisation est signalée dans un appel où le script gaz a été (ou vient d'être) prononcé, et pas le script incendie : la coupure au disjoncteur du script électrisation contredirait « aucune étincelle ».

> **« ATTENTION, autre danger. Voici ce que vous devez faire :**
>
> **Ne touchez pas la personne. Ne touchez pas au disjoncteur ni à aucun interrupteur, à cause du gaz.**
>
> **Sortez et, une fois dehors, appelez tout de suite le dix-huit ou le cent douze : dites qu'il y a une odeur de gaz et une personne touchée par le courant.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Raccrochez maintenant et sortez. »**

*Limite à soumettre (H-08, SDIS) :* l'INRS demande de rester avec la victime ; en présence de gaz, la variante fait sortir l'appelant et appeler de dehors, sans toucher la victime. La deuxième revue sécurité juge cet arbitrage fondé (l'INRS place « sans toucher le corps de la victime afin d'éviter le sur-accident » en tête, GRDF demande de s'éloigner, le secourisme demande de se protéger d'abord), sous réserve de validation par un professionnel de la sécurité. Le 114 y est ajouté (R2-m3).

### Variante « électrisation après incendie »

Prononcée quand une électrisation est signalée dans un appel où le script incendie a été (ou vient d'être) prononcé, y compris après un script gaz (deuxième revue sécurité, R2-M5). Le script électrisation complet ferait couper le disjoncteur et « rester près de la personne » dans un logement en feu ou enfumé.

> **« ATTENTION, autre danger. Voici ce que vous devez faire :**
>
> **Ne touchez pas la personne. Ne touchez ni au tableau électrique ni à aucun interrupteur.**
>
> **Protégez-vous d'abord du feu et de la fumée, comme je viens de vous le dire : sortez si le feu est chez vous, sinon restez porte fermée.**
>
> **Appelez tout de suite les pompiers au dix-huit, ou le cent douze : dites qu'il y a un feu et une personne touchée par le courant.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Raccrochez maintenant et appelez le dix-huit. »**

*Pourquoi :* même arbitrage que la variante après gaz. L'INRS (feu d'origine électrique) demande l'alerte et des portes fermées ; la FNSPF : « là où il y a de la fumée, il ne faut pas aller ». Les branches « sortir » et « rester » du script incendie restent valables. Les pompiers (18) sont appelés pour le feu et la victime à la fois. À soumettre au SDIS (dossier juriste, question 16).

### Variante « électrisation après CO »

Prononcée quand une électrisation est signalée dans un appel où le script CO a été prononcé, et ni le script gaz ni le script incendie (deuxième revue sécurité, R2-M5). Le script CO a fait ouvrir les fenêtres et sortir : la variante garde la coupure du courant (le monoxyde de carbone n'est pas explosif), mais ne fait rester près de la victime que si l'appelant se sent bien.

> **« ATTENTION, autre danger. Voici ce que vous devez faire :**
>
> **Ne touchez pas la personne tant qu'elle peut encore être en contact avec le courant.**
>
> **Seulement si c'est sans danger, sans la toucher et sans eau autour de vous, coupez le courant au disjoncteur général.**
>
> **Laissez les portes et les fenêtres ouvertes, et appelez tout de suite le quinze ou le cent douze : dites qu'il y a une personne touchée par le courant et peut-être du monoxyde de carbone.**
>
> **Restez près de la personne seulement si vous vous sentez bien ; sinon, sortez.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Raccrochez maintenant et appelez le quinze. »**

*Pourquoi :* INRS (couper sans toucher la victime, alerter, rester avec elle) et Santé publique France (aérer, évacuer, 15 ou 112). Les symptômes du CO (maux de tête, vertiges, nausées) signalent que l'appelant lui-même est exposé : il sort alors. À soumettre au SDIS (dossier juriste, question 16).

---

## Après le script

1. **Alerte à l'artisan** : un SMS et une notification sont envoyés immédiatement à l'artisan :
   - « URGENCE — [catégorie] détectée lors d'un appel » (toutes les catégories détectées, prononcées ou couvertes)
   - Numéro de l'appelant (si disponible)
   - Horodatage
   - Transcription du segment déclencheur

2. **Journalisation** : l'événement est enregistré avec :
   - Identifiant de l'appel
   - Horodatage de chaque détection
   - Identifiant de la règle (`id` du YAML) et expression qui a déclenché
   - Catégories détectées, scripts prononcés (dans l'ordre) et catégories couvertes
   - Transcription complète du segment
   - Confirmation que chaque script a été prononcé en entier

3. **Suite de l'appel** : si l'appelant reste en ligne après le script, l'agent ne répond qu'en **répétant les phrases des scripts prononcés** (jamais de conseil supplémentaire, de diagnostic ni de délai d'intervention), en commençant par la première consigne du dernier script, puis répète sa dernière phrase (« Raccrochez maintenant… »). Une nouvelle catégorie détectée pendant cette suite déclenche son script selon la table d'enchaînement. L'agent ne reprend **pas** le parcours de qualification normal.

---

## Règles de détection

La liste complète (68 règles : 34 « seule », 27 « proximité », 7 « combinaison »), avec la règle de correspondance, les exclusions, les priorités, la table d'enchaînement et les cas de test, est dans [urgences.yaml](urgences.yaml) (format machine pour les tests de P1-05). Résumé :

**Gaz :** fuite de gaz (et « fuite de gaze », transcription), odeur de gaz, ça sent / ça sentait / ça pue / ça puait / ça empeste / ça schlingue le gaz, gazinière, robinet, compteur, tuyau ou flexible de gaz qui fuit ou fuyait, risque d'explosion, ça explose, odeur d'œuf pourri ; proximité « gaz, butane, propane, GPL » à 6 mots au plus de « fuit, fuyait, a fui, fuite, s'échappe, siffle » et à 10 mots au plus de « sent, sentait, senti, sentir, pue, puait, empeste, schlingue, odeur » ; combinaisons « détecteur de gaz » + « sonne / sonnait / bipe / bippe / s'est déclenché », et, sur l'ensemble de l'appel, une odeur décrite (« ça sent bizarre ») + « c'est le gaz », « c'est du gaz », « peut-être le gaz ». Explosion à tous les temps et avec tout sujet (« va exploser », « peut exploser », « risque d'exploser », « la bouteille explose » ; sauf les prix, les factures et la consommation).

**CO :** monoxyde (sauf « détecteur de monoxyde » sans alarme), intoxication au CO ou au gaz, « on a tous mal à la tête » ; proximité « tous, toute la famille, tout le monde » + symptôme (sauf « avec tous ces… »), et « mal à la tête » + autre symptôme (nausée, vomissements, vertiges, malaise) ; combinaisons « détecteur de CO » + « sonne / sonnait / bipe / bippe », et symptôme (dont « ne se réveille pas », « je n'arrive pas à le réveiller », « évanoui », « inconscient », « perd connaissance », « somnolent ») + appareil à combustion sur l'ensemble de l'appel. Depuis CORR-5 : « commence à vomir », « perdre connaissance », « respire mal », « a du mal à respirer », « étouffe », « tout mou » ; flamme jaune ou orange d'un appareil (« les flammes de la chaudière sont toutes jaunes »).

**Incendie / fumée :** il y a (il y avait) de la fumée, plein de fumée, ça fume (ça fumait, ça a fumé ; sauf la ventouse), pièce enfumée, il y a (il y avait) le feu, un feu dans, au feu, a pris feu, prenait feu, va prendre feu, en feu, des flammes, **ça brûle** seul (ça brûlait, ça a brûlé, ça va brûler ; sauf « ça brûle les doigts », « ça brûle bien »), ça crame, ça flambe, ça s'enflamme, **flambe** seul (sauf les prix qui flambent), odeur de brûlé, ça sent ou ça sentait le cramé, incendie (sauf « assurance incendie »…), début ou départ de feu, feu de cheminée (sauf « faire un feu de cheminée ») ; proximité « feu » + « pris, prenait, parti, démarré, se propage, commence », « fumée, fume, fumait » + odeur, lieu ou signe (sauf « conduit de fumée », « détecteur de fumée »), « brûle, crame, flambe » + lieu ou objet (hotte, casserole, friteuse, rideaux, matelas, canapé, poubelle) ; combinaison « détecteur de fumée » + « sonne / sonnait / bipe ». Depuis CORR-5 : verbe de feu ou de fumée à l'infinitif après un auxiliaire (« commence à fumer », « s'est mis à brûler », « est en train de cramer », « va flamber », « risque de prendre feu », « peut s'enflammer » ; sauf la cigarette, un combustible brûlé, les prix) ; « ça fait de la fumée », « part en fumée » ; « fume, fait de la fumée, brûle, crame, flambe » + appareil à combustion ou objet inflammable (chaudière, poêle, insert, chauffe-bain, gazinière, casserole, friteuse, matelas, rideaux… ; sauf le panache de la ventouse dehors et la combustion normale) ; « les rideaux ont pris », « le matelas a pris » ; « sentir le brûlé », « a senti le cramé » ; « le feu est en train de prendre », « va se propager ». Une flamme de brûleur décrite par sa couleur ne déclenche plus ce script (voir « Choix assumés par CORR-5 »).

**Électrique :** étincelles (sauf allumage piézo d'une chaudière), arc ou arcs électriques, eau dans le tableau ou dans les prises, tableau mouillé ou inondé, odeur de brûlé au tableau, odeur de plastique, fil, câble ou prise qui a fondu, qui chauffe ou chauffait, qui noircit, prise toute noire ; proximité « fume, fumait, brûlé, fondu, fondre, noirci, grésille, crépite, claque, surchauffe, sent le chaud » + « tableau, prise, disjoncteur, fil, câble, multiprise, spots » (sauf « le disjoncteur a claqué »), « eau, trempé, mouillé, inondé, humide, coule » + élément électrique, fil, câble, rallonge, radiateur électrique ou appareil électrique, à 6 mots au plus (sauf « prise d'eau », « chauffe-eau », « pompe à eau »), et « sous l'eau, dans l'eau, baigne » + appareil électroménager ; combinaison « court-circuit » + signe de danger. Depuis CORR-5 : les verbes à l'infinitif (« fumer, brûler, cramer, fondre ») et « fond », « éclairs », « flash », « a pété », « explose » près d'un élément de l'installation, dont le compteur et le Linky ; « fume, fait de la fumée, brûle, crame, fond, grésille, crépite, sent le chaud, explose » + appareil électrique, électroménager, chauffage électrique, compteur, box, télé, chargeur, batterie… (règle `elec_12`, sauf « a cramé » = en panne et la vapeur d'une bouilloire) ; « chauffe, chauffait, commence à chauffer, surchauffe, brûlant, très chaud » + prise, multiprise, rallonge, fil, câble, tableau, disjoncteur, interrupteur, compteur, chargeur, batterie (règle `elec_13`, sauf « ne chauffe plus », « chauffe-eau », « chauffer la maison ») ; grésillement, crépitement, éclairs ou étincelles dans un mur, un plafond, un luminaire (`elec_14`) ; « ça sent le chaud » seul ; eau qui « commence à couler », « ruisselle », « goutte sur », « dégouline » sur un élément électrique.

**Électrisation :** électrocuté, électrisé et toutes leurs formes, pris le jus, coup de jus, pris le courant, pris une décharge, pris une châtaigne, pris un choc (sauf « en voyant… »), choc électrique, décharge électrique, touché par le courant ; proximité « courant, jus, décharge, châtaigne, 220, 230 » + « pris, prenait, reçu, recevait, ramassé » (sauf « dans le courant de la semaine », « au courant », « jus de… », « 220 euros », « prise de courant »), et « collé, accroché, bloqué » + « prise, fil, câble, courant ». Depuis CORR-5 : « a eu une décharge », « pris une secousse », « s'est fait secouer » ; doigts, main, fourchette, couteau, clé, trombone, épingle ou objet métallique « dans la prise » ou « dans la douille » (sauf « pour qu'il ne mette pas les doigts… ») ; « a touché » ou « attrapé » un fil dénudé, un fil électrique, une prise mouillée ou cassée, ou avec les mains mouillées ; « secoué », « secousse », « ça picote », « fourmillements » près d'une prise, d'un fil, du courant ou d'un geste de toucher ; cri, pleurs, brûlure, chute ou perte de connaissance dans le même tour que « a touché le fil / la prise / l'interrupteur » ; fil mordu, prise léchée.

**Depuis CORR-6 (recette du cycle 3) :** flamme, petite flamme ou arc à 6 mots au plus d'un élément de l'installation, d'un appareil électrique ou de « branché » (`elec_15`, sauf la flamme d'un brûleur qui s'allume ou s'éteint) ; fumée à 4 mots au plus de « vois, voit, aperçois, on dirait, porte, chez moi, chez le voisin, rentre, entre, passe, arrive, dégage, envahit, monte, fenêtre, plafond » (`feu_20`, sauf conduit, détecteur, cigarette, barbecue, cheminée) ; « a mis le feu », « met le feu », « va mettre le feu », « a foutu le feu » (`feu_04`, sauf allumer un foyer et « le feu aux poudres ») ; flammes qui sortent, débordent, atteignent, grandes flammes (`feu_19`) ; « se sent mal », « se sent pas bien », « va pas bien », « mal au cœur », « mal de crâne », « dans les vapes », « patraque », « étourdissements », « dit n'importe quoi » + appareil à combustion (pluriels, gazinière, four à gaz, réchaud, chauffage au gaz ou au bois, voiture ou moteur qui tourne) sur l'appel (`co_04`), « on se sent tous mal » (`co_05`, `co_06`), « intoxiqués » (`co_02`, sauf intoxication alimentaire), chaudière, chauffe-eau ou chauffe-bain qui refoule (`co_09`) ; gazinière, plaque gaz, four à gaz, réchaud, brûleur ou détendeur à 8 mots au plus de « fuit, fuite, percé, fendu, s'échappe, siffle, sent, pue, odeur » (`gaz_14`), « le tuyau de gaz il est percé » (`gaz_10`), graphie « gas » ; « à nu », « dénudé » près d'un fil (`elec_09`), « ventilo » ; « il a pris 220 volts », « foudroyé par la prise », un clou ou une cuillère dans la prise.

**Exclus volontairement** (faux positifs relevés par la recette du cycle 1) : « gaz », « ga », « gaze », « CO », « c'est au », « feu », « le feu », « flamme », « fumée », « court-circuit » seuls, « le détecteur sonne » sans préciser lequel.

---

## Variantes orales et fautes de transcription

La transcription téléphonique à 8 kHz produit des erreurs prévisibles. Le YAML en couvre une partie, **sans jamais réintroduire un mot isolé ambigu** :

- « ça sent le gaz » transcrit « sa sent le gaz » ou « ça sent le gars » (expression complète seulement) ;
- « gaz » écrit « gas » (« ça sent le gas », « fuite de gas » ; sauf « gas-oil ») ;
- « étincelles » transcrit « des tincelles », « étaincelles » ;
- « monoxyde » transcrit « mono oxyde », « mono xyde », « monoxide » ;
- formes orales : « y'a » et « y a » sont identiques après normalisation, « ça pue le gaz », « ça empeste le gaz », « je me suis pris le jus », « une châtaigne », « ça crame », « ça grésille » ;
- temps et formes familières : « ça sentait le gaz », « ça puait le gaz », « ça a senti le gaz », « ça schlingue le gaz », « ça brûlait », « ça a cramé », « ça flambe », « il s'est pris du 220 », « il a ramassé une châtaigne » ;
- ordre libre et mots insérés : les règles de proximité acceptent « ça sent **fort** le gaz », « le **feu a pris** », « le tableau **est trempé** ».

Les transcriptions de « CO » en « c'est au », « sait au » ou « c'eau » ont été **retirées** : elles correspondaient à des phrases ordinaires (« C'est au 12 rue des Lilas »). Le CO est couvert par « monoxyde », les détecteurs et les symptômes. Ces variantes restent estimées : elles seront complétées avec le corpus réel (P0-03, H-04), en ajoutant chaque nouvelle variante avec au moins un cas de test négatif.

---

## Limite connue et critère de P1-05

**Une liste de règles lexicales ne peut pas être exhaustive.** Chaque revue sécurité, en écrivant des formulations sans connaître le lexique, en a trouvé que les règles ne reconnaissaient pas : 21 sur 29 à la première revue, 16 sur 76 à la deuxième ; la recette du cycle 2 a encore trouvé des familles entières non couvertes (infinitif après « commence à », appareil qui fume, électrisation décrite par le geste), que CORR-5 a couvertes par un produit croisé systématique plutôt que phrase par phrase ; la recette du cycle 3 en a trouvé quatre autres (flamme sur un élément électrique, fumée vue sans mot de lieu, « se sentir mal » près d'un appareil à combustion, gazinière qui fuit en mots non collés), couvertes de la même façon par CORR-6. CORR-4 les a toutes ajoutées, et a couvert systématiquement les temps verbaux et les formes familières, mais un appelant trouvera toujours une tournure, un mot régional ou une erreur de transcription qui n'est pas dans la liste. Les cas de test du YAML mesurent que les règles font ce que leurs auteurs ont voulu ; ils ne mesurent pas la couverture réelle.

**Recommandation pour P1-05 (recette du cycle 3) : remplacer l'énumération des formes par une lemmatisation déterministe.** Chaque recette a trouvé une nouvelle famille, et la cause est commune : chaque forme d'un verbe de danger (« fuit », « fuyait », « a une fuite », « se sent mal », « s'est sentie mal », « a mis le feu », « met le feu ») et chaque nom d'appareil (« gazinière », « gazinières », « la plaque gaz ») doit être écrit à la main, croisé avec chaque contexte. En P1-05, la normalisation doit ramener de façon **déterministe** (table de lemmes ou lemmatiseur à règles figé, versionné et testé, sans modèle statistique ni modèle de langage, invariant 2) les verbes de danger à leur infinitif (fuir, sentir, fumer, brûler, cramer, flamber, mettre le feu, se sentir mal…) et les noms d'appareils à une forme canonique (singulier, sans article), puis appliquer les règles du YAML sur ces lemmes. Les formes énumérées dans ce fichier deviennent alors des cas de test de la lemmatisation, et tous les `cas_de_test` restent bloquants. Ce changement modifie la règle de correspondance : il relève de P1-05, avec un ADR.

**Critère bloquant de P1-05 (proposition, à valider par le fondateur).** Le module de détection n'est accepté que sur un **taux de rappel mesuré sur un jeu de formulations écrit sans connaître le lexique** :

| Jeu de formulations | Origine | Objectif de rappel proposé | Faux positifs tolérés |
| --- | --- | --- | --- |
| Formulations des revues sécurité | Les 29 formulations de la première revue et les 76 urgences de la deuxième (rapports `P0-02-revue-securite-urgences*.md`), plus celles de toute revue suivante | **100 %** (bloquant : chaque urgence déclenche un script ; un script sûr d'une autre catégorie est admis s'il suit la règle « électrique ou incendie » ou la table d'enchaînement) | 0 non documenté : chaque faux positif est exclu ou accepté par écrit (`faux_positifs_acceptes`) |
| Corpus d'appels réels | Corpus P0-03 (H-04), transcrit par le fournisseur de transcription retenu, annoté par une personne qui ne connaît pas le lexique | **100 %** visé ; tout manque est un défaut bloquant, corrigé par une règle et un cas de test avant la mise en service | à mesurer ; seuil proposé : 2 % des appels ordinaires au plus |

Le jeu est enrichi à chaque revue et à chaque incident, et n'est jamais montré aux auteurs des règles avant la mesure. Le rappel mesuré figure dans le rapport de P1-05 et dans chaque rapport de recette qui touche à la détection.

**Conduite de repli quand aucune règle ne déclenche.** Si l'appelant exprime une inquiétude ou un danger sans qu'aucune règle d'urgence ne corresponde, l'agent prononce, **une fois par appel**, la phrase fixe :

> **« Si vous pensez qu'il y a un danger, n'attendez pas : appelez les pompiers au dix-huit, ou le cent douze. »**

puis reprend le parcours normal. Le déclenchement est lui aussi déterministe : un terme de la liste `repli_doute` du YAML (« danger », « dangereux », « j'ai peur », « inquiet », « ça m'inquiète », « au secours », « à l'aide », « urgence », « urgent », « grave », « risque ») dans un tour de l'appelant. Le modèle de langage ne décide ni du déclenchement ni du texte (invariants 2 et 3). L'événement est journalisé et signalé dans la fiche de l'artisan. La même phrase est la seule réponse permise quand l'appelant demande si sa situation est dangereuse : l'agent ne donne jamais de diagnostic. Un faux déclenchement coûte une phrase, pas l'interruption de l'appel.

