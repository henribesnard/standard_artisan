## Rapport de recette — [P0-06] Kit de la matrice de renvoi d'appel (cycle 2)

**Verdict : ACCEPTÉ**

Commit recetté : `c3cb6ae` · Environnement : ☁️ · Date : 2026-12-04 06:55 UTC

PR : [#8](https://github.com/henribesnard/standard_artisan/pull/8) · Branche : `session/P0-06-kit-renvoi` · Fiche : [prompts/sessions/P0-06-kit-matrice-renvoi.md](../../prompts/sessions/P0-06-kit-matrice-renvoi.md) · Cycle précédent : [cycle 1](P0-06-recette-cycle-1.md)

Cycle 2 : un seul rapport de recette sur la branche (`P0-06-recette-cycle-1.md`), un seul commentaire de recette sur la PR, une ligne RECETTE-1 et une ligne CORR-1 dans le journal.

### Exécution

Session de documentation. Les tests sont lancés pour vérifier que la PR ne casse rien.

| Commande | Résultat |
| --- | --- |
| `uv sync --all-extras` | OK |
| `uv run pytest -q` | `6 passed in 0.03s` |
| `uv run pytest -m urgences -q --no-header` | `6 deselected`, code 0 (tolérance de P0-01, sans rapport avec cette PR) |
| `uv run ruff check .` | `All checks passed!` |
| `uv run ruff format --check .` | `84 files already formatted` |
| `uv run mypy src` | `Success: no issues found in 5 source files` |
| Contrôle des liens relatifs et des ancres (script local) sur `README.md`, `docs/TACHES_MANUELLES.md`, `docs/rapports/P0-06.md`, `docs/renvoi/*.md`, `docs/resultats/matrice-renvoi.md` | `liens cassés: 0` |
| Comptage des lignes de la grille (script local) | 10 tableaux (5 opérateurs × iPhone/Android), 14 lignes chacun : 1a, 1b, 2 à 7, 8a, 8b, 9 à 12 |
| CI GitHub sur `c3cb6ae` | `Lint, format, typage, tests` : success · `Tests des règles d'urgence` : success |
| `git merge-tree --write-tree origin/main HEAD` | Pas de conflit avec `main` (`18187f4`) à 06:51 UTC |

### Vérification des défauts du cycle 1

| Défaut | Verdict | Preuve |
| --- | --- | --- |
| M1 `##002#` et messagerie | **Corrigé** | `codes-operateurs.md` § 1 : un seul encadré (effacement de la messagerie comprise, rétablissement « souvent » mais « pas garanti », remèdes sourcés), cité par les § 2.1 à 2.5. `protocole-tests.md:33` interdit `##002#` en préparation ; `:32` fait noter le numéro de messagerie ; cas 12 (`:246-258`) annule avec `##61#`, 4 remèdes ordonnés. Les numéros 888/123/660/666 ont disparu (`grep` : 0). Statut de l'échec défini (`matrice-renvoi.md`, étape 2). Citation de Mon Réceptionniste revérifiée mot pour mot |
| M2 Deux règles | **Corrigé** | Une seule règle (`matrice-renvoi.md`, « Règle de décision pour la porte 0 », étapes 1 à 5) ; `protocole-tests.md:298-300` n'en garde qu'un lien. Délai conforme 12 ≤ D ≤ 33 s, non conforme sinon : pas de trou. « Partiel » défini (ligne 4 de l'étape 2), passage téléphone → opérateur défini (étape 3) |
| M3 Codes sans source | **Corrigé** | Tableau du § 1 sourcé sur 3GPP TS 22.030 V5.0.0 avec lien, § et date ; `#43#`, `*43#`, `*#43#` inclus. `**004*` SFR n'est plus attribué à Rappli : Mon Réceptionniste (`*004*`) et « non vérifié ». Synthèse du § 3 alignée sur le § 2 (Prixtel et NRJ Mobile « à confirmer ») |
| M4 MVNO sans grille | **Corrigé** | `matrice-renvoi.md:217-264` : tableaux iPhone et Android de 14 lignes |
| m1 Rapport inexact | Corrigé, avec un reste (voir m3 ci-dessous) | Date, P0-03, 6 MVNO et preuves corrigés |
| m2 Accents | Corrigé | `grep` des formes fautives : 0 |
| m3 Matériel | Corrigé | iOS 17+, Android 13+, 5 lignes et 4 ou 5 SIM dans le protocole, la liste et H-03 |
| m4 Dates et prix | Corrigé | « consulté le 2026-12-04 » + « page du … » partout ; prix marqués « à vérifier » |

### Critères d'acceptation

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | Au moins 4 opérateurs de réseau et 1 MVNO couverts, sur iOS et Android | **OK** | `codes-operateurs.md` § 2.1 à 2.4 (4 réseaux et leurs marques) et § 2.5 (6 MVNO, dont 2 sourcés) ; grille iPhone + Android pour les 5 (comptage ci-dessus) |
| 2 | Chaque code cité a une source et une date, ou la mention « non vérifié » | **OK** | § 1 : 3GPP TS 22.030 V5.0.0 consultée le 2026-12-04 ; chaque ligne des § 2.x a une source datée ou « non vérifié, à confirmer au test H-05 » (`*004*`, NRJ, délai Bouygues, chemins d'app). Contrôle web ci-dessous |
| 3 | La grille couvre tous les cas du protocole et se remplit sans interprétation | **OK** (mineur m1) | Les 14 cas du protocole sont dans chaque tableau ; valeurs à cocher définies, cas 12 « auto / manuelle / échec » défini. Deux imprécisions restent (m1, m2), sans effet sur le verdict d'un opérateur |
| 4 | La règle de décision de la porte 0 est écrite | **OK** | `matrice-renvoi.md`, étapes 1 à 5 ; seuil 3/4 conforme à `docs/ROADMAP.md:93` ; MVNO informatif |

**Recette spécifique de la fiche.**

- **Protocole suivi mentalement avec un iPhone :** préparation (`*#61#`, `*#67#`, `*#62#`, `*#21#`, `#43#`, `*#43#`) et cas 1a à 7, 9 à 12 se font au clavier de l'app Téléphone, sans menu de renvoi. Seuls 8a (VoLTE), 8b (appels Wi-Fi) et 9 (mode avion, Centre de contrôle) passent par des réglages qui existent sur iOS 17+. Le remède 1 du cas 12 (`**61*<numéro noté>**20#`) se compose aussi au clavier. Verdict : OK.
- **Codes et affirmations vérifiés contre leur source** (consultés par l'agent de recette le 2026-12-04) :
  1. **3GPP TS 22.030 V5.0.0** ([PDF](https://freecalypso.org/pub/GSM/ETSI/by_chapter/22.030-5.0.0.pdf)) : tableau B.1 = `21`, `67`, `61`, `62`, `002` (tous), `004` (tous conditionnels), `43` (signal d'appel) ; « T = No Reply Condition Timer (5-30 seconds) » ; annexe C : téléphonie = `11` ; document « ETSI TS 122 030 V5.0.0 (2002-06) ». **Conforme.**
  2. **Mon Réceptionniste** : donne `*004*NUMÉRO#` (une étoile) pour Orange, SFR, Bouygues ; « Notre essai Free n'a pas permis de valider 004 » ; « la messagerie opérateur se rétablit souvent automatiquement, mais ce n'est pas garanti par tous les contrats » ; remèdes « espace client » et « numéro technique au support » ; mise à jour du 10 août 2026. **Conforme** (le kit est même plus prudent que la source, qui dit avoir testé `*004*` sur de vraies lignes : il garde « non vérifié »).
  3. **Livebox News** (Orange) : « les forfaits bloqués et la Mobicarte […] ne proposent pas le renvoi d'appel » ; `##002#` cité ; « Le service est gratuit sur mobile » ; mis à jour le 26 octobre 2026. **Conforme.**
  4. **Assistance Free, article 1755** : destinations 01 à 05 et 09, 06 et 07 ; « Le renvoi d'appel vers votre messagerie vocale est gratuit et activé par défaut ». **Conforme.**
  5. **Rappli, Bouygues** : `*61*`, `*62*`, `*67*` ; 610 depuis le mobile, 06 60 61 06 10 depuis un autre téléphone ; messagerie : « appeler le 610 et de choisir 0, puis 1, puis 2 » ; `#002#` ; mise à jour du 7 octobre 2026. **Conforme.**
  6. **Accueil IA, Free** : `**004*number#` ; forfait 2 € : renvois décomptés des 2 h incluses puis 0,05 €/min ; chemin Mes options > Renvoi d'appel ; page du 27 juillet 2026. **Conforme.**

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Diff et 8 commits examinés : aucune clé, aucun jeton, aucune URL avec identifiants. Les seuls numéros complets (`+33612000123`, `0660660001`, `+33695600012`, `06 60 61 06 10`) sont des numéros de service publics d'opérateurs (messagerie, serveur vocal 610), cités par les sources. `.gitignore` et `.env.example` non touchés |
| Invariants produit concernés | OK / non concerné | Documentation seulement. Renvoi vers le 09 de la plateforme (invariant 5) ; aucun appel sortant, aucune divulgation, aucun SMS ni enregistrement |
| Périmètre respecté | OK | `docs/renvoi/` (3), `docs/resultats/matrice-renvoi.md`, `README.md`, `docs/TACHES_MANUELLES.md` (lignes H-03 et H-05 seulement), `docs/rapports/P0-06*.md` |
| README et ADR à jour | OK | P0-06 « ✅ Fusionnée » #8, lien vers le rapport (comme P-01, P-03, P-04) ; « Étape actuelle / suivante » cohérentes avec `main` après fusion. Aucun ADR attendu. Les lignes « Étape actuelle / suivante » sont aussi modifiées par #7 et #9 : la deuxième PR fusionnée aura un conflit à résoudre |
| Résultats simulés signalés | OK | « Aucun test réel effectué », sources secondaires, MVNO peu documentés : dit dans le rapport, la PR et les documents |

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (m1) | « Fonctionne = oui si le résultat attendu du cas est obtenu », or le résultat attendu des cas 1a et 1b inclut le délai (« après environ 20 s / 30 s »). La règle (étape 2, ligne 4) suppose qu'un cas 1a peut être « oui » avec un délai non conforme. Exemple : Orange à délai fixe de 20 s donnera 1b « non » à la lecture stricte alors que l'appel arrive au 09. Sans effet sur le verdict (D est pris au cas 1a), mais c'est une interprétation à faire | `matrice-renvoi.md:13` ; `protocole-tests.md:66,81` | Pour 1a, 1b, 8a, 8b, 10, 11 : « oui » = l'appel arrive au 09 ; le délai se note à part |
| MINEUR (m2) | État « en attente » du cas 12 (support pas encore joint) défini dans la règle mais absent des cases de la grille et du récapitulatif | `matrice-renvoi.md` (étape 2, définition « échec ») et lignes 12 des tableaux | Ajouter « ☐ en attente » ou dire où le noter |
| MINEUR (m3) | Restes d'avant CORR-1 dans le rapport et la liste d'achats : rapport « Acheter les SIM prépayées […] Budget estimé : 30-60 € » alors que la liste conseille des forfaits non bloqués pour 25 à 75 € ; rapport « `**004*` non documenté » pour Free alors que le kit dit « contradictoire » ; liste d'achats : Android « prix neuf 100 à 150 € » puis « Android d'occasion 50 à 100 € » dans le budget, et « SIM prépayée correspondante » | `docs/rapports/P0-06.md:42,62` ; `docs/renvoi/liste-achats.md:36,50,53` | Aligner |
| MINEUR (m4) | Chemin iPhone des appels Wi-Fi donné sous la forme d'avant iOS 18 (« Réglages > Téléphone »), alors que le § 1 de `codes-operateurs.md` donne « Réglages > Apps > Téléphone » pour iOS 18 | `protocole-tests.md:196` | Donner les deux chemins, comme au § 1 |

Total : 0 bloquant, 0 majeur, 4 mineurs. Les 4 majeurs et les 4 mineurs du cycle 1 sont corrigés ; aucune régression constatée.

### Fusion

- Garde-fous : verdict **ACCEPTÉ** · CI à vérifier sur le commit de ce rapport · conflit à revérifier (`mergeable`) au moment de la fusion · tête = `c3cb6ae` + ce rapport · aucune décision ni recette 📱 du fondateur en attente (H-05 se fait après la fusion).
- Résultat : voir le commentaire de la PR et le journal `ROADMAP.md` (ligne FUSION si la fusion a lieu).

### Recette manuelle à faire par le fondateur avant fusion

- Aucune. L'exécution du protocole au téléphone est la tâche H-05, qui suit la fusion.

### Remarques non bloquantes

- Le kit est désormais cohérent : une seule version de `##002#`, une seule règle, chaque code rattaché à une source vérifiable ou marqué « non vérifié ». La découverte « pas de renvoi sur Orange Mobicarte » est confirmée par la source et évite un achat inutile.
- Les mineurs m1 à m4 peuvent être repris par P1-11 ou par une petite session de documentation, ou par le fondateur pendant H-05.
