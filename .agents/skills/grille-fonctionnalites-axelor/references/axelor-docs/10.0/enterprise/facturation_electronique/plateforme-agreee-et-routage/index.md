Source: https://docs.axelor.com/aos/en/enterprise/facturation_electronique/plateforme-agreee-et-routage

Version: 10.0

Retrieved: 2026-12-08

# Plateforme agréée et règles de routage

Le raccordement d'une société à sa plateforme agréée repose sur deux objets :

* la **plateforme agréée**, qui porte la connexion : environnement, identifiants, adresse de l'API, statut de connexion. Il est recommandé de n'avoir qu'une plateforme par société ;
* les **règles de routage**, une par service (réception, émission, e-reporting, annuaire), qui indiquent le canal utilisé et le paramétrage associé.

Les deux se trouvent dans le menu **Facturation électronique › Configuration**, avec les adresses électroniques.

## Liste des plateformes agréées

Le menu **Facturation électronique › Configuration › Plateformes agréées** affiche une ligne par plateforme, avec sa société, son environnement, son état actif et son statut de connexion.

Liste des plateformes agréées et ses boutons Inscription, Synchroniser et Configurer les batchs.

![Liste des plateformes agréées et ses boutons Inscription, Synchroniser et Configurer les batchs.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/pa-liste.png)

Trois boutons sont propres à cette liste :

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bouton Rôle|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Inscription** Ouvre, dans un nouvel onglet du navigateur, le formulaire d'inscription à la plateforme agréée Axelor.|  |  |  |  | | --- | --- | --- | --- | | **Synchroniser** Récupère les plateformes Axelor déjà ouvertes pour les sociétés de l'utilisateur et crée celles qui manquent dans AOS.|  |  | | --- | --- | | **Configurer les batchs** Ouvre l'assistant de création des batchs pour les plateformes sélectionnées. Voir [Batchs et automatisation](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/batchs-et-automatisation). | | | | | | | |

## Plateforme agréée Axelor

### Inscription

