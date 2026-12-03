# Règles permanentes pour les agents

Ce fichier est lu par chaque agent qui travaille sur ce dépôt. Il prime sur les habitudes par défaut.

## Langue

Toute la documentation, les messages de commit, les PR et les rapports de recette sont rédigés **en français**. Le code (identifiants, commentaires techniques) peut être en anglais.

## Avant de commencer

0. **Synchronise ta copie locale** avant toute lecture : `git status` (s'il reste des modifications non commitées, arrête-toi et signale-les), puis `git fetch origin`, puis `git checkout main && git pull --ff-only` pour une nouvelle session, ou `git checkout <branche> && git pull --ff-only` pour reprendre une branche existante (partie 💻 d'une session, correction, recette). Si le pull échoue, arrête-toi : jamais de `reset`, de `--force` ni de réécriture d'historique. Voir [prompts/DEMARRAGE_POSTE.md](prompts/DEMARRAGE_POSTE.md).
1. Lis [README.md](README.md) (section « Où en est-on ? ») pour connaître l'étape actuelle.
2. Lis le fichier de ta session dans [`prompts/sessions/`](prompts/sessions/) en entier.
3. Lis [docs/PROCESSUS.md](docs/PROCESSUS.md) et les ADR de [docs/decisions/](docs/decisions/) qui concernent ton travail.
4. Vérifie que les dépendances de ta session sont « ✅ Fusionnée » et que les clés demandées sont présentes (variables d'environnement). S'il manque une dépendance ou une clé, **arrête-toi** et signale-le : ne remplace jamais un résultat réel par un résultat simulé sans le dire.

## Pendant la session

- Travaille sur une branche dédiée `session/<ID>-<slug>` (ou la branche imposée par l'environnement). Jamais de commit direct sur `main`.
- Reste dans le périmètre de ta session. Ce qui dépasse va dans la section « Suites proposées » de ton rapport.
- Toute décision technique structurante est consignée dans un ADR (`docs/decisions/ADR-XXXX-titre.md`, modèle dans [docs/decisions/README.md](docs/decisions/README.md)).
- Les tests automatiques passent avant d'ouvrir la PR.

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
3. Ne fusionne pas toi-même. La PR attend la recette d'un agent distinct ([prompts/recette/RECETTE.md](prompts/recette/RECETTE.md)), puis la fusion par le fondateur.
