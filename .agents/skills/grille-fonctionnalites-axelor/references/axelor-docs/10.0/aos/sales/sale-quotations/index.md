Source: https://docs.axelor.com/aos/en/aos/sales/sale-quotations

Version: 10.0

Retrieved: 2026-12-08

# Sale quotation

## The different methods for creating a sale quotation and a sale order

There are several ways to create a sale quotation:

* Create a new sale quotation from the sale quotation menu ;
* Duplicate an existing quotation / order ;
* Use a sale quotation templates;
* Via CRM-Opportunities / customer file / prospect file;
* Via Job Management (Enterprise feature).

**Access**: Sales → Sale quotations → New OR CRM → Customer follow-up → Sale quotations → New

1. Create a new sale quotation from the sale quotation menu by clicking on **+New** (Sales → Sale quotations → New, or CRM → Customer follow-up → Sale quotations → New).
2. Duplicating a sale quotation: you can also duplicate an existing sale quotation or an existing order.

**Duplicate a sale quotation**: open a sale quotation, and in the top bar click on the triangle icon to open the drop-down menu. Among the suggested actions, click on "Duplicate".

Duplicate the orders in the same way.

This action will create a sale quotation in draft status which will include the information from the duplicated sale quotation/order. The information on the sale quotation in draft status is completely editable.

info

Quotation lines can be entered in an editable list: **Editable quotation lines**.

This feature enables you to activate an editable list on sale quotation lines, allowing you to quickly add and complete sale quotation lines from the quotation line list view.

The aim is to enable quotation lines to be entered quickly and on the fly, using the keyboard, without having to open a pop-up window every time you want to create a line. That's why only the information you need appears in the editable quotation line grid, so you can enter it quickly. Other information can be accessed in the usual way by clicking on the line.

This feature includes all the classic functions associated with sale quotations: multiple quantities, price lists, additional products, discounts, packs, etc.

This functionality is activated in the Sales application by selecting ‘Editable’ or ‘Editable tree’ in the ‘Line list display type’ field (**access**: Application config → Apps management → Sales, configure).

Once activated, the "Enable discount on editable lines" configuration offers the possibility of entering discounts directly from the editable grid of quotation lines. In this case, the ‘Discount type’ and ‘Discount amount’ fields appear.

On another note, vou can still access the large Sales Order Line configuration window. Simply select the new line in the table and then click on the Modify pencil icon.

1.1. Access : Sales → Sale quotations → New. Create a new sale quotation.

![1.1. Access : Sales → Sale quotations → New. Create a new sale quotation.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/salequote/01SaleQuotation.png)

### Quotation templates

**Access** : Sales → Configuration → Quotations template

You can use quotation templates as a basis. Quotation templates are useful by having pre-filled lines that save time, when you often use the same type of quotation for your customers.

The quotation template allows you to add pre-filled order lines.

1. On the template form, in the Customer information tab, fill in the details of the customer for whom you wish to create a quotation. In addition, fill in the other information (assigned salesperson, team, etc.) on the ‘Other information’ tab. However, this information can be filled in directly on the quotation.
2. Next, click on the **"Create order from this template"** button to create the quotation.
3. Once you have clicked on the button, enter the currency and select the price list in the "Create the quotation" window.
4. The draft sale quotation has now been created. The content defined in the template can be modified, and you can add or delete lines.

1.1. Access : Sales → Configuration → Quotations template.

![1.1. Access : Sales → Configuration → Quotations template.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/salequote/02QuotationTemplate.png)

### Creating a sale quotation from an opportunity / a customer record / a prospect record

**Access** : CRM → Opportunities → My opportunities/Opened opportunities → open an Opportunity file

1. Click on "Tools" in the toolbar at the top and click on "Create a quotation".
2. If you click on "Create a quotation", this quotation will be attached to the opportunity/customer record/prospect record.

tip

