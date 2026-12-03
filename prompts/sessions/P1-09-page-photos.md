# P1-09 — Page d'envoi de photos

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S7 |
| **Environnement** | ☁️ Session cloud (tests navigateur avec Playwright, déjà installé) |
| **Clés API** | Aucune |
| **Domaines réseau** | Gestionnaires de paquets |
| **Dépend de** | P1-03, P1-08 |
| **Tâches manuelles prérequises** | Aucune (domaine et TLS déjà en place via H-09 et P1-01) |
| **Débloque** | P1-13 |
| **Branche** | `session/P1-09-photos` |
| **Périmètre de fichiers** | `src/web/photos/`, routes associées dans `src/backoffice/`, `tests/photos/`, `README.md` |

## Contexte

Pas de MMS : le client reçoit un SMS avec un lien vers une page d'envoi. Exigences : jeton à usage unique et expiration courte, compression et suppression des données EXIF (dont la position GPS) **dans le navigateur**, rattachement automatique à la fiche.

## Objectif

Une page mobile, sans compte, qui permet au client d'envoyer jusqu'à N photos en quelques secondes, en toute sécurité.

## Livrables

1. Génération de jetons (aléatoires, à usage unique ou limité, expiration configurable, liés à une fiche), stockage haché.
2. Page mobile légère : choix ou prise de photo, compression et ré-encodage côté navigateur (qui supprime les EXIF), barre de progression, message de confirmation. Fonctionne sur Safari iOS et Chrome Android récents.
3. Côté serveur : vérification du type réel, taille maximale, nouveau contrôle et suppression des métadonnées, stockage dans l'UE, rattachement à la fiche, notification à l'artisan (interface P1-08).
4. Protection : limitation de débit, jeton expiré ou déjà utilisé refusé proprement, pas d'indexation (en-têtes `noindex`).
5. Rétention des photos alignée sur `docs/specs/modele-donnees.md`.

## Critères d'acceptation

- [ ] Test : une image avec position GPS en EXIF est stockée **sans** EXIF.
- [ ] Test : jeton expiré, réutilisé ou d'une autre fiche refusé.
- [ ] Test navigateur Playwright en émulation iPhone et Android : envoi réussi.
- [ ] Fichier non image ou trop gros refusé.
- [ ] La page affiche le nom de l'entreprise de l'artisan mais aucune autre donnée de la fiche.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-09 — Page d'envoi de photos.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/specs/modele-donnees.md, le code de src/backoffice/ et src/providers/notifications/, puis prompts/sessions/P1-09-page-photos.md en entier.
2. Vérifie que P1-03 et P1-08 sont fusionnées.
3. Implémente jetons, page, traitement serveur et protections. Pour les tests navigateur, utilise Playwright déjà installé (ne le réinstalle pas).
4. Fais passer les tests, dont ceux sur les EXIF avec une image de test contenant une position GPS fictive.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-09.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-09 ✅), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Envoyer une image avec EXIF GPS et inspecter le fichier stocké.
- Tenter d'accéder à la fiche via le jeton photo (doit échouer).
