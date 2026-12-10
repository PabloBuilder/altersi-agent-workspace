Source: https://docs.axelor.com/aos/en/aos/maintenance/configuration

Version: 10.0

Retrieved: 2026-12-08

# Maintenance configuration

The configuration menus are in **Maintenance › Configuration**. They give access to the maintenance categories and to the manufacturing objects used by maintenance: machines, maintenance processes (production processes) and bills of materials. The maintenance stock locations are set in the stock configuration.

## Maintenance categories

**Access**: Maintenance › Configuration › Maintenance Category

A maintenance category groups equipment of the same kind (electrical, mechanical, IT…). It only has a **Name** field, which is required.

The category is set on the maintenance equipment. It is shown on the equipment cards and on the cards of the maintenance request kanban.

## Machines

**Access**: Maintenance › Configuration › Machines

This menu opens the machines of the Manufacturing app. The form is the same as in manufacturing (see [Machines and work centers](https://docs.axelor.com/aos/en/aos/production/overview-work-centers)), with, at the bottom of the form, the list of the **maintenance requests** of the equipment linked to the machine.

Bottom of the machine form opened from the maintenance: list of the maintenance requests of the machine equipment.

![Bottom of the machine form opened from the maintenance: list of the maintenance requests of the machine equipment.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-machine-requests.png)

## Maintenance processes (production processes)

**Access**: Maintenance › Configuration › Production processes

A maintenance process (maintenance production process) describes the phases of an intervention: work centers, durations and order of the operations. It is used by maintenance orders. This menu only shows maintenance production processes; manufacturing production processes are not displayed, and vice versa.

On the **Maintenance process** form, fill in:

* **Label** and **Code**;
* **Machine**: specific machine the process applies to. Optional. When it is set, the machine type is taken from the machine and can no longer be modified;
* **Machine type**: required if no machine is set. Unlike manufacturing production processes, a maintenance process is not linked to a product;
* **Company** and, if workshop management is enabled, **Workshop**;
* the **Phases** tab: the phases of the intervention. They are set up like the phases of a manufacturing production process (see [Create a production process](https://docs.axelor.com/aos/en/aos/production/boms-processes)). The stock location of a new phase is taken from the process.

The **Details** tab sets the consumption of components and outsourcing:

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Production stock location** Stock location from which the components consumed by maintenance orders are taken. On creation, it takes the maintenance components stock location of the company's stock configuration.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Stock move realize order select** **On Start**: the components are consumed when the maintenance order starts. **On Finish**: they are consumed when the order is finished.| **Manage consumed products on phases** Tick the box to manage consumed components phase by phase instead of on the whole order.|  |  | | --- | --- | | **Operation Continuity** Requires the operations to be carried out in the order of their priority: an operation can only start once the previous mandatory operations are finished. | | | | | | | | | |

The **Outsourcing** section, visible if outsourcing is enabled in the Manufacturing app, contains the **Outsourced**, **Outsourcable** and **Subcontracting service** boxes, as well as the **Subcontractor**, the **Generate a purchase order on MO planning** box and the **Products for generated purchase order**. These fields work as on a manufacturing production process (see [Outsourcing](https://docs.axelor.com/aos/en/aos/production/outsourcing)).

The **Bills of material** tab lists the maintenance bills of materials that use the process.

The process follows the same status cycle as manufacturing production processes: **Draft**, **Validated**, **Applicable**, **Obsolete**, with the **Validate**, **Make it applicable**, **Make it obsolete** and **Back to draft** buttons. Only an **Applicable** process can be selected on a maintenance order.

The **Print** button prints the process with the company's maintenance production process print template (see *Print templates* below). If production process versioning is enabled in the Manufacturing app, the **Generate new version** button is also available.

Applicable maintenance process, with the machine, machine type, company and the Details tab.

![Applicable maintenance process, with the machine, machine type, company and the Details tab.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-prod-process.png)

## Maintenance bills of materials

**Access**: Maintenance › Configuration › Bills of materials

A maintenance bill of materials links a machine, or a machine type, to a maintenance process and to the list of components to consume during the intervention (spare parts, consumables…). It is the one selected on a maintenance order. This menu only shows maintenance bills of materials.

On the form, fill in:

* **Label**;
* **Company** and, if workshop management is enabled, **Workshop**;
* **Machine**: optional. When it is set, the machine type is taken from the machine and can no longer be modified;
* **Machine type**: required if no machine is set;
* **Maintenance process**: process of the same machine type, company and workshop.

The **Components** tab lists the components of the intervention, sorted by priority. For each line, fill in:

* **Product**: a semi-finished product or a component;
* **Bill of materials**: for a semi-finished product, its bill of materials;
* **Not manage stock**: tick the box to generate no stock move for this component;
* **Qty**, **Unit** and **Priority**.

The **Cost** tab computes the cost price of the bill of materials with the **Compute cost price** button. For a maintenance bill of materials, the computation only includes the components, valued at their cost price, labor and machines: there is no finished product. The **Note** tab holds a free comment.

The bill of materials follows the same statuses as the process (**Draft**, **Validated**, **Applicable**, **Obsolete**). Only an **Applicable** bill of materials can be selected on a maintenance order.

The **Print** button prints the bill of materials with the company's maintenance bill of materials template. If bill of materials versioning is enabled, the **Options › Generate new version** menu is available.

Maintenance bill of materials with the machine, the maintenance process and the components to consume.

![Maintenance bill of materials with the machine, the maintenance process and the components to consume.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-bom.png)

## Maintenance stock locations

**Access**: Application Config › Apps management › Stock, configure, then open the company configuration

Maintenance orders move the consumed components from a physical stock location to a maintenance virtual stock location. Two fields of the stock configuration define them:

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Section Description|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Maintenance virtual stock location** Virtual stock locations information Virtual stock location, usable on production, that receives the components consumed by maintenance orders.|  |  |  | | --- | --- | --- | | **Maintenance components stock location** Stock move information Physical stock location, usable on production, from which maintenance components are taken by default. It is taken on new maintenance processes. | | | | | | | | |

caution

Fill in these two stock locations before planning a maintenance order that consumes components: without them, the creation of stock moves is refused with a message stating the company to configure.

See also [Stock locations](https://docs.axelor.com/aos/en/aos/stock/stock-locations).

## Print templates

**Access**: Application Config › Apps management › Manufacturing, configure, then open the company configuration

In the **Printings** section of the production configuration, the Maintenance app adds three templates:

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Field Use|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Maintenance bill of materials template** Printing of a maintenance bill of materials.|  |  |  |  | | --- | --- | --- | --- | | **Maintenance manuf order template** Printing of a maintenance order.|  |  | | --- | --- | | **Maintenance prod process template** Printing of a maintenance production process. | | | | | | | |

These templates are provided with the initialization data. If the template is not set for the company, the related printing is refused.

## Equipment sequence

**Access**: Application Config › General data › Sequences

The reference of maintenance equipment is assigned on save from the **Maintenance** sequence (CM prefix by default). If this sequence does not exist, saving an equipment is refused.
