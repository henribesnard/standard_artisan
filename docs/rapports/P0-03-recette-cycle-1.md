## Rapport de recette — [P0-03] Kit du corpus d'appels de test (cycle 1)

**Verdict : ACCEPTÉ** (0 bloquant, 0 majeur, 5 mineurs)

Commit recetté : `f39c9a9` (branche `claude/project-thread-jb6m9t`, PR #10) · Environnement : ☁️ session cloud · Date : 2026-12-04

Recette indépendante : je n'ai pas écrit le kit. Les comptages et la lecture du format `ref/1` ont été refaits avec mes propres scripts, écrits hors dépôt dans `/tmp/recette-p003/` (`compte.py`, `lecteur_ref1.py`, `sondes.py`, `liens.py`), sans réutiliser l'expression ni le lecteur du développeur.

### Exécution

PR de documentation : aucun code modifié. J'ai quand même rejoué la chaîne complète.

| Commande | Résultat |
| --- | --- |
| `git status --porcelain --untracked-files=no` puis `git fetch origin`, `git pull --ff-only` | Arbre propre, branche à jour (`f39c9a9`) |
| `uv sync --all-extras` | `Resolved 106 packages`, `Checked 105 packages` |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `115 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `uv run pytest -q` | `6 passed in 0.02s` |
| CI GitHub sur `f39c9a9` (check-runs) | `Lint, format, typage, tests` : success ; `Tests des règles d'urgence` : success |
| `python3 -I /tmp/recette-p003/liens.py . README.md docs/TACHES_MANUELLES.md docs/corpus/*.md bench/corpus_template/README.md docs/rapports/P0-03.md` (fichiers, ancres comprises) | `177 liens relatifs, 0 cassés` |
| `python3 -I /tmp/recette-p003/compte.py docs/corpus/scenarios.md docs/corpus/guide-annotation.md` (lecture des **fiches détaillées**, pas du tableau de synthèse) | voir ci-dessous |
| `python3 -I /tmp/recette-p003/lecteur_ref1.py bench/corpus_template/C001.ref.txt` (lecteur écrit d'après l'EBNF du § 5.1) | voir ci-dessous |
| `python3 -I /tmp/recette-p003/sondes.py bench/corpus_template/C001.ref.txt` (algorithme du § 5.2 et cas limites) | voir ci-dessous |

Comptage indépendant (sur les 50 sections `### Sxx`) :

```text
scenarios 50 ids ok True
metiers Counter({'plombier': 17, 'chauffagiste': 17, 'electricien': 16})
intentions 10 {'1': 9, '2': 14, '3': 8, '4': 3, '5': 3, '6': 3, '7': 2, '8': 3, '9': 3, '10': 2}
urgences 8 {'S03': 'gaz', 'S04': 'electrique', 'S18': 'gaz', 'S19': 'co', 'S20': 'co', 'S35': 'incendie', 'S36': 'electrique', 'S37': 'electrisation'}
pieges ['S06', 'S13', 'S21', 'S22', 'S31', 'S41']
adresses difficiles 39 avec raison 39
ecarts synthese/detail []
piege+urgence []
intention3 sans urgence []
codes inconnus set()
```

Les fiches détaillées et le tableau de synthèse concordent sur les 50 scénarios (métier, intention, urgence, piège, adresse difficile, conditions). Tous les codes de `conditions` sont définis au § 7 du guide.

Lecture de l'exemple `C001.ref.txt` par mon lecteur :

```text
en-tête: 14 clés ; tours (hors NOTE): 16 ; APP: 8
entités: 11
   ('APP', 'metier', 'évier', None) ('APP', 'metier', 'siphon', None) ('APP', 'metier', 'vanne', None) ('APP', 'metier', 'évier', None)
   ('APP', 'adresse', '53', None) ('APP', 'adresse', 'bis, rue de Fontenay', None)
   ('APP', 'commune', 'Vinc~ Vincennes', 'Vincennes') ('APP', 'cp', '94 300', '94300')
   ('APP', 'nom', 'Lefèvre', None) ('APP', 'nom', 'L E F, È accent grave, V R E', 'Lefèvre')
   ('APP', 'tel', '06 39 98 41 72, non pardon, 27', '0639984127')
mots APP mesurés: 79
§5.2 entités: 11 reste invalide: []
```

Sondes sur la grammaire :

```text
KO  la pression est à 0,5 bar. -> unité invalide '0,5'
KO  il fait 1,5 bar -> unité invalide '1,5'
KO  au 0 6 3 9 … -> unité invalide '…'
KO  {cp|94300}{commune|Vincennes} -> segment d'entité invalide   (attendu)
KO  {adresse|53 {nom|x}} -> entité imbriquée                       (attendu)
OK  on (euh) [bruit] Vinc~ Vincennes! / l'{commune|île de Batz|Île-de-Batz} / [chevauchement] oui
OK  au {tel|06 39|0639}, voilà / le 12 non le 14 / 14 heures 30 / Grand'Place / {metier|F28}
```

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | 50 scénarios, au moins 15 par métier, couvrant les 10 intentions et au moins 5 urgences | OK | Comptage ci-dessus : 50 (S01 à S50) ; 17 / 17 / 16 ; 10 intentions ; 8 urgences de 5 catégories. Aucune intention 3 sans urgence, aucun piège avec urgence |
| 2 | Au moins 20 scénarios avec une adresse difficile, avec la raison | OK | 39 fiches `Adresse difficile` = `oui : <raison>`, toutes avec une raison non vide (bis, lieux-dits, noms basques, bretons, flamands, élisions, chiffre romain, homonymies, commune fusionnée, CEDEX…) |
| 3 | Format d'annotation lisible par un programme, spécifié avec un exemple complet | OK, avec réserve (m1, m2) | `guide-annotation.md` § 2, § 4, § 5.1 (EBNF), § 5.2 (algorithme). **L'exemple `C001.ref.txt` est non ambigu** : mon lecteur, écrit d'après l'EBNF, et l'algorithme du § 5.2 donnent les mêmes 11 entités, aucun caractère réservé restant, 79 mots `APP` mesurés. Réserves : la règle des nombres décimaux (« 0,5 bar ») produit un texte que la grammaire refuse, et trois symboles de l'EBNF ne sont pas définis |
| 4 | Procédure : étapes cliquables vérifiées (date indiquée) et coût estimé | OK | Date « 2026-12-04 » en tête et dans les sources ; étapes console Twilio (TwiML Bin, numéro, Regulatory Bundle) ; coût 11 $ / 29 $ / 5 $ recalculé : 2,70 + 1,50 + 6,06 + 0,38 = 10,64 $ ; 24,05 au pire. Prix relus sur la page Twilio France (« current as of October 2026 ») : 1,35 $/mois, 0,0100 $/min entrant, 0,0404 $/min (EEE) et 0,1603 $/min vers mobile, 0,0025 $/min enregistrement, 0,0005 $/min stockage : identiques. Réserve honnête du développeur : écrans non parcourus avec un vrai compte |
| 5 | Aucun fichier audio ni donnée personnelle dans la PR | OK | `git diff --name-only origin/main...HEAD` : 10 fichiers `.md`, `.csv`, `.txt` ; `find` sans aucun `.wav/.mp3/.ogg/.flac/.m4a` ; numéros de téléphone tous dans 06 39 98 / 01 99 00 (aucun autre numéro à 10 chiffres dans le diff) ; aucun courriel ; noms d'appelants = noms de famille seuls, sans prénom ; adresses = mairies |

Recette spécifique :

- **Comptages** : refaits indépendamment, conformes (ci-dessus).
- **Exemple d'annotation** : non ambigu (ci-dessus). La grammaire elle-même a deux trous (m1, m2), sans effet sur l'exemple.
- **Aucune adresse de particulier identifiable** : les 39 adresses sont des adresses de mairie. Je les ai **toutes** recoupées avec les sources citées : les 14 du Val-de-Marne sur la page de la préfecture (mise à jour du 14/01/2025, identique), les 25 autres sur les pages départementales d'annuaire-administration.com (Finistère 6, Nord 8, Pyrénées-Atlantiques 6, Rhône 5, Bas-Rhin 3) : toutes présentes comme adresses de mairie. Les écarts sont voulus et expliqués dans la fiche (codes CEDEX remplacés par le code géographique, « 5-5 bis » d'Anor ramené à 5 bis, Oullins devenue Oullins-Pierre-Bénite). Les adresses ne sont pas vérifiées sur la BAN (bloquée depuis le cloud, signalé) : c'est l'étape 2 de la procédure, au poste.

