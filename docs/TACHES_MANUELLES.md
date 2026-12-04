# Tâches manuelles du fondateur

Ces tâches ne peuvent pas être confiées à un agent : elles demandent un téléphone, une carte SIM, une pièce d'identité, une rencontre, un achat ou une signature. Elles conditionnent des sessions d'agents : les lancer **tôt**, surtout celles qui ont un délai externe.

Statuts : ⬜ À faire · 🚧 En cours · ✅ Fait. Mettre à jour ce tableau directement (commit sur `main` autorisé pour ce seul fichier, ou dans la PR de la session concernée).

| ID | Tâche | Pourquoi / débloque | Quand | Préparée par | Statut |
| --- | --- | --- | --- | --- | --- |
| H-01 | Créer les comptes **Gladia** et **Deepgram** ; vérifier que la clé **Mistral** donne accès à Voxtral Realtime et Voxtral TTS 3 (préversion) et qu'une voix française existe | P0-04, P0-05 | S1 | — | ⬜ |
| H-02 | **Commander le numéro 09 + trunk SIP** (OVHcloud recommandé, Twilio en alternative) chez un opérateur qui pratique le MAN. Fournir pièce d'identité, Kbis ou justificatif d'adresse | Délai de validation de plusieurs jours. Débloque H-05, P1-02 | **S1, en premier** | — | ⬜ |
| H-03 | Se procurer 4 ou 5 **cartes SIM** (forfaits sans engagement non bloqués de préférence : pas d'Orange Mobicarte, qui n'offre pas le renvoi) pour couvrir, avec le forfait du fondateur, les 4 opérateurs de réseau (Orange ou Sosh, SFR, Bouygues, Free) plus un opérateur virtuel ; disposer d'un iPhone et d'un Android. **Liste et budget :** [docs/renvoi/liste-achats.md](renvoi/liste-achats.md) | H-05 | S1 | P0-06 (liste) | ⬜ |
| H-04 | **Enregistrer le corpus** : 30 à 50 appels simulés sur un vrai réseau téléphonique (objectif 200 à terme), accents, bruit de chantier, adresses difficiles, vocabulaire métier. Kit complet dans [docs/corpus/](corpus/) : ouvrir le compte et le numéro Twilio, faire signer le [consentement](corpus/consentement.md), vérifier les adresses sur la BAN, enregistrer les [50 scénarios](corpus/scenarios.md) selon la [procédure](corpus/procedure-enregistrement.md) (environ 11 $ pour 50 appels), stocker hors du dépôt, annoter selon le [guide d'annotation](corpus/guide-annotation.md) | P0-05 | S2 | P0-03 (kit) | ⬜ |
| H-05 | **Exécuter la matrice de renvoi d'appel** : suivre le [protocole de tests](renvoi/protocole-tests.md) et remplir la [matrice de résultats](resultats/matrice-renvoi.md). Codes par opérateur : [codes-operateurs.md](renvoi/codes-operateurs.md) | Porte 0 | S2 | P0-06 (kit) | ⬜ |
| H-06 | Mener **15 entretiens d'artisans** et identifier 5 à 10 pilotes ; remplir la [grille de synthèse anonymisée](resultats/entretiens-synthese.md). Utiliser le [guide d'entretien](entretiens/guide.md) et le [plan de recrutement](entretiens/recrutement.md) | Porte 0, P1-14 | S2-S3 | P0-07 (kit) | ⬜ |
| H-07 | Contacter **Obat, Tolteck, Extrabat, Batappli** (rendez-vous partenariat). Utiliser les [brouillons de courriels](partenariats/courriels-editeurs.md), consulter les [fiches éditeurs](partenariats/fiches-editeurs.md), mettre à jour le [tableau de suivi](resultats/partenariats-editeurs.md) | Porte 0 (question ouverte 3) | S2 | P0-07 (courriels) | ⬜ |
| H-08 | Faire relire par un **juriste** le script d'urgence et la phrase d'accueil (AI Act, RGPD). Dossier complet : [docs/specs/dossier-juriste.md](specs/dossier-juriste.md) (21 questions, textes mot pour mot, références légales) | Avant tout test avec du public (P1-13) | S2-S8 | P0-02 (textes) | ⬜ |
| H-09 | Louer le **VPS** (≥ 2 vCPU, 4 Go RAM, IP publique, UDP 5060 et plage RTP ouverts, hébergé dans l'UE) et acheter le **nom de domaine** ; donner l'accès SSH au poste local | P1-01 | S3 | — | ⬜ |
| H-10 | Ouvrir le compte **Brevo** : crédits SMS, expéditeur alphanumérique, domaine d'envoi e-mail authentifié (SPF, DKIM, DMARC) | P1-08 | S4 | — | ⬜ |
| H-11 | Créer le **projet Google Cloud**, l'écran de consentement OAuth et les identifiants ; compte Google de test. Option : application Microsoft Entra pour Outlook | P1-07 | S4 | — | ⬜ |
| H-12 | **Structure juridique** (SAS ou micro-entreprise), **RC Pro** couvrant le logiciel, et réponse à la question ouverte 6 de l'étude (transposition française de la directive 2024/2853, assurance adaptée), à voir avec l'assureur et le juriste. **CGV** avec les clauses de l'étude : obligation de moyens, artisan maître du rendez-vous et du devis, exclusion des urgences vitales, aucune promesse chiffrée de chiffre d'affaires, pas d'engagement de durée. **Contrat de sous-traitance RGPD** (art. 28) en annexe | Avant d'ouvrir le service à de vrais clients d'artisans (P1-13, P1-14) | S6-S8 | P0-02 (`dossier-juriste.md`) | ⬜ |
| H-13 | Configurer les **secrets** dans l'environnement cloud et le `.env` local au fur et à mesure | Chaque session | Continu | [ENVIRONNEMENTS.md](ENVIRONNEMENTS.md) | ⬜ |
| H-14 | **Lancer les recettes** (session neuve). L'agent de recette fusionne lui-même au verdict ACCEPTÉ ; le fondateur fusionne seulement si un garde-fou l'en empêche (recette 📱, décision attendue, environnement qui refuse) | Chaque session | Continu | [PROCESSUS.md](PROCESSUS.md) | — |
| H-15 | **Recette téléphonique** des sessions 📱 (P1-02, P1-04, P1-11, P1-13) | Fusion de ces sessions | S5-S9 | Rapport de recette | ⬜ |

## Ordre recommandé pour la première semaine

1. **H-02** tout de suite (le délai de validation est le chemin critique de la phase 0).
2. **H-01** et **H-03** dans la foulée.
3. Pendant ce temps, lancer les sessions P0-01, P0-02, P0-06 et P0-07 (cloud, sans clé).
4. **H-09** avant la fin de S3 pour démarrer la phase 1 sans attendre.
