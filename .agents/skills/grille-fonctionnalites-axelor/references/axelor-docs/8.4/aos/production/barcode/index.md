Source: https://docs.axelor.com/aos/en/8.4/aos/production/barcode

Version: 8.4

Retrieved: 2026-12-08

# Barcode

## Configuration

**Access** : Application config → Apps management → Manufacturing, configure → in the Prinitng section, set the barcode type. Save the changes you have made.

This can be any type of barcode.

From now on, your manufacturing order printouts will have barcodes in the header and in the front line of your operations.

### Manufacturing order & barcode

**Access** : Manufacturing → Manufacturing orders → On the list of production orders, select a production order, then click **Print**.

* Once this configuration has been applied, you will be able to see barcodes printed on manufacturing orders (at the top right of the page).
* This barcode can be scanned using the mobile application. This gives direct access to the manufacturing order from the application.
* When the manufacturing order is printed, you will also find barcodes for each operation.

This means you can wait directly from the mobile application for a particular operation. At the same time, you can enter your own times and other information.

The display is automatic and depends on the type of barcode selected in the application configuration.

caution

Barcodes do not work for pre-generated manufacturing orders. Changing the configuration only affects future manufacturing orders.

In other words, the barcodes will not be generated for old orders because the configuration was not activated at that precise moment.
