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

Textes mot pour mot, sources officielles et justification de l'ordre des consignes dans [urgences.md](urgences.md), section « Scripts d'urgence ». Scripts corrigés le 2026-12-04 après la [revue sécurité indépendante](../rapports/P0-02-revue-securite-urgences.md) (passe CORR-3).

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : sortez du logement tout de suite, avec toutes les personnes présentes. Ne touchez à aucun interrupteur ni appareil électrique : n'allumez pas et n'éteignez pas la lumière. Ne faites aucune flamme.
>
> Deuxièmement : en sortant, seulement si c'est sur votre passage, fermez le robinet de gaz ou le bouton de la cuisinière, et ouvrez une fenêtre.
>
> Troisièmement : une fois dehors, loin du logement, appelez les pompiers au dix-huit, ou le cent douze.
>
> Pour le gaz de ville, appelez aussi Urgence Sécurité Gaz : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois.
>
> Personne sourde ou malentendante : le cent quatorze, par SMS.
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
> Quatrièmement : une fois dehors, appelez les secours : le quinze, le dix-huit ou le cent douze.
>
> Personne sourde ou malentendante : le cent quatorze, par SMS.
>
> Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.
>
> Raccrochez maintenant et sortez. »

### 4. Script d'urgence incendie / fumée

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Si le feu ou la fumée est chez vous, ou si l'escalier est sans fumée : sortez tout de suite avec toutes les personnes présentes. Fermez la porte de la pièce en feu et la porte d'entrée. Ne prenez pas l'ascenseur. Une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.
>
> Si la fumée est dans l'escalier ou sur le palier : ne sortez pas. Fermez votre porte, mouillez-la, et mettez des linges mouillés en bas. Allez à la fenêtre pour qu'on vous voie, et appelez tout de suite le dix-huit ou le cent douze.
>
> S'il y a de la fumée dans la pièce où vous êtes, baissez-vous près du sol.
>
> Personne sourde ou malentendante : le cent quatorze, par SMS.
>
> Je préviens l'artisan de votre appel. Une fois sorti, ne retournez pas à l'intérieur.
>
> Raccrochez maintenant et appelez le dix-huit. »

### 5. Script d'urgence électrique (installation dangereuse)

> « ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :
>
> Premièrement : ne touchez à rien. N'approchez pas du tableau électrique, des fils ni de l'appareil en cause.
>
> Deuxièmement : s'il y a de l'eau, de la fumée, des flammes ou une odeur de brûlé, sortez du logement tout de suite et, une fois dehors, appelez les pompiers au dix-huit, ou le cent douze.
>
> Troisièmement : s'il n'y a ni eau ni fumée, et si le disjoncteur général est loin du danger, vous pouvez le couper, les mains sèches. Dans le doute, n'y touchez pas.
>
> Si quelqu'un a été touché par le courant, ne le touchez pas et appelez le quinze, le dix-huit ou le cent douze.
>
> Personne sourde ou malentendante : le cent quatorze, par SMS.
>
> Je préviens l'artisan de votre appel. Ne remettez pas le courant avant qu'un électricien ait vérifié l'installation.
>
> Raccrochez maintenant. S'il y a de l'eau ou de la fumée, sortez. »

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
> Personne sourde ou malentendante : le cent quatorze, par SMS.
>
> Je préviens l'artisan de votre appel. Raccrochez maintenant et appelez le quinze. »

### 6 bis. Variante « électrisation après gaz » (urgences successives)

