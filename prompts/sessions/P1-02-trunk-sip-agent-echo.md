# P1-02 — Raccordement du trunk SIP et agent écho

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S5 |
| **Environnement** | 💻 **Poste local** (accès au VPS) + 📱 **téléphone** pour appeler le 09 |
| **Clés API** | `SIP_TRUNK_HOST`, `SIP_TRUNK_USERNAME`, `SIP_TRUNK_PASSWORD`, `PLATFORM_PHONE_NUMBER` (ou `TWILIO_*` selon ADR-0003), `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` |
| **Domaines réseau** | Ceux de l'opérateur SIP, le domaine du VPS |
| **Dépend de** | P1-01 |
| **Tâches manuelles prérequises** | **H-02** (numéro 09 actif), **H-15** (appels de test) |
| **Débloque** | P1-04 |
| **Branche** | `session/P1-02-trunk-sip` |
| **Périmètre de fichiers** | `infra/sip/`, `src/agent/echo/`, `docs/exploitation/telephonie.md`, `README.md` |

## Contexte

Première preuve de bout en bout : un appel vers le numéro 09 arrive dans une salle LiveKit et un agent répond. C'est le socle de toute la suite.

## Objectif

Raccorder le trunk entrant de l'opérateur à LiveKit SIP (trunk entrant + règle de distribution) et déployer un agent minimal qui annonce une phrase fixe puis répète ce qu'il entend (ou joue une tonalité), avec la mesure de la qualité audio.

## Livrables

1. Configuration du trunk entrant et de la règle de distribution LiveKit (scripts idempotents, secrets par variables).
2. `src/agent/echo/` : agent minimal LiveKit Agents qui décroche, dit la phrase d'accueil de `docs/specs/accueil-et-rgpd.md` en TTS, puis raccroche proprement ou fait écho.
3. `docs/exploitation/telephonie.md` : schéma des flux (opérateur → SIP → LiveKit → agent), configuration côté opérateur, diagnostic (pas de son, sens unique, appel rejeté), journaux à consulter.
4. Trace de 5 appels de test (sans numéro complet de l'appelant) : décroché, audio dans les deux sens, durée, raccrochage.
5. Test du renvoi depuis le 06 du fondateur vers le 09 (code `**61*`), résultat noté.

## Critères d'acceptation

- [ ] 5 appels sur 5 aboutissent à l'agent, audio audible dans les deux sens (recette manuelle).
- [ ] Un appel renvoyé depuis le 06 du fondateur aboutit à l'agent.
- [ ] Le raccrochage de l'appelant libère la salle et l'agent (pas de session fantôme).
- [ ] Les scripts de configuration sont rejouables sans effet de bord.
- [ ] Aucun secret ni numéro complet dans la PR.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français, sur le poste local du fondateur.
Tu exécutes la session P1-02 — Raccordement du trunk SIP et agent écho.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/exploitation/, docs/decisions/ADR-0003-*.md et ADR-0005-*.md, docs/specs/accueil-et-rgpd.md, puis prompts/sessions/P1-02-trunk-sip-agent-echo.md en entier.
2. Vérifie que P1-01 est fusionnée et que les variables SIP et LiveKit sont présentes dans .env (sans afficher leur valeur).
3. Consulte la documentation en vigueur de LiveKit SIP (trunk entrant, règles de distribution) et celle de l'opérateur retenu. Note la date.
4. Configure le trunk et la règle de distribution, écris et déploie l'agent écho.
5. Quand c'est prêt, demande-moi de passer 5 appels vers le 09 puis un appel renvoyé depuis mon 06. Analyse les journaux après chaque appel et corrige.
6. Rédige docs/exploitation/telephonie.md avec les problèmes rencontrés et leurs solutions.
7. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-02.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-02 ✅, P1-04 ⏳), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recette ☁️ sur le code et les scripts, puis **recette manuelle obligatoire** (H-15) : le fondateur rappelle 3 fois le 09 et confirme l'audio dans les deux sens.
