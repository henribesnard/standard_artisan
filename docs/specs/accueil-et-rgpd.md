# Accueil et RGPD — spécification fonctionnelle V1

Ce document définit la phrase d'accueil et l'information RGPD prononcées par l'agent vocal à l'étape 2 du [parcours d'appel](parcours-appel.md).

## Obligations légales

### AI Act, article 50 (en vigueur depuis le 02/08/2026)

Les systèmes d'IA qui interagissent directement avec des personnes doivent informer celles-ci qu'elles parlent à une IA, « de manière claire et distinguable au plus tard au début de la première interaction ». Sanction : jusqu'à 15 M EUR ou 3 % du chiffre d'affaires mondial.

*Source : [Commission européenne, FAQ sur l'article 50](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act), vérifié le 2026-12-03.*

### RGPD — information des appelants

La CNIL recommande une information en deux temps pour l'enregistrement des appels téléphoniques :

1. **Message vocal au début de l'appel** : existence du traitement, finalité, droit d'opposition.
2. **Information complète accessible** : renvoi vers une notice détaillée (site web, e-mail).

La conservation des enregistrements audio est limitée (la CNIL retient jusqu'à 6 mois). La transcription pour le fonctionnement du service est un traitement distinct.

*Source : [CNIL, L'écoute et l'enregistrement des appels](https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail), vérifié le 2026-12-03.*

---

## Phrase d'accueil — mot pour mot

> *Ce texte est à valider par un juriste (H-08) avant tout test avec du public.*

### Variante courte (par défaut)

> **« Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM DE L'ENTREPRISE]. Cet appel est transcrit pour traiter votre demande. Vous pouvez vous opposer à la conservation de cette transcription à tout moment. Comment puis-je vous aider ? »**

Durée estimée : 10 à 12 secondes.

### Variante longue (si l'enregistrement audio est activé)

> **« Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM DE L'ENTREPRISE]. Je ne suis pas [PRÉNOM DE L'ARTISAN], je suis un assistant par intelligence artificielle.**
>
> **Cet appel est enregistré et transcrit pour traiter votre demande et améliorer le service. L'enregistrement est conservé trente jours au maximum. Vous pouvez vous opposer à l'enregistrement et à la conservation de la transcription à tout moment en me le disant.**
>
> **Pour en savoir plus sur vos droits, vous recevrez un lien par SMS après notre échange.**
>
> **Comment puis-je vous aider ? »**

Durée estimée : 18 à 22 secondes.

---

## Paramètres configurables par l'artisan

| Paramètre | Valeur par défaut | Description |
| --- | --- | --- |
| `nom_entreprise` | *(obligatoire à la configuration)* | Nom de l'entreprise tel qu'il est prononcé |
| `prenom_artisan` | *(obligatoire)* | Prénom de l'artisan (utilisé dans la variante longue) |
| `enregistrement_audio` | `false` | Si `true`, la variante longue est utilisée |
| `url_rgpd` | *(facultatif)* | URL de la page d'information RGPD, envoyée par SMS |

---

## Information RGPD complète

L'information complète est accessible sur la page web de l'artisan (ou une page hébergée par la plateforme). Elle contient :

### Finalités du traitement

1. **Qualification de la demande** : transcription de l'appel pour identifier la demande du client, recueillir les informations nécessaires et transmettre une fiche à l'artisan.
2. **Prise de rendez-vous** : utilisation de l'agenda de l'artisan pour proposer un créneau.
3. **Communication** : envoi d'un SMS de confirmation au client, envoi de la fiche à l'artisan.
4. **Amélioration du service** (si l'enregistrement audio est activé) : relecture des appels pour corriger les erreurs de transcription et améliorer la qualité.

### Base légale

- **Intérêt légitime** (art. 6.1.f du RGPD) pour la qualification et la transmission de la fiche : l'artisan a un intérêt légitime à ne pas perdre les appels de ses clients ; le client a un intérêt à voir sa demande traitée.
- **Enregistrement audio, si activé : base légale à confirmer par le juriste** ([dossier-juriste.md](dossier-juriste.md), question 15). Le texte d'accueil annonce l'enregistrement et permet de s'y opposer : c'est un mécanisme d'opposition, qui correspond à l'intérêt légitime (art. 6.1.f) plutôt qu'au consentement (art. 6.1.a, accord préalable). Si le juriste retient le consentement, l'accueil devra demander un accord explicite avant d'enregistrer.
- **Opposition pendant l'appel** (par un simple mot) : l'enregistrement audio s'arrête et la partie déjà enregistrée est supprimée ; la transcription sert encore à établir la fiche pendant l'appel, puis elle est supprimée à la fin de l'appel. Même règle dans [parcours-appel.md](parcours-appel.md), règle transversale 4.

### Durée de conservation

| Donnée | Durée | Justification |
| --- | --- | --- |
| Transcription de l'appel | 30 jours ; supprimée à la fin de l'appel si l'appelant s'y est opposé | Suivi de la demande et amélioration |
| Fiche transmise à l'artisan | Durée de la relation commerciale + 3 ans (prescription) | Suivi client |
| Enregistrement audio (si activé) | 30 jours maximum ; supprimé dès l'opposition de l'appelant | Amélioration de la transcription |
| Journaux techniques (logs) | 12 mois | Sécurité et débogage |

### Droits des personnes

Conformément au RGPD, l'appelant dispose des droits suivants :
- **Accès** à ses données
- **Rectification** des informations inexactes
- **Effacement** (« droit à l'oubli »)
- **Opposition** au traitement
- **Portabilité** des données
- **Limitation** du traitement

Contact pour exercer ses droits : l'adresse e-mail de l'artisan (responsable de traitement) ou l'adresse de contact de la plateforme (sous-traitant).

### Responsable de traitement et sous-traitant

- **Responsable de traitement** : l'artisan (l'entreprise qui utilise le service).
- **Sous-traitant** : l'éditeur de la plateforme, dans le cadre d'un contrat de sous-traitance conforme à l'article 28 du RGPD.

### Hébergement

Les données sont hébergées dans l'Union européenne.