Prononcée seulement quand une électrisation est signalée dans un appel où le script gaz a été prononcé (table d'enchaînement de [urgences.md](urgences.md)).

> « ATTENTION, autre danger. Voici ce que vous devez faire :
>
> Ne touchez pas la personne. Ne touchez pas au disjoncteur ni à aucun interrupteur, à cause du gaz.
>
> Sortez et, une fois dehors, appelez tout de suite le dix-huit ou le cent douze : dites qu'il y a une odeur de gaz et une personne touchée par le courant.
>
> Raccrochez maintenant et sortez. »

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

8. **L'ordre des consignes des cinq scripts et de la variante** est-il sûr et suffisant ? Il suit les consignes officielles citées dans [urgences.md](urgences.md) :
   - **gaz** (GRDF, fiche 13 du Carnet de santé habitat, service-public) : sortir sans étincelle ; fermer le robinet ou le bouton de la cuisinière et ouvrir une fenêtre **seulement en sortant et sur le passage** (la fiche 13 les place avant la sortie, GRDF ne les cite pas : nous avons choisi de ne pas retarder la sortie) ; appeler le **18 ou le 112** une fois dehors, et **aussi** GRDF pour le gaz de ville ;
   - **CO** (Santé publique France) : aérer, arrêter les appareils à combustion si possible, sortir, 15 / 18 / 112, 114 ;
   - **incendie** (FNSPF, ministère du Logement, dépliant interministériel) : deux branches données d'emblée, sans question à l'appelant : **sortir** si le feu ou la fumée est chez lui (ou si l'escalier est libre), **rester enfermé**, porte fermée et mouillée, linges en bas, à la fenêtre, si la fumée est dans l'escalier ou sur le palier ; appeler le 18 tout de suite dans ce second cas ;
   - **électrique** (INRS, Santé.fr, fiche 12, guide de remise en état) : ne toucher à rien, sortir s'il y a eau ou fumée, couper le disjoncteur seulement sans eau ni fumée, loin du danger, mains sèches, ne pas remettre le courant avant vérification par un électricien ;
   - **électrisation** (INRS) : ne pas toucher la victime, couper le courant seulement sans danger, 15 / 18 / 112, rester près d'elle.
   Faut-il ajouter, retirer ou inverser une consigne ? La dernière phrase « Raccrochez maintenant… » (qui met fin à l'appel pour que l'appelant sorte ou appelle les secours) est-elle acceptable dans les cinq scripts ? Le 114 est cité dans chaque script : est-ce utile, ou faut-il le réserver au SMS récapitulatif (question 18) ?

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

16. **Plusieurs urgences dans le même appel.** Depuis CORR-3, chaque catégorie détectée déclenche son script une fois, dans le même tour (priorité gaz, incendie, électrisation, CO, électrique) ou plus tard, sauf si un script déjà prononcé la **couvre** (ses consignes y sont, ou elles le contrediraient : après le gaz, ni le CO ni l'électrique, qui font manipuler ; après l'incendie, ni le CO, qui fait ouvrir les fenêtres, ni l'électrique). L'ancienne règle « une urgence moins prioritaire détectée ensuite est seulement journalisée » a été abandonnée : elle privait une victime électrisée des consignes qui la protègent. Après le gaz, l'électrisation reçoit une **variante** sans disjoncteur qui fait sortir l'appelant et appeler le 18 de dehors, alors que l'INRS demande de rester avec la victime. Cette table d'enchaînement ([urgences.md](urgences.md)) est-elle défendable ? L'arbitrage de la variante doit-il être validé par un professionnel de la sécurité ?

### Sur la détection et ses limites (ajoutées après la revue sécurité du 2026-12-04)

17. **Faux négatifs résiduels.** La détection est déterministe : règles de mots, de proximité et de combinaison. La revue sécurité a montré qu'avant correction 21 formulations orales réalistes sur 29 ne déclenchaient rien. Après correction, les 83 cas positifs du YAML passent, mais ils ont été écrits par les auteurs des règles ; une urgence formulée autrement, ou mal transcrite, peut encore ne pas être détectée. Quelle est la responsabilité de la plateforme dans ce cas, au regard des questions 9 et 10 ? Que faut-il en dire à l'appelant (par exemple dans la phrase d'accueil : « en cas de danger, appelez le 18 ou le 112 ») et dans les CGV de l'artisan ?

18. **SMS récapitulatif des numéros.** Après un script, l'appelant raccroche en ayant entendu les numéros une ou deux fois, sous stress. Envoyer automatiquement un SMS qui reprend les numéros (18, 112, 15, GRDF, 114), sans lien raccourci (invariant 7), est-il compatible avec l'interdiction de la prospection (loi n° 2025-594, question 14) et avec l'information RGPD (base légale, numéro de l'appelant traité pour un motif de sécurité) ?

19. **Questions de qualification qui font manipuler l'appelant.** Hors urgence détectée, la qualification ([qualification-par-metier.md](qualification-par-metier.md)) peut demander « avez-vous vérifié le disjoncteur ? » ou « avez-vous purgé le radiateur ? ». Si l'appelant décrit mal une situation dangereuse non détectée, ces questions peuvent l'inciter à un geste risqué. Faut-il les retirer ou les accompagner d'une mise en garde ?

20. **Faux positifs acceptés.** Certaines phrases ordinaires déclenchent un script (« ma chaudière gaz fuit » pour une fuite d'eau, « ça sent l'œuf pourri » pour un chauffe-eau, négations non traitées). Interrompre un appel ordinaire par un script d'urgence pose-t-il un problème juridique (information trompeuse, préjudice de l'artisan) ?

21. **Avis d'un professionnel de la sécurité.** La revue sécurité interne ne remplace pas l'avis d'un sapeur-pompier ou préventionniste du SDIS, ni celui de GRDF (dont la page de consignes n'a pas pu être lue depuis l'environnement cloud). Cet avis doit-il être obtenu, et sous quelle forme, avant tout test avec du public ?

---

## Documents de référence

| Document | Lien |
| --- | --- |
| AI Act, article 50 | [Commission européenne, FAQ](https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act) |
| CNIL, enregistrement des appels | [cnil.fr](https://www.cnil.fr/fr/lecoute-et-lenregistrement-des-appels-sur-le-lieu-de-travail) |
| GRDF, numéro Urgence Sécurité Gaz | [grdf.fr](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz), [brochure de prévention GRDF](https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf) |
| Numéros d'urgence 15, 17, 18, 112, 114 | [service-public.gouv.fr, fiche F33954](https://www.service-public.gouv.fr/particuliers/vosdroits/F33954) |
| Monoxyde de carbone, conduite à tenir | [Santé publique France](https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies) |
| Accident électrique, installation dangereuse | [INRS](https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html), [Santé.fr, inondations](https://sante.fr/inondations-quels-sont-les-bons-reflexes), [Carnet de santé habitat, fiche 12](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_12_-_Pages_de_carnet_de_sante_2015_web.pdf), [guide de remise en état après inondation](https://www.nouvelle-aquitaine.developpement-durable.gouv.fr/IMG/pdf/guide_de_remise_en_etat.pdf) ; [Enedis](https://www.enedis.fr/aide-contact/depannage-et-urgences) (réseau public, analogie seulement) |
| Incendie domestique, conduite à tenir | [FNSPF, « Incendie domestique »](https://www.pompiers.fr/sites/default/files/publications/file/sqv_incendiedom.pdf), [ministère du Logement (DGALN), dépliant « Détecteur de fumée »](https://www.centre-val-de-loire.developpement-durable.gouv.fr/IMG/pdf/DGALN_Depliant_detecteur_de_fumee_mars_2013_cle08fae1.pdf), [dépliant interministériel « Incendie »](https://www.indre-et-loire.gouv.fr/contenu/telechargement/2269/10860/file/incendie.pdf), [Ville de Paris](https://www.paris.fr/pages/prevention-des-incendies-2530) |
| Fuite de gaz, conduite à tenir (toute énergie gaz) | [Carnet de santé habitat, fiche 13 « Installation intérieure gaz »](https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_13_-_Pages_de_carnet_de_sante_2015_web.pdf) |
| Revue sécurité indépendante des scripts (2026-12-04) | [docs/rapports/P0-02-revue-securite-urgences.md](../rapports/P0-02-revue-securite-urgences.md) |
| Loi n° 2025-594 (démarchage téléphonique) | [actu-juridique.fr](https://www.actu-juridique.fr/affaires/droit-economique/reforme-du-demarchage-telephonique-mise-en-pratique-depuis-le-11-aout-2026/) |
| Directive 2024/2853 (produits défectueux) | [EUR-Lex, ELI](https://eur-lex.europa.eu/eli/dir/2024/2853/oj/fra) (directive (UE) 2024/2853 du 23 octobre 2024) |
| Étude avant développement | [docs/etude/etude-avant-developpement.md](../etude/etude-avant-developpement.md) |

---

## Livrables attendus du juriste

1. **Validation ou correction** de la phrase d'accueil (variantes courte et longue).
2. **Validation ou correction** des cinq scripts d'urgence, de la variante « électrisation après gaz » et de la table d'enchaînement.
3. **Réponses aux 21 questions** ci-dessus.
4. **Modèle de CGV** adapté au service, incluant les clauses identifiées dans l'étude.
5. **Modèle de contrat de sous-traitance RGPD** (art. 28).
