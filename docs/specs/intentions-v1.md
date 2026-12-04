# Intentions de la V1 — spécification fonctionnelle

Ce document liste les 10 intentions reconnues par l'agent vocal en V1. Pour chaque intention : les déclencheurs (ce que dit l'appelant), les informations à recueillir et l'issue attendue.

L'identification de l'intention est faite par le modèle de langage à l'étape 4 du [parcours d'appel](parcours-appel.md).

---

## 1. Demande de devis

**Déclencheurs :** l'appelant veut un devis, un chiffrage, une estimation, un rendez-vous pour évaluer des travaux. Exemples : « je voudrais un devis », « combien ça coûterait pour… », « j'aurais besoin d'un chiffrage ».

**Informations à recueillir :**
- Type de travaux (voir [qualification-par-metier.md](qualification-par-metier.md))
- Adresse du lieu d'intervention (vérifiée BAN)
- Nom de l'appelant
- Numéro de rappel (si différent du numéro présenté)
- Créneau souhaité pour le rendez-vous de devis
- Description libre des travaux

**Issue attendue :** fiche complète transmise à l'artisan, créneau de devis posé ou à confirmer, SMS au client.

---

## 2. Dépannage non urgent

**Déclencheurs :** l'appelant a une panne ou un dysfonctionnement qui ne relève pas d'une urgence vitale. Exemples : « ma chaudière ne marche plus », « j'ai une fuite sous l'évier », « mon radiateur ne chauffe pas », « mon interrupteur ne fonctionne plus ».

