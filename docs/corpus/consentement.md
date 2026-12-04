# Consentement des personnes enregistrées et règles de conservation

Les voix enregistrées pour le corpus sont des **données personnelles** : une voix permet de reconnaître quelqu'un. Ce document donne le **formulaire de consentement** à faire signer à chaque personne **avant** son premier enregistrement, et les **règles de conservation et de suppression** que le fondateur applique.

Documents liés : [scénarios](scenarios.md) · [procédure d'enregistrement](procedure-enregistrement.md) · [guide d'annotation](guide-annotation.md).

Ce texte n'a pas été relu par un juriste. Il est à joindre au dossier de `H-08` si le fondateur le souhaite ; il suit les principes du RGPD (consentement, information, limitation de la durée, droits des personnes).

---

## Règles appliquées par le fondateur

| Règle | Application |
| --- | --- |
| **Base légale** | Consentement de la personne (RGPD, art. 6.1.a), donné par écrit, retirable à tout moment. |
| **Personnes** | Adultes volontaires uniquement. Aucune voix de mineur, même en fond. Aucune personne enregistrée à son insu (y compris un passant ou un proche dans la pièce). |
| **Minimisation** | La personne joue un rôle fictif : elle ne donne **jamais** son vrai nom, son vrai numéro ni sa vraie adresse pendant l'appel. Les noms, numéros et adresses dits viennent des [scénarios](scenarios.md). Le corpus ne relie la voix qu'à un pseudonyme (`L01`), un accent décrit par la personne et une tranche d'âge. |
| **Pseudonymisation** | Le nom réel n'apparaît que sur le formulaire signé, rangé à part de l'audio. Fichiers nommés `C001.wav`, sans nom ni date personnelle. |
| **Stockage** | Poste du fondateur, disque ou dossier chiffré, une sauvegarde chiffrée hors ligne. Jamais dans le dépôt, jamais dans une session d'agent cloud, jamais en pièce jointe d'un e-mail. Détail : [procédure, § 5](procedure-enregistrement.md#5-nommer-et-stocker-hors-du-dépôt). |
| **Sous-traitants** | Twilio (société américaine ; région de traitement États-Unis par défaut, Irlande si le routage vers l'UE fonctionne, voir la [procédure](procedure-enregistrement.md#comparaison-des-options)) reçoit l'appel et produit l'enregistrement, supprimé chez lui **le jour même** après téléchargement, 7 jours au plus. Pendant le banc de transcription (`P0-05`), l'audio est envoyé aux fournisseurs comparés : Mistral (France), Gladia (France), Deepgram (États-Unis). `P0-05` désactive chez chacun la conservation des données et leur usage pour l'entraînement quand l'option existe, et le note dans son rapport. |
| **Durée** | Audio, références et manifeste supprimés à la **fin de la phase 0** (revue de la porte 0, `P0-08`), et au plus tard **6 mois** après l'enregistrement. Exception : la personne qui coche l'option de conservation prolongée, pour 12 mois au plus après l'enregistrement (jusqu'à la revue de la porte MVP). |
| **Ce qui reste** | Les résultats agrégés et anonymes du banc (taux d'erreur, latences par fournisseur) restent dans le dépôt. Les transcriptions texte, qui ne contiennent que des informations fictives, ne sont gardées sans l'audio que si la personne coche l'option correspondante. |
| **Données réelles dites par erreur** | Si une personne donne une vraie information personnelle pendant un appel, l'enregistrement est supprimé partout (Twilio compris) et refait. |
| **Retrait** | Sur simple demande, sans justification : suppression de l'audio, de la référence et de la ligne du manifeste sous un mois (RGPD, art. 12.3), confirmation écrite. Les résultats agrégés déjà calculés ne sont pas recalculés. |
| **Rémunération** | Aucune. |

### Registre des consentements (hors dépôt)

Un tableau tenu par le fondateur, rangé avec les formulaires : pseudonyme, référence du formulaire (`CS-L01`), date de signature, options cochées, date de retrait éventuel, date de suppression effective. Il sert à appliquer les durées ci-dessus et à répondre à une demande d'accès ou de retrait.

### Suppression de fin de phase 0 (à cocher par le fondateur)

- [ ] Enregistrements Twilio : aucun restant (console, Monitor > Logs > Voice > Call recordings).
- [ ] Audio, références et manifeste de travail supprimés sur le poste et sur la sauvegarde, sauf personnes ayant coché la conservation prolongée.
- [ ] Données envoyées aux fournisseurs de transcription : suppression demandée ou vérifiée selon leur option de conservation (`P0-05`).
- [ ] Registre mis à jour (date de suppression par personne).

---

## Formulaire de consentement

À imprimer en deux exemplaires : un pour la personne, un pour le fondateur. Remplacer les champs entre crochets avant impression.

> **Enregistrement d'appels de test : projet de standard téléphonique pour artisans**
>
> **Qui est responsable ?** [Prénom Nom du fondateur, ou raison sociale de la structure], [adresse e-mail de contact du projet].
>
> **Pourquoi enregistrer votre voix ?** Pour constituer un petit corpus d'appels simulés (30 à 200 appels) et comparer des logiciels de transcription de la parole en texte sur de l'audio téléphonique. Le projet développe un assistant téléphonique qui répond aux clients des artisans (plombiers, chauffagistes, électriciens). Votre voix n'est pas utilisée pour vous reconnaître ni pour vous identifier, ni pour fabriquer une voix de synthèse.
>
> **Comment ?** Vous appelez un numéro de test depuis votre téléphone et vous jouez un client fictif à partir d'un scénario écrit. Vous ne donnez jamais vos vraies coordonnées pendant l'appel : le nom, l'adresse et le numéro à dire sont dans le scénario.
>
> **Quelles données ?** L'enregistrement de votre voix, sa transcription écrite, et trois informations sans votre nom : un pseudonyme (par exemple L01), votre accent tel que vous le décrivez, votre tranche d'âge. Votre nom figure seulement sur ce formulaire, rangé à part.
>
> **Qui y a accès ?** Le responsable du projet, et la personne qui relit les transcriptions, tenue à la confidentialité. Des prestataires techniques traitent l'audio pour le compte du projet : **Twilio** (États-Unis), qui reçoit l'appel et produit l'enregistrement, supprimé chez lui le jour même après téléchargement (7 jours au plus) ; les logiciels de transcription testés, **Mistral** et **Gladia** (France) et **Deepgram** (États-Unis). Votre voix peut donc être traitée temporairement hors de l'Union européenne.
>
> **Combien de temps ?** Jusqu'à la fin de la phase de test du projet, et au plus tard **6 mois** après l'enregistrement, sauf si vous cochez l'option ci-dessous. Seuls des résultats chiffrés anonymes (taux d'erreur par logiciel) sont conservés ensuite.
>
> **Vos droits.** Vous pouvez à tout moment, sans justification, retirer votre consentement et demander la suppression de vos enregistrements, ou y accéder, en écrivant à [adresse e-mail de contact du projet]. Le retrait ne remet pas en cause ce qui a été fait avant. Réponse sous un mois. Vous pouvez aussi adresser une réclamation à la CNIL (cnil.fr).
>
> **Je déclare être majeur(e)** et :
>
> - [ ] j'accepte que ma voix soit enregistrée lors d'appels de test et utilisée pour comparer des logiciels de transcription, dans les conditions ci-dessus ;
> - [ ] j'accepte que l'enregistrement soit traité temporairement par Twilio et Deepgram, aux États-Unis ;
> - [ ] *(facultatif)* j'accepte une conservation prolongée de mes enregistrements, **12 mois au plus** après l'enregistrement, pour vérifier la qualité du service pendant sa phase pilote ;
> - [ ] *(facultatif)* j'accepte que les **transcriptions écrites** de mes appels (texte fictif, sans l'audio) soient conservées après la suppression de l'audio, pour tester la détection des situations d'urgence du service.
>
> Nom et prénom : ……………………………………  Pseudonyme attribué : L……  Référence : CS-L……
>
> Fait à …………………, le ………………… Signature :

Les deux premières cases sont nécessaires pour participer. Sans elles, on n'enregistre pas la personne.
