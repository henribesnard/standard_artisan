# Protocole de test du renvoi d'appel conditionnel

Ce document décrit pas à pas comment tester le renvoi d'appel conditionnel vers un numéro 09 (celui de la plateforme, ou un numéro de test). Il est concu pour etre suivi par une personne non technique, telephone en main.

Les codes GSM utilisés ici sont détaillés dans [codes-operateurs.md](codes-operateurs.md). Les résultats sont à reporter dans [docs/resultats/matrice-renvoi.md](../resultats/matrice-renvoi.md).

---

## 1. Matériel nécessaire

| Élément | Détail |
| --- | --- |
| **Cartes SIM** | 5 cartes SIM prépayées actives avec du crédit voix : Orange (ou Sosh), SFR, Bouygues, Free, 1 MVNO (par exemple NRJ Mobile). Voir [liste-achats.md](liste-achats.md) |
| **iPhone** | Un iPhone récent (iOS 16+), déverrouillé tous opérateurs |
| **Android** | Un téléphone Android récent (Android 12+), déverrouillé tous opérateurs |
| **Numéro 09 de destination** | Le numéro 09 de la plateforme (H-02) ou, à défaut, un autre numéro fixe 09 que vous pouvez surveiller (un fixe Freebox, Livebox ou un numéro SIP de test) |
| **Téléphone fixe** | Un poste fixe (ou une Livebox/Freebox) pour le cas 10 |
| **Chronomètre** | Le chronomètre du téléphone, ou une montre |
| **Ce protocole imprimé** | Pour cocher les cas au fur et à mesure |
| **La grille de résultats** | [matrice-renvoi.md](../resultats/matrice-renvoi.md), ouverte sur un ordinateur ou imprimée |

---

## 2. Préparation (à faire une seule fois par SIM)

Pour chaque carte SIM, avant de commencer les tests :

1. **Insérer la SIM** dans le téléphone (iPhone ou Android selon le tour).
2. **Vérifier le réseau** : attendre que le nom de l'opérateur s'affiche en haut de l'écran. Passer un appel sortant rapide pour confirmer que la ligne fonctionne.
3. **Désactiver le WiFi** : couper le WiFi dans les réglages (sauf pour le cas 8b VoWiFi).
4. **Annuler tous les renvois existants** : composer sur le clavier du téléphone :
   ```
   ##002#
   ```
   Appuyer sur Appeler. Attendre le message de confirmation (écran ou notification).
5. **Désactiver le signal d'appel (double appel)** : composer :
   ```
   #43#
   ```
   Appuyer sur Appeler. Attendre la confirmation.
