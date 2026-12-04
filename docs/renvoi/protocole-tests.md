# Protocole de test du renvoi d'appel conditionnel

Ce document décrit pas à pas comment tester le renvoi d'appel conditionnel vers le numéro 09 de la plateforme, opérateur par opérateur, sur iPhone et Android. Il est destiné au fondateur (tâche H-05). Aucune compétence technique n'est requise : il suffit de suivre les étapes dans l'ordre, téléphone en main.

Les résultats se reportent dans la [matrice de résultats](../resultats/matrice-renvoi.md).

---

## 1. Matériel nécessaire

| Élément | Description | Référence |
| --- | --- | --- |
| **Numéro 09 de destination** | Le numéro 09 de la plateforme, commandé via H-02. À défaut, utiliser un autre numéro fixe ou mobile de test qui décroche ou qui a un répondeur identifiable | H-02 |
| **SIM Orange ou Sosh** | Forfait avec appels illimités vers les fixes | H-03 |
| **SIM SFR ou RED** | Forfait avec appels illimités vers les fixes | H-03 |
| **SIM Bouygues ou B&You** | Forfait avec appels illimités vers les fixes | H-03 |
| **SIM Free Mobile** | Forfait (attention : 0,05 €/min par renvoi) | H-03 |
| **SIM MVNO** (au moins 1) | Prixtel (SFR) ou NRJ Mobile (Bouygues) recommandé | H-03 |
| **iPhone** | Modèle récent (iOS 17+), déverrouillé ou compatible avec les SIM ci-dessus | — |
| **Téléphone Android** | Modèle récent (Android 13+), déverrouillé | — |
| **Chronomètre** | L'application Horloge du téléphone suffit, ou un second appareil | — |
| **Téléphone d'appel** | Un autre téléphone pour appeler la SIM testée. Idéalement : un fixe (Livebox/Freebox) et un mobile d'un autre opérateur | — |
| **Fiche de résultats** | Imprimer ou ouvrir [matrice-renvoi.md](../resultats/matrice-renvoi.md) | — |

---

## 2. Préparation (à faire une seule fois)

### 2.1 Vérifier le numéro 09

1. Depuis un téléphone quelconque, **appeler le numéro 09**. Vérifier qu'il décroche ou que le répondeur se déclenche.
2. Si le numéro 09 n'est pas encore commandé, utiliser un numéro fixe personnel comme numéro de test temporaire.
3. **Noter le numéro 09 (ou de test)** : `____________________`

### 2.2 Préparer chaque SIM

Pour **chaque SIM** à tester :

1. **Insérer la SIM** dans le téléphone (iPhone ou Android selon le cas à tester).
2. **Vérifier le réseau** : le téléphone affiche le nom de l'opérateur (Orange, SFR, Bouygues, Free…) et au moins une barre de signal.
3. **Désactiver le Wi-Fi** (sauf pour le cas VoWiFi, plus tard).
4. **Annuler tous les renvois existants** : composer `##002#` puis appuyer sur le bouton d'appel (touche verte). Attendre le message de confirmation (vocal ou à l'écran).
5. **Vérifier qu'il n'y a plus de renvoi** : composer `*#61#` puis appel. L'écran doit indiquer « non activé » ou « désactivé ».
6. **Désactiver le double appel** : composer `#43#` puis appel. Attendre la confirmation.
7. **Vérifier la désactivation du double appel** : composer `*#43#` puis appel. L'écran doit indiquer « désactivé ».

> **Attention :** `##002#` désactive aussi le renvoi vers la messagerie de l'opérateur. L'artisan ne recevra plus de messages vocaux tant que le renvoi de test est actif. Pour restaurer la messagerie après les tests : voir la section « Nettoyage » en fin de document.

---

## 3. Cas de test

Chaque cas suit le même schéma : **préparer → activer → appeler → mesurer → noter → annuler**. Le numéro de destination est noté `N°09` ci-dessous.

---

### Cas 1 : Renvoi sur non-réponse (`**61*`)

**But :** vérifier que l'appel est renvoyé vers le numéro 09 quand on ne décroche pas, et mesurer le délai.

**Étapes :**

1. Sur le téléphone avec la SIM testée, **composer le code d'activation** :
   - `**61*N°09*11*20#` puis appel (renvoi après 20 secondes).
   - Attendre le message de confirmation.
