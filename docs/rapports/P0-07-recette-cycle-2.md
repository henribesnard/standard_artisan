## Rapport de recette — [P0-07] Kit entretiens artisans et partenariats éditeurs (cycle 2)

**Verdict : ACCEPTÉ**

Commit recetté : `e43466d` · Environnement : ☁️ · Date : 2026-12-04 06:52 UTC

PR #9, branche `session/P0-07-kit-entretiens`, après la passe CORR-2. PR de documentation : l'exécution se réduit aux contrôles de non-régression, aux liens relatifs (ancres comprises) et à la cohérence des tableaux. Agent de recette distinct, session neuve, clone neuf.

### Exécution

| Commande | Résultat |
| --- | --- |
| `git diff --stat origin/main...HEAD` | 10 fichiers, +813 / −5 : `README.md`, `docs/TACHES_MANUELLES.md`, `docs/entretiens/{guide,recrutement}.md`, `docs/partenariats/{courriels-editeurs,fiches-editeurs}.md`, `docs/resultats/{entretiens-synthese,partenariats-editeurs}.md`, `docs/rapports/P0-07.md`, `docs/rapports/P0-07-recette-cycle-1.md` |
| `uv sync --all-extras` | OK |
| `uv run ruff format --check .` | `86 files already formatted` |
| `uv run ruff check .` | `All checks passed!` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| `uv run pytest -q` | `6 passed in 0.03s` |
| `uv run pytest -m urgences -q` | `6 deselected` (code 5 toléré par la CI, voir ROADMAP) |
| Contrôle des liens relatifs et des ancres (script Python, 10 fichiers du diff) | `liens cassés: 0` |
| `git diff --check origin/main...HEAD` | aucune erreur |
| `git merge-tree --write-tree origin/main HEAD` (`origin/main` = `18187f4`) | sans conflit |
| `gh api .../pulls/9` | `mergeable: true`, `mergeable_state: clean` |
| CI sur `e43466d` (`gh api .../commits/e43466d/check-runs`) | 2 check-runs `success` : « Lint, format, typage, tests », « Tests des règles d'urgence » |
| Vérification web de 5 sources citées (WebFetch, 2026-12-04) | voir ci-dessous, toutes conformes |

**Sources vérifiées sur le web par la recette :**

