Source: https://docs.axelor.com/aos/en/enterprise/facturation_electronique/tiers-et-annuaire

Version: 10.0

Retrieved: 2026-12-08

# Tiers et annuaire

Pour qu'une facture arrive à destination, chaque tiers doit être identifié et adressable : AOS doit savoir à quelle adresse électronique envoyer ses factures, et reconnaître l'émetteur des factures reçues.

## Les données du tiers

Plusieurs données de la fiche tiers déterminent la portée des factures, c'est-à-dire leur circuit (e-invoicing ou e-reporting) :

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Donnée Rôle|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Type de tiers** Un particulier est toujours traité en B2C.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **N° SIRET** Donnée saisie. Pour une adresse en France, le SIREN et le numéro de TVA en découlent.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **N° TVA** Pour une société française, distingue le B2B (renseigné) du B2C (absent).|  |  |  |  | | --- | --- | --- | --- | | **Pays de l'adresse** Distingue le B2B en France du B2B international.|  |  | | --- | --- | | **Adresse électronique** Permet d'acheminer la facture vers la plateforme du client. | | | | | | | | | | | |

warning

Un client B2B en France sans SIRET ou sans numéro de TVA est traité en B2C : ses factures partent en e-reporting au lieu d'être transmises comme factures électroniques. Le calcul de la portée est détaillé dans [Émission des factures](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/emission-de-factures#donn%C3%A9es-%C3%A9lectroniques-calcul%C3%A9es-%C3%A0-la-ventilation).

## L'onglet Facturation électronique du tiers

Lorsque l'application est installée, la fiche du tiers comporte un onglet **Facturation électronique**, placé après l'onglet Livraison.

Onglet Facturation électronique de la fiche tiers.

