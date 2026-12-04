## Rapport de recette — [P0-04] Banc d'essai STT : outillage (cycle 1)

**Verdict : ACCEPTÉ** (0 bloquant, 0 majeur, 4 mineurs)

Commit recetté : `5c26cf3` (travail `982aa33` + rapport de session) · Environnement : ☁️ · Date : 2026-12-04

Aucune clé API réelle n'a été utilisée et aucune API de transcription ni la BAN n'a été appelée (variables `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY` absentes de l'environnement). **Le test réel n'est pas exécuté** : c'est l'objet de `P0-05`, au poste. Tout ce qui suit est obtenu avec des doubles, le fournisseur `simulation` ou un corpus synthétique.

### Exécution

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | OK (uv 0.11.32) |
| `uv lock --check` | OK (`Resolved 107 packages`) : `uv.lock` cohérent avec `pyproject.toml` |
| `uv run pytest tests/bench` | `93 passed in 3.59s` |
| `uv run pytest` (suite complète) | Premier passage : `1 failed, 97 passed` (`tests/bench/test_banc.py::test_latences_mesurees`) ; 33 passages suivants : `98 passed` (voir m3) |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `145 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 12 source files` |
| `uv run mypy --strict bench` | `Success: no issues found in 14 source files` |
| `uv run python -m bench synthese --sortie /tmp/recette/syn` puis `valider` | `Corpus synthétique écrit … : C901, C902` ; `2 appel(s) valide(s)` |
| `uv run python -m bench --config <copie avec simulation active> executer --corpus /tmp/recette/syn --sortie /tmp/recette/out --fournisseurs simulation --sans-ban` | `real 0m35.019s` pour 2 appels d'environ 17 s : envoi en temps réel ; `appels.csv`, `enonces.csv`, `entites.csv`, `rapport.md`, `sessions/` produits ; bandeau « Corpus synthétique : ce rapport n'est pas une mesure de qualité » |
| `… rapport` sur la même sortie, puis `md5sum -c` | 4/4 fichiers identiques : rapport reproductible |
| CI GitHub sur `5c26cf3` | 2 check-runs `success` (« Lint, format, typage, tests », « Tests des règles d'urgence ») |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | `uv run pytest tests/bench` passe sans clé ni réseau | OK | 93 passed, aucune variable de clé définie (`env \| grep -c …API_KEY` = 0). Réserve : un test de latence peut échouer de façon aléatoire (m3) |
| 2 | Métriques validées par des tests sur des exemples calculés à la main | OK | `tests/bench/test_metriques.py` (cas « bis » oublié, téléphone en lettres, WER classique, insertions dans une entité, centiles). Recalculé à la main sur 2 cas du recetteur, ci-dessous : identique |
| 3 | Une commande unique lance le banc et produit CSV et rapport | OK | `python -m bench executer …` (35 s, sorties listées ci-dessus) |
| 4 | Trois adaptateurs, même interface ; un 4e sans toucher au banc | OK | `src/providers/stt/{mistral,gladia,deepgram}.py` héritent d'`AdaptateurWebSocket` et respectent `StreamingSTT` (`base.py`) ; registre `module:fabrique` lu dans `bench/config.toml` ; le fournisseur `simulation` (`bench/simulation.py`) est branché par la configuration seule et a tourné dans l'essai ci-dessus ; `grep` : `bench/` n'importe aucun adaptateur concret |
| 5 | Test de fumée réel si clés, sinon « test réel non exécuté » | OK (non exécuté, annoncé) | Description de la PR, `docs/rapports/P0-04.md` (statut, critères, écarts) et `ROADMAP.md` disent « test réel non exécuté » |
| 6 | Documentation des API vérifiée, avec la date | OK sur la forme ; contenu non vérifiable ici | `FORMAT.md` § 7 et en-têtes des adaptateurs : points d'accès, modèles, paramètres de latence, sources, date 2026-12-04, points à confirmer en P0-05 (Solaria-3 en temps réel, Mistral à 8 kHz). Les pages de Mistral, Gladia et Deepgram sont bloquées par le mandataire réseau de la recette (HTTP 403) : la confrontation au comportement réel se fera en P0-05 |

#### Recette spécifique

**Lecteur `ref/1` contre l'EBNF du § 5.1** (grammaire de référence, et non l'algorithme du § 5.2). `bench/reference.py` est un analyseur descendant qui suit les symboles de l'EBNF (`texte`, `segment`, `elision`, `entite`, `contenu`, `unite`, `mot`, `nombre_decimal`, `mot_coupe`, `hesitation`, `evenement`).

- `bench/corpus_template/C001.ref.txt` est **accepté**. Décompte du recetteur, tour par tour (mots des tours APP, sans hésitations, événements ni mots coupés) : 15 + 19 + 10 + 2 + 12 + 9 + 10 + 3 = **80 mots** ; entités : 1 + 3 + 3 + 1 + 2 + 1 = **11** (4 `metier`, 2 `adresse`, 1 `commune`, 1 `cp`, 2 `nom`, 1 `tel`) ; hors calcul : 3 hésitations, 1 événement, 1 mot coupé. Le lecteur donne exactement ces nombres.
- Script hors dépôt (`/tmp/recette/ref_cas.py`), 41 cas invalides et 6 cas valides construits à partir de C001. **Refusés à raison**, avec fichier, ligne et colonne : `(euh),`, `[brut]`, `3'{nom|Dupont}`, double espace, espace finale, absence de LF final, ligne vide finale, CR, BOM, `[bruit].`, `rev~,`, `(Euh)`, `(euh hum)`, ponctuation isolée, `…` isolé, deux-points, point-virgule, guillemets, `a,b`, `{nom|}`, type inconnu, entité imbriquée, entité collée après ou avant sans élision, valeur canonique vide, `,,`, chiffre arabo-indien, `_`, tabulation, tour vide, locuteur inconnu, deux lignes vides, clé majuscule, clé inconnue, `0,5~`, `(euh)x`. **Acceptés à raison** : `0,5 bar`, `0,5,`, `d'{nom|Ormesson}`, `d'{nom|Ormesson},`, hésitation dans une entité, `Merci…`.
- **Écarts à l'EBNF** (5 cas acceptés à tort, m1 et m2) : `m²`, `½`, `Ⅻ` (chiffres Unicode autres que décimaux pris pour des lettres) et deux lignes `NOTE` dont le texte sort de la grammaire (`{`, `:`). Sans effet sur les mesures (les `NOTE` sont ignorées, ces caractères n'apparaissent pas dans un corpus transcrit selon le § 3), mais à corriger pour que « le lecteur suit l'EBNF » soit vrai.

