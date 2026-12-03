## Rapport de recette — [P-00] Planification des sessions d'agents jusqu'au MVP (cycle 1)

**Verdict : À CORRIGER** (aucun bloquant, 1 majeur, 9 mineurs)

Commit recetté : `c653bf9` · Environnement : ☁️ · Date : 2026-12-03 · Agent de recette distinct de l'auteur, contexte vierge.

### Exécution
- Lecture des 38 fichiers et script de contrôle croisé : sections présentes dans les 22 fiches, 0 lien relatif cassé, `.env.example` et `ENVIRONNEMENTS.md` cohérents, H-01 à H-15 tous définis.
- Dépendances « P » identiques entre README et fiches ; le graphe mermaid en est une réduction transitive cohérente.
- `git log -p` : aucun secret ni donnée personnelle. `.env` et `corpus/` bien ignorés.
- ADR-0001 à 0006 cohérents entre PROCESSUS.md et les sessions.

### Critères du cahier des charges
Tous OK : sessions jusqu'au MVP, étape actuelle et suivante lisibles, documentation et un prompt par session, environnement et clés par prompt, recette par un agent distinct, tâches manuelles de phase 0 identifiées, aucun secret. Couverture de l'étude complète, sauf deux lacunes mineures (clauses de CGV, question ouverte 6).

### Défauts
| Gravité | Description | Correction attendue |
| --- | --- | --- |
| MAJEUR | P1-07 suppose l'agent (P1-04) et le dialogue (P1-06) sans en dépendre | Ajouter les dépendances, ou limiter P1-07 à une interface et déplacer l'intégration au dialogue |
| MINEUR | H-01, H-11 et H-12 manquent dans la colonne « Dépend de » du README (P0-05, P1-07, P1-14) | Les ajouter |
| MINEUR | La règle « même ligne du calendrier = parallèle » est fausse (S2, S3, S5, S7 ; P1-05 et P1-06 sur `src/agent/`) | Reformuler la règle et donner l'ordre de fusion |
| MINEUR | Critères de porte 0 « 8 sur 15 » et « 5 pilotes » présentés comme venant de l'étude | Les marquer « proposés, à valider » |
| MINEUR | H-09 placée en S1 dans ROADMAP et en S3 dans TACHES_MANUELLES | Aligner |
| MINEUR | Clauses de CGV de l'étude absentes de H-12 et de P1-13 | Les lister |
| MINEUR | Question ouverte 6 (directive 2024/2853) non attribuée | L'attribuer à H-12 |
| MINEUR | Champs « Débloque » non réciproques (P0-03, P0-08, P1-07, P1-10) | Compléter |
| MINEUR | Clés incohérentes (TWILIO pour P0-03, Deepgram facultatif, LIVEKIT pour P1-11) | Aligner |
| MINEUR | Arbitrage du corpus (30-50 contre 200 appels) non signalé | Le mentionner, avec son effet sur la confiance de la porte 0 |

### Recette manuelle avant fusion
- [ ] Créer `main` depuis `9b849c4`, ouvrir la PR, vérifier son numéro dans le README.
- [ ] Valider ou retirer les critères complémentaires de la porte 0.

### Remarques non bloquantes
Variante de RECETTE.md pour une PR de documentation ; H-03 absent du README ; nombre de SIM à préciser ; `data/` trop large dans `.gitignore` ; « Points de vigilance » absente de 15 fiches ; tâches H-xx absentes du graphe mermaid. Chiffres repris de l'étude vérifiés exacts.

Corrections : commit `726cd81`.
