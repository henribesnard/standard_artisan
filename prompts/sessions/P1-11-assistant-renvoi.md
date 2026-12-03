# P1-11 — Assistant d'activation du renvoi et messagerie de secours

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S8 |
| **Environnement** | ☁️ Session cloud pour le code, puis 📱 **téléphone** du fondateur pour la recette (avec 💻 poste local si un déploiement est nécessaire) |
| **Clés API** | Pour l'appel de test automatique : variables du trunk SIP (`SIP_TRUNK_*` ou `TWILIO_*`) et `LIVEKIT_*` |
| **Domaines réseau** | Domaine du VPS |
| **Dépend de** | P1-10, P0-08 (matrice de renvoi et codes vérifiés) |
| **Tâches manuelles prérequises** | **H-15** (activation réelle sur le téléphone du fondateur et sur au moins une SIM de test) |
| **Débloque** | P1-13 |
| **Branche** | `session/P1-11-assistant-renvoi` |
| **Périmètre de fichiers** | `src/web/activation/`, `src/core/renvoi/`, `src/agent/` (appel de test, messagerie), tâches planifiées, `tests/renvoi/`, `README.md` |

## Contexte

Le renvoi conditionnel est le risque n°1 : codes différents selon les opérateurs, délai limité chez Orange, pas de menu sur iPhone, et **le renvoi remplace la messagerie vocale de l'artisan**. Parade de l'étude : assistant d'activation par opérateur, appel de test automatique, diagnostic quotidien, messagerie de secours. Mise en service visée : moins de 10 minutes.

## Objectif

Guider l'artisan pour activer le renvoi en un geste, vérifier qu'il fonctionne, le surveiller chaque jour, et ne jamais perdre un message.

## Livrables

1. `src/core/renvoi/` : table des opérateurs et codes issue de `docs/renvoi/codes-operateurs.md` et des résultats de la matrice (P0-08), génération des liens `tel:` (avec encodage correct de `*` et `#`) pour activer, vérifier et annuler.
2. Écran d'activation (application web) : choix de l'opérateur et du téléphone, bouton qui compose le code, consignes spécifiques iOS / Android, explication de la messagerie remplacée, bouton « annuler le renvoi ».
3. **Appel de test** : la plateforme appelle le 06 de l'artisan depuis le 09 ; l'artisan ne décroche pas ; on vérifie que l'appel revient sur le 09 et on affiche le résultat. Rappels sollicités uniquement, depuis le numéro 09 de la plateforme (invariant 5).
4. **Diagnostic quotidien** (opt-in de l'artisan) : appel de test automatique à heure fixe, alerte à l'artisan en cas d'échec.
5. **Messagerie de secours** : quand l'appelant refuse de parler à l'assistant ou en cas de panne du pipeline vocal, enregistrement d'un message vocal court (avec information RGPD) transmis à l'artisan.

## Critères d'acceptation

- [ ] Tests : liens `tel:` corrects pour chaque opérateur de la table.
- [ ] Tests : en cas de panne simulée du pipeline vocal, l'appel bascule en messagerie de secours.
- [ ] Recette manuelle : activation réussie sur le téléphone du fondateur, appel de test vert, annulation qui rétablit la messagerie de l'opérateur.
- [ ] Le diagnostic quotidien est désactivable et son coût estimé est affiché.
- [ ] Aucun appel sortant autre que l'appel de test vers le 06 de l'artisan.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-11 — Assistant d'activation du renvoi et messagerie de secours.

1. Lis CLAUDE.md (invariant 5) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/renvoi/, docs/resultats/matrice-renvoi.md, docs/portes/PORTE-0.md, le code de src/web/ et src/agent/, puis prompts/sessions/P1-11-assistant-renvoi.md en entier.
2. Vérifie que P1-10 est fusionnée.
3. Implémente la table des codes, l'écran d'activation, l'appel de test, le diagnostic quotidien et la messagerie de secours, avec tests.
4. Pousse et ouvre la PR. Écris dans la PR la liste de recette manuelle pour le fondateur (activation, appel de test, annulation, panne simulée).
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-11.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-11 ✅), sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Vérifier l'encodage des liens `tel:` (`*` et `#` encodés en `%2A` et `%23` si nécessaire) sur iOS et Android.
- Recette manuelle obligatoire (H-15) sur le téléphone du fondateur avant fusion.
