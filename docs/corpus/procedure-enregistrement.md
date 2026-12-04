# Procédure d'enregistrement du corpus

Cette procédure permet au fondateur d'enregistrer les appels du corpus (tâche `H-04`) **sur un vrai réseau téléphonique, à 8 kHz**, sans écrire de code. Elle compare trois options, en recommande une, puis donne les étapes, le format des fichiers, le nommage, le stockage hors du dépôt et le coût.

Documents liés : [scénarios](scenarios.md) · [guide d'annotation](guide-annotation.md) · [consentement](consentement.md) · [modèle de manifeste](../../bench/corpus_template/).

**Vérification des étapes et des prix : 2026-12-04**, depuis la session cloud, sur la documentation en ligne citée à la fin. Les écrans de la console peuvent changer de nom : les étapes donnent le chemin documenté à cette date.

---

## Ce qu'il faut obtenir

- Un appel passé **depuis un vrai téléphone, sur un vrai réseau** (mobile de préférence, opérateurs variés : les cartes SIM de `H-03` servent aussi ici), reçu par un numéro de téléphone public : l'audio subit les mêmes codecs et la même bande passante que les appels de production.
- Un fichier **WAV PCM à 8 kHz** (bande téléphonique), sans compression avec perte.
- La **voix de l'appelant isolée sur un canal**, pour que le banc ne mesure qu'elle.
- Aucune voix enregistrée sans [consentement](consentement.md) signé, et aucun fichier dans le dépôt.

## Comparaison des options

| | **A. Twilio : numéro + TwiML Bin** (recommandée) | **B. OVHcloud : ligne VoIP + Contact Center Solution** | **C. Logiciel de téléphonie (softphone) qui enregistre, sur une ligne SIP** |
| --- | --- | --- | --- |
| Code à écrire | Aucun : quelques lignes de TwiML collées dans la console | Aucun : configuration dans l'espace client | Aucun |
| Vrai réseau téléphonique | Oui (numéro français, appel depuis un mobile) | Oui (numéro OVHcloud, par exemple le 09 de `H-02`) | Oui (ligne SIP OVHcloud) |
| Format | WAV par défaut (MP3 en ajoutant `.mp3` à l'URL) ; WAV à 128 kbit/s, soit 8 kHz × 16 bits sur un canal (déduit du débit, à contrôler à la réception) ; enregistrement **à deux canaux** possible : appelant sur le canal 1 | **Non documenté** dans le guide OVHcloud | MP3 selon un message de la communauté OVHcloud (logiciel Bria, 2019) ; non documenté pour Linphone : **compression avec perte, à éviter** |
| Isolation de la voix de l'appelant | Oui, mode « dialogue » à deux canaux | Non documenté | Non |
| Démarrage | Automatique à chaque appel | Automatique sur la file d'appels | **Manuel**, bouton à chaque appel |
| Message imposé à l'appelant | Aucun (on choisit sa phrase) | Message d'avertissement d'OVHcloud, **ni modifiable ni supprimable** tant que l'enregistrement est actif | Aucun |
| Conservation chez le fournisseur | Jusqu'à suppression (suppression en masse dans la console) | 60 jours, puis suppression automatique | Fichier local seulement |
| Hébergement | Twilio (société américaine) : enregistrements stockés dans la région qui traite l'appel, **États-Unis (US1) par défaut** ; un numéro peut être routé vers une région hors des États-Unis (Irlande, IE1), disponibilité de l'enregistrement à confirmer | OVHcloud (France) | Poste du fondateur |
| Maturité | Produit documenté | Offre **en bêta** selon OVHcloud ; l'ancienne option d'enregistrement par ligne a été arrêtée (2019) | Fonction de confort du logiciel |
| Justificatifs | Pièce d'identité et adresse en France (« Regulatory Bundle ») | Ceux de la commande `H-02` | Ceux de la ligne |
| Coût pour 50 appels de 3 min | **environ 5 à 11 $** (jusqu'à 29 $ au pire tarif, voir [Coût](#coût-estimé)) | Ligne dès 0,99 € HT/mois ; prix de la Contact Center Solution non trouvé | Prix de la ligne |

**Recommandation : option A, Twilio, en mode « dialogue ».** C'est la seule option documentée qui donne un WAV à 8 kHz sans perte, avec la voix de l'appelant isolée sur son canal, sans manipulation à chaque appel et sans message imposé. Le coût est de quelques dollars. L'option B sera à reconsidérer si OVHcloud documente le format et sort l'offre de la bêta : elle a l'avantage d'un hébergement en France.

**Point RGPD à valider par le fondateur** : Twilio est une société américaine. Selon sa documentation « Understanding Twilio Regions », les données d'un appel (dont l'enregistrement) sont stockées dans la région qui traite l'appel, et **par défaut dans la région US1 (États-Unis)** ; chaque numéro peut être configuré pour que ses appels entrants soient traités dans une autre région, et Twilio ne garantit pas encore que toutes les données restent dans la région choisie. Mesures prises : le [formulaire de consentement](consentement.md) dit explicitement que la voix peut être traitée hors de l'Union européenne, les appels ne contiennent aucune donnée réelle (noms, numéros et adresses fictifs), et chaque enregistrement est **supprimé de Twilio le jour même** après téléchargement (7 jours au plus). L'invariant 4 demande des fournisseurs dans l'UE quand c'est possible : **au moment de `H-04`, essayer d'abord de router le numéro vers la région Irlande (IE1)** (tutoriel Twilio « Route a phone number's incoming calls to a non-US Region », lié depuis la même page) et vérifier qu'un appel de test y est bien enregistré et téléchargeable ; si ce n'est pas possible, rester en US1 avec les mesures ci-dessus. L'option européenne B n'est pas utilisable aujourd'hui (format non documenté, bêta). Si le fondateur refuse tout transfert, il prend l'option B et contrôle lui-même le format des premiers fichiers.

Option écartée : une application d'enregistrement d'appels sur le téléphone de l'appelant. Elle capte souvent le micro plutôt que la ligne, Android la restreint selon les versions, et le fichier n'a pas traversé le réseau dans le bon sens.

---

## 1. Ouvrir le compte et le numéro Twilio (1 h, puis délai de validation)

1. Créer un compte sur [twilio.com/try-twilio](https://www.twilio.com/try-twilio) avec l'adresse e-mail du projet.
2. **Passer en compte payant** (« Upgrade ») depuis la console : l'enregistrement des appels entrants n'est pas disponible en période d'essai selon l'aide Twilio, et un compte d'essai ne peut appeler que des numéros vérifiés. Le montant minimal de la première recharge est affiché à cette étape (non relevé ici).
3. **Constituer le dossier réglementaire** (« Regulatory Bundle ») pour un numéro local français : page [console/phone-numbers/regulatory-compliance/bundles/create](https://www.twilio.com/console/phone-numbers/regulatory-compliance/bundles/create) (menu **Phone Numbers > Regulatory Compliance > Bundles**). Champs, d'après l'article Twilio de 2020 (la console a pu changer) : **Phone number's country** = France, **Type of phone number** = Local, **Next** ; utilisateur **Individual** (ou **Business** avec Kbis si la structure existe) ; **Add Individual Information** (prénom, nom) ; **Upload supporting documents** ; **Submit for review**. Pièces pour un particulier : pièce d'identité (carte d'identité, passeport ou titre de séjour) et justificatif d'**adresse en France** (facture de télécoms, d'électricité ou d'eau, avis d'impôt, quittance de loyer) ; une boîte postale n'est pas acceptée. Délai : « jusqu'à trois jours » selon Twilio (2020) ; la page des exigences actuelle ne donne pas de délai.
4. **Acheter un numéro** : menu **Numbers & senders**, **Set up a new phone number** (libellés de la documentation des TwiML Bins), pays France, capacité « Voice », type « Local » (01 à 05), en l'associant au dossier validé. Prix : 1,35 $ par mois.

## 2. Préparer les scénarios (30 min)

1. Pour chaque scénario de [scenarios.md](scenarios.md), chercher le « Libellé BAN attendu » sur [adresse.data.gouv.fr](https://adresse.data.gouv.fr/) et recopier le libellé exact renvoyé (il servira de champ `adresse_attendue`). Suivre la règle de [scenarios.md](scenarios.md#sources-des-adresses) si l'adresse n'existe pas.
2. Faire signer le [formulaire de consentement](consentement.md) à chaque personne enregistrée **avant** son premier appel, et lui attribuer un pseudonyme (`L01`, `L02`…).
3. Répartir les scénarios entre les voix disponibles, en variant accents, âges, opérateurs et conditions. Donner à chacun la fiche de son scénario (texte guide), à lire une fois puis à poser.
4. Préparer les bruits de fond qui ne peuvent pas être réels (chantier, télévision, alarme, jeux d'enfants) : une bande-son libre de droits diffusée par une enceinte près du téléphone.

## 3. Créer le TwiML Bin et le relier au numéro (15 min)

Chemin documenté par Twilio (page « Getting started with TwiML Bins ») : console, section **Developer tools > TwiML Bins**, **Create new TwiML Bin** (ou **+** s'il en existe déjà), un nom (« Friendly Name »), le TwiML ci-dessous, vérifier le message de validation, **Create** ; puis **Numbers & senders**, ouvrir le numéro, onglet **Configuration**, section **Voice & Fax**, liste **A Call Comes In** : choisir **TwiML**, puis le bin dans **Select a TwiML Bin**, **Save**.

### Mode « dialogue » (recommandé)

L'appel est transféré sur le téléphone du fondateur, qui joue l'agent. L'enregistrement commence au décroché, sur **deux canaux** : l'appelant sur le **canal 1** (appel parent, selon la documentation de `<Dial>`), le fondateur sur le canal 2.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Say language="fr-FR">Appel de test du projet. Cet appel est enregistré.</Say>
  <Dial record="record-from-answer-dual" timeLimit="600" callerId="+33XXXXXXXXX">
    <Number>+33YYYYYYYYY</Number>
  </Dial>
</Response>
```

- `+33XXXXXXXXX` : le numéro Twilio lui-même, au format international. Il est présenté sur le téléphone du fondateur ; on ne fait pas présenter le numéro de l'appelant, que l'authentification des numéros (MAN) peut bloquer sur un appel relayé.
- `+33YYYYYYYYY` : le portable du fondateur. Il n'est pas présenté à l'appelant.
- `timeLimit="600"` coupe l'appel à 10 minutes, par sécurité.
- La phrase `<Say>` n'est pas enregistrée (l'enregistrement commence au décroché du fondateur).

### Mode « monologue » (repli, sans second téléphone)

L'appelant parle seul après un bip, comme sur une messagerie. Moins naturel (pas de questions de l'agent), mais moins cher et faisable sans le fondateur. Un seul canal.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Response>
  <Say language="fr-FR">Appel de test du projet, il est enregistré. Après le bip, présentez votre demande comme à un standard, avec votre adresse, votre nom et votre numéro. Raccrochez à la fin.</Say>
  <Record maxLength="300" timeout="0" playBeep="true" trim="do-not-trim"/>
</Response>
```

- `maxLength="300"` : 5 minutes au plus. `timeout="0"` : un silence ne coupe pas l'enregistrement (la personne peut chercher ses mots). `trim="do-not-trim"` garde les silences du début et de la fin.
- Appuyer sur une touche du clavier arrête l'enregistrement (comportement par défaut de `<Record>`) : le dire aux personnes enregistrées.

## 4. Enregistrer (5 min par appel)

1. La personne enregistrée appelle le numéro Twilio **depuis un téléphone mobile** (sa ligne, ou une SIM de test `H-03` pour varier les opérateurs), dans les conditions du scénario (voiture à l'arrêt moteur tournant pour un essai, haut-parleur, dehors…). **Jamais au volant en conduisant** : le code `voiture` s'enregistre passager ou à l'arrêt.
2. En mode dialogue, le fondateur décroche et joue l'agent : annonce, puis questions du [parcours d'appel](../specs/parcours-appel.md) dans l'ordre naturel, sans souffler les réponses. Pour un scénario d'urgence, il répond « Je note, je préviens l'artisan » et termine. **Personne ne compose de numéro d'urgence.**
3. Un appel = un scénario. Si l'appel rate (fou rire, coupure, mauvais scénario), on raccroche et on refait un appel : le raté est supprimé, il ne reçoit pas d'identifiant.
4. Noter tout de suite dans le manifeste de travail : identifiant d'appel, scénario, locuteur, opérateur, terminal, conditions réelles.
5. Variante utile après `H-02` et `H-05` : pour 5 appels au moins, l'appelant compose le **portable d'un testeur** dont le renvoi sur non-réponse pointe vers le numéro Twilio. L'audio traverse alors le même chemin que les appels de production (renvoi opérateur). Le noter dans `notes` (`via_renvoi`).

## 5. Nommer et stocker hors du dépôt

Récupération (chaque jour d'enregistrement) :

1. Console, **Monitor > Logs > Voice > Call recordings** (chemin de la documentation de la ressource Recording) : ouvrir chaque enregistrement et le **télécharger en WAV** (format par défaut). Ne pas prendre le MP3.
2. **Contrôler le format** de chaque fichier au poste, par exemple avec `ffprobe -hide_banner C001.wav` (ou `soxi C001.wav`) : attendu **8000 Hz, PCM 16 bits, 2 canaux** en mode dialogue (1 en monologue). Reporter la fréquence et le nombre de canaux mesurés dans le manifeste. Si la fréquence n'est pas 8000 Hz, le noter : `P0-04` rééchantillonne de façon contrôlée, il ne faut pas convertir à la main.
3. **Supprimer l'enregistrement chez Twilio** dès que le fichier est contrôlé (même page, suppression en masse possible). Twilio garde ensuite les métadonnées 40 jours, sans l'audio.

Nommage :

- `C001.wav`, `C002.wav`… : un identifiant d'appel séquentiel, **sans nom, date ni numéro de la personne** dans le nom du fichier. La référence annotée porte le même identifiant (`C001.ref.txt`).
- Le lien appel → scénario → pseudonyme de locuteur est dans le manifeste ; le lien pseudonyme → personne n'est que sur le formulaire de consentement.

Stockage :

```text
~/corpus-standard-artisan/        ← hors du clone du dépôt, sur un disque chiffré
├── manifest.csv                  ← même colonnes que bench/corpus_template/manifest.csv
├── audio/C001.wav …
└── references/C001.ref.txt …
```

- Disque ou dossier **chiffré** (FileVault, BitLocker, LUKS, ou conteneur VeraCrypt). Une seule sauvegarde, chiffrée, sur un support externe. Pas de synchronisation vers un service de stockage en ligne, pas d'envoi par e-mail ou messagerie.
- **Jamais dans le dépôt**, ni dans un sous-dossier du clone, ni dans une session d'agent cloud : le banc (`P0-05`) s'exécute sur le poste local, en pointant vers ce dossier.
- Les formulaires de consentement signés sont rangés **à part** (dossier papier ou autre dossier chiffré), pas avec l'audio.

## 6. Annoter

Suivre le [guide d'annotation](guide-annotation.md) : une référence `ref/1` par appel, transcrite à l'écoute, puis relue. Compter environ 5 à 10 minutes d'annotation par minute d'audio.

## 7. Fin de la phase 0

À la revue de la porte 0 (`P0-08`), supprimer l'audio, les références et le manifeste de travail, sauf pour les personnes qui ont accepté une conservation plus longue sur leur formulaire (voir [consentement](consentement.md#règles-appliquées-par-le-fondateur)). Les agrégats anonymes du banc (taux d'erreur, latences) restent dans le dépôt.

---

## Coût estimé

Tarifs Twilio France relevés le 2026-12-04 (page datée d'octobre 2026, en dollars, hors taxes) : numéro local 1,35 $/mois ; appel entrant sur numéro local 0,0100 $/min ; appel sortant vers un mobile français 0,0404 $/min depuis l'Espace économique européen, 0,1603 $/min dans le détail par réseau (Bouygues, Free, Orange, SFR) ; enregistrement 0,0025 $/min ; stockage 0,0005 $/min par mois (négligeable si l'on supprime le jour même).

Hypothèse : 50 appels de 3 minutes (150 min), numéro gardé 2 mois.

| Poste | Mode dialogue | Mode monologue |
| --- | --- | --- |
| Numéro (2 mois) | 2,70 $ | 2,70 $ |
| Appels entrants (150 min) | 1,50 $ | 1,50 $ |
| Transfert vers le portable du fondateur (150 min) | 6,06 $ (0,0404 $/min) à 24,05 $ (0,1603 $/min) | — |
| Enregistrement (150 min) | 0,38 $ | 0,38 $ |
| **Total** | **environ 11 $ (29 $ au pire)** | **environ 5 $** |

Pour l'objectif de 200 appels, multiplier les postes à la minute par 4 : environ 35 $ (dialogue, tarif bas) à 105 $ (tarif haut). Côté appelant, l'appel vers un numéro fixe français est inclus dans la plupart des forfaits mobiles. Il faut ajouter la recharge minimale du compte Twilio, non relevée.

## Sources consultées le 2026-12-04

- Twilio, [« Getting started with TwiML Bins »](https://www.twilio.com/docs/serverless/twiml-bins/getting-started) : création d'un bin, liaison à « A call comes in », limites de l'essai.
- Twilio, [TwiML `<Record>`](https://www.twilio.com/docs/voice/twiml/record) : attributs `maxLength`, `timeout`, `playBeep`, `trim`, `finishOnKey` ; WAV par défaut, MP3 avec `.mp3` ; un seul canal.
- Twilio, [TwiML `<Dial>`](https://www.twilio.com/docs/voice/twiml/dial) : valeurs de `record` dont `record-from-answer-dual` ; appel parent (appelant) toujours sur le premier canal ; `timeLimit`, `callerId`.
- Twilio, [ressource Recording](https://www.twilio.com/docs/voice/api/recording) : WAV à 128 kbit/s, MP3 à 32 kbit/s ; suppression dans la console (Monitor > Logs > Voice > Call recordings) ou par l'API ; métadonnées gardées 40 jours.
- Twilio, [« Understanding Twilio Regions »](https://www.twilio.com/docs/global-infrastructure/understanding-twilio-regions) : données stockées dans la région qui traite la charge, US1 par défaut ; routage des appels entrants d'un numéro vers une région hors des États-Unis ; pas de garantie complète de résidence pendant le déploiement initial.
- Twilio, [« Recording Incoming Twilio Voice Calls »](https://support.twilio.com/hc/en-us/articles/360010317333-Recording-Incoming-Twilio-Voice-Calls) : enregistrement des appels entrants non disponible en essai.
- Twilio, [« Le Regulatory Bundle en France »](https://www.twilio.com/fr/blog/regulatory-bundle-twilio-france) (15/12/2020) : page de création du dossier, champs du formulaire, pièces, validation manuelle jusqu'à trois jours.
- Twilio, [tarifs Voice France](https://www.twilio.com/en-us/voice/pricing/fr) (octobre 2026) et [exigences réglementaires France](https://www.twilio.com/en-us/guidelines/fr/regulatory).
- OVHcloud, [« Configurer un Contact Center Solution »](https://docs.ovhcloud.com/en/guides/web-cloud/phone-and-fax/voip/contact-center-solution) : onglet Consultation > Enregistrements, case « Enregistrement des appels », message d'avertissement imposé, conservation 60 jours, offre en bêta, format non indiqué.
- Communauté OVHcloud, [« VoIP ligne OVH enregistrement des conversations »](https://community.ovhcloud.com/t/voip-ligne-ovh-enregistrement-des-conversations/52575) (messages de 2016 à 2020) : fin de l'option bêta d'enregistrement par ligne (octobre 2019), renvoi vers la Contact Center Solution ; enregistrement MP3 par le logiciel Bria.
- OVHcloud, [« Forfait VoIP Découverte »](https://www.ovhcloud.com/fr/phone/voip/decouverte/) (dès 0,99 € HT/mois, sans engagement) et [« Utiliser une ligne SIP OVHcloud sur Linphone »](https://docs.ovhcloud.com/fr/guides/web-cloud/phone-and-fax/voip/register-sip-softphone-linphone) (mise à jour du 21/07/2026, ne traite pas de l'enregistrement d'appels).
