Source: https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders

Version: 10.0

Retrieved: 2026-12-08

# Calls for tenders

### Create a call for tenders

The **Purchases → Call for tenders** menu is displayed when the **Manage call for tender** option is enabled in the Purchases app configuration (**Application config → Apps management → Purchases**).

**Access**: Purchases → Call for tenders

“Call for tenders” is a process that allows you to manage calls for tenders. For example, you need 20 hard drives by July 1.

1. Fill in the necessary information: name, company, description and **Call for tender mail template**. The mail template is used to prepare the emails sent to suppliers; it is required to generate them. Tick **Attach file email** if you want to attach to each email an Excel file listing the requested products.
2. **Product needs**: add products. Enter the quantity, the unit and the date. For each need, you can also enter:

* **Delivery time(days)**: the delivery time expected from the supplier;
* **Description**: a formatted description of the need (rich text), included in the Excel file sent to suppliers;
* **Call tender attribute configuration**: the configuration that adds custom attributes to the need (see [Configure call tender attributes](https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders#configure-call-tender-attributes)). It is taken from the product when the product has one. The values are entered in the **Custom attributes** panel.

3. **Suppliers**: add suppliers. When you add a supplier, you can have a contact list so you know who to send an email to. If necessary, add a contact.
4. **Generate call for tenders**: click on this button to generate calls for tenders. An offer is created for each product and each supplier, in Draft status. It takes the quantity, unit, date, delivery time and custom attributes of the need.
5. **Generate emails**: click on this button to prepare one email per supplier from the mail template. The email groups the supplier's offers and is addressed to the supplier's contacts. If the **Attach file email** option is ticked, an Excel file is attached to the email. This file lists each requested product (code, name, description, quantity, unit, date and delivery time) with the columns the supplier fills in: unit price, custom attributes and comment. The generated emails are displayed in the **Mails** table of the call for tenders: you can check them before sending them.
6. **Send emails**: click on this button to send the generated emails. The related offers change to Sent status.

info

**Generate emails** only takes into account the offers that do not have an email yet. If you add a supplier or a need after a first generation, generate the new offers and click **Generate emails** again: only the new emails are prepared.

Create a call for tenders. Access : Purchases → Call for tenders.

![Create a call for tenders. Access : Purchases → Call for tenders.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/01CallforTenders.png)

## Import supplier replies

When a supplier sends back the completed Excel file, import the reply from the call for tenders form.

1. Click on the **Import offer** button.
2. In the window that opens, select the **Supplier** among the suppliers of the call for tenders, upload the Excel file, then click on **Import**.

Each line of the file is matched with the corresponding need using the product code. The supplier's offer for this product is completed with the proposed quantity, unit, date, delivery time and unit price, as well as the comment and the custom attributes. It changes to Replied status.

3. **Import history**: each import is recorded in this table of the call for tenders, with the file, the date and a log. The log shows the number of imported lines and details any errors (product not found, invalid quantity, date or price, etc.). When some lines are in error, the file kept in the history flags these lines.

Import offer window: supplier, file and Import button.

![Import offer window: supplier, file and Import button.](https://docs.axelor.com/aos/en/img/en/version-9.1/purchases/calltender-import-offer.png)

## Compare offers

Two buttons, at the top of the call for tenders form, open a comparison table of the offers:

* **Show product attributes**: opens the **Product attributes by supplier** table. For each product, it lists the suppliers with the proposed unit price, unit, quantity and delivery time, as well as the attributes chosen in the report configuration.
* **Suppliers' respond by product**: opens the table of the same name. For each product, it compares what was requested (price, unit, quantity, delivery time) with what each supplier offers, with the additional columns chosen in the report configuration.

The additional columns of these tables depend on a report configuration (see [Configure tender reports](https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders#configure-tender-reports)). You can choose it on the call for tenders, in the **Product attributes by supplier report config** and **Suppliers' respond by product report config** fields. Otherwise, the configuration marked as default for the corresponding report type is used. If no configuration is found, a message tells you so.

Suppliers' responses by product: requested and proposed prices and quantities for each supplier.

![Suppliers' responses by product: requested and proposed prices and quantities for each supplier.](https://docs.axelor.com/aos/en/img/en/version-9.1/purchases/calltender-comparison.png)

## Generate a purchase order from a call for tenders

You can generate a purchase order from a call for tenders.

**Access**: Application config → Apps management → Purchases → enable the “Manage call for tender” option

Enabling this option will bring up the “Call for tenders” menu in the Purchases module.

When you need a product and there are several suppliers, you can issue a call for tenders to suppliers in order to compare and choose the most suitable price and delivery times.

Access: Application config → Apps management → Purchases → enable the “Manage call for tender” option.

![Access: Application config → Apps management → Purchases → enable the “Manage call for tender” option.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/02ManageCallForTender.png)

Next, open Call for tenders menu. **Access**: Purchases → Call for tenders

1. **Product needs**: select a product in the “Product needs” table (i.e select a product that you require).

* **CBN**: when you configure a product, you can select its type, MRP or Manual.

info

You can also generate a call for tenders from the MRP file. Select the product from the list, then click on the **Tools** button and select the “Generate call for tenders” action from the drop-down list.

2. **Supplier**: select the supplier. You can select several suppliers at a time.
3. **Generate call for tenders**: click on the “Generate call for tenders” button.
4. **Offers**: the Offers table will then be filled in. A quotation is generated for each supplier.

info

The requests are then sent to suppliers in two steps, with the **Generate emails** and **Send emails** buttons (see [Create a call for tenders](https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders#create-a-call-for-tenders)).

5. **Generate purchase order**: select an offer from the Offers table and generate a purchase order by clicking on the “Generate purchase order” button.

info

If you select two different suppliers, two purchase orders will be generated.

In addition, when you generate a purchase order from the call for tenders file, this fact will be reflected on the quotation form. The “Purchase Order” table will appear on the call for tenders form.

## Configure call tender attributes

**Access**: Purchases › Configuration › Call tender attribute configuration

An attribute configuration defines custom fields (for example a colour, a material or a standard) that you want to follow throughout the call for tenders.

1. **Name**: give the configuration a name.
2. **Display in**: tick the forms on which the configuration can be selected: **Product**, **Sale order line**, **Call tender need** and **Call tender offer**.
3. **Custom fields**: add the fields of the configuration. For each field, enter its title, its name and its type (String, Integer, Decimal, Boolean, Date or DateTime), and optionally a default value and whether it is mandatory.

Once the configuration is selected on one of these forms, its fields are displayed in the **Custom attributes** panel. The product configuration is offered by default on the need, and the values of the need are copied to the generated offers, then into the Excel file sent to suppliers.

## Configure tender reports

**Access**: Purchases › Configuration › Tender report configs

A report configuration chooses the additional columns of the offer comparison tables.

1. **Name**: give the configuration a name.
2. **Report type**: select **Product attributes by supplier** or **Suppliers' respond by product**.
3. **Is default**: tick this box to use the configuration when no configuration is chosen on the call for tenders.
4. **Add Fields** / **Add Custom Fields**: select the fields to display as columns. For the Product attributes by supplier type, the fields offered are those of the need; for the Suppliers' respond by product type, they are those of the offer. The added fields are displayed in the **Lines** table, in column order.

caution

A report configuration without any line does not produce any comparison table.
