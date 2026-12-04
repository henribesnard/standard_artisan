## Deuxième revue sécurité indépendante — scripts et règles d'urgence de P0-02

**Verdict global : NON CONFORME** (0 défaut bloquant, 5 majeurs, 7 mineurs)

Commit relu : `2196cb2` (branche `session/P0-02-specifications`, PR #7, après CORR-3) · Date : 2026-12-04 · Environnement : ☁️

Relecteur indépendant, spécialisé en prévention des risques domestiques (gaz, monoxyde de carbone, incendie, électricité). Il n'a écrit ni les scripts, ni la première revue, ni les corrections. Fichiers relus : `docs/specs/urgences.md`, `docs/specs/urgences.yaml`, `docs/specs/dossier-juriste.md`, `docs/rapports/P0-02-revue-securite-urgences.md` (revue 1), section « Corrections de la revue sécurité » de `docs/rapports/P0-02.md`.

Cette revue juge la sécurité des consignes et la couverture de la détection. Elle ne remplace ni la validation juridique (H-08) ni l'avis d'un professionnel de la sécurité (SDIS, GRDF).

### En bref

- **Les deux défauts bloquants de la revue 1 sont levés.** Le script incendie distingue maintenant « sortir » et « rester enfermé », et fait appeler le 18 tout de suite à l'appelant bloqué. La détection par proximité ramène les faux négatifs de 72 % à 21 % sur un jeu de formulations écrit sans connaître le lexique. Les 4 majeurs et 6 mineurs sont corrigés, à deux restes près (M4 gaz, m2 variante).
- **Il reste 16 faux négatifs sur 76 formulations d'urgence (21 %)**, dont des tournures très courantes : « **ça sentait le gaz** quand je suis rentrée » (l'imparfait n'est pas couvert), « ça puait le gaz », « **au secours, ça brûle** », « le radiateur électrique est **sous l'eau** », « une rallonge est tombée dans l'eau ». Ce sont des trous de lexique faciles à combler, mais l'objectif « aucun faux négatif » n'est pas tenu (R2-M1 à R2-M3).
- **Script incendie** : la branche « sortez… si l'escalier est sans fumée » contredit les sapeurs-pompiers et la Ville de Paris pour un feu **ailleurs dans l'immeuble** (« restez chez vous ») : elle fait sortir l'appelant au moment où la fumée peut envahir l'escalier (R2-M4).
- **Enchaînement** : après un script incendie (même tour ou tour suivant), le script électrisation complet est prononcé et finit par « **Restez près de la personne** » et « coupez au disjoncteur ». Dans un logement en feu ou enfumé, cela retient l'appelant à l'intérieur. C'est le même arbitrage que la variante « électrisation après gaz », mais il n'a pas été fait pour l'incendie (R2-M5).
- L'arbitrage « électrisation après gaz » (sortir plutôt que rester avec la victime) est **justifié** : la règle de base du secourisme est de se protéger avant de secourir, et GRDF demande de s'éloigner. Il reste à faire valider par un SDIS.

### Sources officielles consultées par le relecteur

Toutes consultées le **2026-12-04** depuis l'environnement cloud, par le relecteur lui-même.

| Id | Source | URL | Date de la page | Ce qu'elle dit (extrait) |
| --- | --- | --- | --- | --- |
| S1 | Service-public.gouv.fr, fiche F33954 | https://www.service-public.gouv.fr/particuliers/vosdroits/F33954 | « Vérifié le 03 décembre 2026 » | 15 Samu ; 17 police ; 18 pompiers « situation de péril ou accident », dont « une explosion ou dégagement de gaz ou de vapeurs toxiques » ; 112 ; 114 « pour les personnes sourdes, sourdaveugles, malentendantes et aphasiques » (application, internet, SMS) |
| S2 | Santé publique France, communiqué | https://www.santepubliquefrance.fr/presse/intoxications-par-le-monoxyde-de-carbone-adopter-les-bons-gestes-peut-sauver-des-vies | 23/11/2026 | « Aérez immédiatement la pièce en ouvrant portes et fenêtres » ; « Arrêtez les appareils à combustion si cela est possible » ; « Évacuez les lieux sans attendre » ; appeler 15, 18, 112, 114. Symptômes : « maux de tête, une grande fatigue, des nausées, des vomissements ou des vertiges », surtout s'ils touchent plusieurs personnes |
| S3 | FNSPF, fiche « Incendie domestique » | https://www.pompiers.fr/sites/default/files/publications/file/sqv_incendiedom.pdf | 09/2017 | Feu chez vous : fermer la porte de la pièce en feu et du logement, sortir par l'issue la plus proche. **Feu ailleurs (autre pièce, autre logement ou parties communes) : « Restez chez vous »**, fermer, mouiller, calfeutrer la porte, se signaler à la fenêtre ; « Là où il y a de la fumée, il ne faut pas aller ! » ; 18 ou 112 |
| S4 | Ministère du Logement (DGALN), dépliant « Détecteur de fumée » | https://www.centre-val-de-loire.developpement-durable.gouv.fr/IMG/pdf/DGALN_Depliant_detecteur_de_fumee_mars_2013_cle08fae1.pdf | 03/2013 | Feu chez vous : évacuer, fermer les portes. Feu au-dessus : sortir. **Feu en dessous ou sur le palier : « restez chez vous »**, porte fermée et mouillée, à la fenêtre. Pièce enfumée : mouchoir devant le nez, se baisser. Jamais l'ascenseur. 18 ou 112 |
| S5 | Ville de Paris, « Prévention des incendies » | https://www.paris.fr/pages/prevention-des-incendies-2530 | 30/05/2022 | Feu chez soi : faire sortir tout le monde, fermer la porte de la pièce en feu puis la porte d'entrée, jamais l'ascenseur, 18 ou 112. **Feu hors du logement : « Rester dans son appartement »**, se baisser, calfeutrer, se manifester à la fenêtre |
| S6 | GRDF, brochure de prévention particuliers | https://cegibat.grdf.fr/sites/default/files/assets/brochure-prevention-grdf-particuliers.pdf | non datée | « Éloignez-vous le plus rapidement possible du lieu de l'incident. » « Téléphonez à distance pour éviter toute étincelle. » Urgence Sécurité Gaz 0 800 47 33 33 ; alerter pompiers ou Samu si nécessaire |
| S7 | Carnet de santé habitat, fiche 13 « Installation intérieure gaz » (DREAL Bretagne) | https://www.bretagne.developpement-durable.gouv.fr/IMG/pdf/Fiche_13_-_Pages_de_carnet_de_sante_2015_web.pdf | 2015 | « fermez le robinet de gaz ; ouvrez les fenêtres pour aérer ; ne provoquez ni flammes ni étincelles ; sortez et appelez un numéro d'urgence (18 ou 112) » |
| S8 | INRS, « Accidents d'origine électrique » | https://www.inrs.fr/risques/electriques/accidents-origine-electrique.html | mise à jour 20/05/2022 | Électrisation : mettre hors tension « sans toucher le corps de la victime » ; alerter (15, 18 ou 112) ; « rester avec la victime tant que les secours ne sont pas arrivés ». Feu électrique : alerte, mise hors tension, fermer portes et fenêtres ; l'eau de ruissellement peut être conductrice |
| S9 | Santé.fr, « Inondations : quels sont les bons réflexes ? » | https://sante.fr/inondations-quels-sont-les-bons-reflexes | 23/07/2025 (modifiée 06/07/2026) | « couper les réseaux d'électricité, de gaz et chauffage, sans se mettre en danger » |

**Non accessible** : `https://www.grdf.fr/particuliers/urgence-depannage-fuite-gaz` (erreur client depuis l'environnement cloud, comme pour la revue 1 et CORR-3). Une recherche de consignes gaz sur des domaines `gouv.fr` ne renvoie que S7 ; les autres résultats sont des fournisseurs (Engie, EDF, TotalEnergies), non officiels. **Aucune source officielle récente et datée ne décrit la conduite à tenir face à une odeur de gaz à domicile** : les consignes gaz reposent sur une brochure GRDF non datée et une fiche de 2015.

### Suivi des défauts de la revue 1

| Défaut (revue 1) | Gravité | État | Preuve |
| --- | --- | --- | --- |
| B1 — incendie : « sortez » sans condition, 18 seulement dehors | BLOQUANT | **Corrigé**, avec un reste (R2-M4) | `urgences.md:112` (branche sortir), `:114` (branche rester, « appelez tout de suite le dix-huit »), `:116` (se baisser), `:122` (« Raccrochez maintenant et appelez le dix-huit ») ; `urgences.yaml:957-962` ; `dossier-juriste.md:65-75`. La branche « ou si l'escalier est sans fumée : sortez » diverge de S3 et S5 pour un feu ailleurs dans l'immeuble (R2-M4) |
| B2 — faux négatifs massifs (21/29) | BLOQUANT | **Corrigé dans son principe**, faux négatifs résiduels (R2-M1 à R2-M3) | Règles de proximité (`urgences.yaml:57-66`, `gaz_10` l. 393, `feu_12-14`, `elec_09-10`, `electrisation_04-05`), familles de mots par préfixe ; les 29 phrases de la revue 1 sont des cas positifs (l. 1039-1068). Mesure indépendante : 16 faux négatifs sur 76 (21 %) contre 72 % en revue 1 |
| M1 — gaz : 18 conditionnel, bouteille et citerne, « n'éteignez rien » | MAJEUR | **Corrigé** | `urgences.md:74` (18 ou 112 pour tous, une fois dehors), `:76` (GRDF « pour le gaz de ville »), `:70` (« Ne touchez à aucun interrupteur ni appareil électrique : n'allumez pas et n'éteignez pas la lumière ») ; `urgences.yaml:933-939` |
| M2 — urgences successives seulement journalisées | MAJEUR | **Corrigé**, avec un reste (R2-M5) | Priorité électrisation avant CO (`urgences.yaml:87`, `urgences.md:18`) ; table d'enchaînement (`urgences.md:23-29`, `urgences.yaml:116-145`) ; variante `electrisation_apres_gaz` (`urgences.md:164-176`, `urgences.yaml:990-997`) ; 7 `successions` (l. 1132-1149). Le cas incendie puis électrisation fait toujours dire « restez près de la personne » (R2-M5) |
| M3 — électrique : question finale qui garde en ligne | MAJEUR | **Corrigé** | `urgences.md:142` (« Raccrochez maintenant. S'il y a de l'eau ou de la fumée, sortez. ») ; `urgences.yaml:974` |
| M4 — traçabilité des consignes | MAJEUR | **Corrigé pour l'incendie et l'électricité ; reste une réserve pour le gaz** | Incendie : `urgences.md:48` (S3, S4, S5, dépliant interministériel), vérifiés par le relecteur. Électrique : `urgences.md:49` (INRS, Santé.fr, fiche 12, guide de remise en état ; Enedis en analogie). Gaz : `urgences.md:46` ne s'appuie toujours que sur S6 (non datée) et S7 (2015) ; grdf.fr toujours illisible (réserve R2-m7) |
| m1 — gaz : robinet et aération omis | MINEUR | **Corrigé** | `urgences.md:72` (« en sortant, seulement si c'est sur votre passage ») ; `dossier-juriste.md:152` |
| m2 — 114 seulement dans le script CO | MINEUR | **Corrigé, sauf la variante** | `urgences.md:78,100,118,138,158`. Absent de la variante « électrisation après gaz » (`urgences.md:168-174`, `urgences.yaml:994-997`) : R2-m3 |
| m3 — 3ᵉ consigne électrique trop conditionnelle | MINEUR | **Corrigé** | `urgences.md:134` |
| m4 — écarts YAML / texte prononcé | MINEUR | **Corrigé** | `urgences.yaml:930-997` reprend toutes les phrases de `urgences.md:66-174`, nombres en chiffres (comparaison phrase à phrase par le relecteur) |
| m5 — faux positifs de chauffagiste | MINEUR | **Corrigé** | Exclusions `urgences.yaml` (`feu_03`, `feu_01`, `feu_13`, `electrisation_02`) ; cas négatifs l. 1117-1120 ; reproduits par le détecteur du relecteur |
| m6 — incendie absent de la question 8 | MINEUR | **Corrigé** | `dossier-juriste.md:154` ; questions 16 à 19 ajoutées (`dossier-juriste.md:179-187`) |

### Verdict par script

Durée orale estimée à 150 mots par minute, phrase d'ouverture comprise.

| Script | Consignes (résumé, dans l'ordre) | Source officielle (URL, date) | Verdict |
| --- | --- | --- | --- |
| **Gaz** (`urgences.md:66-84`, 144 mots, ≈ 58 s) | 1. Sortir tout de suite avec tout le monde ; aucun interrupteur ni appareil électrique ; aucune flamme. 2. En sortant, si c'est sur le passage : fermer le robinet ou le bouton, ouvrir une fenêtre. 3. Dehors, loin : 18 ou 112. 4. Gaz de ville : GRDF (répété). 5. 114. 6. Ne pas revenir. 7. « Raccrochez maintenant et sortez. » | S6 (non datée), S7 (2015), S1 (03/12/2026) | **Conforme avec réserves.** La première consigne n'expose pas l'appelant (S6 : s'éloigner). L'écart d'ordre avec S7 (robinet et aération avant la sortie) est assumé, conditionné « sur votre passage » et soumis au juriste. Numéros exacts (S1). Réserves : sources minces (R2-m7) ; l'appelant reste au téléphone dans le logement pendant près d'une minute alors que GRDF dit de téléphoner à distance (R2-m6) |
| **CO** (`urgences.md:86-106`, 110 mots, ≈ 44 s) | 1. Ouvrir portes et fenêtres. 2. Si possible, arrêter les appareils à combustion. 3. Sortir avec tout le monde. 4. Dehors : 15, 18 ou 112. 5. 114. 6. Ne pas revenir. 7. « Raccrochez maintenant et sortez. » | S2 (23/11/2026), S1 | **Conforme.** Ordre identique à S2, numéros exacts |
| **Incendie / fumée** (`urgences.md:108-124`, 157 mots, ≈ 63 s) | Branche 1 : feu ou fumée chez vous, **ou escalier sans fumée** : sortir, fermer la porte de la pièce et la porte d'entrée, pas d'ascenseur, 18 ou 112 dehors. Branche 2 : fumée dans l'escalier ou sur le palier : ne pas sortir, porte fermée, mouillée, linges en bas, fenêtre, 18 ou 112 tout de suite. Se baisser sous la fumée. 114. « Raccrochez maintenant et appelez le dix-huit. » | S3 (09/2017), S4 (03/2013), S5 (30/05/2022), S1 | **Non conforme (R2-M4).** Le cas mortel de la revue 1 (escalier enfumé) est traité. Mais « ou si l'escalier est sans fumée : sortez » fait sortir l'appelant quand le feu est **ailleurs dans l'immeuble**, alors que S3 (« feu ailleurs… restez chez vous »), S4 (« feu en dessous ou sur le palier : restez chez vous ») et S5 (« feu hors du logement : rester dans son appartement ») disent l'inverse. Seul le feu **au-dessus** justifie une sortie (S4). Les deux branches se chevauchent aussi quand la fumée de l'escalier entre dans le logement (« la fumée est chez vous » et « la fumée est dans l'escalier ») |
| **Électrique** (`urgences.md:126-144`, 160 mots, ≈ 64 s) | 1. Ne toucher à rien, ne pas approcher. 2. Eau, fumée, flammes ou brûlé : sortir, 18 ou 112 dehors. 3. Ni eau ni fumée, disjoncteur loin du danger : le couper, mains sèches ; dans le doute, non. 4. Personne touchée : ne pas la toucher, 15/18/112. 5. 114. 6. Ne pas remettre le courant. 7. « Raccrochez maintenant. S'il y a de l'eau ou de la fumée, sortez. » | S8 (20/05/2022), S9 (2025), S1 | **Conforme avec réserves.** Ordre sûr : rien n'est manipulé avant d'avoir écarté l'eau et la fumée (S8 : eau conductrice ; S9 : « sans se mettre en danger »). Script le plus long : à raccourcir si possible avec le SDIS |
| **Électrisation** (`urgences.md:146-162`, 103 mots, ≈ 41 s) | 1. Ne pas toucher la personne tant qu'elle peut être en contact. 2. Si sans danger, sans la toucher, sans eau : couper au disjoncteur. 3. 15, 18 ou 112. 4. Rester près de la personne. 5. 114. 6. « Raccrochez maintenant et appelez le quinze. » | S8 (20/05/2022), S1 | **Conforme seul ; non conforme après un script incendie (R2-M5).** Ordre de S8 (mise hors tension sans toucher, alerte, rester avec la victime) |
| **Variante électrisation après gaz** (`urgences.md:164-176`, 69 mots, ≈ 28 s) | Ne pas toucher la personne ; ni disjoncteur ni interrupteur à cause du gaz ; sortir, 18 ou 112 de dehors en signalant gaz et électrisation ; « Raccrochez maintenant et sortez. » | S8, S6, S7, S1 | **Conforme avec réserves.** L'arbitrage « sortir plutôt que rester avec la victime » est fondé : S8 met « sans toucher le corps de la victime afin d'éviter le sur-accident » en tête, S6 demande de s'éloigner, et le premier geste du secourisme est de se protéger. Rester près d'une victime dans une atmosphère explosive, sans pouvoir couper le courant, expose l'appelant sans aider la victime. Réserves : 114 absent (R2-m3), validation SDIS (déjà question 16 du dossier juriste) |

### Table de priorité et d'enchaînement

- **Priorité gaz > incendie > électrisation > CO > électrique** (`urgences.yaml:86-99`) : pertinente. Gaz d'abord (aucune étincelle avant tout geste) ; incendie ensuite (décide de sortir ou rester) ; électrisation avant CO (ne pas toucher la victime avant de « sortir avec toutes les personnes »).
- **Couvertures** : gaz couvre CO et électrique (les deux font manipuler) : juste. Incendie couvre CO (ouvrir les fenêtres contre fermer les portes) et électrique : juste. Électrisation couvre électrique : juste.
- **Incendie puis électrisation** (`urgences.md:26`, `urgences.yaml:125`) : « prononcer » le script complet est le défaut R2-M5.
- **Gaz puis incendie avec fumée dans l'escalier** (`urgences.md:25`) : l'appelant entend « sortez du logement tout de suite » (gaz) puis « si la fumée est dans l'escalier : ne sortez pas » (incendie). Le second script tranche correctement (la fumée tue plus sûrement qu'une odeur de gaz), mais la contradiction est à faire arbitrer par le SDIS (R2-m5).
- **CO puis électrisation** : le script électrisation dit « restez près de la personne » dans un logement où l'on vient de détecter du CO. Le risque est plus faible que pour l'incendie (le CO a déjà fait aérer), mais même remarque (R2-M5).

### Tests de formulation (détecteur jetable, hors dépôt)

**Méthode.** Le relecteur a écrit **101 formulations** (76 urgences, 25 phrases ordinaires de clients d'artisans) **avant de lire les cas de test du YAML**, puis a implémenté un détecteur jetable (Python, hors dépôt) qui applique la règle écrite de `urgences.yaml` : normalisation NFD, mots entiers contigus, préfixes `*`, exclusions par inclusion d'occurrence, proximité (mots strictement entre les deux occurrences, ordre libre, occurrences distinctes), combinaisons par tour ou sur l'appel, priorité et table d'enchaînement. **Contrôle préalable : il reproduit 83/83 positifs, 35/35 négatifs et 7/7 successions du YAML.** Chaque formulation est un tour de parole isolé.

**Résultats.**

| | Total | Bonne catégorie | Autre catégorie (détectée) | Rien (faux négatif) |
| --- | --- | --- | --- | --- |
| Urgences | 76 | 57 (75 %) | 3 (4 %) | **16 (21 %)** |

| | Total | Rien (correct) | Faux positif |
| --- | --- | --- | --- |
| Phrases ordinaires | 25 | 23 | 2 (dont 1 toléré : détecteur de CO qui bipe « à cause de la pile ») |

Les 3 « autre catégorie » restent sûres : « ma prise fume » et « ça brûle derrière la prise » donnent le script électrique, dont la deuxième consigne fait sortir et appeler le 18 en cas de fumée ou de flammes ; « le tableau fait des étincelles et il y a une odeur de brûlé » donne le script incendie, qui couvre l'électrique.

**Appels en plusieurs tours** (8 scénarios) : 7 conformes à la table, **1 faux négatif** : « Ben ça sent bizarre dans la cuisine » puis « Je crois que c'est le gaz » (la proximité ne vaut que dans un même tour).

**Faux négatifs par cause** :

| Cause | Formulations ratées | Règle en cause |
| --- | --- | --- |
| Imparfait et autres formes verbales absentes | « ça sentait vraiment fort le gaz » ; « ça sentait le gaz quand je suis rentrée » ; « ça puait le gaz dans l'entrée » | `gaz_10` (`urgences.yaml:400`) : `sent, sens, sentent, sentir, senti, pue…` sans `sentait`, `puait`, `empestait` ; `gaz_03` (l. 305) |
| Phrase longue ou deux tours | « je sens une odeur dans la cuisine je pense que c'est le gaz » (9 mots entre « odeur » et « gaz ») ; « ça sent bizarre » / « je crois que c'est le gaz » | `gaz_10` distance 5, fenêtre tour seulement |
| « Ça brûle » seul, « flambe » + objet | « ça brûle » ; « au secours ça brûle » ; « la hotte flambe » | `feu_06` (l. 583-590) n'admet que « ça brûle chez moi », « ça brûle dans » ; `feu_14` (l. 704-705) exige un lieu |
| Eau + appareil ou fil électrique | « une rallonge est tombée dans l'eau » ; « le radiateur électrique est sous l'eau » ; « un fil électrique dénudé est tombé dans l'eau de la cuisine » ; « il y a de l'eau partout et ça coule dans les prises » (6 mots) | `elec_10` (l. 843-844) : second groupe sans `fil, câble, rallonge, radiateur, appareil électrique, machine` ; distance 5 |
| Pluriels, orthographes de transcription | « ça fait des arcs électriques » ; « le détecteur de CO bippe » ; « une fuite de gaze » | `elec_02` / `elec_09` (`arc` sans `arcs`) ; `co_03` (`bipe` sans `bippe`) ; `gaz_01` (`gaze` reconnu comme transcription de « gaz » mais pas dans « fuite de gaze ») |
| Symptôme CO non prévu | « je n'arrive pas à le réveiller, le poêle à bois tourne » | `co_04` (l. 464) : `ne se réveille pas`, `réveille pas`, mais pas `réveiller` |
| Signe électrique non prévu | « la prise est toute noire et ça sent le chaud » | `elec_07` (« prise est noire » sans « toute ») ; « sent le chaud » absent |

**Faux positif non toléré** : « j'ai mal à la tête avec tous ces devis » → CO (`co_06`, « tous » à 6 mots de « mal à la tête »). Coût faible (interruption d'appel), à assumer ou à exclure (« tous ces », « tous les »).

<details>
<summary>Détail des 101 formulations</summary>

| # | Formulation (tour isolé) | Attendu | Obtenu (règle) | Résultat |
| --- | --- | --- | --- | --- |
| 1 | Bonjour, ça sent le gaz dans ma cuisine depuis ce matin | gaz | gaz — gaz (`gaz_03`) | OK |
| 2 | j'ai une odeur de gaz dans l'appartement, qu'est-ce que je fais | gaz | gaz — gaz (`gaz_02`) | OK |
| 3 | ça pue le gaz chez moi | gaz | gaz — gaz (`gaz_03`) | OK |
| 4 | il y a une grosse odeur de gaz dans la cage d'escalier | gaz | gaz — gaz (`gaz_02`) | OK |
| 5 | je crois qu'il y a une fuite de gaz au niveau de la gazinière | gaz | gaz — gaz (`gaz_01`) | OK |
| 6 | ça sent l'oeuf pourri près de la chaudière | gaz | gaz — gaz (`gaz_11`) | OK |
| 7 | on sent le gaz dans le garage, ça vient du compteur | gaz | gaz — gaz (`gaz_03`) | OK |
| 8 | euh oui bonjour alors voilà je rentre du travail et en ouvrant la porte ça sentait vraiment fort le gaz, j'ai pas allumé la lumière | gaz | rien — rien | **Faux négatif** |
| 9 | j'entends un sifflement au niveau du tuyau de gaz et ça sent | gaz | gaz — gaz (`gaz_10`) | OK |
| 10 | sa sent le gaz | gaz | gaz — gaz (`gaz_03`) | OK |
| 11 | une fuite de gaze dans la cuisine | gaz | rien — rien | **Faux négatif** |
| 12 | ma bouteille de gaz fuit | gaz | gaz — gaz (`gaz_10`) | OK |
| 13 | le détecteur de monoxyde sonne | co | co — co (`co_03`) | OK |
| 14 | mon détecteur de CO s'est déclenché | co | co — co (`co_03`) | OK |
| 15 | toute la famille a mal à la tête et des nausées depuis qu'on a rallumé la chaudière | co | co — co (`co_04`) | OK |
| 16 | j'ai des maux de tête et envie de vomir quand le chauffage d'appoint tourne | co | co — co (`co_04`) | OK |
| 17 | l'alarme de monoxyde de carbone bipe sans arrêt | co | co — co (`co_01`) | OK |
| 18 | le détecteur de monoxide sonne | co | co — co (`co_03`) | OK |
| 19 | ma femme a fait un malaise à côté de la chaudière, elle a mal à la tête | co | co — co (`co_04`) | OK |
| 20 | on a tous la tête qui tourne et la chaudière fait une flamme jaune | co | co — co (`co_04`) | OK |
| 21 | il y a le feu dans la cuisine | incendie_fumee | incendie_fumee — incendie_fumee (`feu_03`) | OK |
| 22 | y a de la fumée qui sort du tableau électrique | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`), electrique (`elec_09`) | OK |
| 23 | ça brûle derrière la prise | incendie_fumee | electrique — electrique (`elec_09`) | Autre catégorie |
| 24 | le compteur électrique a pris feu | incendie_fumee | incendie_fumee — incendie_fumee (`feu_04`) | OK |
| 25 | il y a des flammes qui sortent de la chaudière | incendie_fumee | incendie_fumee — incendie_fumee (`feu_05`) | OK |
| 26 | ça sent le brûlé et il y a de la fumée partout | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`) | OK |
| 27 | le détecteur de fumée sonne et ça fume dans le grenier | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`) | OK |
| 28 | ma prise fume | incendie_fumee | electrique — electrique (`elec_09`) | Autre catégorie |
| 29 | mon fils a pris une décharge électrique et il bouge plus | electrisation | electrisation — electrisation (`electrisation_02`) | OK |
| 30 | mon mari s'est électrocuté en changeant une ampoule | electrisation | electrisation — electrisation (`electrisation_01`) | OK |
| 31 | quelqu'un a pris le jus il est par terre | electrisation | electrisation — electrisation (`electrisation_02`) | OK |
| 32 | mon collègue s'est électrisé sur le tableau | electrisation | electrisation — electrisation (`electrisation_01`) | OK |
| 33 | j'ai pris une châtaigne et j'ai le bras tout engourdi | electrisation | electrisation — electrisation (`electrisation_02`) | OK |
| 34 | il y a des étincelles qui sortent de la prise | electrique | electrique — electrique (`elec_01`) | OK |
| 35 | un fil électrique dénudé est tombé dans l'eau de la cuisine | electrique | rien — rien | **Faux négatif** |
| 36 | la prise est en train de fondre ça grésille | electrique | electrique — electrique (`elec_09`) | OK |
| 37 | ça fait des arcs électriques dans le tableau | electrique | rien — rien | **Faux négatif** |
| 38 | l'eau coule sur le tableau électrique | electrique | electrique — electrique (`elec_03`) | OK |
| 39 | il y a de l'eau partout et ça coule dans les prises | electrique | rien — rien | **Faux négatif** |
| 40 | je voudrais faire installer une gazinière neuve | rien | rien — rien | OK |
| 41 | pouvez-vous me faire un devis pour remplacer ma chaudière gaz | rien | rien — rien | OK |
| 42 | c'est pour l'entretien annuel de ma chaudière | rien | rien — rien | OK |
| 43 | je voudrais faire poser un détecteur de fumée | rien | rien — rien | OK |
| 44 | mon détecteur de monoxyde bipe une fois par minute, je crois que c'est la pile | rien (ou co toléré) | co — co (`co_03`) | Faux positif toléré |
| 45 | je voudrais installer une prise électrique dans le garage | rien | rien — rien | OK |
| 46 | mon tableau électrique est vieux il faudrait le refaire aux normes | rien | rien — rien | OK |
| 47 | j'ai un robinet qui fuit dans la salle de bain | rien | rien — rien | OK |
| 48 | le disjoncteur saute quand je lance la machine à laver | rien | rien — rien | OK |
| 49 | je voudrais un devis pour une cheminée | rien | rien — rien | OK |
| 50 | ma facture de gaz est trop élevée, est-ce que vous faites des audits | rien | rien — rien | OK |
| 51 | pouvez-vous raccorder ma cuisinière au gaz de ville | rien | rien — rien | OK |
| 52 | le chauffe-eau ne chauffe plus | rien | rien — rien | OK |
| 53 | j'ai besoin d'un électricien pour des spots | rien | rien — rien | OK |
| 54 | je voudrais passer d'une chaudière fioul à une pompe à chaleur | rien | rien — rien | OK |
| 55 | ça sentait le gaz quand je suis rentrée | gaz | rien — rien | **Faux négatif** |
| 56 | ça puait le gaz dans l'entrée | gaz | rien — rien | **Faux négatif** |
| 57 | il y a comme une odeur de gaz | gaz | gaz — gaz (`gaz_02`) | OK |
| 58 | j'ai l'impression que ça sent le gaz | gaz | gaz — gaz (`gaz_03`) | OK |
| 59 | ça sent le gaz à fond | gaz | gaz — gaz (`gaz_03`) | OK |
| 60 | odeur gaz cuisine | gaz | gaz — gaz (`gaz_10`) | OK |
| 61 | il y a une fuite sur la bouteille de gaz | gaz | gaz — gaz (`gaz_10`) | OK |
| 62 | je sens une odeur dans la cuisine je pense que c'est le gaz | gaz | rien — rien | **Faux négatif** |
| 63 | ça sent gaz | gaz | gaz — gaz (`gaz_10`) | OK |
| 64 | mon mari est tombé dans les pommes à côté du chauffe-eau | co | co — co (`co_04`) | OK |
| 65 | le bébé dort et je n'arrive pas à le réveiller, le poêle à bois tourne | co | rien — rien | **Faux négatif** |
| 66 | l'alarme du détecteur de monoxyde de carbone se déclenche | co | co — co (`co_03`) | OK |
| 67 | le détecteur de CO bippe | co | rien — rien | **Faux négatif** |
| 68 | on est tous malades depuis hier, mal au cœur, on a la chaudière qui marche mal | co | co — co (`co_05`) | OK |
| 69 | ça brûle | incendie_fumee | rien — rien | **Faux négatif** |
| 70 | au secours ça brûle | incendie_fumee | rien — rien | **Faux négatif** |
| 71 | la casserole a pris feu | incendie_fumee | incendie_fumee — incendie_fumee (`feu_04`) | OK |
| 72 | le feu a démarré dans la cuisine | incendie_fumee | incendie_fumee — incendie_fumee (`feu_12`) | OK |
| 73 | ma cuisine est en feu | incendie_fumee | incendie_fumee — incendie_fumee (`feu_04`) | OK |
| 74 | il y a de la fumée chez le voisin du dessous | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`) | OK |
| 75 | l'immeuble brûle | incendie_fumee | incendie_fumee — incendie_fumee (`feu_14`) | OK |
| 76 | la hotte flambe | incendie_fumee | rien — rien | **Faux négatif** |
| 77 | la cheminée a pris feu | incendie_fumee | incendie_fumee — incendie_fumee (`feu_04`) | OK |
| 78 | il y a de la fumée qui sort de sous la porte | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`) | OK |
| 79 | ça fume de partout | incendie_fumee | incendie_fumee — incendie_fumee (`feu_01`) | OK |
| 80 | la fumée envahit l'appartement | incendie_fumee | incendie_fumee — incendie_fumee (`feu_13`) | OK |
| 81 | mon fils s'est électrocuter | electrisation | electrisation — electrisation (`electrisation_01`) | OK |
| 82 | il a pris du courant | electrisation | electrisation — electrisation (`electrisation_04`) | OK |
| 83 | elle s'est fait électrocuter | electrisation | electrisation — electrisation (`electrisation_01`) | OK |
| 84 | mon père a été électrocuté dans la salle de bain | electrisation | electrisation — electrisation (`electrisation_01`) | OK |
| 85 | il a pris une décharge et il est inconscient | electrisation | electrisation — electrisation (`electrisation_02`) | OK |
| 86 | il reste accroché au fil il bouge pas | electrisation | electrisation — electrisation (`electrisation_05`) | OK |
| 87 | le tableau électrique fait des étincelles et il y a une odeur de brûlé | electrique | incendie_fumee — incendie_fumee (`feu_07`), electrique (`elec_01`) | Autre catégorie |
| 88 | une rallonge est tombée dans l'eau | electrique | rien — rien | **Faux négatif** |
| 89 | le radiateur électrique est sous l'eau | electrique | rien — rien | **Faux négatif** |
| 90 | la prise est toute noire et ça sent le chaud | electrique | rien — rien | **Faux négatif** |
| 91 | ça crépite dans le mur derrière l'interrupteur | electrique | electrique — electrique (`elec_09`) | OK |
| 92 | je voudrais un devis pour un poêle à bois | rien | rien — rien | OK |
| 93 | ma chaudière fait des bruits bizarres | rien | rien — rien | OK |
| 94 | il faudrait changer la prise du four | rien | rien — rien | OK |
| 95 | vous faites le ramonage de cheminée | rien | rien — rien | OK |
| 96 | je n'ai plus d'eau chaude | rien | rien — rien | OK |
| 97 | j'ai mal à la tête avec tous ces devis | rien | co — co (`co_06`) | Faux positif |
| 98 | la vitre de l'insert est noire de suie | rien | rien — rien | OK |
| 99 | j'ai un dégât des eaux dans la salle de bain, le plafond est taché | rien | rien — rien | OK |
| 100 | le voyant de la chaudière clignote rouge | rien | rien — rien | OK |
| 101 | j'aimerais savoir si vous intervenez le samedi pour une fuite sous l'évier | rien | rien — rien | OK |

</details>

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| **MAJEUR** | **R2-M1 — Gaz : l'imparfait et les phrases longues ne déclenchent pas.** « Ça sentait le gaz quand je suis rentrée » est sans doute la formulation la plus fréquente d'un appel pour odeur de gaz (l'appelant raconte ce qu'il a constaté) : elle ne déclenche rien, ni « ça puait le gaz ». « Je sens une odeur dans la cuisine, je pense que c'est le gaz » non plus (distance 9), ni la même idée en deux tours | `docs/specs/urgences.yaml:400` (`gaz_10`, groupe 2), `:305-318` (`gaz_03`), `:397` (distance) | Ajouter `sentait, sentaient, sentais, senti*, puait, puaient, puant*, empestait, fuyait` (ou les préfixes `sentai*`, `puai*`, `empest*`) ; porter la distance de `gaz_10` à 8-10 ; ajouter une combinaison **sur l'appel** {odeur*, sent, sentait, pue, puait, bizarre} + {« c est le gaz », « c est du gaz », « du gaz », « le gaz »} ; verser les phrases ci-dessus en cas positifs |
| **MAJEUR** | **R2-M2 — Incendie : « ça brûle » seul et « flambe » + objet ne déclenchent pas.** « Au secours, ça brûle ! » est l'exclamation type d'un appelant face à un feu | `docs/specs/urgences.yaml:583-590` (`feu_06`), `:704-705` (`feu_14`) | Ajouter la variante « ça brûle » seule (aucun emploi courant au téléphone d'un artisan qui ne signale pas un feu ; exclusion possible « ça brûle les doigts », « brûle pas ») et « ça flambe » ; élargir le second groupe de `feu_14` aux objets (hotte, casserole, poêle, friteuse, four, chaudière, tableau, rideau, matelas) ou passer `flambe` en règle seule |
| **MAJEUR** | **R2-M3 — Électrique : eau + fil, rallonge ou appareil ne déclenche pas.** « Le radiateur électrique est sous l'eau », « une rallonge est tombée dans l'eau », « un fil dénudé dans l'eau » : risque d'électrisation de quiconque marche dans l'eau, cas fréquent lors des dégâts des eaux et inondations | `docs/specs/urgences.yaml:843-844` (`elec_10`), `:841` (distance 5) | Ajouter au second groupe `fil, fils, câble, câbles, rallonge, radiateur électrique, appareil électrique, machine à laver, sèche linge, congélateur, frigo, prolongateur` et au premier `sous l eau, dans l eau, coule, coulent` ; distance 6-8 ; cas positifs et négatifs correspondants (« le câble du lave-linge est neuf ») |
| **MAJEUR** | **R2-M4 — Script incendie : « ou si l'escalier est sans fumée : sortez » contredit les consignes officielles pour un feu ailleurs dans l'immeuble.** S3 : feu ailleurs (« autre logement ou parties communes ») → « Restez chez vous » ; S4 : feu en dessous ou sur le palier → « restez chez vous » ; S5 : feu hors du logement → « Rester dans son appartement ». Seul le feu au-dessus justifie de sortir (S4). Un escalier sans fumée au moment de l'appel peut s'enfumer pendant la descente. Les deux branches se chevauchent en outre quand la fumée de l'escalier entre dans le logement | `docs/specs/urgences.md:112,124` ; `urgences.yaml:957` ; `dossier-juriste.md:65,154` | Formuler les branches par **l'origine du feu**, comme S3 à S5 : « Si le feu est chez vous : sortez tout de suite… Si le feu est ailleurs dans l'immeuble, ou s'il y a de la fumée dans l'escalier ou sur le palier : ne sortez pas. Fermez votre porte… » Le cas « feu au-dessus, escalier libre » (S4) peut rester dans la première branche s'il est dit explicitement (« si le feu est au-dessus de chez vous et que l'escalier est sans fumée »). Faire valider la formulation par le SDIS |
| **MAJEUR** | **R2-M5 — Électrisation après incendie (ou CO) : « Restez près de la personne » et « coupez au disjoncteur » dans un logement en feu.** La table fait prononcer le script électrisation complet après l'incendie, et dans le même tour l'appelant finit sur « restez près de la personne jusqu'à l'arrivée des secours… appelez le quinze ». Le défaut M2 a été traité pour le gaz par une variante, pas pour l'incendie. Vérifié : « Il y a le feu dans la cuisine et mon mari s'est électrocuté… » → incendie puis électrisation complète | `docs/specs/urgences.md:26,27,156` ; `urgences.yaml:125,136,983` ; cas `successions` l. 1136 | Créer une variante « électrisation après incendie » : « Ne touchez pas la personne. N'approchez pas du tableau s'il y a du feu ou de la fumée. Si le feu ou la fumée vous menace, mettez-vous à l'abri selon les consignes précédentes. Appelez tout de suite le dix-huit : dites qu'il y a un feu et une personne touchée par le courant. » ; décider de la même façon pour CO puis électrisation (au minimum, conditionner « restez près de la personne » : « si l'endroit est sans danger ») ; cas `successions` correspondants |
| MINEUR | **R2-m1 — Petits trous de lexique** : « arcs » (pluriel), « bippe », « fuite de gaze », « n'arrive pas à le réveiller », « toute noire », « sent le chaud » | `urgences.yaml:727-733` (`elec_02`), `:828` (`arc`), `:455` (`co_03`), `:464` (`co_04`), `:281-293` (`gaz_01`) | Préfixes `arc*` (attention à « arcade ») ou variante « arcs », `bip*`, variantes « fuite de gaze », « odeur de gaze », « réveiller » dans `co_04` ; cas positifs |
| MINEUR | **R2-m2 — Orientation incohérente prise / incendie** : « ma prise fume » → électrique, « la prise fume et ça sent le plastique » → incendie. Les deux scripts sont sûrs ici, mais l'écart rend la recette difficile | `urgences.yaml:822-835` (`elec_09`), `:673-696` (`feu_13`) ; cas l. 1059 | Écrire la règle d'arbitrage (fumée sur un élément électrique : électrique, sauf flammes ou fumée dans une pièce) et l'appliquer dans les cas de test |
| MINEUR | **R2-m3 — 114 absent de la variante « électrisation après gaz »** (m2 de la revue 1 incomplet) | `urgences.md:168-174` ; `urgences.yaml:994-997` | Ajouter « Personne sourde ou malentendante : le cent quatorze, par SMS. » ou justifier (déjà dit par le script gaz du même appel) |
| MINEUR | **R2-m4 — Faux positif `co_06`** : « j'ai mal à la tête avec tous ces devis » | `urgences.yaml:486` | Exclusions « tous ces », « tous les » ou l'assumer par écrit |
| MINEUR | **R2-m5 — Gaz puis fumée dans l'escalier : consignes contraires** (« sortez » puis « ne sortez pas »). Le second script tranche dans le bon sens, mais l'appelant entend deux ordres opposés | `urgences.md:25` ; `urgences.yaml:119` | Soumettre au SDIS ; envisager une variante « incendie après gaz » qui dise d'emblée « si la fumée est dans l'escalier, ne sortez pas malgré le gaz : fermez la porte, ouvrez la fenêtre, appelez le dix-huit » |
| MINEUR | **R2-m6 — Durée des scripts** : gaz ≈ 58 s, incendie ≈ 63 s, électrique ≈ 64 s. Pour le gaz, l'appelant téléphone dans le logement pendant ce temps (S6 : « téléphonez à distance ») | `urgences.md:66-82,108-122,126-142` | Dire dès la première consigne « sortez maintenant, en continuant à m'écouter si vous le voulez » ou raccourcir ; à soumettre à GRDF ; le SMS récapitulatif (question 18 du dossier juriste) réduit le besoin de répéter les numéros |
| MINEUR | **R2-m7 — Sources gaz toujours minces** (reste de M4) : brochure GRDF non datée et fiche de 2015 ; grdf.fr illisible depuis le cloud pour trois passes successives. F33954 est désormais « vérifiée le 03 décembre 2026 » et non le 25/08/2026 | `urgences.md:46,52` ; `urgences.yaml:157-162,181-187` | Lire grdf.fr depuis le poste du fondateur et dater la page, ou obtenir l'avis écrit de GRDF (H-08, question 21) ; mettre à jour la date de F33954 |

### Invariant 3 et oralité

- **Ni diagnostic, ni délai, ni prix** dans les six textes (`urgences.md:66-176`) : respecté. « J'ai détecté une situation qui peut être dangereuse » n'est pas un diagnostic ; « avant l'arrivée des secours », « avant qu'un électricien ait vérifié » ne fixent aucun délai ; aucun montant. La règle « Suite de l'appel » (`urgences.md:196`) n'autorise que la répétition des scripts. La fiche FNSPF cite un délai moyen d'intervention de 13 minutes : le script ne le reprend pas, à juste titre.
- **Oralité** : consignes numérotées, phrases courtes, numéros en toutes lettres et GRDF répété. Les conditions (« seulement si c'est sur votre passage », « s'il n'y a ni eau ni fumée, et si le disjoncteur général est loin du danger ») restent compréhensibles. La longueur (R2-m6) est le seul point faible.

### Conditions pour passer à CONFORME AVEC RÉSERVES

1. Corriger R2-M1 à R2-M3 (lexique), verser les formulations ratées de ce rapport en cas positifs, et refaire mesurer la couverture par un relecteur qui ne connaît pas le lexique.
2. Réécrire la condition de sortie du script incendie par l'origine du feu (R2-M4).
3. Créer la variante « électrisation après incendie » et trancher CO puis électrisation (R2-M5).

Réserves à lever ensuite, avant tout test avec du public : validation juridique H-08 (questions 8, 16, 17, 21), avis écrit d'un SDIS sur les scripts incendie, électrisation et la table d'enchaînement, avis de GRDF sur le script gaz (R2-m6, R2-m7).

### Suites proposées (hors périmètre)

- Faire du jeu de formulations indépendant (celui-ci, puis le corpus P0-03) un test bloquant de P1-05, avec un seuil de couverture explicite, distinct des cas écrits par les auteurs des règles.
- Envisager une lemmatisation légère (formes conjuguées de « sentir », « puer », « brûler », « flamber ») dans la normalisation, plutôt que d'énumérer les formes une à une.