Sources relues sur le web (2026-12-04) :

| Affirmation | Source | Constat |
| --- | --- | --- |
| `<Dial record="record-from-answer-dual">`, appelant sur le canal 1 | twilio.com/docs/voice/twiml/dial | « The parent call will always be in the first channel » ; « The parent leg (inbound caller) » : conforme |
| WAV 128 kbit/s, MP3 32 kbit/s, métadonnées 40 jours, suppression en masse dans la console | twilio.com/docs/voice/api/recording | Conforme ; chemin exact : **Monitor > Logs > Voice > Call recordings** (m5) |
| Enregistrement des appels entrants indisponible en essai | support.twilio.com, article 360010317333 | « this feature is not available for free trial projects » : conforme |
| Prix Twilio France | twilio.com/en-us/voice/pricing/fr | Conforme (ci-dessus) |
| OVHcloud CCS : bêta, message imposé, 60 jours, format non indiqué | docs.ovhcloud.com, guide Contact Center Solution | Conforme |
| Tranches fictives Arcep | arcep.fr, décision 18-0881, § 6.1 | Six blocs de 10 000 numéros réservés aux œuvres audiovisuelles, qui ne peuvent ni appeler ni être appelés ; tranches exactes absentes du texte, comme le dit honnêtement le kit |
| « Région de stockage des enregistrements non documentée » chez Twilio | twilio.com/docs/global-infrastructure (Twilio Regions, disponibilité régionale) | **Inexact** : Twilio documente que les données d'un appel (enregistrement compris) sont stockées dans la région qui traite l'appel, US1 par défaut, et Programmable Voice est disponible dans la région IE1 (Irlande). Compatibilité IE1 des TwiML Bins et de la console non documentée (m3) |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Diff et historique des 3 commits de la PR (`83c2697`, `4b71d18`, `f39c9a9`) : aucun motif de clé, jeton, mot de passe ou URL avec identifiants ; aucun audio ; numéros de fiction seulement ; numéros Twilio et portable du fondateur en gabarits `+33XXXXXXXXX` / `+33YYYYYYYYY`. `.gitignore` et `.env.example` non modifiés |
| Invariants produit concernés | OK | 1 : l'exemple `C001` commence par l'annonce IA, la consigne de l'agent suit le parcours d'appel. 2 : les scénarios d'urgence décrivent une situation (« Dites-le avec vos propres mots ») sans formule de `urgences.yaml`, `urgence_observee` jugée sans connaître les règles : bon jeu indépendant pour P1-05 ; aucun numéro d'urgence composé. 4 : concerne le produit ; pour le corpus, conservation bornée (fin de phase 0, 6 mois au plus, 12 avec accord) conforme à la fiche (« suppression à la fin de la phase 0 sauf accord ») ; transfert hors UE signalé et soumis au consentement, mais l'option Twilio IE1 n'est pas examinée (m3). 5 : le mode dialogue transfère l'appel entrant vers le fondateur, aucun appel de prospection ; le portable du fondateur n'est pas présenté. 6, 7, 8 : non concernés |
| Périmètre respecté | OK | Fichiers : `docs/corpus/` (4), `bench/corpus_template/` (3 fichiers texte), `README.md`, `docs/TACHES_MANUELLES.md`, `docs/rapports/P0-03.md` (toujours autorisé). `ROADMAP.md` non touché dans la branche |
| README et ADR à jour | OK | P0-03 ✅ Fusionnée (#10, lien vers le rapport), P0-04 ⏳ Prête (dépend de P0-01 et P0-03, toutes deux fusionnées après la PR), « Étape actuelle / suivante » cohérentes, ligne `docs/corpus/` dans la table des documents ; H-04 pointe vers `docs/corpus/`. Pas d'ADR attendu |
| Résultats simulés signalés | OK | Manifeste et `C001` marqués « exemple fictif » ; BAN non vérifiée, format WAV déduit du débit, écrans Twilio non parcourus, tranches Arcep non relues : tout est dit |

Rapport de session `docs/rapports/P0-03.md` : présent, au format de `MODELE.md` (toutes les sections), et vrai pour l'essentiel (comptages, sources, écarts, tests). Deux inexactitudes (m4).

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (m1) | La règle des nombres impose `0,5 bar`, et le texte guide de S21 fera dire « 0,5 bar », mais `lettres_mot` n'admet pas la virgule : une référence écrite selon le guide est **refusée** par un lecteur conforme à l'EBNF (sonde « 0,5 bar » → invalide). L'échec est franc (le banc s'arrête et nomme la ligne), pas silencieux. Même chose pour le `…` isolé de l'exemple `0 6 3 9 …` | `docs/corpus/guide-annotation.md:83`, `:174` ; `docs/corpus/scenarios.md:642` | Ajouter au § 5.1 un nombre décimal (`chiffres , "," , chiffres`) et le dire au § 5.2 (découpe sur les espaces seulement, virgule finale = ponctuation, virgule entre chiffres = décimale) ; remplacer `…` par un exemple valide. À faire par une petite passe de documentation ou en tête de P0-04 |
| MINEUR (m2) | EBNF incomplète : `minuscule`, `caractere_non_fin`, `caractere_libre` non définis ; la contrainte « l'élision finit par une apostrophe » n'est qu'un commentaire ; « une ligne vide finale facultative » (§ 2) n'est pas permise par `corps = tour , { tour }` | `docs/corpus/guide-annotation.md:18`, `:151-167`, `:160` | Définir ces symboles (minuscules accentuées ou non), écrire `elision = lettres_mot , "'"` et autoriser `[ FIN ]` en fin de fichier |
| MINEUR (m3) | « Région de stockage des enregistrements non documentée » et « l'option européenne B n'est pas utilisable » : Twilio documente que l'enregistrement est stocké dans la région qui traite l'appel (US1 par défaut) et propose Programmable Voice dans la région IE1 (Irlande), non examinée alors que l'invariant 4 demande l'UE quand c'est possible | `docs/corpus/procedure-enregistrement.md:29`, `:36` ; `docs/rapports/P0-03.md` (écarts) | Écrire « stockage aux États-Unis (région US1 par défaut) » et ajouter l'option Twilio IE1 à essayer à `H-04` (numéro configuré sur IE1, compatibilité TwiML Bins et console à vérifier). La décision du fondateur sur le transfert hors UE reste à prendre avant `H-04`, pas avant la fusion |
| MINEUR (m4) | Rapport de session inexact sur deux points : il cite « Plounéour-Trez » parmi les communes fusionnées, absente de `scenarios.md` (seule Oullins-Pierre-Bénite y figure) ; il annonce DEV-1 « à 12:31 UTC » alors que le commit `d809f65` est de 12:26. Par ailleurs la ligne DEV-1 de fin de passe de `ROADMAP.md` porte 13:35 alors que le commit `070e3f8` a été poussé à 12:44 UTC | `docs/rapports/P0-03.md:33`, `:82` ; `ROADMAP.md` (ligne DEV-1 de P0-03, sur `main`) | Retirer Plounéour-Trez, corriger l'heure dans le rapport ; l'heure du journal relève de la correction de faute de frappe permise |
| MINEUR (m5) | Chemin de la console : la documentation Twilio donne **Monitor > Logs > Voice > Call recordings** | `docs/corpus/procedure-enregistrement.md:106` ; `docs/corpus/consentement.md:33` | Ajouter « Voice » au chemin |

