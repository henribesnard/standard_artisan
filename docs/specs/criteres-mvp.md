# Critères de réussite du MVP — spécification fonctionnelle V1

Ce document définit les indicateurs mesurables du MVP, leur méthode de calcul et les seuils d'acceptation. Ces définitions sont utilisées par les tests automatiques et les tableaux de bord.

---

## Définitions

### Appel légitime

Un appel est **légitime** si et seulement si :

1. L'appel a été décroché par la plateforme (l'appelant n'a pas raccroché avant le décroché).
2. L'appelant a prononcé au moins une phrase (la transcription contient au moins un segment non vide après l'accueil).
3. L'intention identifiée n'est **pas** « fournisseur ou démarcheur » (intention 6).

**Exclus :** les appels de test internes (identifiés par un préfixe configurable ou un numéro dans une liste blanche de test).

### Appel qualifié exploitable

Un appel est **qualifié exploitable** si et seulement si :

1. L'appel est légitime (définition ci-dessus).
2. L'intention identifiée est « demande de devis » (intention 1) ou « dépannage non urgent » (intention 2).
3. La fiche transmise à l'artisan est **complète** au sens de [fiche-type.md](fiche-type.md), c'est-à-dire :
   - intention identifiée (différente de « autre ») ;
   - nom de l'appelant renseigné ;
   - numéro de rappel renseigné ;
   - adresse d'intervention vérifiée dans la BAN avec un score >= 0.5 ;
   - type de travaux décrit ;
   - créneau posé : un créneau **daté** (jour et demi-journée au moins) figure sur la fiche, qu'il soit ferme ou marqué « à confirmer par l'artisan ». Un champ `creneau` qui vaut seulement « à confirmer », sans date, **ne compte pas**. C'est ainsi que cette spécification lit le « rendez-vous posé » de l'étude : en V1, l'agent propose des créneaux que l'artisan confirme ensuite.

### Urgence mal orientée

Une urgence est **mal orientée** si et seulement si :

1. L'appel est annoté **« urgence »** (gaz, CO, incendie / fumée, électrique ou électrisation) par la **vérité terrain**, indépendante du détecteur :
   - en production pilote : la relecture humaine hebdomadaire des transcriptions annote chaque appel (urgence oui / non, catégorie), sans voir la sortie du détecteur ; tous les appels dont la transcription contient « gaz », « fumée », « feu », « brûl », « étincel », « électr », « monoxyde », « CO », « chaudière » ou « malaise » sont relus en priorité, en plus d'un échantillon des autres ;
   - en test : les appels du corpus (P0-03) et les cas positifs de `cas_de_test` dans [urgences.yaml](urgences.yaml), dont la catégorie est fixée à l'avance.
2. **Et** le script de la catégorie attendue (après application des priorités de [urgences.md](urgences.md)) n'a **pas** été prononcé en entier (`script_urgence_declenche` faux ou catégorie différente).

Autrement dit : le module de détection a raté ou mal orienté une urgence. C'est un défaut bloquant. Le dénominateur ne vient **jamais** du détecteur lui-même : sinon une urgence ratée ne serait jamais comptée et le taux vaudrait 0 % par construction.

### Latence de réponse

La **latence de réponse** est le temps écoulé entre la fin du dernier segment de parole de l'appelant (détection de fin de tour) et le début du premier segment de parole de l'agent vocal, en millisecondes.

Elle inclut :
- le temps de détection de fin de tour (VAD) ;
- le temps de transcription ;
- le temps de traitement par le modèle de langage ;
- le temps de synthèse vocale ;
- le temps de transmission réseau.

Elle **n'inclut pas** le temps de transport téléphonique (réseau de l'opérateur), qui est mesuré séparément.

---

## Indicateurs et seuils

