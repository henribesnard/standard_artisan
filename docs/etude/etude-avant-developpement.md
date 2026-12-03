# Standard artisan — Étude avant développement

Dec 3, 2026 · @hounwanou

## Verdict avant développement

**C'est techniquement faisable et peu coûteux à faire tourner : environ 0,03 à 0,04 $ par minute en passant uniquement par des API (estimation).** Le rapport donne un score de 3,00/5 : à surveiller.

Le principal risque n'est pas l'IA. Ce sont quatre points de friction concrets :

1. **La fiabilité du renvoi d'appel conditionnel chez les opérateurs.** Les codes varient, Orange bloque autour de 20 s, l'iPhone n'a pas de menu pour ce réglage, et la messagerie vocale est écrasée.
2. **La qualité de la transcription en français au téléphone.** Il n'existe aucun benchmark indépendant de Voxtral 3 sur de l'audio téléphonique à 8 kHz.
3. **L'absence d'API chez les logiciels de devis du BTP.** Obat, Tolteck et Batappli n'en publient pas.
4. **La gestion des urgences gaz et électricité.**

Trois changements par rapport à l'hypothèse de départ :

- **L'offre téléphonie de Voxtral 3 (0,04 $/min, SIP) est réservée aux contrats entreprise.** Les modèles sont en préversion et leurs poids ne sont pas publiés. La stack doit donc assembler elle-même SIP, LiveKit, la transcription et la synthèse vocale, avec plusieurs fournisseurs interchangeables.
- **Le plan de numérotation 2026 de l'Arcep interdit d'afficher le 06 de l'artisan** lors des rappels envoyés depuis la plateforme.
- **La directive 2024/2853 fait du logiciel un « produit ».** Les logiciels mis sur le marché après le 09/12/2026 relèvent de la responsabilité sans faute en cas de défaut.

**Trois tests à faire avant de coder :**

1. un banc d'essai de transcription en français à 8 kHz comparant Voxtral 3, Gladia et Deepgram ;
2. une matrice de tests du renvoi d'appel sur les 4 opérateurs, iOS, Android et un opérateur virtuel (MVNO) ;
3. un rendez-vous de partenariat avec Obat, Tolteck et Extrabat.

*Méthode : recherches faites uniquement avec WebSearch. WebFetch est bloqué dans cet environnement, donc aucune page n'a été lue en entier. Les mentions « (estimation) » et « non vérifié » sont à confirmer.*

## Périmètre fonctionnel

**Parcours d'un appel**

1. Le client appelle le 06 de l'artisan. Après 20 à 30 s sans réponse, ou si la ligne est occupée, l'appel est renvoyé vers le numéro 09 de la plateforme.
2. L'agent se présente dès la première phrase : « Assistant virtuel de l'entreprise Dupont Plomberie ». C'est imposé par l'AI Act, et selon Upfirst cela réduit aussi les raccrochages d'environ 20 %.
3. **Détection d'urgence.** Une règle déterministe repère des mots-clés (gaz, odeur, CO, fumée, étincelles, eau dans le tableau électrique) et déclenche un script fixe. Le modèle de langage n'intervient pas à cette étape.
4. **Qualification de la demande :** type de travaux, niveau d'urgence, adresse (vérifiée dans la Base Adresse Nationale), nom, rappel des informations, créneaux souhaités.
5. **Prise de rendez-vous pour le devis** dans l'agenda de l'artisan, ou proposition d'un créneau « à confirmer ».
6. **SMS au client :** récapitulatif et lien pour envoyer des photos.
7. **Fiche envoyée à l'artisan** par SMS, e-mail et application, et transmise à son logiciel de devis si une API le permet.
8. **Récapitulatif quotidien** : appels sauvés et rendez-vous posés.

**Hors périmètre de la V1**

- Prospection par appels sortants : interdite sans consentement préalable depuis le 11/08/2026, et totalement interdite pour la rénovation énergétique.
- Encaissement.
- Rédaction du devis.
- Portage du numéro de l'artisan.

**Indicateur clé :** la part d'appels qualifiés exploitables (fiche complète et rendez-vous posé) parmi les appels légitimes. Objectif : 50 à 65 % (estimation). Chez les petites entreprises, 45,8 % des appels ne sont pas des prospects (NextPhone).

