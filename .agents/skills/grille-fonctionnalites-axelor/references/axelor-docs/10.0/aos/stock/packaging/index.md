Source: https://docs.axelor.com/aos/en/aos/stock/packaging

Version: 10.0

Retrieved: 2026-12-08

# Packaging

## Introduction

The “Packagings” menu (Stock management → Deliveries → Packagings) is available by default; no prior configuration is necessary.

In addition, the product sheets have a Packing tab and the sale orders a Packaging tab. The Packing tab is particularly useful when you are configuring the packaging itself.

### Configuring packaging

**Access**: Stock management → Deliveries → Packagings → Packing tab

1. Open a packaging sheet.
2. Enter the essential information.
3. **Packing**: open the Packing tab.
4. **This product is a packaging**: check the “This product is a packaging” option when it is packaging.
5. **Length/Width/Weight**: when you check the “This product is packaging” option, new fields become visible that allow you to enter the interior and exterior length/width, as well as the minimum and maximum weight. Depending on the product, the system can calculate the appropriate packaging for the product.
6. **Returnable**: indicate if the packaging is returnable and must be returned.
7. **Packaging level**: select from Box/Pallet/Container.

1.1. Access : Stock management → Deliveries → Packagings → Packing tab.

![1.1. Access : Stock management → Deliveries → Packagings → Packing tab.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/packingEN/01PackingTab.png)

## Customer order

caution

This packing list is an estimate of the final packing list. It therefore differs from the actual packing lists defined during shipment at the delivery note or logistics sheet level.

**Access**: Sales → Sale orders → Packaging tab

In order to estimate delivery costs, carry out the estimated packaging. The estimated delivery costs will depend on the packaging.

The estimated packaging is carried out once you have configured the order according to the configured packaging.

1. **Calculate estimated packaging**: you can carry out an estimated packaging on the sales order. Then proceed to the delivery step.
2. **Estimate packaging**: the Estimated packaging table will then be filled in.
3. **Delivery tab**: open the Delivery tab.
4. **Shipment mode**: select the shipping method. For example, home delivery.
5. **Carrier**: click on the “Carrier” button. In the pop-up window, select a carrier. The shipping rates will be applied there.

info

**Access**: Stock management → Configuration → Transport Rates

Here, you can apply the Transport Rates (which must be configured beforehand in the Stock management module). See the documentation on transport rates for more information.

6. **Generate the delivery note**: click on the “Generate delivery note” button to generate the delivery note.

info

The operator can then define how many pallets/boxes they want to use for the shipment.

1.1. Access : Sales → Sale orders → Packaging tab.

![1.1. Access : Sales → Sale orders → Packaging tab.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/packingEN/02TABPackaging.png)

## Logistical forms

**Access**: Stock management → Deliveries → Logistical forms

The logistical form is used to describe to the carrier the contents that will go into the truck (pallets/weight/number of pallets/height, etc.).

The Lines tab of the logistical form contains the Packagings and Stock move lines to package tables.

1. **Deliver to customer**: select the delivery customer.
2. **General**: enter the information in the General tab (carrier/freight forwarder/selection of carrier account, etc.).
3. **Lines**: open the Lines tab.
4. **Stock movement**: select the stock movement.
5. **Packagings**: a packing line will appear. For example, this line concerns 200 hard drives.
6. **Packaging**: added lines will allow order pickers to describe the packaging that is used. Click on **+** to add packaging. Select, for example, a pallet.

* **Add child packaging**: click on the round icon (on the right) to add new packaging or click directly under the packaging line (on the left, at the beginning of the line).

6. **Add packaging lines from selected stock movement lines**: click on the cog icon to open the “Add packaging lines from selected stock movement lines” window. From this window, you can select the stock movement lines in the corresponding table.
7. **Add packaging lines**: once you have selected the products you want to put in the package, click on the “Add packing lines” button.
8. **Packaging**: the packaging will be visible in the “Packaging” table (Lines tab) on the logistics sheet. If you click on a line, a sub-table “Packing lines” will open. The packing line contains information about the contents of the package, for example, 100 hard drives.
9. **Change allocated quantity**: in the packing lines, it is possible to modify the quantity. Click on a line in a “Stock move lines to package” table. For example, instead of 100 hard drives, you want to put only 50 hard drives in the box. As a result, the “Stock move lines to package” table will be updated. To reflect the fact that the order is incomplete, the line in the “Stock move lines to package” table changes color (**orange**).
10. **Remaining quantity to be packed**: The remaining quantity to be packed will be visible in the “Remaining quantity to be packed” column in the “Stock movement lines to be packed” table.
11. When you add another package (Package table) with the remaining products, the line in the “Stock move lines to package” table will be updated. Once the order is complete, the line changes color (**green**) to reflect this fact.

info

The modified packaging quantity can be seen in the General tab of the logistics sheet, in the “Gross weight” and “Net weight” fields.

The Stock Movement sheet (Carrier tab) also takes into account changed packaging quantities (number of packages, pallets, and gross weight). If the changes have been made but you cannot see them, remember to refresh the page.

12. **Print packing list**: on the logistics sheet, click on the ‘Print packing list’ button. The printout shows the package, the pallet, the weights, and the quantity.

info

**Set default packaging for each product**: open the Product sheet (Sales → Products & Services → Packing tab). In the **Product packaging** section, configure the default packaging for this product.

In order to configure the default packaging for a product, remember to configure the packaging beforehand. **Access**: Stock management → Deliveries → Packagings. It is always possible to create new packaging according to user needs.

**This product is packaging**: check the “This product is a packaging” option when it is packaging.

1.1. Access : Stock management → Deliveries → Logistical forms.

![1.1. Access : Stock management → Deliveries → Logistical forms.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/packingEN/03LogisticalForm.png)

## Multi-client logistical form

The “Multi-client logistical form” option is available in the stock configuration of the company.

**Access**: Application config → Apps management → Stock → click on the company file → in the “Stock move information” section, activate the “Multi-client logistical form” option.

1. **Multi-client logistical form**: once this option is activated, the customer field will disappear from the logistical file.
2. **Lines**: on the logistical file, open the Lines tab (**Access**: Stock management → Deliveries → Logistical forms).
3. **Stock move**: you can select several deliveries from different customers in the Stock move field.
4. **Print packing list**: when printing, multiple customers will be visible on the packing list.
