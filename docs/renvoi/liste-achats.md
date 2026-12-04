# Liste d'achats — Cartes SIM de test (H-03)

Ce document liste les cartes SIM à se procurer pour exécuter la [matrice de tests du renvoi d'appel](protocole-tests.md). L'objectif est de couvrir les 4 opérateurs de réseau (Orange, SFR, Bouygues, Free) plus au moins un MVNO, sur un iPhone et un Android.

---

## Principe

Le fondateur dispose déjà d'un forfait personnel chez un opérateur (à préciser) : il compte pour cet opérateur. Il faut compléter avec des SIM pour les autres opérateurs de réseau et un MVNO, soit **4 ou 5 SIM** à se procurer pour 5 lignes au total (voir le [protocole](protocole-tests.md#1-matériel-nécessaire)).

> **Important :** toutes les SIM doivent permettre les **appels sortants** (pour composer les codes GSM), les **appels entrants** et **le renvoi d'appel**. Les offres « data only » ne conviennent pas.

> **Attention aux offres prépayées et bloquées :** chez Orange, le renvoi d'appel est **indisponible sur Mobicarte (prépayé) et sur les forfaits bloqués** ([Livebox News](https://livebox-news.com/orange-france-telecom/demarches/transfert-appel), page du 2026-10-26, et [Sylen](https://sylen.ai/ressources/transfert-appel-renvoi-guide-operateurs), consultés le 2026-12-04). Pour SFR La Carte et la carte prépayée Bouygues, aucune source consultée ne dit si le renvoi conditionnel est ouvert (**non vérifié**). Par prudence, ce kit conseille des **forfaits sans engagement non bloqués**, résiliables après les tests. **Demander en boutique, avant d'acheter, si l'offre permet le renvoi d'appel.**

---

## Lignes recommandées

Les offres et les prix ci-dessous sont des **ordres de grandeur non sourcés, à vérifier en boutique ou sur le site de l'opérateur le jour de l'achat** : les gammes changent souvent.

| N° | Opérateur | Réseau | Offre recommandée | Prix indicatif (à vérifier) | Où acheter | Remarque |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Orange** (ou Sosh) | Orange | Forfait sans engagement **non bloqué** (Sosh ou Orange) | 5 € à 15 € le premier mois | Boutique Orange, en ligne (sosh.fr, orange.fr) | **Pas de Mobicarte ni de forfait bloqué** : renvoi indisponible |
| 2 | **SFR** (ou RED) | SFR | Forfait sans engagement RED by SFR (ou SFR La Carte si la boutique confirme que le renvoi est ouvert) | 5 € à 15 € | Boutique SFR, en ligne (red-by-sfr.fr) | Demander si le renvoi d'appel est ouvert |
| 3 | **Bouygues Telecom** (ou B&You) | Bouygues | Forfait sans engagement B&You (ou carte prépayée si la boutique confirme le renvoi) | 5 € à 15 € | Boutique Bouygues, en ligne | Demander si le renvoi d'appel est ouvert |
| 4 | **Free Mobile** | Free | Forfait à 2 €/mois sans engagement | 2 € + frais de SIM | Borne Free, en ligne (mobile.free.fr) | Le renvoi coûte 0,05 €/min même en illimité ([codes-operateurs.md § 2.4](codes-operateurs.md#24-free-mobile)) |
| 5 | **MVNO** : Prixtel | SFR ou Orange selon la ligne | Forfait sans engagement Prixtel | 5 € à 15 € | En ligne (prixtel.com) | Seul MVNO dont une source décrit le renvoi et le retour de la messagerie ([codes-operateurs.md § 2.5](codes-operateurs.md#25-mvno-opérateurs-virtuels)). Noter le réseau hôte de la ligne reçue |

---

## Matériel supplémentaire

| Élément | Déjà disponible ? | Action si non |
| --- | --- | --- |
| **iPhone** (iOS 17 ou plus récent, déverrouillé) | ☐ oui ☐ non | Utiliser l'iPhone personnel du fondateur, ou emprunter un modèle récent |
| **Android** (Android 13 ou plus récent, déverrouillé) | ☐ oui ☐ non | Un modèle d'entrée de gamme suffit (Samsung Galaxy A, Xiaomi Redmi) ; prix neuf de l'ordre de 100 à 150 € (à vérifier) |
| **Téléphone fixe** (Livebox/Freebox) | ☐ oui ☐ non | Utiliser la box internet du fondateur |
| **Numéro 09 de destination** | ☐ oui ☐ non | Commandé via H-02 ; à défaut, utiliser un fixe personnel comme numéro de test |

---

## Budget estimé

| Poste | Montant estimé |
| --- | --- |
| 3 ou 4 lignes de réseau (en plus du forfait personnel), premier mois | 15 € à 50 € |
| 1 ligne MVNO, premier mois | 5 € à 15 € |
| Hors forfait éventuel (renvois Free, appels de test) | 5 € à 10 € |
| **Total lignes** | **25 € à 75 €** |
| Android d'occasion (si nécessaire) | 50 € à 100 € |
| **Total maximal (avec Android)** | **75 € à 175 €** |

> **Économie :** si le fondateur a déjà un forfait chez un des 4 opérateurs, il n'a pas besoin d'acheter la SIM prépayée correspondante. Avec un forfait Orange personnel non bloqué, il ne faut que 3 lignes (SFR, Bouygues, Free) + 1 MVNO.

---

## Conseils d'achat

1. **Acheter en boutique ou tabac** : activation immédiate et SIM physique (pas d'attente de livraison). Un justificatif d'identité peut être demandé.
2. **Éviter les eSIM pour les tests** : certaines offres prépayées ne sont disponibles qu'en SIM physique. Les eSIM fonctionnent mais compliquent le passage d'un téléphone à l'autre.
3. **Vérifier que le renvoi est ouvert** : composer `*#61#` dès la mise en service. Un message d'erreur ou « service non disponible » peut signaler une offre sans renvoi.
4. **Free Mobile forfait 2 € :** sans engagement ; les minutes renvoyées sont décomptées des 2 h incluses puis facturées 0,05 €/min ([Accueil IA, Free](https://accueil-ia.fr/en/guides/forward-calls-free-mobile/), page du 2026-07-27, consulté le 2026-12-04).
5. **Après les tests** : garder les lignes si les tests de bout en bout (P1-13) et le pilote (P1-14) sont proches, sinon résilier les forfaits sans engagement et en reprendre le moment venu.

---

*Dernière mise à jour : 2026-12-04 (CORR-1). Référence : [protocole-tests.md](protocole-tests.md). Prix indicatifs non sourcés : à vérifier le jour de l'achat.*
