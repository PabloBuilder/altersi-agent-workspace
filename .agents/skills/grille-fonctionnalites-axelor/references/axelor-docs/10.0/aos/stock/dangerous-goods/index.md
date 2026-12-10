Source: https://docs.axelor.com/aos/en/aos/stock/dangerous-goods

Version: 10.0

Retrieved: 2026-12-08

# Transporting hazardous products

## Introduction

To meet the specific requirements of companies handling hazardous products, Axelor has developed dedicated features to ensure optimal safety management when transporting these products.

The information from such an order will be reported at the order and logistics file level in order to ensure appropriate transportation conditions.

The chemical safety information of the product (CLP regulation, retention type, ICPE, hazard pictograms and phrases) is entered in the Safety tab of the product form: see [Chemical products safety](https://docs.axelor.com/aos/en/aos/quality/chemical-safety).

**Access**: Sales → Products & services → open a product file → open the Packing tab → ADR section

info

**ADR**: ADR regulations govern the road transport of various goods classified as dangerous. Any substance or product that could cause physical harm to people in the event of contact, as well as those that pose a risk to the environment in the event of accidental spillage, is considered dangerous.

1. **ADR**: check the ADR box when the product is dangerous.
2. **Limited quantity**: when it is necessary to indicate that this product must be transported in limited quantities, activate this option.
3. **UN code**: enter the UN code if the product has one.

info

**Access**: Application Config › Referential › Configuration › UN codes

4. **Packaging group**: enter the packaging group.
5. **Label number**: enter the label number (this label relates to the hazardous nature of the product).
6. **Hazard number**: enter the hazard identification number of the product (ADR hazard number).

1.1. Access : Sales → Products & services → open a product file → open the Packing tab → ADR section.

![1.1. Access : Sales → Products & services → open a product file → open the Packing tab → ADR section.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/hazard-products/01ADR.png)

caution

In order to display ADR information on a delivery note, you must enable the option. Enabling this option allows you to add an ADR column to the delivery note.

**Access**: Application config → Apps management → Stock → click on the Company file → section Stock move printing settings → Show ADR details

1.1. Access : Application config → Apps management → Stock → click on the Company file → section Stock move printing settings → Show ADR details.

![1.1. Access : Application config → Apps management → Stock → click on the Company file → section Stock move printing settings → Show ADR details.](https://docs.axelor.com/aos/en/img/en/version-8.5/stockEN/hazard-products/02StockPrintingSettings.png)
