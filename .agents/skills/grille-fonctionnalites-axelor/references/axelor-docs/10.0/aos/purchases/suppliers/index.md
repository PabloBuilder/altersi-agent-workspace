Source: https://docs.axelor.com/aos/en/aos/purchases/suppliers

Version: 10.0

Retrieved: 2026-12-08

# Supplier file

## General Information

The supplier file is quite similar to the Customers file except that you will find details in a tab related to suppliers.

Before creating a quotation request or placing a purchase order, you must have Partner (third party) of the Supplier type.

**Access**: Purchases → Suppliers → open or create a supplier file.

Some information from the file will be automatically retrieved for the purchase order: payment terms, currency, language, payment method, fiscal position, etc. This information can still be modified in the quotation.

**Sequence T0001**: you will see a number, for example T0001 which corresponds to the sequence of a Partner in the application. These sequences are configurable in the menu Application Config → General Data → Sequences.

**Balance**: next to the sequence, you will also find the Partner's balance detail (debit or credit). This information is displayed as soon as the Accounting app is installed. By clicking on the balance, a list view is displayed in a new tab, containing the detail of the accounting entries.

**Properties**: here, define properties for a certain partners (i.e, his types) by ticking a corresponding box. For example, the Partner Apollo is a customer and supplier. A third party can belong to multiple categories. On a supplier file, you will find that the **Supplier** box is checked.

**Partner Details**: here, you will find all information about the supplier's company.

**Contacts**: find here the contacts linked to the company.

Additionally, on the supplier file, you will find tabs that correspond to the business apps of the application (Billing / Payment, Accounting Information, Marketing Campaigns, etc.).

Access : Purchases → Suppliers → open or create a supplier file.

![Access : Purchases → Suppliers → open or create a supplier file.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/supplierEN/01SupplierFile.png)

## Supplier Tab

In the Supplier tab of the file, view the supplier's catalog. Enter the products of a catalog from this file or from the Purchases/Costs tab of a product file. You can also import data.

**Purchase order Information**: in this text field, enter information that will be automatically retrieved when creating a quotation.

In the Supplier tab of the file, view the supplier's catalog. Enter the products of a catalog from this file or from the Purchases/Costs tab of a product file. You can also import data.

![In the Supplier tab of the file, view the supplier's catalog. Enter the products of a catalog from this file or from the Purchases/Costs tab of a product file. You can also import data.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/supplierEN/02SupplierTab.png)

### Supplier Catalog

You will find a supplier catalog in the Supplier tab.

The supplier catalog is composed of products; the same product can be referenced by multiple suppliers.

tip

From the product file, you can enter the associated supplier.

You can fill in the following information:

1. Selected product from the product repository.
2. The currency and modification date.
3. The name and code of the product in the supplier catalog.
4. The minimum and maximum purchase quantity.
5. The unit price of the product in the supplier catalog.
6. You also have the option not to consider the supplier's purchase price, but the one configured on the product file. To do this, check the box **Take product purchase price**.
7. You can require the user to enter specific quantities by filling in the multiple quantities in the multiple quantities list. You can also use the multiple quantities configured in the product file. To do this, check the box **Take the product's multiple quantities**.
8. You will find a descriptive field for the product.

**Comment to display on purchase order**: the comments in this field will be retrieved on the purchase order and the associated prints (these comments can be modified on the order).

info

You can define a maximum quantity in supplier catalogs. The operation is the same as for minimum quantities.

Open the supplier tab and add a line in a Supplier Catalog table. A pop-up window will open.

![Open the supplier tab and add a line in a Supplier Catalog table. A pop-up window will open.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/supplierEN/03SupplierCatalog.png)

### Product Quality

**Partner product quality rating**: in the Supplier tab of the Partner, you can also view the supplier's quality level. These quality indicators are retrieved from the delivery notes in the "Conformity" field.

The quality indicators are updated automatically when a supplier arrival is realized, from the lines whose "Conformity" field is filled in. Lines without conformity are not taken into account.

**Rating per product**: for each product, the rating is the share of compliant received quantities, brought to a scale of 5 (compliant quantity × 5 / received quantity). For example, if 80 units out of 100 received are compliant, the product rating is 4.

**Supplier quality rating**: average of the product ratings, weighted by the received quantity of each product. It is displayed as stars, rounded to the nearest half star, next to the supplier arrival product quantity.

You can adjust the quality rating manually at the supplier file level by selecting the number of stars. It is computed again when the next arrival is realized.

In the Supplier tab of the Partner, you can also view the supplier's quality level. These quality indicators are retrieved from the delivery notes in the Conformity field.

![In the Supplier tab of the Partner, you can also view the supplier's quality level. These quality indicators are retrieved from the delivery notes in the Conformity field.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/supplierEN/04SupplierRating.png)

### Supplier score and disputes

When the **Manage supplier score** option is enabled in the Supplychain app, the **Supplier score** panel is displayed below the quality rating: overall score, indicators and history (see [Supplier score](https://docs.axelor.com/aos/en/aos/purchases/supplier-score)).

The **Supplier disputes** panel lists the disputes of the supplier and lets you create one with the **Create supplier dispute** button (see [Supplier disputes](https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes)).

### Purchase Price List

**Reminder**: just like in the Sales app, price lists allow the Purchases module to manage specific rates for certain suppliers.

A list can be common to several suppliers or exclusive to one supplier.

They are created from the Purchases app configurations (**access**: Purchases → Configuration → Supplier partner price lists / Price lists).

You can select a price list and then link this price list to a supplier which will be automatically filled in the "Partner" table from the supplier tab of a supplier file.

info

To be selectable on a quotation or supplier file, a price list must be associated with a price list for Partners.

The price list for Supplier is configurable from Purchases → Configuration → Supplier partner price lists.

First create a price list, then create a (Supplier) Partner price list.

### Purchase Orders

Here, you will find a panel that allows you to consult the entire history of quotations/purchase orders related to this supplier.

**Create supplier quotation**: with this button, you have a possibility to generate a pre-filled quotation.

## Suppliers map

**Access**: Purchases › Reportings › Map - Suppliers

This menu displays your suppliers on a map, based on their address.
