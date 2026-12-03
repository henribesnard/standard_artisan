# Urgences — spécification fonctionnelle V1

Ce document spécifie la détection d'urgence et le script fixe mot pour mot. La détection est **entièrement déterministe** : elle repose sur une liste de mots-clés et d'expressions, sans intervention du modèle de langage.

**Invariant produit :** le modèle de langage ne décide jamais seul d'une urgence (CLAUDE.md, invariant 2).

## Principe de fonctionnement

1. Le module de détection d'urgence surveille **en continu** la transcription pendant toute la durée de l'appel (étape 3 du [parcours d'appel](parcours-appel.md)).
2. Il compare chaque segment de transcription à la liste de mots-clés et d'expressions définie dans [urgences.yaml](urgences.yaml).
3. La comparaison est insensible à la casse et tolère les variantes d'accentuation.
4. Si un mot-clé ou une expression est détecté, le script d'urgence est déclenché **immédiatement**, interrompant le parcours normal.

## Catégories d'urgence

### 1. Urgence gaz

**Situations couvertes :** fuite de gaz, odeur de gaz, suspicion de monoxyde de carbone (CO).

**Numéro d'urgence :** Urgence Sécurité Gaz GRDF — **0 800 47 33 33** (gratuit, 24h/24).
*Source : [grdf.fr/particuliers/urgence-depannage-fuite-gaz](https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz), vérifié le 2026-12-03.*

### 2. Urgence incendie / fumée

**Situations couvertes :** fumée, odeur de brûlé, flammes, début d'incendie.

**Numéro d'urgence :** Sapeurs-pompiers — **18**, ou numéro d'urgence européen — **112**.
*Source : [matmut.fr/mutuelle/conseils/numeros-urgence](https://www.matmut.fr/mutuelle/conseils/numeros-urgence), vérifié le 2026-12-03.*

### 3. Urgence électrique

**Situations couvertes :** étincelles, eau dans le tableau électrique, odeur de brûlé au tableau, fils dénudés sous tension.

**Numéros d'urgence :** Sapeurs-pompiers — **18**, ou numéro d'urgence européen — **112**.

---

## Script d'urgence — mot pour mot

> *Ce script est à valider par un juriste (H-08) avant tout test avec du public.*

Le script ci-dessous est prononcé par l'agent vocal **mot pour mot**, sans variation. L'agent n'attend pas la fin du parcours de qualification : il interrompt immédiatement ce qu'il est en train de dire.

### Script gaz / CO

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez du logement tout de suite. Ne touchez aucun interrupteur électrique, n'allumez rien, n'éteignez rien.**
>
> **Deuxièmement : une fois dehors, appelez le numéro Urgence Sécurité Gaz de GRDF : zéro huit cents, quarante-sept, trente-trois, trente-trois. Je répète : zéro huit cents, quarante-sept, trente-trois, trente-trois. L'appel est gratuit, vingt-quatre heures sur vingt-quatre.**
>
> **Si vous ne pouvez pas appeler ce numéro, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement avant l'arrivée des secours.**
>
> **Est-ce que vous pouvez sortir du logement maintenant ? »**

### Script incendie / fumée

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : sortez du logement tout de suite. Fermez les portes derrière vous sans les verrouiller.**
>
> **Deuxièmement : une fois dehors, appelez les pompiers au dix-huit, ou le numéro d'urgence européen au cent douze.**
>
> **Je préviens l'artisan de votre appel. Ne retournez pas dans le logement.**
>
> **Est-ce que vous pouvez sortir du logement maintenant ? »**

### Script électrique

> **« ATTENTION. J'ai détecté une situation qui peut être dangereuse. Voici ce que vous devez faire immédiatement :**
>
> **Premièrement : ne touchez à rien. Éloignez-vous du tableau électrique et de tout fil ou appareil endommagé.**
>
> **Deuxièmement : si vous pouvez le faire en toute sécurité, coupez le disjoncteur général.**
>
> **Troisièmement : s'il y a de l'eau près du tableau électrique ou des fils, sortez du logement et appelez les pompiers au dix-huit, ou le cent douze.**
>
> **Je préviens l'artisan de votre appel.**
>
> **Est-ce que vous êtes en sécurité ? »**

---

## Après le script

1. **Alerte à l'artisan** : un SMS et une notification sont envoyés immédiatement à l'artisan avec les informations suivantes :
   - « URGENCE — [catégorie] détectée lors d'un appel »
   - Numéro de l'appelant (si disponible)
   - Horodatage
   - Transcription du segment déclencheur

2. **Journalisation** : l'événement est enregistré avec :
   - Identifiant de l'appel
   - Horodatage de la détection
   - Mot-clé ou expression déclencheur
   - Catégorie d'urgence
   - Transcription complète du segment
   - Confirmation que le script a été prononcé en entier

3. **Suite de l'appel** : si l'appelant reste en ligne après le script, l'agent peut répondre à ses questions avec des reformulations du script (jamais de conseil supplémentaire). L'agent ne reprend **pas** le parcours de qualification normal.

---

## Mots-clés et expressions

La liste complète, avec les variantes orales et les fautes de transcription probables, est dans le fichier [urgences.yaml](urgences.yaml) (format machine pour les tests automatiques).

### Résumé par catégorie

**Gaz / CO :**
- gaz, fuite de gaz, odeur de gaz, ça sent le gaz, ça pue le gaz
- monoxyde, monoxyde de carbone, CO, intoxication au CO, détecteur de CO
- gazinière qui fuit, robinet de gaz, compteur de gaz, tuyau de gaz

**Incendie / fumée :**
- fumée, feu, flamme, brûle, ça brûle, odeur de brûlé, incendie, début de feu
- détecteur de fumée qui sonne

**Électrique :**
- étincelles, arc électrique, ça fait des étincelles, eau dans le tableau
- tableau électrique qui a pris l'eau, odeur de brûlé au tableau
- fil qui a fondu, câble qui chauffe, prise qui a fondu, prise qui brûle

---

## Variantes orales et fautes de transcription

La transcription téléphonique à 8 kHz produit des erreurs prévisibles. Le fichier [urgences.yaml](urgences.yaml) inclut ces variantes :

- « CO » peut être transcrit « c'est au », « sait au », « c o », « c'eau »
- « gaz » peut être transcrit « ga », « gaze »
- « étincelles » peut être transcrit « des tincelles », « des étincelles », « étaincelles »
- « monoxyde » peut être transcrit « mono xyde », « monoxide », « mono oxyde »
- Expressions orales familières : « ça sent le gaz », « ça pue le gaz », « y'a du gaz », « j'ai l'impression que ça sent le gaz »
- Descriptions indirectes : « j'ai mal à la tête et ma chaudière fait un bruit bizarre » (combinaison symptôme + appareil à gaz)

L'annexe YAML recense au moins 30 expressions avec leurs variantes.
