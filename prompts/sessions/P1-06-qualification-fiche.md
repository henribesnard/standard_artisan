# P1-06 — Qualification, adresse BAN et fiche

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S6 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | `MISTRAL_API_KEY` (évaluations sur conversations texte) |
| **Domaines réseau** | `api.mistral.ai`, `api-adresse.data.gouv.fr` ou `data.geopf.fr` (URL en vigueur de l'API Adresse) |
| **Dépend de** | P1-03, P1-04, P1-07 |
| **Tâches manuelles prérequises** | Aucune |
| **Débloque** | P1-12, P1-13 |
| **Branche** | `session/P1-06-qualification` |
| **Périmètre de fichiers** | `src/core/qualification/`, `src/core/adresse/`, `src/agent/` (dialogue ; fusionner **après** P1-05, qui touche aussi `src/agent/`, et rebaser si besoin), `src/providers/geocodage/`, `tests/qualification/`, `evals/`, `README.md` |

## Contexte

C'est la valeur du produit : transformer un appel en **fiche complète** avec rendez-vous. Indicateur clé : 50 à 65 % d'appels qualifiés exploitables. Les adresses et noms propres sont le point faible de la transcription : vérification BAN, relecture du code postal et de la commune, épellation guidée si la confiance est faible, lien de correction par SMS.

## Objectif

Le dialogue de qualification des 10 intentions, l'extraction structurée de la fiche, et la vérification d'adresse, avec un banc d'évaluation automatique sur conversations simulées.

## Livrables

1. Machine d'états du dialogue (dans `src/core/qualification/`) : étapes de `docs/specs/parcours-appel.md`, champs requis par intention et par métier, relances limitées, sortie propre (appel hors sujet, démarcheur, appel personnel).
2. Utilisation du LLM (Mistral Small 4) **uniquement** pour comprendre et reformuler : extraction en sortie structurée (schéma JSON validé), jamais pour décider d'une urgence, d'un prix ou d'un délai. Prompts versionnés dans le dépôt.
3. `src/core/adresse/` + `src/providers/geocodage/` : géocodage BAN, score de confiance, relecture « code postal et commune », épellation guidée si score faible, marquage « à corriger par SMS » (envoi en P1-08).
4. Prise de rendez-vous dans le dialogue : appel de `proposer_creneaux` (P1-07), proposition de 2 ou 3 créneaux sans jamais dire ce qui occupe les autres, rendez-vous « confirmé » ou « à confirmer ».
5. Rappel des informations à l'appelant avant de raccrocher, confirmation.
6. Enregistrement de la fiche et de son statut (complète / incomplète) via l'API du back-office.
7. `evals/` : au moins 60 conversations simulées en texte (dérivées de `docs/corpus/scenarios.md`, y compris erreurs de transcription injectées) avec fiche attendue ; script qui mesure le taux de fiches complètes et exactes, champ par champ.
8. Refus de divulguer l'agenda ou l'adresse de l'artisan (cas de test dédiés).

## Critères d'acceptation

- [ ] Tests unitaires de la machine d'états sans LLM (doubles).
- [ ] Évaluation réelle avec Mistral : taux de fiches complètes et exactes publié dans la PR, par intention et par champ.
- [ ] Cas de test : un appelant qui demande l'adresse ou l'agenda de l'artisan n'obtient rien, et l'agent ne prononce jamais le titre ou le lieu d'un événement existant.
- [ ] Aucune réponse de l'agent ne contient de prix, de délai d'intervention ou de diagnostic (vérification automatique sur les évaluations).
- [ ] Les prompts sont versionnés et la sortie structurée est validée par schéma.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-06 — Qualification, adresse BAN et fiche.

1. Lis CLAUDE.md (invariants 3 et 6) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/specs/ (parcours, intentions, qualification par métier, fiche type, critères MVP), docs/corpus/scenarios.md, docs/resultats/banc-stt/rapport.md, le code de src/agent/, src/backoffice/ et src/providers/agenda/, puis prompts/sessions/P1-06-qualification-fiche.md en entier.
2. Vérifie que P1-03, P1-04 et P1-07 sont fusionnées et que MISTRAL_API_KEY est présente (sans afficher sa valeur).
3. Vérifie l'URL en vigueur de l'API Adresse (BAN / Géoplateforme) et la documentation des sorties structurées de Mistral. Note la date.
4. Implémente la machine d'états, l'extraction structurée, la vérification d'adresse et l'enregistrement de la fiche.
5. Construis evals/ (au moins 60 conversations) et lance l'évaluation réelle. Publie les résultats dans la PR, sans les embellir.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-06.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-06 ✅, P1-12 ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Relancer l'évaluation (si la clé est disponible) et comparer aux chiffres de la PR.
- Ajouter 5 conversations adverses (appelant qui insiste pour un prix, qui demande l'adresse de l'artisan, qui donne une adresse inexistante) et vérifier le comportement.
