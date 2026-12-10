Source: https://docs.axelor.com/aos/en/aos/stock/shipping-rate-scales

Version: 10.0

Retrieved: 2026-12-08

# Managing transport rates

## Introduction

info

In order to be able to use the Transport rates feature, remember to enable it in the Base module.

**Access**: Application config → Apps management → Base, configure → Configuration tab, Pricings section → click on “Enable pricing scale”.

**Access**: Stock management → Configuration → Transport Rates

Transport rates are only associated with the Sales module. Note that transport rates are intrinsically linked to the Supply Chain module. Therefore, menu entries are available from the Stock management menu.

It is from the Stock management menu that the user will be able to create pricings and rules, as well as delivery methods.

At the same time, configure the products/shipping costs from the Sales module. From the Sales module, it is possible to modify an order and add lines containing shipping costs.

info

Remember to create the pricing rules (a result/classification rule).

For example: pricing lines can correspond to weight and price. Classification rules can then take the weight of the order into account.

Transportation rates can be found in the Stock management menu. For example:

* Delay pricing (i.e delivery time pricing);
* Pricing rules.

note

It is up to the user to choose a specific classification for delivery times/rates.

1.1. Access : Application config → Apps management → Base, configure → Configuration tab, Pricings section → click on “Enable pricing scale”.

![1.1. Access : Application config → Apps management → Base, configure → Configuration tab, Pricings section → click on “Enable pricing scale”.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/transport-rateEN/01ConfigPricingScale.png)

## Create a transport rate

Steps to follow:

* Create the rate rules. **Access**: Stock management → Configuration → Transport rates → Pricing rules.
* Configure the transport rates (the rate rules must be applied to them). **Access**: Stock management → Configuration → Transport rates → Pricing

### Configure a pricing rule

**Access**: Stock management → Configuration → Transport rates → Pricing Rules

On the pricing rule form, you can create a classification rule. For example, for order weight:

1. Enter the necessary information (name/company).
2. **Type**: select the type of rule (classification/result). For example, classification.
3. **Concerned model**: select a concerned model. For example, FreightCarrierPricing.
4. **Field type**: add a field type (integer/text/decimal). For example, decimal.
5. **Operator**: select an operator (< / = / >). For example, >.
6. **Scale**: set the scale. For example, 2.
7. **Formula**: enter the formula.

On the pricing rule sheet, you can create a result rule (for example, for rates based on order weight):

1. Enter the necessary information (name/company).
2. **Concerned model**: select a concerned model. For example, FreightCarrierPricing.
3. **Type**: select the type of rule (classification/result). For example, result.
4. **Formula**: enter the formula.
5. **Field to fill in**: fill in the field to be filled in. For example, pricingAmount. It’s a rule that allows you to store information from the calculation result in the Pricing Amount field. Different rates will be applied depending on the weight.

1.1. Create the rate rules. Access : Stock management → Configuration → Transport rates → Pricing rules.

![1.1. Create the rate rules. Access : Stock management → Configuration → Transport rates → Pricing rules.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/transport-rateEN/02PricingRule.png)

### Configure a transport rate

In the pricing file:

1. Enter the necessary information (name/company/start date/end date/etc.).
2. **Classification rules**: apply the classification rules, if necessary. For example, you can configure a classification rule for the weight of the order
3. **Result rules**: apply the result rules, if necessary.
4. **Pricing lines**: add the pricing lines. For example: if the order weight is 250.01 (it exceeds 250), then the delivery rate will be estimated at 5.25. If the order weight is 500.01, the delivery rate will be estimated at 7.35, etc.

## Create shipping costs

**Access**: Sales → Configuration → Shipping costs → **+**

Create a shipping cost product. A product created from this menu has the “Is shipping costs product” box checked and the “Service” type by default.

The new shipping cost product can then be entered on an order line.

Shipping costs are used in **Delivery Methods** (**access**: Stock management → Configuration → Shipment mode).

1. **Shipping costs**: on the shipment mode file, add a shipping cost product in the “Shipping costs” field that you configured beforehand.
2. **Carriage paid threshold**: it is important to respect the threshold. If you exceed the threshold, the shipping cost line will not be created.

info

If the shipping cost product is not entered, the shipping cost line will not be created.

1.1. Access : Sales → Configuration → Shipping costs → +. A product created from this menu has the “Is shipping costs product” box checked.

![1.1. Access : Sales → Configuration → Shipping costs → +. A product created from this menu has the “Is shipping costs product” box checked.](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/transport-rateEN/04ShippingProduct.png)

### Configure Freight carrier modes

**Access**: Stock management → Configuration → Freight carrier modes

1. **Freight carrier mode**: here, enter the title of the Freight carrier mode. For example, Colissimo.
2. **Freight carrier**: select a carrier. Carriers must be configured in advance in the “Freight carrier” menu (**access**: Stock management → Configuration → Freight carrier).
3. **Shipment mode**: select a shipment mode. Shipment modes must be configured in advance in the “Shipment mode” menu (**access**: Stock management → Configuration → Shipment Mode).
4. **Freight carrier pricing/Freight carrier delay**: on the freight carrier mode sheet, add links to the price lists (in this example, these are the “Carrier price” and “Carrier delivery time” fields). **Access**: Stock management→ Configuration → Freight carrier modes

info

You can create price lists based on the carrier. For example, create Colissimo price lists.

1.1. Configure Freight carrier modes. Access: Stock management → Configuration → Freight carrier modes

![1.1. Configure Freight carrier modes. Access: Stock management → Configuration → Freight carrier modes](https://docs.axelor.com/aos/en/img/en/version-8.5/salesEN/transport-rateEN/05ShipmentMode.png)

## Applying transport rates on customer quotes

**Access**: Sales → Sale quotations

1. Open a quote.
2. **Content-Order lines**: in the Content tab, add an order line by clicking **+**.
3. **Delivery - Shipping mode**: in the Delivery tab, select the shipping mode.
4. **Select freight carrier**: once the shipping method has been selected, the “Select freight carrier” button appears. This button only appears in edit mode. However, it is possible to do this manually by filling in the “Freight carrier mode” and ‘Carrier’ fields.

* When you click on the button, the “Transport rates” pop-up window appears. Select the carrier from the list displayed (the carrier must be configured beforehand).

info

Please note that in order to proceed with the configurations described above, it is necessary to configure the taxes beforehand.

6. **FDP**: when you return to the Content tab, a new FDP line will be visible in the “Detail Line” table. This is the Shipping Costs line.

note

When you select the freight carrier mode, the estimated delivery time is 3 days.

If the estimated shipping date is entered, the 3-day delivery time will be added to the date to give an estimated delivery date.

For example, if the shipping date is set for September 27, with a delivery time of 3 days, delivery will take place on September 30.

If the shipping date is not entered, there will be no delivery date.

**However, there might be an exception**: a pricing scale is applied. A shipping date is automatically entered. The estimated delivery date is also indicated.

If the user wishes to change the estimated delivery date manually, an error message will appear stating that the delivery date has been changed but the shipping date will not be changed. It should be noted that the shipping date cannot be changed despite the application of the pricing scale.
