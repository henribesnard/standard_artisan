# Parcours d'un appel — spécification fonctionnelle V1

Ce document décrit le parcours complet d'un appel entrant, de la sonnerie à la transmission de la fiche. Il reprend les 8 étapes de l'[étude avant développement](../etude/etude-avant-developpement.md) et détaille les cas d'erreur.

## Les 8 étapes du parcours nominal

### Étape 1 — Renvoi de l'appel

Le client appelle le 06 de l'artisan. Après 20 à 30 secondes sans réponse (ou si la ligne est occupée), l'opérateur mobile de l'artisan renvoie l'appel vers le numéro 09 de la plateforme.

**Entrée :** appel entrant sur le 06 de l'artisan.
**Sortie :** l'appel arrive sur le trunk SIP de la plateforme.

### Étape 2 — Accueil et annonce IA

L'agent vocal décroche et prononce la phrase d'accueil (voir [accueil-et-rgpd.md](accueil-et-rgpd.md)). Cette phrase :
- annonce qu'il s'agit d'un assistant virtuel (AI Act, art. 50) ;
- informe l'appelant sur l'enregistrement et ses droits (RGPD) ;
- cite le nom de l'entreprise de l'artisan.

**Entrée :** appel décroché par la plateforme.
**Sortie :** l'appelant sait qu'il parle à une IA et connaît ses droits.

### Étape 3 — Détection d'urgence

**Pendant toute la durée de l'appel**, un module déterministe (règles fixes, sans modèle de langage) surveille les tours de parole de l'appelant dans la transcription et les compare aux règles d'urgence (expressions en mots entiers, règles de proximité, combinaisons, exclusions : voir [urgences.md](urgences.md) et [urgences.yaml](urgences.yaml)). Si une règle correspond :
- le script de la catégorie détectée (gaz, incendie / fumée, électrisation, CO, électrique, selon la priorité) est déclenché immédiatement ; une autre catégorie détectée ensuite déclenche aussi son script, sauf si un script déjà prononcé la couvre, ou sous forme de variante (table d'enchaînement de [urgences.md](urgences.md)) ;
- le parcours nominal est interrompu.

Si aucune règle ne correspond mais que l'appelant emploie un terme d'inquiétude ou de danger (liste fixe `repli_doute`), l'agent prononce une fois la phrase de repli (« Si vous pensez qu'il y a un danger, n'attendez pas : appelez les pompiers au dix-huit, ou le cent douze. ») puis reprend le parcours (section « Limite connue et critère de P1-05 » d'[urgences.md](urgences.md)).

**Entrée :** transcription en continu.
**Sortie :** soit le parcours continue normalement, soit le script d'urgence prend le relais.

### Étape 4 — Identification de l'intention

L'agent vocal identifie l'intention de l'appelant parmi les [10 intentions de la V1](intentions-v1.md). Le modèle de langage est utilisé à cette étape pour comprendre la demande en langage naturel.

**Entrée :** les premières phrases de l'appelant.
**Sortie :** une intention identifiée (ou « autre » si hors périmètre).

### Étape 5 — Qualification de la demande

L'agent recueille les informations nécessaires selon l'intention et le métier de l'artisan (voir [qualification-par-metier.md](qualification-par-metier.md)) :
- type de travaux ;
- niveau d'urgence perçu (non vital) ;
- adresse du lieu d'intervention (vérifiée dans la Base Adresse Nationale) ;
- nom et numéro de rappel de l'appelant ;
- créneau souhaité.

L'agent reformule et fait confirmer les informations clés (adresse, nom, type de travaux).

**Entrée :** intention identifiée.
**Sortie :** informations de qualification recueillies et confirmées.

### Étape 6 — Prise de rendez-vous pour le devis

L'agent propose un créneau de devis :
- si l'agenda de l'artisan est connecté : proposition d'un créneau libre ;
- sinon : proposition d'un créneau « à confirmer par l'artisan ».

L'agent ne promet jamais de prix, de délai d'intervention, ni de diagnostic.

**Entrée :** informations de qualification, agenda de l'artisan.
**Sortie :** créneau posé ou « à confirmer ».

### Étape 7 — SMS au client

