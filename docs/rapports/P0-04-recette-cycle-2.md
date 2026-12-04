## Rapport de recette — [P0-04] Banc d'essai STT : outillage, correction des mineurs (cycle 2)

**Verdict : ACCEPTÉ** (0 bloquant, 0 majeur, 2 mineurs)

Commit recetté : `b296b99` (PR #13, passe CORR-1) · Environnement : ☁️ · Date : 2026-12-04

Aucune clé API réelle n'a été utilisée et aucune API de transcription ni la BAN n'a été appelée. Tout ce qui suit est obtenu avec des doubles, le fournisseur `simulation` ou le corpus synthétique. Le test réel reste à faire en `P0-05`, au poste.

Objet du cycle : vérifier la correction des 4 mineurs de la [recette 1](P0-04-recette-cycle-1.md) (m1 lettres Unicode, m2 tours `NOTE`, m3 test de latence instable, m4 `--config` dans `FORMAT.md`) et le masquage du jeton Gladia, sans régression.

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | `Checked 106 packages` |
| `uv run pytest` | `108 passed in 8.93s` |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `146 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 12 source files` |
| `uv run mypy --strict bench` | `Success: no issues found in 14 source files` |
| `uv run pytest tests/bench -q` × 6, machine au repos (4 processeurs) | 6 × `103 passed` (3,5 s) |
| idem × 8, **sous charge** : 8 processus `while True: pass` sur 4 processeurs (charge moyenne 5,5) | 8 × `103 passed` (4,8 à 5,2 s) |
| Sonde du lecteur `ref/1` (script hors dépôt, 30 textes et 7 tours `NOTE`) | 0 écart à l'EBNF du § 5.1 hors le mineur m2 ci-dessous |
| `lire_reference("bench/corpus_template/C001.ref.txt")` | valide : 80 mots, 11 entités, 3 hésitations, 1 événement, 1 mot coupé (comme au cycle 1) |
| Mutations du code (copie de travail hors dépôt, ancien et nouveau test exécutés côte à côte) | voir m3 et défaut m1 |

### Vérification des 4 mineurs et du masquage

| # | Point | Verdict | Preuve |
| --- | --- | --- | --- |
| m1 | `lettre` = catégories Unicode L* | OK | `bench/reference.py:163-165` (`_lettres`, `str.isalpha` = Lu, Ll, Lt, Lm, Lo), appliqué aux mots (`:195`), hésitations (`:176`), élisions (`:212`). Sonde : `20 m²`, `½ litre`, `Louis Ⅻ`, `x³`, `m²~`, `(²)`, `{nom\|m²}`, `m²'{commune\|Paris}`, `²'{nom\|X}`, `aⅫ-b`, `٣`, `a٣`, `e` + accent combinant → refusés ; `Œuvre d'Ørsted`, `ǅemal ǈ`, `ʰa`, `中文`, `l'{commune\|île de Batz\|Île-de-Batz}.`, `0,5 bar,`, `1,5,`, `(euh) Vinc~ [bruit]`, `{nom\|Dupont\|m²}` (valeur canonique libre) → acceptés. 4 cas ajoutés aux tests (`tests/bench/test_reference.py:126-129`, `:80-88`) |
| m2 | `NOTE` analysé selon `texte` | OK | Bloc particulier supprimé (`reference.py:412-413`). Sonde : `NOTE: voir {nom\|X.`, `NOTE: voir: ici.`, `NOTE: ` (vide), `NOTE: 20 m²`, `NOTE: voir  ici.` refusés ; `NOTE: appel coupé, rappel prévu.` et `NOTE: {nom\|Dupont} rappelle.` acceptés. Les entités et mots des `NOTE` restent hors calcul (`mots_appelant`, `entites_appelant` ne lisent que `APP`). 3 cas ajoutés (`test_reference.py:131-133`) ; `C001.ref.txt` (qui a une `NOTE`) reste valide |
| m3 | Test de latence indépendant de la charge | OK (avec défaut mineur m1) | Cause traitée : plus aucune borne sur une valeur d'horloge mesurée sous accélération ×20. `test_latences_presentes` (`test_banc.py:101`) ne contrôle que la présence ; le **calcul** est testé sur des instants fixés (`test_latences_calculees_a_la_main`, `:117-142`), recalculé à la main par la recette avec `bench/rapport.py:43-75` : énoncé 1, premier texte non vide à 1,25 s → 250 ms, dernier final de [3,00 ; 5,00[ à 3,42 s → 420 ms (le final de 2,50 s et le `complet` exclus) ; énoncé 2, 300 ms et vide. Le **cadencement en temps réel** reste testé : échéances exactes sur horloge fictive (`test_audio_cadence.py:90`) et, en horloge réelle, aucun bloc avant `t0 + (i+1) × 20 ms` (`:105-123`). Mutation `echeance = t0 + i × 20 ms` (un bloc d'avance) : les deux tests de cadence échouent. 14/14 passages verts dont 8 sous charge |
| m4 | Place de `--config` | OK | `FORMAT.md:68-70`. `python -m bench --config /inexistant.toml -v executer …` lit bien la configuration (`FileNotFoundError` sur le fichier) ; `python -m bench executer … --config x` → `unrecognized arguments`, comme le dit maintenant la doc |
| — | Jeton Gladia masqué dans les erreurs | OK | `bench/execution.py:33-38` (`masquer_jetons`, `token=`, `key=`, `apikey=`… → `***`) appliqué avant l'enregistrement et la journalisation (`:102-103`), seul `except` qui garde un message de fournisseur dans `bench/`. Testé (`test_banc.py:228-232`). L'adresse WebSocket n'est jamais journalisée par l'adaptateur (`src/providers/stt/gladia.py:10-11`, `:113-123`) |

