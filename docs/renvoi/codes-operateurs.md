# Codes de renvoi d'appel par opérateur

Ce document recense les codes GSM de renvoi d'appel conditionnel pour chaque opérateur français, les réglages via application ou espace client, le délai maximal avant renvoi, l'effet sur la messagerie vocale et le coût du renvoi. Chaque ligne cite sa source et sa date de vérification.

> **Convention :** dans les codes ci-dessous, `N°` désigne le numéro de destination au format international (`+33972XXXXXX`) ou national (`0972XXXXXX`). Le délai est en secondes (multiples de 5, entre 5 et 30).

---

## 1. Codes GSM universels (norme 3GPP TS 22.030)

Ces codes sont communs à tous les opérateurs GSM. Ils se composent sur le clavier du téléphone (application Téléphone).

| Action | Code | Remarque |
| --- | --- | --- |
| **Renvoi sur non-réponse** | `**61*N°*11*délai#` | `délai` = 5, 10, 15, 20, 25 ou 30 s |
| **Renvoi si occupé** | `**67*N°#` | Pas de délai |
| **Renvoi si injoignable** | `**62*N°#` | Téléphone éteint ou hors réseau |
| **Les 3 conditionnels en une fois** | `**004*N°#` | Non-réponse + occupé + injoignable |
| **Renvoi inconditionnel** (tous les appels) | `**21*N°#` | ⚠️ Renvoie tout, y compris si on décroche |
| **Vérifier non-réponse** | `*#61#` | Affiche le numéro et le délai actifs |
| **Vérifier occupé** | `*#67#` | |
| **Vérifier injoignable** | `*#62#` | |
| **Vérifier inconditionnel** | `*#21#` | |
| **Annuler non-réponse** | `##61#` | |
| **Annuler occupé** | `##67#` | |
| **Annuler injoignable** | `##62#` | |
| **Annuler les 3 conditionnels** | `##004#` | Préserve le renvoi inconditionnel |
| **Annuler tous les renvois** | `##002#` | ⚠️ Désactive aussi le renvoi vers la messagerie |

> **Sur iPhone :** iOS ne propose que le renvoi inconditionnel dans Réglages > Téléphone > Renvoi d'appel. Les renvois conditionnels (`**61*`, `**67*`, `**62*`) doivent être composés manuellement sur le clavier du téléphone. Source : [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur).

> **Sur Android :** Réglages > Appels > Renvoi d'appel permet de configurer les 4 types de renvoi avec le délai. L'interface varie selon le constructeur.

---

## 2. Détail par opérateur

