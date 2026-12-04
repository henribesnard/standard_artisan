# ROADMAP — état réel du projet et journal des passes

Ce fichier est **la source de vérité en temps réel** du projet, quel que soit l'état des branches et des PR. Il est tenu par **chaque agent, à chaque passe** (développement, recette, correction), selon la règle « Journal de suivi » de [CLAUDE.md](CLAUDE.md). Il est mis à jour **directement sur `main`**, par un commit qui ne touche que ce fichier.

- Le **plan** (phases, portes, dépendances prévues) est dans [docs/ROADMAP.md](docs/ROADMAP.md).
- Le **tableau de bord du README** décrit l'état de `main` après chaque fusion.
- Ce fichier décrit ce qui se passe **maintenant**, y compris le travail sur des branches non fusionnées.

Heures en UTC.

---

## 1. État actuel

*Dernière mise à jour : 2026-12-04 06:58 UTC, par l'agent de correction · ☁️ (annonce de CORR-3 de P0-02, PR #7).*

### Sessions en vol (branche ou PR non fusionnée)

| Session | Branche | Passe en cours | Prochaine action |
| --- | --- | --- | --- |
| P0-02 Spécifications fonctionnelles et scripts d'appel | `session/P0-02-specifications` | 🚧 CORR-3 en cours (depuis 06:58) : correction de la revue sécurité indépendante des scripts d'urgence (NON CONFORME : 2 bloquants, 4 majeurs, 6 mineurs, `docs/rapports/P0-02-revue-securite-urgences.md`) | Fin de CORR-3, puis RECETTE-2 avec `prompts/recette/RECETTE.md` (PR #7) |
| P0-06 Kit de la matrice de renvoi d'appel | `session/P0-06-kit-renvoi` | 🔍 RECETTE-2 : ACCEPTÉ (0 bloquant, 0 majeur, 4 mineurs), tête `17809c9`, CI verte ; **non fusionnée : conflit** (README.md, docs/TACHES_MANUELLES.md) depuis la fusion de #9 | Fusion de `main` dans la branche (CORR-2, conflits seulement), puis fusion par le fondateur (PR #8) |

### Sessions fusionnées dans `main`

| Session | PR | Fusionnée le | Passes |
| --- | --- | --- | --- |
| P-00 Planification des sessions | #1 | 2026-12-03 14:04 | DEV-1, RECETTE-1 (À CORRIGER), CORR-1, RECETTE-2 (ACCEPTÉ), CORR-2 |
| P-01 Rapports de fin de session et démarrage au poste | #2 | 2026-12-03 14:26 | DEV-1, RECETTE-1 (ACCEPTÉ avec mineurs), CORR-1 |
| P0-01 Socle du dépôt et choix techniques | #3 | 2026-12-03 16:44 | DEV-1, RECETTE-1 (À CORRIGER), CORR-1, RECETTE-2 (ACCEPTÉ) |
| P-02 Journal de suivi commun (ROADMAP.md) et fusion par l'agent de recette | #4 | 2026-12-03 16:54 | DEV-1, RECETTE-1 (À CORRIGER), CORR-1, RECETTE-2 (À CORRIGER), CORR-2, RECETTE-3 (ACCEPTÉ, fusion par l'agent de recette) |
| P-03 Ordre de réconciliation du journal et droits de la recette | #5 | 2026-12-03 16:58 | DEV-1, RECETTE-1 (ACCEPTÉ), fusion par l'agent de recette |
| P-04 Dossier .claude ignoré et vérification du dépôt propre | #6 | 2026-12-03 20:18 | DEV-1, RECETTE-1 (ACCEPTÉ, 1 mineur), fusion par l'agent de recette |
| P0-07 Kit entretiens artisans et partenariats éditeurs | #9 | 2026-12-04 06:53 | DEV-1, CORR-1, RECETTE-1 (À CORRIGER), CORR-2, RECETTE-2 (ACCEPTÉ, fusion par l'agent de recette) |

### Prêtes à lancer

Aucune pour l'instant. `P0-03` sera prête à la fusion de P0-02 (#7) ; `P0-04` attend P0-03.

### Tâches du fondateur en attente

