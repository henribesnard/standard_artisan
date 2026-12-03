# Feuille de route jusqu'au MVP (plan)

> Ce document est le **plan prévisionnel**. L'**état réel** du projet, session par session et passe par passe, est dans [ROADMAP.md](../ROADMAP.md) à la racine.

Source : [étude avant développement](etude/etude-avant-developpement.md), section « Plan de développement ». Ce document découpe les phases 0 et 1 en **sessions d'agents** recettables une par une. Les phases 2 (commercialisation) et 3 (passage à l'échelle) seront découpées à la porte MVP.

## Principes de découpage

- **Une session = une PR = un objectif vérifiable.** Une session tient dans une journée de travail d'agent. Si elle déborde, elle est scindée.
- **Les risques d'abord.** La phase 0 ne code que ce qui sert à lever un risque (banc STT). Le produit commence après la porte 0.
- **Résilience par construction.** Fournisseurs interchangeables (STT, TTS, LLM, SMS, opérateur), urgences hors LLM, tests bloquants, revue hebdomadaire des appels en échec, déploiement reproductible.
- **Recette indépendante.** Aucune PR n'est fusionnée sans un rapport de recette « ACCEPTÉ » rédigé par un agent qui n'a pas écrit le code ([PROCESSUS.md](PROCESSUS.md)).
- **L'humain là où il est indispensable.** Le téléphone, les cartes SIM, les entretiens, les achats et les signatures sont des tâches `H-xx` ([TACHES_MANUELLES.md](TACHES_MANUELLES.md)).

## Calendrier indicatif

