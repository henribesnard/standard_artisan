# P1-13 — Recette bout en bout et mise en production pilote

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S9 |
| **Environnement** | 💻 **Poste local** (déploiement, accès VPS) + 📱 **téléphone(s)** pour la campagne d'appels |
| **Clés API** | Toutes celles de la production : `MISTRAL_API_KEY`, clé du STT retenu, `LIVEKIT_*`, `SIP_TRUNK_*` ou `TWILIO_*`, `BREVO_API_KEY`, `GOOGLE_OAUTH_*`, `DATABASE_URL`, `APP_BASE_URL`, `APP_SECRET_KEY` (sur le VPS et dans le `.env` local) |
| **Domaines réseau** | Tous les fournisseurs |
| **Dépend de** | P1-05, P1-06, P1-07, P1-08, P1-09, P1-10, P1-11, P1-12 |
| **Tâches manuelles prérequises** | **H-08** (script d'urgence et accueil validés par le juriste), **H-12** (structure, RC Pro, CGV, DPA), **H-15** (campagne d'appels) |
| **Débloque** | P1-14 |
| **Branche** | `session/P1-13-recette-e2e` |
| **Périmètre de fichiers** | `tests/e2e/`, `docs/recette/`, `docs/exploitation/`, `infra/` (corrections), corrections de défauts bloquants uniquement, `README.md` |

## Contexte

Toutes les briques sont fusionnées. Avant d'ouvrir le service à de vrais clients d'artisans, il faut prouver le parcours complet en conditions réelles, vérifier la conformité et préparer l'exploitation. Critères MVP : ≥ 50 % d'appels qualifiés exploitables, p95 < 1,5 s, **0 urgence mal orientée**.

## Objectif

Une campagne de recette bout en bout sur le vrai réseau téléphonique, la mise en production du service pour les pilotes, et un dossier de conformité.

## Livrables

1. `docs/recette/plan-e2e.md` : au moins 40 appels scénarisés (tirés de `docs/corpus/scenarios.md`), dont 10 urgences et 5 appels adverses, avec le résultat attendu de chacun.
2. Exécution de la campagne par le fondateur (et 1 ou 2 proches), renvoyée depuis le 06 d'un artisan fictif ; résultats dans `docs/recette/resultats-e2e.md` (indicateurs calculés par P1-12).
3. Corrections des défauts **bloquants** trouvés (le reste devient des suites proposées).
4. `docs/recette/conformite.md` : liste de vérification (annonce IA, information RGPD, audio désactivé par défaut, durées de conservation, DPA signé avec chaque artisan, CGV comprenant les clauses de l'étude (obligation de moyens, artisan maître du rendez-vous et du devis, exclusion des urgences vitales, aucune promesse chiffrée, pas d'engagement de durée), RC Pro couvrant le logiciel, mention « script validé par le juriste » avec date, aucun appel sortant de prospection, hébergement UE et liste des sous-traitants).
5. Mise en production : déploiement par le runbook, garde « script non validé » levée seulement si H-08 est fait, sauvegardes vérifiées, alertes actives, procédure de retour arrière testée.
6. `docs/exploitation/incident.md` : que faire si le pipeline vocal tombe (messagerie de secours), si l'opérateur SIP tombe, si une urgence est mal orientée (procédure immédiate).

## Critères d'acceptation

- [ ] 10 urgences sur 10 orientées correctement (sinon : bloquant, pas de production).
- [ ] Indicateur clé et p95 mesurés sur la campagne, publiés tels quels.
- [ ] Liste de conformité entièrement cochée, avec preuves ou références.
- [ ] Retour arrière testé.
- [ ] Le service est en production et un appel renvoyé depuis le 06 du fondateur aboutit.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français, sur le poste local du fondateur.
Tu exécutes la session P1-13 — Recette bout en bout et mise en production pilote.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ROADMAP.md, docs/specs/, docs/exploitation/, docs/decisions/, docs/TACHES_MANUELLES.md, puis prompts/sessions/P1-13-recette-e2e-production.md en entier.
2. Vérifie que P1-05 à P1-12 sont fusionnées et que H-08 et H-12 sont faits. Si H-08 n'est pas fait, tu peux préparer et tester en préproduction, mais pas lever la garde « script non validé » ni ouvrir à de vrais clients. Dis-le clairement.
3. Rédige docs/recette/plan-e2e.md. Déploie en préproduction par le runbook.
4. Guide-moi pour la campagne d'appels par séries de 10. Après chaque série, calcule les indicateurs et analyse les échecs. Corrige uniquement les défauts bloquants.
5. Rédige resultats-e2e.md, conformite.md et incident.md. Teste le retour arrière.
6. Mets en production si et seulement si tous les critères d'acceptation sont atteints. Sinon, arrête-toi et présente l'écart.
7. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-13.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-13 ✅, P1-14 ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Vérifier chaque ligne de `conformite.md` contre sa preuve.
- Recalculer l'indicateur clé à partir des résultats bruts anonymisés.
- Recette manuelle (H-15) : le fondateur appelle en production avec une urgence et un appel normal.