![Onglet Facturation électronique de la fiche tiers.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/tiers-facturation-electronique.png)

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Élément Description|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Mode de génération en capture de données** Pour un fournisseur, mode de génération de la facture d'achat à partir d'une facture reçue. Voir [Réception des factures](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/reception-de-factures#mode-de-g%C3%A9n%C3%A9ration-par-fournisseur).| **Origine** **Manuel**, ou **E-Invoicing (créé automatiquement)** lorsque le tiers a été créé à la réception d'une facture. En lecture seule.| **Adresse électronique variable** Pour un client ou un prospect, indique que l'adresse électronique est choisie sur chaque commande. Voir [Client à adresse électronique variable](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/tiers-et-annuaire#client-%C3%A0-adresse-%C3%A9lectronique-variable).| **Adresses électroniques** Liste des adresses électroniques du tiers.|  |  | | --- | --- | | **Consulter l'annuaire** Recherche le tiers dans l'annuaire. | | | | | | | | | | | |

## Les adresses électroniques

Une adresse électronique se crée depuis l'onglet Facturation électronique du tiers, ou depuis le menu **Facturation électronique › Configuration › Adresses électroniques**, qui regroupe les adresses de tous les tiers.

Fiche d'une adresse électronique.

![Fiche d'une adresse électronique.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/adresse-electronique.png)

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Champ Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Valeur de l'identifiant** Identifiant d'adressage. Obligatoire et unique pour un même tiers.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Schéma** Code EAS indiquant le type d'identifiant (voir ci-dessous).|  |  |  |  | | --- | --- | --- | --- | | **Tiers** Tiers propriétaire. Verrouillé lorsque l'adresse est créée depuis la fiche du tiers.|  |  | | --- | --- | | **Adresse par défaut** Adresse reprise par défaut sur les factures. Un tiers ne peut avoir qu'une adresse par défaut. | | | | | | | | | |

Le panneau **Informations annuaire** est alimenté par la consultation de l'annuaire : existence dans l'annuaire, type de plateforme (plateforme agréée ou portail public de facturation), suffixe d'adressage, nom du code routage, statut de la ligne d'annuaire (Inconnu, Activé, À venir, Désactivé) et date de dernière validation. Le statut de la ligne d'annuaire est mis à jour à chaque consultation de l'annuaire et à chaque passage du batch de synchronisation, y compris pour une adresse qui existait déjà.

Les schémas les plus courants sont :

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Schéma Identifiant|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | `0225` Adresse de l'annuaire : SIREN, ou SIREN suivi d'un suffixe|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | `0002` SIREN|  |  |  |  | | --- | --- | --- | --- | | `0009` SIRET|  |  | | --- | --- | | `0088` GLN | | | | | | | | | |

Une adresse issue de l'annuaire a sa valeur d'identifiant et son schéma verrouillés.

tip

Dans la plupart des cas, une adresse par défaut basée sur le SIREN suffit. Pour isoler certains flux, préférez la référence acheteur ou un suffixe ajouté au SIREN, et évitez de multiplier les adresses.

### Les adresses sur la facture

À la création d'une facture, AOS reprend les adresses électroniques par défaut :

* sur une **facture de vente** ou un avoir client, l'adresse de l'émetteur est celle de la société (adresse par défaut de son tiers), celle du destinataire est celle du client ;
* sur une **facture d'achat** ou un avoir fournisseur, l'émetteur est le fournisseur et le destinataire la société.

Les adresses se modifient dans l'onglet Facturation électronique de la facture. La liste ne propose que les adresses du tiers ou de la société, selon le rôle.

## Client à adresse électronique variable

Certains clients reçoivent leurs factures sous plusieurs adresses électroniques, une par activité ou par service acheteur, et attendent que chaque facture arrive à la bonne adresse. Pour ces clients, aucune adresse ne doit être reprise par défaut : l'adresse est choisie sur chaque commande.

### Sur le tiers

La case **Adresse électronique variable** de l'onglet Facturation électronique s'affiche pour les clients et les prospects. Un tiers à adresse variable n'a pas d'adresse par défaut :

* la case ne peut pas être cochée tant qu'une adresse du tiers est marquée par défaut : retirez d'abord cette marque ;
* une fois la case cochée, aucune adresse ne peut être marquée par défaut, et la consultation de l'annuaire n'en désigne pas.

### Sur la commande

La commande client comporte un panneau **Facturation électronique** avec le champ **Adresse électronique du destinataire** :

* à la saisie du client, ou du tiers facturé lorsque les relations entre tiers sont utilisées, le champ reprend l'adresse par défaut de ce tiers. Pour un client à adresse variable, il reste vide ;
* pour un client à adresse variable, le champ est obligatoire et modifiable jusqu'à la confirmation de la commande. Pour les autres clients, il est en lecture seule ;
* la liste ne propose que les adresses du client qui figurent dans l'annuaire avec le statut **Activé** ;
* une commande créée depuis un devis reprend l'adresse du devis.

La confirmation de la commande est refusée si le client a une adresse variable et que l'adresse du destinataire est vide, si l'adresse appartient à un autre tiers, ou si elle n'est pas active dans l'annuaire.

### Jusqu'à la facture

La facture créée depuis la commande reprend son adresse électronique du destinataire. Pour un client à adresse variable :

* les commandes fusionnées doivent avoir la même adresse du destinataire ;
* les livraisons facturées ensemble doivent porter la même adresse du destinataire ;
* sur la facture, le champ **Adresse électronique du destinataire** est obligatoire tant que la facture n'est pas ventilée.

La ventilation et l'envoi d'une facture client sont refusés si le client a une adresse variable et que la facture n'a pas d'adresse du destinataire, ou si l'adresse du destinataire appartient à un autre tiers.

## Consulter l'annuaire

Le bouton **Consulter l'annuaire** de l'onglet Facturation électronique interroge l'annuaire pour le tiers affiché.

Trois conditions doivent être remplies :

* le tiers est enregistré ;
* son SIREN ou son SIRET est renseigné ;
* une plateforme agréée active dispose d'une règle de routage Annuaire.

La recherche se fait d'abord par SIREN, puis par SIRET si rien n'a été trouvé. Sans résultat, le message « Aucune entrée trouvée dans l'annuaire pour ce tiers » s'affiche.

Les résultats s'affichent dans la fenêtre **Résultats de la recherche annuaire**. Chaque ligne indique la valeur de l'identifiant, le type de plateforme, le statut de la ligne d'annuaire et si l'adresse est l'adresse par défaut. Toutes les lignes sont cochées par défaut.

Fenêtre Résultats de la recherche annuaire.

![Fenêtre Résultats de la recherche annuaire.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/annuaire-resultats.png)

1. Décochez les adresses à ne pas conserver.
2. Cliquez sur l'étoile (**Définir par défaut**) en bout de ligne pour désigner l'adresse par défaut. S'il n'y a qu'un résultat, il est marqué par défaut automatiquement.
3. Cliquez sur **Ajouter au tiers**.

Une adresse dont l'identifiant existe déjà sur le tiers est mise à jour, et non recréée. Aucune adresse n'est supprimée.

Pour traiter tous les tiers en une fois, utilisez le batch **Synchronisation avec l'annuaire**, décrit dans [Batchs et automatisation](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/batchs-et-automatisation#synchronisation-avec-lannuaire).

## Les fournisseurs créés automatiquement

Lorsqu'un fournisseur n'est pas reconnu à la réception d'une facture, AOS peut le créer automatiquement à partir des données reçues. Deux conditions sont nécessaires :

* l'option **Créer automatiquement l'objet lié si non trouvé** est activée sur le paramétrage Data Capture de factures. Elle est désactivée par défaut ;
* la règle de recherche de l'objet porte une **règle de création de l'objet lié**, qui décide de la création. Les schémas Factur-X, CII et UBL EXTENDED-CTC-FR livrés en comportent une pour le fournisseur, et les schémas CII et Factur-X Extended une pour le RIB. Un schéma personnalisé doit ajouter cette règle, sinon l'objet n'est pas créé et l'e-facture reçue passe en anomalie.

Le fournisseur n'est pas créé lorsque plusieurs tiers correspondent aux données reçues : l'utilisateur choisit alors le bon. L'option est figée sur l'e-facture reçue au moment de la réception : la modifier ensuite n'a pas d'effet sur les e-factures déjà reçues.

Un fournisseur créé de cette façon porte l'origine **E-Invoicing (créé automatiquement)**. Filtrez sur ce champ pour retrouver ces fournisseurs, les contrôler et les compléter.