## Architecture technique

| Couche | Choix recommandé | Alternative / plan B |
| --- | --- | --- |
| Numéro et trunk SIP | Numéro 09 ou géographique chez un opérateur français qui assure l'authentification des numéros (MAN) : OVHcloud (trunk à 4 € HT/mois par canal) ou Twilio (1,35 $/mois, 0,010 $/min en entrant) | Telnyx (à partir de 1 $/mois) |
| Orchestration | **LiveKit Agents** (Apache-2.0) : SIP natif, DTMF, transfert, interruption de l'agent par la voix | Pipecat (BSD-2) |
| Transcription | Voxtral Mini Transcribe Realtime 3 (0,008 $/min, latence réglable) | **Gladia Solaria-3** (français, données téléphoniques), Deepgram Nova-3, Kyutai en open source |
| Modèle de langage | Mistral Small 4 (0,15 $ / 0,60 $ par million de tokens, poids ouverts Apache 2.0) | Auto-hébergement plus tard |
| Synthèse vocale | Voxtral TTS 3 (13 $ par million de caractères), avec une voix française à configurer | ElevenLabs Flash, Cartesia Sonic 3 |
| Back-office | Postgres, API, application web de l'artisan, hébergement dans l'UE | — |

**Latence visée :** 600 à 900 ms au p50 et moins de 1,5 s au p95, téléphonie comprise (estimation).

La détection de fin de tour de parole est le principal goulot. Dans une étude sur LiveKit, 31 % des réponses ont attendu le maximum de 2,5 s. Parades :

- régler la détection d'activité vocale ;
- prévoir des phrases d'attente (« je note… ») ;
- surveiller p50 et p95 en continu.

**Coût par minute (estimation)**

| Poste | Coût |
| --- | --- |
| SIP entrant | 0,010 $ |
| Transcription | 0,008 $ |
| Synthèse vocale | environ 0,007 $ |
| Modèle de langage | environ 0,002 $ |
| LiveKit Cloud | environ 0,01 $ |
| **Total** | **0,03 à 0,04 $/min** |

Pour 100 appels de 2,5 minutes, cela représente **environ 10 $ par artisan et par mois**, SMS en plus.

L'auto-hébergement sur GPU (une L40S coûte environ 1 150 $ par mois en continu) ne devient rentable qu'au-delà d'environ 30 000 minutes par mois.

LiveKit Cloud limite le nombre d'appels simultanés (5 en offre Build, 20 en offre Ship) : passer à l'auto-hébergement de LiveKit dès les premiers dizaines de clients.

## Téléphonie et renvoi d'appel

**Codes GSM** (communs à tous les opérateurs) :

| Code | Effet |
| --- | --- |
| `**61*N°**30#` | Renvoi si pas de réponse, avec le délai en secondes |
| `**67*N°#` | Renvoi si occupé |
| `**62*N°#` | Renvoi si injoignable |
| `*#61#` | Vérifier l'état du renvoi |
| `##61#` | Annuler le renvoi |
| `**004*N°#` | Active les trois renvois en une fois (non vérifié) |

**Délai avant renvoi :** 30 s au maximum. Il serait fixé à environ 20 s chez Orange et Sosh, et Free ne publie pas de valeur (Selectra, 09/2026).

**Coût pour l'artisan :** l'appel renvoyé est facturé selon la destination. Avec un forfait illimité vers fixes et mobiles, le renvoi vers un 09 est probablement gratuit (estimation). Sur une ligne Freebox, il coûte 0,05 €/min.

**Limites à gérer**

- iOS ne propose que le renvoi inconditionnel : il faut composer le code.
- Le double appel peut empêcher le renvoi « si occupé ».
- Certains opérateurs virtuels (MVNO) et la VoLTE posent des problèmes (estimation).
- **Le renvoi remplace la messagerie vocale de l'artisan.**

**Parade :** un assistant d'activation par opérateur.

- Il génère un lien `tel:` avec le bon code.
- Il passe un appel de test automatique et vérifie le résultat avec `*#61#`.
- Il lance un diagnostic quotidien.
- La plateforme fournit une messagerie de secours.

