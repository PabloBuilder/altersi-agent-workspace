Source: https://docs.axelor.com/aos/en/aos/purchases/purchase-orders

Version: 10.0

Retrieved: 2026-12-08

# Purchase order

**Access**: Purchases → Purchase orders OR validate a purchase quotation (Purchase quotation menu)

## Order list totals

In list view, the **Purchases › Purchase quotations**, **Purchases › Purchase orders** and **Purchases › Historical** menus display a summary bar:

* **Selected A.T.I.**: sum of the A.T.I. amounts of the checked quotations or orders;
* **Total A.T.I.**: sum of the A.T.I. amounts of all the quotations or orders matching the filters applied to the list.

Purchases › Purchase orders: two orders checked, the summary bar shows the Selected A.T.I. and the Total A.T.I. of the list.

![Purchases › Purchase orders: two orders checked, the summary bar shows the Selected A.T.I. and the Total A.T.I. of the list.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/purchase-orders-summary-bar.png)

## Validate an Order

As soon as the user validates a quotation, it becomes a purchase order. Consequently, a new Invoicing tab will appear, grouping all invoices, associated with this order.

info

If trading names management is enabled, the **Trading name** field remains editable as long as the order is in Draft status, even if it already contains lines. It can no longer be changed once the order is requested or validated.

You can:

* Either **generate Supplier arrival** (multiple delivery notes can be linked to the order if there is a partial delivery from Supplier → Generation of backorders).
* Or **generate a control invoice** (possibility of generating an invoice after the delivery notes are completed or directly from the Purchase order).

You can also:

* View the associated invoice by clicking the "Show invoice" button.
* Complete the order.
* Cancel the order.

Access : Purchases → Purchase orders OR validate a purchase quotation (Purchase quotation menu).

![Access : Purchases → Purchase orders OR validate a purchase quotation (Purchase quotation menu).](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/05PurchaseOrder.png)

## Modify a validated order

A validated purchase order can be modified if the **Allow validated order modification** option is enabled (**access**: Application Config › Apps Management › Purchase, configure).

1. **Edit order**: on the validated order, click this button. The "Order being edited" tag is displayed.
2. Modify the order lines, as for a sale order. You can add or delete lines and change their quantity. On a line that has not yet been received or invoiced, you can also change the product, the unit, the unit price, the taxes and the discount.
3. **Validate changes**: click this button to save the changes. The "Order being edited" tag disappears.

info

* A line linked to a realized arrival or to an invoice cannot be deleted, and its quantity cannot become lower than the quantity already invoiced.
* When you put the order in edit mode, its planned arrivals are canceled with the reason defined in the **Cancel reason on changing purchase order** field of the Supplychain app. When you validate the changes, the arrival is generated again if the **Generate supplier arrivals automatically** option is enabled; otherwise, generate it again from the order.

## Record purchase order acknowledgments (ARC)

When the supplier confirms the order, it sends an order acknowledgment (ARC) stating, for each line, the quantities and delivery dates it commits to. You can record these confirmations on the order lines.

**Access**: Purchases › Purchase orders › validated order › Content tab › order line › **Delivery** tab › **ARC** panel

The ARC panel appears once the order is validated. It can only be edited while the order is in Validated status.

An order line can have several acknowledgments, for example when the supplier announces a delivery in several shipments. For each acknowledgment, fill in:

* **ARC No.**: reference of the supplier's acknowledgment.
* **Reception Date**: date you received the acknowledgment.
* **Confirmed Qty**: quantity the supplier commits to deliver.
* **Confirmed Delivery Date**: delivery date announced by the supplier for this quantity.
* **Note**: free comment.

When you change the list of acknowledgments:

* the **Estimated receipt date** of the line takes the latest confirmed delivery date;
* if the sum of the confirmed quantities differs from the ordered quantity, a message tells you so.

The estimated receipt date of the line is used in particular by the on-time delivery rate of the [supplier score](https://docs.axelor.com/aos/en/aos/purchases/supplier-score) and by the [supplier reminders](https://docs.axelor.com/aos/en/aos/purchases/purchase-orders#send-reminders-to-suppliers-for-overdue-lines). In [cash forecasts](https://docs.axelor.com/aos/en/aos/cash-management/cash-forecasts), the amount of a line that has acknowledgments is spread over the confirmed delivery dates, pro rata of the confirmed quantities, after deducting the amount already invoiced.

Line of a validated purchase order, Delivery tab, ARC panel: two acknowledgments with their confirmed quantities and delivery dates.

![Line of a validated purchase order, Delivery tab, ARC panel: two acknowledgments with their confirmed quantities and delivery dates.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/purchase-order-line-arc.png)

## Apply pricing scales to lines

When pricing scales are enabled in the Base app, purchase pricing scales apply to purchase quotation and order lines: when you select a product on a line, the applicable pricing scales are computed. The calculation details are displayed in the **Price calculation details** field, in the Configuration panel of the line.

If the **Enable calculation of the entire quotation's prices** option of the Purchase app is enabled, the **Recompute prices** button is available on quotations in Draft status. It recomputes the price of all lines (pricing scales, if any, then the supplier's price lists) and saves the quotation.

