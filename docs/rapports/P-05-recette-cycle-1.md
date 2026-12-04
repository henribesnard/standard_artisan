## Rapport de recette — [P-05] Prochaine étape dans le journal de suivi (cycle 1)

**Verdict : ACCEPTÉ** (0 bloquant, 0 majeur, 6 mineurs)

Commit recetté : `efc1839` · Environnement : ☁️ · Date : 2026-12-04

PR de documentation pure (#14, branche `claude/project-thread-7y621r`), sans fichier de session (demande directe du fondateur). Objet vérifié : un agent qui ne lit que `ROADMAP.md` et le dépôt doit savoir dire au fondateur quoi faire avant la session suivante. Chaque affirmation de la nouvelle section « Prochaine étape » a été confrontée aux fichiers sources.

### Exécution

| Commande | Résultat |
| --- | --- |
| `git status --porcelain --untracked-files=no` puis `git fetch origin` et `git checkout --detach origin/claude/project-thread-7y621r` | Arbre propre ; tête `efc1839`, un seul commit au-dessus de `origin/main` (`13dbe54`) |
| `git diff --stat origin/main...HEAD` | 6 fichiers : `CLAUDE.md` (1 ligne), `README.md` (+3), `ROADMAP.md` (+53 −6), `docs/PROCESSUS.md` (1 ligne), `docs/rapports/P-05.md` (nouveau), `prompts/SUIVI.md` (1 ligne) |
| Contrôle des liens relatifs des 6 fichiers modifiés (script shell : chaque cible `](…)` non HTTP doit exister) | 0 lien cassé |
| `grep` des noms de variables `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY` dans `.env.example` | Présents (lignes 6, 9, 10) |
| `gh api "repos/henribesnard/standard_artisan/pulls?state=all&per_page=100"` | 14 PR : #1 à #13 fusionnées, #14 ouverte |
| `grep "\| FUSION \|" ROADMAP.md` | Une ligne `FUSION` par PR #1 à #13, aucune en double |
| Commentaires « Entrée de suivi » des PR #1 à #14 (`gh api …/issues/<n>/comments`) | Seulement sur #4, #5, #6, déjà reportées ; aucune en attente |
| `gh api repos/henribesnard/standard_artisan/commits/efc1839/check-runs` | 2 check-runs `success` (« Lint, format, typage, tests », « Tests des règles d'urgence ») |
| `gh api repos/henribesnard/standard_artisan/pulls/14` | `mergeable: true`, `mergeable_state: clean` |

Aucun test de code à exécuter (documentation pure) : la CI du commit recetté est verte.

### Critères d'acceptation

Critères tirés de la demande du fondateur (pas de fiche de session).

| # | Critère | Verdict | Preuve |
| --- | --- | --- | --- |
| 1 | `ROADMAP.md` reflète l'état réel : P0-02, P0-03, P0-04, P0-06, P0-07 fusionnées (PR #7 à #13) | OK | « Sessions fusionnées » (`ROADMAP.md:62-76`) : #7 P0-02 12:24, #8 P0-06 06:59, #9 P0-07 06:53, #10/#11 P0-03 12:50/13:06, #12/#13 P0-04 13:40/15:39, identiques aux `merged_at` de l'API. Une ligne `FUSION` par PR. Aucune entrée de suivi en attente |
| 2 | Prérequis humains de P0-05 : H-01 comptes Gladia/Deepgram | OK | `ROADMAP.md:30` ; conforme à `docs/TACHES_MANUELLES.md` (H-01, y compris l'accès Voxtral Realtime sur la clé Mistral) et à la fiche P0-05 (« Tâches manuelles prérequises : H-01, H-04 » ; clés `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY`) |
| 3 | H-04 enregistrer le corpus, avec avant : vérifier les adresses sur adresse.data.gouv.fr et choisir entre Twilio et OVHcloud | OK (mineurs m1, m4, m5) | `ROADMAP.md:31-35`. Vérification BAN au poste : `docs/corpus/scenarios.md:30`, `procedure-enregistrement.md:51`. Choix IE1 / US1 / OVHcloud : `procedure-enregistrement.md:29,34,36` (IE1 à essayer d'abord, US1 avec suppression le jour même, option B OVHcloud si refus de tout transfert, format à contrôler soi-même) : fidèle. 30 à 50 appels, « indicatif » sous 30 : fiche P0-05 « Points de vigilance ». Mention EBNF § 5.1 qui fait foi : `docs/rapports/P0-03-recette-cycle-2.md:20,41` |
| 4 | H-02 numéro 09 | OK | `ROADMAP.md:47`, tableau `:89` ; conforme à `TACHES_MANUELLES.md` (délai de plusieurs jours, débloque H-05, P1-02) et à la fiche P0-08 (H-02 prérequis) |
| 5 | H-03 cartes SIM sans Orange Mobicarte | OK | `ROADMAP.md:48`, tableau `:90` ; conforme à `docs/renvoi/liste-achats.md:13,23` (renvoi indisponible sur Mobicarte et forfaits bloqués, forfaits sans engagement non bloqués) |
| 6 | Les 2 mineurs de P0-04 RECETTE-2 à traiter au début de P0-05 | OK | `ROADMAP.md:39-44` et « Prêtes à lancer » `:80`. Confronté à `docs/rapports/P0-04-recette-cycle-2.md:64-65` : m1 (raccordement de `recu_s` / `fin_envoi_s` dans `executer_session`, `bench/execution.py:104-125`, à tester avec horloge et attente fictives et le simulateur) et m2 (`islower` au lieu de Ll, `bench/reference.py:178`, vérifié dans le code) exacts. La remarque sur le périmètre (`tests/bench/` hors du périmètre écrit de la fiche P0-05, qui n'autorise que `bench/` en corrections mineures) est juste. `solaria-3` / Mistral 8 kHz : `src/providers/stt/gladia.py:15-17`, `P0-04-recette-cycle-1.md:86` |
| 7 | Relecture des scripts d'urgence par le juriste puis par le SDIS et GRDF avant tout test public | OK (mineur m2) | `ROADMAP.md:53-56`, tableau `:94`. Sources : `docs/specs/urgences.md:66` (juriste puis SDIS ou GRDF avant tout test avec du public), `:52` (grdf.fr à relire au poste), `:42` (flamme jaune ou orange → CO, à confirmer avec GRDF), `dossier-juriste.md:223` (enchaînement gaz puis fumée dans l'escalier, SDIS) et `:263` (21 questions). Objectifs chiffrés de P1-05 « à valider par le fondateur » : `urgences.md` section « Limite connue et critère de P1-05 » |
| 8 | Une section « Prochaine étape / à faire avant la session suivante » | OK | `ROADMAP.md:23-60`, ordonnée A (bloquant P0-05) → B (début de P0-05) → C (parallèle) → D (avant test public) → E (après P0-05) ; P0-08 conditionnée à P0-05, H-02, H-05, H-06, H-07 comme dans la fiche P0-08 (P0-06 et P0-07 déjà fusionnées). Lien depuis le README (`README.md:23`) |
| 9 | La section est tenue à jour à chaque passe | OK | `CLAUDE.md` (« En fin de passe »), `docs/PROCESSUS.md` § 5, `prompts/SUIVI.md` étape 5 |

### Invariants et sécurité

| Point | Verdict | Commentaire |
| --- | --- | --- |
| Aucun secret / donnée personnelle | OK | Diff et unique commit `efc1839` relus : seuls des noms de variables ; aucun numéro, nom réel ni URL avec identifiants |
| Invariants produit concernés | OK | Aucun code. Le texte rappelle les urgences relues par juriste, SDIS et GRDF (invariant 2) et l'hébergement UE quand c'est possible pour le corpus (invariant 4) ; voir m5 sur le lieu de stockage du corpus |
| Périmètre respecté | OK, avec exception acceptée | Pas de fiche de session ; les 6 fichiers servent l'objet demandé. **Exception à « les sessions ne modifient jamais `ROADMAP.md` dans leur PR »** : jugée acceptable, car `ROADMAP.md` est le livrable lui-même, le push sur `main` est interdit en cloud, aucune autre session n'est en vol et la PR est fusionnable sans conflit (`mergeable_state: clean`). Conséquence à gérer : la ligne DEV-1 entre sur `main` par la fusion, et l'entrée RECETTE-1 / FUSION de cette recette est postée en « Entrée de suivi » |
| README et ADR à jour | OK | Ligne P-05 « ✅ Fusionnée · #14 » (même forme que P-03, P-04), lien vers la section ; aucune décision structurante, pas d'ADR attendu |
| Résultats simulés signalés | Sans objet | Aucun résultat mesuré |

Rapport de session `docs/rapports/P-05.md` : présent, au format de `MODELE.md` (sections « Corrections après recette » et « Rapports de recette » absentes, normales avant recette), fidèle à ce que la recette constate (13 PR fusionnées, aucune entrée en attente, exception assumée, m1 hors périmètre de la fiche signalé).

### Défauts

| Gravité | Description | Fichier:ligne | Correction attendue |
| --- | --- | --- | --- |
| MINEUR (m1) | « Vérifier les **50** adresses » : les 50 scénarios n'en ont que **42** ; 8 (S09, S10…) ont « Libellé BAN attendu : — ». Formulation reprise de `docs/rapports/P0-03.md:65` et des points d'attention | `ROADMAP.md:33`, `:88` | « les 42 adresses des 50 scénarios » |
| MINEUR (m2) | H-08 « exigé avant `P1-05` » : la fiche P1-05 dit que H-08 **n'est pas bloquant pour coder** (script marqué « non validé ») et l'est pour P1-13 (`prompts/sessions/P1-05-urgences.md:10`, `TACHES_MANUELLES.md` H-08). Seule la décision des objectifs chiffrés est utile avant P1-05. Reprise d'un point d'attention antérieur (P0-02 RECETTE-2) | `ROADMAP.md:53`, `:94` | « exigé avant la mise en service (P1-13) ; P1-05 peut être codée avec le script marqué non validé » |
| MINEUR (m3) | « elles ne sont signalées nulle part ailleurs » : `docs/TACHES_MANUELLES.md` a une colonne « Statut » que le fondateur est invité à tenir à jour. L'agent de pilotage devrait la consulter avant de demander | `ROADMAP.md:25` | Ajouter « consulter aussi la colonne Statut de `docs/TACHES_MANUELLES.md` » |
| MINEUR (m4) | Étape A omet un délai externe de H-04 : compte Twilio payant et dossier réglementaire (« Regulatory Bundle »), validation « jusqu'à trois jours » (`procedure-enregistrement.md:45-46`), à lancer tôt comme H-02 | `ROADMAP.md:32-35` | Ajouter ce préalable avec son délai |
| MINEUR (m5) | « stockés hors du dépôt ou dans `corpus/` ignoré par git » reprend la fiche P0-05, alors que la procédure dit « **jamais** dans le dépôt, ni dans un sous-dossier du clone », sur un disque chiffré (`procedure-enregistrement.md:118-125`). Incohérence antérieure entre fiche et procédure, relayée sans la signaler | `ROADMAP.md:35` | Reprendre la règle la plus stricte (hors du clone, chiffré) ou signaler l'écart |
| MINEUR (m6) | Horodatage anticipé : « Dernière mise à jour 17:15 » et ligne DEV-1 à 17:15, alors que le commit est daté 2026-12-04T17:04:28Z (la recette a commencé vers 17:06) | `ROADMAP.md:15`, `:191` | Sans correction (journal en ajout seul) ; à éviter dans les passes suivantes |

### Fusion

- Garde-fous : verdict ACCEPTÉ ; CI verte sur la tête (à vérifier sur le commit de ce rapport) ; PR fusionnable sans conflit ; tête inchangée depuis la recette à part ce rapport ; aucune recette 📱, porte, majeur accepté ni tâche H-xx exigée avant fusion → résultat consigné dans le commentaire de la PR et l'« Entrée de suivi ».
- Résultat : voir le commentaire « Entrée de suivi » de la PR #14.

### Recette manuelle à faire par le fondateur avant fusion

- Aucune.

### Remarques non bloquantes

- Les 6 mineurs peuvent être corrigés par la prochaine passe qui met à jour « Prochaine étape » (c'est désormais une règle de `CLAUDE.md`), sans PR dédiée.
- `prompts/recette/RECETTE.md` (étapes 13 et 14) et `prompts/recette/CORRECTION.md` ne citent pas la nouvelle section ; la règle de `CLAUDE.md` suffit, une mention explicite éviterait un oubli.
- Après la fusion, la ligne « Sessions en vol » de `main` montrera P-05 « 🔍 En recette » jusqu'au report de l'« Entrée de suivi » : le prochain agent au poste (ou `prompts/SUIVI.md`) doit la vider.
