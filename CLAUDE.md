# Règles permanentes pour les agents

Ce fichier est lu par chaque agent qui travaille sur ce dépôt. Il prime sur les habitudes par défaut.

## Langue

Toute la documentation, les messages de commit, les PR et les rapports de recette sont rédigés **en français**. Le code (identifiants, commentaires techniques) peut être en anglais.

## Avant de commencer

0. **Synchronise ta copie locale** avant toute lecture : `git status --porcelain --untracked-files=no` (s'il reste des modifications non commitées de fichiers **suivis**, arrête-toi et signale-les ; les fichiers non suivis, comme le dossier `.claude/` de Claude Code, ne bloquent pas : signale-les seulement s'ils ne sont pas ignorés), puis `git fetch origin`, puis `git checkout main && git pull --ff-only` pour une nouvelle session, ou `git checkout <branche> && git pull --ff-only` pour reprendre une branche existante (partie 💻 d'une session, correction, recette). Si le pull échoue, arrête-toi : jamais de `reset`, de `--force` ni de réécriture d'historique. Voir [prompts/DEMARRAGE_POSTE.md](prompts/DEMARRAGE_POSTE.md).
1. Lis [ROADMAP.md](ROADMAP.md) (état réel, journal des passes) puis [README.md](README.md) (état de `main`), et applique « Journal de suivi » ci-dessous : réconciliation, puis annonce de ta passe.
2. Lis le fichier de ta session dans [`prompts/sessions/`](prompts/sessions/) en entier.
3. Lis [docs/PROCESSUS.md](docs/PROCESSUS.md) et les ADR de [docs/decisions/](docs/decisions/) qui concernent ton travail.
4. Vérifie que les dépendances de ta session sont « ✅ Fusionnée » et que les clés demandées sont présentes (variables d'environnement). S'il manque une dépendance ou une clé, **arrête-toi** et signale-le : ne remplace jamais un résultat réel par un résultat simulé sans le dire.

## Pendant la session

- Travaille sur une branche dédiée `session/<ID>-<slug>` (ou la branche imposée par l'environnement). Jamais de commit direct sur `main`, sauf le journal `ROADMAP.md` (voir « Journal de suivi »).
- Reste dans le périmètre de ta session. Ce qui dépasse va dans la section « Suites proposées » de ton rapport.
- Toute décision technique structurante est consignée dans un ADR (`docs/decisions/ADR-XXXX-titre.md`, modèle dans [docs/decisions/README.md](docs/decisions/README.md)).
- Les tests automatiques passent avant d'ouvrir la PR.

## Journal de suivi : ROADMAP.md

[ROADMAP.md](ROADMAP.md), à la racine, est l'état réel du projet en temps réel, **quel que soit l'état des branches et des PR**. Chaque agent (développement, recette, correction) le tient à jour **à chaque passe** :

- **En début de passe** (après la synchronisation) : réconcilier puis annoncer.
  - Réconcilier : comparer la section « 1. État actuel » aux PR réelles (`gh api "repos/henribesnard/standard_artisan/pulls?state=all&per_page=100"`, page suivante tant que la page est pleine), **dans cet ordre** :
    - D'abord, sur **toutes** les PR, ouvertes comprises, relever les commentaires intitulés « Entrée de suivi » pas encore reportés et les reporter dans le journal, dans l'ordre chronologique (voir le repli ci-dessous). Une entrée peut contenir une ligne `FUSION` (fusion faite par l'agent de recette) : elle est reportée telle quelle. Retirer ensuite la mention « entrées en attente de report » de « État actuel ».
    - Ensuite seulement, toute PR fusionnée ou fermée qui n'a **toujours pas** de ligne `FUSION` y est ajoutée (date = `merged_at`, acteur = Fondateur, faute d'entrée qui dise autre chose). Jamais deux lignes `FUSION` pour la même PR : `merged_by` sur GitHub ne distingue pas l'agent de recette du fondateur, l'entrée de suivi fait foi.
    - Après une fusion, remplacer les liens vers `blob/<branche>/...` par des liens relatifs (seule modification autorisée d'une ligne existante, avec les fautes de frappe).
  - Annoncer : **après** avoir vérifié que la session peut démarrer (dépendances, clés), passer sa session à « 🚧 En cours » (ou « 🔍 En recette ») dans « Sessions en vol », avec la passe en cours. Si elle ne peut pas démarrer, écrire une ligne `BLOCAGE` à la place.
- **En fin de passe** (après le push de la branche et le rapport) : **ajouter une ligne en bas du « Journal des passes »** et mettre à jour « État actuel » (dernière passe, état, prochaine action, qui), « Prochaine étape : à faire avant la session suivante », « Prêtes à lancer », « Points d'attention ». Une passe = `DEV-n`, `RECETTE-n`, `CORR-n`, `FUSION` ou `BLOCAGE`. Chaque cycle de recette KO puis correction donne donc au moins deux lignes : rien n'est écrasé.
- **Une passe interrompue** (clé manquante, dépendance non fusionnée, erreur git) donne une ligne `BLOCAGE` avec la raison.

**Comment écrire** : par un commit qui ne touche **que** `ROADMAP.md`, poussé **directement sur `main`** (seule exception à la règle « jamais de commit sur main »), depuis un arbre de travail séparé pour ne pas mélanger avec la branche de la session :

```bash
git fetch origin main
git worktree add --detach ../suivi-roadmap origin/main
# modifier ../suivi-roadmap/ROADMAP.md (et rien d'autre)
git -C ../suivi-roadmap add ROADMAP.md
git -C ../suivi-roadmap commit -m "[suivi] <ID> <PASSE> : <résultat>"
git -C ../suivi-roadmap push origin HEAD:main
git worktree remove ../suivi-roadmap
```

Si le push est refusé parce que `main` a avancé : supprimer l'arbre, recommencer depuis `git fetch` et réappliquer sa ligne de journal et ses changements de « État actuel » sur la version à jour, sans écraser ceux des autres (3 essais au plus). Jamais de `--force`.

**Repli si le push sur `main` est interdit à l'environnement** (cas des sessions cloud de ce projet) : ne **pas** toucher `ROADMAP.md` dans la branche. Poster l'entrée (ligne de journal + changements de « État actuel ») en commentaire de la PR, sous le titre exact « Entrée de suivi », et la recopier dans le rapport. Pour une passe sans PR (blocage avant toute PR), la donner dans la réponse au fondateur. Le report sur `main` est fait par le premier agent capable d'écrire sur `main` (réconciliation), **ou par le fondateur avec le prompt [prompts/SUIVI.md](prompts/SUIVI.md)**, à lancer au poste après chaque fusion ou au moins une fois par jour de travail.

Les sessions ne modifient jamais `ROADMAP.md` dans leur PR : cela évite les conflits entre sessions parallèles.

## Invariants produit (à ne jamais enfreindre)

Ils viennent de l'[étude](docs/etude/etude-avant-developpement.md) et sont vérifiés à chaque recette :

1. **Annonce IA** dès la première phrase (AI Act, art. 50) et information RGPD.
2. **Les urgences (gaz, CO, fumée, électricité) sont détectées par des règles déterministes**, jamais par le modèle de langage. Le script d'urgence est fixe et couvert par des tests bloquants.
3. Le modèle de langage **ne décide jamais seul** d'une urgence, d'un prix ou d'un délai d'intervention.
4. **Pas d'enregistrement audio par défaut** ; si activé, conservation de 30 jours au plus. Hébergement et fournisseurs dans l'UE quand c'est possible.
5. **Aucun appel sortant de prospection.** Les rappels partent du numéro 09 de la plateforme ; on n'affiche jamais le 06 de l'artisan.
6. **Ne jamais divulguer** l'agenda ni l'adresse de l'artisan à l'appelant.
7. **SMS : liens complets sur le domaine de la marque**, jamais de raccourcisseur d'URL.
8. **Couche d'abstraction** pour la transcription, la synthèse vocale et le modèle de langage : changer de fournisseur ne doit pas demander de réécrire le code métier.

## Secrets

- Aucun secret dans le dépôt, les logs, les tests, les captures ou les rapports. Seuls les **noms** de variables figurent dans [`.env.example`](.env.example).
- Les enregistrements audio et les données personnelles (corpus, entretiens) restent **hors du dépôt**. Seuls des agrégats anonymisés y entrent.

## Fin de session

0. **Rédige le rapport de fin de session** `docs/rapports/<ID>.md` au format de [docs/rapports/MODELE.md](docs/rapports/MODELE.md), committe-le et pousse-le sur ta branche. Il est obligatoire, même si la session s'arrête sur un blocage (statut « Interrompue », avec la raison). Ce fichier est toujours dans ton périmètre.
1. Mets à jour le tableau de bord du [README.md](README.md) **tel qu'il sera après la fusion** : ta session passe à « ✅ Fusionnée », les sessions débloquées passent à « ⏳ Prête », et la section « Où en est-on ? » indique l'étape suivante.
2. Ouvre une PR vers `main` avec le modèle [.github/pull_request_template.md](.github/pull_request_template.md), qui pointe vers le rapport.
3. **Consigne ta passe dans [ROADMAP.md](ROADMAP.md)** : ligne de journal + état actuel, directement sur `main` (voir « Journal de suivi »). Obligatoire à chaque passe, y compris une correction ou un blocage.
4. Ne fusionne pas toi-même. La PR attend la recette d'un agent distinct ([prompts/recette/RECETTE.md](prompts/recette/RECETTE.md)) : c'est lui qui la fusionne s'il rend ACCEPTÉ et que les garde-fous sont remplis, sinon le fondateur ([PROCESSUS.md § 5](docs/PROCESSUS.md)).
