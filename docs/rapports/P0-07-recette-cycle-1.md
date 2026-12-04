## Rapport de recette — [P0-07] Kit entretiens artisans et partenariats éditeurs (cycle 1)

**Verdict : À CORRIGER**

Commit recetté : `fdaeb77` · Environnement : ☁️ · Date : 2026-12-04 06:27 UTC

PR #9, branche `session/P0-07-kit-entretiens`. PR de documentation : l'exécution se réduit aux contrôles de non-régression, aux liens relatifs et à la cohérence des tableaux.

### Exécution

| Commande | Résultat |
| --- | --- |
| `git diff --stat main...HEAD` | 9 fichiers, +710 / −5 : `README.md`, `docs/TACHES_MANUELLES.md`, `docs/entretiens/{guide,recrutement}.md`, `docs/partenariats/{courriels-editeurs,fiches-editeurs}.md`, `docs/resultats/{entretiens-synthese,partenariats-editeurs}.md`, `docs/rapports/P0-07.md` |
| `uv sync --all-extras` | OK |
| `uv run ruff format --check .` | `85 files already formatted` |
| `uv run ruff check .` | `All checks passed!` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `uv run pytest` | `6 passed in 0.03s` |
| `uv run pytest -m urgences --no-header -q` | `6 deselected`, code 5 (toléré par la CI, voir ROADMAP) |
| Contrôle des liens relatifs (script Python sur les 9 fichiers) | `liens cassés: 0` |
| `git diff --check main...HEAD` | aucune erreur d'espaces |
| Fusion simulée de la branche sur `origin/main` (`1fba206`) | sans conflit |
| Puis fusion simulée de #8 et de #7 par-dessus | conflits attendus sur `README.md` et `docs/TACHES_MANUELLES.md` (déjà signalés dans ROADMAP, à traiter par la PR fusionnée en second) |
| CI GitHub sur `fdaeb77` (`gh api .../commits/fdaeb77/check-runs`) | 2 check-runs `success` : « Lint, format, typage, tests », « Tests des règles d'urgence » |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Le guide ne comporte pas de question fermée qui suggère la réponse | OK avec réserve | `docs/entretiens/guide.md` : questions 1 à 22 ouvertes et neutres ; les questions 16 (inquiétudes) et 17 (utilité) s'équilibrent. Réserve : la question 23 (« vous semble-t-il faisable au quotidien ? », ligne 77), posée juste après une démonstration du fondateur, est fermée et appelle un « oui » (mineur m1) |
| 2 | La grille de synthèse permet de calculer les critères complémentaires de la porte 0 | **KO** | Les colonnes demandées par la fiche sont toutes présentes (ligne 11). Mais les règles de calcul ne sont pas celles du plan : `docs/ROADMAP.md:95` fixe « au moins 8 artisans sur 15 confirment le besoin, et au moins 5 acceptent d'être pilotes » ; la grille exige 10/15 (`entretiens-synthese.md:54`). La formule du besoin utilise `pas_de_rappel_organisé` (ligne 58), qui n'est pas une colonne de la grille. Un seuil de prix « ≥ 39 €/mois pour la viabilité économique » (lignes 71 et 84) est introduit sans source et contredit l'étude (offre Solo à 59 €, `docs/etude/etude-avant-developpement.md:206`). Défaut M1 |
| 3 | Les courriels sont prêts à envoyer, courts, sans promesse chiffrée | OK avec réserve | `docs/partenariats/courriels-editeurs.md` : relu courriel par courriel, aucun chiffre d'affaires, aucun nombre d'utilisateurs, aucune date de lancement, aucun résultat promis ; seuls chiffres : durée d'appel demandée (20 ou 20-30 min). Chaque courriel dit la phase de validation. Réserve : le destinataire Tolteck renvoie à « l'adresse trouvée (voir fiche) » alors que la fiche ne donne aucune adresse (ligne 40, mineur m4) |
| 4 | Les informations sur les éditeurs sont sourcées et datées | **KO** | `docs/partenariats/fiches-editeurs.md` : les sources sont des noms de domaine sans page (« foxeet.fr, independant.io »), avec une date globale « 12/2026 ». Les tableaux d'identité (siège, création, effectif, clients revendiqués, contacts, adresses électroniques reprises comme destinataires des courriels) n'ont aucune source. L'API Extrabat est qualifiée « documentée » (ligne 116) et « REST » (ligne 162) alors que le rapport de session reconnaît que la documentation n'a pas été lue. Défaut M3 |

