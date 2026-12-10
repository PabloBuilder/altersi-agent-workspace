Source: https://docs.axelor.com/aos/en/aos/stock/logistical-forms

Version: 10.0

Retrieved: 2026-12-08

# Logistical forms

Logistical forms are located in the app. Logistical forms are used to manage the logistics of customer deliveries and prepare the packing list.

## Stock configuration by company

**Access** : Application Config → Apps management → Stock, configure → click on the company file to access stock configurations by company.

1. On the Stock configuration by company page, find the logistical forms section.
2. **Realize stock moves upon parcel/pallet collection** : activate the "Realize stock moves upon parcel/pallet collection" checkbox. This feature is used to automatically transfer Customer deliveries to status "Realized" (i.e. carried out) when a logistical form changes to status "Collected". The status "Collected" describes the physical takeover of the delivery by the carrier.

1.1. Access : Application Config → Apps management → Stock, configure → click on the company file to access stock configurations by company. Activate the 'Realize stock moves upon parcel/pallet collection' checkbox. This feature is used to automatically transfer Customer deliveries to status 'Realized' (i.e. carried out) when a logistical form changes to status 'Collected'. The status 'Collected' describes the physical takeover of the delivery by the carrier.

![1.1. Access : Application Config → Apps management → Stock, configure → click on the company file to access stock configurations by company. Activate the 'Realize stock moves upon parcel/pallet collection' checkbox. This feature is used to automatically transfer Customer deliveries to status 'Realized' (i.e. carried out) when a logistical form changes to status 'Collected'. The status 'Collected' describes the physical takeover of the delivery by the carrier.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/file-logEN/01RealizeStockMoves.png)

### Functional example

**Access** : Sales → Sales orders

1. In the example, the order has the status "Confirmed". It is associated with the customer 123 Services.
2. The order is for laser printers with a stock location in the main warehouse.
3. Click on the "Generate customer deliveries" button.
4. The stock move window for a customer delivery will open. For the moment, the status of this customer delivery is "Planned".
5. The next step is to create a logistical form.

## Create a logistical form

info

A logistical form is created automatically when you save a customer delivery that has a partner and is not yet linked to a logistical form. It takes the company, the source stock location, the delivered customer, the carrier, the forwarder and the incoterm of the delivery, with today's date as collection date. You can also create a logistical form manually, as described below.

Usually, a logistical form has the following selectable fields when it is created:

* Company ;
* Collection date ;
* Customer delivery ;
* Stock location.

The logistical form has two tabs: the General tab and the Lines tab.

1. Open the logistical form (Stock management → Deliveries → Logistical forms → **+** ).
2. Fill in the necessary information. For example, associate the customer who is being delivered with a sales order.
3. Select the stock location. In the example, it's the main warehouse.

### General tab

In the General tab, fill in all the information concerning the transport.

1. **Carrier**: in the General tab, select a carrier (for example, UPS).
2. **Account**: select the account with the carrier (in this case, the company account).
3. **Customer Account Number**: enter the customer account number with the carrier.
4. **Forwarder**: select the forwarder if applicable.
5. **Incoterm**: select an incoterm. In the example, it is "Loaded on board".
6. **Tracking**: add a tracking number for your shipment.
7. **Internal delivery comment**: add an internal comment in this space.
8. **External delivery comment**: add a comment, visible on the logistical form.

info

The physical characteristics of the shipment (net, gross weight & volume) are calculated from the "Lines" tab.

1.1. Access : Stock management → Deliveries → Logistical forms. Open the General tab. In the General tab, fill in all the information concerning the transport.

![1.1. Access : Stock management → Deliveries → Logistical forms. Open the General tab. In the General tab, fill in all the information concerning the transport.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/file-logEN/02GeneralTab.png)

### Lines tab

The Lines tab is used to specify the products to deliver, as well as the packaging methods (parcel, pallet, detail). From the "Stock movement" field, you can import the product lines present in a Customer delivery (delivery note) in Planned status. You can import them by pressing the "Add" button after selecting the required customer delivery. You can import several planned deliveries for the same customer.

In terms of packing lines, pressing the "+ New" button allows you to create a new packing method (parcel, pallet, detail). On each packaging line, you can change the type of packaging and enter the gross weight (including the weight of the package) and its dimensions.

Here's a detailed example:

The logistical form has three statuses: Provision → Carrier validated → Collected.

1. In the Stock move field, select a customer delivery item.
2. Then click on the "Add" button.
3. In the "Packing lines" table, the detail lines associated with the customer delivery will be loaded automatically.
4. **Packing line** : click on the packing line to open the "Packing line" window.
5. **Type** : in this window, select the type of packaging. For example, select from Parcel / Pallet / Detail.
6. Still in the "Packing line" window, enter the gross weight.
7. **Refresh the product net mass** : when you return to the logistical form, you will find the "Refresh the product net mass" button at the top of the page. This button allows you to recalculate the net weights on the logistical form.
8. **Carrier validated** : once the form has been filled in correctly, click on the "Carrier validated" button. The status on the file will change to "Carrier validated".
9. Once the carrier has been validated, the information on the logistical form is updated. The total gross weight is now displayed, as well as the total net weight in the General tab.
10. You can then print the information. The "Print packing list" button at the top allows you to create a packing list in PDF format.

