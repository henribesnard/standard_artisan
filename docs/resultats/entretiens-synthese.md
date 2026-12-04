# Grille de synthèse des entretiens artisans

Ce fichier est la grille de synthèse **anonymisée** des 15 entretiens d'artisans (tâche H-06). Le fondateur la remplit au fur et à mesure des entretiens à partir du [guide d'entretien](../entretiens/guide.md).

**Règle :** aucun nom, prénom, numéro de téléphone ou adresse dans ce fichier. Seul le code artisan est utilisé. La correspondance code ↔ identité réelle reste dans un document personnel hors dépôt.

---

## Grille de synthèse

| Code | Métier | Taille (salariés) | Opérateur | Téléphone | Agenda num. | Logiciel devis | Appels manqués/sem. | Besoin confirmé (Oui/Non) | Intérêt (1-5) | Prix acceptable (€/mois) | Pilote (Oui/Non/Peut-être) | Remarques |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A01 | | | | | | | | | | | | |
| A02 | | | | | | | | | | | | |
| A03 | | | | | | | | | | | | |
| A04 | | | | | | | | | | | | |
| A05 | | | | | | | | | | | | |
| A06 | | | | | | | | | | | | |
| A07 | | | | | | | | | | | | |
| A08 | | | | | | | | | | | | |
| A09 | | | | | | | | | | | | |
| A10 | | | | | | | | | | | | |
| A11 | | | | | | | | | | | | |
| A12 | | | | | | | | | | | | |
| A13 | | | | | | | | | | | | |
| A14 | | | | | | | | | | | | |
| A15 | | | | | | | | | | | | |

### Légende des colonnes

| Colonne | Contenu | Valeurs possibles |
| --- | --- | --- |
| **Code** | Identifiant anonyme | A01 à A15 |
| **Métier** | Métier principal | Plombier, Chauffagiste, Électricien, Maçon, Peintre, Menuisier, Couvreur, Serrurier, Autre |
| **Taille** | Nombre de salariés, artisan non compris (même échelle que les [critères de diversité](../entretiens/recrutement.md#critères-de-diversité)) | 0, 1-5, plus de 5 |
| **Opérateur** | Opérateur mobile principal | Orange, SFR, Bouygues, Free, MVNO (préciser) |
| **Téléphone** | Type de téléphone | iPhone, Android |
| **Agenda num.** | Utilise un agenda numérique | Oui (préciser lequel), Non |
| **Logiciel devis** | Logiciel de devis/facturation | Obat, Tolteck, Batappli, Extrabat, Autre (préciser), Aucun |
| **Appels manqués/sem.** | Estimation hebdomadaire (question 3 du guide) | Nombre |
| **Besoin confirmé** | L'artisan confirme le besoin selon la définition de la section « Besoin confirmé » ci-dessous | Oui, Non |
| **Intérêt** | Niveau d'intérêt pour le service | 1 (aucun) à 5 (très intéressé) |
| **Prix acceptable** | Budget mensuel déclaré acceptable (question 20 du guide) | Montant en euros |
| **Pilote** | Réponse à la question pilote du guide | Oui, Non, Peut-être |
| **Remarques** | Verbatims notables, freins exprimés | Texte libre |

---

## Règles de calcul pour la porte 0

Ces règles alimentent la revue de la porte 0 (session P0-08). Elles reprennent **exactement** les critères complémentaires de [docs/ROADMAP.md](../ROADMAP.md#phase-0--tests-de-risque-s1-s3) : « au moins 8 artisans sur 15 confirment le besoin, et au moins 5 acceptent d'être pilotes ». Ces critères sont **proposés par la planification et restent à valider par le fondateur** ; l'étude ([« Prérequis avant le démarrage du MVP »](../etude/etude-avant-developpement.md#prérequis-avant-le-démarrage-du-mvp)) prévoit « 5 à 10 artisans pilotes recrutés lors des entretiens ». Chaque formule ne s'appuie que sur des colonnes de la grille.

### Besoin confirmé

**Définition (proposée, à valider par le fondateur avant le premier entretien) :** la colonne « Besoin confirmé » vaut **Oui** si l'artisan dit lui-même, en réponse aux questions 2 à 5 du [guide](../entretiens/guide.md), que des appels manqués lui font perdre des demandes ou lui coûtent du temps de rappel, **et** qu'il n'a pas aujourd'hui de solution qui règle ce problème (questions 2 et 11 à 14). Sinon **Non**. Le verbatim qui justifie la réponse est noté dans « Remarques ». Le fondateur ne déduit pas le besoin du seul nombre d'appels manqués.

**Formule :** `nombre de lignes où Besoin confirmé = "Oui"`.

**Critère :** au moins **8 sur 15**.

### Nombre de pilotes

**Formule :** `nombre de lignes où Pilote = "Oui"` (les « Peut-être » sont comptés à part et ne comptent pas comme pilotes).

**Critère :** au moins **5**.

### Indicateurs complémentaires (informatifs, sans seuil)

Ces indicateurs éclairent les questions ouvertes de l'étude et la revue de la porte 0. **Aucun n'est un critère de passage** : ils n'ont pas de seuil.

| Indicateur | Formule (colonnes de la grille) | Usage |
| --- | --- | --- |
| Pilotes possibles | `nombre de lignes où Pilote = "Peut-être"` | Réserve pour atteindre 5 à 10 pilotes |
| Métiers des pilotes | `nombre de valeurs distinctes de Métier parmi les lignes où Pilote = "Oui"` | Diversité du panel pilote (P1-14) |
| Part d'artisans avec agenda numérique | `nombre de lignes où Agenda num. = "Oui" / 15` | Question ouverte 4 de l'étude |
| Part d'artisans avec logiciel de devis | `nombre de lignes où Logiciel devis ≠ "Aucun" / 15` | Question ouverte 3 (partenariats éditeurs) |
| Prix acceptable médian | `médiane(Prix acceptable)` | Comparaison **indicative** avec la grille de prix de l'étude (Solo 59 €, Pro 99 €, Équipe 179 € : [étude, « Économie unitaire »](../etude/etude-avant-developpement.md#économie-unitaire)) |
| Artisans prêts à payer l'offre Solo | `nombre de lignes où Prix acceptable ≥ 59` | Même comparaison indicative (59 € = prix de l'offre Solo de l'étude, pas un seuil de décision) |
| Intérêt fort | `nombre de lignes où Intérêt ≥ 4 / 15` | Informatif |

### Résultats agrégés

*(À remplir après les 15 entretiens)*

| Indicateur | Résultat | Critère (à valider par le fondateur) | Atteint |
| --- | --- | --- | --- |
| Besoin confirmé | _/15 | ≥ 8/15 | |
| Pilotes (Oui) | _/15 | ≥ 5 | |
| Pilotes possibles (Peut-être) | _/15 | — | — |
| Métiers des pilotes | _ métiers | — | — |
| Part agenda numérique | _ % | — | — |
| Part logiciel de devis | _ % | — | — |
| Prix acceptable médian | _ €/mois | — (comparaison indicative : Solo 59 €) | — |
| Prêts à payer l'offre Solo | _/15 | — | — |
| Intérêt fort | _/15 | — | — |