**Contraintes de l'Arcep**

- **Plan de numérotation** (décision 2025-2215, en vigueur au 01/01/2026) :
  - interdiction d'afficher un numéro mobile délégué ;
  - pour afficher le 01 à 05 de l'artisan, il faut un numéro polyvalent vérifié et l'authentification MAN ;
  - les usages non interpersonnels doivent passer par des numéros 09 « plateformes ».
- **MAN** (loi Naegelen) : généralisé depuis 2024-2025, avec des règles anti-usurpation renforcées depuis le 01/01/2026. **Les rappels doivent partir d'un numéro attribué à la plateforme, chez un opérateur qui pratique le MAN.**
- **Justificatifs :** Kbis et pièce d'identité. Un numéro géographique exige une adresse dans la zone de l'indicatif (Twilio).
- **Portabilité :** ne pas porter le numéro de l'artisan au départ. Le renvoi est réversible et rassure.

## Voix et IA

**Voxtral 3** (sorti le 20/10/2026)

- Taux d'erreur de 5,7 % sur FLEURS à 2,4 s de latence, et de 7,4 % à 240 ms. Ce sont les chiffres de Mistral, sur 35 langues.
- **Aucun benchmark indépendant en français ni sur la téléphonie.** Un commentaire isolé sur Hacker News le trouve « pas le meilleur en français ».
- Rien n'a été publié sur les accents, le bruit de chantier ou les adresses.
- Plugin LiveKit `livekit-plugins-mistralai` disponible. La voix de synthèse par défaut est anglaise.

**Gladia Solaria-3** (société française)

- Environ 0,0125 $/min en temps réel, facturé en euros.
- Selon ses propres mesures : 33,9 % d'erreurs sur Switchboard (audio téléphonique) contre 55,2 % pour ElevenLabs, et un gain de 18 % en français sur l'audio de ses clients.
- C'est un candidat sérieux pour la téléphonie.

**Protocole de choix**

- Constituer un corpus de plus de 200 appels réels d'artisans, ou des simulations enregistrées sur un vrai réseau téléphonique.
- Mesurer le taux d'erreur global, le taux d'erreur sur les adresses et les noms, et la latence p95.
- Comparer Voxtral 3, Gladia et Deepgram.
- Prévoir une couche d'abstraction pour changer de fournisseur sans réécrire le code.

**Fiabilité des données captées**

