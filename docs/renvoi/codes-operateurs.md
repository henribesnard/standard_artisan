# Codes de renvoi d'appel par opérateur

Ce document recense les codes GSM de renvoi d'appel conditionnel pour chaque opérateur français, les réglages via application ou espace client, le délai maximal avant renvoi, l'effet sur la messagerie vocale et le coût du renvoi.

**Règles de lecture :**

- Chaque ligne cite sa source avec la **date de consultation** (« consulté le 2026-12-04 »). Quand la page affiche sa propre date de publication ou de mise à jour, elle est indiquée en plus (« page du … »).
- Une information qu'aucune source consultée ne confirme porte la mention **« non vérifié, à confirmer au test H-05 »**. Elle ne doit pas être présentée à un artisan comme sûre.
- Les sources sont surtout **secondaires** (sites spécialisés). Les pages d'aide des opérateurs (Orange, SFR, Bouygues) n'ont pas pu être lues directement : elles demandent JavaScript ou un compte. Seule la page d'aide Free et le guide d'Apple ont été lus à la source. Les tests H-05 font foi.

> **Convention :** dans les codes ci-dessous, `N°` désigne le numéro de destination au format national (`09XXXXXXXX`) ou international (`+339XXXXXXXX`). `délai` est un nombre de secondes.

---

## 1. Codes GSM normalisés (3GPP TS 22.030)

Ces codes viennent de la norme qui fixe l'interface des téléphones mobiles : **3GPP TS 22.030** (ETSI TS 122 030), version **V5.0.0 (2002-06)**, consultée le 2026-12-04 sur une [copie publique du PDF](https://freecalypso.org/pub/GSM/ETSI/by_chapter/22.030-5.0.0.pdf) (fiche officielle : [3GPP, spécification 22.030](https://3gpp.org/DynaReport/22030.htm)). Les versions plus récentes n'ont pas été consultées.

Ce que la norme dit, et seulement cela :

- **Forme des commandes (§ 6.5.2)** : activation `*SC*SI#`, désactivation `#SC*SI#`, interrogation `*#SC*SI#`, enregistrement `**SC*SI#`, effacement `##SC*SI#`. `SC` est le code du service, `SI` ses paramètres séparés par `*`.
- **Codes des services (annexe B, tableau B.1)** : renvoi inconditionnel `21`, renvoi sur occupation `67`, renvoi sur non-réponse `61`, renvoi sur injoignabilité `62`, **tous les renvois `002`**, **tous les renvois conditionnels `004`**, signal d'appel (double appel) `43`.
- **Paramètres du renvoi (annexe B)** : numéro de destination (`DN`), groupe de services (`BS`), puis, pour la non-réponse, la **minuterie de non-réponse de 5 à 30 secondes** (`T`).
- **Groupe de services (annexe C)** : `11` = téléphonie (la voix).

| Action | Code | Source · date |
| --- | --- | --- |
| **Renvoi sur non-réponse** | `**61*N°*11*délai#` (voix seule) ou `**61*N°**délai#` (tous services). `délai` entre 5 et 30 s | 3GPP TS 22.030 V5.0.0, § 6.5.2 et annexes B et C · consulté le 2026-12-04 |
| **Renvoi si occupé** | `**67*N°#` | idem |
| **Renvoi si injoignable** | `**62*N°#` | idem |
| **Les 3 conditionnels en une fois** | `**004*N°#` | idem |
| **Renvoi inconditionnel** (tous les appels) | `**21*N°#` | idem |
| **Vérifier** | `*#61#`, `*#67#`, `*#62#`, `*#21#` | idem |
| **Effacer un renvoi** | `##61#`, `##67#`, `##62#`, `##21#` | idem |
| **Effacer les 3 conditionnels** | `##004#` | idem |
| **Effacer tous les renvois** | `##002#` | idem. Effet sur la messagerie : voir l'encadré ci-dessous |
| **Activer le signal d'appel** | `*43#` | idem (service `43`, forme d'activation) |
| **Désactiver le signal d'appel** | `#43#` | idem (forme de désactivation) |
| **Vérifier le signal d'appel** | `*#43#` | idem (forme d'interrogation) |

> **La norme donne la forme des codes, pas le comportement de chaque opérateur.** Un opérateur peut refuser un code, imposer un délai ou ne pas proposer un service. Les sections 2.1 à 2.5 disent ce que les sources rapportent pour chacun.

