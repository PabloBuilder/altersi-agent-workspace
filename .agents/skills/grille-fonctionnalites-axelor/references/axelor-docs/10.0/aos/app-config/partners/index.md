Source: https://docs.axelor.com/aos/en/aos/app-config/partners

Version: 10.0

Retrieved: 2026-12-08

# Partner File

## Partner file referential

In the solution, you can consult the partner referential. This referential contains all Partners.

**Access** : Application config → Referential → Partners

info

Each app has Partners that are consistent with that app.

For example, the Sales app contains Customer type Partners, while the CRM app has the Prospect type of partner. Supplier Partners can be found in the Purchases app.

## Partners: available actions

Several actions are available from the menu bar on grid and card view of Partners:

* **Contact phonebook**: click on "Contact phonebook" to open a pdf file containing the details of all contacts.
* **Company phonebook**: click on "Company phonebook" to open a pdf file containing contact details of all contacts associated with your company.
* **Check for duplicates**: check the list for duplicates.
* **Merge duplicates**: merge existing duplicates by selecting an original to keep.
* **Advanced export**: export data.

## Partner types

A partner can have different types: it can be a prospect, customer, supplier, internal partner, carrier or factor. The type of partner is configured on the partner file.
Please note that some partner types are compatible with each other, so it is possible for a partner to belong to several types, for example customer and supplier. Others are not compatible: a partner cannot be a prospect and a customer at the same time.

caution

A partner can be multiple types at the same time, however, it cannot be a prospect and customer at the same time.

## Create a partner file

Create a partner file various menus.