Recette spécifique de la fiche :
- **Plombier pressé, 30 minutes** : le minutage tient sur le papier (5+5+5+3+4+3+5 = 30), mais 24 questions plus une démonstration avec appel de test en 30 minutes est serré ; le conseil « Adapter l'ordre » et la discipline sur les relances sont nécessaires. Acceptable, voir remarques.
- **Aucun courriel ne promet de chiffre d'affaires ni de résultat** : vérifié, OK (critère 3).

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | **KO** | Aucun secret (recherche de clés, jetons, mots de passe, URL avec identifiants sur `git log -p main..HEAD` : rien). Aucune donnée d'artisan réel : la grille est vide (codes A01 à A15), les notes restent hors dépôt (`guide.md:9`, `entretiens-synthese.md:5`). **Mais** `fiches-editeurs.md:58` donne le nom d'une personne physique avec un numéro (« Paul Danjou (directeur) · 01 76 44 05 14 ») et la ligne 54 les noms des fondateurs de Tolteck, sans aucune source. La fiche demandait des « contacts publics » : un contact nominatif non sourcé n'en est pas un. Défaut M2. Le seul numéro mobile de l'historique (`06 12 34 56 78`) est l'exemple fictif des spécifications P0-02, ajouté puis annulé dans la branche (`4196800`, `d2fa956`) |
| Invariants produit concernés | OK | Documentation seulement. Invariant 5 : le recrutement par appels (Pages Jaunes) est une démarche d'étude du fondateur, pas une prospection par la plateforme. Invariant 6 : la « lecture de l'agenda » demandée aux éditeurs sert à proposer un créneau, sans divulguer l'agenda. Invariant 1 : le scénario du guide présente bien un « assistant virtuel » |
| Périmètre respecté | OK | Les 9 fichiers du diff sont dans le périmètre de la fiche (plus le rapport, toujours autorisé). L'historique de la PR contient un commit P0-02 et son annulation (net nul sur `docs/specs/`, sans incidence sur #7 dont les commits sont distincts) |
| README et ADR à jour | OK | P0-07 « ✅ Fusionnée » avec #9, « Étape actuelle / suivante » cohérentes avec `main` (P0-02 et P0-06 encore à fusionner, H-06 et H-07 à exécuter). Aucune session débloquée (P0-08 attend d'autres dépendances). Aucun ADR attendu. `TACHES_MANUELLES.md` H-06 et H-07 pointent vers le kit (liens valides) |
| Résultats simulés signalés | OK avec réserve | Aucun résultat simulé. Le rapport signale que les fiches viennent de recherches web non approfondies, mais affirme à tort que « chaque fiche indique les sources » (m5) |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MAJEUR (M1) | Les règles de la porte 0 ne sont pas celles du plan : besoin confirmé à 10/15 au lieu de 8/15 ; formule fondée sur une variable absente de la grille (`pas_de_rappel_organisé`) ; seuil de prix de 39 €/mois inventé et contraire à l'étude (Solo 59 €) ; seuils supplémentaires (diversité des pilotes, intérêt ≥ 50 %) présentés comme critères sans validation du fondateur | `docs/resultats/entretiens-synthese.md:54-58`, `:62-66`, `:71`, `:84` | Reprendre exactement les critères de `docs/ROADMAP.md:95` (≥ 8/15 besoin confirmé, ≥ 5 pilotes) ; ajouter à la grille une colonne qui porte la définition du besoin (par ex. « Rappel organisé O/N ») ou définir le besoin sur des colonnes existantes ; retirer le seuil de 39 € ou le marquer « indicatif » en le reliant à la grille de prix de l'étude ; présenter les autres seuils comme indicatifs |
| MAJEUR (M2) | Contact nominatif d'une personne physique (nom, fonction, téléphone) et noms des fondateurs de Tolteck, sans source | `docs/partenariats/fiches-editeurs.md:54`, `:58` | Retirer les noms ; ne garder que des canaux publics de l'entreprise (formulaire, standard, adresse générique), chacun avec sa source |
| MAJEUR (M3) | Critère 4 non atteint : sources réduites à des noms de domaine, date globale, faits d'identité et contacts non sourcés, API Extrabat dite « documentée » et « REST » sans preuve | `docs/partenariats/fiches-editeurs.md` (tableaux d'identité des 4 fiches, lignes 25, 99-103, 116, 162) | Pour chaque fait retenu : URL de la page et date de consultation ; retirer ce qui n'est pas sourcé ; écrire « API annoncée (non vérifiée) » pour Extrabat tant que la documentation n'a pas été lue ; sourcer les adresses de destination des courriels |
| MINEUR (m1) | Question 23 fermée et orientée après la démonstration ; question pilote et question 24 fermées | `docs/entretiens/guide.md:77-82` | Formuler en ouvert, par ex. « Qu'est-ce qui vous paraît simple ou compliqué dans cette manipulation ? » |
| MINEUR (m2) | Le scénario annonce 20 s de sonnerie, la démonstration règle 30 s (`**30#`) ; l'étude donne `**61*N°**20#`. Le numéro cible de la démonstration n'est pas précisé (le 09 dépend de H-02) | `docs/entretiens/guide.md:55`, `:75` | Aligner sur 20 s (ou expliquer l'écart) et indiquer vers quel numéro renvoyer pendant la démonstration |
| MINEUR (m3) | Catégories de taille incohérentes entre recrutement (salariés : 0, 1-5, >5) et grille (personnes : 1, 2-5, 6-10, 10+) ; colonne « Pilote (O/N) » alors que la légende admet « Peut-être » | `docs/entretiens/recrutement.md:12`, `docs/resultats/entretiens-synthese.md:11`, `:35`, `:43` | Une seule échelle de taille ; en-tête « Pilote (Oui/Non/Peut-être) » |
| MINEUR (m4) | Courriel Tolteck : « l'adresse trouvée (voir fiche) », alors que la fiche n'en donne aucune | `docs/partenariats/courriels-editeurs.md:40` | Indiquer le canal réel (formulaire) ou une adresse sourcée |
| MINEUR (m5) | Rapport de session : date 2026-12-03 alors que la passe DEV-1 est consignée le 2026-12-04 05:39 ; journal sans la passe CORR-1 ; la preuve du critère 4 surestime le sourçage | `docs/rapports/P0-07.md:7`, `:31`, `:66-69` | Corriger la date, ajouter CORR-1 au journal, aligner la preuve du critère 4 sur l'état réel |
| MINEUR (m6) | Chiffres CAPEB (62 000) et FFB (50 000 / 35 000 / 96) sans source | `docs/entretiens/recrutement.md:31`, `:41` | Sourcer ou retirer |

Total : 0 bloquant, 3 majeurs, 6 mineurs.

### Fusion

- Garde-fous : verdict À CORRIGER → **KO**. Les autres garde-fous ne sont pas évalués pour la fusion.
- Résultat : **non fusionnée**. Prochaine action : passe CORR-2 avec `prompts/recette/CORRECTION.md`, puis recette cycle 2. Si #8 ou #7 est fusionnée entre-temps, la correction devra aussi fusionner `main` dans la branche (conflit attendu sur `README.md`, et sur `docs/TACHES_MANUELLES.md` pour #7).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune (session sans 📱). Les tâches H-06 et H-07 se font après la fusion.

### Remarques non bloquantes

- Le guide est bien construit (pas de vente, verbatims, silences) et la grille est réellement anonymisée ; l'essentiel du kit est utilisable.
- Les courriels décrivent le produit au présent (« notre assistant vocal qualifie… ») alors qu'il n'existe pas encore ; ils le compensent en disant la phase de validation. Une formulation au conditionnel serait plus juste.
- 30 minutes pour 24 questions et une démonstration avec appel de test : prévoir de sauter les questions 7, 12 et 14 si l'artisan est pressé.
- L'historique de la PR garde le commit P0-02 `4196800` et son annulation `d2fa956` ; une fusion par commit de fusion les fera entrer dans l'historique de `main`, sans effet sur le contenu.
