# Protocole de test du renvoi d'appel conditionnel

Ce document décrit pas à pas comment tester le renvoi d'appel conditionnel vers un numéro 09 (celui de la plateforme, ou un numéro de test). Il est conçu pour être suivi par une personne non technique, téléphone en main.

Les codes GSM utilisés ici sont détaillés dans [codes-operateurs.md](codes-operateurs.md). Les résultats sont à reporter dans [docs/resultats/matrice-renvoi.md](../resultats/matrice-renvoi.md), qui contient aussi la règle de décision de la porte 0.

---

## 1. Matériel nécessaire

| Élément | Détail |
| --- | --- |
| **Lignes à tester** | 5 lignes actives avec appels entrants et sortants : Orange (ou Sosh), SFR (ou RED), Bouygues (ou B&You), Free, 1 MVNO (Prixtel conseillé). Le forfait personnel du fondateur peut compter pour l'une d'elles : il reste 4 ou 5 SIM à se procurer. **Pas d'Orange Mobicarte ni de forfait bloqué** (renvoi indisponible). Voir [liste-achats.md](liste-achats.md) |
| **iPhone** | Un iPhone sous iOS 17 ou plus récent, déverrouillé tous opérateurs |
| **Android** | Un téléphone Android 13 ou plus récent, déverrouillé tous opérateurs |
| **Numéro 09 de destination** | Le numéro 09 de la plateforme (H-02) ou, à défaut, un autre numéro fixe 09 que vous pouvez surveiller (un fixe Freebox, Livebox ou un numéro SIP de test) |
| **Téléphone fixe** | Un poste fixe (ou une Livebox/Freebox) pour le cas 10 |
| **Un second mobile** | Pour appeler la SIM testée ; idéalement d'un autre opérateur (cas 11) |
| **Chronomètre** | Le chronomètre du téléphone, ou une montre |
| **Ce protocole imprimé** | Pour cocher les cas au fur et à mesure |
| **La grille de résultats** | [matrice-renvoi.md](../resultats/matrice-renvoi.md), ouverte sur un ordinateur ou imprimée |

---

## 2. Préparation (à faire une seule fois par SIM)

Pour chaque carte SIM, avant de commencer les tests :

