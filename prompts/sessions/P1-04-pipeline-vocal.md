# P1-04 — Pipeline vocal multi-fournisseurs et latence

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S5 |
| **Environnement** | ☁️ Session cloud pour le code et les tests avec doubles, puis 💻 **poste local** + 📱 **téléphone** pour les mesures réelles |
| **Clés API** | `MISTRAL_API_KEY` (LLM Small 4, Voxtral TTS, et STT si retenu), clé du STT retenu par ADR-0002 (`GLADIA_API_KEY` ou `DEEPGRAM_API_KEY`), `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` |
| **Domaines réseau** | `api.mistral.ai`, domaine du STT retenu, domaine du VPS |
| **Dépend de** | P1-02, P0-05 (ADR-0002) |
| **Tâches manuelles prérequises** | **H-15** (appels de mesure) |
| **Débloque** | P1-05, P1-06 |
| **Branche** | `session/P1-04-pipeline-vocal` |
| **Périmètre de fichiers** | `src/agent/`, `src/providers/` (TTS, LLM ; STT réutilisé de P0-04), `tests/agent/`, `docs/decisions/ADR-0006-*.md`, `docs/exploitation/latence.md`, `README.md` |

## Contexte

Latence visée : 600 à 900 ms au p50 et moins de 1,5 s au p95, téléphonie comprise. La détection de fin de tour est le principal goulot (dans une étude LiveKit, 31 % des réponses attendaient le maximum de 2,5 s). Les fournisseurs doivent être interchangeables par configuration (Voxtral 3 est en préversion).

## Objectif

Le pipeline STT → LLM → TTS dans LiveKit Agents, avec annonce IA, phrases d'attente, réglages de fin de tour, interruption par la voix, bascule de fournisseur et mesure continue de la latence.

## Livrables

1. Interfaces TTS et LLM dans `src/providers/` (même principe que STT), adaptateurs Mistral (Small 4, Voxtral TTS 3) et au moins un adaptateur de repli par couche (STT de repli d'ADR-0002 ; TTS de repli documenté, implémenté si une clé est disponible).
2. Agent principal : annonce IA et RGPD en première phrase (texte de `docs/specs/accueil-et-rgpd.md`), conversation simple (sans la qualification complète, qui vient en P1-06), interruption par la voix, phrases d'attente (« je note… ») si le LLM dépasse un seuil.
3. **Bascule automatique** : si un fournisseur échoue ou dépasse un délai, passage au repli en cours d'appel sans raccrocher, journalisé.
4. Réglages de détection d'activité vocale et de fin de tour en configuration, avec les valeurs retenues et leur justification.
5. Instrumentation : pour chaque tour, durées STT final, LLM premier jeton, TTS premier son, total ; écriture dans l'appel (back-office P1-03 si fusionné, sinon journal structuré).
6. `docs/exploitation/latence.md` : méthode de mesure, résultats de 20 appels réels (p50, p95), réglages essayés.
7. `docs/decisions/ADR-0006-tts-voix.md` : voix française retenue et repli.

## Critères d'acceptation

- [ ] Tests avec doubles : la bascule de fournisseur fonctionne en cours d'appel.
- [ ] La première phrase prononcée est toujours l'annonce IA (test automatique).
- [ ] Mesures réelles sur 20 appels : p50 et p95 publiés ; objectif p95 < 1,5 s atteint ou écart expliqué avec un plan.
- [ ] Changer de fournisseur se fait par configuration, sans modifier `src/core/` ni l'agent.
- [ ] Aucune clé journalisée.

## Prompt à lancer

Étape ☁️ :

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-04 — Pipeline vocal multi-fournisseurs et latence, partie cloud.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ARCHITECTURE.md, docs/decisions/ (dont ADR-0002), docs/specs/accueil-et-rgpd.md, docs/exploitation/, l'étude (Architecture, Voix et IA), puis prompts/sessions/P1-04-pipeline-vocal.md en entier.
2. Vérifie que P1-02 est fusionnée. Vérifie quelles clés sont présentes (sans afficher leur valeur).
3. Consulte la documentation en vigueur de LiveKit Agents (détection de fin de tour, interruptions, plugins Mistral et du STT retenu). Note la date.
4. Implémente interfaces, adaptateurs, agent, bascule et instrumentation. Teste avec des doubles, y compris la panne d'un fournisseur en cours d'appel.
5. Pousse et ouvre la PR en brouillon ; les mesures réelles se font depuis le poste local. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

Étape 💻 + 📱 :

```text
Tu poursuis la session P1-04 sur le poste local du fondateur, sur la branche de la PR déjà ouverte.
1. Synchronise la branche de la PR (CLAUDE.md, étape 0), annonce ta passe dans ROADMAP.md (règle « Journal de suivi »), puis relis prompts/sessions/P1-04-pipeline-vocal.md. Vérifie les clés dans .env sans afficher leur valeur.
2. Déploie l'agent sur le VPS (runbook). Demande-moi de passer 20 appels variés (calme, bruit, haut-parleur), par série de 5.
3. Après chaque série, analyse les mesures, ajuste la détection de fin de tour et les phrases d'attente, et note chaque réglage.
4. Rédige docs/exploitation/latence.md et l'ADR-0006 avec les résultats réels.
5. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-04.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-04 ✅, P1-05 et P1-06 ⏳ selon leurs dépendances), passe la PR en prête pour revue, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Vérifier par un test que la première sortie TTS est l'annonce IA, quel que soit le fournisseur.
- Recalculer p50 / p95 à partir des données brutes jointes.
- Recette manuelle (H-15) : 3 appels, ressenti de la latence et de la voix noté par le fondateur.
