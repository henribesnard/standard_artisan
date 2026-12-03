# Grille de synthèse des entretiens artisans

Ce fichier est la grille de synthèse **anonymisée** des 15 entretiens d'artisans (tâche H-06). Le fondateur la remplit au fur et à mesure des entretiens à partir du [guide d'entretien](../entretiens/guide.md).

**Règle :** aucun nom, prénom, numéro de téléphone ou adresse dans ce fichier. Seul le code artisan est utilisé. La correspondance code ↔ identité réelle reste dans un document personnel hors dépôt.

---

## Grille de synthèse

| Code | Métier | Taille (pers.) | Opérateur | Téléphone | Agenda num. | Logiciel devis | Appels manqués/sem. | Intérêt (1-5) | Prix acceptable (€/mois) | Pilote (O/N) | Remarques |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A01 | | | | | | | | | | | |
| A02 | | | | | | | | | | | |
| A03 | | | | | | | | | | | |
| A04 | | | | | | | | | | | |
| A05 | | | | | | | | | | | |
| A06 | | | | | | | | | | | |
| A07 | | | | | | | | | | | |
| A08 | | | | | | | | | | | |
| A09 | | | | | | | | | | | |
| A10 | | | | | | | | | | | |
| A11 | | | | | | | | | | | |
| A12 | | | | | | | | | | | |
| A13 | | | | | | | | | | | |
| A14 | | | | | | | | | | | |
| A15 | | | | | | | | | | | |

### Légende des colonnes

| Colonne | Contenu | Valeurs possibles |
| --- | --- | --- |
| **Code** | Identifiant anonyme | A01 à A15 |
| **Métier** | Métier principal | Plombier, Chauffagiste, Électricien, Maçon, Peintre, Menuisier, Couvreur, Serrurier, Autre |
| **Taille** | Nombre de personnes (artisan inclus) | 1, 2-5, 6-10, 10+ |
| **Opérateur** | Opérateur mobile principal | Orange, SFR, Bouygues, Free, MVNO (préciser) |
| **Téléphone** | Type de téléphone | iPhone, Android |
| **Agenda num.** | Utilise un agenda numérique | Oui (préciser lequel), Non |
| **Logiciel devis** | Logiciel de devis/facturation | Obat, Tolteck, Batappli, Extrabat, Autre (préciser), Aucun |
| **Appels manqués/sem.** | Estimation hebdomadaire | Nombre |
| **Intérêt** | Niveau d'intérêt pour le service | 1 (aucun) à 5 (très intéressé) |
| **Prix acceptable** | Budget mensuel déclaré acceptable | Montant en euros |
| **Pilote** | Accepterait de tester le service | Oui, Non, Peut-être |
| **Remarques** | Verbatims notables, freins exprimés | Texte libre |

---

## Règles de calcul pour la porte 0

Ces indicateurs alimentent la revue de la porte 0 (session P0-08) pour les critères complémentaires :

### Besoin confirmé

Le besoin est **confirmé** si au moins **10 artisans sur 15** (67 %) déclarent :
- avoir 5 appels manqués ou plus par semaine **ou**
- ne pas avoir de système de rappel organisé.

**Formule :** `nombre d'artisans avec (appels_manqués >= 5 OU pas_de_rappel_organisé) / 15`

### Nombre de pilotes

Le recrutement de pilotes est **suffisant** si au moins **5 artisans** répondent « Oui » à la question pilote, avec une diversité de métiers (au moins 2 métiers différents).

**Formule :** `nombre d'artisans avec pilote = "Oui"` (objectif : ≥ 5)

### Indicateurs complémentaires

| Indicateur | Formule | Seuil pour la porte 0 |
| --- | --- | --- |
| Part d'artisans avec agenda numérique | `agenda_num = "Oui" / 15` | Pas de seuil (question ouverte 4) |
| Prix moyen acceptable | `moyenne(prix_acceptable)` | Doit être ≥ 39 €/mois pour la viabilité économique |
| Part d'artisans avec logiciel de devis | `logiciel_devis ≠ "Aucun" / 15` | Pas de seuil (informatif) |
| Taux d'intérêt fort (4 ou 5) | `intérêt >= 4 / 15` | ≥ 50 % (informatif, pas bloquant) |

### Résultats agrégés

*(À remplir après les 15 entretiens)*

| Indicateur | Résultat | Seuil | Atteint |
| --- | --- | --- | --- |
| Besoin confirmé | _/15 | ≥ 10/15 | |
| Pilotes recrutés | _/15 | ≥ 5 | |
| Diversité pilotes (métiers) | _ métiers | ≥ 2 | |
| Prix moyen acceptable | _ €/mois | ≥ 39 € | |
| Part agenda numérique | _ % | — | |
| Part logiciel de devis | _ % | — | |
| Taux d'intérêt fort | _ % | ≥ 50 % | |
