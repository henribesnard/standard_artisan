# Banc d'essai STT : sorties et procédure d'exécution

Ce document décrit l'outil livré par `P0-04` dans [`bench/`](../../../bench/) et
[`src/providers/stt/`](../../../src/providers/stt/) : comment le lancer en `P0-05`, ce qu'il
mesure exactement, et le format de ses sorties. Le format du corpus (manifeste et références
`ref/1`) est celui du [guide d'annotation](../../corpus/guide-annotation.md) de `P0-03`.

> **À lire avant tout résultat.** Un rapport produit sur le mini-corpus synthétique ou avec le
> fournisseur `simulation` ne mesure **pas** la qualité d'un fournisseur : il vérifie seulement
> la chaîne. Le rapport le signale en tête. Seul le corpus réel enregistré au poste (`H-04`)
> donne une mesure, en `P0-05`.

## 1. Ce que fait le banc

Pour chaque appel du manifeste et chaque fournisseur actif :

1. lit et **valide** la référence `ref/1` (grammaire du § 5.1 du guide, contrôles du § 2.1) et
   la ligne du manifeste ; un fichier invalide arrête le banc avec le fichier et la ligne ;
2. lit le WAV, garde le **canal de l'appelant** (`canal_appelant`), le **rééchantillonne à
   8 kHz** s'il ne l'est pas déjà (filtre polyphasé `scipy.signal.resample_poly`) et note la
   fréquence d'origine ;
3. découpe l'audio en blocs de **20 ms** et les envoie **à cadence réelle** : le bloc *i* part
   à `t0 + (i + 1) x 20 ms`, échéances absolues sans dérive, instant réel d'envoi noté ;
4. reçoit les transcriptions partielles et finales, **horodatées côté client** à la lecture du
   message ;
5. enregistre la session (`sessions/<fournisseur>/<id_appel>.json`) ;
6. calcule les métriques et écrit les sorties (§ 5). La commande `rapport` les recalcule à
   partir des sessions seules, sans rappeler les fournisseurs : le rapport est reproductible.

Les fournisseurs d'un même appel tournent en parallèle (une connexion chacun, chacune à son
rythme) ; les appels passent l'un après l'autre. Durée d'une exécution ≈ durée totale de
l'audio du corpus, plus quelques secondes par appel.

## 2. Procédure d'exécution pour `P0-05` (au poste, jamais dans le cloud)

L'audio réel ne transite **jamais** par le dépôt ni par une session cloud.

1. Prérequis : `H-01` (comptes et clés Gladia et Deepgram ; clé Mistral déjà disponible),
   `H-04` (corpus enregistré, annoté, relu), dépôt à jour, `uv sync --all-extras`.
2. Clés : exporter `MISTRAL_API_KEY`, `GLADIA_API_KEY`, `DEEPGRAM_API_KEY` dans le terminal
   (ou un `.env` chargé par le shell, jamais commité). Le banc lit seulement les variables
   dont le nom est dans [`bench/config.toml`](../../../bench/config.toml) ; il ne les affiche
   ni ne les écrit nulle part. Une clé absente arrête le banc en citant le **nom** de la
   variable.