Purchase pricing scales are configured from the Purchases › Configuration › Pricing menu (see [Pricing](https://docs.axelor.com/aos/en/aos/sales/pricing-scales)).

## Generate supplier arrival

Click on the "Generate supplier arrival" button on the right side of the screen. Once the document is generated, it will be visible from the Stocks app (Supplier Arrivals) or from the Delivery tab of the order.

**Access**: Stock management → Arrivals → Supplier Arrivals

In the header, you will find the information related to the partner, the company, or to which stock location the products will arrive.

You will also find the dates (the estimated date and the supplier's shipping date), a supplier shipping reference and the supplier delivery date (see [Supplier delivery date](https://docs.axelor.com/aos/en/aos/stock/stock-moves#supplier-delivery-date)).

The stock receipt lines resume the order lines (for example, 3 hard drives).

Here is some information about the different tabs present on this sheet:

* **Freight carrier tab**: enter the information about a shipment mode / freight carrier here.
* **Note tab**: in this tab, you will find the notes retrieved from the order.
* **Links tab**: here you will find the link with the original order. You will also find the associated invoices and return notes ("reversions").
* **Dates tab**: the move date corresponds to the date of the stock movement.
* **Configuration tab**: here you can select the print settings and activate backorder management and return management.

Once the order is received, the delivery note can be changed to "Completed" status. The items then enter the company's stock.

Click on the Generate supplier arrival button on the right side of the screen. Once the document is generated, it will be visible from the Stocks app (Supplier Arrivals) or from the Delivery tab of the order.

![Click on the Generate supplier arrival button on the right side of the screen. Once the document is generated, it will be visible from the Stocks app (Supplier Arrivals) or from the Delivery tab of the order.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/06GenerateBR.png)

## Complete a Supplier arrival

Once you have clicked on the "Generate supplier arrival" button, a Stock Move page will open.

1. **Realize**: click the "Realize" button in order to complete a supplier arrival.
2. **Realized Status**: the initial delivery note (stock movement sheet) will change to "Realized" status.
3. In the Links tab, find the file of purchase order. Clik on it. If you return to the order sheet and refresh the page, in the Delivery tab, in the "Stock Move" table, you will see a new delivery note line.
4. Click on the delivery note line to view more information.

info

If the order was partially fulfilled, the supplier order file will have a "Partially received" label.

5. On the delivery note file (Stock Movement file), you will be able to generate an invoice or generate a return note ("reversion note").

Once you have clicked on the Generate supplier arrival button, a Stock Move page will open. Click the Realize button in order to complete a supplier arrival.

![Once you have clicked on the Generate supplier arrival button, a Stock Move page will open. Click the Realize button in order to complete a supplier arrival.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/07RealizeButton.png)

## Send reminders to suppliers for overdue lines

You can send suppliers a reminder email listing their overdue purchase order lines. A line is overdue when:

* its order is in Validated status;
* its **Estimated receipt date** is past;
* its received quantity is lower than the ordered quantity.

Title lines are never reminded.

### Configure the reminder templates

**Access**: Application config › Apps management › Purchase, configure › company record › **Supplier reminder** panel

In the **Supplier reminder email templates** field, select one or more email templates on the Partner model, usually one per localization. For each supplier, the template used is:

1. the one whose localizations contain the supplier localization;
2. otherwise, the one whose localizations contain the company localization;
3. otherwise, the single template of the list.

If no template matches, the reminder is not sent and a message states that no template is configured for the company.

The template receives the list of the supplier's overdue lines, with, for each line, the quantity remaining to be received and the number of days overdue. The demo data provide a sample template, **Supplier reminder for overdue purchase order lines**, which presents these lines as a table.

### Send a reminder from an order or from order lines

* **From an order**: on a validated order, click **Tools › Send supplier reminder**. The overdue lines of the order are reminded.
* **From the order lines list**: from the purchase orders list, click **Tools › See purchase order lines**, select lines, then click **Tools › Send supplier reminder**. Among the selected lines, only the overdue ones are reminded, with one email per supplier and per company.

The email is sent directly to the supplier's email address and linked to the related orders. If the supplier has no email address, the reminder is refused. If no line is overdue, a message tells you so.

### Send reminders automatically with the purchase batch

**Access**: Application config › Batches › Purchase batches

1. Create a batch with the **Supplier reminder for overdue lines** action.
2. Fill in the **Code**, the **Company** and, if needed, the **Fetch limit**.
3. Click **Supplier reminder batch**.

The batch sends an email to each supplier of the company that has at least one overdue line and an email address, with all its overdue lines. The batch report gives the number of emails sent and of anomalies, and the emails sent are linked to the batch.

To send the reminders every day, use the **Supplier reminder for overdue purchase order lines** schedule (**Administration › Job management › All schedules**). Inactive by default, it is set to run every day at 8 a.m. and runs the purchase batch whose code is `P_SUP_REM`. Create the batch with this code before activating the schedule (see [Management of schedules](https://docs.axelor.com/aos/en/aos/admin/schedulers-modules-help)).

Purchase batch with the Supplier reminder for overdue lines action, the P\_SUP\_REM code and the Supplier reminder batch button.

![Purchase batch with the Supplier reminder for overdue lines action, the P_SUP_REM code and the Supplier reminder batch button.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/purchase-batch-supplier-reminder.png)

## Invoice an Order

The "Generate control invoice" button offers three billing options:

1. **Invoice all** : invoice the entire order.
2. **Invoice partially stock move** : partially invoice the order (by selecting order lines).
3. Invoice according to a schedule (predefined in the Timetable tab of the order).

It is also possible to invoice an order either following a delivery by generating an invoice from the delivery note or from business project invoicing (Enterprise feature).

tip

It is also possible to invoice multiple delivery notes from the Purchases app menu → Mass Suppl. Stock Move Invoicing.

Select the delivery notes you want to invoice in bulk.

Then, either click **Generate a single invoice** if the supplier is identical, or click "Generate one invoice per incoming stock move."

4. Once the invoice is generated, it is in pro-forma status and can still be modified. It is a control invoice that must be verified once the supplier's invoice is received.
5. To validate the invoice, you must enter the "Supplier Invoice Number" and the "Supporting Document Date."
6. Once Ventilated, it can no longer be modified and will be sent to accounting. You can then record a payment.

info

Following the generation of the invoice, return to the supplier's file.

Click on the Invoicing tab. In this tab, you will find the generated invoice associated with the delivery.

## Supplier Consultation

Activate the "Manage supplier consultations" configuration (**access**: Application Config → Apps Management → Purchase, configure → activate the "Manage supplier consultations" option).

tip

To manage supplier consultations, the product must have several associated suppliers.

From the Purchases menu → Purchase quotations → create a new quotation by clicking **+**.

1. Define a default supplier.
2. Add a detail line with the desired product subject to a supplier consultation.
3. **PO management** : a new tab "PO management" becomes available following the activation of the "Supplier Consultation Management" configuration. **Purchase Order** box is visible in the "PO Management" tab. This box must be checked if the current order is the initial order. If there is already a parent order, just enter it in the **"Initial Purchase Order"** field.

The first step is to generate all requests to suppliers.

From the product detail line in the Content tab, you can access purchase requests and the associated manual workflow.

The consultation includes:

* A set of information about the supplier (product quantity available, unit price, estimated delivery date, etc.).
* Information about the initial quotation.
* Buttons allowing progression through the workflow.

4. **Select**: once the supplier is selected, based on supplier feedback, accept or reject or cancel the requests, then select the chosen supplier.
5. **Generate supplier orders**: once these actions are completed, return to the "PO Management" tab of the quotation and click on the "Generate supplier Purchase orders" button.
6. **Show suppliers purchase orders**: you can then consult the generated quotation orders from the "Show supplier purchase orders" button.

Activate the Manage supplier consultations configuration (\*\*access\*\*: Application Config → Apps Management → Purchase, configure → activate the Manage supplier consultations option). To manage supplier consultations, the product must have several associated suppliers.

![Activate the Manage supplier consultations configuration (**access**: Application Config → Apps Management → Purchase, configure → activate the Manage supplier consultations option). To manage supplier consultations, the product must have several associated suppliers.](https://docs.axelor.com/aos/en/img/en/version-8.5/purchasesEN/purchase-orderEN/08ManageSupplierConsultations.png)

## Calls for tenders

When a product can be bought from several suppliers, you can issue a call for tenders in order to compare the prices and delivery times offered, then generate the purchase order for the selected supplier. The **Purchases → Call for tenders** menu appears when the “Manage call for tender” option is enabled in the Purchases app (**Access**: Application config → Apps management → Purchases).

Creating a call for tenders, sending requests to suppliers and generating purchase orders are described on the [Calls for tenders](https://docs.axelor.com/aos/en/aos/purchases/call-for-tenders) page.
