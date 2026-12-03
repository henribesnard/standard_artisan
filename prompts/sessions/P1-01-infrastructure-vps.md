# P1-01 — Infrastructure VPS (LiveKit, SIP, Postgres)

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 1 · S4 |
| **Environnement** | ☁️ Session cloud pour écrire et tester les fichiers d'infrastructure, puis 💻 **poste local** pour le déploiement sur le VPS (accès SSH) |
| **Clés API** | Aucune clé de fournisseur. Les clés LiveKit (`LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`) sont **générées** sur le VPS et reportées dans le `.env` local et les secrets cloud par le fondateur. Clé SSH du VPS : poste local uniquement |
| **Domaines réseau** | Gestionnaires de paquets, registres Docker, `docs.livekit.io` |
| **Dépend de** | P0-08 (GO) |
| **Tâches manuelles prérequises** | **H-09** (VPS + domaine + DNS) |
| **Débloque** | P1-02 |
| **Branche** | `session/P1-01-infra` |
| **Périmètre de fichiers** | `infra/`, `docs/exploitation/`, `docs/decisions/ADR-0005-*.md`, `README.md` |

## Contexte

L'étude recommande LiveKit Server + LiveKit SIP auto-hébergés sur un VPS (≥ 2 vCPU, 4 Go, IP publique, SIP 5060 et RTP en UDP, pas de GPU), LiveKit Cloud en plan B (limite d'appels simultanés). Le back-office (Postgres, API, application web) est hébergé dans l'UE.

## Objectif

Une infrastructure reproductible en une commande, sécurisée et documentée, prête à recevoir le trunk SIP.

## Livrables

1. `infra/docker-compose.yml` (ou équivalent) : LiveKit Server, LiveKit SIP, Redis si requis, Postgres, reverse proxy TLS (Caddy ou Traefik, Let's Encrypt), emplacements pour l'agent et le back-office.
2. Configuration LiveKit et SIP (fichiers modèles sans secret, secrets injectés par variables).
3. `infra/scripts/` : provisionnement (pare-feu : SSH, 80/443, 5060, plage RTP UDP ; utilisateur non root ; mises à jour automatiques de sécurité), déploiement, sauvegarde quotidienne de Postgres, restauration.
4. `docs/exploitation/runbook.md` : déployer, mettre à jour, redémarrer, consulter les journaux, restaurer une sauvegarde, faire tourner les clés.
5. `docs/decisions/ADR-0005-hebergement-livekit.md` : VPS auto-hébergé ou LiveKit Cloud, seuils de bascule.
6. Test de santé : script qui vérifie TLS, LiveKit joignable, ports SIP ouverts, Postgres disponible.

## Critères d'acceptation

- [ ] `docker compose config` valide en ☁️ ; les fichiers ne contiennent aucun secret.
- [ ] Sur le VPS (💻) : le script de santé passe ; rapport joint à la PR (sans IP sensible ni secret).
- [ ] Une sauvegarde puis une restauration Postgres ont été testées.
- [ ] Le pare-feu n'expose que les ports listés.
- [ ] Le runbook permet de reconstruire le serveur de zéro.

## Points de vigilance

- Le NAT et la plage RTP sont la cause n°1 des appels sans son : documenter l'IP publique et la plage dans la configuration.
- Les versions des images sont épinglées.

## Prompt à lancer

Étape ☁️ (fichiers) :

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P1-01 — Infrastructure VPS, partie cloud.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, docs/ARCHITECTURE.md, docs/decisions/, docs/portes/PORTE-0.md, puis prompts/sessions/P1-01-infrastructure-vps.md en entier.
2. Vérifie que P0-08 est fusionnée avec une décision GO.
3. Consulte la documentation en vigueur de LiveKit Server et LiveKit SIP (auto-hébergement, ports, configuration) et note la date.
4. Écris infra/, le runbook, l'ADR-0005 et le script de santé. Valide la syntaxe (docker compose config, shellcheck).
5. Pousse la branche et ouvre la PR en brouillon : la partie déploiement sera faite depuis le poste local. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

Étape 💻 (déploiement, sur le poste du fondateur, même branche) :

```text
Tu poursuis la session P1-01 — Infrastructure VPS, sur le poste local du fondateur, sur la branche de la PR déjà ouverte.
1. Synchronise la branche de la PR (CLAUDE.md, étape 0), annonce ta passe dans ROADMAP.md (règle « Journal de suivi »), puis relis prompts/sessions/P1-01-infrastructure-vps.md et docs/exploitation/runbook.md.
2. Demande-moi l'hôte SSH du VPS. Ne copie jamais la clé SSH ni aucun secret dans le dépôt.
3. Déploie en suivant le runbook ; corrige le runbook là où il est faux.
4. Lance le script de santé, teste une sauvegarde et une restauration Postgres. Joins les sorties (expurgées) à la PR.
5. Génère les clés LiveKit sur le serveur et dis-moi où les reporter (secrets cloud, .env local) sans les afficher dans le chat.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P1-01.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P1-01 ✅, P1-02 ⏳ si H-02 est fait), passe la PR en prête pour revue, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Recette ☁️ : relire les fichiers, chercher des secrets, valider la configuration.
- Liste de recette manuelle pour le fondateur : exécuter le script de santé lui-même depuis son poste.
