Source: https://docs.axelor.com/aos/en/aos/sales/products-services

Version: 10.0

Retrieved: 2026-12-08

# Product file

**Access** : Sales → Products & services → Open the existing file or create a new one by clicking on +New

The Products & services menu of the Sales module opens the product repository, which is shared by all modules. Creating a product file, the product type and subtype, the accounting family, the category, the Accounting tab and product configuration by company are described on the [Product file](https://docs.axelor.com/aos/en/aos/app-config/products) page.

This page presents the sales-specific information.

1.1. Product file.

![1.1. Product file.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/product_file_v8/01Product-file.PNG)

## Sales tab

1. **Sellable**: tick this box to indicate that this product is sellable.
2. **Update sale price from cost price**: the cost price is the product cost determined in the Purchase/Costs tab. If this box is ticked, the sale price can no longer be modified manually and will subsequently be calculated automatically.
3. **Sale supply default method on sale order** :

* Stock: the product will be supplied from your existing stock.
* Purchase: generate a supplier order to supply the product.
* Produce: generate a production order.
* Stock & produce : the product will be supplied from your existing stock, but it will also generate a production order.

4. **Unit**: select a unit. Default units can be set on the Sales app page (Application config → Apps management → Sales, configure → define default unit field).
5. **Product dates:** when outside the period entered in the "Product launch date" and "Product pulled off market date", it will be impossible to select the product for sale. If the dates are not entered, the product will still be available for selection.
6. **Prototype**: tick this box if the product is a prototype.
7. **Unrenewable**: tick this box if the product is non-renewable.
8. **Customer catalogue**: define specific headings for a customer.
9. **Description**: fill in the description. This description will be displayed to the customer.
10. **Internal description**: this description will only be displayed internally.

1.2. Sales tab on the product file.

![1.2. Sales tab on the product file.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/product_file_v8/03Sale-tab.PNG)

Multiple sale units and quantities, the customer catalogue and complementary products are detailed on the [Product file](https://docs.axelor.com/aos/en/aos/app-config/products) page.

## Purchase/Costs tab, Costs section

The costs indicated in the Costs section of the Purchase/Costs tab are used to calculate the margins on a sales order. When the "Update sale price from cost price" box is ticked, the sale price is the cost price multiplied by the **Management coefficient**.

The cost types, the management coefficient and the shipping coefficient are detailed on the [Product file](https://docs.axelor.com/aos/en/aos/app-config/products) page.

1.3. Purchase/Costs tab.

![1.3. Purchase/Costs tab.](https://docs.axelor.com/aos/en/img/en/version-8.0/sales/product_file_v8/04Purchase_Cost_tab.PNG)
