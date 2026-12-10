Source: https://docs.axelor.com/aos/en/aos/maintenance

Version: 10.0

Retrieved: 2026-12-08

# Maintenance

The **Maintenance** app is the computerized maintenance management system (CMMS) of Axelor Open Suite. It lists the equipment to maintain (production machines, tools, vehicles, buildings…) and records each intervention as a maintenance request: corrective when a breakdown occurs, preventive when the upkeep follows a frequency. It is intended for maintenance managers and technicians, and for production managers who need to know when machines are available.

The app relies on [Manufacturing](https://docs.axelor.com/aos/en/aos/production/overview-work-centers): machines, maintenance production processes and bills of materials are manufacturing objects, available in **Maintenance › Configuration** (**Machines**, **Production processes** and **Bills of materials** menus). Heavy interventions are carried out with maintenance orders, built like manufacturing orders: they consume components from the maintenance stock locations of the Stock app, can be outsourced and are taken into account by the material requirement planning. The requests of equipment linked to a machine feed the machine unavailability calendar.

## Key concepts

* **Maintenance equipment**: asset to maintain, linked or not to a machine, with its maintenance frequency.
* **Maintenance category**: group of equipment of the same kind (electrical, mechanical, IT…).
* **Maintenance request**: corrective or preventive intervention on an equipment, tracked from creation to completion.
* **Maintenance production process and bill of materials**: operations and components of an intervention on a machine or a machine type.
* **Maintenance order**: planned intervention on a machine, with its operations, consumed components and cost.
* **Machine unavailability**: calendar of the periods during which a machine is under maintenance.

## Before you start

* Install the **Maintenance** app (**Application Config › Apps management**). Installing it also installs the **Manufacturing** app, and through it Quality, Supplychain and Employees Management: see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies).
* Enter the maintenance stock locations in the Stock configuration of the company and the print templates in its Manufacturing configuration: see [Maintenance configuration](https://docs.axelor.com/aos/en/aos/maintenance/configuration).

## Pages in this section

[Maintenance: overviewInstall the Maintenance app, find your way around its menus and follow the typical flow from request to maintenance order.](https://docs.axelor.com/aos/en/aos/maintenance/overview)

[Maintenance configurationSet up maintenance categories, machines, maintenance processes and bills of materials, and maintenance stock locations.](https://docs.axelor.com/aos/en/aos/maintenance/configuration)

[Maintenance equipment and requestsCreate the equipment to maintain, track its corrective and preventive requests and generate periodic preventive requests.](https://docs.axelor.com/aos/en/aos/maintenance/maintenance-requests)

[Machines unavailableView in a calendar the periods when machines are unavailable because of corrective and preventive maintenance requests.](https://docs.axelor.com/aos/en/aos/maintenance/machine-unavailability)

[Maintenance ordersPlan and carry out machine maintenance orders, with component consumption, cost, outsourcing and quality control.](https://docs.axelor.com/aos/en/aos/maintenance/maintenance-orders)
