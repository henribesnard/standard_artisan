# P0-04 — Banc d'essai STT : outillage

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S2 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY` : **facultatives**, pour un test de fumée sur un audio de synthèse uniquement. Sans elles, les adaptateurs sont testés avec des doubles et le test réel est marqué « non exécuté ». |
| **Domaines réseau** | `api.mistral.ai`, `api.gladia.io`, `api.deepgram.com`, `api-adresse.data.gouv.fr`, `data.geopf.fr` |
| **Dépend de** | P0-01 (socle), P0-03 (format d'annotation) |
| **Tâches manuelles prérequises** | H-01 pour le test de fumée réel |
| **Débloque** | P0-05 |
| **Branche** | `session/P0-04-banc-stt` |
| **Périmètre de fichiers** | `bench/`, `src/providers/stt/` (interface + adaptateurs), `tests/bench/`, `docs/resultats/banc-stt/FORMAT.md`, `README.md` |

## Contexte

Le choix du fournisseur de transcription est le premier risque technique. Le protocole de l'étude : comparer Voxtral 3, Gladia Solaria-3 et Deepgram Nova-3 sur de l'audio téléphonique à 8 kHz, mesurer le taux d'erreur global (WER), le taux d'erreur sur les adresses et les noms, et la latence p95. L'abstraction des fournisseurs écrite ici sera **réutilisée en production** (P1-04).

## Objectif

Un outil en ligne de commande qui prend un corpus annoté (format P0-03), le transcrit avec chaque fournisseur en mode temps réel simulé (flux à cadence réelle), puis produit un rapport comparatif reproductible.

## Livrables

1. `src/providers/stt/` : interface commune (flux audio → transcriptions partielles et finales avec horodatage) et trois adaptateurs (Mistral Voxtral Realtime, Gladia, Deepgram). Les identifiants de modèle sont en configuration, pas en dur.
2. `bench/` :
   - lecture du manifeste et des références annotées ;
   - lecture audio, rééchantillonnage contrôlé à 8 kHz, envoi **en temps réel** (cadence de 20 ms) pour mesurer une latence réaliste ;
   - métriques : WER global normalisé (règles de normalisation documentées), **taux d'erreur par entité** (adresse, code postal, commune, nom, vocabulaire métier), latence du premier mot et de la transcription finale après fin de parole (p50, p95) ;
   - **post-traitement BAN** : géocodage de l'adresse extraite et mesure du taux d'erreur d'adresse **avant et après** BAN ;
   - coût estimé par minute selon les tarifs en configuration ;
   - sorties : CSV par appel, rapport Markdown agrégé, graphiques facultatifs.
3. Tests unitaires des métriques (cas connus de WER, d'erreurs d'entité) et des adaptateurs avec des doubles.
4. `docs/resultats/banc-stt/FORMAT.md` : description des sorties et procédure d'exécution pour P0-05.
5. Mini-corpus **synthétique** de test (audio généré, aucune voix réelle), stocké hors dépôt ou généré à la volée par un script.

## Critères d'acceptation

- [ ] `uv run pytest tests/bench` passe sans clé ni réseau.
- [ ] Les métriques sont validées par des tests sur des exemples calculés à la main.
- [ ] Une commande unique lance le banc sur un dossier de corpus et produit CSV et rapport.
- [ ] Les trois adaptateurs implémentent la même interface ; ajouter un quatrième fournisseur ne demande pas de toucher au code du banc.
- [ ] Si les clés sont présentes : test de fumée réel sur l'audio synthétique, sorties jointes à la PR. Sinon, la PR indique clairement « test réel non exécuté ».
- [ ] La documentation des API utilisées (versions, noms de modèles, paramètres de latence) a été vérifiée, avec la date.

## Points de vigilance

- Ne pas présenter un résultat sur audio synthétique comme une mesure de qualité.
- L'audio réel du corpus ne doit jamais transiter par le dépôt ni par une session cloud : P0-05 se fait sur le poste local.
- Mesurer la latence de bout en bout côté client, pas celle annoncée par le fournisseur.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-04 — Banc d'essai STT : outillage.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/decisions/ADR-0001-*.md, docs/corpus/ (format d'annotation de P0-03), l'étude (Voix et IA), puis prompts/sessions/P0-04-banc-stt-outillage.md en entier.
2. Vérifie que P0-01 et P0-03 sont fusionnées. Vérifie quelles variables parmi MISTRAL_API_KEY, GLADIA_API_KEY, DEEPGRAM_API_KEY sont présentes (sans jamais afficher leur valeur).
3. Consulte la documentation en vigueur des API temps réel de Mistral (Voxtral Realtime), Gladia (Solaria) et Deepgram (Nova-3), et de l'API Adresse (URL actuelle). Note versions et dates.
4. Implémente l'interface STT, les adaptateurs et le banc selon la fiche. Teste les métriques sur des cas calculés à la main.
5. Si des clés sont présentes, exécute un test de fumée sur un audio synthétique et joins les sorties. Sinon écris « test réel non exécuté » dans la PR.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-04.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-04 ✅ ; P0-05 reste 🔒 tant que H-04 n'est pas fait), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recalculer à la main le WER et l'erreur d'adresse sur 2 cas de test et comparer.
- Vérifier que l'envoi audio est cadencé en temps réel (sinon la latence mesurée est fausse).
- Vérifier que `src/core/` n'importe pas les adaptateurs et que les clés ne sont jamais journalisées.
