# P1-08 — SMS, e-mail et sortie universelle

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S7 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | `BREVO_API_KEY`, `SMS_SENDER_NAME`, `EMAIL_FROM`, `APP_BASE_URL` |
| **Domaines réseau** | `api.brevo.com` |
| **Dépend de** | P1-03, P0-08 (ADR-0004 canal SMS) |
| **Tâches manuelles prérequises** | **H-10** (compte Brevo, expéditeur SMS, domaine e-mail authentifié) |
| **Débloque** | P1-09, P1-13 |
| **Branche** | `session/P1-08-notifications` |
| **Périmètre de fichiers** | `src/providers/notifications/`, `src/core/messages/`, `src/backoffice/exports/`, `tests/notifications/`, `README.md` |

## Contexte

Après chaque appel : SMS récapitulatif au client avec le lien d'envoi de photos, fiche à l'artisan par SMS et e-mail. Les logiciels de devis n'ont pas d'API : **sortie universelle** (e-mail structuré, PDF, vCard, CSV). Contraintes : expéditeur alphanumérique sans réponse, **liens complets sur le domaine de la marque** (pas de raccourcisseur, filtré par la charte AF2M), et le SMS coûte plus cher que l'IA (3 SMS par appel au maximum).

## Objectif

L'interface de notification, l'adaptateur Brevo (SMS et e-mail), les modèles de messages et les exports de la fiche.

## Livrables

1. Interface `Notifications` (SMS, e-mail) avec suivi de statut et idempotence (pas de double envoi si l'agent rejoue un événement) ; adaptateur Brevo ; adaptateur de repli documenté (OVH SMS).
2. Modèles de messages versionnés (`src/core/messages/`) : récapitulatif client, lien photos, lien de correction d'adresse, fiche artisan (SMS court + e-mail complet), alerte urgence, validation de créneau « à confirmer », lien magique de connexion.
3. Garde automatique : tout lien sortant doit commencer par `APP_BASE_URL` ; tout domaine de raccourcisseur est refusé ; test bloquant.
4. Plafond de SMS par appel (configurable, 3 par défaut) et par numéro appelant (anti-abus).
5. Exports de la fiche : e-mail structuré, PDF, vCard du client, CSV (appels du mois).
6. Webhook de statut Brevo (délivré, échec) si disponible, sinon interrogation.

## Critères d'acceptation

- [ ] Tests : aucun message ne contient de lien hors domaine de marque ni de raccourcisseur.
- [ ] Tests : idempotence (même événement deux fois = un seul envoi) et plafond par appel.
- [ ] Envoi réel d'un SMS et d'un e-mail vers les coordonnées du fondateur (si la clé est présente), preuve sans numéro complet.
- [ ] Le PDF, la vCard et le CSV s'ouvrent dans des outils standards (vérification automatique de format).
- [ ] La fiche e-mail contient tous les champs obligatoires de `fiche-type.md`.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-08 — SMS, e-mail et sortie universelle.

1. Lis CLAUDE.md (invariant 7) et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/decisions/ADR-0004-*.md, docs/specs/fiche-type.md et urgences.md, le code de src/backoffice/, puis prompts/sessions/P1-08-sms-email-exports.md en entier.
2. Vérifie que P1-03 est fusionnée et quelles variables Brevo sont présentes (sans afficher leur valeur).
3. Consulte la documentation en vigueur de l'API Brevo (SMS transactionnels, e-mails, webhooks) et les règles d'expéditeur SMS en France. Note la date.
4. Implémente interface, adaptateur, modèles, gardes, plafonds et exports, avec tests.
5. Si la clé est présente, envoie un SMS et un e-mail de test vers les coordonnées que je te donnerai, et joins la preuve expurgée. Sinon, écris « envoi réel non exécuté » dans la PR.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-08.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-08 ✅, P1-09 ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Injecter dans un modèle un lien `bit.ly` ou un domaine tiers et vérifier que l'envoi est refusé.
- Compter les SMS envoyés pour un appel complet simulé (≤ 3).