Un SMS est envoyé au client avec :
- le récapitulatif de la demande ;
- le créneau retenu (ou « à confirmer ») ;
- un lien pour envoyer des photos (sur le domaine de la marque, sans raccourcisseur d'URL).

**Entrée :** fiche complétée.
**Sortie :** SMS envoyé au client.

### Étape 8 — Fiche transmise à l'artisan

La fiche est envoyée à l'artisan par SMS, e-mail et dans l'application web (voir [fiche-type.md](fiche-type.md)). Si un logiciel de devis est connecté via API, la fiche y est aussi transmise.

**Entrée :** fiche complétée.
**Sortie :** artisan informé de la demande.

---

## Cas d'erreur et situations particulières

### Raccroché prématuré

L'appelant raccroche avant la fin de la qualification.

| Moment du raccroché | Action |
| --- | --- |
| Avant l'étape 3 (accueil en cours) | Aucune fiche. L'appel est journalisé comme « raccroché pendant l'accueil ». |
| Pendant la qualification (étapes 4-5) | Si le numéro de l'appelant est disponible (présentation du numéro), une fiche partielle est transmise à l'artisan avec la mention « appel interrompu ». |
| Après la qualification (étapes 6-8) | La fiche est transmise normalement avec la mention « raccroché avant confirmation du créneau ». |

### Silence prolongé

L'appelant ne parle plus pendant un délai configurable (par défaut : 10 secondes).

1. L'agent relance une première fois : « Êtes-vous toujours en ligne ? »
2. Après un deuxième silence (10 secondes) : « Je n'entends plus rien. Je vais raccrocher. Si vous souhaitez rappeler, n'hésitez pas. Au revoir. »
3. L'appel est terminé. Une fiche partielle est transmise si des informations ont été recueillies.

### Hors sujet

L'appelant formule une demande qui ne correspond à aucune des 10 intentions de la V1 (par exemple : demande de renseignement sur un autre corps de métier).

1. L'agent indique poliment que la demande sort du périmètre : « Je suis l'assistant de [nom de l'entreprise], spécialisé en [métier]. Je ne suis pas en mesure de vous aider sur ce sujet. »
2. L'agent propose de prendre un message pour l'artisan.
3. Si l'appelant accepte, une fiche est transmise avec l'intention « autre ».

### Appelant hostile ou insultant

1. L'agent reste poli et ne répond pas aux provocations.
2. Après deux échanges hostiles consécutifs : « Je comprends votre frustration. Je reste à votre disposition pour vous aider avec votre demande. »
3. Si l'hostilité persiste : « Je ne suis pas en mesure de poursuivre cet échange dans ces conditions. Je vous invite à rappeler ultérieurement. Au revoir. »
4. L'appel est terminé. L'événement est journalisé.

### Prospection entrante (démarcheur, fournisseur)

L'appelant est identifié comme un démarcheur ou un fournisseur (intention « fournisseur ou démarcheur », voir [intentions-v1.md](intentions-v1.md)).

1. L'agent indique poliment : « L'artisan ne prend pas les appels commerciaux par cette ligne. Merci de le contacter par e-mail. »
2. L'appel est terminé. L'événement est journalisé mais aucune fiche n'est transmise à l'artisan (sauf paramétrage contraire).

### Appel personnel pour l'artisan

L'appelant indique vouloir joindre l'artisan à titre personnel (intention « appel personnel », voir [intentions-v1.md](intentions-v1.md)).

1. L'agent indique : « [Prénom] n'est pas disponible pour le moment. Souhaitez-vous lui laisser un message ? »
2. Si oui, l'agent prend le message et le transmet par SMS à l'artisan avec la mention « message personnel ».
3. L'agent ne divulgue **jamais** l'agenda, l'adresse ni le numéro personnel de l'artisan.

---

## Règles transversales (toutes étapes)

1. **L'agent ne donne jamais de prix, de délai d'intervention ni de diagnostic.** Si l'appelant insiste : « C'est l'artisan qui vous donnera ces informations lors du rendez-vous de devis. »
2. **L'agent ne divulgue jamais l'agenda ni l'adresse de l'artisan.**
3. **Le script d'urgence (étape 3) est prioritaire** sur toutes les autres étapes : s'il se déclenche, il interrompt immédiatement le parcours en cours.
4. **L'appelant peut s'opposer** à tout moment pendant l'appel, par un simple mot (« je m'oppose », « je ne veux pas être enregistré »). L'agent confirme (« C'est noté. ») et : l'enregistrement audio, s'il était activé, s'arrête et la partie déjà enregistrée est supprimée ; la transcription continue pendant l'appel, car elle est nécessaire pour établir la fiche, puis elle est **supprimée à la fin de l'appel** au lieu d'être conservée 30 jours. La fiche transmise à l'artisan est conservée normalement. Mêmes règles dans [accueil-et-rgpd.md](accueil-et-rgpd.md).
5. **Journalisation :** chaque appel est journalisé avec un identifiant unique, l'horodatage, la durée, l'intention identifiée, le résultat (fiche complète, fiche partielle, raccroché, urgence, hors sujet, hostilité, prospection, appel personnel).