### 2.1 Orange / Sosh

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `**61*N°*11*délai#` (non-réponse), `**67*N°#` (occupé), `**62*N°#` (injoignable), `**004*N°#` (les 3) | [Sylen, 12/2026](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) |
| **Délai par défaut** | 20 secondes | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Délai maximal** | ⚠️ **Contradictoire.** Selectra (12/2026) indique que le délai n'est **pas paramétrable** chez Orange. D'autres sources (Sylen, Accueil IA) indiquent 5-30 s avec `**61*N°*11*délai#`. **À vérifier lors des tests (H-05).** | [Selectra](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) vs [Sylen](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) |
| **Réglage via application** | App Orange > Téléphone et Internet > Renvoi d'appel. Sosh : espace client web, rubrique Gérer et dépanner > Mobile > Renvoi d'appel | [Accueil IA, 12/2026](https://accueil-ia.fr/guides/code-002-codes-renvoi-d-appel-activer-verifier-annuler/) |
| **Coût du renvoi** | Inclus dans le forfait pour les destinations couvertes (fixe + mobile France). Sur Mobicarte : hors forfait. Sur Livebox (fixe) : option « appels vers les mobiles » conseillée | [Livebox News, 12/2026](https://livebox-news.com/orange-france-telecom/demarches/transfert-appel) |
| **Effet sur la messagerie** | Le renvoi conditionnel **remplace** le renvoi par défaut vers la messagerie vocale (888). Après annulation (`##61#` ou `##002#`), la messagerie se réactive automatiquement | [Mon Réceptionniste, 12/2026](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) |
| **Double appel** | Si le double appel est actif, le renvoi « si occupé » (`**67*`) peut ne pas se déclencher (l'appel entrant est mis en attente au lieu d'être renvoyé). **Désactiver le double appel** avant les tests : `#43#` | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/renvoi-conditionnel-occupe-absent-injoignable) |
| **VoLTE / VoWiFi** | Prise en charge de la VoLTE et VoWiFi. Quelques incompatibilités signalées sur des téléphones importés (non vendus par Orange) | [Échos du Net, 12/2026](https://www.echosdunet.net/reseau-mobile/volte) |

**Sosh** utilise le réseau Orange : mêmes codes, mêmes comportements, mêmes restrictions. Source : [Sylen, 12/2026](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs).

---

### 2.2 SFR / RED by SFR

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `**61*N°#` ou `**61*N°*11*délai#` (non-réponse), `**67*N°#` (occupé), `**62*N°#` (injoignable), `**004*N°#` (les 3) | [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-sfr-red.html) |
| **Délai par défaut** | 15-20 secondes | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Délai maximal** | 30 secondes | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Réglage via application** | App SFR & Moi > Réglages > Renvoi d'appel. RED : Espace client RED > Réglages > Téléphonie | [Safina, 12/2026](https://safina.ai/fr/guides/renvoi-appels-sfr/) |
| **Coût du renvoi** | Inclus dans le forfait ou décompté selon la destination. L'appel renvoyé est facturé comme un appel sortant depuis la ligne SFR | [SFR tarifs, 09/2026](https://static.s-sfr.fr/media/tarifs/s22026/sfr-bt-29092026.pdf) |
| **Effet sur la messagerie** | Le renvoi conditionnel remplace le renvoi vers la messagerie (123). `##002#` réactive la messagerie | [Mon Réceptionniste, 12/2026](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) |
| **Double appel** | Même risque qu'Orange. Désactiver avec `#43#` | *Non vérifié spécifiquement pour SFR* |
| **VoLTE / VoWiFi** | VoLTE fonctionne immédiatement quel que soit le téléphone (y compris importés). VoWiFi disponible | [Échos du Net, 12/2026](https://www.echosdunet.net/reseau-mobile/volte) |

**RED by SFR** utilise la même infrastructure réseau que SFR : mêmes codes, mêmes comportements. Source : [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-sfr-red.html).

---

### 2.3 Bouygues Telecom / B&You

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `**61*N°#` ou `**61*N°*11*délai#` (non-réponse), `**67*N°#` (occupé), `**62*N°#` (injoignable), `**004*N°#` (les 3) | [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-bouygues-b-and-you.html) |
| **Délai par défaut** | 20 secondes | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Délai maximal** | 30 secondes | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Réglage via application** | Serveur vocal 610 (gratuit) pour le renvoi inconditionnel. Codes GSM pour le conditionnel. App Bouygues : rubrique Téléphone > Renvoi d'appel | [Sylen, 12/2026](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) |
| **Coût du renvoi** | Inclus dans le forfait pour les destinations couvertes. Hors forfait : 0,50 €/min selon destination | [Sylen, 12/2026](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs) |
| **Effet sur la messagerie** | Le renvoi conditionnel remplace le renvoi vers la messagerie (660). `##002#` ou `#002#` réactive la messagerie | [Mon Réceptionniste, 12/2026](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) |
| **Double appel** | Même risque. Désactiver avec `#43#` | *Non vérifié spécifiquement pour Bouygues* |
| **VoLTE / VoWiFi** | VoLTE fonctionne immédiatement quel que soit le téléphone. VoWiFi disponible | [Échos du Net, 12/2026](https://www.echosdunet.net/reseau-mobile/volte) |
| **Annulation** | `##61#`, `##67#`, `##62#`, ou `#002#` (variante Bouygues de `##002#`) | [Bbox News, 12/2026](https://bbox-news.com/guides/telephonie-fixe-mobile/transfert-appel) |

**B&You** utilise le réseau Bouygues Telecom : mêmes codes, mêmes comportements. Source : [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-bouygues-b-and-you.html).

---

### 2.4 Free Mobile

| Élément | Valeur | Source · date |
| --- | --- | --- |
| **Codes d'activation** | `**61*N°#` ou `**61*N°*11*délai#` (non-réponse), `**67*N°#` (occupé), `**62*N°#` (injoignable). Le code `**004*` n'est **pas documenté** par Free | [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-free-mobile-freebox.html) |
| **Délai par défaut** | Non publié par Free | [Selectra, 12/2026](https://selectra.info/telecom/actualites/marche/delai-sonnerie-avant-repondeur-code-operateur) |
| **Délai maximal** | Non publié. Certaines sources indiquent 5-20 s, d'autres 5-30 s. **À vérifier lors des tests (H-05).** | [Subline, 12/2026](https://subline.fr/guides/renvoi-appel/free-mobile) |
| **Réglage via application** | Espace abonné Free Mobile > Gérer mon compte > Mes services > Renvoi d'appel (uniquement inconditionnel). Les renvois conditionnels se font par code GSM uniquement | [Rappli, 12/2026](https://www.rappli.fr/blog/renvoi-appel-free-mobile-freebox.html) |
| **Coût du renvoi** | **0,05 €/min** pour chaque appel renvoyé, même sur les forfaits illimités (19,99 € et 15,99 €). Renvoi vers la messagerie Free : gratuit | [Safina, 12/2026](https://safina.ai/fr/guides/renvoi-appels-free-mobile/) |
| **Destinations autorisées** | Numéros métropolitains uniquement : 01-05, 06, 07, 09. Pas de numéros courts, spéciaux, surtaxés, étranger ni outre-mer (brochure tarifaire Free, 07/2026) | [Accueil IA, 12/2026](https://accueil-ia.fr/en/guides/forward-calls-free-mobile/) |
| **Effet sur la messagerie** | Le renvoi conditionnel remplace le renvoi vers la messagerie Free (numéro 0695600XXX). `##002#` réactive la messagerie | [Mon Réceptionniste, 12/2026](https://monreceptionniste.fr/blog/renvoi-appel-secretariat-guide-operateurs.html) |
| **Double appel** | Même risque. Désactiver avec `#43#` | *Non vérifié spécifiquement pour Free* |
| **VoLTE / VoWiFi** | Quelques incompatibilités signalées, notamment sur des téléphones importés ou anciens. La VoLTE doit être activée dans l'espace abonné | [Échos du Net, 12/2026](https://www.echosdunet.net/reseau-mobile/volte) |

> ⚠️ **Free est l'opérateur le plus restrictif pour le renvoi d'appel :** coût de 0,05 €/min même en illimité, délai non publié, et `**004*` non documenté. C'est le candidat le plus risqué pour le renvoi conditionnel vers un numéro 09.

---

### 2.5 MVNO (opérateurs virtuels)

Les MVNO utilisent le réseau de leur opérateur hôte. Les codes GSM standard s'appliquent, mais certaines restrictions peuvent exister.

| MVNO | Réseau hôte | Codes GSM | Restrictions connues | Source · date |
| --- | --- | --- | --- | --- |
| **Prixtel** | SFR | Mêmes codes que SFR | Destinations limitées aux numéros français | [MonPetitForfait, 12/2026](https://www.monpetitforfait.com/toutes-les-aides/transfert-appels-prixtel) |
| **NRJ Mobile** | Bouygues | Mêmes codes que Bouygues | *Non vérifié* | [MonPetitForfait, 12/2026](https://www.monpetitforfait.com/toutes-les-aides/renvoi-appel-nrj-mobile) |
| **La Poste Mobile** | SFR | Mêmes codes que SFR | *Non vérifié* | *Non vérifié* |
| **Lycamobile** | Bouygues (puis SFR selon zone) | Codes GSM standard | Renvoi conditionnel peut être restreint sur certaines offres prépayées | *Non vérifié* |
| **Lebara** | SFR | Codes GSM standard | *Non vérifié* | *Non vérifié* |
| **YouPrice** | Orange ou SFR (au choix) | Codes du réseau choisi | *Non vérifié* | *Non vérifié* |

> Les MVNO n'ont souvent pas de documentation propre sur le renvoi conditionnel. Le test réel (H-05) est indispensable pour confirmer le fonctionnement.

---

## 3. Tableau de synthèse

| Opérateur | Délai par défaut | Délai max | Coût renvoi vers 09 | `**004*` | Réglage app/web | Restriction notable |
| --- | --- | --- | --- | --- | --- | --- |
| **Orange** | 20 s | ⚠️ à vérifier (20 s ou 30 s) | Inclus dans le forfait | Oui | Oui (app Orange) | Délai possiblement fixe |
| **Sosh** | 20 s | Idem Orange | Inclus | Oui | Oui (web) | Idem Orange |
| **SFR** | 15-20 s | 30 s | Inclus ou décompté | Oui | Oui (SFR & Moi) | — |
| **RED** | 15-20 s | 30 s | Inclus ou décompté | Oui | Oui (web) | — |
| **Bouygues** | 20 s | 30 s | Inclus (hors forfait : 0,50 €/min) | Oui | Partiel (610 pour inconditionnel) | — |
| **B&You** | 20 s | 30 s | Inclus | Oui | Non | — |
| **Free** | Non publié | ⚠️ à vérifier | **0,05 €/min** (même illimité) | Non documenté | Inconditionnel uniquement | Coût, délai, `**004*` |
| **Prixtel** (SFR) | Idem SFR | 30 s | Idem SFR | Oui | *Non vérifié* | Numéros français uniquement |
| **NRJ Mobile** (Bouygues) | Idem Bouygues | 30 s | Idem Bouygues | Oui | *Non vérifié* | *Non vérifié* |

---

## 4. Points d'attention pour le projet

1. **Messagerie écrasée.** L'activation du renvoi conditionnel vers le numéro 09 de la plateforme **remplace** le renvoi vers la messagerie de l'opérateur. L'artisan ne recevra plus de messages vocaux sur sa messagerie habituelle. La plateforme devra proposer un service de messagerie de secours (voir P1-11).

2. **Double appel à désactiver.** Si le double appel (signal d'appel) est actif, un appel entrant pendant une conversation sera mis en attente au lieu d'être renvoyé. Code de désactivation universel : `#43#`. Code de vérification : `*#43#`.

3. **Délai chez Orange.** L'information est contradictoire : le délai de 20 s pourrait être fixe ou paramétrable. Les tests H-05 trancheront. Si le délai est fixe à 20 s, cela reste acceptable (l'appelant attend 20 s avant d'être renvoyé vers la plateforme).

4. **Free est le cas le plus risqué.** Coût de 0,05 €/min à la charge de l'artisan, délai non publié, `**004*` non documenté. Il faut tester si le code fonctionne quand même et si le délai est suffisant.

5. **iOS.** Pas de menu pour le renvoi conditionnel. L'artisan devra composer les codes manuellement sur le clavier. L'assistant d'activation (P1-11) devra fournir un lien `tel:` cliquable.

6. **VoLTE/VoWiFi.** Quelques incompatibilités signalées sur Orange et Free avec des téléphones importés. Les tests doivent couvrir un téléphone récent et un plus ancien.

---

*Dernière mise à jour : 2026-12-03. Sources principales : pages d'aide opérateurs, Selectra, Sylen, Accueil IA, Rappli, Mon Réceptionniste, Safina. Chaque ligne indique sa source et sa date ; les éléments sans source fiable portent la mention « non vérifié ».*
