# Dossier pour le juriste — tâche H-08

> Ce document rassemble les textes et questions à soumettre au juriste avant tout test avec du public. Il est produit par la session P0-02 et fait partie des livrables de [H-08](../TACHES_MANUELLES.md).

## Contexte du projet

**Standard artisan** est un standard téléphonique par intelligence artificielle destiné aux artisans du bâtiment. Quand l'artisan ne décroche pas, l'appel est renvoyé vers un numéro 09 de la plateforme. Un agent vocal s'annonce comme assistant virtuel, détecte les urgences par des règles fixes, qualifie la demande et transmet une fiche à l'artisan.

L'artisan est **responsable de traitement** au sens du RGPD. L'éditeur de la plateforme est **sous-traitant** (article 28 du RGPD).

## Documents à relire

### 1. Phrase d'accueil (AI Act, art. 50)

Texte mot pour mot dans [accueil-et-rgpd.md](accueil-et-rgpd.md), section « Phrase d'accueil ».

**Variante courte :**
> « Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM]. Cet appel est transcrit pour traiter votre demande. Vous pouvez vous y opposer à tout moment. Comment puis-je vous aider ? »

**Variante longue (si enregistrement audio activé) :**
> « Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM]. Je ne suis pas [PRÉNOM], je suis un assistant par intelligence artificielle. Cet appel est enregistré et transcrit pour traiter votre demande et améliorer le service. L'enregistrement est conservé trente jours au maximum. Vous pouvez vous opposer à l'enregistrement à tout moment en me le disant, et je le désactiverai. Pour en savoir plus sur vos droits, vous recevrez un lien par SMS après notre échange. Comment puis-je vous aider ? »

### 2. Script d'urgence gaz / CO

Texte mot pour mot dans [urgences.md](urgences.md), section « Script d'urgence ».

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : sortez du logement tout de suite. Ne touchez aucun interrupteur électrique, n'allumez rien, n'éteignez rien.
>
> Deuxièmement : une fois dehors, appelez le numéro Urgence Sécurité Gaz de GRDF : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois. L'appel est gratuit, vingt-quatre heures sur vingt-quatre.
>
> Si vous ne pouvez pas appeler ce numéro, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.
>
> Est-ce que vous pouvez sortir du logement maintenant ? »

### 3. Script d'urgence incendie / fumée

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : sortez du logement tout de suite. Fermez les portes derrière vous sans les verrouiller.
>
> Deuxièmement : une fois dehors, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement.
>
> Est-ce que vous pouvez sortir du logement maintenant ? »

### 4. Script d'urgence électrique

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : ne touchez à rien. Éloignez-vous du tableau électrique et de tout fil ou appareil endommagé.
>
> Deuxièmement : si vous pouvez le faire en toute sécurité, coupez le disjoncteur général.
>
> Troisièmement : s'il y a de l'eau près du tableau électrique ou des fils, sortez du logement et appelez les pompiers au dix-huit, ou le cent douze.
>
> Je préviens l'artisan de votre appel.
>
> Est-ce que vous êtes en sécurité ? »

### 5. Information RGPD

Texte complet dans [accueil-et-rgpd.md](accueil-et-rgpd.md), section « Information RGPD complète ».

---

## Questions précises à poser au juriste

### Sur l'AI Act (article 50)

1. **La phrase d'accueil (variante courte) suffit-elle** pour remplir l'obligation de transparence de l'article 50, paragraphe 1 ? Faut-il explicitement dire « intelligence artificielle » ou « assistant virtuel » suffit-il ?

2. **La variante longue est-elle nécessaire** dès lors que l'enregistrement audio est activé, ou la variante courte suffit-elle dans tous les cas ?

3. **L'exemption « circonstances manifestement évidentes »** de l'article 50 s'applique-t-elle à un standard téléphonique IA, ou faut-il toujours l'annoncer explicitement ?

### Sur le RGPD

4. **L'intérêt légitime** (art. 6.1.f) est-il la base légale appropriée pour la transcription et la transmission de la fiche, ou faut-il recourir au consentement ?

5. **La durée de conservation de 30 jours** pour les enregistrements audio et les transcriptions est-elle conforme aux recommandations de la CNIL ? Faut-il différencier la transcription de l'enregistrement audio ?

6. **Le droit d'opposition par un simple mot pendant l'appel** (« je m'oppose ») est-il un mécanisme suffisant au sens du RGPD ? Quelle preuve garder ?

7. **Le contrat de sous-traitance (art. 28)** doit-il contenir des clauses spécifiques liées à l'IA (audit, transparence algorithmique) au-delà des clauses standard ?

### Sur les scripts d'urgence

8. **L'ordre des consignes du script gaz** est-il sûr ? (1. Sortir, 2. Ne pas toucher aux interrupteurs, 3. Appeler GRDF, 4. Appeler 18/112 en alternative.) Faut-il inverser l'ordre ou ajouter une consigne ?

9. **Le script d'urgence crée-t-il une obligation de résultat** pour la plateforme (l'appelant doit effectivement sortir et appeler) ou une obligation de moyens (la plateforme a donné les consignes) ? Quelle responsabilité en cas de dommage si l'appelant ne suit pas les consignes ?

10. **L'exclusion des urgences vitales dans les CGV** est-elle suffisante pour limiter la responsabilité, sachant que la directive 2024/2853 fait du logiciel un « produit » et impose la responsabilité sans faute en cas de défaut ?

### Sur la responsabilité

11. **La directive 2024/2853** (produits défectueux, applicable au logiciel mis sur le marché après le 09/12/2026) est-elle transposée en droit français ? Si oui, par quel texte ? Quelles sont les implications pour la RC Pro de l'éditeur ?

12. **Les CGV** doivent-elles contenir une clause limitant la responsabilité en cas de mauvaise transcription d'une adresse ou d'un nom (erreur de la transcription automatique) ?

13. **L'artisan peut-il être tenu responsable** du contenu généré par l'agent vocal (par exemple, une information erronée sur les horaires ou la zone d'intervention) en tant que responsable de traitement ?

### Sur le démarchage

14. **Les rappels envoyés par la plateforme** (SMS de confirmation, SMS de suivi) sont-ils qualifiés de « prospection commerciale » au sens de la loi du 11/08/2026 ? Faut-il un consentement supplémentaire ?

---

## Documents de référence

| Document | Lien |
| --- | --- |
| AI Act, article 50 | [Commission européenne, FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) |
| CNIL, enregistrement des appels | [cnil.fr](https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail) |
| GRDF, numéro Urgence Sécurité Gaz | [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz) |
| Loi 2025-594 (démarchage) | [actu-juridique.fr](https://www.actu-juridique.fr/affaires/droit-economique/reforme-du-demarchage-telephonique-mise-en-pratique-depuis-le-11-aout-2026/) |
| Directive 2024/2853 (produits défectueux) | [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AC_202606005) |
| Étude avant développement | [docs/etude/etude-avant-developpement.md](../etude/etude-avant-developpement.md) |

---

## Livrables attendus du juriste

1. **Validation ou correction** de la phrase d'accueil (variantes courte et longue).
2. **Validation ou correction** des trois scripts d'urgence.
3. **Réponses aux 14 questions** ci-dessus.
4. **Modèle de CGV** adapté au service, incluant les clauses identifiées dans l'étude.
5. **Modèle de contrat de sous-traitance RGPD** (art. 28).
