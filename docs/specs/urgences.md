# Urgences — spécification fonctionnelle V1

Ce document spécifie la détection d'urgence et les scripts fixes, mot pour mot. La détection est **entièrement déterministe** : elle repose sur des expressions et des règles écrites dans [urgences.yaml](urgences.yaml), sans intervention du modèle de langage.

**Invariant produit :** le modèle de langage ne décide jamais seul d'une urgence (CLAUDE.md, invariant 2). L'agent ne donne **jamais** de diagnostic ni de délai d'intervention, y compris pendant et après un script d'urgence.

## Principe de fonctionnement

1. Le module de détection surveille **en continu** les tours de parole de l'appelant pendant toute la durée de l'appel (étape 3 du [parcours d'appel](parcours-appel.md)). Les phrases de l'agent ne sont jamais analysées.
2. Chaque segment de transcription (partiel ou final) est **normalisé** : minuscules, accents retirés, apostrophes, traits d'union et ponctuation remplacés par des espaces.
3. Il est comparé aux règles de [urgences.yaml](urgences.yaml), **en mots entiers** (jamais de sous-chaîne au milieu d'un mot : « gaz » ne correspond pas à « gazinière ») :
   - règle **seule** : une expression suffit (« ça sent le gaz », « il y a de la fumée », « eau dans le tableau ») ;
   - règle **proximité** : un mot de danger et un mot de contexte, dans le même tour, à quelques mots l'un de l'autre et **dans n'importe quel ordre** (« gaz » à 5 mots au plus de « sent », « odeur », « fuit », « s'échappe », « siffle » : « ça sent **fort** le gaz », « le gaz fuit », « ma bouteille de butane fuit ») ;
   - règle **combinaison** : il faut un terme de chaque groupe, dans le même tour de parole (« détecteur de CO » + « sonne ») ou sur l'ensemble de l'appel (symptôme « mal à la tête » + appareil « chaudière ») ;
   - **familles de mots** : un terme qui finit par `*` couvre toutes les formes qui commencent ainsi (« électris\* » : électrisé, électrisée, électriser ; « évanoui\* ») ;
   - **exclusions** : une expression figée annule une occurrence seulement si elle la contient entièrement (« il n'y a pas le feu », « détecteur de monoxyde » dans une demande d'installation, « j'allume le feu dans l'insert », « prise d'eau »). Une autre expression de danger dans la même phrase déclenche quand même.
4. Dès qu'une règle correspond, le script de la catégorie est prononcé **immédiatement**, en interrompant le parcours normal.
5. **Priorité** quand plusieurs catégories sont détectées dans le même tour : gaz, puis incendie / fumée, puis électrisation, puis CO, puis électrique. Raison : le script gaz interdit toute étincelle, alors que les autres scripts font arrêter un appareil ou couper le disjoncteur ; le script électrisation interdit de toucher la victime, alors que le script CO fait sortir « avec toutes les personnes présentes ».
6. **Urgences successives** (revue sécurité, défaut M2) : chaque catégorie détectée pendant l'appel déclenche **son script une fois**, qu'elle arrive dans le même tour qu'une autre ou plus tard, sauf si elle est **couverte** par un script déjà prononcé (table ci-dessous). Une catégorie couverte est journalisée et transmise à l'artisan. Toutes les catégories détectées figurent dans l'alerte.

### Enchaînement des scripts

| Script déjà prononcé ↓ / catégorie détectée ensuite → | Gaz | Incendie / fumée | Électrisation | CO | Électrique |
| --- | --- | --- | --- | --- | --- |
| **Gaz** | — | prononcé | variante **électrisation après gaz** | couverte (arrêter un appareil contredit « aucune étincelle » ; gaz fait déjà sortir et appeler le 18) | couverte (couper le disjoncteur contredit « aucune étincelle ») |
| **Incendie / fumée** | prononcé | — | prononcé | couverte (ouvrir portes et fenêtres contredit « fermez les portes » ; incendie fait déjà sortir ou se protéger et appeler le 18) | couverte (incendie fait déjà sortir ou se protéger ; ne pas approcher le tableau près d'un feu) |
| **Électrisation** | prononcé, puis variante **électrisation après gaz** | prononcé | — | prononcé | couverte (ne pas toucher la personne, couper seulement sans danger) |
| **CO** | prononcé | prononcé | prononcé | — | prononcé |
| **Électrique** | prononcé | prononcé | prononcé | prononcé | — |

Quand plusieurs scripts sont prononcés à la suite **dans le même tour**, la dernière phrase de chacun (« Raccrochez maintenant… ») est omise sauf pour le dernier, et chaque script après le premier commence par « ATTENTION, autre danger. Voici ce que vous devez faire : » au lieu de la phrase d'ouverture. Les cas de test `successions` du YAML couvrent ces enchaînements (CO puis électrisation, incendie puis électrisation, gaz puis électrisation, électrisation puis gaz, gaz puis électrique couverte, électrique puis incendie, incendie puis CO couverte).

### Arbitrage entre faux positifs et faux négatifs

- **Aucun faux négatif n'est toléré** : une vraie urgence doit toujours déclencher son script (taux d'urgences mal orientées = 0 %, voir [criteres-mvp.md](criteres-mvp.md)). C'est pourquoi la correspondance ne repose plus sur des suites de mots exactes et contiguës : la revue sécurité a montré qu'elles rataient 21 formulations orales réalistes sur 29 (défaut B2).
- Un **faux positif** interrompt un appel ordinaire. Il est accepté quand le doute porte sur une vraie situation de danger (« il n'y a pas d'odeur de gaz mais… », « ça ne sent pas vraiment le gaz » déclenchent le script gaz : les négations ne sont pas traitées) ou quand la tournure ressemble à un signalement (« ma chaudière gaz fuit », qui vise souvent une fuite d'eau ; « ça sent l'œuf pourri », qui peut venir d'un chauffe-eau ; « j'ai mal à la tête avec ce bruit de chaudière »). Il est refusé quand il vient d'un mot isolé du vocabulaire courant des métiers : **aucun mot isolé comme « gaz », « CO », « feu », « flamme », « fumée », « court-circuit » ne déclenche seul**, car ce sont aussi les réponses aux questions de [qualification](qualification-par-metier.md) (« chaudière gaz ou fioul ? »). Ces mots ne déclenchent que près d'un second mot qui signale le danger.
- Le fichier YAML contient les **cas de test** (clé `cas_de_test`) : **83 positifs** (dont les 29 formulations de la revue sécurité et 20 formulations orales ajoutées par CORR-3), **35 négatifs** (dont les faux positifs de la recette du cycle 1 et les 3 de la revue sécurité, désormais exclus) et **7 appels en plusieurs tours** (`successions`). Ils deviennent des tests bloquants en P1-05. Vérification le 2026-12-04 avec un détecteur de référence jetable, écrit d'après la règle du YAML : 83/83 positifs, 35/35 négatifs, 7/7 successions.
- **Limite connue** : ces cas restent écrits par les auteurs des règles. La couverture réelle doit être mesurée sur un jeu de formulations écrit sans connaître le lexique (corpus P0-03), qui deviendra le critère bloquant de P1-05 (suite proposée).

## Catégories d'urgence et sources officielles

Sources consultées le **2026-12-04** (pages lues depuis l'environnement cloud).

| Catégorie | Situations couvertes | Numéros | Source des consignes |
| --- | --- | --- | --- |
| **Gaz** | fuite ou odeur de gaz (gaz de ville, bouteille ou citerne de butane ou de propane), détecteur de gaz qui sonne | **18, 112** ; GRDF **0 800 47 33 33** pour le gaz de ville ; **114** | [Carnet de santé habitat, fiche 13 « Installation intérieure gaz »](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_13_-_Pages_de_carnet_de_sante_2015_web.pdf) (2015, renvoi vers developpement-durable.gouv.fr) : « fermez le robinet de gaz, ouvrez les fenêtres pour aérer, ne provoquez ni flammes ni étincelles, sortez et appelez un numéro d'urgence » (18 ou 112). [GRDF, brochure de prévention pour les particuliers](https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf) (non datée) : « Éloignez-vous le plus rapidement possible du lieu de l'incident. Téléphonez à distance pour éviter toute étincelle » ; 0 800 47 33 33, réseau de gaz naturel. [service-public.gouv.fr F33954](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954) : le 18 vaut pour « une explosion ou dégagement de gaz ». La page [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz) (consultée le 2026-12-03) était inaccessible depuis l'environnement cloud le 2026-12-04 : à revérifier au poste (H-08) |
| **CO** (monoxyde de carbone) | détecteur de CO qui sonne, symptômes (maux de tête, nausées, malaise, personne qui ne se réveille pas) avec un appareil à combustion, plusieurs personnes malades, intoxication | **15, 18, 112** ; **114** | [Santé publique France, communiqué du 23/11/2026](https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies) : aérer immédiatement, arrêter les appareils à combustion si possible, évacuer sans attendre, appeler le 15, le 18 ou le 112 (114 pour les personnes malentendantes). Même ordre sur [info.gouv.fr, « Intoxication au monoxyde de carbone : les gestes qui sauvent »](https://www.info.gouv.fr/actualite/intoxication-au-monoxyde-de-carbone-les-gestes-qui-sauvent) (03/11/2021) |
| **Incendie / fumée** | fumée, flammes, odeur de brûlé, feu qui a pris, début de feu, feu de cheminée, détecteur de fumée qui sonne, fumée dans l'escalier | **18, 112** ; **114** | [FNSPF, fiche « Incendie domestique »](https://www.pompiers.fr/sites/default/files/publications/file/sqv_incendiedom.pdf) (09/2017) : feu chez vous, « fermez la porte de la pièce en feu et celle de votre appartement », « sortez par l'issue la plus proche » ; feu ailleurs, « restez chez vous », fermez la porte, « mouillez-la et calfeutrez-la avec un linge humide », « manifestez-vous à la fenêtre », « ne cherchez surtout pas à évacuer à tout prix » ; « appelez les secours dès que possible en composant le 18 ou le 112 ». [Ministère du Logement (DGALN), dépliant « Détecteur de fumée »](https://www.centre-val-de-loire.developpement-durable.gouv.fr/IMG/pdf/DGALN_Depliant_detecteur_de_fumee_mars_2013_cle08fae1.pdf) (03/2013) : feu en dessous ou sur le palier, « restez chez vous, les fumées dues à l'incendie risquent d'envahir les couloirs et les escaliers » ; feu au-dessus, sortez. [Dépliant interministériel « Incendie »](https://www.indre-et-loire.gouv.fr/contenu/telechargement/2269/10860/file/incendie.pdf) (Logement, Intérieur et autres ministères, 22/07/2008) : linges mouillés en bas des portes, aller à la fenêtre, « baissez-vous vers le sol », « ne prenez jamais l'ascenseur ». Confirmé par la [Ville de Paris, « Prévention des incendies »](https://www.paris.fr/pages/prevention-des-incendies-2530) (30/05/2022) |
| **Électrique** | étincelles, arc, eau dans le tableau, les prises ou les spots, tableau trempé, tableau ou prise qui fume, grésille ou crépite, fil ou prise qui fond ou chauffe, odeur de plastique, court-circuit avec fumée ou odeur | **18, 112** (15 si une personne est touchée) ; **114** | [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) (mise à jour 20/05/2022) : feu d'origine électrique, alerter et couper l'alimentation ; « attention à l'eau de ruissellement qui peut être conductrice ». [Santé.fr, « Inondations : quels sont les bons réflexes ? »](https://sante.fr/inondations-quels-sont-les-bons-reflexes) (23/07/2025) : « couper les réseaux d'électricité, de gaz et chauffage, sans se mettre en danger ». [Carnet de santé habitat, fiche 12 « Installation électrique »](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_12_-_Pages_de_carnet_de_sante_2015_web.pdf) (2015) : pas d'appareil électrique « les mains mouillées ou les pieds dans l'eau ». [Ministère de l'Écologie et du Logement, « Inondations : guide de remise en état des bâtiments »](https://www.nouvelle-aquitaine.developpement-durable.gouv.fr/IMG/pdf/guide_de_remise_en_etat.pdf) (03/2010) : « Ne tentez pas de remettre le courant avant que votre installation ait été vérifiée ». [Enedis, « Dépannage et urgences »](https://www.enedis.fr/aide-contact/depannage-et-urgences) (11/02/2026) ne traite que du réseau public : citée comme analogie seulement |
| **Électrisation** | une personne a été touchée par le courant (« pris le jus », « pris une châtaigne », « s'est fait électriser », « reçu du courant », « resté collé à la prise ») | **15, 18, 112** ; **114** | [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) : couper le courant « sans toucher le corps de la victime », alerter le 15, le 18 ou le 112, rester avec la victime |

**Numéros d'urgence** : [service-public.gouv.fr, fiche F33954 « Quels sont les numéros en cas d'urgence (Samu, pompiers...) et les numéros d'écoute ? »](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954), vérifiée le 25/08/2026, consultée le 2026-12-04 : **15** urgence médicale (Samu), **17** police secours, **18** pompiers (« incendie », « accident domestique », « explosion ou dégagement de gaz »), **112** numéro d'urgence européen, **114** pour les personnes sourdes, malentendantes, sourdaveugles ou aphasiques (SMS, application, site).

**Le 114 dans tous les scripts** (revue sécurité, m2) : la fiche F33954 le donne pour toutes les urgences. Une phrase courte (« Personne sourde ou malentendante : le cent quatorze, par SMS. ») le cite dans chaque script, juste avant « Je préviens l'artisan » : l'appelant entend l'agent, mais une personne de son entourage peut en avoir besoin.

---

## Scripts d'urgence — mot pour mot

> *Ces scripts sont à valider par un juriste (H-08) et à faire relire par un professionnel de la sécurité (SDIS ou GRDF) avant tout test avec du public. Ils ont été corrigés après la revue sécurité indépendante du 2026-12-04 ([rapport](../rapports/P0-02-revue-securite-urgences.md)).*

Chaque script est prononcé par l'agent vocal **mot pour mot**, sans variation, dès la détection : l'agent interrompt ce qu'il est en train de dire. Les numéros sont écrits en toutes lettres pour la synthèse vocale. Chaque script commence par la phrase d'ouverture « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement : » (ou « ATTENTION, autre danger. Voici ce que vous devez faire : » quand il suit un autre script dans le même tour).

**Ordre des consignes.** La première consigne ne doit jamais mettre l'appelant en danger dans aucune des situations que couvre la catégorie : elle éloigne du danger, interdit un geste dangereux, ou distingue d'abord les situations dont les consignes s'opposent (incendie : sortir ou rester enfermé). Une consigne de manipulation (fermer un robinet, arrêter un appareil, couper le disjoncteur) n'arrive qu'après, et toujours avec sa condition de sécurité. Chaque script se termine par « Raccrochez maintenant… » suivi de ce que l'appelant doit faire : rester en ligne retarde la sortie ou l'appel aux secours (GRDF : téléphoner à distance).

### Script gaz

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez du logement tout de suite, avec toutes les personnes présentes. Ne touchez à aucun interrupteur ni appareil électrique : n'allumez pas et n'éteignez pas la lumière. Ne faites aucune flamme.**
>
> **Deuxièmement : en sortant, seulement si c'est sur votre passage, fermez le robinet de gaz ou le bouton de la cuisinière, et ouvrez une fenêtre.**
>
> **Troisièmement : une fois dehors, loin du logement, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Pour le gaz de ville, appelez aussi Urgence Sécurité Gaz : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* sortir d'abord, sans aucune étincelle (GRDF : s'éloigner au plus vite, téléphoner à distance ; fiche 13 : ni flamme ni étincelle). L'interdit vise les interrupteurs et appareils **électriques** : fermer le bouton mécanique d'une cuisinière restée ouverte ne produit pas d'étincelle et reste permis (défaut M1 c). Fermer le robinet et aérer (fiche 13) ne sont demandés qu'en sortant et seulement sur le passage, pour ne pas retarder la sortie (défaut m1). Le **dix-huit est donné à tous** (service-public : « dégagement de gaz ») : il couvre le gaz en bouteille ou en citerne, que le numéro GRDF, limité au réseau de gaz naturel, ne couvre pas, ainsi qu'un feu ou une personne qui se sent mal (défaut M1 a, b).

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
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* c'est l'ordre de Santé publique France et du Gouvernement (aérer, arrêter les appareils si possible, évacuer, appeler 15, 18 ou 112 ; 114). Si une odeur de gaz est aussi signalée, la priorité fait prononcer le script gaz, et le CO est couvert. Si une personne a été électrisée, le script électrisation passe avant (ne pas la toucher).

### Script incendie / fumée

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Si le feu ou la fumée est chez vous, ou si l'escalier est sans fumée : sortez tout de suite avec toutes les personnes présentes. Fermez la porte de la pièce en feu et la porte d'entrée. Ne prenez pas l'ascenseur. Une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Si la fumée est dans l'escalier ou sur le palier : ne sortez pas. Fermez votre porte, mouillez-la, et mettez des linges mouillés en bas. Allez à la fenêtre pour qu'on vous voie, et appelez tout de suite le dix-huit ou le cent douze.**
>
> **S'il y a de la fumée dans la pièce où vous êtes, baissez-vous près du sol.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan de votre appel. Une fois sorti, ne retournez pas à l'intérieur.**
>
> **Raccrochez maintenant et appelez le dix-huit. »**

*Pourquoi cet ordre :* les sapeurs-pompiers (FNSPF) et le ministère du Logement distinguent deux cas aux consignes opposées (défaut B1). Feu ou fumée chez soi, ou feu au-dessus avec un escalier libre : sortir, fermer les portes pour retarder la propagation, jamais l'ascenseur. Fumée dans l'escalier ou sur le palier : **rester chez soi**, porte fermée, mouillée et calfeutrée, se montrer à la fenêtre ; la fumée est la première cause de décès dans les incendies d'habitation et « il ne faut surtout pas chercher à évacuer à tout prix ». Les deux branches sont données dès le début, sans question à l'appelant, pour ne pas retarder la mise en sécurité. L'appel au dix-huit ne dépend plus de la sortie : l'appelant enfermé appelle **tout de suite**, et la dernière phrase lui dit d'appeler le dix-huit, pas de sortir.

### Script électrique (installation dangereuse)

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez à rien. N'approchez pas du tableau électrique, des fils ni de l'appareil en cause.**
>
> **Deuxièmement : s'il y a de l'eau, de la fumée, des flammes ou une odeur de brûlé, sortez du logement tout de suite et, une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Troisièmement : s'il n'y a ni eau ni fumée, et si le disjoncteur général est loin du danger, vous pouvez le couper, les mains sèches. Dans le doute, n'y touchez pas.**
>
> **Si quelqu'un a été touché par le courant, ne le touchez pas et appelez le quinze, le dix-huit ou le cent douze.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan de votre appel. Ne remettez pas le courant avant qu'un électricien ait vérifié l'installation.**
>
> **Raccrochez maintenant. S'il y a de l'eau ou de la fumée, sortez. »**

*Pourquoi cet ordre :* ne rien toucher d'abord. Le cas eau ou fumée passe avant toute manipulation : l'eau qui ruisselle peut être conductrice (INRS), l'appelant sort sans approcher le tableau. Couper le disjoncteur n'est proposé qu'ensuite, hors eau ou fumée, loin du danger, les mains sèches (Santé.fr : « sans se mettre en danger » ; fiche 12 : jamais les mains mouillées), en deux phrases courtes (défaut m3). « Ne remettez pas le courant » reprend le guide de remise en état du ministère : ce n'est ni un diagnostic ni un délai. La question finale « Est-ce que vous êtes en sécurité ? », qui gardait en ligne un appelant à qui l'on venait de dire de sortir, est remplacée par « Raccrochez maintenant » (défaut M3).

### Script électrisation (personne touchée par le courant)

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez pas la personne tant qu'elle peut encore être en contact avec le courant.**
>
> **Deuxièmement : seulement si vous pouvez le faire sans danger, sans toucher la personne et sans eau autour de vous, coupez le courant au disjoncteur général.**
>
> **Troisièmement : appelez tout de suite le quinze, le dix-huit ou le cent douze.**
>
> **Restez près de la personne jusqu'à l'arrivée des secours.**
>
> **Personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan de votre appel. Raccrochez maintenant et appelez le quinze. »**

*Pourquoi cet ordre :* l'INRS place la coupure du courant « sans toucher le corps de la victime » avant l'alerte, puis demande de rester avec la victime. La coupure reste conditionnelle : si elle n'est pas possible sans danger, l'appelant passe directement à l'appel des secours.

### Variante « électrisation après gaz »

Prononcée seulement quand une électrisation est signalée dans un appel où le script gaz a été (ou vient d'être) prononcé : la coupure au disjoncteur du script électrisation contredirait « aucune étincelle ».

> **« ATTENTION, autre danger. Voici ce que vous devez faire :**
>
> **Ne touchez pas la personne. Ne touchez pas au disjoncteur ni à aucun interrupteur, à cause du gaz.**
>
> **Sortez et, une fois dehors, appelez tout de suite le dix-huit ou le cent douze : dites qu'il y a une odeur de gaz et une personne touchée par le courant.**
>
> **Raccrochez maintenant et sortez. »**

*Limite à soumettre (H-08, SDIS) :* l'INRS demande de rester avec la victime ; en présence de gaz, la variante fait sortir l'appelant et appeler de dehors, sans toucher la victime. C'est un arbitrage entre deux consignes officielles, à faire valider par un professionnel de la sécurité.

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

La liste complète (47 règles : 32 « seule », 10 « proximité », 5 « combinaison »), avec la règle de correspondance, les exclusions, les priorités, la table d'enchaînement et les cas de test, est dans [urgences.yaml](urgences.yaml) (format machine pour les tests de P1-05). Résumé :

**Gaz :** fuite de gaz, odeur de gaz, ça sent / ça pue le gaz, gazinière, robinet, compteur, tuyau ou flexible de gaz qui fuit, risque d'explosion, odeur d'œuf pourri ; proximité « gaz, butane, propane, GPL » à 5 mots au plus de « sent, sens, pue, empeste, odeur, fuit, fuite, s'échappe, siffle » ; combinaison « détecteur de gaz » + « sonne / bipe / s'est déclenché ».

**CO :** monoxyde (sauf « détecteur de monoxyde » sans alarme), intoxication au CO ou au gaz, « on a tous mal à la tête » ; proximité « tous, toute la famille, tout le monde » + symptôme, et « mal à la tête » + autre symptôme (nausée, vomissements, vertiges, malaise) ; combinaisons « détecteur de CO » + « sonne », et symptôme (dont « ne se réveille pas », « évanoui », « inconscient », « somnolent ») + appareil à combustion sur l'ensemble de l'appel.

**Incendie / fumée :** il y a de la fumée, plein de fumée, ça fume (sauf la ventouse), pièce enfumée, il y a le feu, un feu dans, au feu, a pris feu, en feu, des flammes, ça brûle, odeur de brûlé, ça sent le cramé, incendie (sauf « assurance incendie »…), début ou départ de feu, feu de cheminée (sauf « faire un feu de cheminée ») ; proximité « feu » + « pris, parti, démarré, se propage », « fumée, fume » + odeur, lieu ou signe (sauf « conduit de fumée », « détecteur de fumée »), « brûle, crame » + lieu ; combinaison « détecteur de fumée » + « sonne ».

**Électrique :** étincelles (sauf allumage piézo d'une chaudière), arc électrique, eau dans le tableau ou dans les prises, tableau mouillé ou inondé, odeur de brûlé au tableau, odeur de plastique, fil, câble ou prise qui a fondu, qui chauffe ou qui noircit ; proximité « fume, brûlé, fondu, noirci, grésille, crépite, claque » + « tableau, prise, disjoncteur, fil, câble, multiprise, spots » (sauf « le disjoncteur a claqué »), et « eau, trempé, mouillé, inondé, humide » + élément électrique (sauf « prise d'eau », « chauffe-eau ») ; combinaison « court-circuit » + signe de danger.

**Électrisation :** électrocuté, électrisé et toutes leurs formes, pris le jus, coup de jus, pris le courant, pris une décharge, pris une châtaigne, pris un choc (sauf « en voyant… »), choc électrique, décharge électrique, touché par le courant ; proximité « courant, jus, décharge, châtaigne » + « pris, reçu » (sauf « dans le courant de la semaine », « au courant », « jus de… »), et « collé, accroché, bloqué » + « prise, fil, câble, courant ».

**Exclus volontairement** (faux positifs relevés par la recette du cycle 1) : « gaz », « ga », « gaze », « CO », « c'est au », « feu », « le feu », « flamme », « fumée », « court-circuit » seuls, « le détecteur sonne » sans préciser lequel.

---

## Variantes orales et fautes de transcription

La transcription téléphonique à 8 kHz produit des erreurs prévisibles. Le YAML en couvre une partie, **sans jamais réintroduire un mot isolé ambigu** :

- « ça sent le gaz » transcrit « sa sent le gaz » ou « ça sent le gars » (expression complète seulement) ;
- « étincelles » transcrit « des tincelles », « étaincelles » ;
- « monoxyde » transcrit « mono oxyde », « mono xyde », « monoxide » ;
- formes orales : « y'a » et « y a » sont identiques après normalisation, « ça pue le gaz », « ça empeste le gaz », « je me suis pris le jus », « une châtaigne », « ça crame », « ça grésille » ;
- ordre libre et mots insérés : les règles de proximité acceptent « ça sent **fort** le gaz », « le **feu a pris** », « le tableau **est trempé** ».

Les transcriptions de « CO » en « c'est au », « sait au » ou « c'eau » ont été **retirées** : elles correspondaient à des phrases ordinaires (« C'est au 12 rue des Lilas »). Le CO est couvert par « monoxyde », les détecteurs et les symptômes. Ces variantes restent estimées : elles seront complétées avec le corpus réel (P0-03, H-04), en ajoutant chaque nouvelle variante avec au moins un cas de test négatif.
