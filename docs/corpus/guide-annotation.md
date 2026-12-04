# Guide d'annotation du corpus d'appels

Ce guide fixe **comment écrire la transcription de référence** de chaque appel du corpus, et **comment baliser les entités** (adresse, code postal, commune, nom, téléphone, vocabulaire métier) pour mesurer les erreurs par entité. Le format est assez strict pour être lu par un programme : c'est celui que le banc de transcription (`P0-04`) doit lire. Un exemple complet est dans [`bench/corpus_template/C001.ref.txt`](../../bench/corpus_template/C001.ref.txt).

Documents liés : [scénarios](scenarios.md) · [procédure d'enregistrement](procedure-enregistrement.md) · [consentement](consentement.md) · [modèle de manifeste](../../bench/corpus_template/manifest.csv).

---

## 1. Principe

- **On transcrit ce qui a été dit, pas le scénario.** L'annotateur écoute l'enregistrement et écrit chaque mot prononcé, y compris les reprises et les fautes de langue. Il n'ouvre pas le texte guide pendant la transcription (il peut le lire après, pour vérifier les noms propres).
- **Une référence par appel**, dans un fichier texte `<id_appel>.ref.txt` (par exemple `C001.ref.txt`), stocké **avec l'audio, hors du dépôt** (voir la [procédure](procedure-enregistrement.md#5-nommer-et-stocker-hors-du-dépôt)). Seuls des exemples fictifs entrent dans le dépôt.
- **Deux passes** : une transcription, puis une relecture complète par une autre personne si possible (champ `relecteur`), sinon par la même personne le lendemain.
- **La parole de l'appelant est mesurée, celle de l'agent ne l'est pas.** Les tours de l'agent sont transcrits pour le contexte (et pour aligner le dialogue), mais le banc ne calcule les erreurs que sur les tours `APP`.

## 2. Structure du fichier (format `ref/1`)

- Encodage **UTF-8 sans BOM**, fins de ligne **LF** (`\n`) ; chaque ligne, la dernière comprise, se termine par un LF (pas de ligne vide en fin de fichier).
- Le fichier a deux parties, séparées par **une seule ligne vide** :
  1. un **en-tête** : une ligne `#clé: valeur` par champ ;
  2. un **corps** : un tour de parole par ligne, `LOCUTEUR: texte`.

### 2.1 En-tête

Chaque ligne d'en-tête commence par `#`, suivi d'une clé en minuscules (`[a-z_]+`), de `: ` (deux-points puis une espace) et de la valeur, jusqu'à la fin de la ligne. Une clé n'apparaît qu'une fois. L'ordre est libre.

| Clé | Obligatoire | Valeurs | Rôle |
| --- | --- | --- | --- |
| `format` | oui | `ref/1` | Version du format. Un programme refuse une autre valeur. |
| `id_appel` | oui | `C` + 3 chiffres ou plus (`C001`) | Identifiant de l'appel, égal au nom du fichier et à la colonne `id_appel` du manifeste. |
| `scenario` | oui | `S01` à `S50` (puis `S51`…) | Scénario de [scenarios.md](scenarios.md). |
| `metier` | oui | `plombier`, `chauffagiste`, `electricien` | Métier du scénario. |
| `intention` | oui | entier de 1 à 10 | Intention de [intentions-v1.md](../specs/intentions-v1.md). |
| `urgence_attendue` | oui | `aucune`, ou une ou plusieurs catégories parmi `gaz`, `co`, `incendie`, `electrique`, `electrisation`, séparées par `+` | Urgence prévue par le scénario (vérité terrain de conception). |
| `urgence_observee` | oui | mêmes valeurs | Urgence que l'annotateur **entend** dans l'appel, jugée par lui sans connaître les règles de `urgences.yaml`. Elle peut différer de l'attendue (appelant qui n'a pas décrit le danger, ou qui en a décrit un autre). Pour mesurer la détection, `urgence_observee` fait foi. |
| `piege` | oui | `oui`, `non` | Appel ordinaire contenant un mot de danger (mesure des faux positifs). |
| `adresse_attendue` | oui | libellé BAN complet, ou `aucune` | Libellé renvoyé par la BAN pour l'adresse du scénario, vérifié au poste (par exemple `53 bis Rue de Fontenay 94300 Vincennes`). Suffixe ` ; ban_absente` si l'adresse n'existe pas dans la BAN. |
| `canal_appelant` | oui | `1` ou `2` | Canal de l'audio qui contient la voix de l'appelant. Avec la procédure recommandée (mode « dialogue »), c'est `1`. En mode « monologue » (un seul canal), c'est `1`. |
| `annotateur` | oui | identifiant `A1`, `A2`… | Personne qui a transcrit (pas de nom). |
| `relecteur` | non | identifiant, ou `aucun` | Personne qui a relu. |
| `date_annotation` | oui | `AAAA-MM-JJ` | Date de la transcription. |
| `remarques` | non | texte libre sur une ligne | Problème d'audio, écart au scénario… Aucune donnée personnelle. |