| Semaine | Sessions d'agents | Tâches du fondateur |
| --- | --- | --- |
| S1 | P-00, P0-01, P0-02, P0-06, P0-07 | H-01, H-02 (lancer tôt : délai de validation), H-03 |
| S2 | P0-03, P0-04 | H-04 (corpus), H-05 (matrice renvoi), H-06 et H-07 (entretiens, éditeurs), H-08 (juriste) |
| S3 | P0-05, P0-08 | Fin de H-04 à H-07, H-09 (VPS et domaine), décision GO / NO GO |
| S4 | P1-01, P1-03 | H-10, H-11 |
| S5 | P1-02, P1-04, P1-07 | Recette téléphonique H-15 |
| S6 | P1-05, puis P1-06 (même zone `src/agent/` : fusionner P1-05 d'abord) | |
| S7 | P1-08, P1-09, P1-10 | |
| S8 | P1-11, P1-12 | H-12 (structure, RC Pro, CGV, DPA) |
| S9 | P1-13 | H-15, recrutement des pilotes |
| S10 | P1-14 | Accompagnement des 10 pilotes |

## Graphe des dépendances

```mermaid
flowchart TD
  P00[P-00 Planification] --> P001[P0-01 Socle]
  P00 --> P002[P0-02 Spécifications]
  P00 --> P006[P0-06 Kit renvoi]
  P00 --> P007[P0-07 Kit entretiens]
  P002 --> P003[P0-03 Kit corpus]
  P001 --> P004[P0-04 Banc STT outillage]
  P003 --> P004
  P003 --> H04([H-04 Enregistrer le corpus])
  P004 --> P005[P0-05 Banc STT exécution]
  H04 --> P005
  P006 --> H05([H-05 Matrice renvoi])
  P007 --> H06([H-06 Entretiens / H-07 Éditeurs])
  P005 --> P008{{P0-08 Porte 0}}
  H05 --> P008
  H06 --> P008
  P008 --> P101[P1-01 Infra VPS]
  P008 --> P103[P1-03 Back-office]
  P101 --> P102[P1-02 Trunk SIP + écho]
  P005 --> P104
  P102 --> P104[P1-04 Pipeline vocal]
  P104 --> P105[P1-05 Urgences]
  P103 --> P106[P1-06 Qualification + fiche]
  P104 --> P106
  P103 --> P107[P1-07 Agenda]
  P107 --> P106
  P103 --> P108[P1-08 SMS / e-mail]
  P108 --> P109[P1-09 Photos]
  P107 --> P110[P1-10 App web]
  P103 --> P110
  P110 --> P111[P1-11 Assistant renvoi]
  P106 --> P112[P1-12 Observabilité]
  P105 --> P113[P1-13 Recette E2E + prod]
  P106 --> P113
  P109 --> P113
  P111 --> P113
  P112 --> P113
  P113 --> P114{{P1-14 Pilote + porte MVP}}
```

Le calendrier indique la semaine visée, pas un lancement simultané. Deux sessions ne tournent **en parallèle** que si aucune ne dépend de l'autre (graphe ci-dessus) **et** si leurs périmètres de fichiers sont disjoints, hors `README.md` et `docs/TACHES_MANUELLES.md` (les conflits de statut dans ces deux fichiers se résolvent à la fusion en gardant les deux mises à jour). Exemples sûrs : P0-01, P0-02, P0-06 et P0-07 en S1 ; P1-01 et P1-03 en S4. Sinon, on enchaîne dans l'ordre des dépendances.

## Phase 0 — Tests de risque (S1-S3)

**But :** lever les trois risques bloquants avant d'investir dans le produit : qualité de la transcription au téléphone, fiabilité du renvoi d'appel, accès aux logiciels de devis. Valider aussi le besoin auprès de 15 artisans.

| ID | Session | Livrable principal |
| --- | --- | --- |
| P0-01 | Socle du dépôt et choix techniques | Arborescence, outillage Python, CI, ADR-0001 stack |
| P0-02 | Spécifications fonctionnelles | Scénarios par métier, 10 intentions, script d'urgence, phrase d'accueil, fiche type, critères MVP |
| P0-03 | Kit du corpus | Scripts d'appels à enregistrer, guide d'annotation, procédure d'enregistrement, consentement |
| P0-04 | Banc STT : outillage | Outil qui transcrit un corpus avec 3 fournisseurs et calcule WER, erreurs d'adresse, latence |
| P0-05 | Banc STT : exécution | Rapport chiffré et ADR-0002 choix du fournisseur STT |
| P0-06 | Kit matrice de renvoi | Protocole et grille de tests par opérateur et téléphone |
| P0-07 | Kit entretiens et partenariats | Guide d'entretien, grille de synthèse, courriels aux éditeurs |
| P0-08 | Revue de la porte 0 | `docs/portes/PORTE-0.md` (GO / NO GO), ADR opérateur et SMS, ajustement de la phase 1 |

**Porte 0 — critères de l'étude :**

- taux d'erreur sur les adresses **inférieur à 10 %** après vérification par la Base Adresse Nationale (estimation à confirmer) ;
- renvoi d'appel qui fonctionne chez **au moins 3 opérateurs sur 4**.

**Porte 0 — critères complémentaires proposés par la planification (à valider par le fondateur) :** au moins 8 artisans sur 15 confirment le besoin, et au moins 5 acceptent d'être pilotes.

**Arbitrage sur le corpus :** l'étude vise plus de 200 appels dans son plan de développement, mais 30 à 50 dans ses prérequis. La planification retient 30 à 50 appels pour la porte 0 (H-04), avec 200 en objectif. Avec 30 à 50 appels, le critère « adresses < 10 % » n'est qu'indicatif : P0-05 publie l'intervalle d'incertitude et P0-08 en tient compte.

Si la porte échoue, P0-08 propose un plan B (autre fournisseur STT, réduction de la cible opérateurs, numéro du 09 donné directement aux clients) plutôt que de passer en phase 1.

## Phase 1 — MVP (S4-S10)

**But :** un service qui répond vraiment aux appels renvoyés de 10 artisans pilotes.

| ID | Session | Livrable principal |
| --- | --- | --- |
| P1-01 | Infrastructure VPS | LiveKit Server + SIP, Postgres, reverse proxy TLS, déploiement reproductible |
| P1-02 | Trunk SIP et agent écho | Un appel au 09 aboutit à un agent qui répond |
| P1-03 | Back-office : données et API | Schéma Postgres, API, multi-artisan, rétention |
| P1-04 | Pipeline vocal | STT / LLM / TTS interchangeables, annonce IA, phrases d'attente, mesure p50 / p95 |
| P1-05 | Urgences | Détection par mots-clés, script fixe, alerte artisan, tests bloquants |
| P1-06 | Qualification et fiche | Dialogue des 10 intentions, adresse BAN, épellation, prise de rendez-vous, fiche structurée |
| P1-07 | Agenda | Google Agenda, créneaux types validés en un clic, Outlook en option ; interface `proposer_creneaux` sans contenu d'événement |
| P1-08 | SMS, e-mail, exports | Brevo, récapitulatif client, fiche artisan, PDF, vCard, CSV |
| P1-09 | Page photos | Lien à usage unique, compression et EXIF supprimés dans le navigateur |
| P1-10 | Application web | Liste des appels et fiches, rendez-vous, réglages |
| P1-11 | Assistant de renvoi | Codes par opérateur, appel de test, diagnostic quotidien, messagerie de secours |
| P1-12 | Observabilité | Latence, taux d'appels qualifiés, revue hebdomadaire, anti-fraude |
| P1-13 | Recette E2E et production | Campagne d'appels réels, mise en production pilote, runbook |
| P1-14 | Pilote et porte MVP | Suivi des 10 pilotes, `docs/portes/PORTE-MVP.md` |

**Porte MVP (critères de l'étude) :**

- 10 artisans pilotes actifs ;
- au moins **50 % d'appels qualifiés exploitables** (fiche complète et rendez-vous posé) parmi les appels légitimes ;
- latence **p95 inférieure à 1,5 s** ;
- **0 urgence mal orientée**.

## Après le MVP

La session P1-14 propose le découpage de la phase 2 (facturation, mise en service en moins de 10 minutes, récapitulatif quotidien, Axonaut, Calendly, exports) sur le même modèle, dans une PR de planification dédiée.
