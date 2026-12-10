Source: https://docs.axelor.com/aos/en/aos/sales

Version: 10.0

Retrieved: 2026-12-08

# Sales

The **Sale** app manages the sales cycle, from the sale quotation to the confirmed order. It relies on customer records and on the product catalog to build quotations, apply negotiated prices (price lists, pricing scales, discounts) and print the documents sent to the customer. A quotation can be entered directly, duplicated, created from a quotation template, from the cart or from an opportunity of the [CRM](https://docs.axelor.com/aos/en/aos/crm), and then followed through several versions until it is confirmed.

For more complex offers, packs add a set of products at once, complementary products complete the lines automatically, and sales configurators calculate a line or create a made-to-order product from the customer's choices. Partial validation lets you confirm only some of the lines of a quotation.

Once confirmed, the sale order feeds the other apps. With the **Supplychain** app, it generates [deliveries](https://docs.axelor.com/aos/en/aos/stock/stock-moves), stock reservations, purchase orders for the products to buy and [invoices](https://docs.axelor.com/aos/en/aos/invoicing/invoices), at once, partially or according to an invoicing schedule. With the **Manufacturing** app, it triggers the [manufacturing orders](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders) of the products to produce.

## Key concepts

* **Customer**: customer or prospect partner, with its payment conditions, price list and authorized credit limit.
* **Sale quotation**: commercial proposal, which can have several versions and becomes a sale order once confirmed.
* **Sale order**: confirmed quotation, starting point for deliveries, invoicing and supply.
* **Price list**: prices and discounts negotiated with a customer or a group of customers.
* **Pricing scale**: set of rules that automatically calculate a price, a discount or another value of a line.
* **Pack**: set of products added at once to a quotation.
* **Quotation template**: reusable quotation used to prefill new quotations.
* **Sales configurator**: form that calculates a quotation line or creates a product from the customer's choices.
* **Cart**: the user's pre-order, from which a draft sale quotation is created.

## Before you start

* Install the **Sale** app (**Application Config › Apps management**), then set its options and per-company configuration: see [Sales app configuration](https://docs.axelor.com/aos/en/aos/sales/configuration). Installing it also installs the **CRM** app (see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* Quotation versions, packs, the cart, configurators, partial validation and per-customer complementary products are only available once the matching option of the Sale app is enabled: see [Sales app configuration](https://docs.axelor.com/aos/en/aos/sales/configuration).
* Create your products, sellable by default (**Sellable** box): see [Product file](https://docs.axelor.com/aos/en/aos/app-config/products) and [Sales information of a product](https://docs.axelor.com/aos/en/aos/sales/products-services).
* Install the **Supplychain** app to deliver and invoice from sale orders.
* Linking quotations and sale orders to a business project is part of business project management (Enterprise feature).

## Pages in this section

[Sales app configurationSet up the Sale app and its per-company configuration, including quotation versions, packs, pricing scales and discounts.](https://docs.axelor.com/aos/en/aos/sales/configuration)

[Customer fileCreate and complete the customer record, from invoicing, payment and blocking settings to events, opportunities and campaigns.](https://docs.axelor.com/aos/en/aos/sales/customers)

[Packs managementCreate packs that group several products, add them to a sale quotation and choose how their prices appear on printouts.](https://docs.axelor.com/aos/en/aos/sales/packs)

[Product fileFill in the Sales tab of a product, such as the Sellable box, the sale price based on the cost price and the customer catalog.](https://docs.axelor.com/aos/en/aos/sales/products-services)

[Complementary productsAttach complementary products to a product or a customer so that they are added automatically to your sale quotations.](https://docs.axelor.com/aos/en/aos/sales/complementary-products)

[CartPrepare a pre-order in the cart, check the availability of its products and create a draft sale quotation from it.](https://docs.axelor.com/aos/en/aos/sales/cart)

[Sale quotationCreate a sale quotation, fill in its lines and tabs, then finalize it, merge it with others or create a new version.](https://docs.axelor.com/aos/en/aos/sales/sale-quotations)

[Partial validation of sale quotation linesConfirm only some of the lines of a sale quotation by separating sale quotations from sale orders.](https://docs.axelor.com/aos/en/aos/sales/partial-validation)

[Sale ordersTrack a confirmed sale order, its deliveries, its invoicing and its invoicing schedule, and complete it manually when needed.](https://docs.axelor.com/aos/en/aos/sales/sale-orders)

[BlockingsBlock the delivery or the production of specific sale order lines with the blocking options of each line.](https://docs.axelor.com/aos/en/aos/sales/blocking)

[PricingConfigure pricing scales and their classification and result rules to calculate prices and discounts on sales and purchases.](https://docs.axelor.com/aos/en/aos/sales/pricing-scales)

[Sales price listDefine customer-specific prices and discounts with sale price lists and customer offers.](https://docs.axelor.com/aos/en/aos/sales/price-lists)

[Quotation templateSave a sale quotation as a template, then create new quotations from that template for any customer.](https://docs.axelor.com/aos/en/aos/sales/quotation-templates)

[Sales configuratorsBuild sales configurators with attributes and formulas to generate custom quotation lines or made-to-order products.](https://docs.axelor.com/aos/en/aos/sales/configurators)
