# P0-03 — Kit du corpus d'appels de test

| Fiche | |
| --- | --- |
| **Phase / semaine** | Phase 0 · S2 |
| **Environnement** | ☁️ Session cloud |
| **Clés API** | Aucune |
| **Domaines réseau** | Aucun en plus (recherche web pour la procédure d'enregistrement) |
| **Dépend de** | P0-02 |
| **Tâches manuelles prérequises** | Aucune. Prépare **H-04** (enregistrement par le fondateur) |
| **Débloque** | P0-04 (format d'annotation), H-04, puis P0-05 |
| **Branche** | `session/P0-03-kit-corpus` |
| **Périmètre de fichiers** | `docs/corpus/`, `bench/corpus_template/` (fichiers texte uniquement), `README.md`, `docs/TACHES_MANUELLES.md` |

## Contexte

Il n'existe aucun benchmark indépendant de Voxtral 3 sur l'audio téléphonique français à 8 kHz. L'étude demande un corpus de 30 à 50 appels simulés enregistrés **sur un vrai réseau téléphonique** (objectif 200), couvrant accents, bruit de chantier, adresses difficiles et vocabulaire métier. Le fondateur enregistrera ; cette session lui donne tout ce qu'il faut.

## Objectif

Produire un kit qui permet au fondateur d'enregistrer et d'annoter un corpus exploitable par le banc STT, sans ambiguïté et dans le respect du RGPD.

## Livrables

1. `docs/corpus/scenarios.md` : 50 scénarios d'appel numérotés, répartis par métier et par intention (P0-02), chacun avec : profil d'appelant (accent, débit, environnement sonore), texte guide (pas un texte lu mot à mot, pour rester naturel), **adresse réelle mais non personnelle** (adresses publiques variées : lieux-dits, numéros bis/ter, rues homonymes, communes à tiret), noms propres difficiles.
2. `docs/corpus/procedure-enregistrement.md` : comment enregistrer à 8 kHz sur un vrai réseau. Comparer au moins deux options et en recommander une :
   - ligne d'enregistrement Twilio (numéro + enregistrement d'appel, sans code) ;
   - enregistrement côté numéro 09 OVH si l'offre le permet ;
   - autre option vérifiée.
   Préciser le format de fichier, le nommage, l'endroit de stockage **hors dépôt**.
3. `docs/corpus/guide-annotation.md` : règles de transcription de référence (ponctuation, nombres, hésitations), **balisage des entités** (adresse, code postal, commune, nom, téléphone, vocabulaire métier) pour mesurer les erreurs par entité.
4. `bench/corpus_template/` : modèle de manifeste (`manifest.csv` : id, fichier, scénario, métier, conditions, durée) et exemple de fichier de référence annoté au format retenu (texte fictif, pas d'audio).
5. `docs/corpus/consentement.md` : formulaire de consentement des personnes enregistrées (finalité, durée, suppression), et règles de conservation.

## Critères d'acceptation

- [ ] 50 scénarios, au moins 15 par métier, couvrant les 10 intentions et au moins 5 urgences.
- [ ] Au moins 20 scénarios contiennent une adresse jugée difficile, avec la raison.
- [ ] Le format d'annotation est assez précis pour être lu par un programme (spécifié avec un exemple complet).
- [ ] La procédure d'enregistrement donne des étapes cliquables vérifiées (date de vérification indiquée) et un coût estimé.
- [ ] Aucun fichier audio ni donnée personnelle dans la PR.

## Points de vigilance

- Les voix enregistrées sont des données personnelles : consentement, stockage hors dépôt, suppression à la fin de la phase 0 sauf accord.
- Varier les conditions réelles : téléphone en haut-parleur, voiture, chantier, mauvaise couverture.

## Prompt à lancer

```text
Tu es l'agent de développement du projet standard_artisan (dépôt henribesnard/standard_artisan). Tu travailles en français.
Tu exécutes la session P0-03 — Kit du corpus d'appels de test.

1. Lis CLAUDE.md et ROADMAP.md (applique la réconciliation et annonce ta passe : règle « Journal de suivi » de CLAUDE.md), puis README.md, docs/PROCESSUS.md, l'étude (sections Voix et IA, Prérequis §2), docs/specs/ (produit par P0-02), puis prompts/sessions/P0-03-kit-corpus.md en entier.
2. Vérifie que P0-02 est fusionnée.
3. Vérifie par recherche web les options d'enregistrement d'appels entrants (Twilio, OVHcloud) : étapes, format audio, coût. Date de consultation.
4. Produis les livrables de la fiche. Le format d'annotation doit être directement exploitable par le banc STT (P0-04) : documente-le précisément.
5. Mets à jour docs/TACHES_MANUELLES.md : H-04 pointe vers docs/corpus/.
6. Termine selon CLAUDE.md « Fin de session » : rédige et committe le rapport de fin de session `docs/rapports/P0-03.md` au format de docs/rapports/MODELE.md, README à jour tel qu'il sera après fusion (P0-03 ✅), PR vers main, sans fusionner. En dernier, consigne ta passe dans ROADMAP.md (ligne de journal + état actuel, directement sur main : règle « Journal de suivi » de CLAUDE.md).
```

## Recette spécifique

- Compter scénarios, métiers, intentions, urgences et adresses difficiles (script ou relecture) et comparer aux critères.
- Parser l'exemple d'annotation avec la grammaire décrite : est-il non ambigu ?
- Vérifier qu'aucune adresse n'est celle d'un particulier identifiable.
