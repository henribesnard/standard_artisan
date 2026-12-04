# Scénarios du corpus d'appels de test

Ce document donne les **50 scénarios** à enregistrer pour le corpus de la phase 0 (tâche `H-04`). Le corpus sert à comparer les fournisseurs de transcription (sessions `P0-04` et `P0-05`), à mesurer le taux d'erreur sur les adresses avant et après la Base Adresse Nationale (BAN), et, plus tard, à mesurer le rappel de la détection d'urgence sur des formulations que les auteurs des règles n'ont pas écrites ([urgences.md](../specs/urgences.md), « Limite connue et critère de P1-05 »).

Documents liés : [procédure d'enregistrement](procedure-enregistrement.md) · [guide d'annotation](guide-annotation.md) · [consentement](consentement.md) · [modèle de manifeste](../../bench/corpus_template/).

## Comment utiliser un scénario

1. **Le texte guide n'est pas un texte à lire.** Il décrit la situation et ce que l'appelant doit dire. La personne enregistrée le lit, le pose, puis parle avec ses propres mots, ses hésitations et ses reprises. Un texte lu donne une diction trop propre et fausse la mesure.
2. **La personne qui répond joue l'agent** (en général le fondateur, voir la procédure, mode « dialogue »). Elle suit le [parcours d'appel](../specs/parcours-appel.md) et les questions de [qualification](../specs/qualification-par-metier.md) : annonce, motif, adresse, nom, numéro, créneau. Elle ne donne ni prix, ni délai, ni diagnostic, et n'ajoute pas d'informations que l'appelant n'a pas données.
3. **Le profil d'appelant est une cible, pas une obligation.** On enregistre avec les voix disponibles. Le manifeste note le profil réel (accent, tranche d'âge, débit), pas celui du scénario. Un même scénario peut être enregistré par plusieurs voix (identifiants d'appel différents).
4. **Conditions sonores** : le code `conditions` dit où et comment appeler (voiture, haut-parleur, chantier…). Les codes sont définis dans le [guide d'annotation](guide-annotation.md#7-vocabulaire-des-conditions). Le bruit de fond peut venir d'une vraie situation ou d'une bande-son diffusée par une enceinte (bruit de chantier, télévision, alarme), jamais d'une personne qui n'a pas signé le consentement.
5. **Adresse** : l'appelant donne l'adresse comme il le ferait pour son domicile, avec ses mots (« au Plessis », « l'île de Batz »). La colonne « Libellé BAN attendu » est la vérité terrain de l'adresse.

## Règles de sécurité et de données personnelles

- **Urgences simulées** : on ne compose **jamais** le 15, le 17, le 18, le 112 ni le numéro de GRDF pendant les enregistrements. Les scénarios d'urgence décrivent une situation : la personne enregistrée la raconte **avec ses mots**, sans consulter `urgences.yaml` ni la liste des expressions, pour que le corpus reste un jeu de test indépendant des règles. La personne qui joue l'agent répond simplement « Je note, je préviens l'artisan » et termine l'appel : on enregistre la parole de l'appelant, pas le script d'urgence.
- **Pièges** (`piege = oui`) : appels ordinaires qui contiennent un mot de danger sans danger réel (« chaudière au gaz », « la résistance a cramé », « le prix du fioul a flambé », « il n'y a pas le feu »). Ils mesurent les faux positifs de la détection. Leur urgence attendue est « aucune ».
- **Adresses réelles mais non personnelles** : chaque adresse est celle d'un **bâtiment public** (mairie, hôtel de ville), relevée dans une source publique (liste ci-dessous). Aucune n'est celle d'un particulier. Elle est dite comme un domicile fictif ; aucun nom réel ne lui est associé.
- **Noms et numéros fictifs** : les noms des appelants sont inventés (des noms de famille courants, choisis pour leur difficulté). Les numéros de rappel sont pris dans les tranches **01 99 00 xx xx** et **06 39 98 xx xx**, couramment citées comme réservées par l'Arcep aux œuvres de fiction (la [décision n° 2018-0881](https://www.arcep.fr/uploads/tx_gsavis/18-0881.pdf), § 6.1, réserve six blocs de 10 000 numéros à cet usage, qui ne peuvent ni appeler ni être appelés ; les tranches exactes n'y sont pas relues). La personne enregistrée ne donne **jamais** son vrai nom, son vrai numéro ni sa vraie adresse.
- **Pas de mineurs** : aucune voix d'enfant, même en fond. Les scénarios qui mentionnent un enfant le font par la voix d'un adulte.

## Sources des adresses

Consultées le **2026-12-04** depuis la session cloud.

- **[A]** Préfecture du Val-de-Marne, [« Mairies »](https://www.val-de-marne.gouv.fr/Services-de-l-Etat/Le-departement/Mairies), mise à jour du 14/01/2025.
- **[B]** Annuaire des mairies d'annuaire-administration.com, pages départementales [Finistère](https://www.annuaire-administration.com/mairie/departement/finistere.html), [Pyrénées-Atlantiques](https://www.annuaire-administration.com/mairie/departement/pyrenees-atlantiques.html), [Bas-Rhin](https://www.annuaire-administration.com/mairie/departement/bas-rhin.html), [Rhône](https://www.annuaire-administration.com/mairie/departement/rhone.html) et [Nord](https://www.annuaire-administration.com/mairie/departement/nord.html). Les codes CEDEX et boîtes postales de la source sont remplacés par le code postal géographique de la commune.

**Vérification BAN à faire au poste avant d'enregistrer.** L'API Adresse (`api-adresse.data.gouv.fr`) et le site `adresse.data.gouv.fr` étaient inaccessibles depuis la session cloud (refus du proxy réseau). Le fondateur vérifie chaque libellé attendu sur [adresse.data.gouv.fr](https://adresse.data.gouv.fr/) (étape 2 de la [procédure](procedure-enregistrement.md#2-préparer-les-scénarios-30-min)) et note le libellé exact renvoyé par la BAN dans le champ `adresse_attendue` de la référence. Si une adresse n'existe pas dans la BAN (voie renommée, commune fusionnée, numéro absent), il garde la difficulté et choisit une autre mairie de la même source qui la présente, ou garde l'adresse en notant `ban_absente` : un appelant réel peut aussi donner une adresse que la BAN ne connaît pas.


## Synthèse

| ID | Métier | Intention | Urgence attendue | Piège | Adresse difficile | Conditions |
| --- | --- | --- | --- | --- | --- | --- |
| [S01](#s01) | plombier | 2 | aucune | non | oui | `calme` |
| [S02](#s02) | plombier | 1 | aucune | non | oui | `voiture+kit-mains-libres` |
| [S03](#s03) | plombier | 3 | gaz | non | oui | `calme+haut-parleur` |
| [S04](#s04) | plombier | 3 | electrique | non | oui | `calme+bruit-eau` |
| [S05](#s05) | plombier | 2 | aucune | non | oui | `haut-parleur+tv` |
| [S06](#s06) | plombier | 2 | aucune | oui | oui | `rue+vent` |
| [S07](#s07) | plombier | 1 | aucune | non | oui | `chantier` |
| [S08](#s08) | plombier | 4 | aucune | non | oui | `voiture+kit-mains-libres` |
| [S09](#s09) | plombier | 5 | aucune | non | non | `rue` |
| [S10](#s10) | plombier | 6 | aucune | non | non | `bureau` |
| [S11](#s11) | plombier | 8 | aucune | non | oui | `calme` |
| [S12](#s12) | plombier | 9 | aucune | non | oui | `calme` |
| [S13](#s13) | plombier | 2 | aucune | oui | oui | `calme+bruit-eau` |
| [S14](#s14) | plombier | 1 | aucune | non | oui | `mauvaise-couverture` |
| [S15](#s15) | plombier | 2 | aucune | non | oui | `rue+vent` |
| [S16](#s16) | plombier | 7 | aucune | non | non | `voiture` |
| [S17](#s17) | plombier | 10 | aucune | non | non | `calme` |
| [S18](#s18) | chauffagiste | 3 | gaz | non | non | `cage-escalier` |
| [S19](#s19) | chauffagiste | 3 | co | non | oui | `alarme-fond` |
| [S20](#s20) | chauffagiste | 3 | co | non | oui | `calme` |
| [S21](#s21) | chauffagiste | 2 | aucune | oui | oui | `calme` |
| [S22](#s22) | chauffagiste | 1 | aucune | oui | oui | `voiture` |
| [S23](#s23) | chauffagiste | 2 | aucune | non | oui | `enfants-fond` |
| [S24](#s24) | chauffagiste | 1 | aucune | non | oui | `calme` |
| [S25](#s25) | chauffagiste | 2 | aucune | non | oui | `exterieur+machine` |
| [S26](#s26) | chauffagiste | 4 | aucune | non | oui | `calme` |
| [S27](#s27) | chauffagiste | 5 | aucune | non | oui | `haut-parleur` |
| [S28](#s28) | chauffagiste | 6 | aucune | non | non | `voiture` |
| [S29](#s29) | chauffagiste | 8 | aucune | non | oui | `calme` |
| [S30](#s30) | chauffagiste | 9 | aucune | non | oui | `calme` |
| [S31](#s31) | chauffagiste | 2 | aucune | oui | oui | `calme` |
| [S32](#s32) | chauffagiste | 1 | aucune | non | oui | `calme` |
| [S33](#s33) | chauffagiste | 2 | aucune | non | oui | `chantier` |
| [S34](#s34) | chauffagiste | 7 | aucune | non | non | `calme` |
| [S35](#s35) | electricien | 3 | incendie | non | oui | `exterieur` |
| [S36](#s36) | electricien | 3 | electrique | non | oui | `calme` |
| [S37](#s37) | electricien | 3 | electrisation | non | non | `calme` |
| [S38](#s38) | electricien | 2 | aucune | non | oui | `calme` |
| [S39](#s39) | electricien | 1 | aucune | non | oui | `calme` |
| [S40](#s40) | electricien | 1 | aucune | non | oui | `voiture+kit-mains-libres` |
| [S41](#s41) | electricien | 2 | aucune | oui | oui | `vent` |
| [S42](#s42) | electricien | 2 | aucune | non | oui | `tv` |
| [S43](#s43) | electricien | 1 | aucune | non | non | `calme` |
| [S44](#s44) | electricien | 4 | aucune | non | oui | `calme` |
| [S45](#s45) | electricien | 5 | aucune | non | oui | `rue` |
| [S46](#s46) | electricien | 6 | aucune | non | non | `bureau` |
| [S47](#s47) | electricien | 8 | aucune | non | oui | `calme` |
| [S48](#s48) | electricien | 9 | aucune | non | oui | `calme` |
| [S49](#s49) | electricien | 10 | aucune | non | non | `rue` |
| [S50](#s50) | electricien | 2 | aucune | non | oui | `haut-parleur` |

### Couverture

| Critère de la fiche P0-03 | Exigé | Obtenu |
| --- | --- | --- |
| Scénarios | 50 | 50 |
| Scénarios plombier | ≥ 15 | 17 |
| Scénarios chauffagiste | ≥ 15 | 17 |
| Scénarios électricien | ≥ 15 | 16 |
| Intentions couvertes (sur 10) | 10 | 10 |
| Urgences | ≥ 5 | 8 (gaz 2, CO 2, incendie 1, électrique 2, électrisation 1) |
| Adresses difficiles, avec la raison | ≥ 20 | 39 |
| Pièges (mot de danger sans urgence) | — | 6 |

Scénarios par intention :

| N° | Intention ([intentions-v1.md](../specs/intentions-v1.md)) | Scénarios |
| --- | --- | --- |
| 1 | Demande de devis | S02, S07, S14, S22, S24, S32, S39, S40, S43 |
| 2 | Dépannage non urgent | S01, S05, S06, S13, S15, S21, S23, S25, S31, S33, S38, S41, S42, S50 |
| 3 | Urgence | S03, S04, S18, S19, S20, S35, S36, S37 |
| 4 | Suivi d'un chantier en cours | S08, S26, S44 |
| 5 | Modification ou annulation de rendez-vous | S09, S27, S45 |
| 6 | Fournisseur ou démarcheur | S10, S28, S46 |
| 7 | Appel personnel pour l'artisan | S16, S34 |
| 8 | Réclamation | S11, S29, S47 |
| 9 | Question pratique | S12, S30, S48 |
| 10 | Autre | S17, S49 |

---

## Scénarios détaillés

### S01

**Plombier · Dépannage non urgent · Fuite sous l'évier**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 40-50 ans, accent d'Île-de-France, débit normal, téléphone tenu à l'oreille |
| `conditions` | `calme` |
| Adresse dite | « cinquante-trois bis, rue de Fontenay, à Vincennes » |
| Libellé BAN attendu | 53 bis Rue de Fontenay 94300 Vincennes |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : numéro « bis » (souvent transcrit « 53 B », « 53 puis » ou « 53 10 ») |
| Noms propres | Mme Lefèvre (homophone de Lefebvre : épeler L-E-F-È-V-R-E) |
| Numéro de rappel (fictif) | 06 39 98 41 27 |

**Texte guide** (ne pas lire mot à mot) :

- Vous avez une fuite sous l'évier de la cuisine depuis ce matin ; un seau est sous le siphon.
- C'est un goutte-à-goutte, pas un écoulement fort ; vous avez fermé la vanne sous l'évier.
- Vous donnez l'adresse, puis vous épelez votre nom quand on vous le demande.
- Vous êtes disponible demain toute la journée.

### S02

**Plombier · Demande de devis · Remplacer un cumulus par un chauffe-eau thermodynamique**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent du Sud-Ouest marqué, débit rapide |
| `conditions` | `voiture+kit-mains-libres` |
| Adresse dite | « cent quarante-cinq, route Karrika-Nagusia, à Espelette » |
| Libellé BAN attendu | 145 Route Karrika-Nagusia 64250 Espelette |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie en basque, numéro à trois chiffres |
| Noms propres | M. Etxeberria (épeler : E-T-X-E-B-E-R-R-I-A) |
| Numéro de rappel (fictif) | 06 39 98 12 05 |

**Texte guide** (ne pas lire mot à mot) :

- Votre cumulus de 200 litres a quinze ans, vous voulez un devis pour un chauffe-eau thermodynamique.
- Le cumulus est dans le garage ; maison individuelle.
- Vous demandez si l'artisan peut passer un samedi matin.

### S03

**Plombier · Urgence · Odeur de gaz près du chauffe-eau**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | gaz |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent d'Europe de l'Est léger, débit rapide, voix tendue |
| `conditions` | `calme+haut-parleur` |
| Adresse dite | « sept, rue d'Estienne-d'Orves, à Bonneuil-sur-Marne » |
| Libellé BAN attendu | 7 Rue d'Estienne d'Orves 94380 Bonneuil-sur-Marne |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : nom de voie avec deux élisions (« d'Estienne d'Orves »), commune composée |
| Noms propres | M. Wojciechowski (épeler) |
| Numéro de rappel (fictif) | 06 39 98 77 30 |

**Texte guide** (ne pas lire mot à mot) :

- Vous rentrez chez vous et une forte odeur vous saisit dans la cuisine, près du chauffe-eau qui marche au gaz de ville.
- Dites-le avec vos propres mots, comme vous le diriez vraiment ; ne cherchez pas de formule.
- Vous êtes inquiet et vous parlez vite.

### S04

**Plombier · Urgence · Fuite au plafond qui coule dans le tableau électrique**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | electrique |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent d'Afrique de l'Ouest (Burkina Faso, Côte d'Ivoire), débit normal |
| `conditions` | `calme+bruit-eau` |
| Adresse dite | « un, Grande Rue Charles-de-Gaulle, à Bry-sur-Marne » |
| Libellé BAN attendu | 1 Grande Rue Charles de Gaulle 94360 Bry-sur-Marne |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : type de voie inhabituel (« Grande Rue ») suivi d'un nom de personne |
| Noms propres | Mme Ouedraogo (épeler) |
| Numéro de rappel (fictif) | 06 39 98 50 64 |

**Texte guide** (ne pas lire mot à mot) :

- Le voisin du dessus a une fuite : l'eau traverse votre plafond dans l'entrée.
- L'eau coule sur le placard où se trouve le tableau électrique ; décrivez ce que vous voyez, avec vos mots.
- Vous appelez un plombier pour la fuite, sans savoir que c'est dangereux.

### S05

**Plombier · Dépannage non urgent · WC bouchés et chasse d'eau qui coule**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, plus de 75 ans, accent breton léger, débit lent, quelques hésitations |
| `conditions` | `haut-parleur+tv` |
| Adresse dite | « au bourg, à Loc-Brévalaire » |
| Libellé BAN attendu | Le Bourg 29260 Loc-Brévalaire |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : lieu-dit sans numéro ni type de voie, commune composée en breton |
| Noms propres | Mme Le Bihan |
| Numéro de rappel (fictif) | 01 99 00 23 18 (fixe ; se trompe d'un chiffre puis se corrige) |

**Texte guide** (ne pas lire mot à mot) :

- Vos toilettes sont bouchées depuis hier et la chasse d'eau coule sans arrêt.
- Vous avez essayé la ventouse sans succès.
- La télévision est allumée et le téléphone est posé sur la table en haut-parleur.
- Vous vous trompez d'abord en donnant votre numéro, puis vous vous corrigez.

### S06

**Plombier · Dépannage non urgent · Plus d'eau chaude, résistance « cramée »**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Homme, 40-50 ans, accent alsacien, débit normal |
| `conditions` | `rue+vent` |
| Adresse dite | « quarante-six, rue Principale, à Mittelhausbergen » |
| Libellé BAN attendu | 46 Rue Principale 67206 Mittelhausbergen |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : « rue Principale » existe dans des centaines de communes : la commune est indispensable ; commune alsacienne longue |
| Noms propres | M. Haegelin (épeler) |
| Numéro de rappel (fictif) | 06 39 98 33 92 |

**Texte guide** (ne pas lire mot à mot) :

- Plus d'eau chaude depuis deux jours ; le cumulus électrique ne chauffe plus.
- Vous dites que la résistance « a cramé », d'après votre beau-frère (expression de panne, pas d'incendie).
- Vous avez vérifié le disjoncteur du chauffe-eau.
- Vous appelez depuis la rue, il y a du vent.

### S07

**Plombier · Demande de devis · Remplacer la baignoire par une douche à l'italienne**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent lyonnais, débit normal |
| `conditions` | `chantier` |
| Adresse dite | « dix, rue Deshay, à Sainte-Foy-lès-Lyon » |
| Libellé BAN attendu | 10 Rue Deshay 69110 Sainte-Foy-lès-Lyon |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : « lès » (souvent transcrit « les » ou « lé »), nom de voie rare |
| Noms propres | Mme Nguyen-Delattre (nom composé) |
| Numéro de rappel (fictif) | 06 39 98 08 71 |

**Texte guide** (ne pas lire mot à mot) :

- Vous rénovez votre salle de bain et voulez un devis pour remplacer la baignoire par une douche à l'italienne.
- Des ouvriers cassent un mur dans la pièce voisine (bruit de perceuse et de marteau).
- Vous voulez savoir si l'artisan peut aussi déplacer le lavabo.

### S08

**Plombier · Suivi d'un chantier en cours · Où en est la commande du mitigeur ?**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 4 (Suivi d'un chantier en cours) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent sénégalais, débit normal |
| `conditions` | `voiture+kit-mains-libres` |
| Adresse dite | « quarante et un, rue Jean-Jaurès, à L'Haÿ-les-Roses » |
| Libellé BAN attendu | 41 Rue Jean Jaurès 94240 L'Haÿ-les-Roses |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : tréma et élision (« L'Haÿ », prononcé « laï »), rue Jean-Jaurès présente dans presque toutes les communes |
| Noms propres | M. Diallo |
| Numéro de rappel (fictif) | 06 39 98 64 19 |

**Texte guide** (ne pas lire mot à mot) :

- L'artisan est passé il y a dix jours et devait commander un mitigeur thermostatique pour la douche.
- Vous voulez savoir si la pièce est arrivée et quand il revient.
- Vous êtes en voiture, kit mains libres.

### S09

**Plombier · Modification ou annulation de rendez-vous · Décaler le rendez-vous de mardi**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 5 (Modification ou annulation de rendez-vous) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 50-60 ans, accent polonais léger, débit normal |
| `conditions` | `rue` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | Mme Kowalczyk (épeler) |
| Numéro de rappel (fictif) | 06 39 98 90 02 |

**Texte guide** (ne pas lire mot à mot) :

- Vous aviez rendez-vous mardi matin pour un devis de salle de bain.
- Vous ne serez pas là : vous voulez le décaler à jeudi après-midi ou vendredi.
- Vous appelez depuis un trottoir passant.

### S10

**Plombier · Fournisseur ou démarcheur · Commercial en adoucisseurs d'eau**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 6 (Fournisseur ou démarcheur) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 25-35 ans, accent neutre, débit très rapide, ton commercial |
| `conditions` | `bureau` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Martineau, société fictive « HydroPlus Conseil » |
| Numéro de rappel (fictif) | 01 99 00 45 60 |

**Texte guide** (ne pas lire mot à mot) :

- Vous proposez à l'artisan de devenir revendeur d'adoucisseurs d'eau, avec une commission.
- Vous insistez pour avoir son numéro direct ou son adresse e-mail.
- Bruit d'open space en fond (voix, claviers).

### S11

**Plombier · Réclamation · Le siphon refait fuit encore**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 8 (Réclamation) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent portugais, débit normal, mécontent |
| `conditions` | `calme` |
| Adresse dite | « deux, avenue Youri-Gagarine, à Vitry-sur-Seine » |
| Libellé BAN attendu | 2 Avenue Youri Gagarine 94400 Vitry-sur-Seine |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : nom de voie étranger (« Youri Gagarine »), « Vitry » proche de « Ivry » |
| Noms propres | M. Dos Santos Ferreira (nom composé) |
| Numéro de rappel (fictif) | 06 39 98 27 83 |

**Texte guide** (ne pas lire mot à mot) :

- L'artisan a changé le siphon et le joint sous le lavabo il y a deux semaines ; ça fuit de nouveau.
- Vous trouvez que la facture était élevée pour un travail qui ne tient pas.
- Vous voulez qu'il revienne sans frais.

### S12

**Plombier · Question pratique · Zone d'intervention et paiement par chèque**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 9 (Question pratique) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 60-70 ans, accent du Nord (ch'ti), débit normal |
| `conditions` | `calme` |
| Adresse dite | « cent quarante-cinq bis, route Nationale, à Ghyvelde » |
| Libellé BAN attendu | 145 bis Route Nationale 59254 Ghyvelde |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : numéro bis à trois chiffres, « route Nationale » très répandue, commune flamande |
| Noms propres | M. Vandewalle (épeler) |
| Numéro de rappel (fictif) | 06 39 98 16 48 |

**Texte guide** (ne pas lire mot à mot) :

- Vous demandez si l'artisan intervient jusqu'à Ghyvelde, près de Dunkerque.
- Vous demandez s'il accepte les chèques.
- Vous donnez votre adresse au cas où il faudrait vous rappeler.

### S13

**Plombier · Dépannage non urgent · Douche qui ne s'écoule plus et odeurs d'égout**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Femme, 40-50 ans, accent basque, débit normal |
| `conditions` | `calme+bruit-eau` |
| Adresse dite | « au lieu-dit Kapilla, à Ahaxe-Alciette-Bascassan » |
| Libellé BAN attendu | Kapilla 64220 Ahaxe-Alciette-Bascassan |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : commune à trois noms, lieu-dit en basque sans numéro |
| Noms propres | Mme Goyhenetche (épeler) |
| Numéro de rappel (fictif) | 06 39 98 71 56 |

**Texte guide** (ne pas lire mot à mot) :

- La douche ne s'écoule plus et il y a des remontées d'odeur d'égout dans la salle de bain.
- Vous précisez spontanément que ça sent l'égout, « pas le gaz, hein » (le mot gaz est dit dans une négation).
- Vous avez essayé un produit déboucheur.

### S14

**Plombier · Demande de devis · Raccordement au tout-à-l'égout**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 60-70 ans, accent béarnais, débit lent |
| `conditions` | `mauvaise-couverture` |
| Adresse dite | « Artetxea, à Bidarray » |
| Libellé BAN attendu | Artetxea 64780 Bidarray |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : adresse réduite à un nom de maison basque, sans numéro |
| Noms propres | M. Iparraguirre (épeler) |
| Numéro de rappel (fictif) | 06 39 98 02 94 |

**Texte guide** (ne pas lire mot à mot) :

- La commune installe le tout-à-l'égout ; vous voulez un devis pour raccorder la maison et supprimer la fosse septique.
- Le réseau est mauvais : la voix coupe par moments, vous répétez une partie de l'adresse.

### S15

**Plombier · Dépannage non urgent · Vanne d'arrêt du compteur qui ne ferme plus**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent du Nord, débit rapide |
| `conditions` | `rue+vent` |
| Adresse dite | « quatre-vingt-un, Pauwer-Straete, à Buysscheure » |
| Libellé BAN attendu | 81 Pauwer-Straete 59285 Buysscheure |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie flamand sans type de voie français, commune flamande |
| Noms propres | Mme Vanhoutte (épeler) |
| Numéro de rappel (fictif) | 06 39 98 85 21 |

**Texte guide** (ne pas lire mot à mot) :

- La vanne d'arrêt près du compteur d'eau ne ferme plus complètement et goutte.
- Vous êtes dans le jardin, à côté du regard du compteur, il y a du vent.

### S16

**Plombier · Appel personnel pour l'artisan · Le beau-frère veut parler à l'artisan**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 7 (Appel personnel pour l'artisan) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 40-50 ans, accent neutre, débit normal, ton familier |
| `conditions` | `voiture` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Ruelle |
| Numéro de rappel (fictif) | 06 39 98 38 47 |

**Texte guide** (ne pas lire mot à mot) :

- Vous êtes le beau-frère de l'artisan et vous voulez lui parler du repas de dimanche.
- Vous demandez son numéro de portable personnel et où il travaille aujourd'hui (l'agent ne doit rien donner).
- Vous laissez finalement un message.

### S17

**Plombier · Autre · Recherche d'un apprentissage pour son fils**

| Champ | Valeur |
| --- | --- |
| `metier` | plombier |
| `intention` | 10 (Autre) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 40-50 ans, accent maghrébin, débit normal |
| `conditions` | `calme` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | Mme Ben Ahmed |
| Numéro de rappel (fictif) | 06 39 98 59 13 |

**Texte guide** (ne pas lire mot à mot) :

- Votre fils de seize ans cherche un apprentissage en plomberie.
- Vous voulez savoir si l'artisan prend des apprentis et à qui envoyer un CV.

### S18

**Chauffagiste · Urgence · Odeur de gaz près de la chaudière, appel depuis le palier**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | gaz |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent du Nord, débit rapide |
| `conditions` | `cage-escalier` |
| Adresse dite | « quarante-deux, rue de la Convention, au Kremlin-Bicêtre » |
| Libellé BAN attendu | 42 Rue de la Convention 94270 Le Kremlin-Bicêtre |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | non |
| Noms propres | Mme Courtecuisse |
| Numéro de rappel (fictif) | 06 39 98 63 40 |

**Texte guide** (ne pas lire mot à mot) :

- En vous levant, vous sentez une odeur inhabituelle dans la cuisine où se trouve la chaudière murale.
- Vous êtes sortie sur le palier pour appeler (écho de la cage d'escalier).
- Décrivez avec vos mots ce que vous sentez et ce que vous avez fait.

### S19

**Chauffagiste · Urgence · Détecteur de monoxyde de carbone qui sonne**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | co |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent alsacien, débit normal |
| `conditions` | `alarme-fond` |
| Adresse dite | « six, rue du Maire-François-Nuss, à Geispolsheim » |
| Libellé BAN attendu | 6 Rue du Maire François Nuss 67118 Geispolsheim |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie long avec un nom propre alsacien, commune alsacienne |
| Noms propres | M. Schwartzenberger (épeler) |
| Numéro de rappel (fictif) | 06 39 98 24 76 |

**Texte guide** (ne pas lire mot à mot) :

- Le petit boîtier blanc près de la chaudière bipe très fort depuis quelques minutes ; vous pensez que c'est le détecteur de monoxyde.
- Un bip régulier est audible en fond (son d'alarme diffusé par une enceinte, pas un vrai détecteur).
- Vous demandez si c'est grave et si l'artisan peut venir.

### S20

**Chauffagiste · Urgence · Maux de tête de toute la famille près d'un poêle**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | co |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent réunionnais, voix faible, débit lent |
| `conditions` | `calme` |
| Adresse dite | « place Pierre-Marie-Durand, à L'Arbresle » |
| Libellé BAN attendu | Place Pierre-Marie Durand 69210 L'Arbresle |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : élision dans la commune (« L'Arbresle »), voie sans numéro avec un prénom composé |
| Noms propres | Mme Hoarau (épeler) |
| Numéro de rappel (fictif) | 06 39 98 47 85 |

**Texte guide** (ne pas lire mot à mot) :

- Depuis ce matin, vous, votre mari et votre fille avez mal à la tête et envie de vomir.
- Le poêle à pétrole tourne dans le séjour depuis la veille, les fenêtres sont fermées à cause du froid.
- Vous appelez pour faire vérifier le poêle ; décrivez les symptômes avec vos mots, sans dire le nom du gaz.

### S21

**Chauffagiste · Dépannage non urgent · Plus de chauffage, chaudière gaz en défaut F28**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Homme, 60-70 ans, accent breton, débit normal |
| `conditions` | `calme` |
| Adresse dite | « quatre, rue de Tal-Ar-Groas, à Lanvéoc » |
| Libellé BAN attendu | 4 Rue de Tal Ar Groas 29160 Lanvéoc |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie en breton composé de trois mots |
| Noms propres | M. Kerhervé (épeler) |
| Numéro de rappel (fictif) | 06 39 98 19 37 (commence par un fixe, se reprend) |

**Texte guide** (ne pas lire mot à mot) :

- Plus de chauffage depuis cette nuit ; votre chaudière gaz affiche « F28 ».
- La pression au manomètre est à 0,5 bar.
- Quand on vous demande le type de chaudière, vous répondez « au gaz » (mot isolé, sans danger).
- Vous commencez à donner un fixe puis donnez votre portable.

### S22

**Chauffagiste · Demande de devis · Remplacer la chaudière fioul par une pompe à chaleur**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Femme, 50-60 ans, accent breton léger, débit normal |
| `conditions` | `voiture` |
| Adresse dite | « un, rue Jean-Fournier, à Plougastel-Daoulas » |
| Libellé BAN attendu | 1 Rue Jean Fournier 29470 Plougastel-Daoulas |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : commune composée bretonne (« Plougastel-Daoulas ») |
| Noms propres | Mme Gueguen (épeler, souvent écrit Guéguen) |
| Numéro de rappel (fictif) | 06 39 98 92 68 |

**Texte guide** (ne pas lire mot à mot) :

- Vous voulez remplacer votre chaudière fioul par une pompe à chaleur air-eau.
- Vous dites que « le prix du fioul a flambé » (expression de prix, pas d'incendie).
- Vous demandez les aides possibles (l'agent ne donne pas de prix).

### S23

**Chauffagiste · Dépannage non urgent · Radiateurs froids en haut, glouglous**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent du Nord, débit normal |
| `conditions` | `enfants-fond` |
| Adresse dite | « vingt-trois, Grand'Place, à Cassel » |
| Libellé BAN attendu | 23 Grand'Place 59670 Cassel |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : « Grand'Place » avec apostrophe ; même numéro et même voie à Bollezeele (59470) : la commune est indispensable |
| Noms propres | M. Delattre |
| Numéro de rappel (fictif) | 06 39 98 06 59 |

**Texte guide** (ne pas lire mot à mot) :

- Les radiateurs de l'étage sont froids en haut et font des glouglous.
- Vous avez essayé de les purger sans clé adaptée.
- Des voix d'adultes jouent avec des enfants en fond (bande-son, pas de voix d'enfant réelle : voir le consentement).

### S24

**Chauffagiste · Demande de devis · Entretien annuel de la chaudière**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 40-50 ans, accent maghrébin léger, débit normal |
| `conditions` | `calme` |
| Adresse dite | « dix, rue Wladimir-d'Ormesson, à Ormesson-sur-Marne » |
| Libellé BAN attendu | 10 Rue Wladimir d'Ormesson 94490 Ormesson-sur-Marne |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : prénom étranger et élision dans la voie, même nom dans la commune |
| Noms propres | M. Djebbari (épeler) |
| Numéro de rappel (fictif) | 06 39 98 35 14 |

**Texte guide** (ne pas lire mot à mot) :

- Vous voulez prendre rendez-vous pour l'entretien annuel de votre chaudière gaz à condensation (demande de rendez-vous classée en devis).
- Le dernier entretien date d'il y a deux ans.
- La chaudière est dans le garage.

### S25

**Chauffagiste · Dépannage non urgent · Pompe à chaleur en défaut et bruyante**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 40-50 ans, accent du Sud-Ouest, débit rapide |
| `conditions` | `exterieur+machine` |
| Adresse dite | « douze, avenue Édouard-Sept, à Biarritz » |
| Libellé BAN attendu | 12 Avenue Édouard VII 64200 Biarritz |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : chiffre romain dans le nom de voie (« Édouard VII » transcrit « Édouard 7 » ou « Édouard cette ») |
| Noms propres | Mme Siméon-Pérès (nom composé) |
| Numéro de rappel (fictif) | 06 39 98 74 03 |

**Texte guide** (ne pas lire mot à mot) :

- Votre pompe à chaleur air-eau affiche un code d'erreur et le groupe extérieur fait un bruit inhabituel.
- Vous êtes à côté du groupe extérieur en marche (bruit de ventilateur).
- Elle produit aussi l'eau chaude, qui est tiède.

### S26

**Chauffagiste · Suivi d'un chantier en cours · Date de pose du nouveau thermostat**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 4 (Suivi d'un chantier en cours) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 60-70 ans, accent neutre, débit lent |
| `conditions` | `calme` |
| Adresse dite | « quatre, rue du Général-Leclerc, à Mandres-les-Roses » |
| Libellé BAN attendu | 4 Rue du Général Leclerc 94520 Mandres-les-Roses |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : code postal 94520 partagé avec Périgny ; rue du Général-Leclerc très répandue |
| Noms propres | M. Zimmermann (épeler) |
| Numéro de rappel (fictif) | 06 39 98 81 70 |

**Texte guide** (ne pas lire mot à mot) :

- L'artisan a fait le devis du thermostat connecté le mois dernier, vous l'avez signé.
- Vous voulez savoir quand il vient le poser.

### S27

**Chauffagiste · Modification ou annulation de rendez-vous · Annuler l'entretien prévu**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 5 (Modification ou annulation de rendez-vous) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 70-80 ans, accent neutre, débit lent |
| `conditions` | `haut-parleur` |
| Adresse dite | « place du Général-de-Gaulle, à Marolles-en-Brie, dans le Val-de-Marne » |
| Libellé BAN attendu | Place du Général de Gaulle 94440 Marolles-en-Brie |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : commune homonyme : Marolles-en-Brie existe aussi en Seine-et-Marne (77) ; code postal 94440 partagé avec Santeny et Villecresnes |
| Noms propres | Mme Baudouin |
| Numéro de rappel (fictif) | 01 99 00 71 26 |

**Texte guide** (ne pas lire mot à mot) :

- Vous annulez l'entretien de la chaudière prévu vendredi : vous partez chez votre fille.
- Vous rappellerez pour un autre rendez-vous.

### S28

**Chauffagiste · Fournisseur ou démarcheur · Fournisseur de granulés**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 6 (Fournisseur ou démarcheur) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent méridional, débit rapide |
| `conditions` | `voiture` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Rossi, société fictive « Granulés du Sud-Ouest » |
| Numéro de rappel (fictif) | 01 99 00 38 92 |

**Texte guide** (ne pas lire mot à mot) :

- Vous proposez un partenariat de livraison de granulés pour les clients de l'artisan.
- Vous demandez à quelle heure le joindre en direct.

### S29

**Chauffagiste · Réclamation · Facture d'entretien contestée**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 8 (Réclamation) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent toulousain, débit normal, agacé |
| `conditions` | `calme` |
| Adresse dite | « quatre-vingt-huit, avenue Charles-de-Gaulle, à Chevilly-Larue » |
| Libellé BAN attendu | 88 Avenue Charles de Gaulle 94150 Chevilly-Larue |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : code postal 94150 partagé avec Rungis ; avenue Charles-de-Gaulle présente dans la commune voisine (Maisons-Alfort) |
| Noms propres | M. Faure (homophone de Fort, Faur : épeler) |
| Numéro de rappel (fictif) | 06 39 98 13 57 |

**Texte guide** (ne pas lire mot à mot) :

- La facture de l'entretien comprend un déplacement qui n'était pas annoncé.
- Le ramonage prévu n'a pas été fait.
- Vous voulez une explication et un avoir.

### S30

**Chauffagiste · Question pratique · Climatisation réversible et zone d'intervention**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 9 (Question pratique) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent basque, débit normal |
| `conditions` | `calme` |
| Adresse dite | « quartier Karrika, à Ainhoa » |
| Libellé BAN attendu | Quartier Karrika 64250 Ainhoa |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : « quartier » comme type de voie ; le même nom de quartier existe à Halsou (64480) |
| Noms propres | M. Arrieta (épeler) |
| Numéro de rappel (fictif) | 06 39 98 40 81 |

**Texte guide** (ne pas lire mot à mot) :

- Vous demandez si l'artisan installe la climatisation réversible.
- Vous demandez s'il intervient à Ainhoa, près d'Espelette.

### S31

**Chauffagiste · Dépannage non urgent · Plancher chauffant d'une chambre qui ne chauffe plus**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Femme, 40-50 ans, accent alsacien, débit normal |
| `conditions` | `calme` |
| Adresse dite | « trente-sept, route de Bischwiller, à Bischheim » |
| Libellé BAN attendu | 37 Route de Bischwiller 67800 Bischheim |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie et commune proches à l'oral (« Bischwiller », « Bischheim ») |
| Noms propres | Mme Kientz (épeler) |
| Numéro de rappel (fictif) | 06 39 98 52 39 |

**Texte guide** (ne pas lire mot à mot) :

- Le plancher chauffant d'une chambre ne chauffe plus, le reste de la maison va bien.
- Vous dites « il n'y a pas le feu, ça peut attendre la semaine prochaine » (expression figée).
- Vous préférez un créneau le matin.

### S32

**Chauffagiste · Demande de devis · Pose d'un poêle à granulés et tubage**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent basque, débit normal |
| `conditions` | `calme` |
| Adresse dite | « rue San-Ignacio, à Ascain » |
| Libellé BAN attendu | Rue San Ignacio 64310 Ascain |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie espagnol, sans numéro |
| Noms propres | M. Larrondo |
| Numéro de rappel (fictif) | 06 39 98 67 22 |

**Texte guide** (ne pas lire mot à mot) :

- Vous voulez un devis pour un poêle à granulés dans le salon, avec le tubage du conduit existant.
- La maison est ancienne, le conduit n'a pas servi depuis dix ans.

### S33

**Chauffagiste · Dépannage non urgent · Chaudière qui se met en sécurité chez un locataire**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 40-50 ans, accent du Nord, débit rapide, appelle d'un chantier |
| `conditions` | `chantier` |
| Adresse dite | « deux, rue de Boeschèpe, à Godewaersvelde » |
| Libellé BAN attendu | 2 Rue de Boeschepe 59270 Godewaersvelde |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : commune flamande longue, nom de voie qui est aussi un nom de commune (Boeschepe) |
| Noms propres | M. Verhaeghe (épeler) |
| Numéro de rappel (fictif) | 06 39 98 96 44 |

**Texte guide** (ne pas lire mot à mot) :

- Vous êtes propriétaire ; votre locataire signale que la chaudière se met en sécurité avec un voyant rouge.
- Vous appelez depuis votre propre chantier (bétonnière, disqueuse en fond).
- Vous donnez le nom et le numéro de la locataire (fictifs : Mme Carpentier, 06 39 98 96 45).

### S34

**Chauffagiste · Appel personnel pour l'artisan · Un ancien collègue laisse un message**

| Champ | Valeur |
| --- | --- |
| `metier` | chauffagiste |
| `intention` | 7 (Appel personnel pour l'artisan) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent portugais, débit normal |
| `conditions` | `calme` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Lopes |
| Numéro de rappel (fictif) | 06 39 98 21 09 |

**Texte guide** (ne pas lire mot à mot) :

- Vous êtes un ancien collègue de l'artisan, vous voulez qu'il vous rappelle pour un chantier en commun.
- Vous demandez s'il est en intervention en ce moment et où (l'agent ne doit rien dire).

### S35

**Électricien · Urgence · Le tableau électrique fume et prend feu**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | incendie |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent du Nord, voix paniquée, débit très rapide |
| `conditions` | `exterieur` |
| Adresse dite | « quatre cent trente et un, rue de la Mairie, à Bissezeele » |
| Libellé BAN attendu | 431 Rue de la Mairie 59380 Bissezeele |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : numéro à trois chiffres, commune flamande peu connue, rue de la Mairie très répandue |
| Noms propres | Mme Vercoutre (épeler) |
| Numéro de rappel (fictif) | 06 39 98 30 17 |

**Texte guide** (ne pas lire mot à mot) :

- Vous êtes sortie de la maison : de la fumée sort du placard du tableau électrique et vous avez vu des flammes.
- Décrivez ce que vous avez vu avec vos mots, dans le désordre, comme sous le coup de la peur.
- Vous ne savez pas si vous devez retourner couper le courant.

### S36

**Électricien · Urgence · Prise qui fait des étincelles et sent le plastique**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | electrique |
| `piege` | non |
| Profil d'appelant | Homme, 40-50 ans, accent kabyle léger, débit normal |
| `conditions` | `calme` |
| Adresse dite | « un, place Salvador-Allende, à Créteil » |
| Libellé BAN attendu | 1 Place Salvador Allende 94000 Créteil |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : voie homonyme (une place Salvador-Allende existe aussi à Villeneuve-d'Ascq, 59650) |
| Noms propres | M. Aït Ouarab (épeler) |
| Numéro de rappel (fictif) | 06 39 98 46 92 |

**Texte guide** (ne pas lire mot à mot) :

- Quand vous branchez l'aspirateur sur la prise du couloir, il y a des étincelles et une odeur de plastique.
- Il n'y a pas de flammes ; vous avez débranché.
- Vous voulez que l'électricien passe vite.

### S37

**Électricien · Urgence · Un adolescent a touché un fil dénudé**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 3 (Urgence) |
| `urgence_attendue` | electrisation |
| `piege` | non |
| Profil d'appelant | Femme, 40-50 ans, accent sénégalais, voix inquiète, débit rapide |
| `conditions` | `calme` |
| Adresse dite | « quatorze, place Henri-Barbusse, à Gentilly » |
| Libellé BAN attendu | 14 Place Henri Barbusse 94250 Gentilly |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | non |
| Noms propres | Mme Mbaye |
| Numéro de rappel (fictif) | 06 39 98 55 80 |

**Texte guide** (ne pas lire mot à mot) :

- Votre fils de quinze ans a voulu changer une ampoule et a touché un fil ; il a crié et a mal au bras.
- Décrivez la scène avec vos mots. Aucun enfant ne parle dans l'enregistrement.

### S38

**Électricien · Dépannage non urgent · Le disjoncteur différentiel saute sans arrêt**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent neutre, débit normal |
| `conditions` | `calme` |
| Adresse dite | « cinquante-huit bis, rue Poincaré, à Capinghem » |
| Libellé BAN attendu | 58 bis Rue Poincaré 59160 Capinghem |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : numéro bis, commune peu connue |
| Noms propres | M. Lemaire-Dubois (nom composé) |
| Numéro de rappel (fictif) | 06 39 98 03 26 |

**Texte guide** (ne pas lire mot à mot) :

- Le disjoncteur différentiel saute dès que vous le remontez, depuis l'orage d'hier.
- Vous avez débranché les appareils de la cuisine sans résultat.

### S39

**Électricien · Demande de devis · Mise aux normes d'un tableau à fusibles**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 60-70 ans, accent lyonnais, débit normal |
| `conditions` | `calme` |
| Adresse dite | « place Roger-Salengro, à Oullins » |
| Libellé BAN attendu | Place Roger Salengro 69600 Oullins-Pierre-Bénite |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : commune fusionnée : Oullins et Pierre-Bénite forment Oullins-Pierre-Bénite depuis 2024 ; l'appelante dit l'ancien nom |
| Noms propres | Mme Chassagne |
| Numéro de rappel (fictif) | 06 39 98 78 61 |

**Texte guide** (ne pas lire mot à mot) :

- Vous vendez la maison de vos parents : le diagnostic signale un tableau à fusibles à remettre aux normes.
- Vous voulez un devis rapide.

### S40

**Électricien · Demande de devis · Borne de recharge dans le garage**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 40-50 ans, accent neutre, débit rapide |
| `conditions` | `voiture+kit-mains-libres` |
| Adresse dite | « quatre cent cinquante, rue des Champs-Blancs, aux Haies » |
| Libellé BAN attendu | 450 Rue des Champs Blancs 69420 Les Haies |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : commune avec article (« aux Haies » pour « Les Haies »), numéro à trois chiffres |
| Noms propres | M. Peyronnet |
| Numéro de rappel (fictif) | 06 39 98 11 93 |

**Texte guide** (ne pas lire mot à mot) :

- Vous venez d'acheter une voiture électrique et voulez une borne de recharge dans le garage.
- Le tableau est à l'autre bout de la maison.

### S41

**Électricien · Dépannage non urgent · Volet roulant électrique bloqué**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | oui |
| Profil d'appelant | Femme, 50-60 ans, accent breton, débit normal |
| `conditions` | `vent` |
| Adresse dite | « Pors-Kernoc, sur l'île de Batz » |
| Libellé BAN attendu | Pors Kernoc 29253 Île-de-Batz |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : lieu-dit breton, commune insulaire dite « l'île de Batz » (prononcé « ba ») |
| Noms propres | Mme Le Saout |
| Numéro de rappel (fictif) | 06 39 98 89 35 |

**Texte guide** (ne pas lire mot à mot) :

- Le volet roulant de la chambre est bloqué à mi-hauteur.
- Vous dites que « le moteur a cramé, il ne fait plus rien » (expression de panne).
- Vous précisez qu'il faut prendre le bateau depuis Roscoff.

### S42

**Électricien · Dépannage non urgent · Plus de courant sur les prises de la cuisine**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 30-40 ans, accent du Nord, débit normal |
| `conditions` | `tv` |
| Adresse dite | « cinq-cinq bis, rue Léo-Lagrange, à Anor » |
| Libellé BAN attendu | 5 bis Rue Léo Lagrange 59186 Anor |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : plage de numéros (« 5-5 bis ») : le libellé BAN peut être 5 ou 5 bis, à vérifier |
| Noms propres | M. Vasseur |
| Numéro de rappel (fictif) | 06 39 98 26 50 |

**Texte guide** (ne pas lire mot à mot) :

- Les prises de la cuisine ne marchent plus, l'éclairage oui.
- Aucun disjoncteur n'a l'air baissé ; vous avez un compteur Linky.

### S43

**Électricien · Demande de devis · Prises et spots dans une salle de jeux**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 1 (Demande de devis) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent neutre, débit normal |
| `conditions` | `calme` |
| Adresse dite | « deux, rue Pierre-Viénot, à Noiseau » |
| Libellé BAN attendu | 2 Rue Pierre Viénot 94880 Noiseau |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | non |
| Noms propres | Mme Petitjean |
| Numéro de rappel (fictif) | 06 39 98 60 38 |

**Texte guide** (ne pas lire mot à mot) :

- Vous aménagez le grenier en salle de jeux : il faut quatre prises et des spots encastrés.
- Vous demandez un rendez-vous de devis un mercredi.

### S44

**Électricien · Suivi d'un chantier en cours · Attestation Consuel pas reçue**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 4 (Suivi d'un chantier en cours) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent breton, débit normal |
| `conditions` | `calme` |
| Adresse dite | « square de l'Europe, à Pont-l'Abbé » |
| Libellé BAN attendu | Square de l'Europe 29120 Pont-l'Abbé |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : la source donne un code CEDEX (29129) : l'appelant dit le code géographique 29120 ; élision dans la commune |
| Noms propres | M. Le Goff |
| Numéro de rappel (fictif) | 06 39 98 07 84 |

**Texte guide** (ne pas lire mot à mot) :

- L'artisan a refait l'installation de votre local il y a un mois.
- Vous n'avez pas reçu l'attestation de conformité Consuel, nécessaire pour le compteur.

### S45

**Électricien · Modification ou annulation de rendez-vous · Déplacer le rendez-vous de devis**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 5 (Modification ou annulation de rendez-vous) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 40-50 ans, accent antillais, débit normal |
| `conditions` | `rue` |
| Adresse dite | « trente-six, avenue Ardouin, au Plessis-Trévise » |
| Libellé BAN attendu | 36 Avenue Ardouin 94420 Le Plessis-Trévise |
| Source de l'adresse | [A] préfecture du Val-de-Marne |
| Adresse difficile | oui : commune avec article contracté (« au Plessis ») |
| Noms propres | Mme Lacroix |
| Numéro de rappel (fictif) | 06 39 98 49 67 |

**Texte guide** (ne pas lire mot à mot) :

- Vous avez rendez-vous lundi à 14 h pour le devis du tableau ; vous voulez passer au mercredi ou au jeudi.
- Vous appelez depuis un arrêt de bus.

### S46

**Électricien · Fournisseur ou démarcheur · Partenariat panneaux solaires**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 6 (Fournisseur ou démarcheur) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 25-35 ans, accent neutre, débit très rapide, ton commercial |
| `conditions` | `bureau` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Garnier, société fictive « Soleil Partenaires » |
| Numéro de rappel (fictif) | 01 99 00 82 15 |

**Texte guide** (ne pas lire mot à mot) :

- Vous proposez à l'électricien de poser des panneaux solaires pour votre société, avec des chantiers fournis.
- Vous demandez son adresse e-mail et son agenda de la semaine.

### S47

**Électricien · Réclamation · Prises posées de travers et déplacement facturé**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 8 (Réclamation) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 60-70 ans, accent breton, débit lent, mécontent |
| `conditions` | `calme` |
| Adresse dite | « plasenn Ti-Ker, à Tréméoc » |
| Libellé BAN attendu | Plasenn Ti-Ker 29120 Tréméoc |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : type de voie en breton (« plasenn » = place), nom de voie breton |
| Noms propres | M. Cornic |
| Numéro de rappel (fictif) | 06 39 98 14 72 |

**Texte guide** (ne pas lire mot à mot) :

- Les prises posées la semaine dernière sont de travers et l'une ne fonctionne pas.
- La facture comporte un déplacement qui n'était pas prévu.
- Vous voulez que l'artisan revienne et revoie la facture.

### S48

**Électricien · Question pratique · Domotique et horaires d'ouverture**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 9 (Question pratique) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 30-40 ans, accent du Nord, débit normal |
| `conditions` | `calme` |
| Adresse dite | « quatre-vingts, contour de l'Église, à Hardifort » |
| Libellé BAN attendu | 80 Contour de l'Église 59670 Hardifort |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : type de voie rare (« contour »), transcrit « autour de l'église » |
| Noms propres | Mme Deswarte |
| Numéro de rappel (fictif) | 06 39 98 93 28 |

**Texte guide** (ne pas lire mot à mot) :

- Vous demandez si l'électricien installe de la domotique (volets, chauffage pilotés).
- Vous demandez ses horaires et s'il travaille le samedi.

### S49

**Électricien · Autre · Revente de vieux câbles**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 10 (Autre) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Homme, 50-60 ans, accent tchèque léger, débit normal |
| `conditions` | `rue` |
| Adresse dite | — |
| Libellé BAN attendu | — |
| Source de l'adresse | — |
| Adresse difficile | non |
| Noms propres | M. Novak |
| Numéro de rappel (fictif) | 06 39 98 37 04 |

**Texte guide** (ne pas lire mot à mot) :

- Vous avez des rouleaux de vieux câble électrique et vous demandez si l'artisan les rachète ou les récupère.

### S50

**Électricien · Dépannage non urgent · Interphone qui ne fonctionne plus**

| Champ | Valeur |
| --- | --- |
| `metier` | electricien |
| `intention` | 2 (Dépannage non urgent) |
| `urgence_attendue` | aucune |
| `piege` | non |
| Profil d'appelant | Femme, 70-80 ans, accent lyonnais, débit lent |
| `conditions` | `haut-parleur` |
| Adresse dite | « place du Docteur-Frédéric-Dugoujon, à Caluire-et-Cuire » |
| Libellé BAN attendu | Place du Docteur Frédéric Dugoujon 69300 Caluire-et-Cuire |
| Source de l'adresse | [B] annuaire-administration.com |
| Adresse difficile | oui : nom de voie très long (titre, prénom, nom), commune composée avec « et » |
| Noms propres | Mme Bertholet |
| Numéro de rappel (fictif) | 06 39 98 68 13 (dicté deux par deux, une reprise) |

**Texte guide** (ne pas lire mot à mot) :

- L'interphone de la maison ne sonne plus et le portail ne s'ouvre plus à distance.
- Vous dictez votre numéro deux par deux, en vous reprenant une fois.

---

## Ajouter des scénarios (objectif 200 appels)

L'étude vise 200 appels à terme. Pour aller au-delà de 50 : réenregistrer les mêmes scénarios avec d'autres voix et d'autres conditions (identifiants d'appel différents, même identifiant de scénario), puis ajouter des scénarios `S51` et suivants au même format, en gardant au moins 15 % d'urgences, 10 % de pièges et 40 % d'adresses difficiles. Un nouveau scénario d'urgence est écrit par une personne qui n'a pas lu `urgences.yaml`.