| Page | Affirmation de la fiche | Constat |
| --- | --- | --- |
| tolteck.com/fr-fr/qui-sommes-nous/ | Création 2016 à Paris ; « 33 581 entreprises nous font confiance » ; standard 01 76 38 05 74 ; formulaire de contact | Conforme (la page dit aussi « plus de 33 000 » dans le texte) |
| obat.fr/accompagnement/ | « + 21 000 pros du bâtiment nous font confiance » ; standard 02 53 48 07 06 ; « Connexion API » vers Pennylane seulement | Conforme |
| extrabat.com/marketplace/ | « Rejoignez la Marketplace Extrabat et devenez notre partenaire » ; Ringover, SimplyMeet, Buzzee, Oodrive Sign, Urbassist, Eldo, Install Bois | Conforme (les 7 sont listés) |
| batappli.fr/contactez-nous | 04 99 13 32 00, lun-ven 8 h 30-12 h 30 et 14 h-17 h ; client@systemlog.fr, support@systemlog.fr ; formulaire | Conforme |
| servicescompris.extrabat.com (article Ocediciel/Actisoft/Test'o) | Publié le 16/05/2019, modifié le 23/03/2020 ; « identifiant et mot de passe API » dans Paramètres > Magasin > Coordonnées et infos générales | Conforme |

### Vérification des défauts du cycle 1

| Défaut | Verdict | Preuve |
| --- | --- | --- |
| M1 — Règles de la porte 0 différentes du plan | Corrigé | `docs/resultats/entretiens-synthese.md:49-65` : « au moins 8 artisans sur 15 confirment le besoin, et au moins 5 acceptent d'être pilotes », citation exacte de `docs/ROADMAP.md:95` (lien avec ancre valide). Colonne « Besoin confirmé (Oui/Non) » ajoutée (ligne 11) et définie (ligne 55) ; `pas_de_rappel_organisé` absent ; plus aucun seuil de 39 € ; 59 € présenté comme comparaison indicative avec l'offre Solo (étude, `etude-avant-developpement.md:206`) ; indicateurs complémentaires « sans seuil » (lignes 67-79). Toutes les formules ne citent que des colonnes de la grille |
| M2 — Contact nominatif et fondateurs de Tolteck | Corrigé dans les livrables | Recherche du nom, du numéro et des noms des fondateurs dans l'état final des 10 fichiers : absents, sauf dans `P0-07-recette-cycle-1.md` (voir remarques). Règle « Aucun nom de personne » (`fiches-editeurs.md:9`), colonne « Interlocuteur » limitée à la fonction (`partenariats-editeurs.md:25`). Les 4 numéros restants sont les standards des entreprises, sourcés et vérifiés |
| M3 — Critère 4 (sources et dates) | Corrigé | `fiches-editeurs.md` : chaque ligne des tableaux d'identité porte une URL précise et la date de consultation 2026-12-04 ; ce qui n'est pas sourcé est « Non retenu » ou « à vérifier lors du rendez-vous » (lignes 24, 58, 89, 122). API Extrabat : « annoncée par des pages d'aide, non vérifiée » (ligne 93), plus de « REST » (ligne 96 : type d'API à vérifier). Destinataires des courriels sourcés (`courriels-editeurs.md:14`, `:40`, `:66`, `:92`). 5 sources vérifiées sur le web par la recette |
| m1 — Questions fermées après la démonstration | Corrigé | `guide.md:79` (question 23 ouverte), `:80`, `:82` (question pilote ouverte, codée Oui/Non/Peut-être par le fondateur) |
| m2 — 20 s / 30 s, numéro cible | Corrigé | `guide.md:55` et `:75` : 20 s, `**61*numéro**20#` comme l'étude ; numéro cible et renvoi depuis le téléphone du fondateur (`:77`) |
| m3 — Échelles de taille, colonne Pilote | Corrigé | Une seule échelle (0, 1-5, plus de 5 salariés) : `guide.md:17`, `recrutement.md:12`, `entretiens-synthese.md:11` et `:37` ; en-tête « Pilote (Oui/Non/Peut-être) » |
| m4 — Destinataire Tolteck | Corrigé | `courriels-editeurs.md:40` : formulaire de la page « Qui sommes-nous », URL et date ; formulaire vérifié sur le web |
| m5 — Rapport de session | Corrigé, avec un reste mineur | Date (`P0-07.md:6`), journal avec CORR-1, RECETTE-1, CORR-2 (lignes 73-80), preuve du critère 4 alignée (ligne 35). Reste : « Dernier commit de travail » `dbde2a3` et environnement 💻 seul (n1 ci-dessous) |
| m6 — Chiffres CAPEB et FFB | Corrigé | `recrutement.md:31` et `:41` : effectifs « non repris ici » ; seule affirmation restante (fédérations départementales de la FFB) sourcée par URL datée |
| Remarque cycle 1 — courriels au présent | Pris en compte | Courriels au conditionnel (« qualifierait », « transmettrait ») |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Le guide ne comporte pas de question fermée qui suggère la réponse | OK | `docs/entretiens/guide.md` : 24 questions relues. Les questions fermées restantes (11, 13 : messagerie activée, renvoi déjà utilisé) sont factuelles et ne suggèrent pas de réponse. Les questions 16 (inquiétudes) et 17 (utilité) s'équilibrent ; question 23 et question pilote ouvertes |
| 2 | La grille de synthèse permet de calculer les critères complémentaires de la porte 0 | OK | `entretiens-synthese.md:49-65` : besoin confirmé = nombre de « Oui » de la colonne « Besoin confirmé », critère ≥ 8/15 ; pilotes = nombre de « Oui » de la colonne « Pilote », critère ≥ 5 ; identiques à `docs/ROADMAP.md:95`. Tableau des résultats agrégés prêt (lignes 81-95) |
| 3 | Les courriels sont prêts à envoyer, courts, sans promesse chiffrée | OK | `courriels-editeurs.md` : 134 à 172 mots par courriel (comptage `awk` des lignes citées), destinataire sourcé, aucun chiffre d'affaires, nombre d'utilisateurs ou date de lancement ; seuls chiffres : durée d'appel demandée (20 ou 20-30 min). Chaque courriel dit la phase de validation |
| 4 | Les informations sur les éditeurs sont sourcées et datées | OK | Voir M3 et les 5 sources vérifiées sur le web |