> **`##002#` et la messagerie vocale (une seule version, valable pour tout le kit).** Chez les opérateurs mobiles, la messagerie vocale fonctionne elle-même comme un renvoi conditionnel vers le numéro de la messagerie ([Sylen](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs), page mise à jour le 2026-11-27, consulté le 2026-12-04 : « tout renvoi programmé vers un autre numéro annule le renvoi vers la messagerie », d'après l'assistance Orange). Ce que disent les sources :
> 1. `##002#` **efface tous les renvois, y compris ceux qui mènent à la messagerie** ([Accueil IA](https://accueil-ia.fr/guides/code-002-codes-renvoi-d-appel-activer-verifier-annuler/), page du 2026-11-01 : « y compris le renvoi vers la messagerie vocale » ; [Rappli, Free](https://www.rappli.fr/blog/renvoi-appel-free-mobile-freebox.html), page du 2026-10-07 : « peut retirer les renvois alimentant la messagerie » ; consultés le 2026-12-04).
> 2. Après effacement, **la messagerie « se rétablit souvent automatiquement, mais ce n'est pas garanti par tous les contrats »** ([Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html), page du 2026-08-10, consulté le 2026-12-04). Aucune source ne garantit le rétablissement automatique pour un opérateur donné, sauf Prixtel (§ 2.5).
> 3. **Remèdes sourcés si la messagerie ne revient pas :** réactiver la messagerie depuis l'espace client, ou demander au support le numéro technique de la messagerie (Mon Réceptionniste, même page) ; reprogrammer le renvoi sur non-réponse vers ce numéro avec `**61*<numéro de messagerie>**délai#` (forme d'enregistrement de la norme ; [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur), page du 2026-09-05, donne ce code avec le numéro de messagerie pour SFR, Bouygues et Free, voir § 2) ; chez Bouygues, le serveur vocal 610 (§ 2.3).
>
> **Conséquence pour les tests :** le protocole n'utilise **pas** `##002#` en préparation. Il fait **noter le numéro de messagerie** affiché par `*#61#` avant tout test, pour pouvoir le reprogrammer. Il annule chaque renvoi avec son code propre (`##61#`, `##67#`, `##62#`, `##004#`).

> **Sur iPhone :** le menu Réglages > Apps > Téléphone > Renvoi d'appel n'offre qu'un interrupteur et un numéro de destination, sans choix de condition (non-réponse, occupé, injoignable) ([Apple, « Passer en revue les réglages des transferts »](https://support.apple.com/fr-afri/guide/personal-safety/review-forwarding-settings-ips07e9f4def/web), consulté le 2026-12-04). Les renvois conditionnels se composent donc au clavier de l'app Téléphone. Sur les iOS antérieurs à iOS 18, le chemin est Réglages > Téléphone > Renvoi d'appel (non vérifié, à confirmer au test H-05).

> **Sur Android :** le menu de renvoi d'appel (souvent Téléphone > Paramètres > Comptes d'appel ou Services supplémentaires > Renvoi d'appel) propose en général les 4 conditions, mais son emplacement et son contenu varient selon le constructeur (non vérifié, à confirmer au test H-05). Le protocole utilise les codes au clavier sur les deux téléphones, pour comparer à l'identique.

---

## 2. Détail par opérateur

### 2.1 Orange / Sosh

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `21`, `61`, `62` ou `67`, puis le numéro, puis `*11#` : par exemple `**61*N°*11#` | [Sylen](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) (d'après Assistance Orange Pro ; page mise à jour le 2026-11-27, codes revérifiés le 2026-11-01) · consulté le 2026-12-04 |
| **Code des 3 conditionnels** | Mon Réceptionniste donne `*004*N°#` pour Orange. La forme normalisée `**004*N°#` n'est confirmée par aucune page Orange. **Non vérifié, à confirmer au test H-05 (cas 4)** | [Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) (page du 2026-08-10) · consulté le 2026-12-04 |
| **Annulation** | `##21#`, `##61#`, `##67#`, `##004#` (conditionnels), `##002#` (tous) | Sylen (idem) ; `##002#` aussi dans [Livebox News](https://livebox-news.com/orange-france-telecom/demarches/transfert-appel) (page du 2026-10-26) · consultés le 2026-12-04 |
| **Délai par défaut** | 20 secondes | [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) (page du 2026-09-05, codes vérifiés le 2026-09-02) et Sylen · consultés le 2026-12-04 |
| **Délai maximal** | **Contradictoire.** Selectra : « Aucun : durée non paramétrable, basculement à 20 s ». La norme permet 5 à 30 s (§ 1). Aucune page Orange consultée ne tranche. **À confirmer au test H-05 (cas 1b)** | Selectra (idem) · consulté le 2026-12-04 |
| **Offres exclues** | Le renvoi d'appel est **indisponible sur Mobicarte (prépayé) et les forfaits bloqués** | Sylen (idem) et Livebox News (idem : « hors forfaits bloqués et Mobicarte ») · consultés le 2026-12-04 |
| **Réglage via application ou espace client** | Non vérifié, à confirmer au test H-05 (aucune source consultée ne donne le chemin exact dans l'app Orange ou l'espace client Sosh) | — |
| **Coût du renvoi** | Service gratuit, hors forfaits bloqués et Mobicarte. L'appel renvoyé vers un mobile peut être facturé si l'offre n'inclut pas les appels vers les mobiles | Livebox News (idem) · consulté le 2026-12-04 |
| **Effet sur la messagerie** | Tout renvoi programmé vers un autre numéro annule le renvoi vers la messagerie. Rétablissement après annulation : **non garanti** (voir l'encadré du § 1) | Sylen (idem) · consulté le 2026-12-04 |
| **Double appel et renvoi si occupé** | Interaction non documentée par les sources consultées. **Non vérifié, à confirmer au test H-05 (cas 7)** | — |
| **VoLTE** | « Activation automatique sur la plupart des smartphones vendus par Orange ». La page signale des problèmes possibles avec les mobiles importés ou non vendus en France (tous opérateurs). VoWiFi : rien de spécifique | [Échos du Net](https://www.echosdunet.net/reseau-mobile/volte) (page du 2026-12-02) · consulté le 2026-12-04 |

**Sosh** utilise le réseau Orange. Sylen indique avoir revérifié Sosh avec Orange le 2026-11-01, sans donner de code propre. Mêmes codes qu'Orange : **non vérifié, à confirmer au test H-05** si une SIM Sosh est utilisée.

---

### 2.2 SFR / RED by SFR

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | Codes publiés par RED : `*21*N°#`, `*61*N°#`, `*62*N°#`, `*67*N°#` ; forme longue avec délai : `**61*N°**30#` | [Rappli, SFR/RED](https://www.rappli.fr/blog/renvoi-appel-sfr-red.html) (page du 2026-10-07) · consulté le 2026-12-04 |
| **Code des 3 conditionnels** | Mon Réceptionniste donne `*004*N°#` pour SFR et RED. **Ni Rappli ni une page SFR ne le citent. Non vérifié, à confirmer au test H-05 (cas 4)** | [Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) (page du 2026-08-10) · consulté le 2026-12-04 |
| **Vérification et annulation** | `*#61#`, `*#67#`, `*#62#`, `*#21#` ; `##61#`, `##67#`, `##62#`, `##21#` ; `##002#` (tous). Rappli précise que ce sont les formes de la norme, « non détaillées par RED » | Rappli SFR/RED (idem) · consulté le 2026-12-04 |
| **Écart de source** | Safina donne `*69*N°#` pour le renvoi si occupé : c'est le code des box SFR (ligne fixe), pas celui du mobile (`67`). Ne pas l'utiliser sur mobile | [Safina, SFR](https://safina.ai/fr/guides/renvoi-appels-sfr/) (page du 2026-09-09) et Rappli SFR/RED · consultés le 2026-12-04 |
| **Délai par défaut** | 15 à 20 secondes (chiffre donné pour RED) | [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) (page du 2026-09-05) · consulté le 2026-12-04 |
| **Délai maximal** | 30 secondes (RED : « il ne peut pas dépasser 30 secondes ») | Selectra (idem) et Rappli SFR/RED (idem) · consultés le 2026-12-04 |
| **Réglage via application ou espace client** | App SFR & Moi : Ma ligne mobile > Options > Gestion du renvoi d'appel. RED : espace client > Réglages > Téléphonie | Safina SFR (idem) · consulté le 2026-12-04 |
| **Coût du renvoi** | Les minutes renvoyées sont décomptées du forfait comme un appel sortant ; incluses dans les forfaits illimités vers la France métropolitaine. En prépayé, il faut du crédit | Safina SFR (idem) · consulté le 2026-12-04 |
| **Effet sur la messagerie** | Le renvoi remplace celui de la messagerie (voir § 1). Numéro de messagerie utilisé par Selectra pour reprogrammer : `+33612000123`, soit `**61*+33612000123**30#` | Selectra (idem) · consulté le 2026-12-04 |
| **Double appel et renvoi si occupé** | **Non vérifié, à confirmer au test H-05 (cas 7)** | — |
| **VoLTE** | « Certains modèles peuvent nécessiter une configuration manuelle » | [Échos du Net](https://www.echosdunet.net/reseau-mobile/volte) (page du 2026-12-02) · consulté le 2026-12-04 |

**RED by SFR** utilise le réseau SFR ; Rappli traite SFR et RED ensemble (même page).

---

### 2.3 Bouygues Telecom / B&You

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `*61*N°#`, `*62*N°#`, `*67*N°#` ; renvoi de tous les appels par le serveur vocal **610** (gratuit) | [Rappli, Bouygues](https://www.rappli.fr/blog/renvoi-appel-bouygues-b-and-you.html) (page du 2026-10-07) et [Sylen](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) (page du 2026-11-27) · consultés le 2026-12-04 |
| **Code des 3 conditionnels** | Mon Réceptionniste donne `*004*N°#`. **Ni Rappli ni une page Bouygues ne le citent. Non vérifié, à confirmer au test H-05 (cas 4)** | [Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) (page du 2026-08-10) · consulté le 2026-12-04 |
| **Vérification et annulation** | `*#21#`, `*#61#`, `*#62#`, `*#67#` ; `##61#`, `##62#`, `##67#`, `##21#` ; tout annuler : `#002#` (forme Bouygues) ou `##002#` (forme normalisée) | Rappli Bouygues (idem) et Sylen (idem) · consultés le 2026-12-04 |
| **Délai par défaut** | Non publié. **Non vérifié, à confirmer au test H-05 (cas 1a)** | Sylen (idem) : « Délai : non publié » · consulté le 2026-12-04 |
| **Délai maximal** | 30 secondes, avec `**61*0660660001**30#` (Rappli indique que sa source Bouygues ne détaille pas ce paramètre) | [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) (page du 2026-09-05) · consulté le 2026-12-04 |
| **Réglage via application ou espace client** | Serveur vocal 610 depuis le mobile (06 60 61 06 10 depuis un autre téléphone, avec le code d'accès personnel). Chemin dans l'app Bouygues : non vérifié, à confirmer au test H-05 | Rappli Bouygues (idem) · consulté le 2026-12-04 |
| **Coût du renvoi** | « Décompté du forfait ou facturé hors forfait (0,50 € la minute) selon la destination » | Sylen (idem, d'après le guide tarifaire Bouygues du 2026-06-22) · consulté le 2026-12-04 |
| **Effet sur la messagerie** | Le renvoi remplace celui de la messagerie (voir § 1). **Rétablissement :** appeler le 610, puis taper 0, 1, 2 pour revenir au fonctionnement standard de la messagerie (Rappli) ; « remise à zéro par le serveur vocal 610 » (Sylen). Numéro de messagerie utilisé par Selectra : `0660660001` | Rappli Bouygues, Sylen et Selectra (idem) · consultés le 2026-12-04 |
| **Double appel et renvoi si occupé** | **Non vérifié, à confirmer au test H-05 (cas 7)** | — |
| **VoLTE** | « Service activé automatiquement sur appareils compatibles » | [Échos du Net](https://www.echosdunet.net/reseau-mobile/volte) (page du 2026-12-02) · consulté le 2026-12-04 |

**B&You** utilise le réseau Bouygues Telecom ; Rappli traite Bouygues et B&You sur la même page.

---

### 2.4 Free Mobile

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `**61*N°**15#` (ou `**61*N°*11*20#`), `**67*N°#`, `**62*N°#`, `**21*N°#` | [Rappli, Free](https://www.rappli.fr/blog/renvoi-appel-free-mobile-freebox.html) (page du 2026-10-07) et [Accueil IA, Free](https://accueil-ia.fr/en/guides/forward-calls-free-mobile/) (page du 2026-07-27) · consultés le 2026-12-04 |
| **Code des 3 conditionnels** | **Contradictoire.** Accueil IA donne `**004*N°#` pour Free ; Mon Réceptionniste écrit que « 004 » n'a pas pu être validé chez Free lors de son essai. **À confirmer au test H-05 (cas 4)** | Accueil IA Free (idem) et [Mon Réceptionniste](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) (page du 2026-08-10) · consultés le 2026-12-04 |
| **Vérification et annulation** | `*#61#`, `*#67#`, `*#62#`, `*#21#` ; `##61#`, `##67#`, `##21#` ; `##002#` (tous, messagerie comprise) | Accueil IA Free et Rappli Free (idem) · consultés le 2026-12-04 |
| **Délai par défaut** | Non publié par Free | [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) (page du 2026-09-05) · consulté le 2026-12-04 |
| **Délai maximal** | Non publié par Free. Rappli rappelle que la norme prévoit 5 à 30 s, par pas de 5. **À confirmer au test H-05 (cas 1b)** | Selectra et Rappli Free (idem) · consultés le 2026-12-04 |
| **Réglage via espace abonné** | mobile.free.fr, espace abonné > Mes options > Renvoi d'appel. Types de renvoi proposés dans l'espace : non vérifié, à confirmer au test H-05 | Accueil IA Free (idem) · consulté le 2026-12-04 |
| **Coût du renvoi** | **0,05 €/min** pour chaque appel renvoyé hors messagerie, même sur le forfait illimité. Renvoi vers la messagerie : gratuit | [Safina, Free](https://safina.ai/fr/guides/renvoi-appels-free-mobile/) et Selectra (idem, d'après l'assistance Free) · consultés le 2026-12-04 |
| **Destinations autorisées** | Fixes de France métropolitaine en 01 à 05 et 09, et mobiles en 06 et 07. Le renvoi vers la messagerie « est gratuit et activé par défaut » | [Assistance Free, « Qu'est-ce que le renvoi d'appel mobile ? »](https://assistance.free.fr/articles/1755) (page non datée) · consulté le 2026-12-04 |
| **Effet sur la messagerie** | Le renvoi remplace celui de la messagerie ; `##002#` peut retirer les renvois qui alimentent la messagerie (voir § 1). Numéro de messagerie utilisé par Selectra pour reprogrammer : `+33695600012`, soit `**61*+33695600012**30#` | Rappli Free et Selectra (idem) · consultés le 2026-12-04 |
| **Double appel et renvoi si occupé** | **Non vérifié, à confirmer au test H-05 (cas 7)** | — |
| **VoLTE** | « Peut nécessiter une activation manuelle dans les réglages ou l'espace abonné » | [Échos du Net](https://www.echosdunet.net/reseau-mobile/volte) (page du 2026-12-02) · consulté le 2026-12-04 |

> **Free est l'opérateur le plus risqué pour le renvoi d'appel :** coût de 0,05 €/min même en illimité, délai non publié, `**004*` contradictoire.

---

### 2.5 MVNO (opérateurs virtuels)

Les MVNO utilisent le réseau d'un opérateur hôte. Les codes de la norme (§ 1) devraient s'appliquer, mais les sources propres aux MVNO sont rares.

| MVNO | Réseau hôte | Codes | Messagerie après annulation | Source · date |
| --- | --- | --- | --- | --- |
| **Prixtel** (MVNO conseillé pour H-05) | SFR ou Orange selon la ligne (la page cite les numéros de messagerie des lignes « réseau SFR » et des « anciens abonnés Orange ») | `**61*`, `**67*`, `**62*`, `**21*` suivis du numéro. `**004*` et `##002#` : non cités, **non vérifiés, à confirmer au test H-05** | « Les appels qui n'aboutissent pas sont automatiquement envoyés sur la messagerie vocale du forfait Prixtel » une fois le renvoi annulé | [MonPetitForfait, Prixtel](https://www.monpetitforfait.com/toutes-les-aides/transfert-appels-prixtel) (page du 2026-03-01) · consulté le 2026-12-04 |
| **NRJ Mobile** | Non indiqué par la source. **Non vérifié** | La page donne `#21#`, `#69#`, `#61#` suivis du numéro, ce qui ne correspond pas à la norme mobile. **Non vérifié, à confirmer au test H-05** | Non documenté | [MonPetitForfait, NRJ Mobile](https://www.monpetitforfait.com/toutes-les-aides/renvoi-appel-nrj-mobile) (page du 2024-08-23) · consulté le 2026-12-04 |
| **La Poste Mobile** | Non vérifié | Non vérifié | Non vérifié | Aucune source consultée |
| **Lycamobile** | Non vérifié | Non vérifié | Non vérifié | Aucune source consultée |
| **Lebara** | Non vérifié | Non vérifié | Non vérifié | Aucune source consultée |
| **YouPrice** | Non vérifié | Non vérifié | Non vérifié | Aucune source consultée |

> Le test réel (H-05) est indispensable pour le MVNO. Prixtel est conseillé parce que c'est le seul MVNO dont une source décrit le renvoi conditionnel et le retour de la messagerie.

---

## 3. Tableau de synthèse

Ce tableau reprend les sections 2.1 à 2.5 **sans rien ajouter**. « À confirmer » = non vérifié, à confirmer au test H-05.

| Opérateur | Délai par défaut | Délai max | Coût du renvoi vers un 09 | 3 conditionnels (`004`) | Réglage app ou web | Restriction notable |
| --- | --- | --- | --- | --- | --- | --- |
| **Orange** | 20 s | Contradictoire (20 s fixe ou 5-30 s) : à confirmer | Gratuit (hors Mobicarte et forfaits bloqués) | À confirmer | À confirmer | **Pas de renvoi sur Mobicarte ni sur forfait bloqué** |
| **Sosh** | À confirmer (réseau Orange) | À confirmer | À confirmer | À confirmer | À confirmer | — |
| **SFR / RED** | 15-20 s | 30 s | Décompté comme un appel sortant (inclus en illimité métropole) | À confirmer | Oui (SFR & Moi, espace RED) | — |
| **Bouygues / B&You** | Non publié : à confirmer | 30 s | Décompté ou 0,50 €/min hors forfait selon la destination | À confirmer | Serveur vocal 610 | — |
| **Free** | Non publié | Non publié : à confirmer | **0,05 €/min** (même en illimité) | Contradictoire : à confirmer | Espace abonné | Coût, délai, `004` |
| **Prixtel** | À confirmer | À confirmer | À confirmer | À confirmer | À confirmer | Messagerie rétablie automatiquement (source Prixtel) |
| **NRJ Mobile** | À confirmer | À confirmer | À confirmer | À confirmer | À confirmer | Codes de la source non conformes à la norme |

---

## 4. Points d'attention pour le projet

1. **Messagerie écrasée.** Activer le renvoi conditionnel vers le numéro 09 de la plateforme **remplace** le renvoi vers la messagerie de l'opérateur (§ 1). À l'annulation, le retour de la messagerie n'est pas garanti. L'assistant d'activation (P1-11) devra noter le numéro de messagerie de l'artisan avant d'activer le renvoi, pour pouvoir le reprogrammer, et la plateforme devra proposer une messagerie de secours.
2. **Double appel.** La norme donne les codes (`#43#` pour désactiver, `*#43#` pour vérifier), mais aucune source consultée ne décrit l'effet du double appel sur le renvoi si occupé. Le cas 7 du protocole le mesure.
3. **Délai chez Orange.** 20 s fixe selon Selectra, 5 à 30 s selon la norme. Les tests H-05 trancheront. Un délai fixe de 20 s reste acceptable (voir la [règle de décision](../resultats/matrice-renvoi.md#règle-de-décision-pour-la-porte-0)).
4. **Pas de renvoi sur Orange Mobicarte.** Pour les tests et pour les artisans, une ligne Orange prépayée ou bloquée ne convient pas.
5. **Free est le cas le plus risqué.** Coût de 0,05 €/min à la charge de l'artisan, délai non publié, `004` contradictoire.
6. **iOS.** Pas de menu pour le renvoi conditionnel. L'artisan devra composer les codes au clavier. L'assistant d'activation (P1-11) pourra fournir un lien `tel:` cliquable (à vérifier : iOS peut refuser les liens contenant `*` et `#`).
7. **VoLTE.** Les mobiles importés ou non vendus en France peuvent poser des problèmes de compatibilité (Échos du Net). Les tests doivent noter le modèle de téléphone.

---

*Dernière mise à jour : 2026-12-04 (CORR-1). Toutes les sources ont été consultées le 2026-12-04 ; les dates de publication des pages sont indiquées quand elles existent.*
