# P0-07 — Kit entretiens artisans et partenariats éditeurs

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S1 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Recherche web (sites des éditeurs, CAPEB, FFB) |
| **Dépend de** | P-00 |
| **Tâches manuelles prérequises** | Aucune. Prépare **H-06** (entretiens) et **H-07** (prise de contact éditeurs) |
| **Débloque** | H-06, H-07, puis P0-08 et le recrutement des pilotes (P1-14) |
| **Branche** | `session/P0-07-kit-entretiens` |
| **Périmètre de fichiers** | `docs/entretiens/`, `docs/partenariats/`, `docs/resultats/entretiens-synthese.md`, `docs/resultats/partenariats-editeurs.md`, `README.md`, `docs/TACHES_MANUELLES.md` |

## Contexte

L'étude prévoit 15 entretiens d'artisans et des rendez-vous avec Obat, Tolteck et Extrabat. Questions ouvertes à éclairer : part d'artisans avec un agenda numérique (4), canal de réponse SMS (5), partenariat ou API privée avec les logiciels de devis (3), positionnement direct ou marque blanche (7). Le premier facteur de churn observé est l'abandon pendant la configuration.

## Objectif

Donner au fondateur les outils pour mener les entretiens et les prises de contact, et une grille de synthèse qui alimente la porte 0.

## Livrables

1. `docs/entretiens/guide.md` : guide d'entretien de 30 minutes (sans orienter vers la solution) : appels manqués aujourd'hui, comment ils sont rappelés, outils (agenda, devis), réaction à un assistant IA, prix acceptable, conditions pour être pilote. Inclure la démonstration du renvoi et la question de la messagerie vocale écrasée.
2. `docs/entretiens/recrutement.md` : où trouver 15 artisans (réseau, CAPEB, FFB, groupes locaux), message d'approche, critères de diversité (métier, taille, opérateur mobile, iOS / Android).
3. `docs/resultats/entretiens-synthese.md` : grille de synthèse **anonymisée** (code artisan, métier, taille, opérateur, téléphone, agenda numérique oui / non, logiciel de devis, intérêt, prix, pilote oui / non) et règles de calcul pour la porte 0.
4. `docs/partenariats/courriels-editeurs.md` : brouillons de courriels pour Obat, Tolteck, Extrabat (et Batappli), avec ce qu'on demande (API privée, import, marque blanche) et ce qu'on apporte.
5. `docs/partenariats/fiches-editeurs.md` : ce qu'on sait de chaque éditeur (API, connecteurs, contacts publics), sources datées.
6. `docs/resultats/partenariats-editeurs.md` : tableau de suivi des contacts à remplir.

## Critères d'acceptation

- [ ] Le guide ne comporte pas de question fermée qui suggère la réponse.
- [ ] La grille de synthèse permet de calculer les critères complémentaires de la porte 0 (besoin confirmé, nombre de pilotes).
- [ ] Les courriels sont prêts à envoyer, courts, sans promesse chiffrée.
- [ ] Les informations sur les éditeurs sont sourcées et datées.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-07 — Kit entretiens artisans et partenariats éditeurs.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, l'étude (Intégrations, Économie unitaire, Freins et risques, Questions ouvertes), puis prompts/sessions/P0-07-kit-entretiens-partenariats.md en entier.
2. Recherche sur le web l'état des API et intégrations d'Obat, Tolteck, Extrabat et Batappli, et les canaux de contact partenaires. Sources datées.
3. Rédige les livrables de la fiche. N'envoie aucun courriel : ce sont des brouillons pour le fondateur.
4. Mets à jour docs/TACHES_MANUELLES.md : H-06 et H-07 pointent vers ces documents.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-07.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-07 ✅), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Relire le guide en se mettant à la place d'un plombier pressé : 30 minutes tiennent-elles ?
- Vérifier qu'aucun courriel ne promet de chiffre d'affaires ni de résultat (risque de communication trompeuse relevé par l'étude).
