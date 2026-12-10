Source: https://docs.axelor.com/aos/en/8.4/aos/stock/file_log

Version: 8.4

Retrieved: 2026-12-08

# Logistical forms

Logistical forms are located in the app. Logistical forms are used to manage the logistics of customer deliveries and prepare the packing list.

## Stock configuration by company

**Access** : Application configuration → Apps management → Stock management, configure → click on the company file to access stock configurations by company.

1. On the Stock configuration by company page, find the logistical forms section.
2. **Realize stock moves upon parcel/pallet collection** : activate the "Realize stock moves upon parcel/pallet collection" checkbox. This feature is used to automatically transfer Customer deliveries to "Realized" status (i.e. carried out) when a logistical form changes to "Collected" status. The "collected" status describes the physical takeover of the delivery by the carrier.

### Functional example

**Access** : Sales → Sales orders

1. In the example, the order has the status "Confirmed". It is associated with the customer 123 Services.
2. The order is for laser printers with a stock location in the main warehouse.
3. Click on the "Generate customer deliveries" button.
4. The stock move window for a customer delivery will open. For the moment, the status of this customer delivery is "Planned".
5. The next step is to create a logistical form.

## Create a logistical form

Usually, a logistical form has the following selectable fields when it is created:

* Company ;
* Collection date ;
* Customer delivery ;
* Stock location.

The logistical form has two tabs: the General tab and the Lines tab.

1. Open the logistical form (Stock management → Delivery → Logistical forms → **+** ).
2. Fill in the necessary information. For example, associate the customer who is being delivered with a sales order.
3. Select the stock location. In the example, it's the main warehouse.

### General tab

In the general tab, fill in all the information concerning the transport.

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

## Workflow

* On the logistical form in "Provision" status, the user can press the "Carrier validated" button, after completing all the necessary information. The status changes to "Carrier validated".
* Once the status "Carrier validated" has been reached, the user can return to the previous status by clicking on the "Back to provision" button. The user has the option of changing to "Collected" status via the "Collected" button.
* The status "Collected", if the "Realize stock moves upon parcel/pallet collection" feature is activated (Application config → Apps management → Stock, configure → click on the company file → in the company's stock configuration, activate the option). The "Collected" status means that the parcel has been collected by the carrier. The delivery note will then automatically change to "Completed" status, and the order status will change to "Completed" status.
