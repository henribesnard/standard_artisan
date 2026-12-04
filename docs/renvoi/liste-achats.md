# Liste d'achats — Cartes SIM de test (H-03)

Ce document liste les cartes SIM prépayées à acheter pour exécuter la [matrice de tests du renvoi d'appel](protocole-tests.md). L'objectif est de couvrir les 4 opérateurs de réseau (Orange, SFR, Bouygues, Free) plus au moins un MVNO, sur un iPhone et un Android.

---

## Principe

Le fondateur dispose déjà d'un forfait personnel chez un opérateur (à préciser). Il faut compléter avec des SIM prépayées pour les opérateurs manquants. Les SIM prépayées suffisent : les tests de renvoi ne consomment que quelques appels courts.

> **Important :** toutes les SIM doivent permettre les **appels sortants** (pour composer les codes GSM) et les **appels entrants** (pour recevoir les appels de test). Les offres « data only » ne conviennent pas.

---

## SIM recommandées

| N° | Opérateur | Réseau | Offre recommandée | Prix estimé | Où acheter | Remarque |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Orange** (ou Sosh) | Orange | Orange Mobicarte — offre Mini web (2,99 €) ou recharge 5 € | 2,99 € à 10 € | Boutique Orange, tabac, en ligne (orange.fr) | SIM physique classique. Sosh ne propose pas de prépayé : prendre Orange Mobicarte |
| 2 | **SFR** (ou RED) | SFR | SFR La Carte — kit SIM (4,99 €) | 4,99 € | Boutique SFR, tabac, en ligne (sfr.fr) | RED ne propose pas de prépayé classique : prendre SFR La Carte |
| 3 | **Bouygues Telecom** | Bouygues | Bouygues Carte prépayée (à partir de 5 €) | 5 € à 10 € | Boutique Bouygues, tabac | B&You ne propose pas de prépayé : prendre Bouygues classique |
| 4 | **Free Mobile** | Free | Pass Free S (4,99 €) | 4,99 € | Borne Free (Maison de la Presse, centres commerciaux) ou en ligne (mobile.free.fr) | ⚠️ Vérifier que le Pass permet les appels voix (pas seulement data). Sinon, prendre le forfait 2 € (sans engagement) |
| 5 | **MVNO** : NRJ Mobile | Bouygues | Offre prépayée NRJ Mobile ou forfait sans engagement | 5 € à 10 € | En ligne (nrjmobile.fr), tabac | Alternative : Prixtel (SFR), La Poste Mobile (SFR), ou Lycamobile (Bouygues/SFR) |

---

## Matériel supplémentaire

| Élément | Déjà disponible ? | Action si non |
| --- | --- | --- |
| **iPhone** (iOS 17+, déverrouillé) | ☐ oui ☐ non | Utiliser l'iPhone personnel du fondateur, ou emprunter un modèle récent |
| **Android** (Android 13+, déverrouillé) | ☐ oui ☐ non | Un modèle d'entrée de gamme suffit (Samsung Galaxy A, Xiaomi Redmi) ; prix neuf ~100-150 € |
| **Téléphone fixe** (Livebox/Freebox) | ☐ oui ☐ non | Utiliser la box internet du fondateur |
| **Numéro 09 de destination** | ☐ oui ☐ non | Commandé via H-02 ; à défaut, utiliser un fixe personnel comme numéro de test |

---

## Budget estimé

| Poste | Montant estimé |
| --- | --- |
| 3 à 4 cartes SIM prépayées (en plus du forfait personnel) | 15 € à 30 € |
| 1 SIM MVNO | 5 € à 10 € |
| Recharges éventuelles (si crédit insuffisant) | 10 € à 20 € |
| **Total SIM** | **30 € à 60 €** |
| Android d'occasion (si nécessaire) | 50 € à 100 € |
| **Total maximal (avec Android)** | **80 € à 160 €** |

> **Économie :** si le fondateur a déjà un forfait chez un des 4 opérateurs, il n'a pas besoin d'acheter la SIM prépayée correspondante. Avec un forfait Orange personnel, il ne faut que 3 SIM prépayées (SFR, Bouygues, Free) + 1 MVNO.

---

## Conseils d'achat

1. **Acheter en boutique ou tabac** : activation immédiate et SIM physique (pas d'attente de livraison). Un justificatif d'identité peut être demandé.
2. **Éviter les eSIM pour les tests** : certaines offres prépayées ne sont disponibles qu'en SIM physique. Les eSIM fonctionnent mais compliquent le passage d'un téléphone à l'autre.
3. **Vérifier le crédit d'appel** : chaque SIM doit avoir au moins 2 € de crédit voix pour composer les codes et recevoir les appels. Recharger si nécessaire.
4. **Free Mobile forfait 2 € :** si le Pass Free S ne permet pas les appels voix, le forfait à 2 €/mois (sans engagement, résiliable immédiatement après les tests) est l'alternative la plus simple. Il inclut 2h d'appels.
5. **Conserver les SIM après les tests** : elles serviront pour les tests de bout en bout (P1-13) et le pilote (P1-14).

---

*Dernière mise à jour : 2026-12-03. Référence : [protocole-tests.md](protocole-tests.md). Prix constatés en ligne en décembre 2026.*
