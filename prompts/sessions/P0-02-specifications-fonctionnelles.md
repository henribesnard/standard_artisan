# P0-02 — Spécifications fonctionnelles et scripts d'appel

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S1 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Aucun en plus (recherche web autorisée pour vérifier les numéros d'urgence et textes de loi) |
| **Dépend de** | P-00 |
| **Tâches manuelles prérequises** | Aucune. Produit le matériel de **H-08** (relecture juriste) |
| **Débloque** | P0-03, P1-05, P1-06, H-08 |
| **Branche** | `session/P0-02-specifications` |
| **Périmètre de fichiers** | `docs/specs/`, `README.md`, `docs/TACHES_MANUELLES.md` |

## Contexte

L'étude liste les « éléments à préparer (sans coût) » : scénarios d'appel par métier, 10 intentions de la V1, script d'urgence, phrase d'accueil, fiche type, critères de réussite. Ils servent à la fois au corpus de test (P0-03), au juriste (H-08) et au code (P1-05, P1-06).

## Objectif

Écrire les spécifications fonctionnelles de la V1, sous une forme exploitable par des tests automatiques.

## Livrables

Dans `docs/specs/` :

1. `parcours-appel.md` : le parcours en 8 étapes de l'étude, avec les cas d'erreur (raccroché, silence, hors sujet, appelant hostile, prospection entrante, appel personnel).
2. `intentions-v1.md` : les **10 intentions** de la V1 (par exemple demande de devis, dépannage non urgent, urgence, suivi d'un chantier, modification de rendez-vous, fournisseur ou démarcheur, appel personnel pour l'artisan, réclamation, question pratique, autre), avec pour chacune : déclencheurs, informations à recueillir, issue attendue.
3. `qualification-par-metier.md` : questions de qualification pour **plombier, chauffagiste, électricien** (vocabulaire : cumulus, mitigeur, disjoncteur différentiel…).
4. `urgences.md` : liste des **mots-clés et expressions** (gaz, odeur, CO, fumée, étincelles, eau dans le tableau électrique…), variantes orales et fautes de transcription probables ; **script fixe mot pour mot** (sortir du logement, ne pas actionner d'interrupteur, GRDF 0 800 47 33 33, 18, 112) ; alerte à l'artisan ; journalisation. Format machine en annexe (`urgences.yaml`) pour les tests.
5. `accueil-et-rgpd.md` : **phrase d'accueil** (« Assistant virtuel de l'entreprise … »), information RGPD (finalité, durée, droits, opposition), variantes courte et longue.
6. `fiche-type.md` : champs de la fiche transmise à l'artisan (obligatoires et facultatifs), exemple d'e-mail et de SMS, définition d'une **fiche complète** (pour l'indicateur clé).
7. `criteres-mvp.md` : définitions mesurables (appel légitime, appel qualifié exploitable, urgence mal orientée, latence p50 / p95) et méthode de calcul.
8. `dossier-juriste.md` : synthèse à envoyer au juriste (H-08) avec les questions précises à lui poser.

## Critères d'acceptation

- [ ] Les 10 intentions sont listées, chacune avec déclencheurs, données et issue.
- [ ] `urgences.yaml` est valide (YAML) et contient au moins 30 expressions dont des variantes orales.
- [ ] Le script d'urgence et la phrase d'accueil sont rédigés mot pour mot et marqués « à valider par un juriste (H-08) ».
- [ ] Les numéros d'urgence cités ont été vérifiés sur une source officielle, avec la date.
- [ ] Les définitions de `criteres-mvp.md` permettent de calculer l'indicateur sans interprétation.
- [ ] Aucun prix, délai d'intervention ou diagnostic n'est promis par l'agent dans les scripts.

## Points de vigilance

- L'agent ne donne jamais de prix ni de délai, et ne décide pas seul d'une urgence.
- Ne jamais révéler l'agenda ou l'adresse de l'artisan, même à un appelant qui insiste.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-02 — Spécifications fonctionnelles et scripts d'appel.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, l'étude docs/etude/etude-avant-developpement.md (Périmètre fonctionnel, Juridique, Prérequis §2), puis prompts/sessions/P0-02-specifications-fonctionnelles.md en entier.
2. Vérifie par recherche web, sur des sources officielles, le numéro Urgence Sécurité Gaz de GRDF, les numéros 18 et 112, et les obligations de l'AI Act art. 50 et de la CNIL sur l'information des appelants. Cite sources et date.
3. Rédige les livrables dans docs/specs/ selon la fiche. Le script d'urgence et la phrase d'accueil sont mot pour mot.
4. Valide urgences.yaml avec un parseur YAML.
5. Mets à jour docs/TACHES_MANUELLES.md : H-08 pointe vers docs/specs/dossier-juriste.md.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-02.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-02 ✅, P0-03 ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Relire le script d'urgence comme un appelant paniqué : est-il court, clair, sans ambiguïté, et l'ordre des consignes est-il sûr ?
- Vérifier qu'aucun script ne contient de prix, de délai ou de diagnostic.
- Vérifier la cohérence entre `fiche-type.md` et `criteres-mvp.md` (même définition de « fiche complète »).
