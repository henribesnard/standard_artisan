# Urgences — spécification fonctionnelle V1

Ce document spécifie la détection d'urgence et les scripts fixes, mot pour mot. La détection est **entièrement déterministe** : elle repose sur des expressions et des règles écrites dans [urgences.yaml](urgences.yaml), sans intervention du modèle de langage.

**Invariant produit :** le modèle de langage ne décide jamais seul d'une urgence (CLAUDE.md, invariant 2). L'agent ne donne **jamais** de diagnostic ni de délai d'intervention, y compris pendant et après un script d'urgence.

## Principe de fonctionnement

1. Le module de détection surveille **en continu** les tours de parole de l'appelant pendant toute la durée de l'appel (étape 3 du [parcours d'appel](parcours-appel.md)). Les phrases de l'agent ne sont jamais analysées.
2. Chaque segment de transcription (partiel ou final) est **normalisé** : minuscules, accents retirés, apostrophes, traits d'union et ponctuation remplacés par des espaces.
3. Il est comparé aux règles de [urgences.yaml](urgences.yaml), **en mots entiers** (jamais de sous-chaîne dans un mot : « gaz » ne correspond pas à « gazinière ») :
   - règle **seule** : une expression suffit (« ça sent le gaz », « il y a de la fumée », « eau dans le tableau ») ;
   - règle **combinaison** : il faut un terme de chaque groupe, dans le même tour de parole (« détecteur de CO » + « sonne ») ou sur l'ensemble de l'appel (symptôme « mal à la tête » + appareil « chaudière ») ;
   - **exclusions** : une expression figée annule une occurrence seulement si elle la contient entièrement (« il n'y a pas le feu », « détecteur de monoxyde » dans une demande d'installation). Une autre expression de danger dans la même phrase déclenche quand même.
4. Dès qu'une règle correspond, le script de la catégorie est prononcé **immédiatement**, en interrompant le parcours normal.
5. Si plusieurs catégories sont détectées, la **priorité** est : gaz, puis incendie / fumée, puis CO, puis électrisation, puis électrique. Toutes les catégories sont journalisées et transmises à l'artisan. Raison : le script gaz interdit toute étincelle, alors que les scripts CO et électrique peuvent demander d'arrêter un appareil ou de couper le disjoncteur.

### Arbitrage entre faux positifs et faux négatifs

- **Aucun faux négatif n'est toléré** : une vraie urgence doit toujours déclencher son script (taux d'urgences mal orientées = 0 %, voir [criteres-mvp.md](criteres-mvp.md)).
- Un **faux positif** interrompt un appel ordinaire. Il est accepté quand le doute porte sur une vraie situation de danger (« il n'y a pas d'odeur de gaz mais… » déclenche le script gaz : les négations ne sont pas traitées de façon générale). Il est refusé quand il vient du vocabulaire courant des métiers : **aucun mot isolé comme « gaz », « CO », « feu », « flamme », « fumée », « court-circuit » ne déclenche seul**, car ce sont aussi les réponses aux questions de [qualification](qualification-par-metier.md) (« chaudière gaz ou fioul ? »).
- Le fichier YAML contient une liste de **cas de test** (32 positifs, 23 négatifs, clé `cas_de_test`), dont les cinq faux positifs relevés par la recette du cycle 1. Ils deviennent des tests bloquants en P1-05.

## Catégories d'urgence et sources officielles

Sources consultées le **2026-12-04**.

| Catégorie | Situations couvertes | Numéros | Source des consignes |
| --- | --- | --- | --- |
| **Gaz** | fuite ou odeur de gaz, détecteur de gaz qui sonne | GRDF **0 800 47 33 33**, puis 15, 18, 112 | [GRDF, brochure de prévention pour les particuliers](https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf) : « Éloignez-vous le plus rapidement possible du lieu de l'incident. Téléphonez à distance pour éviter toute étincelle ». Numéro aussi sur [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz) (consulté le 2026-12-03 ; inaccessible depuis l'environnement cloud le 2026-12-04) |
| **CO** (monoxyde de carbone) | détecteur de CO qui sonne, symptômes (maux de tête, nausées, malaise) avec un appareil à combustion, intoxication | **15, 18, 112** ; **114** pour les personnes sourdes ou malentendantes | [Santé publique France, communiqué du 23/11/2026](https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies) : aérer immédiatement, arrêter les appareils à combustion si possible, évacuer sans attendre, appeler le 15, le 18 ou le 112 (114 pour les personnes malentendantes). Même ordre sur [info.gouv.fr, « Intoxication au monoxyde de carbone : les gestes qui sauvent »](https://www.info.gouv.fr/actualite/intoxication-au-monoxyde-de-carbone-les-gestes-qui-sauvent) (03/11/2021) |
| **Incendie / fumée** | fumée, flammes, odeur de brûlé, début de feu, feu de cheminée, détecteur de fumée qui sonne | **18, 112** | Numéros : service-public.gouv.fr (ci-dessous) |
| **Électrique** | étincelles, arc, eau dans le tableau ou les prises, fil ou prise qui fond ou chauffe, court-circuit avec fumée ou odeur | **18, 112** (15 si une personne est touchée) | [Enedis, « Dépannage et urgences »](https://www.enedis.fr/aide-contact/depannage-et-urgences) (mise à jour 11/02/2026) : « Ne touchez à rien » ; [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) (mise à jour 20/05/2022) |
| **Électrisation** | une personne a été touchée par le courant (« pris le jus », électrocuté, décharge) | **15, 18, 112** | [INRS, « Accidents d'origine électrique »](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html) : couper le courant « sans toucher le corps de la victime », alerter le 15, le 18 ou le 112, rester avec la victime |

**Numéros d'urgence** : [service-public.gouv.fr, fiche F33954 « Quels sont les numéros en cas d'urgence (Samu, pompiers...) et les numéros d'écoute ? »](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954), mise à jour le 25/08/2026, consultée le 2026-12-04 : **15** urgence médicale (Samu), **17** police secours, **18** situation de péril ou accident (pompiers), **112** numéro d'urgence européen (urgence médicale, infraction, péril), **114** pour les personnes sourdes, malentendantes, sourdaveugles ou aphasiques (SMS, application, site).

---

## Scripts d'urgence — mot pour mot

> *Ces scripts sont à valider par un juriste (H-08) et à faire relire par une vérification de sécurité indépendante avant tout test avec du public.*

Chaque script est prononcé par l'agent vocal **mot pour mot**, sans variation, dès la détection : l'agent interrompt ce qu'il est en train de dire. Les numéros sont écrits en toutes lettres pour la synthèse vocale.

**Ordre des consignes.** La première consigne ne doit jamais mettre l'appelant en danger dans aucune des situations que couvre la catégorie : elle éloigne du danger ou interdit un geste dangereux. Une consigne de manipulation (arrêter un appareil, couper le disjoncteur) n'arrive qu'après, et toujours avec sa condition de sécurité. Les scripts qui demandent de sortir se terminent par « Raccrochez » : GRDF demande de téléphoner à distance, et rester en ligne retarde la sortie.

### Script gaz

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez du logement tout de suite, avec toutes les personnes présentes. Ne touchez aucun interrupteur électrique, n'allumez rien, n'éteignez rien, ne faites aucune flamme.**
>
> **Deuxièmement : une fois dehors, loin du logement, appelez le numéro Urgence Sécurité Gaz de GRDF : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois. L'appel est gratuit, vingt-quatre heures sur vingt-quatre.**
>
> **Si quelqu'un se sent mal, ou si vous ne pouvez pas joindre ce numéro, appelez le quinze, le dix-huit ou le cent douze.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* sortir d'abord, sans aucune étincelle (GRDF : s'éloigner au plus vite, téléphoner à distance). L'agent ne demande ni d'ouvrir les fenêtres ni de fermer le robinet, gestes qui retardent la sortie.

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
> **Quatrièmement : une fois dehors, appelez les secours : le quinze, le dix-huit ou le cent douze. Pour une personne sourde ou malentendante : le cent quatorze, par SMS.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Raccrochez maintenant et sortez. »**

*Pourquoi cet ordre :* c'est l'ordre de Santé publique France et du Gouvernement (aérer, arrêter les appareils si possible, évacuer, appeler 15, 18 ou 112). Si une odeur de gaz est aussi signalée, la priorité fait prononcer le script gaz, qui interdit d'éteindre les appareils.

### Script incendie / fumée

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez du logement tout de suite. Fermez les portes derrière vous sans les verrouiller.**
>
> **Deuxièmement : une fois dehors, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement.**
>
> **Raccrochez maintenant et sortez. »**

### Script électrique (installation dangereuse)

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez à rien. N'approchez pas du tableau électrique, des fils ni de l'appareil en cause.**
>
> **Deuxièmement : s'il y a de l'eau, de la fumée, des flammes ou une odeur de brûlé, sortez du logement tout de suite et, une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Troisièmement : seulement s'il n'y a ni eau ni fumée, et si vous pouvez atteindre le disjoncteur général sans passer près du danger, coupez-le, avec les mains sèches. Sinon, n'y touchez pas.**
>
> **Si quelqu'un a été touché par le courant, ne le touchez pas et appelez le quinze, le dix-huit ou le cent douze.**
>
> **Je préviens l'artisan de votre appel.**
>
> **Est-ce que vous êtes en sécurité ? »**

*Pourquoi cet ordre :* « ne touchez à rien » d'abord (Enedis). Le cas eau ou fumée (tableau mouillé, `elec_03`) passe avant toute manipulation : l'appelant sort sans approcher le tableau. Couper le disjoncteur n'est proposé qu'en dernier, hors présence d'eau ou de fumée et sans passer près du danger.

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
> **Je préviens l'artisan de votre appel. Raccrochez maintenant et appelez le quinze. »**

*Pourquoi cet ordre :* l'INRS place la coupure du courant « sans toucher le corps de la victime » avant l'alerte, puis demande de rester avec la victime. La coupure reste conditionnelle : si elle n'est pas possible sans danger, l'appelant passe directement à l'appel des secours.

---

## Après le script

1. **Alerte à l'artisan** : un SMS et une notification sont envoyés immédiatement à l'artisan :
   - « URGENCE — [catégorie] détectée lors d'un appel » (toutes les catégories détectées)
   - Numéro de l'appelant (si disponible)
   - Horodatage
   - Transcription du segment déclencheur

2. **Journalisation** : l'événement est enregistré avec :
   - Identifiant de l'appel
   - Horodatage de la détection
   - Identifiant de la règle (`id` du YAML) et expression qui a déclenché
   - Catégories détectées et catégorie du script prononcé
   - Transcription complète du segment
   - Confirmation que le script a été prononcé en entier

3. **Suite de l'appel** : si l'appelant reste en ligne après le script, l'agent ne répond qu'en **répétant les phrases du script** (jamais de conseil supplémentaire, de diagnostic ni de délai d'intervention), en commençant par la première consigne, puis répète la dernière phrase (« Raccrochez maintenant… » ou « Est-ce que vous êtes en sécurité ? »). L'agent ne reprend **pas** le parcours de qualification normal.

---

## Règles de détection

La liste complète, avec la règle de correspondance, les exclusions, les priorités et les cas de test, est dans [urgences.yaml](urgences.yaml) (format machine pour les tests de P1-05). Résumé :

**Gaz :** fuite de gaz, odeur de gaz, ça sent le gaz / ça pue le gaz / je sens le gaz, gazinière ou plaque qui fuit, robinet / compteur / tuyau / flexible de gaz qui fuit, tuyau de gaz percé ou arraché, risque d'explosion ; combinaison « détecteur de gaz » + « sonne / bipe / s'est déclenché ».

**CO :** monoxyde (sauf « détecteur de monoxyde » sans alarme), intoxication au CO ou au gaz, « on a tous mal à la tête » ; combinaisons « détecteur de CO » + « sonne », et symptôme (maux de tête, nausées, vertiges, malaise) + appareil à combustion (chaudière, chauffe-eau, poêle, insert, groupe électrogène…) sur l'ensemble de l'appel.

**Incendie / fumée :** il y a de la fumée, plein de fumée, ça fume, pièce enfumée, il y a le feu, au feu, a pris feu, en feu, en flammes, des flammes qui sortent, ça brûle chez moi, odeur de brûlé, ça sent le cramé, incendie (sauf « assurance incendie », « alarme incendie »…), début ou départ de feu, feu de cheminée (sauf « faire un feu de cheminée ») ; combinaison « détecteur de fumée » + « sonne ».

**Électrique :** étincelles (sauf allumage piézo d'une chaudière), arc électrique, eau dans le tableau ou dans les prises, tableau mouillé ou inondé, odeur de brûlé au tableau, fil / câble / prise qui a fondu, qui chauffe ou qui noircit ; combinaison « court-circuit » + signe de danger (fumée, brûlé, étincelles, fondu, chaud, noirci).

**Électrisation :** électrocution, électrocuté, électrisé, pris le jus, pris un coup de jus, pris le courant, pris une décharge, choc électrique, décharge électrique, touché par le courant.

**Exclus volontairement** (faux positifs relevés par la recette du cycle 1) : « gaz », « ga », « gaze », « CO », « c'est au », « feu », « le feu », « flamme », « fumée », « court-circuit » seul, « le détecteur sonne » sans préciser lequel.

---

## Variantes orales et fautes de transcription

La transcription téléphonique à 8 kHz produit des erreurs prévisibles. Le YAML en couvre une partie, **sans jamais réintroduire un mot isolé ambigu** :

- « ça sent le gaz » transcrit « sa sent le gaz » ou « ça sent le gars » (expression complète seulement) ;
- « étincelles » transcrit « des tincelles », « étaincelles » ;
- « monoxyde » transcrit « mono oxyde », « mono xyde », « monoxide » ;
- formes orales : « y'a » et « y a » sont identiques après normalisation, « ça pue le gaz », « je me suis pris le jus », « ça crame ».

Les transcriptions de « CO » en « c'est au », « sait au » ou « c'eau » ont été **retirées** : elles correspondaient à des phrases ordinaires (« C'est au 12 rue des Lilas »). Le CO est couvert par « monoxyde », les détecteurs et les symptômes. Ces variantes restent estimées : elles seront complétées avec le corpus réel (P0-03, H-04), en ajoutant chaque nouvelle variante avec au moins un cas de test négatif.
