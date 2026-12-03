# Environnements d'exécution, clés API et comptes

Chaque fichier de session indique l'environnement nécessaire et les clés à configurer **avant** de lancer le prompt. Ce document est la référence commune.

## Les quatre environnements

| Pictogramme | Environnement | Ce que c'est | Peut faire | Ne doit pas faire |
| --- | --- | --- | --- | --- |
| ☁️ | **Session cloud** | Claude Code sur le web, dans le projet `standard_artisan` : conteneur éphémère, dépôt cloné, réseau filtré | Écrire du code et de la doc, lancer les tests, appeler les API autorisées dans la politique réseau, ouvrir la PR | Accéder au VPS en SSH, manipuler l'audio réel du corpus, passer un vrai appel |
| 💻 | **Poste local** | Claude Code (CLI ou application) sur l'ordinateur du fondateur, éventuellement piloté à distance par Remote Control | Tout ce que fait le cloud, plus : SSH vers le VPS, corpus audio local, consentement OAuth dans le navigateur, `.env` local | Committer le `.env`, le corpus ou les clés SSH |
| 📱 | **Téléphone réel** | Le fondateur avec un ou plusieurs téléphones et cartes SIM | Composer les codes de renvoi, passer et recevoir des appels, juger la voix et la latence ressentie | — |
| 👤 | **Action humaine** | Le fondateur, sans agent | Achats, justificatifs, entretiens, juriste, signature, fusion des PR | — |

### Configurer une session cloud

1. Ouvrir les **paramètres du projet**, menu **Cloud environment**, roue dentée à côté de l'environnement.
2. **Secrets** : ajouter les clés listées par la session, de préférence en *Network secrets* (sinon en variables d'environnement), avec exactement les noms de [`.env.example`](../.env.example). Une nouvelle session les prend en compte.
3. **Accès réseau** : en niveau *Limited*, ajouter les domaines de la session dans *Allowed domains* (liste ci-dessous) en laissant cochée l'option des gestionnaires de paquets.
4. Ne jamais coller une clé dans le chat ou dans un fichier du dépôt.

Documentation : <https://code.claude.com/docs/en/cloud-environments>.

### Configurer le poste local

Outils à installer une fois : Git, [GitHub CLI](https://cli.github.com/) connecté au compte qui a les droits d'écriture sur le dépôt (`gh auth login`), [uv](https://docs.astral.sh/uv/) (il installe Python 3.12 si besoin), Claude Code. Docker sera nécessaire à partir de P1-01 / P1-03. Le détail et le prompt de démarrage sont dans [prompts/DEMARRAGE_POSTE.md](../prompts/DEMARRAGE_POSTE.md).

1. Cloner le dépôt, copier `.env.example` en `.env`, remplir seulement les clés de la session.
2. Vérifier que `.env` est bien ignoré : `git check-ignore .env` doit l'afficher.
3. Le corpus audio vit dans `corpus/` (ignoré par git) ou dans un dossier hors du dépôt.
4. Pour piloter le poste depuis le téléphone ou le web : Remote Control de Claude Code.

## Catalogue des clés et comptes

| Variable(s) | Service | Où l'obtenir | Tâche manuelle | Sessions qui l'utilisent |
| --- | --- | --- | --- | --- |
| `MISTRAL_API_KEY` | Mistral : Voxtral Realtime (STT), Small 4 (LLM), Voxtral TTS 3 | console.mistral.ai, abonnement existant (~15 €/mois d'API) | H-01 (vérifier l'accès aux modèles en préversion) | P0-04 (smoke), P0-05, P1-04, P1-06, P1-13 |
| `GLADIA_API_KEY` | Gladia Solaria-3 (STT) | app.gladia.io, quota gratuit | H-01 | P0-04 (smoke), P0-05, P1-04 si retenu |
| `DEEPGRAM_API_KEY` | Deepgram Nova-3 (STT) | console.deepgram.com, crédit d'essai | H-01 | P0-04 (smoke), P0-05, P1-04 si retenu |
| `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET` | LiveKit Server auto-hébergé (ou LiveKit Cloud en plan B) | Générées à l'installation sur le VPS (P1-01) | H-09 | P1-02, P1-04, P1-11, P1-13 |
| `SIP_TRUNK_HOST`, `SIP_TRUNK_USERNAME`, `SIP_TRUNK_PASSWORD`, `PLATFORM_PHONE_NUMBER` | Trunk SIP OVHcloud + numéro 09 | Espace client OVHcloud, après validation des justificatifs | H-02 | P1-02, P1-11, P1-13 |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN` | Twilio (alternative à OVH, et ligne d'enregistrement du corpus) | console.twilio.com | H-02 | H-04 (ligne d'enregistrement du corpus, si l'option Twilio est retenue par P0-03), P1-02 si Twilio retenu |
| `BREVO_API_KEY`, `SMS_SENDER_NAME`, `EMAIL_FROM` | Brevo : SMS et e-mail transactionnels | app.brevo.com, expéditeur SMS et domaine e-mail authentifié | H-10 | P1-05 (alerte, option), P1-08, P1-13 |
| `GOOGLE_OAUTH_CLIENT_ID`, `GOOGLE_OAUTH_CLIENT_SECRET` | API Google Agenda | console.cloud.google.com : projet, écran de consentement, identifiants OAuth | H-11 | P1-07, P1-13 |
| `MS_GRAPH_CLIENT_ID`, `MS_GRAPH_CLIENT_SECRET` | Microsoft Graph (Outlook), optionnel | portal.azure.com, inscription d'application | H-11 (option) | P1-07 (option) |
| `DATABASE_URL` | Postgres | Local (Docker) ou VPS | — | P1-03 et suivantes |
| `APP_BASE_URL`, `APP_SECRET_KEY` | Back-office | Domaine de H-09, clé générée localement | H-09 | P1-08 à P1-13 |
| Clé SSH du VPS | Accès administrateur | Poste du fondateur uniquement | H-09 | P1-01 (déploiement), P1-13 |

**Services sans clé :** API Adresse de la Base Adresse Nationale (géocodage). L'URL publique a migré vers la Géoplateforme de l'IGN : la session qui l'utilise vérifie l'URL en vigueur.

## Domaines réseau à autoriser en session cloud

| Service | Domaines |
| --- | --- |
| Mistral | `api.mistral.ai` |
| Gladia | `api.gladia.io` |
| Deepgram | `api.deepgram.com` |
| Brevo | `api.brevo.com` |
| Google | `oauth2.googleapis.com`, `www.googleapis.com` |
| Microsoft Graph | `login.microsoftonline.com`, `graph.microsoft.com` |
| Base Adresse Nationale | `api-adresse.data.gouv.fr`, `data.geopf.fr` |
| LiveKit (documentation, paquets) | `docs.livekit.io`, plus les gestionnaires de paquets |

Si un domaine est refusé, l'agent s'arrête sur la partie concernée et le signale. Il ne simule pas le résultat.

## Coûts de test prévus (rappel de l'étude)

Environ 5 à 15 € par mois (numéro 09 + trunk, SMS, domaine), plus 20 à 40 € ponctuels (cartes SIM), en plus de l'abonnement Mistral et du VPS.