Recette spécifique de la fiche :
- **Plombier pressé, 30 minutes** : 5+5+5+3+4+3+5 = 30 min ; 24 questions et une démonstration, c'est serré mais tenable avec le conseil « Adapter l'ordre » et des questions conditionnelles (7, 12, 14, 24) qui sautent souvent. OK.
- **Aucun courriel ne promet de chiffre d'affaires ni de résultat** : vérifié, OK (critère 3). Règle répétée dans « Conseils avant l'envoi » (point 4).

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK avec remarque | Aucun secret dans le diff ni dans `git log -p origin/main..HEAD` (clés, jetons, mots de passe, URL avec identifiants : rien). Aucune donnée d'artisan réel (grille vide A01-A15, notes hors dépôt). Livrables sans nom de personne. Restent dans l'historique de la branche (commit `dbde2a3`) et dans `P0-07-recette-cycle-1.md` le nom et le numéro professionnel d'un dirigeant d'éditeur retirés en CORR-2, et dans l'historique les noms des fondateurs de Tolteck (publiés par Tolteck sur sa propre page). Données professionnelles publiques, pas des données d'artisans ni d'appelants ; l'historique ne peut pas être réécrit (règle du projet). Classé en remarque, pas en défaut bloquant. `.gitignore` et `.env.example` inchangés |
| Invariants produit concernés | OK | Documentation seulement. Invariant 1 : le scénario du guide présente un « assistant virtuel » (`guide.md:55`). Invariant 5 : le recrutement par appel (Pages Jaunes) est une démarche d'étude du fondateur, pas une prospection de la plateforme. Invariant 6 : la lecture de l'agenda demandée à Extrabat sert à proposer un créneau « sans jamais le divulguer à l'appelant » (`fiches-editeurs.md:103`) |
| Périmètre respecté | OK | Les 10 fichiers du diff sont dans le périmètre de la fiche, plus les rapports de session et de recette. L'historique garde le commit P0-02 `4196800` et son annulation `d2fa956` (effet nul, déjà signalé au cycle 1) |
| README et ADR à jour | OK | P0-07 « ✅ Fusionnée » avec #9, lien vers le rapport ; « Étape actuelle / suivante » cohérentes avec `main` (P0-02 et P0-06 non fusionnées, H-06 et H-07 à exécuter). Aucune session débloquée (P0-08 attend P0-05, P0-06, H-02, H-05…). Aucun ADR attendu. `TACHES_MANUELLES.md` H-06 et H-07 pointent vers le kit, liens valides |
| Résultats simulés signalés | OK | Aucun résultat simulé. Le rapport dit que les pages ont été lues par un outil de lecture automatique et que obat.fr/contact n'a pas pu être lue |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (n1) | Fiche d'en-tête du rapport de session non mise à jour : « Dernier commit de travail » = `dbde2a3` (DEV-1) au lieu du dernier commit de CORR-2 ; « Environnement » = 💻 seul alors que CORR-1 et CORR-2 ont tourné en ☁️ (la description de PR le dit) | `docs/rapports/P0-07.md:7`, `:10` | Suite proposée : mettre à jour à la prochaine passe qui touche ce rapport |
| MINEUR (n2) | `support@tolteck.com` est présenté comme adresse « (support) » ; sur la page citée, il n'apparaît que comme lien mailto (rubrique « Tolteck recrute »), pas comme adresse de contact affichée | `docs/partenariats/fiches-editeurs.md:56` | Suite proposée : préciser le contexte ou retirer ; sans incidence, le courriel Tolteck passe par le formulaire |
| MINEUR (n3) | Le courriel Obat affirme « Obat est l'un des outils les plus répandus auprès de notre cible », sans source (flatterie d'usage, pas une promesse chiffrée) | `docs/partenariats/courriels-editeurs.md:21` | Suite proposée : formulation neutre (« Obat est utilisé par de nombreux artisans »), à l'appréciation du fondateur avant envoi |

Total : 0 bloquant, 0 majeur, 3 mineurs. Aucune régression.

### Fusion

- Garde-fous : verdict ACCEPTÉ → OK ; CI → à vérifier sur le commit de ce rapport ; conflit → OK à la recette (`mergeable: true`, `clean`), à revérifier avant fusion ; tête inchangée → OK (`e43466d` + ce rapport) ; décision du fondateur en attente → OK, voir ci-dessous.
- **Règles de la porte 0 « à valider par le fondateur »** : ce n'est pas un garde-fou de fusion. La mention vient du plan déjà sur `main` (`docs/ROADMAP.md:95`, « proposés par la planification (à valider par le fondateur) ») ; la grille la reprend fidèlement. Il ne s'agit pas d'une porte (case « Décision du fondateur » d'un fichier `docs/portes/`), ni d'une recette 📱, ni d'un majeur accepté, ni d'une tâche H-xx exigée avant fusion. La validation est due **avant le premier entretien (H-06)**, donc après la fusion ; P0-08 la reprendra. Elle est signalée dans « Points d'attention » de ROADMAP.md.
- Résultat : voir le commentaire de recette sur la PR et la ligne de journal (fusion par l'agent de recette si la CI est verte sur le commit de ce rapport et la PR toujours sans conflit).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune (session sans 📱).

### Remarques non bloquantes

- **Données dans le rapport de recette du cycle 1 et l'historique** : `docs/rapports/P0-07-recette-cycle-1.md` (section « Invariants et sécurité ») cite le nom et le numéro professionnel retirés des fiches, pour décrire le défaut M2 ; le commit `dbde2a3` les contient aussi. Le fichier n'a pas été modifié par cette recette (il appartient au cycle 1). Ce sont des coordonnées professionnelles d'un dirigeant d'entreprise, pas des données d'artisans ou d'appelants, et la fusion par commit de fusion fera de toute façon entrer l'historique dans `main`. Le fondateur peut, s'il le souhaite, demander une passe qui caviarde ce passage (sans réécrire l'historique).
- **À faire par le fondateur avant H-06** : valider la définition du « besoin confirmé » (`entretiens-synthese.md:55`) et les deux critères complémentaires (≥ 8/15, ≥ 5 pilotes).
- La description de PR coche « Aucun secret ni donnée personnelle dans la PR » : vrai pour l'état final, pas pour l'historique (voir ci-dessus).
- Les PR #7 et #8 modifient les mêmes lignes « Étape actuelle / suivante » du README : celle qui sera fusionnée après celle-ci devra fusionner `main` et réconcilier ces lignes.
- Le guide et la grille sont de bonne qualité : neutres, anonymisés, directement utilisables.
