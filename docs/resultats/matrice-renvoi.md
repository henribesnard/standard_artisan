# Matrice de résultats — Renvoi d'appel conditionnel

Grille à remplir par le fondateur lors de la tâche H-05, en suivant le [protocole de tests](../renvoi/protocole-tests.md). Les codes de renvoi sont dans [codes-operateurs.md](../renvoi/codes-operateurs.md). La **règle de décision** qui transforme la grille en verdict est en bas de ce fichier ; c'est la seule du kit.

**Date des tests :** _______________
**Numéro 09 de destination :** _______________
**iPhone utilisé :** modèle _______________, iOS ___
**Android utilisé :** modèle _______________, Android ___

**Comment remplir une ligne :**

- **Fonctionne :** cocher « oui » si le résultat attendu du cas (protocole) est obtenu, « non » sinon. Un code refusé par le téléphone ou l'opérateur compte « non ». Cas 7 : « renvoyé » si l'appel arrive au 09, « mis en attente » si le téléphone testé affiche un deuxième appel. Cas 8a et 8b : « absente » ou « absent » si l'option n'existe pas sur le téléphone. Cas 12 : voir la définition de « auto », « manuelle » et « échec » dans la règle de décision.
- **Délai mesuré :** secondes chronométrées entre le début de la sonnerie chez l'appelant et le basculement vers le 09, arrondies à la seconde.
- **Coût constaté :** montant relevé dans l'espace client ou sur le crédit restant après les tests ; écrire « inclus » si rien n'est décompté.
- **Remarque :** ce qui a surpris (message d'erreur, affichage, comportement différent entre les deux téléphones).

---

## 1. Résultats par opérateur et par téléphone

### Orange (ou Sosh)

**SIM utilisée :** ☐ Orange ☐ Sosh · Forfait : _______________ · N° : _______________
**Numéro de messagerie noté en préparation** (affiché par `*#61#`) : _______________

#### iPhone

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

#### Android

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

---

### SFR (ou RED)

**SIM utilisée :** ☐ SFR ☐ RED · Forfait : _______________ · N° : _______________
**Numéro de messagerie noté en préparation** (affiché par `*#61#`) : _______________

#### iPhone

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

#### Android

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

---

### Bouygues Telecom (ou B&You)

**SIM utilisée :** ☐ Bouygues ☐ B&You · Forfait : _______________ · N° : _______________
**Numéro de messagerie noté en préparation** (affiché par `*#61#`) : _______________

#### iPhone

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

#### Android

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

---

### Free Mobile

**SIM utilisée :** Free · Forfait : _______________ · N° : _______________
**Numéro de messagerie noté en préparation** (affiché par `*#61#`) : _______________

#### iPhone

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

#### Android

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

---

### MVNO : _______________ (réseau hôte : _______________)

**SIM utilisée :** _______________ (Prixtel conseillé, voir la [liste d'achats](../renvoi/liste-achats.md)) · Forfait : _______________ · N° : _______________
**Numéro de messagerie noté en préparation** (affiché par `*#61#`) : _______________

#### iPhone

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

#### Android

| Cas | Description | Fonctionne | Délai mesuré | Coût constaté | Remarque |
| --- | --- | --- | --- | --- | --- |
| 1a | Non-réponse, délai demandé 20 s (`**61*…*11*20#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 1b | Non-réponse, délai demandé 30 s (`**61*…*11*30#`) | ☐ oui ☐ non | ___ s | ___ € |  |
| 2 | Occupé (`**67*`) | ☐ oui ☐ non | — | ___ € |  |
| 3 | Injoignable, téléphone éteint (`**62*`) | ☐ oui ☐ non | — | ___ € |  |
| 4 | Les 3 conditionnels (`**004*`) | ☐ oui ☐ non | — | ___ € |  |
| 5 | Vérification (`*#61#`) | ☐ oui ☐ non | — | — | Affichage : |
| 6 | Annulation (`##61#`) | ☐ oui ☐ non | — | — |  |
| 7 | Double appel actif + occupé | ☐ renvoyé ☐ mis en attente | — | ___ € |  |
| 8a | VoLTE + non-réponse | ☐ oui ☐ non ☐ VoLTE absente | ___ s | ___ € |  |
| 8b | Appels Wi-Fi + non-réponse | ☐ oui ☐ non ☐ Wi-Fi absent | ___ s | ___ € |  |
| 9 | Mode avion + injoignable | ☐ oui ☐ non | — | ___ € |  |
| 10 | Appel depuis un fixe | ☐ oui ☐ non | ___ s | ___ € |  |
| 11 | Appel depuis un mobile d'un autre opérateur | ☐ oui ☐ non | ___ s | ___ € | Opérateur de l'appelant : |
| 12 | Retour de la messagerie après `##61#` | ☐ auto ☐ manuelle ☐ échec | — | — | Remède utilisé : |

**Résultat de ce téléphone** (calculé avec la [règle de décision](#règle-de-décision-pour-la-porte-0), étape 2) : ☐ OK ☐ partiel ☐ KO · Délai retenu D = ___ s

---

## 2. Tableau récapitulatif

Reporter ici le résultat de chaque téléphone, puis appliquer l'étape 3 de la règle de décision.

| Opérateur | iPhone | Android | Verdict (étape 3) |
| --- | --- | --- | --- |
| Orange / Sosh | ☐ OK ☐ partiel ☐ KO | ☐ OK ☐ partiel ☐ KO | ☐ fonctionne ☐ ne fonctionne pas |
| SFR / RED | ☐ OK ☐ partiel ☐ KO | ☐ OK ☐ partiel ☐ KO | ☐ fonctionne ☐ ne fonctionne pas |
| Bouygues / B&You | ☐ OK ☐ partiel ☐ KO | ☐ OK ☐ partiel ☐ KO | ☐ fonctionne ☐ ne fonctionne pas |
| Free Mobile | ☐ OK ☐ partiel ☐ KO | ☐ OK ☐ partiel ☐ KO | ☐ fonctionne ☐ ne fonctionne pas |
| MVNO : ___ (informatif, non compté) | ☐ OK ☐ partiel ☐ KO | ☐ OK ☐ partiel ☐ KO | ☐ fonctionne ☐ ne fonctionne pas |

**Nombre d'opérateurs de réseau qui fonctionnent : ___ / 4** · **Résultat du critère (étape 4) :** ☐ atteint ☐ non atteint

---

## 3. Observations générales

*(À remplir après les tests.)*

- Délai moyen mesuré : ___ s
- Problèmes récurrents : ___
- Différences iPhone / Android : ___
- Coût total constaté chez Free : ___ €
- Remarques sur le MVNO : ___
- Limites à documenter pour les artisans (voir étape 5) : ___

---

## Règle de décision pour la porte 0

Cette règle est **la seule du kit** : le [protocole](../renvoi/protocole-tests.md#6-règle-de-décision) et le [rapport de session](../rapports/P0-06.md) y renvoient sans la recopier. Critère de la porte 0 ([plan](../ROADMAP.md)) : le renvoi d'appel fonctionne chez **au moins 3 opérateurs de réseau sur 4** (Orange, SFR, Bouygues, Free).

### Étape 1 : délai retenu D (pour chaque téléphone)

- Si le cas 1a est « oui », D = délai mesuré au cas 1a.
- Sinon, si le cas 1b est « oui », D = délai mesuré au cas 1b.
- Sinon, pas de D (le renvoi sur non-réponse n'atteint pas le 09).

D est **conforme** si **12 s ≤ D ≤ 33 s** : la cible est 15 à 30 s, avec 3 s de marge pour le chronométrage à la main. Toute autre valeur est **non conforme**. Il n'y a pas d'autre cas. Un délai fixe (Orange : 20 s selon une source) est conforme s'il tombe dans la plage.

### Étape 2 : résultat d'un téléphone (OK, partiel ou KO)

Définition du cas 12 (retour de la messagerie après `##61#`) :

- **auto** : la messagerie de l'opérateur répond sans rien faire d'autre ;
- **manuelle** : elle répond après l'un des remèdes du protocole (cas 12, ligne « Si échec ») ;
- **échec** : aucun de ces remèdes, appel au support compris, ne la rétablit. Tant que le support n'a pas répondu, le téléphone reste « en attente » et n'est pas compté.

Appliquer les lignes **dans l'ordre** ; la première qui s'applique donne le résultat :

| Ordre | Si… | Résultat |
| --- | --- | --- |
| 1 | Les cas 1a et 1b sont tous deux « non » (pas de D) | **KO** |
| 2 | Le cas 12 est « échec » | **KO** |
| 3 | D est conforme **et** au moins un des cas 2, 3 ou 4 est « oui » | **OK** |
| 4 | Dans tous les autres cas (le renvoi sur non-réponse atteint le 09, mais D est non conforme, ou aucun des cas 2, 3, 4 ne fonctionne) | **partiel** |

Les cas 5 à 11 ne changent pas le résultat. Ils servent à documenter les limites (étape 5) et à préparer P1-11.

*Pourquoi l'échec du cas 12 est bloquant :* un artisan qui active le renvoi puis l'arrête perdrait définitivement sa messagerie ; on ne peut pas le lui proposer. « Manuelle » n'est pas bloquant : c'est une limite à documenter, que l'assistant d'activation (P1-11) devra prendre en charge (numéro de messagerie noté avant activation).

### Étape 3 : verdict d'un opérateur

- **fonctionne** : au moins un des deux téléphones est **OK**. Si l'autre est « partiel » ou « KO », le noter comme limite (étape 5).
- **ne fonctionne pas** : aucun des deux téléphones n'est OK (deux « partiel », deux « KO », ou un de chaque).

Le MVNO reçoit un verdict à titre d'information ; il n'entre pas dans le compte sur 4. Une SIM Sosh compte pour Orange, RED pour SFR, B&You pour Bouygues.

### Étape 4 : critère de la porte 0

| Opérateurs de réseau qui fonctionnent | Critère | Ce que la revue de la porte 0 (P0-08) propose au fondateur |
| --- | --- | --- |
| 4 / 4 | **atteint** | GO pour le renvoi |
| 3 / 4 | **atteint** | GO, en documentant l'opérateur qui ne fonctionne pas et en prévenant l'artisan à l'activation |
| 2 / 4 | **non atteint** | GO sous conditions (pilote limité aux opérateurs qui fonctionnent, plan B pour les autres) ou NO GO : décision du fondateur |
| 0 ou 1 / 4 | **non atteint** | NO GO pour le renvoi conditionnel : étudier une autre approche (renvoi inconditionnel, numéro 09 communiqué directement, SIP) |

### Étape 5 : limites à documenter (ne changent pas le verdict)

- Délai fixe non paramétrable (par exemple 20 s chez Orange), s'il est conforme.
- `**004*` refusé, alors que les renvois séparés fonctionnent.
- Coût du renvoi à la charge de l'artisan (Free : 0,05 €/min).
- Messagerie rétablie seulement de façon « manuelle » (cas 12).
- Renvoi si occupé bloqué par le double appel (cas 7 « mis en attente »).
- VoLTE, appels Wi-Fi ou mode avion qui ne renvoient pas (cas 8a, 8b, 9).
- Un seul des deux téléphones OK.

---

*Dernière mise à jour : 2026-12-04 (CORR-1). Protocole : [protocole-tests.md](../renvoi/protocole-tests.md). Codes : [codes-operateurs.md](../renvoi/codes-operateurs.md).*