3. Corpus : un dossier hors du dépôt qui contient `manifest.csv`, les `Cxxx.wav` et les
   `Cxxx.ref.txt` (voir la [procédure d'enregistrement](../../corpus/procedure-enregistrement.md)).
4. Vérifier le corpus :

   ```bash
   uv run python -m bench valider --corpus ~/corpus-stt
   ```

5. Test de fumée (quelques secondes d'audio, coût négligeable) :

   ```bash
   uv run python -m bench synthese --sortie /tmp/corpus-synthetique --voix espeak   # espeak-ng requis
   uv run python -m bench executer --corpus /tmp/corpus-synthetique --sortie /tmp/fumee
   ```

   Sans `espeak-ng`, `--voix signal` produit un signal sans parole : utile pour vérifier les
   connexions, mais les transcriptions seront vides.
6. Exécution réelle :

   ```bash
   uv run python -m bench -v executer --corpus ~/corpus-stt --sortie ~/resultats-stt/2026-12-XX
   ```

   Options d'`executer` : `--fournisseurs mistral,deepgram` pour en lancer certains,
   `--sans-ban` pour ne pas interroger la BAN. Les options générales `--config` et `-v` se
   placent **avant** la commande : `uv run python -m bench --config autre.toml executer …`.
7. Recalculer le rapport (par exemple après une correction de référence) :

   ```bash
   uv run python -m bench rapport --corpus ~/corpus-stt --sortie ~/resultats-stt/2026-12-XX
   ```

8. Publier en `P0-05` seulement des **agrégats** (le `rapport.md`, et si besoin des extraits
   anonymisés des CSV) : les CSV et les sessions contiennent les transcriptions des appels.

Coût estimé d'une exécution : durée totale en minutes x somme des prix par minute de
`config.toml`. Pour 50 appels de 90 s (75 min) : environ 0,60 $ (Mistral) + 0,59 € (Gladia
Solaria-1) + 0,36 $ (Deepgram), au tarif affiché le 2026-12-04.

## 3. Normalisation avant comparaison

Appliquée **de la même façon** à la référence et à la transcription du fournisseur
([`bench/normalisation.py`](../../../bench/normalisation.py)), dans cet ordre :

1. minuscules ; « œ » → « oe », « æ » → « ae » ; accents conservés ;
2. apostrophes typographiques → `'` ;
3. ponctuation retirée ; une virgule ou un point entre deux chiffres devient une virgule
   décimale (`0.5` et `0,5` → `0,5`) ;
4. coupure après chaque apostrophe (`j'ai` → `j'` `ai`) ; traits d'union → espace ;
5. ordinaux abrégés : `1er` → `premier`, `1re` / `1ère` → `première` ;
6. nombres en lettres → chiffres, lus de façon gloutonne (le plus long nombre valide :
   `quatre-vingt-quatorze trois cents` → `94` `300`), sauf « un » et « une » isolés ;
7. hésitations retirées : `euh`, `heu`, `hum`, `hm`, `hmm`, `mmh`, `mh` (la référence les
   note `(euh)` et ne les compte pas) ;
8. nombres en chiffres consécutifs collés : `94 300` → `94300`, `06 39 98 41 27` →
   `0639984127` (le groupement dit n'est pas une erreur de transcription).

Côté référence, les mots d'une entité gardent son étiquette : les étapes 6 et 8 ne fusionnent
jamais deux mots d'entités différentes, ni un mot d'entité avec un mot hors entité.

Écarts assumés avec la proposition du § 5.3 du guide : les nombres en lettres sont convertis
des deux côtés (la référence n'en contient presque pas, la règle reste symétrique) ; « neuf »
adjectif devient `9` des deux côtés ; un code d'appareil dit « F vingt-huit » donne `f` `28`
et ne correspond pas à la référence `f28` (une erreur comptée).

## 4. Métriques

### 4.1 Taux d'erreur de mots (WER)

Alignement de Levenshtein mot à mot (coût 1 pour une substitution S, une suppression D, une
insertion I). `WER = (S + D + I) / N`, N = mots de la référence. Seuls les mots des tours
`APP` comptent (§ 5.2 étape 7 du guide) ; les hésitations, événements et mots coupés sont
retirés et comptés à part. Le WER global d'un fournisseur est **micro-moyenné** : somme des
erreurs de tous les appels sur somme des mots de référence.

### 4.2 Erreurs par entité

Chaque entité occupe une plage de mots de la référence normalisée. Ses erreurs sont les
substitutions et suppressions de ces mots, plus les insertions placées **à l'intérieur** de la
plage (une insertion juste avant ou après l'entité ne lui est pas imputée). Par type
(`adresse`, `cp`, `commune`, `nom`, `tel`, `metier`) : taux = erreurs / mots, et part
d'**entités exactes** (zéro erreur). Les mots de l'hypothèse alignés sur la plage forment le
« texte reconnu » de l'entité (`entites.csv`).

### 4.3 Adresse avant et après BAN

- **Avant BAN** (`adresse_ok_avant_ban`) : l'appel est juste si **toutes** ses entités
  `adresse`, `cp` et `commune` sont exactes. Évalué seulement si l'appel a au moins une
  entité `adresse`.
- **Après BAN** (`adresse_ok_apres_ban`) : les mots reconnus des entités `adresse`, puis `cp`,
  puis `commune` forment une requête envoyée à l'API de géocodage ; l'appel est juste si le
  libellé du premier résultat, normalisé, est égal à `adresse_attendue` normalisée. Non évalué
  si `adresse_attendue` vaut `aucune` ou porte `; ban_absente`. Un score sous
  `ban.score_min` vaut un échec.
- **Plafond BAN** (`adresse_ok_apres_ban_reference`) : la même requête construite avec les mots
  de la **référence**. Il mesure ce que la BAN retrouve avec une transcription parfaite ; un
  écart entre plafond et résultat vient de la transcription.
- Taux d'erreur d'adresse = appels faux / appels évalués (critère de la porte 0 : moins de
  10 % après BAN).

Limite : l'adresse est extraite **par alignement avec la référence** (on sait où elle est). Le
banc mesure la transcription de l'adresse, pas l'extraction par le modèle de langage, qui
relève de `P1-06`.

### 4.4 Latences (côté client)

Les énoncés de l'appelant sont détectés par énergie sur les blocs de 20 ms envoyés (seuil
`detection_parole.seuil_dbfs`, -40 dBFS ; deux zones de parole séparées de moins de 500 ms
forment un énoncé ; un énoncé de moins de 100 ms est ignoré). La fenêtre d'un énoncé court de
son début au début de l'énoncé suivant.

- **Premier mot** : de l'envoi du premier bloc de parole de l'énoncé à la réception du premier
  événement porteur de texte (partiel ou final) dans sa fenêtre. Elle inclut la durée du
  premier mot prononcé.
- **Finale** : de l'envoi du dernier bloc de parole de l'énoncé (fin de parole) à la réception
  du **dernier** événement `final` dans la fenêtre [fin de l'énoncé ; énoncé suivant[. Elle
  inclut le délai de fin de parole propre au fournisseur (`endpointing`) : c'est ce que
  l'appelant subira.
- Un énoncé sans événement dans sa fenêtre a une latence vide (comptée dans le rapport).
- p50 et p95 : **rang le plus proche** (valeur de rang ⌈p/100 x n⌉ ; sur 20 valeurs, p95 = la
  19e), sur tous les énoncés de tous les appels réussis.

Particularités : chez Mistral, les deltas de texte ne sont jamais corrigés ; le banc les traite
comme des segments finals et prend `transcription.done` comme transcription de l'appel (sans
l'utiliser pour les latences). Chez Deepgram et Gladia, `is_final` distingue partiel et final.

### 4.5 Coût

`coût = durée de l'audio envoyé (min) x prix_minute` de la configuration, dans la devise
indiquée (pas de conversion).

### 4.6 Deux cas calculés à la main (repris dans `tests/bench/test_metriques.py`)

**Cas 1 : « bis » oublié.** Référence `C'est au {adresse|53 bis rue de Fontenay}`, normalisée
en `c' est au 53 bis rue de fontenay` (8 mots). Le fournisseur rend « c'est au cinquante-trois
rue de Fontenay », normalisé en `c' est au 53 rue de fontenay` (7 mots). Alignement : 7
correspondances, 1 suppression (`bis`). WER = 1/8 = **12,5 %**. Entité `adresse` (5 mots :
`53 bis rue de fontenay`) : 1 erreur, **20 %**, non exacte ; l'adresse est fausse avant BAN.

**Cas 2 : téléphone dit en lettres.** Référence `Le {tel|06 39 98 41 27|0639984127}`,
normalisée en `le 0639984127` (2 mots, le numéro est collé). Le fournisseur rend « le zéro six
trente-neuf quatre-vingt-dix-huit quarante et un vingt-huit », normalisé en `le 0639984128`.
1 substitution : WER = 1/2 = **50 %** ; entité `tel` : 1 erreur sur 1 mot, **100 %**. Avec
« vingt-sept » au lieu de « vingt-huit », 0 erreur.

## 5. Sorties (dossier `--sortie`)

| Fichier | Contenu |
| --- | --- |
| `sessions/<fournisseur>/<id_appel>.json` | Session brute : `statut` (`ok` / `erreur`), `erreur`, `modele`, `duree_audio_s`, `frequence_source_hz`, `nb_canaux_source`, `reechantillonne`, `acceleration` (1 = temps réel), `blocs_envoyes`, `enonces` (début et fin dans l'audio et à l'envoi, en s depuis `t0`), `evenements` (`kind` = `partiel` / `final` / `complet`, `texte`, `recu_s` depuis `t0`, `debut_s` et `fin_s` du fournisseur s'il les donne) |
| `appels.csv` | Une ligne par (fournisseur, appel) : identifiants et conditions du manifeste, statut, durée, fréquence d'origine, `mots_ref`, `substitutions`, `suppressions`, `insertions`, `wer` ; pour chaque type d'entité `<type>_mots`, `<type>_erreurs`, `<type>_entites_exactes` (`exactes/total`) ; `adresse_ok_avant_ban`, `adresse_ok_apres_ban`, `adresse_ok_apres_ban_reference` (`oui` / `non` / vide si non évalué), `requete_ban`, `libelle_ban`, `score_ban` ; `enonces`, latences p50 de l'appel, `cout`, `hypothese` (transcription complète) |
| `enonces.csv` | Une ligne par énoncé : `fournisseur`, `id_appel`, `enonce`, `debut_audio_s`, `fin_audio_s`, `latence_premier_mot_ms`, `latence_finale_ms` |
| `entites.csv` | Une ligne par entité : `fournisseur`, `id_appel`, `rang`, `type`, `reference`, `reconnu`, `mots`, `erreurs`, `exacte` |
| `rapport.md` | Synthèse par fournisseur (WER global, erreur d'adresse avant / après BAN et plafond, latences p50 / p95, coût) et détail par type d'entité, appels en échec |
| `cache_ban.json` | Réponses de la BAN par requête : un recalcul ne réinterroge pas l'API |

CSV en UTF-8, séparateur virgule, fins de ligne LF, point décimal. Pas de graphique : les CSV
s'ouvrent dans un tableur si `P0-05` en veut.

## 6. Configuration et ajout d'un fournisseur

[`bench/config.toml`](../../../bench/config.toml) contient les paramètres communs (`[banc]`,
`[detection_parole]`, `[ban]`) et une table par fournisseur : `adaptateur` (chemin
`module:fabrique`), `cle_env` (nom de la variable), `modele`, `prix_minute`, `devise`,
`source_prix`, `actif`, et `options` propres à l'adaptateur (latence cible de Mistral, région
et `endpointing` de Gladia, paramètres de requête de Deepgram).

Ajouter un fournisseur : écrire un module qui respecte l'interface `StreamingSTT` de
[`src/providers/stt/base.py`](../../../src/providers/stt/base.py) (méthode
`transcrire(audio, format_audio, langue)` qui rend des `TranscriptEvent`) et une fonction
`fabrique(config, cle_api)`, puis ajouter sa table dans `config.toml`. Le code du banc ne
change pas : le fournisseur `simulation` ([`bench/simulation.py`](../../../bench/simulation.py))
est branché de cette façon. Les adaptateurs WebSocket héritent d'`AdaptateurWebSocket`
([`websocket.py`](../../../src/providers/stt/websocket.py)), qui gère l'envoi et la réception
en parallèle et l'attente bornée de fin de session (`attente_apres_audio_s`, relancée à chaque
message).

## 7. API utilisées, vérifiées le 2026-12-04

| Fournisseur | Point d'accès | Modèle configuré | Paramètres de latence | Source |
| --- | --- | --- | --- | --- |
| Mistral Voxtral Realtime | `wss://api.mistral.ai/v1/audio/transcriptions/realtime?model=…`, `Authorization: Bearer` ; `session.update`, `input_audio.append` (base64), `input_audio.end` ; `transcription.text.delta`, `transcription.done` | `voxtral-mini-transcribe-realtime-3` (fiche modèle : `voxtral-mini-transcribe-realtime-3-0`, alias `…-latest`, « Public Preview », 0,008 $/min) | `target_streaming_delay_ms` : multiple de 80 de 80 à 1200, ou 2400 ; 480 conseillé et configuré | [Realtime transcription](https://docs.mistral.ai/studio/audio/speech-to-text/transcribe-in-realtime), [fiche modèle](https://docs.mistral.ai/models/voxtral-mini-transcribe-realtime-3-0.md) |
| Gladia Live v2 | `POST https://api.gladia.io/v2/live?region=eu-west`, `x-gladia-key`, puis WebSocket donnée par `url` ; audio binaire, `stop_recording` ; `transcript` (`data.is_final`, `data.utterance`), `post_final_transcript` | `solaria-1` | `endpointing` (s, défaut 0,05, configuré 0,3), `maximum_duration_without_endpointing` | [Init](https://docs.gladia.io/api-reference/v2/live/init), [WebSocket](https://docs.gladia.io/api-reference/v2/live/websocket), [Models](https://docs.gladia.io/chapters/introduction/models), [tarifs](https://www.gladia.io/pricing) |
| Deepgram Nova-3 | `wss://api.deepgram.com/v1/listen?model=nova-3&language=fr&encoding=linear16&sample_rate=8000&interim_results=true…`, `Authorization: Token` ; audio binaire, `CloseStream` ; `Results` (`is_final`, `channel.alternatives[0].transcript`) | `nova-3` | `endpointing` (ms, configuré 300), `interim_results`, `utterance_end_ms` | [Listen streaming](https://developers.deepgram.com/reference/speech-to-text/listen-streaming), [tarifs](https://deepgram.com/pricing) |
| Géocodage BAN (IGN) | `GET https://data.geopf.fr/geocodage/search?q=…&index=address&limit=1` ; `features[0].properties.label`, `score` | — | — | [Transfert de l'API Adresse à l'IGN](https://www.data.gouv.fr/fr/posts/lapi-adresse-de-la-base-adresse-nationale-est-transferee-a-lign-10/) (3 avril 2025 ; ancien domaine redirigé) |

À confirmer en `P0-05` avec les clés (rien n'a été appelé réellement en `P0-04`) :

- **Gladia Solaria-3 en temps réel** : la page « Models » réserve `solaria-3` à l'audio
  préenregistré, la page des tarifs affiche un prix temps réel Solaria-3 (0,38 €/h). Essayer
  `modele = "solaria-3"` ; s'il est refusé, garder `solaria-1` et le dire dans le rapport.
  L'étude visait Solaria-3.
- **Mistral à 8 kHz** : la documentation donne `pcm_s16le` à 16 kHz par défaut et permet de
  fixer `sample_rate`, sans lister les fréquences acceptées. Si 8000 est refusé, le banc peut
  rééchantillonner à 16 kHz pour ce seul fournisseur (paramètre à ajouter), en le signalant.
- **Deepgram en français** : Nova-3 monolingue `language=fr` (prix promotionnel de
  0,0048 $/min au 2026-12-04).
- **Langue Mistral** : `language` attend un code ISO 639-1 (`fr`).

## 8. Limites connues

- L'envoi en temps réel suppose une machine peu chargée : le banc note l'instant réel d'envoi de
  chaque bloc (les latences partent de ces instants, pas des échéances théoriques).
- La détection d'énoncés par énergie peut couper un énoncé sur un long silence de l'appelant,
  ou fusionner deux phrases rapprochées : les seuils sont en configuration.
- Le premier mot inclut la durée du mot prononcé ; la latence finale inclut le délai de fin de
  parole réglé chez chaque fournisseur. Comparer les fournisseurs à réglages documentés.
- Les insertions en bord d'entité ne sont pas imputées à l'entité (mais comptent dans le WER).
- Les CSV et sessions contiennent les transcriptions : ils restent hors du dépôt avec l'audio.