Remarque sans gravité : le rapport de session compte 80 mots dans l'exemple, je mesure 79 mots `APP` (hésitations, événements et mot coupé `Vinc~` retirés selon le § 5.2, étape 6). L'écart vient de la convention de comptage, pas du format.

### Fusion

- Garde-fous : verdict ACCEPTÉ → OK ; CI sur le commit de tête → à vérifier après le push de ce rapport ; conflit → OK avant ce rapport (`mergeable: true`, `mergeable_state: clean` sur `f39c9a9`) ; tête inchangée depuis la recette à part ce rapport → à vérifier ; décision du fondateur en attente avant fusion → aucune : la session n'est pas 📱, aucune porte, aucun majeur, et les deux décisions signalées (transfert vers Twilio hors UE, vérification des adresses sur la BAN) conditionnent l'exécution de `H-04`, après la fusion du kit, pas la fusion elle-même.
- Résultat : voir le commentaire de la PR et `ROADMAP.md` (fusion par l'agent de recette si la CI est verte sur le commit de ce rapport).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune. À faire **avant `H-04`** (après fusion) : décider du transfert des voix vers Twilio (US1) ou essayer IE1 / OVHcloud ; vérifier les 39 adresses sur adresse.data.gouv.fr ; contrôler le format des premiers WAV avec `ffprobe`.

### Remarques non bloquantes

- Les cinq mineurs peuvent être repris ensemble par une petite passe de documentation sur `docs/corpus/`, idéalement avant que `P0-04` n'implémente le lecteur (m1 et m2 touchent la grammaire qu'il doit coder).
- Les sociétés « HydroPlus Conseil », « Granulés du Sud-Ouest » et « Soleil Partenaires » sont présentées comme fictives ; je n'ai pas vérifié l'absence d'homonymes réels (sans conséquence pour un corpus non publié).
- Les adresses étant celles de mairies réelles, un appelant de test pourrait les reconnaître ; c'est voulu (adresses publiques) et sans donnée personnelle.
