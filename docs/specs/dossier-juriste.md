# Dossier pour le juriste — tâche H-08

> Ce document rassemble les textes et questions à soumettre au juriste avant tout test avec du public. Il est produit par la session P0-02 et fait partie des livrables de [H-08](../TACHES_MANUELLES.md).

## Contexte du projet

**Standard artisan** est un standard téléphonique par intelligence artificielle destiné aux artisans du bâtiment. Quand l'artisan ne décroche pas, l'appel est renvoyé vers un numéro 09 de la plateforme. Un agent vocal s'annonce comme assistant virtuel, détecte les urgences par des règles fixes, qualifie la demande et transmet une fiche à l'artisan.

L'artisan est **responsable de traitement** au sens du RGPD. L'éditeur de la plateforme est **sous-traitant** (article 28 du RGPD).

## Documents à relire

### 1. Phrase d'accueil (AI Act, art. 50)

Texte mot pour mot dans [accueil-et-rgpd.md](accueil-et-rgpd.md), section « Phrase d'accueil ».

**Variante courte :**
> « Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM]. Cet appel est transcrit pour traiter votre demande. Vous pouvez vous opposer à la conservation de cette transcription à tout moment. Comment puis-je vous aider ? »

**Variante longue (si enregistrement audio activé) :**
> « Bonjour, vous êtes en ligne avec l'assistant virtuel de l'entreprise [NOM]. Je ne suis pas [PRÉNOM], je suis un assistant par intelligence artificielle. Cet appel est enregistré et transcrit pour traiter votre demande et améliorer le service. L'enregistrement est conservé trente jours au maximum. Vous pouvez vous opposer à l'enregistrement et à la conservation de la transcription à tout moment en me le disant. Pour en savoir plus sur vos droits, vous recevrez un lien par SMS après notre échange. Comment puis-je vous aider ? »

### 2. Script d'urgence gaz

Textes mot pour mot, sources officielles et justification de l'ordre des consignes dans [urgences.md](urgences.md), section « Scripts d'urgence ».

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : sortez du logement tout de suite, avec toutes les personnes présentes. Ne touchez aucun interrupteur électrique, n'allumez rien, n'éteignez rien, ne faites aucune flamme.
>
> Deuxièmement : une fois dehors, loin du logement, appelez le numéro Urgence Sécurité Gaz de GRDF : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois. L'appel est gratuit, vingt-quatre heures sur vingt-quatre.
>
> Si quelqu'un se sent mal, ou si vous ne pouvez pas joindre ce numéro, appelez le quinze, le dix-huit ou le cent douze.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.
>
> Raccrochez maintenant et sortez. »


### 3. Script d'urgence CO (monoxyde de carbone)

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : ouvrez grand les portes et les fenêtres.
>
> Deuxièmement : si vous le pouvez, arrêtez la chaudière, le chauffe-eau, le poêle ou tout appareil de chauffage qui brûle du gaz, du fioul, du bois ou du charbon.
>
> Troisièmement : sortez du logement avec toutes les personnes présentes.
>
> Quatrièmement : une fois dehors, appelez les secours : le quinze, le dix-huit ou le cent douze. Pour une personne sourde ou malentendante : le cent quatorze, par SMS.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.
>
> Raccrochez maintenant et sortez. »


### 4. Script d'urgence incendie / fumée

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : sortez du logement tout de suite. Fermez les portes derrière vous sans les verrouiller.
>
> Deuxièmement : une fois dehors, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement.
>
> Raccrochez maintenant et sortez. »


### 5. Script d'urgence électrique (installation dangereuse)

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : ne touchez à rien. N'approchez pas du tableau électrique, des fils ni de l'appareil en cause.
>
> Deuxièmement : s'il y a de l'eau, de la fumée, des flammes ou une odeur de brûlé, sortez du logement tout de suite et, une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.
>
> Troisièmement : seulement s'il n'y a ni eau ni fumée, et si vous pouvez atteindre le disjoncteur général sans passer près du danger, coupez-le, avec les mains sèches. Sinon, n'y touchez pas.
>
> Si quelqu'un a été touché par le courant, ne le touchez pas et appelez le quinze, le dix-huit ou le cent douze.
>
> Je préviens l'artisan de votre appel.
>
> Est-ce que vous êtes en sécurité ? »


### 6. Script d'urgence électrisation (personne touchée par le courant)

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : ne touchez pas la personne tant qu'elle peut encore être en contact avec le courant.
>
> Deuxièmement : seulement si vous pouvez le faire sans danger, sans toucher la personne et sans eau autour de vous, coupez le courant au disjoncteur général.
>
> Troisièmement : appelez tout de suite le quinze, le dix-huit ou le cent douze.
>
> Restez près de la personne jusqu'à l'arrivée des secours.
>
> Je préviens l'artisan de votre appel. Raccrochez maintenant et appelez le quinze. »


### 7. Information RGPD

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

