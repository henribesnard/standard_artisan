# Guide d'entretien artisan — 30 minutes

Ce guide accompagne le fondateur pour mener les 15 entretiens exploratoires avec des artisans du bâtiment. L'objectif est de comprendre comment ils gèrent aujourd'hui les appels manqués, leurs outils, et leur réaction face à un assistant vocal IA — sans orienter vers la solution.

**Durée :** 30 minutes (5 min intro + 20 min questions + 5 min démo et clôture).

**Matériel :** téléphone ou visio, grille de synthèse ([`docs/resultats/entretiens-synthese.md`](../resultats/entretiens-synthese.md)), un téléphone de test pour la démonstration du renvoi.

**Rappel déontologique :** les données sont anonymisées (code artisan, pas de nom). Aucun enregistrement audio sans consentement explicite. Les notes restent hors du dépôt ; seuls les agrégats anonymisés y entrent.

---

## 1. Introduction (5 min)

> Bonjour, merci d'avoir accepté cet échange. Je travaille sur un projet de standard téléphonique pour les artisans du bâtiment. Je cherche à comprendre comment vous gérez vos appels aujourd'hui — il n'y a pas de bonne ou de mauvaise réponse. L'entretien dure environ 30 minutes. Vos réponses resteront anonymes.

- Confirmer le métier et la taille de l'entreprise (nombre de salariés, artisan non compris : 0, 1-5, plus de 5).
- Demander l'autorisation de prendre des notes.

---

## 2. Appels manqués et rappels (5 min)

1. Dans une journée de travail normale, à quels moments êtes-vous le plus souvent injoignable au téléphone ?
2. Quand vous voyez un appel manqué, comment décidez-vous de rappeler ou non ?
3. Combien d'appels manqués estimez-vous avoir par semaine ?
4. Parmi ces appels, combien se transforment en demande de devis ou d'intervention ?
5. Qu'est-ce qui se passe quand un client potentiel n'arrive pas à vous joindre — avez-vous des retours ?

---

## 3. Organisation et outils (5 min)

6. Comment tenez-vous votre planning au quotidien — papier, téléphone, application ?
7. *(Si agenda numérique)* Quelle application utilisez-vous ?
8. Utilisez-vous un logiciel pour vos devis et factures ? Si oui, lequel ?
9. Comment recevez-vous les demandes de devis — téléphone, e-mail, SMS, autre chose ?
10. Quand un client vous décrit un problème par téléphone, comment notez-vous les informations (adresse, description du problème, urgence) ?

---

## 4. Messagerie vocale et renvoi d'appel (3 min)

11. Votre messagerie vocale est-elle activée ? Les clients vous laissent-ils des messages ?
12. *(Si oui)* Que faites-vous de ces messages — les écoutez-vous dans la journée ?
13. Avez-vous déjà utilisé le renvoi d'appel vers un autre numéro — par exemple vers un secrétariat ou un collègue ?
14. *(Si renvoi utilisé)* Comment cela a-t-il fonctionné ? Avez-vous rencontré des problèmes ?

> **Note pour le fondateur :** cette section éclaire la question de la messagerie vocale écrasée par le renvoi. Observer si l'artisan tient à sa messagerie vocale ou ne l'utilise pas.

---

## 5. Réaction face à un assistant IA (4 min)

> Imaginez qu'un de vos clients vous appelle pendant que vous êtes sur un chantier. Après 20 secondes de sonnerie, au lieu de tomber sur votre messagerie, il parle à un assistant vocal qui dit : « Bonjour, vous êtes bien chez [votre entreprise], je suis l'assistant virtuel. Comment puis-je vous aider ? ». L'assistant note la demande du client, vérifie l'adresse, et vous envoie un résumé par SMS.

15. Quelle est votre première réaction en entendant ce scénario ?
16. Qu'est-ce qui vous inquiéterait le plus dans ce fonctionnement ?
17. Qu'est-ce qui vous semblerait le plus utile ?
18. Que pensez-vous que vos clients diraient en parlant à cet assistant ?

---

## 6. Prix et conditions (3 min)

19. Aujourd'hui, combien payez-vous par mois pour votre forfait téléphonique professionnel et vos outils de gestion ?
20. Pour un service comme celui décrit, quel budget mensuel vous semblerait acceptable ?
21. Qu'est-ce qui vous ferait arrêter un tel service au bout d'un mois ?
22. Qu'est-ce qui vous convaincrait de le recommander à un confrère ?

---

## 7. Démonstration du renvoi et clôture (5 min)

> **Démonstration :** le fondateur montre sur un téléphone de test comment activer le renvoi d'appel sur non-réponse après 20 secondes (code `**61*numéro**20#`, comme le scénario de la section 5 et le test de l'[étude](../etude/etude-avant-developpement.md#prérequis-avant-le-démarrage-du-mvp)), puis passe un appel de test et désactive le renvoi (`##61#`).
>
> **Numéro cible :** le numéro 09 de la plateforme s'il est déjà commandé (H-02) ; sinon le numéro d'un second téléphone du fondateur, qu'il fait sonner devant l'artisan. Le renvoi se fait toujours depuis le téléphone de test du fondateur, jamais depuis celui de l'artisan. Le code et le délai réels varient selon l'opérateur : voir le kit de la matrice de renvoi (P0-06).

23. *(Après la démo)* Qu'est-ce qui vous paraît simple, et qu'est-ce qui vous paraît compliqué, dans cette manipulation ?
24. *(Si la messagerie vocale est écrasée)* Si le renvoi remplaçait votre messagerie vocale habituelle, qu'est-ce que cela changerait pour vous ?

> **Question pilote :** Nous cherchons quelques artisans pour tester ce service gratuitement pendant quelques semaines, sur leur propre ligne. Qu'en pensez-vous, et à quelles conditions le feriez-vous ?

- Noter dans la grille « Oui », « Non » ou « Peut-être » d'après la réponse, et les conditions dans « Remarques ».
- Si oui : noter le contact pour le recrutement pilote (hors dépôt).
- Remercier l'artisan pour son temps.

---

## Conseils pour le fondateur

- **Ne pas vendre.** L'objectif est de comprendre, pas de convaincre. Si l'artisan n'est pas intéressé, c'est une information précieuse.
- **Laisser les silences.** L'artisan réfléchit. Ne pas combler chaque silence par une relance.
- **Ne pas corriger.** Si l'artisan dit quelque chose de faux sur la technologie, noter sans corriger.
- **Prendre des verbatims.** Les mots exacts de l'artisan sont plus utiles qu'un résumé.
- **Adapter l'ordre.** Si l'artisan aborde spontanément un sujet prévu plus loin, suivre son fil.
- **Respecter les 30 minutes.** Un artisan pressé qui accepte de parler mérite qu'on respecte son temps.
