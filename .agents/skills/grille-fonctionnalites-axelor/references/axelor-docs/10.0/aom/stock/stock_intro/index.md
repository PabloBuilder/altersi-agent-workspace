Source: https://docs.axelor.com/aos/en/aom/stock/stock_intro

Version: 10.0

Retrieved: 2026-12-08

# Stock

## Introduction

With the Stock module, you can:

* View products (to check stock levels);
* Correct stock levels;
* Track internal stock movements;
* Make and track customer deliveries;
* View supplier receipts;
* Carry out inventories.

## Stock Module Features

info

Starting with version 8.5, a few changes have been made to the Stock module:

1. **External stock**: management of external stock locations.
2. **Total weight**: addition of total weight to a stock movement line (in both the Card view and the detailed view).
3. **Carrier information**: addition of carrier information on customer deliveries.
4. **Editing movement descriptions**: it is now possible to edit the descriptions of movements and stock movement lines (internal/customer delivery/supplier arrival).
5. **Order line**: addition of the linked order line on customer delivery lines (on the Card view and the Detailed view).
6. **Bulk scanning**: management of bulk scanning when creating internal movements.

### Stock Module Settings

**Access**: Application config → Apps management → Axelor Mobile Settings → open the Stock tab

In the web application, open Axelor Mobile Settings. Click on the Stock tab to configure the Stock module.

In the Stock module settings, enable one or more options.

1. **Enable default stock location management**: the “Enable default stock location management” option allows you to manage the default stock location.
2. **Enable validation**: enable this option to perform validation. There are two possibilities:

* **On inventories**: if enabled, allows validation when performing inventory.
* **On stock corrections**: if enabled, allows validation when performing stock corrections.

3. **Enable line addition**: enable this option if you want to add lines. Lines can be added in two cases:

* **On customer deliveries**: if enabled, allows lines to be added when a customer order is delivered.
* **On supplier arrivals**: if enabled, allows lines to be added when supplier orders are received.

4. **Enable line verification**: enable line verification. There are four options:

* **On customer deliveries**: upon delivery of a customer order.
* **On internal moves**: during internal movements.
* **On supplier arrivals**: upon receipt of supplier orders.
* **On inventories**: when performing inventory.

### Product display

These are the same indicators as on AOS with a detailed view when clicked.

**Search bar**: when you are on the product page, you can search in the search bar by entering: the code / serial number / name.

**Stock location**: once you have found a product, you can use the filter on a stock location.

**See distribution by stock location**: click here to view the distribution by stock location.

**Product details**: click on the product to open the “Product details” page. Here, you can view the units and the type of stock unit (for purchase, sale, and stock). You can also view the Packaging and Description. Click on the “Variants” button to display all the variants available for this product.

### Stock corrections

**Access**: Stock → Stock correction

In the Stock module, you can always use the stock correction feature. Open the “Stock correction” menu.

To create a new stock correction:

1. **+**: Click on the **+** icon at the top right of the Stock Correction page to create a new correction.
2. **Validate/Save**: the Stock Correction page will open. Click on “Validate” to validate it (configurable from the web application settings). Then click on “Save.”

### Internal movements

In addition, it is possible to perform and track internal stock movements. Open the “Internal Movements” page.

1. **Search bar**: at the top of the page is the search bar (Ref), which allows you to search for the movement using its reference number.
2. **+**: if you want to create a new internal movement, click on the **+** icon.
3. **Internal move line**: when you open the internal move page, you will be able to search for the internal move line using the serial number / code / product name / sequence / serial number of the tracking number.
4. **Pencil icon**: click on the pencil icon on the internal movement form if you want to make a stock correction.

### Internal move: a functional example

**Access**: Stock → Internal move → click on **+** to create a new internal movement

Open the internal move form.

1. Select an origin location. For example, “Main warehouse.”
2. **x**: if you want to delete the line, click on the **x** icon.
3. **View all**: click on “View all.” Check or uncheck the included products.
4. **Add**: once you have added your first product, click on the “Add” button to add another product and continue on the internal movement page.
5. **Finish**: click on the “Finish” button to add the product and move on to the next step.
6. **Destination location**: next, select the destination location. You can always click on the “Add” button (to return to adding a line).
7. **Realize**: Click on the “Realize” button to execute the movement.

### Inventories

**Access**: Stock → Inventory

You can also view inventories. Open the “Inventory” menu.

1. **Search bar**: at the top, you will find the search bar. Search for the inventory using the reference number.
2. **Searching for a line**: on an inventory sheet, search for the line using the serial number/code/product name/sequence/tracking number serial number.
3. **+**: click on the **+** icon if you want to add a new inventory line (configurable from the web application settings).