If the configuration "Close the opportunity when one of the linked orders is confirmed" in the Sales app is activated, as soon as a quotation is attached to an opportunity and transformed into an order, the opportunity automatically changes status to closed-won.

info

You can also create new quotations using the customer and prospect files.

## Creating a sale quotation from the Sale quotation menu

In the sale quotation menu, you can monitor existing quotations and create a new quotation.

**Access:** Sales → Sale quotations → Click + to create a new quotation

There are five stages : draft quotation / finalised quotation / confirmed order / completed order / cancelled.

1. **Standard or subscription quotation**: select in the field whether this is a standard or subscription quotation. The subscription quotation allows you to invoice the same order on a recurring basis.
2. Select a company with which you are going to issue a quotation.
3. Select the price list. Note that you can create a price list in Sales → Configuration → Price lists, and assign it to customers in Sales → Configuration → Customer partner price lists (see [Price lists](https://docs.axelor.com/aos/en/aos/sales/price-lists)).
4. Fill in the customer information. For an existing customer, the fields will fill in automatically (main address / billing address, currency, etc).
5. Contacts can be attached to the customer file: in this case, select the referring customer contact in the "Customer contact" field for this quotation.
6. Enter the invoicing and delivery addresses. These addresses may be different. The address field can be filled in automatically once you have selected the customer, but it is always possible to change the address if necessary.

info

Each quotation line also has a **Delivery address** (Delivery tab of the line form). When you change the delivery address of a quotation that already contains lines, the message "Would you like to update all lines with this new address?" is displayed: if you confirm, the delivery address of all lines is replaced by the new address.

7. Save the changes you have made. When you save, the system will assign a number to the quotation. This number is temporary and will change when the quotation becomes a Finalised quotation.

### Creating a quotation line

1. On the sale quotation form, click on the Content tab.
2. In the Detail lines table, click on +New to add new sale quotation line.
3. On the Sales Order Line tab:

* **Type - Standard**: allows you to add Products to the Product field.
* **Type - Title**: this type is used to create title lines in order to add titles, for example product categories (‘Processor’).
* When you create a Sales Order Line with a product, the information on the tab will be filled in automatically.
* If the product is attached to a **price list**, the prices will be filled in, taking into account the negotiated rates.

info

For more information, consult the documentation on price lists.

However, if there is no price list, you can enter **Discount Type** manually in the dedicated field.

* **Discount derogation** (if you select a discount): allows you to override the prohibition on modifying a discount (for example, it has been indicated that the price is non-negotiable on the price list; in this case the override allows you to modify them anyway if the user has the right to do so).
* How to view every single line in all the quotations?

**Access:** Sales → Sale quotations → on the list of quotations, click on **"Tools"** → select **"See quotation lines"**.

This action allows you to view every single line of all the quotations; in addition, you will be able to make queries and filter the data.

### Entering the product from the customer reference

When the **Enable customer catalog management** option is enabled in the Sales app (see [Configuration](https://docs.axelor.com/aos/en/aos/sales/configuration#enable-customer-catalogue-management)), sale quotation and sale order lines show the **Customer reference** field, on the line form as well as in the editable list of lines. This field corresponds to the **Product code on catalog** filled in the customer catalog of the quotation's customer (see [Customer file, Customer tab](https://docs.axelor.com/aos/en/aos/sales/customers#customer-tab)).

* **Entering the customer reference**: type the customer's reference in the **Customer reference** field. The product associated with this reference in the customer's catalog is selected on the line, and the product information is filled in as when the product is selected. Upper and lower case are not distinguished. If no product is associated with this reference for the customer, the message “No product is associated with the reference … for the customer ….” is displayed and the field goes back to its previous value.
* **Selecting the product**: when you select a product directly, the **Customer reference** field is filled in if the product is in the customer's catalog.
* **Changing the customer**: when you change the customer of the quotation, the customer reference of the lines is looked up in the catalog of the new customer.

The customer reference of the line is carried over to the stock move lines generated from the order and to the invoice lines generated from the order or from its stock moves, where it is displayed as read-only in the **Customer reference** field. This is the reference printed on the quotation, the order, the stock move and the invoice.

### Eco-tax on lines

When the **Enable eco-tax** option is enabled in the Base app (see [Base app configurations](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#enable-eco-tax)), sale quotation and sale order lines show two fields:

* **Eco-tax amount**: the eco-tax (eco-contribution) amount of the product;
* **Eco-tax mention**: the text that goes with the eco-tax, for example "Including eco-contribution: €2.00".

When you select a product, these fields take the **Default eco-tax amount** and the **Default eco-tax mention** of the product record (Accounting tab). They can still be changed on the line.

The eco-tax mention is printed below the line description on the quotation and the order. When the order is invoiced, from the order or from the delivery, the amount and the mention are copied to the invoice lines.

### Tax Tab

The Tax tab contains the tax lines that will be deducted and calculated automatically from the lines found in the Contents tab.

### Delivery tab

The Delivery tab is available when the Supply chain app is installed. It groups the delivery information of the quotation and the order into several sections:

* **Sourcing mode**: the **One-off sale** box indicates a one-off sale, which the MRP can exclude depending on its configuration. The **Direct order** switch replaces the stock location with the **Direct order stock location** of the company's Stock configuration and limits the choice to direct order locations.
* **Stock and packaging**: the **Stock location** the products leave from, the **To stock location** and the **Specific package** to provide.
* **Forecast dates**: the **Estimated shipping date** and the **Estimated delivery date**.
* **Transport**: the **Delivery conditions**, the **Shipment mode**, the **Freight carrier mode**, the **Carrier**, the **Forwarder**, the **Incoterm** (if Incoterms are enabled in the Stock app) and the **Shipping cost**.
* **Regulatory compliance**: **Is certificate of conformity required**, taken from the customer record, and **Is ISPM 15 required**, read-only, ticked when the customer or the country of the delivery address requires it.
* **Delivery tracking**: once the order is confirmed, the **Customer deliveries details** button and the **Customer deliveries** list are used to follow the generated deliveries.
* **Comments**: the **Comment to display on delivery** and the **Comment to display on picking order**.

Delivery tab of a confirmed sale order: sourcing mode, stock and packaging, forecast dates, transport, regulatory compliance, delivery tracking and comments.

![Delivery tab of a confirmed sale order: sourcing mode, stock and packaging, forecast dates, transport, regulatory compliance, delivery tracking and comments.](https://docs.axelor.com/aos/en/img/en/version-9.2/sales/commande-client-onglet-livraison.png)

### Invoicing tab

Contains details about invoicing.

### Production tab

Production tab contains details about production.

### Business tab Enterprise

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business project module.

Find the link to the business project in this tab.

### Schedule tab

In the Schedule tab, you can generate schedules and invoices for the quotation.

### Sales follow-up

In the panel on the right, find the Sales follow-up tab.

1. **Salesperson field**: define a salesperson attached to this quotation, who will become a salesperson to contact.
2. **Team field**: define a team responsible for this quotation.

### Characteristics

1. **Payment method**: enter the payment method. This information can be retrieved automatically from the selected customer. It is possible to modify information that has been filled in automatically.
2. **Payment condition**: enter the payment condition. This information can be retrieved automatically from the selected customer. You can modify the information that has been filled in automatically.

### References

1. **Customer reference**: fill in this field when a customer requests a reference on the quotation to be sent so that it can be referred to internally.
2. **Opportunity**: attach an opportunity from this field. Attaching an opportunity creates a link with the CRM module.

### Margin

In the Margin tab, find the total of each margin for all quotation lines (accounted revenue, total cost price, gross profit, margin, markup, company currency).

### Date

1. Creation date: is automatically created on the day a quotation is created.
2. Validity period / end of validity: enter the validity period.
3. Last reminder: enter the date of a last reminder.
4. Comment: add a comment. The comment is visible, while the internal note is for internal use only.
5. Internal note: enter an internal note in this space.

### Follow-up on the quotation form

In this field, you will find all the information relating to the latest actions taken on the quotation form (creation date, assigned customer, status change, etc.).

### Content tab & editable lines

The Content tab contains the detail lines.

Find the elements specific to the sale quotation in the Content tab, while the Delivery, Billing, Operations and Business (Enterprise feature) tabs link the sale quotation to other application elements.

**Access** : Application config → Apps management → Sales, configure → in the **Line list display type** field, select **Editable** or **Editable tree**, then enable the **Enable discount on editable lines** option.

These options allow you to fill in the information directly in the Detail lines table in the Content tab on the Quotation / Sales order form. If the "Enable discount on editable lines" option is also activated, you can also add discounts directly in the table.

The information will be retrieved automatically from the product file, and some of this information can be modified, using the keyboard by pressing the Tab key to move from one window to another.

tip

You can still access the large Sales Order Line configuration window. Simply select the new line in the table and then click on the Modify pencil icon.

All the classic features associated with quotations are included in this function: multiple quantities, price lists, additional products, discounts, packs, etc.

info

When you add a new line, select its type: Standard / Title / Start of pack / End of pack.

A Standard line relates to a product, while the other lines are used for information purposes.

In other words, a Title line fulfils the role of a heading. A Pack Start line is used to designate the start of the pack, and a Pack End line is used to mark the end of the pack.

1. To add a new detail line, click +New.
2. Select the type of line: standard or title. A Standard line relates to a product, while a Title line is used as a simple title.
3. The Sales Order Line window will open. Select a product.
4. Once the product has been selected, the Product label, Quantity, Unit price, Tax and Discount type fields are automatically filled in according to what has been entered on the product sheet.
5. However, it is always possible to modify certain information, such as the product name.
6. Enter the desired quantity.
7. **The sales unit:** the unit is retrieved from the product file.
8. **Discount type:** apply a discount if required. The discount can be defined beforehand on the product sheet.
9. **Discount Rate:** define the discount rate.
10. **Tax**: the tax is filled in by default. The tax is entered in the product's accounting settings. However, it is always possible to modify it.
11. The description is also retrieved from the product file.
12. Price lists can automatically apply discounts.
13. Click OK and close the Sale Order Line window. Note that you can drag & drop lines in the Detail lines table. Simply click on the three rows icon and drag the rows contained in the table.
14. Save the changes.

info

The margin is calculated automatically in the Margin tab.

The discount rate will have a direct impact on displayed margin , which can be negative or positive.

tip

Consult the existing documentation on Price Lists to learn more about their configuration and application.

### Finalize the quotation

1. Click on the Finalize button.
2. Following this action, most of the quotation content can no longer be modified.
3. The only field that can still be modified is the customer contact, but not the customer himself.
4. Each time a quotation is finalised, a pdf document is generated in the attachments section at the top of the page. This document contains the details of the quotation, allowing you to trace the history of the quotation.
5. The finalised quotation must be signed by a customer.
6. Once the quotation has been signed by the customer, the quotation can change to "Order confirmed" status.

Once the quotation has been finalised, it is no longer possible to modify it. The only field that can still be modified is the Customer contact field.

## Other useful information

Certain stock-related options can be activated: the **"Check stocks in a sale order"** option (the system will check stock when a sale is made) and the **”Manage stock reservation"** option on the Supplychain app.

### Check stocks in a sale order

**Access** : Application config → Apps management → Supplychain app, configure

On the Supplychain app, activate the "Check stocks in a sale order" option. This allows you to check stocks on the Quotation form. Save the changes you have made and refresh the browser.

This option allows the system to check stocks and warn the user that quantities have been exceeded during a quotation line validation.

### Manage stock reservation

**Access** : Application config → Apps management → Supplychain app, configure

The **"Manage stock reservation"** option allows you to display available stock on sale quotation lines, and gives the option of reserving stock as soon as the sale quotation is issued.

* Activate the option **"Manage stock reservation"**. Refresh the browser so that the changes you have made are taken into account.
* Once this option has been activated, add a new detail to the quotation. You will be able to consult the stock available with the quantities displayed on the Information tab of the line.
* **"Request reservation"**: if you wish to reserve a certain product for your sale quotation/order, you can do so. In this case, click on the button **"Reservation request"** that you will find in the Sale Order Line window.

### Merge sale quotations

There is another function linked to sale quotations: merging. This feature allows you to merge several quotations into one, i.e. it will integrate all the lines of sale quotations you wish to merge into a single one.

**Access** : Sales → Sale quotations → on the list of quotations, click on "Tools" in the top bar → select **"Merge quotations".**.

Then select the quotations you wish to merge.

caution

You can only merge sale quotations from the same customer. These sale quotations should have draft status.

### Separate into a new quotation

**Separate into a new quotation**: select the lines in the Detail lines table that you wish to integrate into a new quotation and click on the "Separate into a new quotation" button on the right. A new sale quotation will then be created with the selected lines.

### Reports

* The Report button is located at the top of sale quotation page. Click on "Report" to print a pdf with all the details of the quotation.
* Configure reports : **Access:** Application config → Apps management → Sales, configure → click on the Company to access the company in question → configure the reports in the Printing settings section.
* For example, you can enable or disable such options as "Display delivery condition on printing" or "Display customer code on printing" etc. Enter additional information in the Customer box on order area.
* You can also add legal information in the "Legal note on sale order".

### New version

As mentioned above, you can't modify a finished quotation. However, it is possible to create a new version. This option must be activated beforehand in order to use it.

**Access** : Application config → Apps management → Sales, configure → activate the "Manage sale order versions" option.

1. **New version** : open a sale quotation. Click on the "New version" button.
2. A new sale quotation in Draft status is created.
3. A "Past versions" tab appears on the new version of quotation. Consult the history of an old version.
4. Modify the detail lines.
5. Apply discounts if necessary. Price lists can automatically apply discounts.
6. Click on the "Finalize" button.

tip

Consult the existing documentation on Price Lists to learn more about their configuration and application.

### Past versions

* When you have finalised a quotation and then clicked on "New version" button, a "Past versions" tab will appear on the quotation page.
* This tab allows you to consult the first version and compare it with the current version by looking at the lines in the Details lines table (Content tab) and by consulting the old lines in the "Lines to recover" table.
* **"Recover from this version"** button (shown when the **Activate past versions recovery** option is enabled in the Sales app) allows you to retrieve the old version. However, despite the return to the old version, the sale quotation will still be in Draft status and will have to be finalised again.

## Global Discount

**Access**: Application Config → Apps Management → Base, Configure → In the Configurations tab, activate the “Enable Global Discount” option.

**Enable global discount**: when the Sales module or the Invoicing module is installed, an option called “Enable global discount” is available in the Base module settings.

Enabling this option displays the “Global discount” panel on the right side of sale quotation.

The purpose of this feature is to allow an even distribution of the percentage/amount of the global discount across the lines of sale quotation or invoice.

info

The global discount can be applied to both quotations and invoices.

note

The global discount can be used in conjunction with price lists.

caution

When the global discount is activated, it becomes impossible to apply discounts to individual lines.

However, if you deactivate the global discount, it will be retained on all lines, and it will then be possible to edit the discount on each line separately.

1.1. Access : Application Config → Apps Management → Base, Configure → In the Configurations tab, activate the “Enable Global Discount” option.

![1.1. Access : Application Config → Apps Management → Base, Configure → In the Configurations tab, activate the “Enable Global Discount” option.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/salequote/03EnableGlobalDiscount.png)
