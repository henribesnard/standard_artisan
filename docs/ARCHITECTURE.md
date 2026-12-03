# Architecture technique

Ce document décrit l'architecture du standard téléphonique IA pour artisans du bâtiment. Il reprend les choix de l'[étude avant développement](etude/etude-avant-developpement.md) et de l'[ADR-0001](decisions/ADR-0001-stack.md).

## Parcours d'un appel

```mermaid
sequenceDiagram
    participant T as Appelant (téléphone)
    participant SIP as Trunk SIP (09)
    participant LK as LiveKit Server
    participant AG as Agent vocal<br/>(src/agent)
    participant VAD as Silero VAD
    participant STT as Fournisseur STT
    participant LLM as Fournisseur LLM
    participant TTS as Fournisseur TTS
    participant CO as Logique métier<br/>(src/core)
    participant BO as Back-office<br/>(src/backoffice)
    participant SMS as Fournisseur SMS

    T->>SIP: Appel entrant (renvoi artisan)
    SIP->>LK: Flux SIP
    LK->>AG: Nouvelle session d'appel
    AG->>T: Annonce IA (AI Act, art. 50)

    loop Tour de parole
        T->>LK: Audio (8 kHz)
        LK->>VAD: Détection de voix (Silero)
        VAD->>STT: Segment audio
        STT->>AG: Transcription texte
        AG->>CO: Analyse du message
        CO-->>CO: Vérification urgence (règles déterministes)
        alt Urgence détectée
            CO->>AG: Alerte urgence
            AG->>T: Script d'urgence fixe (appeler 18/112)
        else Conversation normale
            CO->>LLM: Prompt de qualification
            LLM->>AG: Réponse structurée
            AG->>TTS: Texte à vocaliser
            TTS->>LK: Audio synthétisé
            LK->>T: Réponse vocale
        end
    end

    AG->>CO: Fiche d'appel complète
    CO->>BO: Enregistrement (API)
    BO->>SMS: Notification artisan (fiche + créneau)
```

## Composants et paquets

```mermaid
graph TB
    subgraph "src/"
        AG["agent/<br/>Worker LiveKit Agents<br/>Orchestration voix, SIP, VAD"]
        CO["core/<br/>Logique métier pure<br/>Urgences, qualification, fiche"]
        PR["providers/<br/>Interfaces & adaptateurs<br/>STT, TTS, LLM, SMS, e-mail, agenda"]
        BO["backoffice/<br/>API FastAPI<br/>SQLAlchemy 2, Alembic, Postgres"]
        WE["web/<br/>Application artisan<br/>Jinja2 + HTMX, mobile d'abord"]
    end

    subgraph "Hors src/"
        BE["bench/<br/>Banc d'essai STT<br/>(phase 0)"]
        IN["infra/<br/>Docker Compose<br/>Scripts de déploiement"]
    end

    AG --> CO
    AG --> PR
    BO --> CO
    WE --> BO
    CO -.->|"interfaces uniquement"| PR
    BE --> PR

    style CO fill:#e8f5e9,stroke:#2e7d32
    style PR fill:#fff3e0,stroke:#ef6c00
```

### Règle d'isolation

`src/core/` ne dépend d'aucun SDK de fournisseur. Les fournisseurs sont interchangeables grâce aux interfaces (protocoles Python) définies dans `src/providers/`. Changer de fournisseur STT, TTS ou LLM revient à écrire un nouvel adaptateur sans toucher la logique métier.

## Organisation du dépôt

```
standard_artisan/
├── src/
│   ├── agent/          # Worker LiveKit Agents
│   ├── core/           # Logique métier (aucun SDK externe)
│   ├── providers/      # Interfaces et adaptateurs fournisseurs
│   ├── backoffice/     # API FastAPI + SQLAlchemy + Postgres
│   └── web/            # Application artisan (Jinja2 + HTMX)
├── bench/              # Banc d'essai STT (phase 0)
├── infra/              # Docker Compose, déploiement
├── tests/              # Tests unitaires (miroir de src/ + bench/)
├── docs/               # Documentation, ADR, rapports
├── prompts/            # Prompts des sessions d'agents
├── .github/workflows/  # CI GitHub Actions
├── pyproject.toml      # Configuration du projet et dépendances
└── uv.lock             # Verrou des dépendances (généré par uv)
```

## Stack technique

| Couche | Technologie | Version |
| --- | --- | --- |
| Langage | Python | 3.12 |
| Gestionnaire de paquets | uv | ≥ 0.6 |
| Orchestration voix | LiveKit Agents | 1.8.x |
| VAD | Silero (plugin LiveKit) | 1.8.x |
| Transcription (STT) | Interchangeable (Mistral, Gladia, Deepgram) | Via providers/ |
| Modèle de langage (LLM) | Interchangeable (Mistral Small) | Via providers/ |
| Synthèse vocale (TTS) | Interchangeable (Voxtral TTS, ElevenLabs) | Via providers/ |
| Framework web / API | FastAPI | ≥ 0.115 |
| ORM | SQLAlchemy 2 | ≥ 2.0 |
| Migrations BDD | Alembic | ≥ 1.14 |
| Base de données | PostgreSQL | — |
| Rendu web | Jinja2 + HTMX | — |
| Lint + format | Ruff | ≥ 0.8 |
| Typage | mypy (strict) | ≥ 1.13 |
| Tests | pytest + pytest-asyncio | ≥ 8.3 |

## Invariants architecturaux

1. **Annonce IA** dès la première phrase de chaque appel (AI Act, art. 50).
2. **Les urgences sont détectées par des règles déterministes** dans `src/core/`, jamais par le LLM.
3. **Le LLM ne décide jamais seul** d'une urgence, d'un prix ou d'un délai d'intervention.
4. **Couche d'abstraction** : changer de fournisseur ne réécrit pas le code métier.
5. **`src/core/` n'importe aucun SDK externe** : c'est la garantie d'interchangeabilité.
