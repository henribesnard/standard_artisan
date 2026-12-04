# Modèle de corpus d'appels

Ce dossier contient **uniquement des fichiers texte fictifs** qui montrent la forme du corpus. Le vrai corpus (audio, références, manifeste) est stocké **hors du dépôt**, sur le poste du fondateur ([procédure](../../docs/corpus/procedure-enregistrement.md#5-nommer-et-stocker-hors-du-dépôt)). Aucun fichier audio n'entre jamais dans le dépôt.

| Fichier | Rôle |
| --- | --- |
| [`manifest.csv`](manifest.csv) | Modèle de manifeste : une ligne par appel enregistré (trois lignes d'exemple fictives) |
| [`C001.ref.txt`](C001.ref.txt) | Exemple complet de transcription de référence annotée, au format `ref/1` du [guide d'annotation](../../docs/corpus/guide-annotation.md) |

Les fichiers `C002.ref.txt`, `C003.ref.txt` et les `.wav` cités par le manifeste n'existent pas : le manifeste montre seulement la forme des lignes.

## Manifeste (`manifest.csv`)

- CSV en **UTF-8 sans BOM**, séparateur **virgule**, fins de ligne LF, une ligne d'en-tête, guillemets doubles autour d'une valeur qui contient une virgule (RFC 4180).
- Une ligne par **appel** (un fichier audio). Un même scénario peut avoir plusieurs appels.
- Les colonnes marquées « fiche » sont celles demandées par la fiche de session ; les autres servent au banc et au suivi. Une colonne vide est permise seulement pour `notes`.

| Colonne | Fiche | Valeurs | Rôle |
| --- | --- | --- | --- |
| `id_appel` | oui (id) | `C001`, `C002`… | Identifiant unique, aussi nom des fichiers |
| `fichier_audio` | oui (fichier) | `C001.wav` | Chemin relatif au dossier du corpus |
| `fichier_reference` | — | `C001.ref.txt` | Référence annotée |
| `scenario` | oui | `S01`… | Scénario de [scenarios.md](../../docs/corpus/scenarios.md) |
| `metier` | oui | `plombier`, `chauffagiste`, `electricien` | Métier |
| `intention` | — | 1 à 10 | Intention du scénario |
| `urgence_attendue` | — | `aucune` ou catégories séparées par `+` | Urgence prévue par le scénario |
| `piege` | — | `oui`, `non` | Mot de danger sans urgence |
| `conditions` | oui | codes séparés par `+` ([vocabulaire](../../docs/corpus/guide-annotation.md#7-vocabulaire-des-conditions)) | Conditions **réelles** de l'enregistrement |
| `duree_s` | oui (durée) | secondes, point décimal (`94.2`) | Durée du fichier audio |
| `mode` | — | `dialogue`, `monologue` | Mode d'enregistrement ([procédure](../../docs/corpus/procedure-enregistrement.md)) |
| `nb_canaux` | — | `1`, `2` | Canaux du fichier |
| `canal_appelant` | — | `1`, `2` | Canal de la voix de l'appelant (égal à l'en-tête de la référence) |
| `frequence_hz` | — | `8000` attendu | Fréquence d'échantillonnage mesurée à la réception |
| `operateur_appelant` | — | `orange`, `sfr`, `bouygues`, `free`, `mvno`, `fixe`, `autre` | Réseau du téléphone de l'appelant |
| `terminal` | — | `smartphone`, `mobile-simple`, `fixe`, `autre` | Type de téléphone de l'appelant |
| `locuteur` | — | `L01`, `L02`… | Pseudonyme de la personne enregistrée (la correspondance avec le nom reste sur le formulaire de consentement, jamais dans le corpus) |
| `accent` | — | texte court sans espace (`ile-de-france`, `nord`, `basque`, `afrique-ouest`…) | Accent réel, tel que la personne le décrit |
| `tranche_age` | — | `18-29`, `30-39`, `40-49`, `50-59`, `60-69`, `70+` | Tranche d'âge réelle |
| `consentement` | — | `CS-L01`… | Référence du formulaire signé |
| `date_enregistrement` | — | `AAAA-MM-JJ` | Date de l'appel |
| `statut_annotation` | — | `a_faire`, `annotee`, `relue` | Avancement |
| `notes` | — | texte libre, sans donnée personnelle | Incident, `inexploitable_partiel`, écart au scénario |

Le manifeste et les références ne contiennent **aucun nom réel** : seulement des pseudonymes (`L01`, `A1`) et des références de formulaire (`CS-L01`).