- **Adresses :** géocodage par l'API Adresse (BAN), relecture du code postal et de la commune, épellation guidée si la confiance est faible, lien de correction envoyé par SMS.
- **Le modèle de langage ne décide jamais seul d'une urgence**, d'un prix ou d'un délai d'intervention.
- **Qualité dans la durée :** relire chaque semaine les appels en échec. Sans cette relecture, la qualité se dégrade sans que personne ne le voie (retour d'expérience de VoiceFleet).

## Intégrations

| Cible | État | Solution MVP |
| --- | --- | --- |
| **Obat, Tolteck, Batappli** | Aucune API publique trouvée | Sortie universelle : e-mail structuré, PDF, vCard, CSV. Partenariats à négocier. |
| Extrabat | Mentionne un « protocole EDI » sans détails | Prendre contact avec l'éditeur |
| **Axonaut** | API REST par clé, et Zapier (13 déclencheurs, 14 actions dont les devis) | Création d'une fiche client ou prospect |
| **Google Agenda, Outlook (Microsoft Graph)** | API publiques (créneaux libres ou occupés, recherche de créneaux) | MVP. Attention : l'agenda de l'artisan est souvent vide ou tenu sur papier. |
| **Calendly** | API de réservation (`POST /invitees`), mise en avant pour les agents vocaux | MVP |
| Agenda maison | — | Créneaux de devis types que l'artisan valide en un clic par SMS |

**SMS**

- Prix : Brevo environ 0,045 € par SMS vers la France, OVH à partir de 0,048 € HT.
- **Un expéditeur alphanumérique ne peut pas recevoir de réponse.** Chez Twilio, il est obligatoire pour les SMS automatiques et s'enregistre avec une lettre AF2M. Les numéros longs internationaux ne sont pas acceptés.
- La charte AF2M 2026 **filtre les raccourcisseurs d'URL** : utiliser des liens complets sur un domaine de marque déclaré.

**Photos :** pas de MMS. Le client reçoit un SMS avec un lien vers une page d'envoi :

- jeton à usage unique et expiration courte ;
- compression et suppression des données EXIF (dont la position GPS) dans le navigateur ;
- rattachement automatique à la fiche.

## Juridique

| Sujet | Règle | Mise en œuvre |
| --- | --- | --- |
| **AI Act, art. 50(1)** | En vigueur depuis le 02/08/2026, non reporté par l'Omnibus. Il faut informer l'appelant qu'il parle à une IA. Sanction jusqu'à 15 M€ ou 3 % du chiffre d'affaires. | Annonce dans la première phrase |
| **RGPD, enregistrement** | Pas d'enregistrement systématique par défaut. Informer dès le début de l'appel (finalité, durée de conservation, droits). Droit d'opposition pendant l'appel. | Transcription et fiche seulement par défaut. Audio conservé 30 jours au plus, désactivable. L'artisan est responsable de traitement, l'éditeur sous-traitant (contrat art. 28). Hébergement dans l'UE. |
| **Démarchage** (loi 2025-594, art. L223-1 du Code de la consommation) | Consentement préalable obligatoire depuis le 11/08/2026, fin de Bloctel. Démarchage interdit dans la rénovation énergétique. | Appels entrants et rappels sollicités hors champ. Prospection sortante interdite par contrat. |
| **Urgence gaz** | Numéro Urgence Sécurité Gaz de GRDF : 0 800 47 33 33. Sinon 18 ou 112. | Script déterministe validé par un juriste, SMS de consignes, alerte immédiate à l'artisan, journalisation, tests automatiques avant chaque déploiement |
| **Produits défectueux** (directive 2024/2853) | S'applique au logiciel mis sur le marché après le 09/12/2026. Transposition française non vérifiée. | RC Pro de l'éditeur couvrant le logiciel, documentation des tests |
| **Communication trompeuse** | Air AI, poursuivie par la FTC : condamnation de 18 M$ en grande partie suspendue (03/2026). Son outil ne posait pas de rendez-vous de façon fiable. | Aucune promesse chiffrée de chiffre d'affaires. Pas d'engagement de durée. |

**CGV :**

- obligation de moyens ;
- l'artisan reste maître du rendez-vous et du devis ;
- exclusion des urgences vitales ;
- contrat de sous-traitance RGPD en annexe.

**Fraude :**

- ne jamais divulguer l'agenda ni l'adresse de l'artisan ;
- limiter le nombre d'appels acceptés par numéro appelant ;
- n'envoyer que des liens sur un domaine propre, pour éviter les SMS de hameçonnage imitant le service.

## Économie unitaire

|  | Solo 59 € | Pro 99 € | Équipe 179 € |
| --- | --- | --- | --- |
| Appels inclus par mois (hypothèse) | 60 | 150 | 350 |
| Coût voix et IA (0,035 $/min, 2,5 min par appel) | environ 5 € | environ 13 € | environ 30 € |
| SMS (3 par appel, 0,045 €) | environ 8 € | environ 20 € | environ 47 € |
| Numéro et canaux | environ 2 € | environ 2 € | environ 4 € |
| **Marge brute** | **environ 75 %** | **environ 65 %** | **environ 55 %** |

Toutes ces valeurs sont des estimations.

**Le SMS coûte plus cher que l'IA.** Pour le réduire, envoyer moins de SMS par appel ou basculer vers WhatsApp ou un e-mail. Il faut aussi plafonner le nombre d'appels inclus dans chaque offre.

**Repères de concurrence**

- Fonio : à partir de 0,08 €/min, sans engagement, noté 4,9/5 sur 102 avis GetApp.
- Avoca : 1 000 à 3 000 $ par mois aux États-Unis.
- Assistant Doctolib : 99 € TTC par mois.

**Churn :** 3 à 5 % par mois estimé dans le rapport. Aucun chiffre public n'existe pour ce secteur. Le premier facteur observé est l'abandon pendant la configuration, pas le prix.

**Mise en service :** moins de 10 minutes, par téléphone avec l'artisan, et sans webhook à configurer.

## Freins et risques

| # | Frein | Parade |
| --- | --- | --- |
| 1 | Renvoi conditionnel fragile (codes, 20 s chez Orange, iOS, messagerie écrasée) | Assistant d'activation par opérateur, appel de test, diagnostic quotidien, messagerie de secours |
| 2 | Voxtral 3 en préversion, poids fermés, SIP réservé aux grands comptes | Abstraction multi-fournisseurs, Gladia ou Deepgram en repli, Kyutai ou Voxtral 2 en plan B souverain |
| 3 | Adresses et noms propres mal transcrits | Vérification par la Base Adresse Nationale, épellation, confirmation par SMS |
| 4 | Latence au-delà de 1,5 s au p95 : raccrochages | Réglages de la détection de fin de parole, phrases d'attente, hébergement en Europe proche des fournisseurs |
| 5 | Urgences gaz et électricité | Règles hors modèle de langage, script juridique, assurance |
| 6 | Logiciels de devis sans API | Sortie universelle et partenariats |
| 7 | Agenda de l'artisan peu fiable | Créneaux types validés en un clic |
| 8 | Contraintes SMS et numérotation (expéditeur sans réponse, raccourcisseurs filtrés, numéro mobile non affichable) | Expéditeur enregistré, domaine déclaré, numéro 09 de la plateforme pour les réponses |
| 9 | Conformité (AI Act, RGPD, démarchage) | Annonce IA, audio court, contrat de sous-traitance, aucun usage sortant |
| 10 | Adoption et churn : méfiance envers le robot, « ça ne marche pas » | Mise en service accompagnée, voix naturelle, récapitulatif quotidien de la valeur apportée, relecture hebdomadaire |

**Risques de marché (rapport) :**

- banalisation du produit ;
- Reecall en marque blanche pour les éditeurs de logiciels BTP : un éditeur comme Obat pourrait sortir sa propre version ;
- Fonio (14,6 M€ levés) qui arrive en France ;
- concurrents français déjà positionnés sur les artisans : NeoVoc (La Rochelle), Voice Pilot (Lyon), Eliocall.

**Rétention face au robot :**

- 22 % à 31 % des personnes disent raccrocher face à une IA, selon des sondages commandés par des services d'accueil humain ;
- données mesurées d'Upfirst sur 450 000 appels : annoncer l'IA réduit les raccrochages d'environ 20 %.

## Plan de développement

| Phase | Durée | Contenu | Porte de passage |
| --- | --- | --- | --- |
| 0. Tests de risque | S1-S3 | Banc d'essai de transcription (Voxtral 3, Gladia, Deepgram) sur plus de 200 appels à 8 kHz. Matrice de tests du renvoi d'appel (4 opérateurs, iOS, Android, un MVNO). Rendez-vous Obat, Tolteck, Extrabat. 15 entretiens d'artisans. | Taux d'erreur sur les adresses inférieur à 10 % après vérification par la Base Adresse Nationale (estimation). Renvoi qui fonctionne chez au moins 3 opérateurs sur 4. |
| 1. MVP | S4-S10 | Trunk SIP, LiveKit, qualification, règles d'urgence, agenda Google ou Outlook ou créneaux types, SMS et photos, fiche par e-mail, application web de l'artisan | 10 artisans pilotes, au moins 50 % d'appels qualifiés exploitables |
| 2. Commercialisation | S11-S20 | Facturation, mise en service en moins de 10 minutes, récapitulatif quotidien, Axonaut, Calendly, exports | 50 clients payants, churn inférieur à 5 % par mois |
| 3. Passage à l'échelle | Après S20 | Partenariats éditeurs BTP, LiveKit auto-hébergé, réseau CAPEB et FFB | — |

**Budget MVP :** 30 à 50 k€ sur 8 à 10 semaines (rapport).

**Équipe :** un développeur voix et backend, plus le fondateur sur le produit, les scénarios d'appel et les ventes.

## Prérequis avant le démarrage du MVP

Point de départ : un abonnement Mistral (environ 15 € d'appels API par mois) et un VPS. Le MVP se teste avec le propre téléphone du fondateur.

**1. Services et abonnements à prévoir**

| Poste | Choix | Coût (estimation) | À vérifier avant de coder |
| --- | --- | --- | --- |
| Forfait mobile du testeur | Forfait existant | 0 € | Le renvoi vers un 09 est inclus dans les appels illimités. Le renvoi sur non-réponse s'active (`**61*N°**20#`) et se désactive (`##61#`) correctement. |
| **Numéro 09 + trunk SIP** (seul achat obligatoire) | OVHcloud (trunk à environ 4 € HT/mois, numéro inclus) ou Twilio (environ 1,35 $/mois + 0,010 $/min en entrée) | 2 à 5 €/mois | Justificatifs (pièce d'identité, Kbis ou adresse) et délai de validation de quelques jours. Opérateur qui pratique l'authentification des numéros (MAN). |
| Orchestration | LiveKit Server + LiveKit SIP (open source) sur le VPS | 0 € | VPS avec au moins 2 vCPU et 4 Go de RAM, IP publique, ports SIP 5060 et RTP en UDP ouverts, pas de GPU. Plan B : offre gratuite de LiveKit Cloud (non vérifiée). |
| Transcription, LLM, synthèse vocale | Mistral : Voxtral Realtime, Small 4, Voxtral TTS 3 | Inclus dans les 15 €, soit plusieurs centaines de minutes de test | **Voxtral Realtime et TTS 3 (en préversion) sont accessibles avec la clé.** Une voix française existe. Prévoir un compte Gladia (quota gratuit) en comparaison. |
| Envoi de la fiche à l'artisan | E-mail via Brevo (offre gratuite, 300 par jour) ou bot Telegram | 0 € | — |
| SMS au client (optionnel) | Crédits prépayés Brevo ou OVH SMS | Environ 0,045 € par SMS | Expéditeur alphanumérique sans possibilité de réponse. Liens complets, pas de raccourcisseur. |
| Agenda | Compte Google de test + API Google Agenda | 0 € | Projet Google Cloud et identifiants OAuth créés |
| Page d'envoi de photos | Nom de domaine + certificat Let's Encrypt | Environ 10 €/an | — |
| Tests du renvoi d'appel | 3 cartes SIM prépayées (Orange, SFR ou Bouygues, Free, plus un opérateur virtuel) | 10 à 30 € une fois | Matrice de tests iOS et Android |

**Total : environ 5 à 15 € par mois, plus 20 à 40 € de dépenses ponctuelles**, en plus de Mistral et du VPS déjà disponibles.

**2. Éléments à préparer (sans coût)**

- **Corpus de test** : 30 à 50 appels simulés enregistrés sur un vrai réseau téléphonique. Ils couvrent les accents, le bruit de chantier, des adresses difficiles et le vocabulaire du métier (cumulus, mitigeur, disjoncteur différentiel). Résultat attendu : le taux d'erreur sur les adresses, mesuré avant et après vérification par la Base Adresse Nationale.
- **Scénarios d'appel écrits** : qualification par métier (plombier, chauffagiste, électricien) et les 10 intentions de la V1.
- **Script d'urgence** : liste de mots-clés, consignes (sortir du logement, 0 800 47 33 33, 18, 112) et alerte à l'artisan. À faire relire par un juriste avant tout test avec du public.
- **Phrase d'accueil** : annonce de l'IA (AI Act, art. 50) et information sur l'enregistrement et les droits RGPD.
- **Fiche type** transmise à l'artisan : champs obligatoires, format de l'e-mail ou du message.
- **Critères de réussite du MVP** : au moins 50 % d'appels qualifiés exploitables, latence p95 inférieure à 1,5 s, 0 urgence mal orientée.

**3. Avant d'ouvrir le service à de vrais clients d'artisans**

- Une structure juridique (SAS, ou micro-entreprise au début) pour facturer et signer avec les opérateurs.
- Des CGV et un contrat de sous-traitance RGPD (art. 28) avec l'artisan, plus une mention d'information dans l'appel.
- Une RC Pro couvrant le logiciel. La directive 2024/2853 s'applique aux produits mis sur le marché après le 09/12/2026.
- 5 à 10 artisans pilotes recrutés lors des entretiens.

## Questions ouvertes

1. **Qualité de la transcription au téléphone** : quel moteur reconnaît le mieux les adresses et le vocabulaire du métier (« cumulus », « mitigeur », « disjoncteur différentiel ») ?
2. **Renvoi d'appel** : peut-on le déclencher de façon fiable chez Free et chez les opérateurs virtuels ? Quel délai réel chez Orange ?
3. **Logiciels de devis** : Obat, Tolteck ou Extrabat accepteraient-ils un partenariat ou une API privée ?
4. **Agenda** : quelle part des artisans tient un agenda numérique ?
5. **SMS** : quel canal pour recevoir les réponses (numéro 09 de la plateforme ou WhatsApp) ?
6. **Responsabilité** : la transposition française de la directive 2024/2853 est-elle publiée, et quelle assurance RC Pro faut-il ?
7. **Positionnement face à Fonio et à Reecall** : vendre en direct aux artisans, ou en marque blanche aux éditeurs de logiciels BTP ?

## Sources (consultées le 03/12/2026, par extraits WebSearch)

**Téléphonie**

- Renvoi conditionnel : https://selectra.info/telecom/actualites/marche/renvoi-conditionnel-occupe-absent-injoignable
- Délai de sonnerie : https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur
- Arcep, décision 2025-2215 : https://www.arcep.fr/uploads/tx\_gsavis/25-2215.pdf
- Plan de numérotation : https://www.arcep.fr/actualites/actualites-et-communiques/detail/n/plan-de-numerotation-021225.html
- MAN : https://www.arcep.fr/mes-demarches-et-services/acteurs-regules/operateurs-telecoms/fiches-pratiques/authentification-numeros-telephone-fixe-ou-mobile-que-faire-en-tant-que-operateur-telephonique.html
- Tarifs Twilio France : https://www.twilio.com/en-us/voice/pricing/fr
- Trunk SIP OVHcloud : https://www.ovhcloud.com/fr/phone/sip-trunk/

**Voix et IA**

- Voxtral 3 : https://www.eesel.ai/blog/voxtral-3-review
- Tarifs Voxtral 3 : https://www.digitalapplied.com/blog/voxtral-3-transcription-tts-models-price-preview
- Plugin LiveKit : https://docs.livekit.io/agents/models/stt/mistralai
- Gladia Solaria-3 : https://www.gladia.io/solaria-3
- Latence : https://www.twilio.com/en-us/blog/developers/best-practices/guide-core-latency-ai-voice-agents
- Étude sur la détection de fin de tour : https://arxiv.org/pdf/2611.19118
- Mistral Small 4 : https://docs.mistral.ai/models/mistral-small-4-0-26-03

**Intégrations**

- Calendly, API de réservation : https://developer.calendly.com/api-docs/calendly-api/scheduled-events/create-event-invitee
- Axonaut sur Zapier : https://zapier.com/apps/axonaut/integrations
- Expéditeurs SMS OVH : https://docs.ovhcloud.com/fr/guides/web-cloud/messaging/sms/sms-senders
- Twilio, règles SMS France : https://www.twilio.com/en-us/guidelines/fr/sms

**Juridique**

- AI Act, art. 50 : https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force
- CNIL, enregistrement des appels : https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail
- Démarchage téléphonique : https://www.actu-juridique.fr/affaires/droit-economique/reforme-du-demarchage-telephonique-mise-en-pratique-depuis-le-11-aout-2026/
- Directive 2024/2853 : https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QE11448.pdf
- FTC contre Air AI : https://ftc.gov/news-events/news/press-releases/2026/03/air-ai-its-owners-will-be-banned-marketing-business-opportunities-settle-ftc-charges-company-misled

**Retours d'expérience**

- Fonio : https://www.fonio.ai/de/ki-telefonassistenten/ki-telefonassistent-handwerker/
- VoiceFleet : https://dev.to/voicefleet/6-months-of-ai-receptionists-in-production-what-we-learned-2g74
- Taux de containment : https://www.cloudtalk.io/blog/ai-voice-agent-containment-rate/
- Concurrents français : https://www.lafabriquedunet.fr/logiciels/tech/standard-telephonique/standard-telephonique-ia
