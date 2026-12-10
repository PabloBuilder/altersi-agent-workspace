Source: https://docs.axelor.com/aos/en/enterprise/facturation_electronique/reception-de-factures

Version: 10.0

Retrieved: 2026-12-08

# Réception des factures

Cette page suit une facture fournisseur depuis sa récupération sur la plateforme agréée jusqu'à la facture d'achat créée dans AOS.

## Du batch à l'e-facture reçue

1. **Récupération** : le batch **Réception des factures (fournisseurs)** interroge la plateforme et récupère les factures déposées pour la société depuis son dernier passage. En SFTP, il lit le dossier du connecteur. Si la règle de réception porte une liste d'[adresses acheteur autorisées](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/plateforme-agreee-et-routage#r%C3%A8gle-de-r%C3%A9ception), les factures adressées à une autre adresse sont conservées comme flux **Filtré**, sans aller plus loin.
2. **Choix du paramétrage** : la facture est lue avec le paramétrage Data Capture de la règle de réception ou, si la [correspondance par format](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/installation-et-configuration#correspondance-par-format) est activée, avec celui qui correspond au format reçu.
3. **Lecture et contrôles** : la facture devient une **e-facture reçue** (un modèle de capture Data Capture). Ses données sont extraites, mises en correspondance avec le référentiel de l'entreprise, puis contrôlées.
4. **Copie lisible** : le PDF lisible fourni par la plateforme est rattaché à l'e-facture reçue.
5. **Mise à disposition** : l'e-facture reçue apparaît dans le menu **E-documents reçus**.

L'e-facture reçue arrive déjà traitée : elle est au statut **Validé** si tout est conforme, ou **Anomalie** sinon. Il n'y a pas d'étape de validation à lancer.

Un flux déjà reçu est ignoré : le batch le compte comme doublon et ne crée pas de deuxième e-facture.

Chaque flux reçu garde la règle de routage avec laquelle il a été récupéré, ainsi que le fichier reçu, même si la lecture échoue. Le batch s'arrête en anomalie s'il ne peut pas déterminer la règle de réception à utiliser.

Le détail de la lecture (schémas, règles d'extraction et de correspondance, règles de contrôle) relève du paramétrage Data Capture, décrit dans la [documentation Data Capture](https://docs.axelor.com/aos/en/enterprise/data-capture/data-capture_intro).

### Traiter un flux reçu sans e-facture

Un flux de facture reçu peut rester sans e-facture : flux **Filtré** par la liste des adresses acheteur, échec de la lecture, incident pendant la réception. L'action **Générer le modèle Data Capture** le traite de nouveau sans le supprimer. Elle est disponible :

* dans le panneau **Actions** de la fiche du flux, pour un flux entrant sans e-facture ;
* dans la barre d'outils des listes **Tous les flux de factures** et **Flux entrants**, pour les flux sélectionnés.

AOS lit le fichier conservé sur le flux. Si le flux n'a pas de fichier, le document est téléchargé depuis la plateforme agréée. Si l'un des flux sélectionnés n'est pas éligible, aucun flux n'est traité et le message liste les flux en cause. À la fin, un message indique le nombre de flux traités et le nombre de flux en erreur.

## Génération automatique ou manuelle

La facture fournisseur n'est générée automatiquement par le batch que si deux conditions sont réunies :

* le paramétrage Data Capture a l'option de génération automatique ;
* l'option **Activer la génération de factures depuis les e-factures reçues** de l'application Facturation électronique est activée.

Sinon, un utilisateur génère la facture depuis l'écran **Facture reçue**.

Les paramétrages Factur-X et CII livrés sont en génération manuelle : par défaut, un utilisateur contrôle chaque facture reçue avant de la générer. En génération manuelle, la facture fournisseur est créée au statut Brouillon.

Lorsque l'option de l'application est désactivée, AOS sert seulement de boîte de réception : les e-factures reçues se consultent et se marquent comme traitées, mais aucune facture fournisseur n'est créée.

## Consulter les factures reçues

Le menu **Facturation électronique › E-documents reçus** propose quatre listes :

* **Toutes les e-factures reçues** ;
* **E-factures reçues** (factures seules) ;
* **E-avoirs reçus** ;
* **E-acomptes reçus**.

Les quatre listes ouvrent le même écran de consultation, **Facture reçue**.

Liste Toutes les e-factures reçues.

![Liste Toutes les e-factures reçues.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/e-factures-recues-liste.png)

Chaque ligne donne le numéro de la facture, son type, le fournisseur et son SIREN, l'acheteur, les dates d'émission et de réception, le montant TTC, le statut, la case **Traité**, le nombre de contrôles bloquants en échec et l'identifiant du flux sur la plateforme.

Le statut **Fermé** indique que la facture fournisseur a déjà été générée. Les lignes en rouge signalent au moins un contrôle bloquant en échec : ce sont elles à traiter en priorité.

Les boutons **Marquer comme traité** et **Marquer comme non traité** s'appliquent aux lignes sélectionnées. Les filtres **Traité** et **Non traité** permettent de retrouver le travail restant. La case **Traité** est informative : elle ne déclenche aucun traitement.

## L'écran Facture reçue

L'ouverture d'une ligne affiche l'écran **Facture reçue**. Il présente, en lecture seule, toutes les données envoyées par le fournisseur, avec les lignes dans le même ordre quel que soit le format.

Écran Facture reçue : onglet Facture.

![Écran Facture reçue : onglet Facture.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/facture-recue.png)

La barre d'outils propose :

* **Voir le modèle** : ouvre le formulaire technique du modèle de capture, sur lequel se font les corrections ;
* **Consulter la facture d'origine** : affiche le document tel qu'il a été reçu de la plateforme ;
* **Marquer comme traité** ou **Marquer comme non traité**.

### Onglet Facture

L'en-tête donne le fournisseur, le statut, la mention « Traité » le cas échéant et le montant TTC. Lorsqu'un contrôle bloquant est en échec ou que la lecture a rencontré une erreur, un avertissement renvoie à l'onglet Contrôles.

L'onglet présente ensuite :

* le panneau **Traitement de la facture** : facture existante à mettre à jour, bouton **Générer**, puis **Voir la facture** une fois la facture fournisseur créée ;
* le panneau **Actions cycle de vie facturation électronique**, avec les boutons **Approuver** et **Refuser** lorsque l'option est activée (voir [Cycle de vie](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/cycle-de-vie#approuver-ou-refuser-depuis-la-facture-re%C3%A7ue)) ;
* les panneaux **Fournisseur**, **Acheteur**, **Règlement** (échéance, mode de paiement, devise, cadre de facturation, conditions et référence de paiement, bénéficiaire, facture antérieure, tiers payeur), **Références** et **Livraison** ;
* les **Lignes de facture** ;
* les totaux, avec la **Ventilation de la TVA**. Lorsque le fournisseur les indique, les totaux montrent aussi le montant payé et le reste à payer, ainsi que le **Montant déclaré payé** s'il n'est pas nul ;
* les **Notes et mentions**, les **Pièces jointes** et la **Source**, qui donne le fichier reçu et le flux.

Les panneaux sans contenu, comme Livraison ou Pièces jointes, sont masqués.

### Produit des lignes

Tant que l'e-facture reçue est au statut Nouveau ou Anomalie, le produit de chaque ligne peut être choisi, changé ou retiré, avec l'icône **Modifier le produit** de la colonne Produit. La fenêtre **Produit de la ligne** permet de choisir le produit ; la confirmer avec un produit vide retire le produit.

Le produit choisi est conservé lorsque les contrôles sont relancés, tant que le nombre de lignes ne change pas. À la génération de la facture fournisseur, la ligne prend ce produit et son compte comptable. Une ligne dont le produit a été retiré à la main reste sans produit : elle prend le compte de charge par défaut du fournisseur. Ce comportement est celui des paramétrages Factur-X Extended, CII et UBL EXTENDED-CTC-FR livrés.

### Onglet Contrôles

Onglet Contrôles d'une facture reçue en anomalie.

![Onglet Contrôles d'une facture reçue en anomalie.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/facture-recue-controles.png)

L'onglet résume ce qui bloque la facture. Il donne un verdict : « Facture conforme », « Facture non conforme » avec le nombre de contrôles bloquants en échec, ou « Anomalie de capture » avec le nombre d'erreurs de lecture à corriger. Il liste ensuite les **Contrôles de conformité**, avec pour chacun s'il est valide et s'il est bloquant, puis les **Erreurs** et les **Avertissements** de la lecture. Chaque message apparaît dans le panneau qui correspond à sa gravité.

Le bouton **Vérifier à nouveau**, disponible lorsque l'e-facture est au statut Nouveau ou Anomalie, relance les contrôles après une correction, par exemple après avoir complété la fiche d'un fournisseur.

Les règles de contrôle du paramétrage Data Capture s'appliquent à toutes les e-factures reçues, y compris celles reçues automatiquement par le batch. Les paramétrages livrés comportent les contrôles suivants, tous bloquants :

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Paramétrage livré Contrôles|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Factur-X Extended, CII Cohérence des montants (« Consistency check of amounts ») : le montant hors taxes augmenté de la TVA est égal au montant TTC. Taxe trouvée pour chaque ligne (« Invoice line tax found »). Unité trouvée pour chaque ligne qui porte un code d'unité (« Invoice line unit found »).|  |  |  |  | | --- | --- | --- | --- | | Autres profils Factur-X Cohérence des montants. Cohérence des dates, sauf pour le profil Minimum.|  |  | | --- | --- | | UBL EXTENDED-CTC-FR Cohérence des montants. Cohérence des dates. | | | | | | | |

Les lignes de regroupement et d'information de la facture reçue ne sont pas contrôlées : elles deviennent des lignes de titre, avec leur seul libellé.

### Onglet Avancé

Onglet Avancé d'une facture reçue.

![Onglet Avancé d'une facture reçue.](https://docs.axelor.com/aos/en/img/fr/version-9.1/facturation_electronique/facture-recue-avance.png)

L'onglet rassemble les éléments techniques : configuration du modèle, données brutes (données mappées et données extraites), fichier XML reçu, document source (copie lisible) et flux de cycle de vie. C'est l'onglet à ouvrir pour comprendre pourquoi une donnée n'a pas été reprise.

## Corriger une e-facture reçue

Les données d'une e-facture reçue se corrigent sur le modèle de capture, ouvert par **Voir le modèle**. Une correction est possible tant que la facture fournisseur n'a pas été générée et qu'aucune approbation ni aucun refus n'a été émis.

Corriger une e-facture reçue au statut Validé la renvoie au statut **Nouveau** : cliquez ensuite sur **Vérifier à nouveau** pour la contrôler et la valider de nouveau. Après une correction, la vérification ne relit plus le fichier reçu et conserve donc les corrections. Pour repartir des données du fichier, le bouton de mise en correspondance du modèle demande confirmation avant de remplacer les corrections.

Une e-facture reçue peut être enregistrée même si des champs obligatoires sont encore vides. Ces champs sont contrôlés à la validation et à la génération de la facture. Une facture reçue peut ainsi être refusée sans que son fournisseur soit identifié.

## Générer la facture fournisseur

1. **Contrôler** : l'e-facture reçue doit être au statut **Validé**, sans contrôle bloquant en échec.
2. **Générer** : dans le panneau **Traitement de la facture**, cliquez sur **Générer**.
3. **Confirmer** : AOS annonce ce qu'il va faire et demande confirmation.
4. **Vérifier** : l'e-facture passe au statut **Fermé**, et le bouton **Voir la facture** ouvre la facture fournisseur créée.

La facture créée est au statut Brouillon. Le comptable la vérifie, puis la valide et la ventile comme d'habitude. Lorsque la société gère le bon à payer, la facture attend son approbation de bon à payer, avec son valideur. Depuis la facture fournisseur, le bouton **Ouvrir E-facture** de l'onglet Facturation électronique ramène à l'e-facture reçue.

Les lignes de la facture créée suivent l'ordre du fichier reçu. Les documents joints au fichier reçu, par exemple les pièces jointes intégrées à un PDF Factur-X, sont repris dans les pièces jointes de l'e-facture reçue, puis dans celles de la facture fournisseur.

Lorsque la facture reçue déclare un montant déjà payé, ce montant est repris à titre d'information dans le **Montant déclaré payé** du panneau Facturation électronique de la facture fournisseur. Aucun paiement n'est créé : le reste à payer est calculé par AOS à partir des paiements enregistrés.

### Mettre à jour une facture existante

Une e-facture reçue peut mettre à jour une facture fournisseur existante plutôt que d'en créer une nouvelle, par exemple lorsque la facture a déjà été saisie à partir d'un PDF. Le comportement dépend du **Mode d'opération** du paramétrage Data Capture :

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mode d'opération Comportement|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Création** Une nouvelle facture est toujours créée.|  |  |  |  | | --- | --- | --- | --- | | **Mise à jour** AOS recherche la facture existante. Si aucune ne correspond, rien n'est créé et l'e-facture passe en anomalie.|  |  | | --- | --- | | **Création ou mise à jour** AOS recherche la facture existante si le schéma porte une règle d'identification, et crée une facture si aucune ne correspond. | | | | | | | |

Les paramétrages CII et Factur-X Extended livrés sont en mode Création ou mise à jour : la facture existante est celle qui a le même numéro de facture fournisseur et le même SIREN de fournisseur. Les autres paramétrages livrés sont en mode Création.

La mise à jour, automatique à la réception ou lancée depuis l'e-facture reçue, ne modifie que les champs que le schéma du paramétrage autorise à la mise à jour, c'est-à-dire ceux dont la case **Peut être mis à jour** est cochée. Le paramétrage livré définit ces champs pour chaque format. La mise à jour s'applique ainsi :

* une facture **brouillon** peut toujours être mise à jour ;
* une facture **validée ou ventilée** peut être mise à jour si le paramétrage a été réimporté depuis la version 10.0.0 ;
* une facture à un autre statut n'est pas modifiée, et l'e-facture passe en anomalie avec un message explicite.

La mise à jour ne modifie que la facture : les fiches liées existantes (fournisseur, adresse, RIB) restent inchangées. L'e-facture reçue et le flux sont rattachés à la facture mise à jour.

Si l'option **Activer l'écran de comparaison** du paramétrage est activée, la mise à jour attend la confirmation de l'utilisateur depuis l'e-facture reçue.

Pour désigner la facture à la main, utilisez le champ **Sélection facture existante** du panneau Traitement de la facture. Il est masqué en mode Création et obligatoire en mode Mise à jour. Seules sont proposées les factures et avoirs fournisseurs :

* au statut Validé ou Ventilé ;
* du même fournisseur et de la même société ;
* qui ne sont pas déjà liés à une autre e-facture reçue.

Choisir une facture sur une e-facture reçue validée la renvoie au statut Nouveau : cliquez sur **Vérifier à nouveau** avant de générer.

Lorsque le schéma le prévoit, la colonne **Ligne de facture liée** des lignes reçues permet de choisir, pour chaque ligne reçue, la ligne de la facture existante qu'elle met à jour. Choisissez d'abord la facture à mettre à jour. La ligne liée n'est plus modifiable une fois la facture générée ou un statut de cycle de vie envoyé.

### Mode de génération par fournisseur

Le champ **Mode de génération en capture de données** de l'onglet Facturation électronique du fournisseur remplace, pour ce fournisseur, le mode défini dans le paramétrage Data Capture. Trois modes sont possibles : à partir des données capturées, à partir des commandes ou à partir des arrivées fournisseurs.

* **À partir des commandes** : la commande indiquée dans la facture sert de base. AOS génère la facture depuis la commande, puis réapplique les données du fichier autorisées à écraser les valeurs.
* **À partir des arrivées fournisseurs** : AOS facture les réceptions référencées dans la facture reçue (bon de réception ou avis d'expédition, en en-tête ou par ligne), et non la commande. Plusieurs réceptions, ou une réception sans commande, peuvent ainsi être facturées ensemble. L'e-facture passe en anomalie si les commandes de ces réceptions ont des conditions ou des modes de paiement différents.

Ce réglage s'applique aux factures Factur-X et CII reçues par la plateforme agréée. Les factures UBL et les factures reçues par SFTP sont toujours générées à partir des données capturées. Si le paramétrage n'est pas en mode Création, un fournisseur qui impose la génération à partir des commandes ou des arrivées met l'e-facture en anomalie ; le flux reçu est conservé.

## Rattacher une facture saisie à une e-facture reçue

Une facture fournisseur saisie à la main, sans flux, peut être rattachée après coup à l'e-facture reçue correspondante, par exemple pour pouvoir émettre ensuite ses statuts de cycle de vie.

Le bouton **Relier un flux de réception** se trouve dans le panneau **Actions facture électronique** d'une facture ou d'un avoir fournisseur enregistré qui n'a ni flux ni e-facture. Il ouvre un assistant en deux étapes :

1. **Recherche et sélection** : recherchez par flux ou par e-facture. Seuls sont proposés les flux de facture entrants, avec une e-facture, non rattachés à une autre facture, reçus pour la société de la facture et qui ne sont pas irrecevables. Cliquez sur **Suivant**.
2. **Comparaison et confirmation** : un tableau compare l'e-facture et la facture AOS : numéro de facture fournisseur, total TTC, date d'émission, fournisseur et, lorsqu'ils sont connus, type de facture, acheteur et adresses électroniques. Les écarts sont signalés, mais n'empêchent pas le rattachement. Cliquez sur **Confirmer le lien**.

Le flux est rattaché à la facture, avec le fichier reçu et la facture d'origine. Une e-facture reçue au statut Validé passe au statut Fermé.

Le bouton **Dissocier le flux** annule un rattachement manuel, tant qu'aucun statut de cycle de vie envoyé depuis la facture n'a atteint la plateforme agréée. Les fichiers sont retirés de la facture et l'e-facture reçue revient au statut Validé.

## Identification du fournisseur et de la société

AOS recherche le fournisseur, uniquement parmi les tiers fournisseurs :

1. par l'adresse électronique du vendeur ;
2. puis par son SIREN ;
3. puis par son SIRET ;
4. puis par son nom.

Chaque critère affine la recherche tant qu'elle ne désigne pas un seul tiers. La société destinataire est recherchée de la même façon, à partir des données de l'acheteur. Le paramétrage UBL PEPPOL BIS recherche le fournisseur par son nom uniquement.

Si plusieurs fournisseurs correspondent, aucun n'est retenu ni créé : un message indique le nombre de tiers trouvés, et l'utilisateur choisit le bon fournisseur sur le modèle de capture. Si aucun fournisseur n'est trouvé, le champ reste vide et l'e-facture passe en anomalie, sauf si la création automatique des fournisseurs est activée. Voir [Tiers et annuaire](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/tiers-et-annuaire#les-fournisseurs-cr%C3%A9%C3%A9s-automatiquement).

info

Après une montée de version, réimportez les paramétrages Factur-X, CII et UBL pour bénéficier de cette recherche. Voir [Montée de version](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/installation-et-configuration#mont%C3%A9e-de-version).

## Approuver ou refuser avant de générer

Lorsque l'option **Activer l'approbation et le refus depuis le modèle de capture des données** est activée, l'écran Facture reçue propose les boutons **Approuver** et **Refuser**, avant même la génération de la facture fournisseur. Voir [Cycle de vie](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/cycle-de-vie#approuver-ou-refuser-depuis-la-facture-re%C3%A7ue).

## Traiter les anomalies courantes

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Symptôme Cause probable Action|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Fournisseur vide, e-facture en anomalie Adresse électronique, SIREN, SIRET et nom introuvables. Complétez la fiche du fournisseur, puis cliquez sur **Vérifier à nouveau**.| Plusieurs enregistrements correspondent au fournisseur Plusieurs tiers ont la même adresse électronique, le même SIREN ou le même SIRET. Choisissez le fournisseur sur le modèle de capture, puis cliquez sur **Vérifier à nouveau**.| Contrôle « taxe trouvée » en échec Aucune taxe ne porte la catégorie et le taux reçus. Renseignez le code sur la taxe. Voir [Code taxe FE](https://docs.axelor.com/aos/en/enterprise/facturation_electronique/installation-et-configuration#code-taxe-fe).| Contrôle « unité trouvée » en échec Le code d'unité reçu est absent de la table de correspondance des unités. Complétez la table dans Data Capture.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Mode de paiement vide Le code reçu est absent de la table de correspondance. Complétez la table dans Data Capture.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Contrôle des montants en échec Les totaux de la facture sont incohérents. Vérifiez le fichier reçu et, si l'erreur vient de lui, contactez le fournisseur.|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Bouton **Générer** grisé Un contrôle bloquant est en échec. Lisez l'onglet Contrôles.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Aucune facture reçue Pas de paramétrage Data Capture sur la règle de réception, ou format absent de la table de correspondance par format. Complétez la règle ou la table de correspondance.|  |  |  | | --- | --- | --- | | Flux reçu au statut de filtre **Filtré** L'adresse de l'acheteur n'est pas dans la liste des adresses autorisées de la règle de réception. Complétez la liste si besoin, puis utilisez **Générer le modèle Data Capture** sur le flux. | | | | | | | | | | | | | | | | | | | | | | | | | | | | | |

Le principe est toujours le même : corriger la donnée de référence, puis vérifier à nouveau.
