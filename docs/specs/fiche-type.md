# Fiche type transmise à l'artisan — spécification fonctionnelle V1

Ce document définit les champs de la fiche transmise à l'artisan après un appel qualifié (étape 8 du [parcours d'appel](parcours-appel.md)), ainsi que la définition d'une **fiche complète** utilisée comme indicateur clé dans [criteres-mvp.md](criteres-mvp.md).

## Champs de la fiche

### Champs obligatoires

Ces champs sont requis pour qu'une fiche soit considérée comme **complète** (voir la définition en fin de document).

| Champ | Type | Description |
| --- | --- | --- |
| `id_appel` | identifiant unique | Identifiant interne de l'appel |
| `horodatage` | date et heure UTC | Date et heure de début de l'appel |
| `intention` | enum (10 valeurs) | Intention identifiée (voir [intentions-v1.md](intentions-v1.md)) |
| `nom_appelant` | texte | Nom de l'appelant (tel que transcrit et confirmé) |
| `telephone_appelant` | numéro | Numéro de rappel de l'appelant |
| `adresse_intervention` | texte structuré | Adresse du lieu d'intervention, vérifiée dans la BAN |
| `adresse_ban_score` | nombre (0 à 1) | Score de confiance du géocodage BAN |
| `type_travaux` | texte | Description du problème ou des travaux demandés |
| `creneau` | texte ou date | Créneau de rendez-vous daté (jour et demi-journée au moins), ferme ou « à confirmer par l'artisan » ; vide si aucun créneau daté |

### Champs facultatifs

| Champ | Type | Description |
| --- | --- | --- |
| `type_logement` | texte | Maison, appartement (et étage si pertinent) |
| `urgence_percue` | texte | Niveau d'urgence exprimé par l'appelant (non vital) |
| `depuis_quand` | texte | Depuis quand le problème existe |
| `details_qualification` | texte | Réponses aux questions de qualification par métier |
| `duree_appel` | nombre (secondes) | Durée totale de l'appel |
| `transcription_resume` | texte | Résumé de la conversation (généré par le modèle de langage) |
| `photos_url` | URL | Lien vers les photos envoyées par le client |
| `remarques` | texte | Notes libres de l'agent (réclamation, suivi, message personnel) |

### Champs techniques (non affichés à l'artisan par défaut)

| Champ | Type | Description |
| --- | --- | --- |
| `numero_appelant_brut` | numéro | Numéro présenté par l'opérateur (avant confirmation) |
| `adresse_brute` | texte | Adresse telle que transcrite avant vérification BAN |
| `adresse_ban_id` | identifiant | Identifiant BAN de l'adresse géocodée |
| `fiche_complete` | booléen | `true` si tous les champs obligatoires sont remplis |
| `statut` | enum | `brouillon`, `transmise`, `lue`, `traitee` |

---

## Définition d'une fiche complète

Une fiche est **complète** si et seulement si les conditions suivantes sont toutes remplies :

1. L'intention est identifiée (champ `intention` non vide, différent de « autre »).
2. Le nom de l'appelant est renseigné (`nom_appelant` non vide).
3. Le numéro de rappel est renseigné (`telephone_appelant` non vide).
4. L'adresse d'intervention est renseignée et vérifiée dans la BAN avec un score de confiance supérieur ou égal à 0.5 (`adresse_intervention` non vide et `adresse_ban_score` >= 0.5).
5. Le type de travaux est décrit (`type_travaux` non vide).
6. Un créneau daté est posé, ferme ou à confirmer par l'artisan (`creneau` contient au moins un jour et une demi-journée ; « à confirmer » sans date ne compte pas).

Cette définition est reprise dans [criteres-mvp.md](criteres-mvp.md) pour le calcul de l'indicateur « appel qualifié exploitable ».

---

## Exemple de fiche (e-mail)

```
Objet : Nouvelle demande — Fuite sous évier — Jean MARTIN

Bonjour,

Vous avez reçu une nouvelle demande via votre assistant téléphonique.

📋 FICHE D'APPEL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Date :         03/12/2026 à 14h32
Type :         Dépannage non urgent
Appelant :     Jean MARTIN
Téléphone :    06 12 34 56 78
Adresse :      12 rue des Lilas, 75011 Paris
Logement :     Appartement, 3e étage

Demande :      Fuite sous l'évier de la cuisine.
               Goutte-à-goutte depuis ce matin.
               L'arrivée d'eau n'a pas été coupée.

Créneau :      Jeudi 05/12 matin (à confirmer)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Répondez à ce message ou connectez-vous à l'application
pour confirmer ou modifier le créneau.
```

---

## Exemple de fiche (SMS à l'artisan)

```
Nvelle demande — Jean MARTIN
06 12 34 56 78
Fuite sous évier, goutte-à-goutte
12 rue des Lilas, 75011 Paris
RDV proposé : jeu 05/12 matin
Détails : [lien vers l'application]
```

---

## Exemple de SMS au client

```
[NOM ENTREPRISE] — Votre demande a bien été transmise
à l'artisan.

Récapitulatif :
- Fuite sous l'évier
- RDV proposé : jeudi 05/12 matin
  (à confirmer par l'artisan)

Pour envoyer des photos :
https://domaine-marque.fr/photos/abc123

L'artisan vous recontactera pour confirmer.
```

**Le lien est complet, sur le domaine de la marque, sans raccourcisseur d'URL** (invariant produit 7, charte AF2M).

---

## Canaux de transmission

| Canal | Destinataire | Contenu |
| --- | --- | --- |
| E-mail | Artisan | Fiche complète (format ci-dessus) |
| SMS | Artisan | Fiche résumée avec lien vers l'application |
| Application web | Artisan | Fiche complète, actions (confirmer, modifier, appeler) |
| API logiciel de devis | Artisan (si connecté) | Fiche au format structuré (JSON) |
| SMS | Client | Récapitulatif et lien photos |