**WER et erreur d'adresse recalculés à la main sur 2 cas** (script hors dépôt `/tmp/recette/cas_main.py`, chaîne réelle `lire_reference` → `analyser_appel`, BAN remplacée par un double). Référence C001 normalisée : 83 mots (les 80 mots, plus les coupures après apostrophe `j'`, `c'`, `goutte à goutte`, moins les nombres collés `94300` et `0639984172`).

| Cas | Hypothèse (écart à la référence) | Calcul à la main | Banc |
| --- | --- | --- | --- |
| A | « bis » oublié, « Vincent » pour « Vincennes », « Lefebvre » pour « Lefèvre », adresse et code postal en lettres | S = 2, D = 1, I = 0 : WER = 3/83 = 3,614 % ; adresse 1 erreur / 5 mots, 1/2 exacte ; commune 0/1 ; nom 1/2 ; adresse fausse avant BAN ; requête `53 rue de fontenay 94300 vincent` ; après BAN juste si la BAN rend le libellé attendu, faux si elle rend « 53 Rue de Fontenay 94300 Vincennes » ; plafond juste puis faux de même | identique (`N=83 S=2 D=1 I=0 WER=0.03614`, mêmes entités, mêmes requêtes et verdicts) |
| B | « Madame » oublié, « la » inséré entre « bis » et « rue », téléphone en lettres | S = 0, D = 1, I = 1 : WER = 2/83 = 2,410 % ; l'insertion est intérieure à l'entité `bis rue de fontenay` : adresse 1 erreur, 1/2 exacte, fausse avant BAN ; téléphone 0 erreur | identique (`N=83 S=0 D=1 I=1 WER=0.02410`) |

