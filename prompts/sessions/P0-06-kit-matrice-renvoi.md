# P0-06 — Kit de la matrice de renvoi d'appel

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S1 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Recherche web (pages d'aide des opérateurs) |
| **Dépend de** | P-00 |
| **Tâches manuelles prérequises** | Aucune. Prépare **H-03** (SIM) et **H-05** (exécution des tests au téléphone) |
| **Débloque** | H-05, puis P0-08 ; le contenu sera réutilisé par P1-11 |
| **Branche** | `session/P0-06-kit-renvoi` |
| **Périmètre de fichiers** | `docs/renvoi/`, `docs/resultats/matrice-renvoi.md`, `README.md`, `docs/TACHES_MANUELLES.md` |

## Contexte

Premier risque de l'étude : le renvoi conditionnel est fragile (codes variables, délai bloqué vers 20 s chez Orange, pas de menu sur iPhone, double appel, MVNO et VoLTE, messagerie écrasée). Critère de la porte 0 : **renvoi qui fonctionne chez au moins 3 opérateurs sur 4**. Seul le fondateur peut faire ces tests, avec de vraies SIM et de vrais téléphones.

## Objectif

Donner au fondateur un protocole de test pas à pas et une grille de résultats qui répondent à la question ouverte 2 de l'étude (Free, MVNO, délai réel chez Orange).

## Livrables

1. `docs/renvoi/codes-operateurs.md` : codes GSM et spécifiques par opérateur (Orange, Sosh, SFR, RED, Bouygues, B&You, Free, au moins un MVNO), réglages via application ou espace client, délai maximal annoncé, effet sur la messagerie vocale, coût du renvoi. Chaque ligne avec sa source et la date de vérification, et la mention « non vérifié » si besoin.
2. `docs/renvoi/protocole-tests.md` : matériel (SIM, iPhone, Android, numéro 09 de H-02 ou à défaut un autre numéro de test), préparation, et pour chaque cas : étapes, résultat attendu, mesure (délai réel chronométré de la sonnerie au renvoi). Cas : non-réponse (`**61*`), occupé (`**67*`), injoignable (`**62*`), tous (`**004*`), vérification (`*#61#`), annulation (`##61#`), double appel actif, VoLTE / VoWiFi, mode avion, appel depuis un fixe, appel depuis un mobile d'un autre opérateur, retour à la messagerie après annulation.
3. `docs/resultats/matrice-renvoi.md` : grille vide à remplir (opérateur × téléphone × cas), avec colonnes « fonctionne », « délai mesuré », « coût constaté », « remarque ».
4. `docs/renvoi/liste-achats.md` : SIM prépayées conseillées (H-03), coût estimé.
5. Règle de décision pour la porte 0 : comment compter « un opérateur fonctionne ».

## Critères d'acceptation

- [ ] Au moins 4 opérateurs de réseau et 1 MVNO couverts, sur iOS et Android.
- [ ] Chaque code cité a une source et une date, ou la mention « non vérifié ».
- [ ] La grille couvre tous les cas du protocole et se remplit sans interprétation.
- [ ] La règle de décision de la porte 0 est écrite.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-06 — Kit de la matrice de renvoi d'appel.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, l'étude (section Téléphonie et renvoi d'appel), puis prompts/sessions/P0-06-kit-matrice-renvoi.md en entier.
2. Recherche sur le web, opérateur par opérateur, les codes de renvoi, le délai maximal avant renvoi, l'effet sur la messagerie et le coût. Privilégie les pages d'aide officielles. Cite chaque source avec la date ; écris « non vérifié » quand tu n'as pas de source fiable.
3. Rédige les livrables de la fiche. Le protocole doit pouvoir être suivi par une personne non technique, téléphone en main.
4. Mets à jour docs/TACHES_MANUELLES.md : H-03 et H-05 pointent vers docs/renvoi/.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-06.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-06 ✅), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Suivre mentalement le protocole avec un iPhone : chaque étape est-elle faisable sans menu de réglage ?
- Vérifier 3 codes au hasard contre leur source citée.