1. **Insérer la SIM** dans le téléphone (iPhone ou Android selon le tour).
2. **Vérifier le réseau** : attendre que le nom de l'opérateur s'affiche en haut de l'écran. Passer un appel sortant rapide pour confirmer que la ligne fonctionne.
3. **Désactiver le Wi-Fi** : couper le Wi-Fi dans les réglages (sauf pour le cas 8b, appels Wi-Fi).
4. **Noter le numéro de la messagerie** : composer `*#61#` puis Appeler. L'écran affiche en général un numéro : c'est celui de la messagerie de l'opérateur. **Le recopier** dans la grille (ligne « Numéro de messagerie noté en préparation »). Il servira à rétablir la messagerie si elle ne revient pas seule (cas 12). Si aucun numéro ne s'affiche, l'écrire aussi.
5. **Vérifier les autres renvois** : composer `*#67#`, puis `*#62#`, puis `*#21#`. Si l'un d'eux affiche un numéro **autre que celui de la messagerie**, l'annuler avec son code (`##67#`, `##62#` ou `##21#`). **Ne pas utiliser `##002#`** : ce code efface aussi le renvoi vers la messagerie, et son retour n'est pas garanti (voir [codes-operateurs.md § 1](codes-operateurs.md#1-codes-gsm-normalisés-3gpp-ts-22030)).
6. **Désactiver le signal d'appel (double appel)** : composer :
   ```
   #43#
   ```
   Appuyer sur Appeler. Attendre la confirmation. Vérifier avec `*#43#`.

> **Astuce iPhone :** iOS ne propose pas de menu pour le renvoi conditionnel. Tous les codes (`**61*`, `**67*`, etc.) se composent sur le clavier du téléphone (icône Clavier en bas de l'app Téléphone), puis on appuie sur le bouton vert Appeler.

---

## 3. Cas de test

Pour chaque cas, le schéma est le même :
1. **Préparer** : mettre le téléphone dans l'état décrit.
2. **Activer** : composer le code indiqué et appuyer sur Appeler.
3. **Appeler** : depuis un autre téléphone, appeler le numéro de la SIM testée.
4. **Mesurer** : déclencher le chronomètre quand la sonnerie commence, l'arrêter quand l'appel bascule (tonalité différente, décrochage du 09, messagerie).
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

> **Si le code est refusé** (message d'erreur, ou `*#61#` n'affiche pas le 09) : cocher « non » au cas 4 et écrire « code refusé » dans « Remarque ». Chez Orange, essayer aussi la forme `*004*09XXXXXXXX#` citée par une source, et noter laquelle a marché. Aucune page d'opérateur ne confirme `**004*` ; chez Free, les sources se contredisent ([codes-operateurs.md](codes-operateurs.md)). Les renvois séparés (cas 1a, 2, 3) suffisent pour la règle de décision.

---

### Cas 5 — Vérification de l'état du renvoi

**But :** vérifier que les codes de consultation affichent les informations correctes.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi sur non-réponse : `**61*09XXXXXXXX*11*20#` |
| Vérifier | Composer `*#61#` puis Appeler |
| Résultat attendu | L'écran affiche le numéro 09 et le délai (20 s). Si le délai n'apparaît pas, noter « délai non affiché » |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 6 — Annulation du renvoi

**But :** vérifier que l'annulation fonctionne et que le renvoi est bien supprimé.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi sur non-réponse : `**61*09XXXXXXXX*11*20#` |
| Annuler | Composer `##61#` puis Appeler |
| Vérifier | Composer `*#61#`. L'écran doit indiquer qu'aucun renvoi n'est actif (ou que le renvoi est vers la messagerie) |
| Tester | Appeler la SIM depuis un autre téléphone, ne pas décrocher. L'appel ne doit **pas** arriver au 09. Il va vers la messagerie, ou sonne sans fin : le retour de la messagerie est mesuré au cas 12, pas ici |

---

### Cas 7 — Signal d'appel (double appel) actif

**But :** observer ce que fait le renvoi « si occupé » quand le signal d'appel est actif. Aucune source consultée ne décrit ce comportement ([codes-operateurs.md](codes-operateurs.md)) : ce cas le mesure.

| Étape | Action |
| --- | --- |
| Préparer | Réactiver le signal d'appel : composer `*43#` puis Appeler |
| Activer | Composer `**67*09XXXXXXXX#` puis Appeler |
| Tester | Depuis la SIM, passer un appel et rester en ligne. Depuis un autre téléphone, appeler la SIM |
| Observer | Cocher « renvoyé » si l'appel arrive au 09, « mis en attente » si l'écran du téléphone testé affiche un deuxième appel (bip). Les deux résultats sont possibles ; aucun n'est une erreur |
| Annuler | Raccrocher. Composer `##67#` puis Appeler. Désactiver le signal d'appel : `#43#` |

> **Si le résultat est « mis en attente » :** l'artisan devra désactiver le signal d'appel (`#43#`) pour que le renvoi « si occupé » fonctionne. C'est une limite à documenter, pas un échec (voir la [règle de décision](../resultats/matrice-renvoi.md#règle-de-décision-pour-la-porte-0)).

---

### Cas 8a — VoLTE activée

**But :** vérifier que le renvoi fonctionne avec la VoLTE (appels en 4G).

| Étape | Action |
| --- | --- |
| Préparer | Vérifier que la VoLTE est activée : Réglages > Données cellulaires > Options > Voix et données > VoLTE activé (iPhone) ou Réglages > Connexions > Réseaux mobiles > VoLTE (Android). Si l'option n'existe pas, cocher « VoLTE absente » dans la grille et passer au cas suivant |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Tester | Depuis un autre téléphone, appeler la SIM, ne pas décrocher |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s, comme en cas 1a |
| Annuler | Composer `##61#` puis Appeler |

---

### Cas 8b — Appels Wi-Fi (VoWiFi)

**But :** vérifier que le renvoi fonctionne avec les appels Wi-Fi.

| Étape | Action |
| --- | --- |
| Préparer | Activer le Wi-Fi et les appels Wi-Fi : Réglages > Téléphone > Appels Wi-Fi (iPhone) ou Réglages > Connexions > Appels Wi-Fi (Android ; le chemin varie selon le constructeur). Si l'option n'existe pas, cocher « Wi-Fi absent » dans la grille et passer au cas suivant |
| Activer | Composer `**61*09XXXXXXXX*11*20#` puis Appeler |
| Tester | Depuis un autre téléphone, appeler la SIM, ne pas décrocher |
| Résultat attendu | L'appel est renvoyé vers le 09 après environ 20 s |
| Annuler | Composer `##61#` puis Appeler. Désactiver le Wi-Fi pour reprendre les tests suivants en réseau mobile |

---

### Cas 9 — Mode avion

**But :** vérifier que le renvoi « si injoignable » fonctionne en mode avion (sans éteindre le téléphone).

| Étape | Action |
| --- | --- |
| Activer | Composer `**62*09XXXXXXXX#` puis Appeler |
| Préparer | Activer le mode avion (balayer depuis le haut de l'écran, appuyer sur l'icône avion) |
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

### Cas 12 — Retour de la messagerie après annulation

**But :** vérifier que la messagerie vocale de l'opérateur revient quand on annule le renvoi vers le 09.

| Étape | Action |
| --- | --- |
| Préparer | Activer le renvoi : `**61*09XXXXXXXX*11*20#` puis Appeler. Vérifier avec `*#61#` que le numéro 09 s'affiche |
| Annuler | Composer `##61#` puis Appeler (on annule le renvoi testé, pas tous les renvois) |
| Appeler | Depuis un autre téléphone, appeler la SIM, ne pas décrocher. Attendre la fin de la sonnerie |
| Résultat attendu | L'appel bascule vers la **messagerie vocale de l'opérateur** (pas vers le 09). On entend le message d'accueil de la messagerie. Cocher **« auto »** |
| Si échec | Essayer les remèdes **dans cet ordre**, et s'arrêter dès que la messagerie répond. Cocher alors **« manuelle »** et écrire le remède dans « Remarque ». **1.** Reprogrammer le renvoi vers le numéro noté en préparation : `**61*<numéro de messagerie noté>**20#` puis Appeler, et refaire l'appel de test. **2.** Bouygues ou B&You seulement : appeler le **610**, puis taper 0, 1, 2. **3.** Réactiver la messagerie depuis l'espace client ou l'application de l'opérateur. **4.** Appeler le support de l'opérateur et demander le numéro technique de la messagerie, puis refaire l'étape 1 avec ce numéro. Si rien ne marche, cocher **« échec »** |

> Les remèdes 1 à 4 viennent des sources citées dans [codes-operateurs.md § 1](codes-operateurs.md#1-codes-gsm-normalisés-3gpp-ts-22030) et § 2.3. Leur efficacité chez chaque opérateur n'est pas vérifiée : c'est ce que ce cas mesure.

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
11. Cas 8b (appels Wi-Fi)
12. Cas 9 (mode avion)
13. Cas 10 (appel depuis un fixe)
14. Cas 11 (appel depuis un mobile d'un autre opérateur)
15. Cas 12 (restauration messagerie)
16. Nettoyage (section 5)

> **Estimation de durée :** 15 à 20 minutes par SIM et par téléphone, soit 2 h 30 à 3 h 20 de tests pour 5 lignes et 2 téléphones. Compter une demi-journée avec les pauses et les changements de SIM.

---

## 5. Nettoyage (après chaque SIM)

Après avoir terminé tous les cas pour une SIM :

1. Vérifier qu'aucun renvoi vers le 09 ne reste actif : `*#61#`, `*#67#`, `*#62#`, `*#21#`. Annuler celui qui afficherait encore le 09 avec son code (`##61#`, `##67#`, `##62#`, `##21#`).
2. Réactiver le signal d'appel si souhaité : `*43#` puis Appeler.
3. Vérifier que la messagerie fonctionne : appeler la SIM depuis un autre téléphone, ne pas décrocher, attendre la messagerie. Sinon, appliquer les remèdes du cas 12.
4. Retirer la SIM et passer à la suivante.

---

## 6. Règle de décision

La règle qui transforme la grille en verdict (résultat de chaque téléphone, verdict de chaque opérateur, critère de la porte 0) est écrite **à un seul endroit** : [matrice-renvoi.md, « Règle de décision pour la porte 0 »](../resultats/matrice-renvoi.md#règle-de-décision-pour-la-porte-0). L'appliquer après avoir rempli la grille ; ne pas en tenir une autre version ici.

---

*Dernière mise à jour : 2026-12-04 (CORR-1). Ce protocole sera exécuté lors de la tâche H-05. Les résultats seront reportés dans [matrice-renvoi.md](../resultats/matrice-renvoi.md).*
