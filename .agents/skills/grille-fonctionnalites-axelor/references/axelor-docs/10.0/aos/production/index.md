Source: https://docs.axelor.com/aos/en/aos/production

Version: 10.0

Retrieved: 2026-12-08

# Manufacturing

The **Manufacturing** app covers computer-aided production management. It describes what you manufacture and how: **bills of materials** list the components and quantities of a product, and **production processes** chain the manufacturing phases carried out on **work centers** and machines. These data are used to create **manufacturing orders**, which plan the operations on the work centers, then record the consumptions, the time spent and the finished products. The manufacturing order also reserves its components when stock reservation is enabled, and its planning takes the other operations scheduled on the work centers into account only if the company capacity is finite.

Manufacturing needs come from sale orders (generation of production orders from the order), from the material requirement planning of the [Stock](https://docs.axelor.com/aos/en/aos/stock/mrp) app, from stock rules with the “Stock control” **Use Case** and the “Manufacturing order” **Refill type** (when the stock falls below the minimum, the Supplychain batch “Check stock compliance with stock rules” generates a production order), or from the sales and operations plan (S&OP) and the master production schedule (MPS). The stock moves of manufacturing orders update the stock, outsourced phases lead to purchase orders and cost calculation gives the cost price of manufactured products. Machines and production processes are also used by the [Maintenance](https://docs.axelor.com/aos/en/aos/maintenance/overview) app.

## Key concepts

* **Machine**: production equipment, with its stock location, costs and planning.
* **Work center**: resource (machine, labor or both) on which a phase is carried out, with its durations and costs.
* **Bill of materials**: list of the components needed to manufacture a product, general or personalized for an order.
* **Production process**: ordered sequence of the manufacturing phases of a product.
* **Production order**: group of manufacturing orders, generated from a sale order or by a stock rule, or created manually from the **Manufacturing › Production orders** menu (**Add Manuf. Order** button to add manufacturing orders to it).
* **Manufacturing order (MO)**: manufacturing of a product quantity, with its operations, consumed components and finished products.
* **Manufacturing operation**: execution of a phase of the production process in a manufacturing order, which the operator starts, pauses and finishes.
* **S&OP and MPS**: forecast production plans, per product category then per product.
* **Cost sheet**: computation of the cost price of a product from its bill of materials and production process, or of a manufacturing order (work in progress, partial end of production, end of production).
* **Final control of MOs**: check, when a manufacturing order is finished, that a compliant control entry exists, then printing of the conformity declaration. It is set in the Quality configuration of the company, **Final control of manufacturing orders** section (No check, Warning or Blocking): see [Final control and conformity declaration](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders#final-control-and-conformity-declaration).

## Before you start

* Install the **Manufacturing** app (**Application Config › Apps management**). It uses the products, stock locations and orders of the Stock and Supplychain apps. Installing it also installs the **Quality** app, and with it Supplychain and Employees Management: see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies).
* In the app configuration, enable the features you need: [outsourcing](https://docs.axelor.com/aos/en/aos/production/outsourcing), [configurators](https://docs.axelor.com/aos/en/aos/production/configurators), [workshops](https://docs.axelor.com/aos/en/aos/production/workshops), employee scheduling… The options are organized in tabs: **Main configurations**, **Production & manufacturing Orders**, **Bill of materials**, **Production process**, **Cost sheet** and **Printings**.
* Choose the capacity (**Infinite** by default) and scheduling in the Manufacturing configuration of the company: see [Capacity & scheduling](https://docs.axelor.com/aos/en/aos/production/capacity-scheduling). The company configurations are listed below the tabs of the app configuration, in the **Company configurations** section, with the **Generate production configurations** button.
* To reserve the components of manufacturing orders, enable the **Manage stock reservation** option of the Supplychain configuration, disabled by default: see [Allocations & reservations](https://docs.axelor.com/aos/en/aos/stock/allocations-reservations).
* Create the [machines and work centers](https://docs.axelor.com/aos/en/aos/production/overview-work-centers), then the [bills of materials and production processes](https://docs.axelor.com/aos/en/aos/production/boms-processes) of your products.

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business production (Business production module) links manufacturing to business projects and generates timesheet lines from manufacturing operations.

## Pages in this section

[Machines and work centersCreate machines and work centers, with their machine settings, human resources and work center groups.](https://docs.axelor.com/aos/en/aos/production/overview-work-centers)

[Bill of materials: create a product, a bill of materials and a production processCreate manufactured products, their general or personalized bills of materials and the production processes describing their phases.](https://docs.axelor.com/aos/en/aos/production/boms-processes)

[Manufacturing ordersPlan and track your manufacturing orders: generation from sale orders, resources, operation flow and final control.](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders)

[OutsourcingOutsource a production process or a phase, generate outsourcing purchase orders and declare deliveries to the subcontractor.](https://docs.axelor.com/aos/en/aos/production/outsourcing)

[Sales and Operations planning (S&OP) / Master manufacturing Schedule (MPS)Build the sales and operations plan per product category and the master production schedule from your forecasts.](https://docs.axelor.com/aos/en/aos/production/sop-mps)

[Cost calculationCompute the cost price of a manufactured product from its bill of materials and allocate indirect costs with cost groups.](https://docs.axelor.com/aos/en/aos/production/cost-calculations)

[Capacity & schedulingChoose finite or infinite capacity and earliest or latest scheduling to plan your manufacturing orders.](https://docs.axelor.com/aos/en/aos/production/capacity-scheduling)

[BarcodeAdd barcodes to manufacturing order and operation printouts so that they can be scanned from the mobile app.](https://docs.axelor.com/aos/en/aos/production/barcodes)

[ConfiguratorsSet up bill of materials and production process configurators, then add to a quotation a line generated from its attributes.](https://docs.axelor.com/aos/en/aos/production/configurators)

[Workshop managementEnable workshop management, set up your workshops and assign bills of materials, production processes and manufacturing orders to them.](https://docs.axelor.com/aos/en/aos/production/workshops)
