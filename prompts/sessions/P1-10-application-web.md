# P1-10 — Application web de l'artisan

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S7 |
| **Environnement** | ☁️ Session cloud (tests navigateur avec Playwright) |
| **Clés API** | Aucune |
| **Domaines réseau** | Gestionnaires de paquets |
| **Dépend de** | P1-03, P1-07 |
| **Tâches manuelles prérequises** | Aucune |
| **Débloque** | P1-11, P1-13 |
| **Branche** | `session/P1-10-app-web` |
| **Périmètre de fichiers** | `src/web/` (hors `photos/`), routes associées dans `src/backoffice/`, `tests/web/`, `README.md` |

## Contexte

L'artisan consulte ses appels sur son téléphone, entre deux chantiers. Le premier facteur de churn est l'abandon pendant la configuration : l'application doit être simple, mobile d'abord, et rendre visible la valeur (appels sauvés, rendez-vous posés).

## Objectif

L'application web de l'artisan : connexion, liste des appels et fiches, détail, rendez-vous, réglages.

## Livrables

1. Connexion par lien magique ou code (P1-03), session sécurisée, déconnexion.
2. Accueil : compteurs de la semaine (appels reçus, appels qualifiés, rendez-vous posés, urgences), liste des derniers appels avec statut.
3. Détail d'un appel : fiche, transcription si conservée, photos, rendez-vous, actions (rappeler depuis son téléphone via lien `tel:`, marquer traité, confirmer ou refuser un créneau « à confirmer », signaler une erreur de l'agent pour la revue hebdomadaire).
4. Réglages : nom de l'entreprise (utilisé dans l'annonce), métier, horaires, créneaux types, agenda connecté (P1-07), destinataires des notifications, enregistrement audio activé ou non (désactivé par défaut).
5. Exports (P1-08) accessibles depuis la liste.
6. Accessibilité de base et rendu correct à 360 px de large.

## Critères d'acceptation

- [ ] Tests Playwright des parcours : connexion, consulter une fiche, confirmer un créneau, changer un réglage.
- [ ] Rendu vérifié à 360 px et 1280 px (captures jointes, données fictives).
- [ ] Aucune page accessible sans session ; aucune donnée d'un autre artisan accessible (tests).
- [ ] L'enregistrement audio est désactivé par défaut et son activation affiche l'information RGPD.
- [ ] Protection CSRF sur les formulaires.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-10 — Application web de l'artisan.

1. Lis CLAUDE.md (invariant 4) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/decisions/ADR-0001-*.md (rendu web), docs/specs/, docs/resultats/entretiens-synthese.md (attentes des artisans), le code de src/backoffice/ et src/providers/agenda/, puis prompts/sessions/P1-10-application-web.md en entier.
2. Vérifie que P1-03 et P1-07 sont fusionnées.
3. Implémente les écrans et parcours, mobile d'abord. Utilise Playwright déjà installé pour les tests et les captures (données fictives uniquement).
4. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-10.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-10 ✅, P1-11 ⏳ si P0-08 est fusionnée), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Parcourir l'application en émulation mobile avec un artisan fictif, comme un artisan pressé : combien de clics pour rappeler un client ?
- Tenter l'accès direct à une URL de fiche d'un autre artisan.
