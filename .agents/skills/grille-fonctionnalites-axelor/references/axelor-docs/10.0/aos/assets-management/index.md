Source: https://docs.axelor.com/aos/en/aos/assets-management

Version: 10.0

Retrieved: 2026-12-08

# Assets management

**Assets management** lists the equipment installed at your customers' sites: hardware, software or any other item to follow. Equipment is linked to a customer, organised as a tree (a place or a piece of equipment can contain others) and classified by equipment family. Each piece of equipment details its products (equipment lines) with their quantity and tracking number, and can be covered by a customer contract.

Assets management is part of the **Intervention** app: equipment is used in [customer requests](https://docs.axelor.com/aos/en/aos/intervention/customer-requests) and [interventions](https://docs.axelor.com/aos/en/aos/intervention/interventions), and its family determines the questions of **By equipment family** ranges asked during the intervention. Park models generate the standard set of equipment of a customer in one go.

## Key concepts

* **Equipment**: item followed at a customer's site, of type **Place** or **Equipment**, possibly placed in a place or in another piece of equipment.
* **Equipment family**: classification of equipment, used to choose the questions of **By equipment family** ranges.
* **Equipment line**: product that makes up a piece of equipment, with its quantity and tracking number.
* **Park model**: standard set of equipment to generate for a customer.

## Before you start

* Install the **Intervention** app (**Application Config › Apps management**): it adds the **Assets management** menu. Through the Contract app it depends on, it also installs the **Accounting**, **Purchase**, **Sale** and **CRM** apps (see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* Create the equipment families in **Assets management › Configuration › Equipment families**.
* Customers and products come from the [Partner](https://docs.axelor.com/aos/en/aos/app-config/partners) and [Product](https://docs.axelor.com/aos/en/aos/app-config/products) files.

## Pages in this section

[Equipment and park modelsCreate the equipment installed at your customers' sites, its product lines and reusable park models.](https://docs.axelor.com/aos/en/aos/assets-management/assets-management)