1. Create a customer record from the referential by accessing it via Application Config (**access** : Application Config → Referential → Partners). From this window, click on the **+** icon. On the record, tick the ‘Customer’ box to define this partner as a customer.
2. Create a customer record from the Sales or CRM app by clicking on the Customers menu and then clicking on the **+** icon (Sales → Customers or CRM → Customer follow-up → Customers, then **+**).
3. Or, create a customer file by converting a lead (CRM → Leads) into a Customer partner type.
4. On a customer record, select either Company or Individual. To create a partner for a legal entity, select "Company". You will then be able to attach contacts to this partner. To create a partner for an individual, select "Individual". There will be a single record (for example, Sandra Mitchell), which is both a customer and contact, unlike a customer - company record with associated contacts.
5. If you indicate that the customer record is a Prospect, please note that the record will automatically become a Customer once the first order has been confirmed.
6. Complete the information. Select a category. You can create a category to suit your needs (**access**: Application config → Referential → Configuration → Partner categories).
7. **Industry** : select or create an industry sector. **Access**: CRM → Configuration → Industry.
8. In the Information tab, enter the address. Either select an existing address or add a new one. In this case, a new Address tab will appear. If a city is missing, new cities can be added (**access**: Application config › Territories › Cities → on a city page click on "Import cities"). Cities can be imported either by importing CSV files or by using Geonames. To enter a postal town that differs from the city name (for example PARIS CEDEX 01), see [City and town of an address](https://docs.axelor.com/aos/en/aos/app-config/partners#city-and-town-of-an-address).

caution

Importing cities via Geonames can take time.

9. When you have entered the address, indicate a type of address by using the icons in the address field (billing address / delivery address / default address). You can always add an additional address by clicking on **(+)**. In this way you can define one address as the delivery address and another address as the billing address.
10. Still in the Information tab, select a language in the section "General contact details", (French or English). This choice will have an impact on all the documents generated for this customer, i.e. documents will be generated in either English or French. This could be an order form, a quotation, a delivery note, an invoice, etc.
11. The "Assigned to" field is used to find out who is in charge of this account and which sales team it belongs to.
12. The "Company" field. This field is useful for multi-company accounts; it is possible to indicate whether a customer is attached to a particular company, or whether this customer is common to the various entities in the group. This avoids the need to create several master records. In addition, it is also possible to separate the referential with permissions and rights rules so that everyone has access to their own records.

* **Agencies**: if trading names management is enabled in the Base app, the **Link** panel of the Information tab of a customer (other than a contact) contains the **Agencies** field. It links the customer to one or more trading names and is mandatory for a customer. Only trading names without a company or attached to one of the partner's companies are offered; if you change the partner's companies, the trading names that no longer match are removed.

13. Save the changes.

caution

For a partner of type Company, the **Registration number** can be mandatory. This is the case when the country of the partner main address is linked to a registration number template whose **Required for companies** box is ticked (**access**: Application config › Referential › Configuration › Registration number templates). As long as the registration number is empty, the partner cannot be saved.

14. You can also add contacts to the "Contacts" section. Either select an existing contact or create a new one. A contact can be linked to several partners: each addition creates a link between the partner and the contact, shown in the **Companies** list of the contact record. A contact created from this section has the partner it was created from as its main company. If you remove a contact from the list, the link with this partner is deleted. See [Contact companies](https://docs.axelor.com/aos/en/aos/crm/customer-follow-up#contact-companies).

caution

The Contacts section becomes visible once you have saved the Customer file.

15. **Activate partner delegations** : find "Activate partner delegations" option in the Base app. On a customer file, add companies in the tables "Managed by" and "Managed for".
16. **Manage subsidiaries on partners** : activate "Manage subsidiaries on partners" option in the Base app in order to add a mother company.

### Parent company & Subsidiaries: activate subsidiaries

**Access**: in order to activate subsidiaries open Application config → Apps management → Base, configure → on the Base app page, click on the Configuration tab → activate the option "Manage subsidiaries on partners".

1. Once you have ticked this checkbox, save and then refresh the page.
2. You will notice that the "Parent Company" field has appeared on the form view of the partner.
3. When you have defined a Parent Company from the partner Subsidiaries, you will be able to view all the subsidiaries attached to this Parent Company in the Subsidiaries section.

### Activate partner delegations

1. Activate partner delegations in the Base app.

**Access** : Application config → Apps management → Base, configure → click on the Activate partner delegations option

This option allows you to indicate the relationships between different Partners, in particular between a holding company and its various establishments, in order to have clearer management in terms of orders, deliveries or invoicing.

Example: the customer is a subsidiary who places the order, but it is another establishment that will receive the deliveries, however, it is the holding company that will be invoiced. By configuring these relationships, each document will automatically be generated and sent to the correct partner (delivery note, invoice, etc.).

caution

Remember to save your changes and refresh the page.

2. **Managed by/Managed for** : on a partner file, "Managed by" and "Managed for" fields appear.
3. **Managed for**: this means that this partner will manage either the delivery, invoice or order for another partner (select between "Delivered for" / "Invoiced for" / "Ordered for"). Select another partner for which this company will manage the delivery / invoice / order. For example: Apollo is the parent company of the subsidiary 123 Services. To indicate that Apollo will manage the invoicing for 123 Services, on the Apollo file in "Managed for" table, select "Invoiced for" as link type, and 123 Services as the partner.
4. **Managed by**: on the subsidiary file, in the "Managed by" field you can see who manages the invoicing. To continue with the previous example, from the 123 Services file, in "Managed by", you will select "Invoiced by" in the link type, and Apollo as the partner.

### Invoicing payment tab

1. **Sending method of payment notices** : select the method of sending payment notices
2. **Invoice sending media** : select between Email / Paper / Email and paper,
3. **Invoices copies** : specify the number of copies of the invoice, etc.
4. **In payment mode**: this is the default payment method by which the partner will pay you (customer payment or supplier refund).
5. **Out payment mode**: this is the default payment method by which you will pay to the partner (supplier payment or customer refund).

info

You can always change the payment method later in orders, invoices, etc.

6. **In/out payment conditions**: these are default payment conditions for this partner (for example, 30 days).
7. **Fiscal position** : select between intra UE or Import/Export. The fiscal position is used to define tax and accounting equivalents for a partner in relation to what was defined by default on a product. If, for example, the partner is a foreign customer for whom you will have to export the merchandise, you will have to assign a tax status that allows you to apply tax exemptions for exports. This information is taken into account automatically, as soon as an order or invoice is registered for this customer.
8. **Currency** : select a currency.
9. Apply a financial discount by default if required.
10. **DAS2 Activity** : select a DAS2 Activity in a dedicated field. This value is used for declarations of fees to the state (example: lawyer's fees, chartered accountant's fees).
11. When necessary, complete the Analytical distribution model.

tip

Find an Analytical distribution model in Accounting tab. Remember to enable the feature in Accounting app by company, in Analytic tab (in the "Analytic distribution type" field select "per Partner").

12. **"Show invoices"** and **”View all unpaid invoices"** buttons will redirect you to a new tab, in order to view either all associated invoices or only unpaid invoices.
13. Enter bank account information. If the partner does not have any default bank details yet, the first bank details you add are automatically ticked **Default**.
14. When necessary, activate comments that will be displayed on the invoice, especially if the customer wants to display certain information on the invoice (valid only for this customer). The same approach applies to proformas.

info

Please note, that you can activate the "Group products on printouts" option.

**Access** : Application config → Apps management → Base, configure → in the Printing tab, activate the option "Regroup products on printings". This action allows to regroup several product lines into a single line on printouts according to the configurations in the Base app.

Next, select the type of items to group (services / product or both), and the grouping level (general or by category). You can also enter the name of the grouped services / name of the grouped products.

### Partner accounting information tab

1. Click on the company file to configure the accounting information.

info

The amount outstanding can be configured in the Sales module.

### Accepted credit

**Access**: Application Config → Apps management → Sales, configure → on the Sales App page, in the Sales Config section, click on the Company → you will be redirected to the Sales Config page per company where you can define the amount of accepted credit.

### Blocking tab

The purpose of this function is to be able to set different blockingings. If several companies are associated with this file, you can define which company will launch the blocking. This tab contains several types of blocking (sales order blocking, reminder blocking, invoicing blocking, etc.).

For example:

* If there is a legal dispute in progress, set a sales order blocking, resulting in the sales rep not being able to create an order for this customer.
* Enter the dates of blocking and the reason for the blocking.
* It is possible to create a new reason for the blocking (e.g. legal dispute).
* Add a comment if you would like an additional explanation as to why this blocking has been applied.

Types of blocking :

1. **Refund blocking:** if there is a legal dispute with the customer, this blocking prevents the customer from being refunded.
2. **Invoicing blocking:** will block the creation of invoices.
3. **Debit blocking:** if a customer asks you to stop debiting for a certain period, use this blocking.
4. **Reminder blocking:** this blocking relates to collections; the collections function allows you to send automatic reminders, particularly to a customer in the event of non-payment. However, if you have negotiated an extension for the payment period with a customer, this blocking will stop an automatic reminder which won't be necessary in this specific case.

## How to monitor activity on the customer/supplier file?

Use Emails, Events, Opportunities, Marketing campaigns, Customer/Supplier tabs, Carrier and Delivery tabs, in order to carry out genuine monitoring from A to Z.

### Customer tab

On a partner file, click on the Customer tab. In this tab you will find information relating to the customer's commercial activity:

1. **Label to be displayed on sale orders:** if the customer wishes to display certain information on a sale order form, write the information in the "Label to be displayed on orders" field.
2. **Payer quality:** payer quality is updated automatically and is based on the customer's payments (depending on whether the customer has paid their invoices on time, etc.).
3. **Sales Price List :** here, attach a list of sales prices for all negotiated prices.
4. **Charging Back Purchases Type:** indicate whether you are re-invoicing on an identical basis / using a price list / or if there is a percentage.
5. **Factorized customer:** this tick box is used to indicate whether or not a customer is factored. This box is linked to factoring.
6. **Customer catalogue:** add a customer catalogue. Enable this functionality in order to access the customer catalogue in the customer tab on a customer file.

**Access :** Application config → Apps management → Sales, configure → on the sales app page click on "Enable customer catalogue management".

caution

Save and refresh the browser in order to make appear the Customer Catalogue on a customer record.

The "Enable customer catalogue management" option in the Sales app config allows you to indicate that some of your products have different names and/or codes for certain customers.

In other words, when you create a sale quotation for this customer, instead of default name and code of a product appear on a product file, it will be the one you have defined in the customer catalogue.

7. **Configure shipping costs:** configure shipping costs.
8. **Account blocked** relates to late payments. Ticking this box will block a customer account. In other words, if you subsequently try to confirm a customer order, a "Customer is blocked because of late payment" message will appear.
9. **Comment to display on sales order:** write a comment. This comment will be displayed on the sales order.
10. **Sale details by product:** view what has been sold to a customer (total quantity sold / average sale price / total price).
11. **Sale Orders:** find the lines relating to sale quotations and orders in this table.
12. **Create sale quotation**: create a sale quotation.

### Delivery tab

In this tab, view all delivery information for a partner.

1. Enter the delivery delay (in days).
2. Define the shipment mode.
3. The freight carrier is filled in automatically once the carrier mode has been configured (a carrier must be attached to the carrier mode). How to configure freight carrier modes? Freight carrier modes are configured in Stock management → Configuration → Freight carrier modes. Then add a carrier, which will be filled in on a customer file.
4. **ISPM 15**: this option is used to indicate that shipments for this customer are covered by the ISPM 15 standard (international standard applicable to wood packaging), and this will therefore be indicated on the delivery notes for this customer.
5. **Certificate of conformity required:** indicates whether a certificate of conformity is required for products shipped to this customer.
6. \*\*Partner Stock settings:\*\*here, define specific characteristics for a customer or a supplier, taking into account the default source location and destination location for this partner. You can therefore specify that deliveries for a partner are destined to a particular stock location (and therefore not necessarily a default virtual customer stock location). This feature is particularly useful for managing remote stocks. If this section is not completed for a partner, the default locations in the stock settings by company will apply. It is also possible to indicate whether you wish to send an email to the partner when planning and carrying out the stock movement (if the option is not active in the stock configurations by company, you will have to manage it on a case-by-case basis).
7. **Customer account numbers to carriers**: contains the customer account numbers with carriers.
8. **Comment to display on delivery:** add comments that will only be displayed on delivery notes for this customer.
9. **Comment to display on picking order**: add comments that will only be displayed on this customer's preparation notes.

### Product tab

Activate the Product tab on a customer/partner file:

**Access**: Application config → Apps management → Sales, configure → activate the "Manage partner complementary product" option.

**Manage partner complementary product** option is used to indicate that when a product is sold, a complementary product can be automatically added. There are two possibilities : a product can be added automatically, or a product can be added as an option.

An optional product is not automatically added to a sale quotation. On the product's sale quotation line, this product will be offered as an option, and if selected, it will be added to the sale quotation.

## Create a supplier file

You will usually find supplier files in the Purchases app (Supplier menu). In addition, when you are creating a partner record, all you have to do is to tick the Supplier box for the record to be considered as a Supplier. It is then possible to consult it from the Supplier referential by accessing it via the Purchases app.

note

The structure of a supplier file is similar to the structure of a customer file.

On the file, tick the ‘Supplier’ box to indicate that this is the supplier file. Broadly speaking, you will find the same types of information as on the customer file.

1. However, instead of sales orders, there will be purchase orders linked to this supplier (click on the Supplier tab to view the purchase orders).
2. When the Supplier box is activated, the Supplier tab will appear in the tab bar on the page.

The Supplier tab contains following fields:

1. **Purchase Order Information:** enter a text which will be displayed in red to the user on the supplier quotation and purchase order to warn them of a particular point, or give them instructions in case an order is placed.
2. **Purchase Price Lists** (if you have negotiated rates with the supplier): select a purchase price list.
3. **Supplier Catalogue**: consult a supplier catalogue, which contains all listed products for this supplier. It is always possible to add a new product (by importing / connecting to the supplier portal / updating the catalogue).
4. **Supplier quality level:** supplier quality level reflects the level of delivered products. The score can be filled in manually, otherwise, it will be determined automatically according to the results of conformity checks carried out during supplier product reception. Usually, a compliant reception is given 5 stars, a non-compliant reception is rated 0 stars.
5. **Supplier arrival product quality**: set up conformity checks (not compulsory). Consequently, each time you receive a product, you will be able to indicate whether it's compliant or not. The quality of the product is seen with a score.
6. **Partner product quality rating:** this table lists all products that were received from a supplier, their quantity and rating.
7. **Comment to display on purchase order:** write a text which will be displayed on the purchase order for this supplier.
8. **Create purchase quotation:** click on this button to create a purchase quotation.
9. **Purchase Order:** lists all purchase orders placed with this supplier.

## Other useful information for partner records

### City and town of an address

On the address form, two fields describe the locality:

* **City/Town**: the city selected from the cities referential (**access**: Application config › Territories › Cities). When you select it, the country, the zip code and the **Town** field are filled in from the city.
* **Town**: the name of the town as it must appear on the postal address. By default it takes the city name, but you can change it when the postal town differs from the city, for example PARIS CEDEX 01 for the city PARIS. It is entered in capital letters.

The **Town** field is the one displayed and printed in the address, next to the zip code. In the address templates provided (France, Canada, United States, United Kingdom), the **Town** field is mandatory and the city is optional.

Form of a French address: city PARIS selected in Ville/Commune and Town set to PARIS CEDEX 01.

![Form of a French address: city PARIS selected in Ville/Commune and Town set to PARIS CEDEX 01.](https://docs.axelor.com/aos/en/img/en/version-9.2/app-config/adresse-ville-commune.png)

### Reports/Envelope

This action can be used on customer and supplier records. Envelope is used to generate a form with the customer's / supplier's address, ready to be printed.

### Tools

This tab allows you to perform a number of actions, such as "Generate project", "Customer recovery", "Create sale quotation", "Create purchase quotation".

### Map

Click on Map to display the geographical position of a customer/supplier. Map is configured in the Base app.

**Access** : Application config → Apps management → Base, configure → Interfaces → "Mapping service provider" field → select either Google or Open Street map.

caution

Google Map features may be chargeable.

### Check & merge duplicates

**Access:** Application config → Referential → Partners

1. Open the list of Partners in Grid view.
2. Click on "Check duplicates" button.
3. In the "Check duplicates" window, click on the magnifying glass icon (Select) and select a field from which you wish to search for a duplicate. For example, you can search for Partners with the same name by selecting the Name field.
4. Select the records you wish to merge and then click on "Merge duplicates".
5. On the merge page, select which record is the original and then click on the "Merge duplicates" button. The original will be kept.

info

**Access:** Application config → Referential → Contacts

It is also possible to check and merge duplicates in the Contacts menu.