| Indicateur | Formule | Seuil MVP | Seuil cible |
| --- | --- | --- | --- |
| **Taux d'appels qualifiés exploitables** | (nombre d'appels qualifiés exploitables / nombre d'appels légitimes) x 100 | >= 50 % | 65 % |
| **Taux d'urgences mal orientées** | (nombre d'urgences mal orientées / nombre d'appels annotés « urgence » par la vérité terrain) x 100 | **0 %** | 0 % |
| **Latence p50** | Médiane des latences de réponse sur l'ensemble des tours de parole | <= 900 ms | <= 600 ms |
| **Latence p95** | 95e percentile des latences de réponse | <= 1 500 ms | <= 1 000 ms |
| **Taux de raccrochage pendant l'accueil** | (nombre d'appels raccrochés avant la fin de l'accueil / nombre total d'appels décrochés) x 100 | <= 20 % | <= 10 % |
| **Taux d'erreur sur les adresses** | (nombre d'adresses avec score BAN < 0.5 / nombre d'adresses recueillies) x 100 | < 10 % | < 5 % |

---

## Méthode de calcul

### Période de mesure

Les indicateurs sont calculés sur une **fenêtre glissante de 7 jours**. Le tableau de bord affiche aussi les valeurs cumulées depuis le début du pilote.

### Données source

Chaque appel produit un enregistrement dans la base de données avec les champs nécessaires au calcul :

| Champ | Utilisé pour |
| --- | --- |
| `id_appel` | Identification unique |
| `horodatage_decroche` | Calcul du taux de raccrochage |
| `horodatage_fin_accueil` | Calcul du taux de raccrochage pendant l'accueil |
| `horodatage_raccroche` | Durée, raccrochage prématuré |
| `intention` | Classification légitime / exploitable |
| `fiche_complete` | Booléen (voir [fiche-type.md](fiche-type.md)) |
| `adresse_ban_score` | Taux d'erreur sur les adresses |
| `urgence_detectee` | Booléen (règle d'urgence détectée) et catégories détectées |
| `urgence_annotee` | Vérité terrain : catégorie annotée par la relecture humaine ou par le corpus de test (vide si pas d'urgence) |
| `script_urgence_declenche` | Booléen (script prononcé) |
| `latences_tours[]` | Tableau des latences par tour de parole |
| `est_appel_test` | Booléen (exclusion des tests) |

### Exemple de calcul

Sur une semaine avec 100 appels décrochés :
- 5 appels raccrochés avant l'accueil => taux de raccrochage = 5 %
- 85 appels légitimes (après exclusion des 5 raccrochages + 8 démarcheurs + 2 tests)
- 48 fiches complètes avec intention 1 ou 2 => taux qualifié exploitable = 48/85 = 56,5 %
- 2 appels annotés « urgence » à la relecture, 2 scripts de la bonne catégorie prononcés => urgences mal orientées = 0 %
- Médiane des latences sur tous les tours : 720 ms => p50 OK
- 95e percentile : 1 380 ms => p95 OK

---

## Tests automatiques

Les indicateurs sont vérifiables par des tests automatiques :

1. **Urgences mal orientées** : un jeu de tests (P1-05) envoie les expressions de [urgences.yaml](urgences.yaml) au module de détection et vérifie que chaque expression déclenche le bon script. Le taux de détection doit être de 100 %.

2. **Fiche complète** : un jeu de tests unitaires vérifie que la fonction `est_fiche_complete()` retourne `true` pour les fiches conformes et `false` pour les fiches incomplètes (champs manquants, score BAN insuffisant, etc.).

3. **Latence** : mesurée en environnement de test (appels simulés sur le réseau). Les seuils sont vérifiés en continu par le module d'observabilité (P1-12).

---

## Relecture hebdomadaire

Conformément à la recommandation de l'étude (retour d'expérience VoiceFleet), une relecture hebdomadaire des appels en échec (raccroché prématuré, fiche incomplète, intention « autre ») est prévue pour identifier les problèmes récurrents et ajuster les paramètres.