* **Back to provision**: by clicking on this button, the user can return to the previous status.
* **Collected**: this button is used to confirm that the status has been changed to "Collected", i.e. that the parcel has been loaded onto the lorry.

11. Once you have changed the status of the logistical form to "Collected", go back to the Customer Delivery file. Remember to refresh the page.

### Update status

1. The status on the Customer Delivery file has changed to "Realized" (completed).
2. The status on the Customer Order form has also changed: the status has changed to "Order completed" because the delivery has been made.

### Workflow

* On the logistical form in "Provision" status, the user can press the "Carrier validated" button, after completing all the necessary information. The status changes to "Carrier validated".
* Once the status "Carrier validated" has been reached, the user can return to the previous status by clicking on the "Back to provision" button. The user has the option of changing to "Collected" status via the "Collected" button.
* The status "Collected", if the "Realize stock moves upon parcel/pallet collection" feature is activated (Application config → Apps management → Stock, configure → click on the company file → in the company's stock configuration, activate the option). The "Collected" status means that the parcel has been collected by the carrier. The delivery note will then automatically change to "Completed" status, and the order status will change to "Completed" status.

## Logistical forms : packaging

**Access**: Stock management → Deliveries → Logistical forms

The logistical form is used to describe to the carrier the contents that will go into the truck (pallets/weight/number of pallets/height, etc.).

The Lines tab of the logistical form contains the Packagings and Stock move lines to package tables.

1. **Deliver to customer**: select the delivery customer.
2. **General**: enter the information in the General tab (carrier/freight forwarder/selection of carrier account, etc.).
3. **Lines**: open the Lines tab.
4. **Stock movement**: select the stock movement.
5. **Packagings**: a packing line will appear. For example, this line concerns 200 hard drives.
6. **Packaging**: added lines will allow order pickers to describe the packaging that is used. Click on **+** to add packaging. Select, for example, a pallet.

* **Add child packaging**: click on the round icon (on the right) to add new packaging or click directly under the packaging line (on the left, at the beginning of the line).

7. **Add packaging lines from selected stock movement lines**: click on the cog icon to open the “Add packaging lines from selected stock movement lines” window. From this window, you can select the stock movement lines in the corresponding table.
8. **Add packaging lines**: once you have selected the products you want to put in the package, click on the “Add packing lines” button.
9. **Packaging**: the packaging will be visible in the “Packaging” table (Lines tab) on the logistics sheet. If you click on a line, a sub-table “Packing lines” will open. The packing line contains information about the contents of the package, for example, 100 hard drives.
10. **Change allocated quantity**: in the packing lines, it is possible to modify the quantity. Click on a line in a “Stock move lines to package” table. For example, instead of 100 hard drives, you want to put only 50 hard drives in the box. As a result, the “Stock move lines to package” table will be updated. To reflect the fact that the order is incomplete, the line in the “Stock move lines to package” table changes color (**orange**).
11. **Remaining quantity to be packed**: The remaining quantity to be packed will be visible in the “Remaining quantity to be packed” column in the “Stock movement lines to be packed” table.
12. When you add another package (Package table) with the remaining products, the line in the “Stock move lines to package” table will be updated. Once the order is complete, the line changes color (**green**) to reflect this fact.

info

The modified packaging quantity can be seen in the General tab of the logistics sheet, in the “Gross weight” and “Net weight” fields.

The Stock Movement sheet (Carrier tab) also takes into account changed packaging quantities (number of packages, pallets, and gross weight). If the changes have been made but you cannot see them, remember to refresh the page.

13. **Print packing list**: on the logistics sheet, click on the ‘Print packing list’ button. The printout shows the package, the pallet, the weights, and the quantity.

info

**Set default packaging for each product**: open the Product sheet (Sales → Products & Services → Packing tab).

In the **Product packaging** section, configure the default packaging for this product.

In order to configure the default packaging for a product, remember to configure the packaging beforehand. **Access**: Stock management → Deliveries → Packagings. It is always possible to create new packaging according to user needs.

**This product is packaging**: check the “This product is a packaging” option when it is packaging.

1.1. Access : Stock management → Deliveries → Logistical forms. The logistical form is used to describe to the carrier the contents that will go into the truck (pallets/weight/number of pallets/height, etc.). The Lines tab of the logistical form contains the Packagings and Stock move lines to package tables.

![1.1. Access : Stock management → Deliveries → Logistical forms. The logistical form is used to describe to the carrier the contents that will go into the truck (pallets/weight/number of pallets/height, etc.). The Lines tab of the logistical form contains the Packagings and Stock move lines to package tables.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/file-logEN/03Lines.png)

## Multi-client logistical form

The “Multi-client logistical form” option is available in the stock configuration of the company.

**Access**: Application config → Apps management → Stock → click on the company file → in the “Stock move information” section, activate the “Multi-client logistical form” option.

1. **Multi-client logistical form**: once this option is activated, the customer field will disappear from the logistical file.
2. **Lines**: on the logistical file, open the Lines tab (**Access**: Stock management → Deliveries → Logistical forms).
3. **Stock move**: you can select several deliveries from different customers in the Stock move field.
4. **Print packing list**: when printing, multiple customers will be visible on the packing list.