**Informations à recueillir :**
- Nature de la panne (voir [qualification-par-metier.md](qualification-par-metier.md))
- Depuis quand (aujourd'hui, hier, plusieurs jours)
- Impact (plus d'eau chaude, plus de chauffage, pièce concernée)
- Adresse du lieu d'intervention (vérifiée BAN)
- Nom de l'appelant
- Numéro de rappel
- Disponibilité pour l'intervention

**Issue attendue :** fiche complète transmise à l'artisan avec le niveau d'urgence « non vital — dépannage », créneau posé ou à confirmer, SMS au client.

---

## 3. Urgence (gaz, CO, fumée, électricité)

**Déclencheurs :** détectés par le module déterministe (voir [urgences.md](urgences.md) et [urgences.yaml](urgences.yaml)). Expressions (jamais un mot isolé ambigu comme « gaz » ou « fumée ») : odeur ou fuite de gaz, monoxyde, détecteur de CO qui sonne, symptômes avec un appareil à combustion, il y a de la fumée, a pris feu, étincelles, eau dans le tableau électrique, électrocution, etc. Cinq catégories : gaz, CO, incendie / fumée, électrique, électrisation.

**Informations à recueillir :** aucune qualification complémentaire. Le script d'urgence prend le relais immédiatement.

**Issue attendue :**
1. Script d'urgence mot pour mot (consignes de sécurité, numéros d'urgence).
2. Alerte immédiate à l'artisan (SMS + notification).
3. Journalisation complète de l'événement.

**L'agent ne décide jamais seul d'une urgence : la détection repose sur des règles déterministes.**

---

## 4. Suivi d'un chantier en cours

**Déclencheurs :** l'appelant est un client existant qui veut des nouvelles d'un chantier, d'une commande de pièce ou d'une intervention programmée. Exemples : « je voulais savoir où en est mon chantier », « la pièce a été commandée ? », « l'artisan doit passer quand ? ».

**Informations à recueillir :**
- Nom de l'appelant
- Numéro de rappel
- Référence ou description du chantier / de l'intervention précédente
- Question précise

**Issue attendue :** fiche transmise à l'artisan avec la mention « suivi de chantier » et la question de l'appelant. L'agent ne donne pas de réponse sur l'état du chantier : « C'est l'artisan qui pourra vous répondre. Je lui transmets votre message et il vous rappellera. »

---

## 5. Modification ou annulation de rendez-vous

**Déclencheurs :** l'appelant veut déplacer, reporter ou annuler un rendez-vous existant. Exemples : « je voudrais décaler mon rendez-vous », « je ne suis plus disponible mardi », « j'annule le rendez-vous ».

**Informations à recueillir :**
- Nom de l'appelant
- Date et créneau du rendez-vous existant (si connu)
- Nouveau créneau souhaité (si modification)
- Raison (facultatif)

**Issue attendue :** fiche transmise à l'artisan avec la mention « modification de rendez-vous » ou « annulation ». L'agent ne modifie pas l'agenda directement dans cette intention : il transmet la demande. « Je transmets votre demande à l'artisan. Il vous recontactera pour confirmer. »

---

## 6. Fournisseur ou démarcheur

**Déclencheurs :** l'appelant se présente comme un fournisseur, un commercial, un démarcheur ou un partenaire potentiel. Exemples : « je suis de la société X, je voudrais proposer… », « je représente… », « on propose des panneaux solaires… ».

**Informations à recueillir :** aucune.

**Issue attendue :** l'agent indique poliment que l'artisan ne prend pas les appels commerciaux par cette ligne et invite à le contacter par e-mail. L'appel est terminé. L'événement est journalisé. Aucune fiche n'est transmise à l'artisan (sauf paramétrage contraire).

---

## 7. Appel personnel pour l'artisan

**Déclencheurs :** l'appelant est un ami, un membre de la famille, ou indique vouloir joindre l'artisan à titre personnel. Exemples : « c'est sa femme », « je suis un ami, je voulais juste lui parler », « c'est personnel ».

**Informations à recueillir :**
- Nom de l'appelant
- Message à transmettre

**Issue attendue :** l'agent propose de prendre un message, le transmet par SMS à l'artisan avec la mention « message personnel ». **L'agent ne divulgue jamais l'agenda, l'adresse ni le numéro personnel de l'artisan**, même si l'appelant insiste.

---

## 8. Réclamation

**Déclencheurs :** l'appelant exprime un mécontentement sur une intervention passée, un devis, un travail mal fait ou un problème de facturation. Exemples : « je ne suis pas satisfait », « le travail n'a pas été bien fait », « j'ai un problème avec la facture ».

**Informations à recueillir :**
- Nom de l'appelant
- Numéro de rappel
- Description du problème
- Date de l'intervention concernée (si connue)
- Ce que l'appelant attend (reprise, remboursement, explication)

**Issue attendue :** fiche transmise à l'artisan avec la mention « réclamation » et le détail du problème. L'agent fait preuve d'empathie mais ne prend aucun engagement : « Je comprends votre mécontentement. Je transmets votre message à l'artisan, qui vous recontactera pour en discuter. »

---

## 9. Question pratique

**Déclencheurs :** l'appelant pose une question sur les horaires, la zone d'intervention, les types de travaux réalisés, les moyens de paiement acceptés, etc. Exemples : « vous intervenez sur [ville] ? », « vous faites de la climatisation ? », « vous prenez la carte ? ».

**Informations à recueillir :**
- La question elle-même
- Nom et numéro de rappel (si la réponse nécessite un rappel)

**Issue attendue :** l'agent répond aux questions configurées par l'artisan (zone d'intervention, métiers, horaires d'ouverture). Pour les questions non configurées : « Je ne dispose pas de cette information. Souhaitez-vous que l'artisan vous rappelle ? » Si oui, une fiche est transmise.

---

## 10. Autre

**Déclencheurs :** toute demande qui ne correspond à aucune des 9 intentions ci-dessus.

**Informations à recueillir :**
- Nom de l'appelant
- Numéro de rappel
- Description libre de la demande

**Issue attendue :** l'agent indique poliment que la demande sort du périmètre et propose de prendre un message. Si l'appelant accepte, une fiche est transmise avec l'intention « autre ».

---

## Tableau récapitulatif

| # | Intention | Fiche transmise | SMS au client | Créneau |
| --- | --- | --- | --- | --- |
| 1 | Demande de devis | Oui (complète) | Oui | Oui |
| 2 | Dépannage non urgent | Oui (complète) | Oui | Oui |
| 3 | Urgence | Alerte | Non (consignes orales) | Non |
| 4 | Suivi de chantier | Oui (message) | Non | Non |
| 5 | Modification de rendez-vous | Oui (message) | Non | Non |
| 6 | Fournisseur ou démarcheur | Non (sauf paramétrage) | Non | Non |
| 7 | Appel personnel | Oui (message personnel) | Non | Non |
| 8 | Réclamation | Oui (réclamation) | Non | Non |
| 9 | Question pratique | Selon le cas | Non | Non |
| 10 | Autre | Si message pris | Non | Non |