| Tâche | État connu |
| --- | --- |
| Branche par défaut GitHub = `main` | Fait (vérifié le 2026-12-03 16:38) |
| H-02 Commander le numéro 09 + trunk SIP (chemin critique) | Non signalé comme fait |
| H-01 Comptes Gladia et Deepgram | Non signalé comme fait |
| H-03 Cartes SIM de test | Non signalé comme fait |

### Points d'attention

- **Sessions cloud : entrées en commentaire.** Les entrées des PR #4, #5 et #6 ont été reportées. Les prochaines sessions cloud laisseront un commentaire « Entrée de suivi » sur leur PR, à réconcilier après fusion ou au moins une fois par jour de travail.

- **Job CI `tests-urgences` toléré à vide.** P0-01 accepte le code 5 de pytest (aucun test collecté) : `|| [ $? -eq 5 ]` dans `.github/workflows/ci.yml`. P1-05 **doit retirer cette tolérance** quand elle ajoute les tests d'urgence, sinon le job ne bloquera jamais (consigne ajoutée dans la fiche P1-05).
- Les PR #1 et #2 ont été fusionnées par un commit de fusion, pas en squash comme le prévoit [docs/PROCESSUS.md](docs/PROCESSUS.md). Les deux modes conviennent ; le journal ci-dessous fait foi pour l'historique.
- **Fusion par l'agent de recette** (décision du fondateur du 2026-12-03, introduite par P-02, en vigueur après la fusion de #4) : verdict ACCEPTÉ et garde-fous remplis (CI verte, pas de conflit, tête inchangée, aucune décision ou recette 📱 du fondateur en attente), sinon le fondateur fusionne. Voir [docs/PROCESSUS.md § 5](docs/PROCESSUS.md).
- **Suite mineure de P-04** : clarifier dans CLAUDE.md étape 0 que les fichiers non suivis non ignorés sont visibles avec `git status --porcelain`, car `--untracked-files=no` ne les affiche pas.
- Codex (bot de revue GitHub) échoue sur chaque PR, quota atteint. Sans incidence : la recette officielle est celle de l'agent distinct.
- **P0-02 CORR-2 : scripts d'urgence corrigés, à vérifier.** Cinq scripts (gaz, CO, incendie, électrique, électrisation) réécrits sur des sources officielles datées (service-public.gouv.fr F33954, Santé publique France, info.gouv.fr, GRDF, INRS, Enedis) ; `urgences.yaml` v2 sans mot isolé ambigu, avec priorités, exclusions et 55 cas de test pour P1-05. Avant RECETTE-2 : **vérification sécurité indépendante** des scripts (ordre des consignes, « Raccrochez maintenant », priorité gaz > incendie > CO > électrisation > électrique). H-06/H-07 de `TACHES_MANUELLES.md` repris de `main`.
- **P0-07 fusionnée (PR #9, 2026-12-04 06:53).** Le fondateur peut lancer H-06 (entretiens) et H-07 (courriels éditeurs). **Avant le premier entretien**, il valide la définition du « besoin confirmé » (`docs/resultats/entretiens-synthese.md`) et les deux critères complémentaires de la porte 0 (≥ 8/15 besoin confirmé, ≥ 5 pilotes, `docs/ROADMAP.md`). Le rapport de recette cycle 1 et l'historique gardent le nom et le numéro professionnel d'un dirigeant d'éditeur retirés des fiches : à caviarder par une passe dédiée si le fondateur le souhaite (sans réécrire l'historique). 3 mineurs laissés en suites (en-tête du rapport P0-07, contexte de support@tolteck.com, phrase « l'un des outils les plus répandus » du courriel Obat).
- **Confusion de branches P0-02 / P0-07.** Trois sessions parallèles (P0-02, P0-06, P0-07) ont tourné en même temps sur le même poste. P0-07 a commité sur une branche qui a servi à créer la PR #7 par erreur. P0-02 a récupéré la PR #7 en recréant sa branche proprement. Nettoyé le 2026-12-04 (CORR-1) : le commit P0-06 a été annulé sur la branche P0-02 (revert `e42e185`), le rapport P0-02 retiré de la branche P0-07 et son README repris de `main`. P0-07 a sa propre PR #9. Les PR #7, #8 et #9 modifient les mêmes lignes du README (« Étape actuelle / suivante ») : après chaque fusion, la suivante demande une fusion de `main` dans sa branche (passe CORR) avant sa recette. **#9 est fusionnée** : #7 et #8 doivent maintenant fusionner `main` dans leur branche si GitHub les signale en conflit.
- **P0-06 RECETTE-2 (PR #8) : ACCEPTÉ, fusion bloquée par un conflit.** Corrections du cycle 1 vérifiées, 6 sources contrôlées sur le web (3GPP TS 22.030, Mon Réceptionniste, Livebox News, Assistance Free, Rappli, Accueil IA). La fusion de #9 à 06:53 a mis #8 en conflit sur `README.md` et `docs/TACHES_MANUELLES.md` : prochaine action, fusion de `main` dans `session/P0-06-kit-renvoi` (résolution des seuls conflits), CI verte, puis fusion par le fondateur. 4 mineurs en suites (définition de « oui » aux cas 1a/1b, état « en attente » du cas 12, restes du rapport et de la liste d'achats, chemin iOS 18 des appels Wi-Fi). Le fondateur ne doit pas acheter de SIM avant la fusion (la liste d'achats n'est pas encore sur `main`, et H-03 y parle encore de SIM prépayées ; or Orange Mobicarte n'offre pas le renvoi).

---

## 2. Journal des passes

Une ligne par passe, **ajoutée en bas**, jamais modifiée ensuite (sauf faute de frappe). Types de passe : `DEV-n` (développement initial ou reprise), `RECETTE-n` (recette du cycle n), `CORR-n` (correction après la recette n), `FUSION` (fusion dans `main`), `BLOCAGE` (arrêt sur un prérequis manquant).

| Date (UTC) | Session | Passe | Acteur · env. | Commit | PR | Résultat | Récap | Rapport |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-03 13:25 | P-00 | DEV-1 | Agent dev · ☁️ | `c653bf9` | #1 | Livré | Planification : README tableau de bord, 22 prompts de session (P0-01 à P1-14), processus de recette, environnements et clés, 15 tâches manuelles | [P-00](docs/rapports/P-00.md) |
| 2026-12-03 13:28 | P-00 | RECETTE-1 | Agent de recette · ☁️ | `c653bf9` | #1 | À CORRIGER | 1 majeur (P1-07 supposait le dialogue sans en dépendre), 9 mineurs | [cycle 1](docs/rapports/P-00-recette-cycle-1.md) |
| 2026-12-03 13:29 | P-00 | CORR-1 | Agent dev · ☁️ | `726cd81` | #1 | Corrigé | P1-07 réduit à `proposer_creneaux`, intégration dans P1-06 ; dépendances H-xx, parallélisme, CGV, question 6, clés | [P-00](docs/rapports/P-00.md) |
| 2026-12-03 13:32 | P-00 | RECETTE-2 | Agent de recette · ☁️ | `726cd81` | #1 | ACCEPTÉ | 10 corrections vérifiées, 2 mineurs restants | [cycle 2](docs/rapports/P-00-recette-cycle-2.md) |
| 2026-12-03 13:32 | P-00 | CORR-2 | Agent dev · ☁️ | `c304bea` | #1 | Corrigé | 2 mineurs : règle de parallélisme, critères complémentaires de la porte 0 | [P-00](docs/rapports/P-00.md) |
| 2026-12-03 14:04 | P-00 | FUSION | Fondateur | `76d5aa9` | #1 | Fusionnée | — | — |
| 2026-12-03 14:07 | P-01 | DEV-1 | Agent dev · ☁️ | `b56cbe4` | #2 | Livré | Rapport de fin de session poussé obligatoire, prompt de démarrage au poste | [P-01](docs/rapports/P-01.md) |
| 2026-12-03 14:11 | P-01 | RECETTE-1 | Agent de recette · ☁️ | `b56cbe4` | #2 | ACCEPTÉ | 8 mineurs (démarrage au poste, synchronisation, nommage des rapports) | [cycle 1](docs/rapports/P-01-recette-cycle-1.md) |
| 2026-12-03 14:12 | P-01 | CORR-1 | Agent dev · ☁️ | `cd5c2b9` | #2 | Corrigé | 8 mineurs corrigés | [P-01](docs/rapports/P-01.md) |
| 2026-12-03 14:26 | P-01 | FUSION | Fondateur | `2746a61` | #2 | Fusionnée | — | — |
| 2026-12-03 14:52 | P0-01 | DEV-1 | Agent dev · 💻 | `b89b3ca` | #3 | Livré | Socle Python 3.12 + uv, squelettes `src/`, tests de fumée, CI (lint, format, mypy, tests, job urgences), ADR-0001, ARCHITECTURE.md | [P0-01](docs/rapports/P0-01.md) |
| 2026-12-03 15:08 | P0-01 | RECETTE-1 | Agent de recette · 💻 | `b89b3ca` | #3 | À CORRIGER | 1 bloquant : job CI `tests-urgences` en échec (code 5, aucun test) ; 1 mineur : rapport incohérent sur `uv.lock` | [cycle 1](docs/rapports/P0-01-recette-cycle-1.md) |
| 2026-12-03 16:27 | P0-01 | CORR-1 | Agent dev · 💻 | `e602493` | #3 | Corrigé | Code 5 toléré dans le job urgences (à retirer en P1-05), rapport corrigé | [P0-01](docs/rapports/P0-01.md) |
| 2026-12-03 16:30 | P0-01 | RECETTE-2 | Agent de recette · 💻 | `e602493` (rapport `588e746`) | #3 | ACCEPTÉ | Corrections vérifiées, CI verte (2 jobs), aucun défaut | [cycle 2](docs/rapports/P0-01-recette-cycle-2.md) |
| 2026-12-03 16:41 | P-02 | DEV-1 | Agent dev · ☁️ | `10389ef` | #4 | Livré | Création de ce journal avec l'historique réel ; règle « Journal de suivi » dans CLAUDE.md, PROCESSUS, prompts de session, recette, correction et démarrage | [P-02](docs/rapports/P-02.md) |
| 2026-12-03 16:44 | P-02 | RECETTE-1 | Agent de recette · ☁️ | `10389ef` | #4 | À CORRIGER | 1 majeur : le repli des sessions cloud recréait des conflits et ne disait pas qui reporte les entrées ; 7 mineurs (commit recetté de P0-01 RECETTE-2, heures, droits et cycle N de la recette, ordre annonce/vérification, ambiguïté des deux ROADMAP) | [cycle 1](docs/rapports/P-02-recette-cycle-1.md) |
| 2026-12-03 16:45 | P-02 | CORR-1 | Agent dev · ☁️ | `238afb4` | #4 | Corrigé | Repli = commentaire « Entrée de suivi » seulement ; réconciliation des entrées sur toutes les PR ; prompt `prompts/SUIVI.md` pour le fondateur ; 7 mineurs corrigés | [P-02](docs/rapports/P-02.md) |
| 2026-12-03 16:44 | P0-01 | FUSION | Fondateur | `42e2d2b` | #3 | Fusionnée | Ligne ajoutée par réconciliation (P-02 CORR-2) | — |
| 2026-12-03 16:48 | P-02 | RECETTE-2 | Agent de recette · ☁️ | `238afb4` | #4 | À CORRIGER | 1 majeur : ROADMAP.md n'avait pas la fusion de #3 survenue pendant le cycle (et conflit README) ; 3 mineurs (heure 16:46, repli absent de CORRECTION.md, description de PR) | [cycle 2](docs/rapports/P-02-recette-cycle-2.md) |
| 2026-12-03 16:50 | P-02 | CORR-2 | Agent dev · ☁️ | `4a94835` | #4 | Corrigé | `main` fusionnée (conflit README résolu), FUSION P0-01, liens relatifs, heures, repli dans CORRECTION.md ; **nouvelle règle : l'agent de recette fusionne au verdict ACCEPTÉ avec garde-fous** (RECETTE, PROCESSUS, CLAUDE, démarrage, H-14, modèle de PR) | [P-02](docs/rapports/P-02.md) |
| 2026-12-03 16:53 | P-02 | RECETTE-3 | Agent de recette · ☁️ | `2a5b77e` (rapport `ec09e01`) | #4 | ACCEPTÉ | 0 bloquant, 0 majeur, 2 mineurs : ordre réconciliation/entrées et acteur de FUSION (CLAUDE.md:30), « seul fichier » dans PROCESSUS.md:64. Corrections du cycle 2 vérifiées. Règle de fusion par la recette cohérente partout | [cycle 3](docs/rapports/P-02-recette-cycle-3.md) |
| 2026-12-03 16:54 | P-02 | FUSION | Agent de recette · ☁️ | `1a72865` | #4 | Fusionnée | Garde-fous remplis : CI verte sur `ec09e01` (2/2 success), `mergeable` clean, tête = rapport de recette, aucune décision du fondateur en attente. `merged_at` 2026-12-03T16:54:42Z | — |
| 2026-12-03 16:57 | P-03 | DEV-1 | Agent dev · ☁️ | `8904f4f` | #5 | Livré | Mineurs m1 et m2 de P-02 RECETTE-3 : réconciliation dans l'ordre (entrées de suivi d'abord, fusions encore absentes ensuite, jamais deux lignes FUSION) ; droits de la recette au § 4 de PROCESSUS ; attente de la CI avant fusion (RECETTE étape 14) | [P-03](docs/rapports/P-03.md) |
| 2026-12-03 16:58 | P-03 | RECETTE-1 | Agent de recette · ☁️ | `8904f4f` (rapport `99ca740`) | #5 | ACCEPTÉ | m1, m2 et la remarque CI vérifiés ; 0 bloquant, 0 majeur, 0 mineur ; CI verte (2 jobs) | [cycle 1](docs/rapports/P-03-recette-cycle-1.md) |
| 2026-12-03 16:58 | P-03 | FUSION | Agent de recette · ☁️ | `8710840` | #5 | Fusionnée | Garde-fous remplis : ACCEPTÉ, CI verte sur `99ca740`, `mergeable` clean, tête = commit du rapport, rien en attente du fondateur | — |
| 2026-12-03 20:16 | P-04 | DEV-1 | Agent dev · ☁️ | `b22818e` | #6 | Livré | `.claude/` ignoré ; la synchronisation (CLAUDE.md étape 0, SUIVI.md, DEMARRAGE_POSTE.md) ne bloque plus que sur une modification d'un fichier suivi (`git status --porcelain --untracked-files=no`) | [P-04](docs/rapports/P-04.md) |
| 2026-12-03 20:17 | P-04 | RECETTE-1 | Agent de recette · ☁️ | `b22818e` (rapport `02bf4b8`) | #6 | ACCEPTÉ | 0 bloquant, 0 majeur, 1 mineur (CLAUDE.md:11 demande de signaler les non-suivis non ignorés, que `-uno` ne montre pas) ; comportement git vérifié, CI verte | [cycle 1](docs/rapports/P-04-recette-cycle-1.md) |
| 2026-12-03 20:18 | P-04 | FUSION | Agent de recette · ☁️ | `d2cb7d3` | #6 | Fusionnée | Garde-fous remplis : ACCEPTÉ, 2 check-runs success sur `02bf4b8`, mergeable clean, tête = rapport de recette, rien en attente du fondateur | — |
| 2026-12-04 05:39 | P0-07 | DEV-1 | Agent dev · 💻 | `728fe19` | *(PR à créer)* | Livré | 6 livrables : guide d'entretien 30 min, plan de recrutement 15 artisans, grille de synthèse anonymisée (porte 0), courriels Obat/Tolteck/Extrabat/Batappli, fiches éditeurs sourcées, tableau de suivi. TACHES_MANUELLES H-06 et H-07 à jour | [P0-07](docs/rapports/P0-07.md) |
| 2026-12-04 05:50 | P0-02 | DEV-1 | Agent dev · 💻 | `424a675` | #7 | Livré | 8 livrables dans `docs/specs/` : parcours d'appel (8 étapes + cas d'erreur), 10 intentions V1, qualification plombier/chauffagiste/électricien, script d'urgence mot pour mot (gaz/CO, incendie, électrique), urgences.yaml (31 expr., 202 var.), accueil + RGPD (AI Act art. 50), fiche type, critères MVP, dossier juriste H-08 (14 questions). Numéros vérifiés : GRDF 0 800 47 33 33, 18, 112 | [P0-02](docs/rapports/P0-02.md) |
| 2026-12-04 06:10 | P0-06 | DEV-1 | Agent dev · 💻 | `5ee64ad` | #8 | Livré | 5 livrables : codes GSM par opérateur avec sources datées (4 réseaux + 6 MVNO), protocole de tests pas à pas (12 cas), grille de résultats vide + règle de décision porte 0 (seuil 3/4), liste d'achats SIM prépayées (30-60 €). H-03 et H-05 débloqués | [P0-06](docs/rapports/P0-06.md) |
| 2026-12-04 06:30 | P0-02 | CORR-1 | Agent de correction · ☁️ | `e42e185` | #7 | Corrigé | Hors recette : revert du commit P0-06 (`26f5d47`) arrivé par erreur sur la branche P0-02 ; la PR #7 ne contient plus que les livrables P0-02 | [P0-02](https://github.com/henribesnard/standard_artisan/blob/session/P0-02-specifications/docs/rapports/P0-02.md) |
| 2026-12-04 06:33 | P0-07 | CORR-1 | Agent de correction · ☁️ | `fdaeb77` | #9 | Corrigé | Hors recette : retrait de `docs/rapports/P0-02.md`, README repris de `main` (seule P0-07 passe à ✅), numéro de PR corrigé dans le rapport ; PR #9 ouverte | [P0-07](docs/rapports/P0-07.md) |
| 2026-12-04 06:24 | P0-02 | RECETTE-1 | Agent de recette · ☁️ | `e42e185` (rapport `bc53516`) | #7 | À CORRIGER | 0 bloquant, 5 majeurs : script électrique dans un ordre non sûr ; CO traité comme une fuite de gaz ; mots isolés d'`urgences.yaml` qui déclenchent l'urgence sur des appels ordinaires ; 18/112 sourcés sur matmut.fr (critère 4 KO) ; lignes H-06/H-07 de P0-07 dans `TACHES_MANUELLES.md` (6 liens cassés). 6 mineurs. Revert P0-06 vérifié, CI verte | [cycle 1](https://github.com/henribesnard/standard_artisan/blob/session/P0-02-specifications/docs/rapports/P0-02-recette-cycle-1.md) |
| 2026-12-04 06:29 | P0-07 | RECETTE-1 | Agent de recette · ☁️ | `fdaeb77` (rapport `afff52e`) | #9 | À CORRIGER | 0 bloquant, 3 majeurs : règles de la porte 0 de la grille différentes du plan (10/15 au lieu de 8/15, `pas_de_rappel_organisé` absent de la grille, seuil 39 €/mois contraire à l'étude) ; contact nominatif (nom + téléphone) et fondateurs de Tolteck sans source ; critère 4 KO (sources = noms de domaine, faits d'identité non sourcés, API Extrabat « REST » non prouvée). 6 mineurs. Courriels sans promesse chiffrée, CI verte | [cycle 1](docs/rapports/P0-07-recette-cycle-1.md) |
| 2026-12-04 06:30 | P0-06 | RECETTE-1 | Agent de recette · ☁️ | `148c0a1` (rapport `2760aa4`) | #8 | À CORRIGER | 0 bloquant, 4 majeurs : `##002#` et retour de la messagerie contradictoires alors que la porte 0 en dépend ; deux règles de décision incompatibles (protocole / matrice) ; codes sans source ou mal attribués (critère 2 KO) ; MVNO sans grille iOS/Android. 4 mineurs. CI verte, périmètre respecté, aucune fusion | [cycle 1](https://github.com/henribesnard/standard_artisan/blob/session/P0-06-kit-renvoi/docs/rapports/P0-06-recette-cycle-1.md) |
| 2026-12-04 06:44 | P0-07 | CORR-2 | Agent de correction · ☁️ | `e43466d` | #9 | Corrigé | 3 majeurs et 6 mineurs corrigés, aucun contesté : règles de la porte 0 = docs/ROADMAP.md (8/15, 5 pilotes) avec colonne « Besoin confirmé », seuil 39 € retiré (`329d9d5`) ; contact nominatif retiré, fiches sourcées par URL datée, API Extrabat non vérifiée, destinataires des courriels sourcés (`22017ba`) ; guide, tailles, CAPEB/FFB, rapport (`329d9d5`, `e43466d`). CI verte | [P0-07](docs/rapports/P0-07.md) |
| 2026-12-04 06:47 | P0-06 | CORR-1 | Agent de correction · ☁️ | `c3cb6ae` | #8 | Corrigé | 4 majeurs : `##002#` aligné sur les sources et retiré du protocole (cas 12 avec `##61#` et remèdes sourcés, « manuelle » = limite, « échec » = KO) ; règle de décision unique dans la matrice (délai conforme 12-33 s, OK/partiel/KO définis), citée par le protocole ; codes sourcés et datés (3GPP TS 22.030 V5.0.0, `**004*` marqué non vérifié, synthèse alignée) ; grilles iPhone/Android du MVNO. 4 mineurs corrigés (rapport, accents, matériel, dates de consultation et prix). Trouvé : pas de renvoi sur Orange Mobicarte. Aucun défaut contesté. CI verte | [P0-06](https://github.com/henribesnard/standard_artisan/blob/session/P0-06-kit-renvoi/docs/rapports/P0-06.md) |
| 2026-12-04 06:48 | P0-02 | CORR-2 | Agent de correction · ☁️ | `46bb56c` | #7 | Corrigé | 5 majeurs et 6 mineurs corrigés, aucun contesté : script électrique réordonné et script électrisation (INRS, Enedis) ; script CO distinct (Santé publique France : aérer, arrêter, sortir, 15/18/112, 114) ; `urgences.yaml` v2 (mots entiers, combinaisons, exclusions, négations, priorités, 32 positifs / 23 négatifs) ; 15/17/18/112/114 sourcés sur service-public.gouv.fr ; H-06/H-07 repris de `main` ; vérité terrain des urgences, créneau daté, opposition alignée, ELI 2024/2853. Commits `398fb0d`, `4621539`, `863ee79`, `46bb56c`. CI verte | [P0-02](https://github.com/henribesnard/standard_artisan/blob/session/P0-02-specifications/docs/rapports/P0-02.md) |
| 2026-12-04 06:52 | P0-07 | RECETTE-2 | Agent de recette · ☁️ | `e43466d` (rapport `ca0aa5a`) | #9 | ACCEPTÉ | 0 bloquant, 0 majeur, 3 mineurs (en-tête du rapport de session, contexte de support@tolteck.com, phrase non sourcée du courriel Obat). Les 3 majeurs et 6 mineurs du cycle 1 sont corrigés, sans régression ; 5 sources vérifiées sur le web ; CI verte. Remarque : nom et numéro retirés encore présents dans le rapport cycle 1 et l'historique | [cycle 2](docs/rapports/P0-07-recette-cycle-2.md) |
| 2026-12-04 06:53 | P0-07 | FUSION | Agent de recette · ☁️ | `a47885d` | #9 | Fusionnée | Garde-fous remplis : ACCEPTÉ, 2 check-runs success sur `ca0aa5a`, mergeable clean, tête = rapport de recette, rien en attente du fondateur avant fusion (validation des critères de la porte 0 due avant H-06). `merged_at` 2026-12-04T06:53:09Z | — |
| 2026-12-04 06:54 | P0-06 | RECETTE-2 | Agent de recette · ☁️ | `c3cb6ae` (rapport `17809c9`) | #8 | ACCEPTÉ | 0 bloquant, 0 majeur, 4 mineurs (« oui » des cas 1a/1b, état « en attente » du cas 12, restes du rapport et de la liste d'achats, chemin iOS 18). 4 majeurs et 4 mineurs du cycle 1 corrigés, sans régression ; 6 sources vérifiées sur le web ; CI verte. **Non fusionnée** : `mergeable: false` (conflit README.md et TACHES_MANUELLES.md après la fusion de #9) ; prochaine action : fusion de `main` dans la branche, puis fusion par le fondateur | [cycle 2](https://github.com/henribesnard/standard_artisan/blob/session/P0-06-kit-renvoi/docs/rapports/P0-06-recette-cycle-2.md) |
| 2026-12-04 06:56 | P0-06 | CORR-2 | Agent de correction · ☁️ | `f9068f9` | #8 | Corrigé | Fusion de `main` (P0-07 fusionnée) dans la branche : conflits README (deux sessions ✅) et TACHES_MANUELLES (H-03/H-05 de P0-06, H-06/H-07 de P0-07) résolus, aucun livrable modifié. Prochaine action : RECETTE-3 limitée à la fusion, puis fusion | [P0-06](https://github.com/henribesnard/standard_artisan/blob/session/P0-06-kit-renvoi/docs/rapports/P0-06.md) |

Les journaux antérieurs à ce fichier (P-00, P-01, P0-01) ont été reconstitués à partir de l'historique git, des PR et des rapports de recette. Les heures des recettes cloud de P-00 et P-01 sont approximatives (à la minute près).