8. **L'ordre des consignes des cinq scripts** est-il sûr et suffisant ? Il suit les consignes officielles citées dans [urgences.md](urgences.md) : gaz (GRDF : sortir sans étincelle, appeler à distance), CO (Santé publique France : aérer, arrêter les appareils à combustion si possible, sortir, 15/18/112, 114), électrique (ne toucher à rien, sortir s'il y a eau ou fumée, couper le disjoncteur seulement sans danger), électrisation (INRS : ne pas toucher la victime, couper le courant seulement sans danger, 15/18/112). Faut-il ajouter, retirer ou inverser une consigne ? La consigne « Raccrochez maintenant et sortez » (qui met fin à l'appel) est-elle acceptable ?

9. **Le script d'urgence crée-t-il une obligation de résultat** pour la plateforme (l'appelant doit effectivement sortir et appeler) ou une obligation de moyens (la plateforme a donné les consignes) ? Quelle responsabilité en cas de dommage si l'appelant ne suit pas les consignes ?

10. **L'exclusion des urgences vitales dans les CGV** est-elle suffisante pour limiter la responsabilité, sachant que la directive 2024/2853 fait du logiciel un « produit » et impose la responsabilité sans faute en cas de défaut ?

### Sur la responsabilité

11. **La directive 2024/2853** (produits défectueux, applicable au logiciel mis sur le marché après le 09/12/2026) est-elle transposée en droit français ? Si oui, par quel texte ? Quelles sont les implications pour la RC Pro de l'éditeur ?

12. **Les CGV** doivent-elles contenir une clause limitant la responsabilité en cas de mauvaise transcription d'une adresse ou d'un nom (erreur de la transcription automatique) ?

13. **L'artisan peut-il être tenu responsable** du contenu généré par l'agent vocal (par exemple, une information erronée sur les horaires ou la zone d'intervention) en tant que responsable de traitement ?

### Sur le démarchage

14. **Les rappels envoyés par la plateforme** (SMS de confirmation, SMS de suivi) sont-ils qualifiés de « prospection commerciale » au sens de la loi n° 2025-594 (démarchage téléphonique, article L223-1 du Code de la consommation, en vigueur depuis le 11/08/2026) ? Faut-il un consentement supplémentaire ?

### Sur l'enregistrement audio et la priorité des urgences

15. **Base légale de l'enregistrement audio (option).** Le texte d'accueil annonce l'enregistrement et permet de s'y opposer à tout moment (mécanisme d'opposition). Est-ce compatible avec la base « consentement » (art. 6.1.a, qui suppose un accord préalable et libre), ou faut-il soit demander un accord explicite (« acceptez-vous que l'appel soit enregistré ? »), soit retenir l'intérêt légitime avec droit d'opposition ? Voir [accueil-et-rgpd.md](accueil-et-rgpd.md).

16. **Plusieurs urgences dans le même appel.** Quand plusieurs catégories sont détectées, un seul script est prononcé, selon la priorité gaz, incendie, CO, électrisation, électrique ([urgences.md](urgences.md)). Cette règle est-elle défendable, notamment quand une personne électrisée ou intoxiquée se trouve dans un logement où une odeur de gaz est aussi signalée ?

---

## Documents de référence

| Document | Lien |
| --- | --- |
| AI Act, article 50 | [Commission européenne, FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) |
| CNIL, enregistrement des appels | [cnil.fr](https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail) |
| GRDF, numéro Urgence Sécurité Gaz | [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz), [brochure de prévention GRDF](https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf) |
| Numéros d'urgence 15, 17, 18, 112, 114 | [service-public.gouv.fr, fiche F33954](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954) |
| Monoxyde de carbone, conduite à tenir | [Santé publique France](https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies) |
| Accident électrique, conduite à tenir | [INRS](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html), [Enedis](https://www.enedis.fr/aide-contact/depannage-et-urgences) |
| Loi n° 2025-594 (démarchage téléphonique) | [actu-juridique.fr](https://www.actu-juridique.fr/affaires/droit-economique/reforme-du-demarchage-telephonique-mise-en-pratique-depuis-le-11-aout-2026/) |
| Directive 2024/2853 (produits défectueux) | [EUR-Lex, ELI](https://eur-lex.europa.eu/eli/dir/2024/2853/oj/fra) (directive (UE) 2024/2853 du 23 octobre 2024) |
| Étude avant développement | [docs/etude/etude-avant-developpement.md](../etude/etude-avant-developpement.md) |

---

## Livrables attendus du juriste

1. **Validation ou correction** de la phrase d'accueil (variantes courte et longue).
2. **Validation ou correction** des cinq scripts d'urgence.
3. **Réponses aux 16 questions** ci-dessus.
4. **Modèle de CGV** adapté au service, incluant les clauses identifiées dans l'étude.
5. **Modèle de contrat de sous-traitance RGPD** (art. 28).
