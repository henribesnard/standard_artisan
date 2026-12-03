# Fiches éditeurs — Logiciels de devis BTP

Ce document rassemble ce qu'on sait de chaque éditeur de logiciels de devis du BTP ciblé pour un partenariat. Les informations sont sourcées et datées. Elles servent à préparer les rendez-vous de la tâche H-07.

*Dernière mise à jour : 2026-12-03.*

---

## 1. Obat

| | |
| --- | --- |
| **Éditeur** | Obat SAS |
| **Siège** | 144 rue Paul Bellamy, 44000 Nantes |
| **Création** | 2019 |
| **Effectif** | ~50 personnes |
| **Clients revendiqués** | 21 000+ artisans et entreprises du bâtiment |
| **Positionnement** | Logiciel tout-en-un : devis, facturation, suivi de chantier, planning, CRM, marketplace |
| **Tarif** | À partir de 24 €/mois (source : comparateur-efacturation.fr, 12/2026) |
| **Contact** | contact@obat.fr · 02 53 48 07 06 |
| **Site** | [obat.fr](https://www.obat.fr) |

### API et intégrations

- **API publique documentée :** non trouvée. Les sources se contredisent — certaines mentionnent une « API documentée », d'autres l'absence d'API ouverte (source : foxeet.fr, independant.io, 12/2026).
- **Connecteur Pennylane :** l'intégration comptable passe par le connecteur Chift (source : help.pennylane.com, 12/2026).
- **Intégrations connues :** BatiChiffrage (bibliothèque de prix), Tarifeo, plateforme de facturation électronique via Iopole.
- **Marketplace :** pas de marketplace de connecteurs ouverte aux tiers à ce jour.

### Partenariats existants

- Partenaire officiel de la **CAPEB** (source : capeb.fr, 01/2026).
- Partenaire de CEDEO et Point.P (via la CAPEB).
- Plateforme agréée de facturation électronique via Iopole (source : infos-pa.com, 12/2026).

### Ce qu'on demanderait

Import de fiches d'appel (contact + demande) dans le CRM ou les devis en attente, éventuellement lecture de l'agenda si un tel module existe, référencement comme partenaire ou marque blanche.

### Points d'attention

- L'absence d'API publique rend l'intégration technique incertaine : il faut vérifier directement avec Obat ce qui est possible.
- Obat pourrait voir le standard téléphonique comme un service complémentaire pour ses clients ou comme un concurrent sur la gestion des demandes entrantes.

---

## 2. Tolteck

| | |
| --- | --- |
| **Éditeur** | Tolteck SAS |
| **Siège** | 12 place de l'Iris, 92400 Courbevoie |
| **Création** | 2016 |
| **Fondateurs** | Pierre-Philippe de Bouville, Adrien Vergé (Polytechnique) |
| **Clients revendiqués** | 30 000+ artisans |
| **Positionnement** | Logiciel de devis/facture simple et rapide, 100 % en ligne, utilisable hors connexion |
| **Tarif** | 19 €/mois (annuel) ou 25 €/mois (mensuel) (source : outilios.fr, 12/2026) |
| **Contact** | Paul Danjou (directeur) · 01 76 44 05 14 · formulaire sur tolteck.com |
| **Site** | [tolteck.com](https://www.tolteck.com) |

### API et intégrations

- **API publique :** aucune documentation développeur trouvée (source : outilios.fr, keltoola.fr, 12/2026).
- **Intégrations connues :** Solu+ (logiciel de chiffrage), Point.P, Cédéo, Plateforme du Bâtiment (catalogues fournisseurs).
- **Facturation électronique :** conformité annoncée pour 2026 (réception et émission).

### Partenariats existants

- Partenariats avec des distributeurs de matériaux (Point.P, Cédéo).
- Pas de programme de partenariat technique tiers identifié.

### Ce qu'on demanderait

Création automatique d'un contact ou d'un devis en attente à partir de la fiche d'appel, synchronisation des ouvrages pour identifier le type de travaux.

### Points d'attention

- Pas d'API publique : toute intégration nécessite un accord direct avec Tolteck.
- La simplicité revendiquée du produit (« un devis en 5 minutes ») peut rendre l'éditeur réticent à ajouter de la complexité.
- 30 000 artisans : base d'utilisateurs significative.

---

## 3. Extrabat

| | |
| --- | --- |
| **Éditeur** | Extrabat France SAS |
| **Siège** | 49 boulevard Besson Bey, 16000 Angoulême |
| **Création** | 2008 (immatriculation) |
| **Positionnement** | ERP BTP complet : CRM, devis, facturation, suivi de chantier, planning, marketplace — cible TPE à PME |
| **Modules** | 16 modules intégrés, 200+ fonctionnalités |
| **Tarif** | Sur devis (source : extrabat.com, 12/2026) |
| **Contact** | contact@extrabat.com · 09 87 87 69 20 |
| **Site** | [extrabat.com](https://www.extrabat.com) |

### API et intégrations

- **API ouverte :** oui. Extrabat propose une API accessible aux clients et partenaires techniques pour interfacer les données (bons de commande, articles, clients, factures, employés, agenda) (source : blog.creatic-agency.fr, servicescompris.extrabat.com, 12/2026).
- **Clé API :** accessible dans les paramètres du compte (Réglages > Magasin > Utilisateurs > clé d'authentification).
- **Marketplace :** oui, permet de connecter Extrabat à d'autres outils (source : keltoola.fr, 12/2026).
- **Connecteurs existants :** Grizoo (gestion de piscines), logiciels d'analyse de l'eau (Ocediciel, Actisoft, Test'o), WordPress (création automatique de contacts).
- **Protocole EDI :** mentionné dans l'étude avant développement, sans détails publics trouvés.

### Partenariats existants

- Réseau de commerciaux (Angoulême, Lyon, Nantes).
- Spécialisation forte dans le secteur piscine (Extrabat Piscine).

### Ce qu'on demanderait

Création automatique d'une fiche client ou d'un dossier, lecture de l'agenda pour proposer un créneau, référencement dans la marketplace Extrabat.

### Points d'attention

- **Éditeur le plus ouvert techniquement** des quatre : API documentée, marketplace, connecteurs tiers.
- La cible d'Extrabat (PME, 200+ fonctionnalités) peut être décalée par rapport à notre cible initiale (artisans seuls ou TPE).
- Le protocole EDI mentionné dans l'étude n'a pas pu être vérifié.

---

## 4. Batappli (Systemlog)

| | |
| --- | --- |
| **Éditeur** | Systemlog (groupe ISAGRI depuis 2018) |
| **Siège** | 215 avenue Clément Ader, 34170 Castelnau-le-Lez (Montpellier) |
| **Création** | 1999 |
| **Positionnement** | Logiciel historique de devis/facture BTP, avec assistant IA de chiffrage intégré |
| **Tarif** | Sur devis (source : batappli.fr, 12/2026) |
| **Contact** | info@systemlog.fr · client@systemlog.fr · support@systemlog.fr · 04 99 13 32 00 |
| **Site** | [batappli.fr](https://www.batappli.fr) |

### API et intégrations

- **API publique :** aucune API ouverte documentée (source : logiciels.pro, keltoola.fr, 12/2026).
- **Export comptable :** oui, vers les principaux logiciels comptables.
- **Facturation électronique :** plateforme agréée incluse depuis le 01/09/2026.
- **Intégrations :** pas de marketplace ni de connecteurs tiers identifiés.

### Partenariats existants

- Fait partie du groupe ISAGRI (1er éditeur français indépendant, 9e national).
- Équipe et hotline en France (Montpellier).

### Ce qu'on demanderait

Export des fiches d'appel dans un format importable par Batappli (CSV, e-mail structuré, PDF). À terme, une intégration plus directe si Batappli envisage d'ouvrir des connecteurs.

### Points d'attention

- Pas d'API publique : l'intégration directe semble improbable sans accord du groupe ISAGRI.
- L'appartenance au groupe ISAGRI peut compliquer les discussions (décisions centralisées) ou les faciliter (ressources techniques).
- L'assistant IA de chiffrage intégré montre une ouverture de Systemlog à l'IA — argument utile dans la discussion.

---

## Synthèse comparative

| Éditeur | API publique | Marketplace | Clients | Priorité de contact |
| --- | --- | --- | --- | --- |
| **Extrabat** | Oui (REST) | Oui | Non communiqué | **1 — le plus ouvert** |
| **Obat** | Incertain (connecteur Chift) | Non | 21 000+ | 2 — base d'utilisateurs forte |
| **Tolteck** | Non | Non | 30 000+ | 3 — base d'utilisateurs la plus large |
| **Batappli** | Non | Non | Non communiqué | 4 — groupe ISAGRI, décision plus lourde |

### Stratégie de contact recommandée

1. Commencer par **Extrabat** : API ouverte, partenariat technique le plus réaliste à court terme.
2. Contacter **Obat** en parallèle : forte base d'utilisateurs, partenaire CAPEB.
3. **Tolteck** ensuite : pas d'API mais 30 000 artisans.
4. **Batappli** en dernier : pas d'API, structure de groupe, mais acteur historique.

Dans tous les cas, même sans partenariat, la **sortie universelle** (e-mail structuré, PDF, vCard, CSV) permet de transmettre les fiches d'appel à n'importe quel artisan, quel que soit son logiciel.