Le bouton **Inscription** ouvre le formulaire d'inscription à la plateforme agréée Axelor. La procédure d'inscription elle-même est décrite dans le [guide d'inscription à la plateforme agréée Axelor](https://axelor.com/wp-content/uploads/2026/08/annexe-guide-inscription-plateforme-agreee.pdf).

À la fin de l'inscription, AOS crée la plateforme de la société dont le SIREN correspond, si elle n'existe pas encore, et ouvre sa fiche.

### Synchroniser

Le bouton **Synchroniser** rattrape les cas où la plateforme n'a pas été créée à la fin de l'inscription, par exemple si l'inscription a été faite depuis un autre environnement. Il interroge la plateforme Axelor pour les SIREN des sociétés de l'utilisateur, puis :

* si une société a déjà une plateforme dans AOS, celle-ci est conservée telle quelle : rien n'est recréé ni écrasé ;
* sinon, la plateforme est créée avec ses règles de routage.

Si au moins une plateforme a été créée, l'assistant **Configurer les batchs** s'ouvre directement, limité aux plateformes qui viennent d'être créées. Les SIREN dont la plateforme n'a pas pu être créée y sont listés en rouge. Si aucune plateforme n'a été créée, un message indique le nombre de plateformes synchronisées.

warning

Le lien entre l'inscription et la société se fait par le SIREN. Vérifiez que le tiers de chaque société porte le bon SIREN avant l'inscription.

### Ce qui est créé

Une plateforme issue de l'inscription ou de la synchronisation présente les caractéristiques suivantes :

* son code et son nom reprennent le nom de la société ;
* son environnement est **Production** ;
* la case **Plateforme agréée Axelor** est cochée. Les onglets Authentification, API et Webhook sont masqués : l'authentification est gérée par Axelor ;
* quatre règles de routage sont créées :

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Règle Service Paramétrage|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Emission Émission Chemin de flux `afnor-flow`, paramètre du générateur de fichiers « Factur-X CII D22B EXTENDED »| Reception Réception Chemin de flux `afnor-flow`, paramètre de capture « Extended Factur-X settings »| E-reporting E-reporting Chemin de flux `afnor-flow`| Directory Annuaire Chemin d'annuaire `afnor-directory` | | | | | | | | | | | | | | |

Si l'entreprise reçoit ou émet dans un autre format que Factur-X, adaptez ensuite le paramètre de la règle concernée.

## Autre plateforme agréée

Avec une autre plateforme agréée, la fiche se crée avec le bouton **+** de la liste, puis se complète avec les informations transmises par la plateforme.

Fiche d'une plateforme agréée : en-tête, onglet Authentification et panneau Connexion.

![Fiche d'une plateforme agréée : en-tête, onglet Authentification et panneau Connexion.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/pa-fiche.png)

### En-tête

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Champ Description|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Code**, **Nom** Identification de la plateforme.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Société** Société raccordée. Obligatoire.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Environnement** **Bac à sable** pour les tests, **Production** pour les échanges réels.| **Actif** Seules les plateformes actives sont utilisées.|  |  | | --- | --- | | **Plateforme agréée Axelor** Cochée lorsque la plateforme a été créée par l'inscription. En lecture seule. | | | | | | | | | | | |

### Onglet Authentification

Le champ **Type d'authentification** indique comment AOS s'authentifie auprès de la plateforme :

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Type Champs Fonctionnement|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Identifiants client OAuth2 (client credentials)** **ID client**, **Secret client**, **URL du jeton** AOS demande un jeton d'accès à l'URL du jeton avec les identifiants du compte API. C'est le type par défaut.|  |  |  | | --- | --- | --- | | **Jeton Bearer** **Jeton**, **Date d'expiration du jeton** Le jeton fourni par la plateforme est envoyé tel quel à chaque appel. | | | | | | | | |

Le secret client et le jeton sont stockés chiffrés et masqués à l'écran.

Avec un jeton Bearer :

* le jeton est obligatoire ;
* la **Date d'expiration du jeton** est facultative. Elle sert seulement à prévenir : à moins de sept jours de l'échéance, ou une fois la date passée, la fiche affiche « Le jeton expire bientôt ou a déjà expiré : saisissez un nouveau jeton ci-dessus. ». Les appels ne sont jamais bloqués par cette date ;
* le bouton **Rafraîchir le jeton** est masqué : un jeton Bearer ne se renouvelle pas automatiquement. Lorsque la plateforme le refuse, remplacez-le dans la fiche.

### Onglet API

Onglet API de la plateforme agréée.

![Onglet API de la plateforme agréée.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/pa-api.png)

* **URL de base** : racine de l'API de la plateforme. Les chemins de service indiqués sur les règles de routage s'y ajoutent.
* **Tentatives max.** : nombre maximal de transmissions d'une même facture (3 par défaut). Au-delà, le bouton de retransmission de la facture est refusé.
* Les autres paramètres de l'onglet peuvent être laissés à leur valeur par défaut.

### Onglet Webhook

L'onglet Webhook n'est pas exploité dans cette version : laissez le webhook désactivé. Les nouvelles factures et les nouveaux statuts sont récupérés par les batchs.

### Onglet Règles de routage

L'onglet liste les règles de la plateforme et le statut de chacune.

Onglet Règles de routage de la plateforme agréée.

![Onglet Règles de routage de la plateforme agréée.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/pa-regles.png)

## Règles de routage

Le menu **Facturation électronique › Configuration › Règles de routage** liste les règles, regroupées par plateforme, avec leur statut de service.

Liste des règles de routage.

![Liste des règles de routage.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/regles-liste.png)

### Champs communs

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Champ Description|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Mode de transport** **Plateforme agréée** (appels API) ou **SFTP**.| **Plateforme Agréée** Plateforme utilisée. Visible et obligatoire en mode Plateforme agréée.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Nom** Libellé de la règle.|  |  |  |  | | --- | --- | --- | --- | | **Routage** Service couvert : Réception, Émission, E-reporting ou Annuaire.|  |  | | --- | --- | | **Société** Reprise de la plateforme en mode Plateforme agréée. | | | | | | | | | | | |

Le panneau **Configuration** affiche ensuite les champs propres au service choisi. Le panneau **Connexion** affiche le statut du service, la date du dernier contrôle et, en cas d'échec, le message d'erreur.

### Règle de réception

Règle de routage de réception.

![Règle de routage de réception.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/regle-reception.png)

* **Chemin du service de flux** : chemin fourni par la plateforme (`afnor-flow` pour la plateforme agréée Axelor).
* **Paramètres de capture des données** : paramétrage Data Capture utilisé pour lire les factures reçues. Si la [correspondance par format](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/installation-et-configuration#correspondance-par-format) est activée, le paramétrage est choisi selon le format reçu et non sur la règle.
* **Adresses acheteur autorisées (BT-49)** : liste des adresses électroniques de l'acheteur pour lesquelles les factures sont importées, une adresse par ligne. Si le champ est vide, toutes les factures sont importées. Le champ n'existe qu'en mode Plateforme agréée.
* **Sync curseur factures** et **Sync curseur cycle de vie** (panneau Connexion) : date du dernier flux récupéré par les batchs de réception. Ils sont mis à jour automatiquement.

La règle de réception sert aussi à la réception des statuts de cycle de vie et à la synchronisation des acquittements.

Le filtre sur les adresses de l'acheteur sert, par exemple, lorsque plusieurs systèmes de l'entreprise reçoivent leurs factures sur la même plateforme, chacun sous sa propre adresse. L'adresse de l'acheteur indiquée dans la facture est comparée, sans son schéma, à chaque ligne de la liste. Une facture sans adresse d'acheteur est importée. Une facture dont l'adresse ne figure pas dans la liste est conservée comme flux au statut de filtre **Filtré**, sans e-facture reçue ni facture fournisseur. Elle peut être traitée plus tard avec l'action **Générer le modèle Data Capture** du flux, décrite dans [Réception des factures](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/reception-de-factures#traiter-un-flux-re%C3%A7u-sans-e-facture).

### Règle d'émission

Règle de routage d'émission.

![Règle de routage d'émission.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/regle-emission.png)

* **Chemin du service de flux** : chemin fourni par la plateforme.
* **Paramètre du générateur de fichiers** : paramétrage File Generator qui définit le format des factures envoyées. Par défaut, « Factur-X CII D22B EXTENDED ».

La règle d'émission transmet les factures et tous les statuts de cycle de vie émis, y compris les statuts de paiement. Il n'y a pas de règle à part pour les paiements.

Lorsqu'une société a plusieurs règles d'émission actives, par exemple pour émettre dans deux formats, AOS demande quelle règle utiliser lors de la transmission manuelle d'une facture. Les batchs, eux, utilisent la règle qui leur est associée.

### Règle d'annuaire

Règle de routage d'annuaire.

![Règle de routage d'annuaire.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/regle-annuaire.png)

* **Chemin du service annuaire** : chemin fourni par la plateforme (`afnor-directory` pour la plateforme agréée Axelor).

La règle d'annuaire sert à la consultation de l'annuaire depuis la fiche d'un tiers et au batch de synchronisation. Elle nécessite une plateforme agréée : l'annuaire n'est pas disponible en SFTP.

### Règle d'e-reporting

Règle de routage d'e-reporting.

![Règle de routage d'e-reporting.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/regle-ereporting.png)

* **Chemin du service de flux** : chemin fourni par la plateforme.

La règle n'a pas de paramètre de génération : le format de l'e-reporting est fixé par l'administration.

## Mode SFTP

En mode SFTP, AOS ne communique pas directement avec la plateforme agréée. Il dépose les fichiers émis et lit les fichiers reçus dans des dossiers d'un serveur SFTP. Un intermédiaire assure l'échange entre ces dossiers et la plateforme.

Lorsque le mode de transport d'une règle est **SFTP**, le champ Plateforme Agréée disparaît et trois champs apparaissent :

* **Connecteur SFTP** : connecteur standard d'AOS, qui porte le serveur, les identifiants et les dossiers ;
* **Environnement** : bac à sable ou production. Il marque les documents produits comme documents de test ou documents réels ;
* **Dossier d'erreur SFTP** (règle de réception) : dossier dans lequel sont déplacés les fichiers qui n'ont pas pu être intégrés.

Le statut du service d'une règle SFTP est **Non applicable** : il n'y a pas de contrôle de connexion, et une règle SFTP n'empêche pas la plateforme d'être valide. Les fichiers intégrés avec succès sont supprimés du dossier source. À chaque passage, les batchs de réception intègrent tous les fichiers présents dans le dossier.

Les modes se combinent règle par règle : une société peut, par exemple, émettre par la plateforme agréée et recevoir par SFTP.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Service Plateforme agréée SFTP|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Émission des factures Oui Oui. L'acquittement reste en attente jusqu'à la réception d'un statut de cycle de vie.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Réception des factures et des statuts de cycle de vie Oui Oui|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Statuts de paiement Oui Oui|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | E-reporting Oui Oui|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Synchronisation des acquittements Oui Non|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Annuaire Oui Non|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Vérification de la connexion, facture d'origine Oui Non|  |  |  | | --- | --- | --- | | Marquer rejetée par la plateforme agréée Non Oui | | | | | | | | | | | | | | | | | | | | | | | | | | |

## Vérifier la connexion

Le panneau **Connexion** de la plateforme propose deux boutons :

* **Vérifier la connexion** : enregistre la fiche, puis teste chaque règle de la plateforme sur son propre chemin de service (chemin du service annuaire pour la règle Annuaire, chemin du service de flux pour les autres). Avec un jeton Bearer, AOS vérifie aussi que le jeton est accepté. Chaque règle reçoit un statut de service, la date du contrôle et, en cas d'échec, le message d'erreur. Les règles SFTP ne sont pas testées. La plateforme n'est **Connectée** que si toutes ses règles hors SFTP le sont ;
* **Rafraîchir le jeton** : redemande un jeton d'accès à la plateforme, par exemple après un changement d'identifiants. Ce bouton n'existe qu'avec l'authentification OAuth2.

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Statut Signification|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | Non vérifié Aucun contrôle n'a encore été fait, ou la plateforme n'a pas de règle.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Connecté Le service répond.|  |  |  |  | | --- | --- | --- | --- | | Erreur Le service ne répond pas ou refuse l'accès. Le message est visible sur la règle concernée.|  |  | | --- | --- | | Non applicable Règle en mode SFTP, ou plateforme dont toutes les règles sont en SFTP. Une telle plateforme est considérée comme valide. | | | | | | | | | |

Avec un jeton Bearer, le message de fin de vérification signale aussi un jeton qui expire bientôt ou qui a expiré.

tip

Validez d'abord l'ensemble des échanges en bac à sable, puis passez l'environnement en production et vérifiez à nouveau la connexion.
