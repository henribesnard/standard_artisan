# P0-08 — Revue de la porte 0

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · fin S3 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Recherche web (tarifs et conditions OVHcloud, Twilio, Brevo à jour) |
| **Dépend de** | P0-05, P0-06, P0-07 |
| **Tâches manuelles prérequises** | **H-05** (matrice remplie), **H-06** (synthèse des entretiens remplie), **H-07** (suivi éditeurs rempli), **H-02** (opérateur choisi ou commandé) |
| **Débloque** | Toute la phase 1 (directement P1-01, P1-03, P1-08, P1-11) |
| **Branche** | `session/P0-08-porte-0` |
| **Périmètre de fichiers** | `docs/portes/PORTE-0.md`, `docs/decisions/ADR-0003-*.md`, `docs/decisions/ADR-0004-*.md`, `docs/ROADMAP.md`, `prompts/sessions/P1-*.md` (ajustements), `README.md` |

## Contexte

Les tests de risque sont faits. Il faut décider, sur des mesures, si on passe au MVP, et ajuster le plan de la phase 1 avec ce qu'on a appris.

## Objectif

Rédiger le compte rendu de la porte 0 avec une proposition GO / NO GO, les ADR opérateur et SMS, et ajuster les sessions de la phase 1.

## Livrables

1. `docs/portes/PORTE-0.md` : pour chaque critère (adresses < 10 % après BAN, renvoi ≥ 3/4 opérateurs ; et, en critères complémentaires proposés par la planification et à valider par le fondateur, besoin confirmé et pilotes) : mesure, source (fichier de résultats), atteint ou non ; risques résiduels ; **proposition** GO / GO sous conditions / NO GO ; plan B en cas de NO GO ; case « Décision du fondateur » laissée vide.
2. `docs/decisions/ADR-0003-operateur-sip.md` : OVHcloud ou Twilio (ou Telnyx), sur la base de H-02, du MAN, du coût et des retours de la matrice.
3. `docs/decisions/ADR-0004-canal-sms.md` : expéditeur alphanumérique (sans réponse) et canal de réponse (numéro 09, WhatsApp ou lien), selon les entretiens et les règles AF2M.
4. Ajustement de `docs/ROADMAP.md` et des fichiers `prompts/sessions/P1-*.md` si les résultats l'exigent (par exemple : fournisseur STT retenu inscrit dans P1-04, Outlook retiré ou ajouté dans P1-07 selon la part d'agendas numériques). Chaque modification est listée dans la PR.
5. Réponses aux questions ouvertes 1 à 5 et 7 de l'étude, avec le niveau de confiance. La question 6 (directive 2024/2853, RC Pro) relève de H-12 : en rappeler l'état.

## Critères d'acceptation

- [ ] Chaque critère de la porte cite sa source dans `docs/resultats/`.
- [ ] La proposition est cohérente avec les mesures (pas de GO si un critère bloquant est manqué sans plan B explicite).
- [ ] Les ADR-0003 et 0004 sont rédigés au format du modèle.
- [ ] Les ajustements des sessions P1 sont listés et justifiés.
- [ ] La case « Décision du fondateur » est vide (c'est lui qui la remplit avant de fusionner).

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-08 — Revue de la porte 0.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ROADMAP.md, docs/portes/README.md, tout docs/resultats/, docs/decisions/, puis prompts/sessions/P0-08-revue-porte-0.md en entier.
2. Vérifie que P0-05, P0-06 et P0-07 sont fusionnées et que les fichiers de résultats de H-05, H-06 et H-07 sont remplis. S'il en manque un, arrête-toi et dis lequel.
3. Vérifie sur le web les conditions et tarifs actuels des opérateurs (OVHcloud, Twilio) et de Brevo pour les SMS. Sources datées.
4. Rédige PORTE-0.md, ADR-0003 et ADR-0004, puis ajuste docs/ROADMAP.md (le plan) et les fichiers P1-*.md si nécessaire.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-08.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-08 ✅, phase en cours = Phase 1, P1-01 et P1-03 ⏳ si GO), PR vers main, sans fusionner. Précise dans la PR que le fondateur doit remplir « Décision du fondateur » avant de fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recalculer chaque critère à partir des fichiers de résultats.
- Vérifier que les ajustements des sessions P1 ne cassent pas le graphe de dépendances de la ROADMAP.
- Rappeler au fondateur, dans la liste de recette manuelle, de remplir la décision.