**Envoi cadencé en temps réel** : `bench/cadence.py` remet le bloc *i* à `t0 + (i + 1) × 20 ms` (échéances absolues). Mesuré par le recetteur sur 3 s d'audio à 8 kHz (150 blocs de 320 octets) : durée 3,001 s, retard maximal 1,37 ms, jamais en avance. La commande `executer` n'expose pas l'accélération (1 par défaut) ; un rapport accéléré porte un bandeau « Envoi accéléré ». Essai complet : 35 s pour environ 34 s d'audio, latence finale du simulateur mesurée à 300-301 ms pour 300 ms configurées.

**`src/core/` n'importe aucun adaptateur** : `src/core/` ne contient que `__init__.py`, sans import (et `test_core_n_importe_aucun_adaptateur` le vérifie par l'AST).

**Clés jamais journalisées** : les clés sont lues par nom (`registre.py`), passées en en-tête (`Authorization: Bearer` pour Mistral, `Token` pour Deepgram, `x-gladia-key` pour Gladia), jamais dans l'URL ; `__repr__` de l'adaptateur sans clé ; erreurs HTTP et WebSocket réduites au code, sans URL ni en-têtes ; seuls journaux : `bench/execution.py:95` (message d'erreur nettoyé) et `:153` (durée d'audio) ; `CleManquante` ne cite que le nom de la variable. Tests `test_cle_absente_des_erreurs_de_connexion`, `test_construction_par_configuration_et_cle`, `test_cle_manquante_arrete_le_banc`.

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Recherche de motifs de clés, jetons, mots de passe, URL avec identifiants dans le diff et les 2 commits : seulement des noms de variables et la valeur de test `jeton-temporaire`. Aucun fichier audio (`*.wav` ignoré, corpus synthétique généré à la volée dans un dossier temporaire). Noms, adresse et numéro de téléphone des exemples = ceux, fictifs, du guide P0-03. `.gitignore` et `.env.example` inchangés et suffisants |
| Invariants produit concernés | OK | 8 (abstraction STT : interface `StreamingSTT`, fabrique en configuration, banc sans import d'adaptateur) ; 4 (Gladia en `eu-west` ; audio réel jamais dans le dépôt ni dans le cloud, rappelé dans `FORMAT.md` § 2). Les invariants 1, 2, 3, 5, 6, 7 ne sont pas touchés |
| Périmètre respecté | OK, avec écart déclaré | Hors périmètre de fichiers : `pyproject.toml` (+6 lignes : `numpy`, `scipy`, `websockets`) et `uv.lock`, nécessaires et déclarés dans la PR et le rapport. `uv.lock` est réécrit en entier (1 629 champs `upload-time` ajoutés par une version plus récente d'uv) : sans effet, `uv lock --check` passe |
| README et ADR à jour | OK | P0-04 « ✅ Fusionnée » #12, P0-05 « 🔒 Bloquée (H-01, H-04) » (conforme à la fiche), « Où en est-on ? » à jour ; liens relatifs `docs/rapports/P0-04.md`, `bench/`, `docs/resultats/banc-stt/FORMAT.md` valides. Pas d'ADR attendu (le choix du fournisseur est l'ADR de P0-05) |
| Résultats simulés signalés | OK | « Test réel non exécuté » partout ; rapport synthétique et rapport accéléré marqués en tête ; `FORMAT.md` encadré « À lire avant tout résultat » |

Rapport de session `docs/rapports/P0-04.md` : présent, au format du modèle, véridique (93 tests, 98 au total, 80 mots et 11 entités, essai en temps réel d'environ 36 s, écarts et hors-périmètre déclarés). Seule nuance : il ne signale pas la sensibilité au temps du test de latence (m3).

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (m1) | `_LETTRE = [^\W\d_]` accepte les caractères numériques Unicode non décimaux (`²`, `½`, `Ⅻ`) comme des lettres, alors que `lettre` de l'EBNF = catégories L* ; le commentaire « toute lettre Unicode » est donc inexact. `20 m²` est accepté | `bench/reference.py:52-54` | Tester la catégorie Unicode (`unicodedata.category(c).startswith("L")`) ou exclure explicitement `\p{N}` ; ajouter les 3 cas aux tests |
| MINEUR (m2) | Les tours `NOTE` ne sont pas analysés selon `texte` de l'EBNF (seules les espaces sont contrôlées) : `NOTE: voir {nom\|X.` et `NOTE: voir: ici.` sont acceptés, alors que `tour = locuteur, ": ", texte, FIN` vaut aussi pour `NOTE` | `bench/reference.py:399-403` | Analyser `NOTE` avec `analyser_texte`, ou documenter l'écart (dans le module et `FORMAT.md` § 1) et le signaler au guide d'annotation |
| MINEUR (m3) | `test_latences_mesurees` est sensible à la charge : le banc tourne avec `acceleration=20`, donc 1 ms de retard de l'ordonnanceur compte pour 20 ms, et une pause de 15 ms fait sortir la latence de [250 ; 600] ms. Observé une fois (premier passage de `uv run pytest`, après `uv sync`) sur 34 passages : la CI peut virer au rouge par hasard | `tests/bench/test_banc.py:62`, `:108` | Accélération plus faible (par exemple 4) ou horloge simulée pour ce test, ou borne haute qui tienne compte de l'accélération |
| MINEUR (m4) | `FORMAT.md` cite `--config autre.toml` parmi les options d'`executer`, mais c'est une option globale : `python -m bench executer … --config x` échoue (`unrecognized arguments`) ; il faut `python -m bench --config x executer …` | `docs/resultats/banc-stt/FORMAT.md:68-69` (§ 2 étape 6) | Écrire la forme exacte de la commande |

### Fusion

- Garde-fous : verdict ACCEPTÉ ; CI à vérifier sur le commit de ce rapport ; `mergeable_state` clean avant le push ; tête inchangée depuis la recette à part ce rapport ; aucune recette 📱, aucune porte, aucun majeur, aucune tâche H-xx exigée avant fusion (H-01 et H-04 conditionnent P0-05, pas cette PR).
- Résultat : indiqué dans le commentaire de fusion de la PR et dans `ROADMAP.md`.

### Recette manuelle à faire par le fondateur avant fusion

- Aucune. À faire en `P0-05`, au poste, avec les clés : le test de fumée réel (`FORMAT.md` § 2 étape 5), l'essai de `solaria-3` chez Gladia et de 8 kHz chez Mistral.

### Remarques non bloquantes

- Les 4 mineurs peuvent être repris par une petite passe de correction ou au début de `P0-05` (m3 de préférence avant, pour une CI stable).
- `bench/` n'est vérifié par `mypy` qu'à la main (suite proposée par le développeur : l'ajouter à la CI).
- Le jeton temporaire de l'URL WebSocket de Gladia n'est jamais journalisé dans les chemins d'erreur prévus ; une erreur imprévue de la bibliothèque `websockets` qui citerait l'URL l'écrirait dans `sessions/*.json` (jeton de session à courte durée, pas la clé). À garder en tête en P0-05, les sorties restant hors du dépôt.
- La latence « premier mot » part de l'envoi du premier bloc de parole et inclut la durée du mot : défini ainsi dans `FORMAT.md` § 4.4, cohérent avec la mesure.
