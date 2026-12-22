---
name: priorites-semaine
description: "Rédiger un message hebdomadaire de priorités hiérarchisées à partir des demandes et des sources accessibles. Invocation manuelle uniquement."
disable-model-invocation: true
---

# Priorités de la semaine

## Objectif
Rédiger un message court, prêt à copier dans le canal de l'équipe, présentant les tâches par importance décroissante, les contraintes utiles et la charge. Ne pas publier sans demande explicite et confirmation de l'utilisateur.

## Recherche
1. Suivre `.agents/rules/agents.md` et les index concernés : skill Redmine pour les tickets, index Google Workspace pour Chat et Agenda. Découvrir les outils et leurs paramètres disponibles. Utiliser exclusivement la CLI prescrite par le skill Redmine ; si une recherche n'est pas possible, le signaler sans contourner la restriction.
2. Partir des sujets, personnes, tickets et ordre donnés par l'utilisateur. Pour la semaine demandée, ou la semaine courante si non précisée, consulter de manière ciblée les tickets et leur historique, les échanges pertinents et le calendrier quand nécessaire. Ne pas se limiter aux tickets assignés : des demandes peuvent avoir été formulées dans un échange ou transmises à un collègue.
3. Relever les actions attendues de l'utilisateur, leur avancement, les échéances et les absences pertinentes. Distinguer faits, déclarations de l'utilisateur et hypothèses ; ne pas déduire une date, une tâche, une disponibilité ou un statut de l'assignation seule. Signaler les sources indisponibles, résultats incomplets et contradictions sans les présenter comme des faits établis. Vérifier auprès des collègues si une passation ou un ancien état rend le travail restant incertain.
4. Hiérarchiser selon l'ordre explicitement donné par l'utilisateur ; sinon s'appuyer sur les urgences et échéances vérifiées. Si l'ordre est incertain, le présenter comme proposé ou poser une question courte. Ne pas inventer d'estimation ou de charge : utiliser celle indiquée par l'utilisateur, sinon demander ou marquer « à préciser ».

## Message
- Commencer par « Bonjour à tous ! Voici mes priorités de la semaine : ».
- Regrouper les sujets sous des rubriques simples adaptées à la semaine et aux usages du canal, par exemple « Avant-vente : », « Gestion / interne : », « Optimum : » ou « Seenorest : ». Distinguer clairement les sujets internes des sujets clients, sans inventer leur catégorie. Classer les rubriques et leurs sujets selon les priorités exprimées ou vérifiées ; si nécessaire, préciser que l'ordre est proposé.
- Sous chaque rubrique, écrire une ligne concise par sujet, commençant par un tiret simple suivi d'un espace (« - »), puis par le numéro de ticket ou le nom du sujet et deux-points. Employer une formulation directe et courte, sans promettre une fin non confirmée.
- Rédiger en texte simple, sans texte en gras ni autre mise en forme Markdown pour les rubriques.
- Adopter un ton naturel et informel, proche des formulations de l'utilisateur, y compris une touche d'humour ou « ^^ » lorsqu'il les emploie. Éviter les détails et les formulations plus formelles que nécessaire.
- Ne jamais utiliser le tiret cadratin « — » dans les réponses ou les brouillons ; préférer les deux-points, la virgule ou le point.
- Après une ligne vide, ajouter une seule ligne « Contraintes : ... » si une absence, un congé, un jour férié, une échéance, un rendez-vous ou une autre contrainte utile aux collègues est connu et pertinent. Regrouper les contraintes sur cette ligne et ne pas supposer qu'un jour férié est chômé sans confirmation.
- Terminer à la ligne suivante par « Charge : ok », « Charge : élevée » ou la formulation fournie par l'utilisateur ; si inconnue, « Charge : à préciser ».
- Précéder le brouillon d'un bref point sur les informations incertaines ou contradictoires lorsqu'il y en a. Ne pas ajouter de contexte inutile dans le message.

## Vérification
Relire l'ordre, les numéros, les statuts, les contraintes et la charge ; respecter les corrections de l'utilisateur. Livrer le brouillon sans envoyer de message ni modifier de ticket. Si l'utilisateur demande un envoi, suivre les règles Google Workspace et obtenir la confirmation requise du texte et de la destination.
