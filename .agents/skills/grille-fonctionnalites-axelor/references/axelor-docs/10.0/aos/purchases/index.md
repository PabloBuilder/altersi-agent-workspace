Source: https://docs.axelor.com/aos/en/aos/purchases

Version: 10.0

Retrieved: 2026-12-08

# Purchases

The **Purchase** app manages supplies from your suppliers. Needs are expressed through internal purchase requests, calculated by the MRP or coming from sale orders, and then turned into purchase quotations. The quotation, sent to the supplier as a request for quotation, becomes a purchase order once validated. Supplier catalogs and purchase price lists automatically suggest the right price, and supplier consultations and calls for tenders let several suppliers compete.

The purchase order then feeds the other apps. With the **Supplychain** app, it generates [receipts](https://docs.axelor.com/aos/en/aos/stock/stock-moves) and [supplier invoices](https://docs.axelor.com/aos/en/aos/invoicing/invoices) to check, and its lines record the supplier's order acknowledgments; with the **Budget** app, its lines are allocated to [budgets](https://docs.axelor.com/aos/en/aos/budget/distribution). Reminders sent to suppliers for overdue lines help you follow the announced lead times.

The **Supplychain** app also brings two tools to assess your suppliers: the supplier score, which rates each of them from their delivery lead times, the compliance of their receipts and, with the **Quality** app, quality data; and supplier disputes, which follow each disagreement until it is resolved.

## Key concepts

* **Supplier**: supplier partner, with its payment conditions, catalog and price lists.
* **Internal purchase request**: need expressed internally, accepted and then turned into a purchase quotation.
* **Purchase quotation**: request for quotation sent to a supplier, which becomes a purchase order once validated.
* **Purchase order**: validated order, starting point for receipts and invoicing.
* **Supplier catalog**: references, prices and minimum quantities specific to a supplier for a product.
* **Price list**: prices and discounts negotiated with a supplier or a group of suppliers.
* **Supplier partner price list**: group of purchase price lists and of the suppliers they apply to; a price list must belong to one to be offered on a purchase quotation.
* **Supplier consultation**: requests for quotation sent to several suppliers of the same product, to select the best offer.
* **Call for tenders**: request sent to several suppliers for a set of needs, with import and comparison of their answers.
* **Supplier score**: score from 0 to 100 calculated over a rolling period.
* **Supplier dispute**: disagreement with a supplier, followed from opening to closing.

## Before you start

* Install the **Purchase** app (**Application Config › Apps management**), then set its options and per-company configuration: see [Purchases app settings](https://docs.axelor.com/aos/en/aos/purchases/configuration). Supplier catalogs, supplier consultations and calls for tenders each require their own option, disabled by default: **Manage supplier catalog**, **Manage supplier consultations** and **Manage call for tender**.
* Install the **Purchase Request** app to manage [internal purchase requests](https://docs.axelor.com/aos/en/aos/purchases/internal-purchase-requests): without it, their menu is not displayed.
* Create your suppliers and purchasable products: see [Supplier file](https://docs.axelor.com/aos/en/aos/purchases/suppliers) and [Product file](https://docs.axelor.com/aos/en/aos/purchases/products-services).
* Install the **Supplychain** app to manage receipts, invoicing, order acknowledgments and disputes from purchase orders. The supplier score also requires the **Manage supplier score** option of the Supplychain configuration, disabled by default. Installing Supplychain also installs the Accounting, Invoicing, Sale and Stock apps: see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies).
* Linking purchase quotations and orders to a business project, and business project invoicing, are part of business project management (Enterprise feature).

## Pages in this section

[Purchases app settingsSet up the Purchase app and its per-company configuration, including purchase units, order versions and supplier consultations.](https://docs.axelor.com/aos/en/aos/purchases/configuration)

[Supplier fileFill in the supplier record, its catalog and price lists, and follow the supplier's product quality, score and disputes.](https://docs.axelor.com/aos/en/aos/purchases/suppliers)

[Product fileFill in the Purchase/Costs tab of a product, such as the Purchasable box, purchase price, default supplier and costs.](https://docs.axelor.com/aos/en/aos/purchases/products-services)

[Internal Purchase RequestCreate an internal purchase request, have it accepted, then generate the matching purchase quotations.](https://docs.axelor.com/aos/en/aos/purchases/internal-purchase-requests)

[Purchase quotationsCreate a purchase quotation, fill in its lines and tabs, then finalize it or create a new version.](https://docs.axelor.com/aos/en/aos/purchases/purchase-quotations)

[Purchase orderValidate and track your purchase orders through receipt and invoicing, with order acknowledgments and supplier reminders.](https://docs.axelor.com/aos/en/aos/purchases/purchase-orders)

[Calls for tendersSend a call for tenders to several suppliers, import their answers and compare the offers received.](https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders)

[Supplier disputesOpen a supplier dispute, link the related documents, exchange with the supplier and follow the dispute until it is closed.](https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes)

[Supplier scoreRate your suppliers from 0 to 100 on delivery lead times, receipt compliance and quality, and follow the score history.](https://docs.axelor.com/aos/en/aos/purchases/supplier-score)

[Supplier price listConfigure price lists and supplier offers, apply them to purchase quotations and keep a history of their versions.](https://docs.axelor.com/aos/en/aos/purchases/price-lists)