Critères d'acceptation de la fiche (rappel, déjà vérifiés au cycle 1, rien de dégradé) :

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | `uv run pytest tests/bench` sans clé ni réseau | OK | 103 passed, 14 fois |
| 2 | Métriques validées sur des exemples calculés à la main | OK | Latences : nouveau test à instants fixés, recalculé ci-dessus ; WER et adresse inchangés depuis le cycle 1 |
| 3 | Commande unique CSV + rapport | OK | `test_ligne_de_commande`, `FORMAT.md` § 2 corrigé |
| 4 | Même interface, 4e fournisseur sans toucher au banc | OK | `test_le_banc_n_importe_pas_les_adaptateurs`, `test_core_n_importe_aucun_adaptateur` passent |
| 5 | Test réel ou « test réel non exécuté » | OK | PR : « Test réel toujours non exécuté (P0-05, au poste) » |
| 6 | Documentation des API vérifiée et datée | OK | Inchangée depuis le cycle 1 |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Diff et commit `b296b99` relus : seul jeton = `abc123-secret`, factice, dans un test. Aucun numéro, nom réel ni audio |
| Invariants produit concernés | OK | Abstraction des fournisseurs (inv. 8) intacte ; jeton temporaire masqué. Autres invariants non concernés (outil de banc) |
| Périmètre respecté | OK | `bench/`, `tests/bench/`, `docs/resultats/banc-stt/FORMAT.md`, `docs/rapports/P0-04.md` |
| README et ADR à jour | OK | README inchangé à juste titre (P0-04 déjà ✅ sur `main`) ; pas de décision structurante, pas d'ADR attendu |
| Résultats simulés signalés | OK | PR et rapport de session : test réel non exécuté, aucune clé |

Rapport de session : `docs/rapports/P0-04.md`, section « Corrections après recette, cycle 1 », fidèle à ce que la recette a constaté (108 tests, 4 mineurs, masquage). Il dit honnêtement que le test de bout en bout ne vérifie plus que la présence des latences, sans signaler la perte de couverture décrite en m1 ci-dessous.

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (m1) | Le raccordement des instants dans `executer_session` (instants de réception et d'envoi rapportés à `t0`, multipliés par l'accélération) n'est plus testé : l'ancienne borne [250 ; 600] ms était le seul contrôle. Mutations : décaler `recu_s` de +0,5 s, ou prendre `fin_envoi_s` au début de l'énoncé, passent la nouvelle suite (103 passed) alors que l'ancien `test_latences_mesurees` les détecte ; seule l'omission de l'accélération est encore attrapée (latence vide). Le code n'a pas changé depuis le cycle 1, où ce raccordement a été vérifié : pas de bogue, une couverture en moins | `tests/bench/test_banc.py:101-115` ; `bench/execution.py:104-125` | Tester `executer_session` avec l'horloge et l'attente fictives (paramètres `horloge` / `attendre` jusqu'à `EnvoiCadence`) et le simulateur, en vérifiant les latences exactes attendues (par exemple finale = délai de finalisation du simulateur) |
| MINEUR (m2) | `minuscule` = catégorie Ll dans l'EBNF, mais `str.islower()` accepte aussi des lettres Lo et Lm de propriété « minuscule » : `(ª)` et `(ʰ)` sont acceptés comme hésitations. Antérieur à cette PR, sans effet pratique sur un corpus français | `bench/reference.py:178` | `all(unicodedata.category(c) == "Ll" for c in …)` et un cas de test |

### Fusion
- Garde-fous : voir le commentaire de fusion de la PR et la ligne `FUSION` de `ROADMAP.md` (CI sur le commit de ce rapport, conflit, tête inchangée depuis `b296b99` à part ce rapport, rien en attente du fondateur).

### Recette manuelle à faire par le fondateur avant fusion
- Aucune.

### Remarques non bloquantes
- La borne haute `duree < 2.0` s du test de cadence réelle (0,5 s nominales) dépend encore de la machine, avec une marge ×4 : aucun échec sous une charge de 2 processus par processeur.
- Suite proposée par le développeur, reprise : ajouter `mypy --strict bench` à la CI (`.github/workflows/ci.yml` ne lance que `mypy src`).