6. **Vérifier qu'aucun renvoi n'est actif** : composer `*#61#` puis Appeler. L'écran doit indiquer qu'aucun renvoi n'est actif, ou afficher le numéro de la messagerie de l'opérateur (c'est normal, cela signifie que le renvoi par défaut vers la messagerie est en place).

> **Astuce iPhone :** iOS ne propose pas de menu pour le renvoi conditionnel. Tous les codes (`**61*`, `**67*`, etc.) se composent sur le clavier du téléphone (icone Clavier en bas de l'app Téléphone), puis on appuie sur le bouton vert Appeler.

---

## 3. Cas de test

Pour chaque cas, le schéma est le meme :
1. **Préparer** : mettre le téléphone dans l'état décrit.
2. **Activer** : composer le code indiqué et appuyer sur Appeler.
3. **Appeler** : depuis un autre téléphone, appeler le numéro de la SIM testée.
4. **Mesurer** : déclencher le chronomètre quand la sonnerie commence, l'arreter quand l'appel bascule (tonalité différente, décrochage du 09, messagerie).
5. **Noter** : reporter le résultat dans la grille.
6. **Annuler** : composer le code d'annulation et appuyer sur Appeler.

---

### Cas 1a — Renvoi sur non-réponse, délai 20 s

**But :** vérifier que l'appel est renvoyé vers le 09 après 20 secondes de sonnerie sans réponse.

| Étape | Action |
| --- | --- |
| Activer | Composer `**61*09XXXXXXXX*11*20#` (remplacer `09XXXXXXXX` par le numéro 09) puis Appeler |
| Vérifier | Composer `*#61#` puis Appeler. L'écran doit afficher le numéro 09 et le délai 20 s |
| Appeler | Depuis un autre téléphone, appeler le numéro de la SIM. **Ne pas décrocher.** |
| Mesurer | Chronomètre : du début de la sonnerie jusqu'au basculement. Noter le délai |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s. Le 09 sonne ou décroche |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 1b — Renvoi sur non-réponse, délai 30 s

**But :** vérifier que le délai de 30 s fonctionne (délai maximal documenté).

| Étape | Action |
| --- | --- |
| Activer | Composer `**61*09XXXXXXXX*11*30#` puis Appeler |
| Vérifier | Composer `*#61#` puis Appeler. L'écran doit afficher le délai 30 s |
| Appeler | Depuis un autre téléphone, appeler le numéro de la SIM. **Ne pas décrocher.** |
| Mesurer | Chronomètre : du début de la sonnerie jusqu'au basculement. Noter le délai |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 30 s |
| Annuler | Composer `##61#` puis Appeler |

> **Note Orange :** si le délai reste à 20 s malgré la demande de 30 s, cela confirme que le délai est fixe chez Orange (voir [codes-operateurs.md](codes-operateurs.md), section Orange).

---

### Cas 2 — Renvoi si occupé

**But :** vérifier que l'appel est renvoyé vers le 09 quand la ligne est occupée.

| Étape | Action |
| --- | --- |
| Préparer | S'assurer que le signal d'appel est désactivé (`#43#`) |
| Activer | Composer `**67*09XXXXXXXX#` puis Appeler |
| Appeler | Depuis la SIM testée, appeler un numéro quelconque et rester en ligne. Depuis un autre téléphone, appeler le numéro de la SIM testée |
| Mesurer | L'appel doit basculer immédiatement (pas de sonnerie) |
| Résultat attendu | L'appelant entend une tonalité différente puis le 09 sonne ou décroche |
| Annuler | Raccrocher l'appel en cours. Composer `##67#` puis Appeler |

---

### Cas 3 — Renvoi si injoignable

**But :** vérifier que l'appel est renvoyé vers le 09 quand le téléphone est éteint ou hors réseau.

| Étape | Action |
| --- | --- |
| Activer | Composer `**62*09XXXXXXXX#` puis Appeler |
| Préparer | **Éteindre le téléphone** (maintenir le bouton, puis Éteindre) |
| Appeler | Depuis un autre téléphone, appeler le numéro de la SIM. Attendre quelques secondes |
| Résultat attendu | L'appel est renvoyé vers le 09 (sans sonnerie préalable, ou après une brève attente réseau) |
| Annuler | Rallumer le téléphone, attendre le réseau. Composer `##62#` puis Appeler |

---

### Cas 4 — Renvoi combiné (les 3 conditionnels)

**But :** vérifier que le code `**004*` active les 3 renvois en une seule commande.

| Étape | Action |
| --- | --- |
| Activer | Composer `**004*09XXXXXXXX#` puis Appeler |
| Vérifier | Composer `*#61#`, `*#67#`, `*#62#` tour à tour. Les trois doivent afficher le numéro 09 |
| Tester non-réponse | Appeler la SIM depuis un autre téléphone, ne pas décrocher. L'appel doit basculer vers le 09 |
| Tester occupé | Passer un appel depuis la SIM, puis appeler la SIM. L'appel doit basculer vers le 09 |
| Tester injoignable | Éteindre le téléphone, appeler la SIM. L'appel doit basculer vers le 09 |
| Annuler | Rallumer, puis composer `##004#` puis Appeler. Vérifier avec `*#61#` que le renvoi est annulé |

> **Note Free :** le code `**004*` n'est pas documenté par Free. S'il ne fonctionne pas, activer les 3 renvois séparément (`**61*`, `**67*`, `**62*`). Noter « `**004*` non supporté » dans la grille.

---

### Cas 5 — Vérification de l'état du renvoi

**But :** vérifier que les codes de consultation affichent les informations correctes.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi sur non-réponse : `**61*09XXXXXXXX*11*20#` |
| Vérifier | Composer `*#61#` puis Appeler |
| Résultat attendu | L'écran affiche le numéro 09 et le délai (20 s). Si le délai n'apparait pas, noter « délai non affiché » |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 6 — Annulation du renvoi

**But :** vérifier que l'annulation fonctionne et que le renvoi est bien supprimé.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi sur non-réponse : `**61*09XXXXXXXX*11*20#` |
| Annuler | Composer `##61#` puis Appeler |
| Vérifier | Composer `*#61#`. L'écran doit indiquer qu'aucun renvoi n'est actif (ou que le renvoi est vers la messagerie) |
| Tester | Appeler la SIM depuis un autre téléphone, ne pas décrocher. L'appel doit aller vers la messagerie de l'opérateur, **pas** vers le 09 |

---

### Cas 7 — Signal d'appel (double appel) actif

**But :** vérifier que le signal d'appel empêche le renvoi « si occupé ».

| Étape | Action |
| --- | --- |
| Préparer | Réactiver le signal d'appel : composer `*43#` puis Appeler |
| Activer | Composer `**67*09XXXXXXXX#` puis Appeler |
| Tester | Depuis la SIM, passer un appel et rester en ligne. Depuis un autre téléphone, appeler la SIM |
| Résultat attendu | L'appel n'est **pas** renvoyé vers le 09 : l'appelant entend une sonnerie ou un bip, l'écran du téléphone testé affiche un appel en attente |
| Annuler | Raccrocher. Composer `##67#` puis Appeler. Désactiver le signal d'appel : `#43#` |

> **Important :** ce cas confirme qu'il faut désactiver le signal d'appel (`#43#`) pour que le renvoi « si occupé » fonctionne. L'artisan devra le savoir.

---

### Cas 8a — VoLTE activée

**But :** vérifier que le renvoi fonctionne avec la VoLTE (appels en 4G).

| Étape | Action |
| --- | --- |
| Préparer | Vérifier que la VoLTE est activée : Réglages > Données cellulaires > Options > Voix et données > VoLTE activé (iPhone) ou Réglages > Connexions > Réseaux mobiles > VoLTE (Android). Si l'option n'existe pas, noter « VoLTE non disponible » |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Tester | Depuis un autre téléphone, appeler la SIM, ne pas décrocher |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s, comme en cas 1a |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 8b — VoWiFi (appels WiFi)

**But :** vérifier que le renvoi fonctionne avec les appels WiFi.

| Étape | Action |
| --- | --- |
| Préparer | Activer le WiFi et les appels WiFi : Réglages > Téléphone > Appels WiFi (iPhone) ou Réglages > Connexions > Appels WiFi (Android). Si l'option n'existe pas, noter « VoWiFi non disponible » |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Tester | Depuis un autre téléphone, appeler la SIM, ne pas décrocher |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s |
| Annuler | Composer `##61#` puis Appeler. Désactiver le WiFi pour reprendre les tests suivants en réseau mobile |

---

### Cas 9 — Mode avion

**But :** vérifier que le renvoi « si injoignable » fonctionne en mode avion (sans éteindre le téléphone).

| Étape | Action |
| --- | --- |
| Activer | Composer `**62*09XXXXXXXX#` puis Appeler |
| Préparer | Activer le mode avion (balayer depuis le haut de l'écran, appuyer sur l'icone avion) |
| Appeler | Depuis un autre téléphone, appeler la SIM |
| Résultat attendu | L'appel est renvoyé vers le 09 (le réseau considère le téléphone comme injoignable) |
| Annuler | Désactiver le mode avion, attendre le réseau. Composer `##62#` puis Appeler |

---

### Cas 10 — Appel depuis un fixe

**But :** vérifier que le renvoi fonctionne quand l'appel vient d'un poste fixe.

| Étape | Action |
| --- | --- |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Appeler | Depuis un **téléphone fixe** (Livebox, Freebox, poste filaire), appeler le numéro de la SIM. Ne pas décrocher |
| Mesurer | Chronomètre : du début de la sonnerie au basculement |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 11 — Appel depuis un mobile d'un autre opérateur

**But :** vérifier que l'opérateur de l'appelant ne change rien au renvoi.

| Étape | Action |
| --- | --- |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Appeler | Depuis un téléphone mobile d'un **opérateur différent** de celui de la SIM testée, appeler le numéro de la SIM. Ne pas décrocher |
| Mesurer | Chronomètre : du début de la sonnerie au basculement |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s, comme pour les appels intra-opérateur |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 12 — Restauration de la messagerie après annulation

**But :** vérifier que la messagerie vocale de l'opérateur se réactive quand on annule le renvoi.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi : `**61*09XXXXXXXX*11*20#` |
| Annuler | Composer `##002#` puis Appeler (annule tous les renvois) |
| Appeler | Depuis un autre téléphone, appeler la SIM, ne pas décrocher. Attendre la fin de la sonnerie |
| Résultat attendu | L'appel bascule vers la **messagerie vocale de l'opérateur** (pas vers le 09). On entend le message d'accueil de la messagerie |
| Si échec | Si la messagerie ne se réactive pas, essayer de rappeler le numéro de messagerie de l'opérateur (888 pour Orange, 123 pour SFR, 660 pour Bouygues, 666 pour Free) pour la réactiver manuellement. Noter « restauration manuelle nécessaire » dans la grille |

---

## 4. Ordre recommandé

Pour chaque SIM, sur chaque téléphone (iPhone puis Android) :

1. Préparation (section 2)
2. Cas 1a (non-réponse 20 s)
3. Cas 1b (non-réponse 30 s)
4. Cas 2 (occupé)
5. Cas 3 (injoignable)
6. Cas 4 (combiné `**004*`)
7. Cas 5 (vérification)
8. Cas 6 (annulation)
9. Cas 7 (signal d'appel)
10. Cas 8a (VoLTE)
11. Cas 8b (VoWiFi)
12. Cas 9 (mode avion)
13. Cas 10 (appel depuis un fixe)
14. Cas 11 (appel depuis un mobile d'un autre opérateur)
15. Cas 12 (restauration messagerie)
16. Nettoyage (section 5)

> **Estimation de durée :** 15 à 20 minutes par SIM par téléphone. Avec 5 SIM et 2 téléphones, compter une demi-journée (3 à 4 heures avec les pauses et les changements de SIM).

---

## 5. Nettoyage (après chaque SIM)

Après avoir terminé tous les cas pour une SIM :

1. Composer `##002#` puis Appeler (annuler tous les renvois).
2. Réactiver le signal d'appel si souhaité : `*43#` puis Appeler.
3. Vérifier que la messagerie fonctionne : appeler la SIM depuis un autre téléphone, ne pas décrocher, attendre la messagerie.
4. Retirer la SIM et passer à la suivante.

---

## 6. Règle de décision — Porte 0

La porte 0 demande : **le renvoi conditionnel fonctionne chez au moins 3 opérateurs de réseau sur 4**.

### Un opérateur « fonctionne » si les 4 conditions suivantes sont remplies :

1. **Le renvoi sur non-réponse** (`**61*`) se déclenche et l'appel atteint le numéro 09 (cas 1a ou 1b).
2. **Le délai mesuré est entre 15 et 30 secondes** (cas 1a ou 1b). Un délai inférieur à 15 s est trop court (l'appelant n'a pas le temps de patienter), un délai supérieur à 30 s est trop long (l'appelant a raccroché).
3. **Au moins un autre renvoi conditionnel fonctionne** parmi : occupé (cas 2), injoignable (cas 3), ou combiné (cas 4).
4. **La messagerie vocale se restaure** après annulation du renvoi (cas 12).

### Verdict de la porte 0

| Opérateurs qui fonctionnent | Verdict | Action |
| --- | --- | --- |
| **4 sur 4** | GO | Tous les opérateurs sont compatibles |
| **3 sur 4** | GO avec documentation | L'opérateur incompatible est documenté et l'artisan est prévenu lors de l'activation |
| **2 sur 4** | GO conditionnel | Le risque est élevé. Restreindre le pilote aux opérateurs compatibles, documenter les limites |
| **1 sur 4 ou 0** | NO GO | Le renvoi d'appel conditionnel n'est pas viable. Explorer des alternatives (SIM data + SIP, numéro virtuel) |

### Limites acceptables (ne bloquent pas la porte 0)

- Le délai est fixe (non configurable) mais entre 15 et 30 s.
- Le code `**004*` ne fonctionne pas, mais les 3 renvois séparés fonctionnent.
- Le coût du renvoi est à la charge de l'artisan (Free : 0,05 euro/min), si c'est documenté.
- La VoWiFi ne fonctionne pas, mais le renvoi fonctionne en réseau mobile classique.

### Points bloquants (font échouer un opérateur)

- Le renvoi sur non-réponse ne se déclenche pas du tout.
- L'appel n'atteint pas le numéro 09 (erreur, tonalité d'occupation, messagerie malgré le renvoi).
- Le délai est inférieur à 10 s ou supérieur à 45 s.
- La messagerie vocale ne se restaure pas et ne peut pas etre réactivée manuellement.

---

*Dernière mise à jour : 2026-12-03. Ce protocole sera exécuté lors de la tâche H-05. Les résultats seront reportés dans [matrice-renvoi.md](../resultats/matrice-renvoi.md).*
