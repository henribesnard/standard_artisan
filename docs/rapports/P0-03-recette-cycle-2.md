## Rapport de recette — [P0-03] Kit du corpus d'appels de test (cycle 2)

**Verdict : ACCEPTÉ**

Commit recetté : `4632f77` (PR #11, passe CORR-1 après la fusion de la PR #10) · Environnement : ☁️ · Date : 2026-12-04 13:04 UTC

Recette limitée aux 5 mineurs du [cycle 1](P0-03-recette-cycle-1.md) et à l'absence de régression dans `docs/corpus/`, `bench/corpus_template/` et `docs/rapports/P0-03.md`. La PR modifie 4 fichiers (`git diff --stat 709ada2 4632f77` : 42 insertions, 18 suppressions) : `docs/corpus/guide-annotation.md`, `docs/corpus/procedure-enregistrement.md`, `docs/corpus/consentement.md`, `docs/rapports/P0-03.md`. `bench/corpus_template/` et `docs/corpus/scenarios.md` sont inchangés.

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | OK |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `116 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `uv run pytest -q` | `6 passed` |
| Liens relatifs et ancres (script du recetteur, `docs/corpus/*.md`, `bench/corpus_template/README.md`, `docs/rapports/P0-03*.md`, `README.md`) | 164 liens, 0 erreur (dont `procedure-enregistrement.md#comparaison-des-options`) |
| Lecteur `ref/1` du recetteur écrit d'après l'EBNF corrigée (§ 5.1), hors dépôt (`/tmp/recette-p003-c2/lecteur.py`) | `C001.ref.txt` : VALIDE, 14 clés, 8 tours `APP`, 79 mots `APP`, 5 jetons hors calcul, 11 entités (identique au cycle 1) |
| Algorithme du § 5.2 appliqué à la lettre (`/tmp/recette-p003-c2/algo52.py`) | `C001.ref.txt` : **INVALIDE** ligne 17, étape 6 (`(euh)` contrôlé par l'expression des mots) ; VALIDE (79 mots) si les jetons sont retirés avant le contrôle. Voir défaut n1 |

Sondes (fichiers générés hors dépôt avec l'en-tête de `C001.ref.txt`), lecteur EBNF du recetteur :

| Sonde | Attendu | Résultat |
| --- | --- | --- |
| `APP: La pression est à 0,5 bar, et le chiffre c'est {tel\|0 6 3 9 9 8\|063998}.` + `J'habite à l'{commune\|île de Batz\|Île-de-Batz}, chez d'{nom\|Ormesson}. Ça fait 1,25 bar.` | valide | VALIDE : mots `0,5`, `bar`, `1,25`, `l'île`, `d'Ormesson` ; 3 entités, élisions `l'` et `d'` rattachées |
| `0,5 bar, puis 0,5, puis 0,5. puis 2,75?` | valide | VALIDE (8 mots, décimale puis ponctuation finale) |
| `zéro six trois neuf …` (`…` isolé) | refusé | INVALIDE (`…` n'est pas un mot) ; refusé aussi par le § 5.2 |
| `0 6 3 9…` (`…` collé) | valide | VALIDE |
| `0,5,5` · `a,b` · `,5 bar` | refusé | INVALIDE (les trois) |
| `0, 5 bar` | valide (« zéro, cinq ») | VALIDE, 3 mots : pas de décimale, pas d'ambiguïté |
| `L'{commune\|Isle-Adam\|L'Isle-Adam}.` (élision majuscule collée) | valide | VALIDE |
| `3'{commune\|Batz}` (élision avec un chiffre) | refusé | INVALIDE (EBNF) ; **accepté** par le § 5.2 (défaut n1) |
| `(euh), oui` · `[brut] oui` | refusé (EBNF) | INVALIDE ; **acceptés** par le § 5.2 si les jetons sont retirés avant contrôle (défaut n1) |
| `Merci  beaucoup.` (double espace) | refusé | INVALIDE |
| Fichier terminé par une ligne vide | refusé | INVALIDE (ligne vide dans le corps) |
| Fichier sans LF final | refusé (§ 2, EBNF) | INVALIDE au lecteur EBNF ; **accepté** par le § 5.2, qui ne dit rien du LF final (défaut n2) |

Le vérificateur d'ambiguïté du lecteur (deux découpes possibles d'un jeton en `nombre_decimal` ou `lettres_mot` + ponctuation) ne s'est déclenché sur aucune sonde ni sur `C001.ref.txt`.

**La grammaire EBNF est-elle complète et non ambiguë ?** Oui pour le § 5.1 : tous les symboles sont définis (`lettre`, `minuscule`, `caractere_non_fin`, `caractere_libre` en prose, par catégorie Unicode, ce qui suffit) ; `nombre_decimal` et `lettres_mot` ne se recouvrent pas (pas de virgule dans `lettres_mot`) ; `[ elision ] , entite , [ ponctuation ] | unite` se lit sans ambiguïté (`{` ne peut pas figurer dans une unité) ; la fin de fichier est fixée. Restent permissifs sans être ambigus : `lettres_mot` admet un mot fait d'un seul `'` ou `-`, et `l'` séparé de l'entité par une espace (`à l' {commune|…}`) est un mot valide. En revanche, l'algorithme du § 5.2, présenté comme la lecture recommandée pour `P0-04`, n'est pas aligné sur l'EBNF (défauts n1 et n2).

### Critères d'acceptation (vérification des 5 mineurs du cycle 1)

| # | Mineur du cycle 1 | Verdict | Preuve |
| --- | --- | --- | --- |
| m1 | `0,5 bar` refusé par l'EBNF ; `…` isolé dans l'exemple `0 6 3 9 …` | OK | `guide-annotation.md:165-166` (`nombre_decimal`), `:182` (virgule seulement entre chiffres, `…` jamais seul), `:191` (étape 6) ; exemple remplacé `:81` (`0 6 3 9 9 8`). Sondes ci-dessus ; le texte guide de S21 (`scenarios.md:642`, « 0,5 bar ») est désormais transcriptible. Défaut résiduel dans le § 5.2 : n1 |
| m2 | Symboles non définis, élision en commentaire, ligne vide finale | OK | `guide-annotation.md:159` (`elision = lettre , { lettre } , "'"`), `:167-178` (symboles définis), `:18` et `:154` (dernière ligne terminée par LF, pas de ligne vide finale). Choix inverse de la correction proposée au cycle 1 (« autoriser `[ FIN ]` ») mais cohérent : § 2 et EBNF disent la même chose, `C001.ref.txt` s'y conforme (dernier octet LF, pas de ligne vide). Défaut résiduel dans le § 5.2 : n2 |
| m3 | Région Twilio « non documentée », option IE1 non examinée | OK en partie | `procedure-enregistrement.md:29`, `:36`, `:160` et `consentement.md:20` corrigés et conformes à la source relue le 2026-12-04 ([Understanding Twilio Regions](https://www.twilio.com/docs/global-infrastructure/understanding-twilio-regions) : « Twilio stores most data generated by a workload in the same Region where the workload is processed », US1 par défaut, région par numéro pour les appels entrants, « Twilio doesn't guarantee that all data will remain within your selected Region ») ; Programmable Voice figure bien en IE1 sur la page [Regional product availability](https://www.twilio.com/docs/global-infrastructure/regional-product-and-feature-availability), l'enregistrement et les TwiML Bins n'y sont pas cités : « disponibilité de l'enregistrement à confirmer » est exact. **Mais** `docs/rapports/P0-03.md:53` (Écarts) dit encore « région non documentée » : défaut n3 |
| m4 | Rapport : Plounéour-Trez, heure d'annonce | OK | `P0-03.md:33` (Oullins-Pierre-Bénite seule, `grep Plounéour docs/corpus` : 0) ; `:82` 12:26 = `d809f65` (12:26:00 UTC) ; `:83` 12:44 = `070e3f8` (12:44:01 UTC) ; `:85` 12:59 = `0044417` (12:59:16 UTC). Ligne DEV-1 de `ROADMAP.md` sur `main` : 12:44 |
| m5 | Chemin console sans « Voice » | OK | `procedure-enregistrement.md:106`, `:159` ; `consentement.md:33`. `grep -rn "Monitor > Logs" docs/ \| grep -v Voice` : aucune occurrence hors rapports de recette |

Critères d'origine de P0-03 : inchangés depuis le cycle 1 (scénarios, manifeste et exemple non modifiés ; recomptage de `C001.ref.txt` identique).

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Un seul commit (`4632f77`), 4 fichiers `.md` ; recherche de clés, jetons, URL avec identifiants, numéros `06`/`07`/`+33` dans les lignes ajoutées : 0. `.env.example` et `.gitignore` inchangés |
| Invariants produit concernés | OK | Invariant 4 renforcé : essai de la région Irlande (IE1) d'abord à `H-04`, US1 en repli avec suppression le jour même et consentement qui le dit (`consentement.md:20`). Aucun audio |
| Périmètre respecté | OK | `docs/corpus/` et le rapport de session, dans le périmètre de P0-03 ; `ROADMAP.md` non modifié dans la branche |
| README et ADR à jour | OK | README déjà à jour depuis la PR #10 (P0-03 ✅ #10, P0-04 ⏳ Prête) ; pas d'ADR attendu |
| Résultats simulés signalés | OK | Routage IE1 non essayé (pas de compte), dit dans la PR et la procédure |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (n1) | § 5.2, étape 6 : l'ordre écrit (retirer la ponctuation, contrôler **chaque mot restant** avec `^(\d+,\d+\|[\w'-]+)$`, puis retirer les jetons) fait refuser `(euh)`, `[bruit]` et `Vinc~`, donc l'exemple `C001.ref.txt` (ligne 17). Lu dans l'autre ordre, il ne contrôle plus les jetons : `[brut]`, `(euh),` et l'élision `3'{commune\|Batz}` passent alors que l'EBNF les refuse. Échec franc et visible dès le premier test de `P0-04`, pas silencieux | `docs/corpus/guide-annotation.md:191` | Écrire : séparer d'abord les jetons `(…)`, `[…]`, `…~` et les contrôler selon l'EBNF (`hesitation`, `nom_evenement`, `mot_coupe`, sans ponctuation), puis contrôler les autres mots ; contrôler l'élision (`^\p{L}+'$`) avant la substitution des entités. Ou dire que l'EBNF fait foi et que le § 5.2 n'en est qu'une aide. À faire en tête de `P0-04` (qui écrit le lecteur et ses tests) |
| MINEUR (n2) | § 5.2 ne reprend pas la nouvelle règle de fin de fichier : rien n'y refuse un fichier sans LF final, et une découpe naïve sur `\n` produit une dernière ligne vide qui fait refuser un fichier conforme à l'étape 3 | `docs/corpus/guide-annotation.md:186-188` | Étape 1 : « refuser un fichier qui ne finit pas par un LF ; retirer ce LF final avant de découper en lignes ». Même calendrier que n1 |
| MINEUR (n3) | m3 corrigé dans la procédure et le consentement, pas dans la section « Écarts » du rapport de session, qui garde « région non documentée » ; le tableau CORR-1 du même rapport (`:95`) présente pourtant m3 comme corrigé | `docs/rapports/P0-03.md:53` | « Stockage chez Twilio en US1 (États-Unis) par défaut ; essai de la région Irlande (IE1) à `H-04` » |

### Fusion

- Garde-fous : verdict ACCEPTÉ → OK ; CI sur le commit de tête (ce rapport) → vérifiée avant fusion ; conflit → `mergeable` à vérifier avant fusion ; tête inchangée depuis la recette à part ce rapport → à vérifier ; décision du fondateur en attente avant fusion → aucune (la décision US1 / IE1 / OVHcloud et la vérification BAN sont dues avant `H-04`, pas avant la fusion ; la correction a été demandée par le fondateur).
- Résultat : voir le commentaire de fusion de la PR #11 et la ligne `FUSION` du journal.

### Recette manuelle à faire par le fondateur avant fusion

- Aucune.

### Remarques non bloquantes

- Les trois mineurs n'empêchent pas `P0-04` de démarrer : l'EBNF corrigée suffit pour écrire le lecteur. `P0-04` doit traiter n1 et n2 dans son lecteur (tests sur `C001.ref.txt` et sur les sondes ci-dessus) ; `docs/corpus/` n'est pas dans le périmètre de `P0-04` (`bench/`, `src/providers/stt/`, `tests/bench/`, `docs/resultats/banc-stt/FORMAT.md`, `README.md`) : la correction du texte des § 5.2 et du rapport (n3) revient à une petite passe de documentation, ou `P0-04` la consigne dans `FORMAT.md`.
- Rattachement de l'élision : après substitution, `l'{commune|île de Batz|…}` donne le mot `l'île`, compté comme premier mot de l'entité. `P0-04` doit dire si l'élision entre dans l'erreur par entité (la normalisation du § 5.3 coupe après l'apostrophe, ce qui règle la comparaison des mots).
- Clés d'en-tête : l'EBNF admet toute minuscule Unicode (`minuscule`), l'expression du § 5.2 seulement `[a-z_]` ; sans conséquence, les clés étant une liste fermée (le texte du § 5.1 le dit).
- La procédure pourrait citer la page « Regional product availability » comme source de Programmable Voice en IE1 (la page « Understanding Twilio Regions » ne nomme qu'US1 et AU1).
- Le rapport de session compte toujours 80 mots dans l'exemple (`P0-03.md:34`) ; le recetteur en mesure 79 (cycle 1 et cycle 2). Écart de convention, sans effet.
- La section « Points d'attention » de `ROADMAP.md` signalait encore l'heure 13:35 de la ligne DEV-1, corrigée depuis : mise à jour par cette recette.