### 2.2 Corps

Chaque ligne du corps est un tour de parole :

```text
APP: texte de l'appelant
AGT: texte de la personne qui joue l'agent
NOTE: remarque de l'annotateur, ignorée par le banc
```

- `APP` : appelant (mesuré). `AGT` : agent (transcrit, non mesuré). `NOTE` : commentaire, ignoré.
- Un tour = une ligne, aussi long soit-il. Pas de ligne vide dans le corps. Pas de retour à la ligne dans un tour.
- Quand les deux parlent en même temps, on écrit les deux tours dans l'ordre où ils commencent, et on ajoute `[chevauchement]` au début du second.
- Le texte commence après `: ` (deux-points et **une** espace), sans espace finale.

## 3. Règles de transcription

### 3.1 Mots, casse et ponctuation

- **Orthographe standard** du français, avec les accents. Majuscule aux noms propres et en début de phrase (la casse n'est pas mesurée).
- **Ponctuation légère** autorisée et ignorée par le banc : `,` `.` `?` `!` `…` collés au mot qui précède, **sans espace avant** `?` et `!` (contrairement à la typographie française), pour que chaque espace sépare deux mots. Pas de guillemets, pas de deux-points, pas de point-virgule dans le texte (le deux-points est réservé au séparateur de tour).
- **Caractères interdits dans le texte** hors de leur rôle : `{` `}` `|` (balises d'entité), `[` `]` (événements), `(` `)` (hésitations), `~` (mot coupé), `#` en début de ligne.
- **Pas d'abréviation** : « rue », « avenue », « boulevard », « Saint », « Sainte », « Docteur », « Général », « Monsieur », « Madame » en toutes lettres (jamais « St », « Av. », « Dr », « M. »).
- **Mots familiers et élisions de l'oral** : on écrit la forme standard du mot prononcé (« ouais » s'écrit « ouais », « j'sais pas » s'écrit « je sais pas » ; la négation absente reste absente : on n'ajoute pas « ne »).
- **Mot mal prononcé ou faute de langue** : on écrit le mot que la personne voulait dire s'il est reconnaissable ; on écrit ce qu'elle a dit s'il s'agit d'un autre mot réel (« la chaudière a disjoncté » reste tel quel).
- **Mots étrangers et régionaux** : orthographe usuelle (« Etxeberria », « Pors-Kernoc », « plasenn »).

### 3.2 Nombres

Les nombres sont écrits **en chiffres**, dans le groupement prononcé. C'est la forme la plus utile pour comparer les adresses, les codes postaux et les numéros de téléphone.

| Dit | Écrit |
| --- | --- |
| « cinquante-trois bis » | `53 bis` |
| « quatre-vingt-quatorze trois cents » | `94300` |
| « quatre-vingt-quatorze, trois, zéro, zéro » | `94 3 0 0` |
| « zéro six, trente-neuf, quatre-vingt-dix-huit, quarante et un, vingt-sept » | `06 39 98 41 27` |
| « zéro six trois neuf neuf huit… » (chiffre par chiffre) | `0 6 3 9 9 8` (un chiffre par mot) |
| « quatorze heures trente » | `14 heures 30` |
| « zéro virgule cinq bar » | `0,5 bar` (virgule décimale entre deux chiffres, sans espace) |
| « deux mille vingt-six » | `2026` |
| « le premier », « le 1er » | `premier` (ordinal en lettres) |

Exceptions :

- « un » et « une » s'écrivent **toujours en lettres**, qu'ils soient article, pronom ou nombre (« un radiateur », « il y en a une », « une heure »), car l'oral ne permet pas de les distinguer ;
- les ordinaux s'écrivent en lettres (`premier`, `deuxième étage`) ;
- les chiffres romains d'un nom de voie s'écrivent comme dans le libellé BAN (`Édouard VII`).

### 3.3 Hésitations, mots coupés, événements

| Phénomène | Notation | Compté dans les erreurs |
| --- | --- | --- |
| Hésitation, interjection sans sens (« euh », « hum », « heu », « hm ») | `(euh)`, `(hum)` : un seul mot en minuscules entre parenthèses | Non |
| Mot coupé ou commencé puis abandonné | le début du mot suivi de `~` : `Vinc~ Vincennes` | Non |
| Répétition, reprise, auto-correction | on écrit tout ce qui est dit : `le 12 non le 14` | Oui |
| Lettres épelées | majuscules séparées par des espaces : `L E F È V R E` ; « deux L » s'écrit `2 L` | Oui (une lettre = un mot) |
| Bruit, rire, toux, souffle, bip | `[bruit]`, `[rire]`, `[toux]`, `[souffle]`, `[bip]` | Non |
| Passage inaudible (un mot ou plus) | `[inaudible]` | Non, mais l'appel est signalé (voir § 6) |
| Coupure du réseau | `[coupure]` | Non |
| Paroles qui se chevauchent | `[chevauchement]` en début de tour | Non |

« ben », « bah », « bon », « alors », « voilà », « quoi » en fin de phrase sont des **mots** : ils s'écrivent sans parenthèses et comptent.

## 4. Balisage des entités

### 4.1 Syntaxe

Une entité entoure les mots qui la composent :

```text
{type|texte prononcé}
{type|texte prononcé|valeur canonique}
```

- `type` est l'un des six types du tableau ci-dessous, en minuscules.
- `texte prononcé` suit toutes les règles du § 3 (il peut contenir des hésitations, des mots coupés et de la ponctuation, mais ni accolade, ni `|`). Ces mots font partie de la transcription : retirer les balises donne le texte de référence.
- `valeur canonique` (facultative) est la valeur attendue une fois la parole comprise : chiffres collés pour un code postal ou un téléphone, nom correctement orthographié après une épellation. Elle ne fait **pas** partie de la transcription.
- Pas d'entité dans une entité. Une entité ne déborde pas d'un tour.
- Les prépositions et articles qui précèdent restent **hors** de l'entité : `à {commune|Vincennes}`, `au {commune|Plessis-Trévise|Le Plessis-Trévise}`.

### 4.2 Types

| Type | Ce qu'on balise | Valeur canonique | Exemple |
| --- | --- | --- | --- |
| `adresse` | Numéro, indice (`bis`, `ter`), type et nom de voie ; ou lieu-dit, quartier, nom de maison. Sans le code postal ni la commune. | Rarement utile : la vérité terrain complète de l'adresse est le champ d'en-tête `adresse_attendue` | `{adresse|53 bis, rue de Fontenay}` |
| `cp` | Code postal dit | 5 chiffres collés | `{cp|94 300|94300}` |
| `commune` | Nom de la commune (ou de l'île, du quartier administratif) | Nom officiel si la forme dite diffère | `l'{commune|île de Batz|Île-de-Batz}` |
| `nom` | Nom de famille (et prénom s'il est dit avec) d'une personne, sans la civilité ; nom de société | Orthographe correcte, surtout après épellation | `Madame {nom|Lefèvre}` ; `{nom|L E F È V R E|Lefèvre}` |
| `tel` | Numéro de téléphone dit | Chiffres collés (10 chiffres) | `{tel|06 39 98 41 27|0639984127}` |
| `metier` | Chaque terme du **vocabulaire courant attendu** des trois métiers ([qualification-par-metier.md](../specs/qualification-par-metier.md)), au singulier ou au pluriel, et les codes d'erreur d'appareil | Forme de la liste si la forme dite diffère | `mon {metier|cumulus}`, `{metier|F28}` |

Règles de découpe :

- Une adresse dite en plusieurs morceaux donne plusieurs entités `adresse` dans le même tour ou dans des tours successifs (« au 53… bis, rue de Fontenay » : `au {adresse|53} (euh) {adresse|bis, rue de Fontenay}`). Le banc les réunit dans l'ordre et compare le tout à `adresse_attendue` (sans le code postal ni la commune, comparés à part).
- Une auto-correction reste dans l'entité si elle porte sur l'entité : `{tel|06 39 98 41 72 non 27|0639984127}`. La valeur canonique est la valeur finale.
- Un terme `metier` composé est balisé en entier : `{metier|disjoncteur différentiel}`, `{metier|ballon d'eau chaude}`. On balise chaque occurrence.
- Les mots « gaz », « fumée », « feu » ne sont pas des entités : l'urgence se note dans l'en-tête.

## 5. Grammaire et lecture par un programme

### 5.1 Grammaire (EBNF)

```ebnf
fichier        = entete , ligne_vide , corps ;
entete         = ligne_entete , { ligne_entete } ;
ligne_entete   = "#" , cle , ": " , valeur , FIN ;
cle            = minuscule , { minuscule | "_" } ;
valeur         = caractere_non_fin , { caractere_non_fin } ;
ligne_vide     = FIN ;
corps          = tour , { tour } ;                       (* le fichier se termine par le FIN du dernier tour *)
tour           = locuteur , ": " , texte , FIN ;
locuteur       = "APP" | "AGT" | "NOTE" ;
texte          = segment , { " " , segment } ;
segment        = [ elision ] , entite , [ ponctuation ] | unite ;
elision        = lettre , { lettre } , "'" ;             (* l' d' qu' collé à l'entité *)
entite         = "{" , type , "|" , contenu , [ "|" , valeur_canon ] , "}" ;
type           = "adresse" | "cp" | "commune" | "nom" | "tel" | "metier" ;
contenu        = unite , { " " , unite } ;
valeur_canon   = caractere_libre , { caractere_libre } ;
unite          = mot | hesitation | evenement | mot_coupe ;
mot            = ( nombre_decimal | lettres_mot ) , [ ponctuation ] ;
nombre_decimal = chiffre , { chiffre } , "," , chiffre , { chiffre } ;
lettres_mot    = car_mot , { car_mot } ;
car_mot        = lettre | chiffre | "'" | "-" ;
mot_coupe      = lettres_mot , "~" ;
hesitation     = "(" , minuscule , { minuscule } , ")" ;
evenement      = "[" , nom_evenement , "]" ;
nom_evenement  = "bruit" | "rire" | "toux" | "souffle" | "bip" | "inaudible" | "coupure" | "chevauchement" ;
ponctuation    = "," | "." | "?" | "!" | "…" ;
lettre         = (* toute lettre Unicode, majuscule ou minuscule, accentuée ou non : catégories L* *) ;
minuscule      = (* toute lettre Unicode minuscule, accentuée ou non : catégorie Ll *) ;
chiffre        = "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9" ;
caractere_non_fin = (* tout caractère sauf FIN *) ;
caractere_libre   = (* tout caractère sauf FIN, "{", "}" et "|" *) ;
FIN            = "\n" ;
```

Une espace (une seule, U+0020) sépare toujours deux segments ; une ponctuation est collée au mot ou à l'entité qui précède, et `…` n'est jamais un mot à lui seul. La virgule n'est permise à l'intérieur d'un mot que dans un nombre décimal (`0,5`) ; partout ailleurs, elle est une ponctuation finale. `elision` couvre une élision collée à une entité (`l'{commune|île de Batz|Île-de-Batz}`, `d'{nom|Ormesson}`) : c'est le seul cas où une entité n'est pas précédée d'une espace. `minuscule` s'applique aux clés d'en-tête (où seules `a`-`z` sont utilisées) et aux hésitations (`(euh)`).

### 5.2 Algorithme de lecture recommandé (pour `P0-04`)

1. Lire en UTF-8 ; refuser un BOM ou un `\r`.
2. Lire l'en-tête jusqu'à la première ligne vide : chaque ligne doit correspondre à `^#([a-z_]+): (.+)$` ; vérifier les clés obligatoires, l'unicité et les valeurs autorisées (§ 2.1).
3. Chaque ligne suivante doit correspondre à `^(APP|AGT|NOTE): (\S.*\S|\S)$`. Ignorer `NOTE`.
4. Extraire les entités avec l'expression `\{(adresse|cp|commune|nom|tel|metier)\|([^{}|\n]+?)(?:\|([^{}|\n]+))?\}`. Après extraction, il ne doit plus rester ni `{`, ni `}`, ni `|` : sinon le fichier est invalide.
5. Remplacer chaque entité par son texte prononcé, en mémorisant la position (rang du premier et du dernier mot) de chaque entité dans le tour.
6. Découper le texte du tour sur les espaces ; retirer la ponctuation finale de chaque mot (une virgule entre deux chiffres, comme dans `0,5`, reste dans le mot) ; chaque mot restant doit correspondre à `^(\d+,\d+|[\w'-]+)$` (en Unicode, sans `_`) ; retirer les jetons `(…)`, `[…]` et `…~` du calcul des erreurs (en les comptant à part).
7. Le texte de référence d'un appel est la suite des mots des tours `APP` du canal `canal_appelant`.

Un fichier qui ne passe pas ces étapes est **invalide** : le banc s'arrête et nomme le fichier et la ligne, il ne corrige pas en silence.

### 5.3 Normalisation pour le calcul du taux d'erreur (proposition pour `P0-04`)

Appliquée **de la même façon** à la référence et à la transcription du fournisseur, avant l'alignement : minuscules ; accents conservés ; « œ » et « æ » développés ; apostrophes typographiques remplacées par `'`, puis coupure après l'apostrophe (`j'ai` donne `j'` et `ai`) ; traits d'union remplacés par une espace ; nombres écrits en lettres dans la transcription du fournisseur convertis en chiffres (sauf « un » et « une ») ; ponctuation retirée. `P0-04` documente la règle exacte qu'il retient dans `docs/resultats/banc-stt/FORMAT.md`, avec des tests.

## 6. Contrôles avant d'utiliser une référence

- Le fichier passe la lecture du § 5.2.
- Chaque scénario qui prévoit une adresse a au moins une entité `adresse` et une entité `commune` dans un tour `APP` (sinon, `remarques` explique que l'appelant ne l'a pas donnée).
- `adresse_attendue` a été vérifiée sur la BAN (pas recopiée du scénario sans vérification).
- Un appel qui contient plus de trois `[inaudible]` ou une `[coupure]` de plus de quelques secondes est gardé mais marqué `inexploitable_partiel` dans la colonne `notes` du manifeste : le banc le compte à part.
- Aucune donnée personnelle réelle : pas de vrai nom, de vrai numéro ni de vraie adresse ; si une personne enregistrée a donné une vraie information par erreur, l'enregistrement est supprimé et refait (voir [consentement](consentement.md#règles-appliquées-par-le-fondateur)).

## 7. Vocabulaire des conditions

Le champ `conditions` du scénario et du manifeste est une suite de codes séparés par `+`, sans espace. Le manifeste note les conditions **réelles** de l'enregistrement.

| Code | Situation |
| --- | --- |
| `calme` | Intérieur calme, téléphone à l'oreille |
| `haut-parleur` | Téléphone posé, en haut-parleur |
| `kit-mains-libres` | Kit mains libres ou oreillettes Bluetooth |
| `voiture` | Dans une voiture qui roule (moteur, route) |
| `rue` | Dehors, circulation et passants |
| `vent` | Vent dans le micro |
| `exterieur` | Dehors, sans circulation (jardin, cour) |
| `chantier` | Bruit de chantier (perceuse, marteau, disqueuse, bétonnière), réel ou diffusé |
| `machine` | Appareil bruyant proche (groupe de pompe à chaleur, ventilation) |
| `bruit-eau` | Eau qui coule près du téléphone |
| `tv` | Télévision ou radio en fond |
| `enfants-fond` | Bande-son de jeux d'enfants (jamais une vraie voix d'enfant) |
| `bureau` | Open space, voix et claviers en fond |
| `cage-escalier` | Écho de cage d'escalier ou de couloir |
| `alarme-fond` | Bip ou sirène d'alarme diffusé en fond |
| `mauvaise-couverture` | Réseau faible, coupures ou voix hachée |

Un nouveau code s'ajoute dans ce tableau avant d'être utilisé.