2. **Vérifier** : composer `*#61#` puis appel. L'écran doit afficher le numéro 09 et le délai (20 s).
3. Depuis le **téléphone d'appel**, appeler le numéro de la SIM testée.
4. **Ne pas décrocher.** Lancer le chronomètre dès la première sonnerie entendue par l'appelant.
5. Attendre que l'appel soit transféré. **Arrêter le chronomètre** quand l'appelant entend le décrochage ou le message du numéro 09.
6. **Noter dans la matrice** :
   - Fonctionne : oui / non
   - Délai mesuré : ___ secondes
   - Remarque (qualité audio, message, comportement inattendu)
7. **Annuler** le renvoi : composer `##61#` puis appel.
8. **Vérifier l'annulation** : composer `*#61#`. Doit indiquer « désactivé ».

**Variante avec délai de 30 secondes :**

Répéter les étapes 1-8 avec `**61*N°09*11*30#`. Si le code échoue (message d'erreur), noter « 30 s refusé » dans la matrice.

---

### Cas 2 : Renvoi si occupé (`**67*`)

**But :** vérifier que l'appel est renvoyé vers le numéro 09 quand la ligne est occupée.

**Prérequis :** le double appel doit être désactivé (fait en préparation).

**Étapes :**

1. **Activer** le renvoi : composer `**67*N°09#` puis appel. Attendre la confirmation.
2. **Vérifier** : composer `*#67#` puis appel.
3. Depuis le téléphone testé, **passer un appel** vers un numéro quelconque (par exemple un service gratuit comme le 3131) et **rester en ligne**.
4. Depuis le **téléphone d'appel**, appeler le numéro de la SIM testée (qui est maintenant occupée).
5. L'appelant doit entendre le renvoi vers le numéro 09 (pas de tonalité « occupé »).
6. **Noter dans la matrice** :
   - Fonctionne : oui / non
   - Remarque
7. Raccrocher les deux appels.
8. **Annuler** : composer `##67#` puis appel.

---

### Cas 3 : Renvoi si injoignable (`**62*`)

**But :** vérifier que l'appel est renvoyé quand le téléphone est éteint ou hors réseau.

**Étapes :**

1. **Activer** le renvoi : composer `**62*N°09#` puis appel. Attendre la confirmation.
2. **Vérifier** : composer `*#62#` puis appel.
3. **Éteindre le téléphone** avec la SIM testée (appui long sur le bouton d'alimentation > Éteindre).
4. Attendre **1 minute** (le temps que le réseau détecte l'absence).
5. Depuis le **téléphone d'appel**, appeler le numéro de la SIM testée.
6. L'appelant doit entendre le renvoi vers le numéro 09.
7. **Noter dans la matrice** :
   - Fonctionne : oui / non
   - Remarque (délai avant renvoi, message intermédiaire)
8. **Rallumer** le téléphone. Attendre qu'il retrouve le réseau.
9. **Annuler** : composer `##62#` puis appel.

---

### Cas 4 : Renvoi combiné (`**004*`)

**But :** vérifier que les 3 renvois conditionnels s'activent en une seule commande.

**Étapes :**

1. **Activer** : composer `**004*N°09#` puis appel. Attendre la confirmation.
2. **Vérifier chaque type** :
   - `*#61#` : doit afficher le numéro 09.
   - `*#67#` : doit afficher le numéro 09.
   - `*#62#` : doit afficher le numéro 09.
3. **Tester le renvoi sur non-réponse** (cas 1, étapes 3-6) pour confirmer le fonctionnement.
4. **Noter dans la matrice** :
   - `**004*` accepté : oui / non
   - Les 3 vérifications positives : oui / non
5. **Annuler tout** : composer `##004#` puis appel (ou `##002#`).
6. **Vérifier l'annulation** de chaque type.

> **Note :** chez Free, `**004*` n'est pas documenté. Si le code échoue, noter « non supporté » et activer les 3 renvois séparément.

---

### Cas 5 : Vérification (`*#61#`)

**But :** confirmer que le code de vérification fonctionne et affiche les bonnes informations.

Ce cas est couvert par les vérifications des cas 1 à 4. **Noter dans la matrice** si l'affichage est clair et lisible (numéro de destination, délai).

---

### Cas 6 : Annulation (`##61#`)

**But :** confirmer que l'annulation fonctionne et que la messagerie se réactive.

Ce cas est couvert par les annulations des cas 1 à 4. **En plus**, après l'annulation :

1. Depuis le téléphone d'appel, appeler la SIM testée.
2. **Ne pas décrocher.**
3. Vérifier que l'appel finit par tomber sur la **messagerie vocale de l'opérateur** (pas sur le numéro 09).
4. **Noter dans la matrice** :
   - Messagerie restaurée : oui / non
   - Remarque

---

### Cas 7 : Double appel actif

**But :** vérifier l'interaction entre le double appel et le renvoi « si occupé ».

**Étapes :**

1. **Réactiver le double appel** : composer `*43#` puis appel.
2. **Activer le renvoi si occupé** : `**67*N°09#` puis appel.
3. Depuis le téléphone testé, **passer un appel** et rester en ligne.
4. Depuis le téléphone d'appel, **appeler** la SIM testée.
5. **Observer** : l'appel est-il renvoyé vers le numéro 09, ou le téléphone propose-t-il de basculer (signal d'appel) ?
6. **Noter dans la matrice** :
   - Renvoi déclenché malgré le double appel : oui / non
   - Comportement observé
7. **Annuler** : `##67#` et `#43#`.

> **Résultat attendu :** le double appel **empêche** le renvoi « si occupé ». C'est pourquoi il faut le désactiver.

---

### Cas 8 : VoLTE / VoWiFi

**But :** vérifier que le renvoi fonctionne quand la VoLTE ou la VoWiFi est active.

**Sous-cas 8a : VoLTE**

1. Dans les réglages du téléphone, **activer la VoLTE** (Réglages > Données cellulaires > Options > Voix et données > VoLTE activée).
2. **Activer le renvoi** sur non-réponse (`**61*N°09*11*20#`).
3. Depuis le téléphone d'appel, appeler la SIM testée. Ne pas décrocher.
4. **Noter** si le renvoi se déclenche normalement.
5. **Annuler** le renvoi.

**Sous-cas 8b : VoWiFi (appel Wi-Fi)**

1. **Activer le Wi-Fi** et les **appels Wi-Fi** (Réglages > Téléphone > Appels Wi-Fi sur iPhone, ou Réglages > Connexions > Appels Wi-Fi sur Android).
2. **Désactiver les données mobiles** pour forcer l'utilisation du Wi-Fi.
3. **Activer le renvoi** sur non-réponse (`**61*N°09*11*20#`).
4. Depuis le téléphone d'appel, appeler la SIM testée. Ne pas décrocher.
5. **Noter** si le renvoi se déclenche normalement.
6. **Réactiver les données mobiles.** Annuler le renvoi.

---

### Cas 9 : Mode avion

**But :** vérifier que le renvoi « si injoignable » fonctionne en mode avion.

**Étapes :**

1. **Activer le renvoi si injoignable** : `**62*N°09#` puis appel.
2. **Activer le mode avion** (balayer vers le bas ou vers le haut selon le téléphone, appuyer sur l'icône avion).
3. Attendre **1 minute**.
4. Depuis le téléphone d'appel, appeler la SIM testée.
5. L'appelant doit entendre le renvoi vers le numéro 09.
6. **Noter dans la matrice** :
   - Fonctionne : oui / non
   - Délai avant renvoi : ___ secondes
7. **Désactiver le mode avion.** Annuler le renvoi (`##62#`).

---

### Cas 10 : Appel depuis un fixe

**But :** vérifier que le renvoi fonctionne quand l'appelant est sur un téléphone fixe.

**Étapes :**

1. **Activer le renvoi** sur non-réponse (`**61*N°09*11*20#`).
2. Depuis un **téléphone fixe** (Livebox, Freebox ou autre), appeler la SIM testée.
3. Ne pas décrocher.
4. **Mesurer** le délai et noter le résultat.
5. **Annuler** le renvoi.

---

### Cas 11 : Appel depuis un mobile d'un autre opérateur

**But :** vérifier que le renvoi fonctionne quel que soit l'opérateur de l'appelant.

**Étapes :**

1. **Activer le renvoi** sur non-réponse (`**61*N°09*11*20#`).
2. Depuis un **mobile d'un opérateur différent** de la SIM testée, appeler la SIM testée.
3. Ne pas décrocher.
4. **Mesurer** le délai et noter le résultat.
5. **Annuler** le renvoi.

> **Note :** si possible, tester avec 2 opérateurs appelants différents (par exemple un Orange qui appelle un SFR, et un Free qui appelle un SFR).

---

### Cas 12 : Retour à la messagerie après annulation

**But :** confirmer que la messagerie vocale de l'opérateur se réactive correctement après l'annulation de tous les renvois.

**Étapes :**

1. **S'assurer que tous les renvois sont annulés** : composer `##002#` puis appel.
2. Depuis le téléphone d'appel, appeler la SIM testée.
3. **Ne pas décrocher.** Attendre que la messagerie se déclenche.
4. **Vérifier** : c'est bien la messagerie de l'opérateur (888 pour Orange, 123 pour SFR, 660 pour Bouygues, messagerie Free) ?
5. **Laisser un message vocal.**
6. Sur le téléphone testé, **consulter la messagerie** : le message est-il arrivé ?
7. **Noter dans la matrice** :
   - Messagerie restaurée : oui / non
   - Message reçu : oui / non

---

## 4. Ordre recommandé des tests

Pour chaque SIM, sur chaque téléphone (iPhone et Android) :

1. Préparation (§ 2.2)
2. Cas 1 : non-réponse 20 s, puis 30 s
3. Cas 2 : occupé
4. Cas 3 : injoignable
5. Cas 4 : combiné `**004*`
6. Cas 7 : double appel actif
7. Cas 8a : VoLTE
8. Cas 8b : VoWiFi
9. Cas 9 : mode avion
10. Cas 10 : appel depuis un fixe
11. Cas 11 : appel depuis un autre opérateur mobile
12. Cas 12 : retour à la messagerie
13. Nettoyage (§ 5)

**Durée estimée :** 15-20 minutes par SIM × téléphone. Avec 5 SIM × 2 téléphones = 10 combinaisons, compter une demi-journée.

---

## 5. Nettoyage après les tests

Après tous les tests sur une SIM :

1. **Annuler tous les renvois** : `##002#` puis appel.
2. **Réactiver le double appel** (si souhaité) : `*43#` puis appel.
3. **Vérifier la messagerie** : appeler la SIM, ne pas décrocher, vérifier que la messagerie de l'opérateur reprend la main.
4. Si la messagerie ne se réactive pas automatiquement :
   - Orange : composer `**61*888*11*20#` puis appel.
   - SFR : composer `**61*123#` puis appel.
   - Bouygues : composer `**61*660#` puis appel.
   - Free : composer `**61*0695600XXX#` (remplacer XXX par les 3 derniers chiffres du numéro Free) puis appel.

---

## 6. Règle de décision pour la porte 0

Voir la section dédiée dans la [matrice de résultats](../resultats/matrice-renvoi.md#règle-de-décision-pour-la-porte-0).

**Critère de la porte 0 :** le renvoi conditionnel vers un numéro 09 fonctionne chez **au moins 3 opérateurs de réseau sur 4** (Orange, SFR, Bouygues, Free).

Un opérateur « fonctionne » si et seulement si :

1. Le renvoi sur non-réponse (`**61*`) se déclenche et arrive au numéro 09.
2. Le délai mesuré est compris entre 15 et 30 secondes (ou configurable dans cette plage).
3. Le renvoi si occupé (`**67*`) ou si injoignable (`**62*`) fonctionne au moins une fois sur deux.
4. L'annulation (`##61#` ou `##002#`) restaure la messagerie de l'opérateur.

**Sont acceptables mais notés comme limites :**
- Un coût de renvoi (Free : 0,05 €/min).
- Un délai fixe (Orange : 20 s) non paramétrable.
- L'absence de `**004*` (Free) : il suffit d'activer les 3 renvois séparément.

**Sont bloquants (l'opérateur ne « fonctionne pas ») :**
- Le renvoi sur non-réponse ne se déclenche pas du tout.
- L'appel n'arrive jamais au numéro 09.
- La messagerie ne se restaure pas après annulation.
- Le délai est inférieur à 10 secondes et non paramétrable.

---

*Dernière mise à jour : 2026-12-03. Référence des codes : [codes-operateurs.md](codes-operateurs.md).*
