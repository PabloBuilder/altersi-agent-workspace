Source: https://docs.axelor.com/aos/en/aos/maintenance/maintenance-orders

Version: 10.0

Retrieved: 2026-12-08

# Maintenance orders

A maintenance order organizes an intervention on a machine as operations planned on work centers. It works like a manufacturing order, but produces no finished product: it relies on a maintenance bill of materials and maintenance process, concerns a specific machine and consumes the components of the bill of materials (spare parts, consumables…).

**Access**: Maintenance › Maintenance order

The menu only shows maintenance orders; they do not appear among the manufacturing orders of the Manufacturing app.

## Prerequisites

* An **Applicable** maintenance bill of materials and maintenance process for the machine or its type (see [Configuration](https://docs.axelor.com/aos/en/aos/maintenance/configuration)).
* The **Maintenance virtual stock location** and the **Maintenance components stock location** filled in the company's stock configuration, if the order consumes components.

## Create a maintenance order

A maintenance order is created:

* from the **Maintenance › Maintenance order** menu, with the **+** button;
* from a maintenance request, in the **Maintenance order** field. The machine of the request, its type and the planned start date are then filled in automatically (see [Maintenance equipment and requests](https://docs.axelor.com/aos/en/aos/maintenance/maintenance-requests)).

On the form, fill in:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **MO** Order number, assigned on planning.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Priority** Priority of the order. In the list, rows are colored according to the priority.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Company** Company carrying out the maintenance.|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Workshop** Visible if workshop management is enabled in the Manufacturing app. Required in that case.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **BoM** **Applicable** maintenance bill of materials. Required. It fills in the machine type and the maintenance process.| **Maintenance process** **Applicable** maintenance process, offered from the bill of materials or the machine type.| **Outsourced** Visible if the process is outsourced or outsourcable. Taken from the process.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Subcontractor** Visible if the order is outsourced. Subcontracting partner.|  |  |  |  | | --- | --- | --- | --- | | **Machine type** Required. Taken from the bill of materials.|  |  | | --- | --- | | **Machine** Maintained machine, among the machines of the selected type. Required. | | | | | | | | | | | | | | | | | | | | | |

When the order is created from a maintenance request, the machine and the machine type cannot be modified and only the bills of materials and processes of the request's machine type are offered.

The **Pre-fill operations** button creates the operations from the phases of the process, before planning.

Maintenance order in Draft status, with the bill of materials, the process, the machine and the Plan button.

![Maintenance order in Draft status, with the bill of materials, the process, the machine and the Plan button.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-order-form.png)

## Plan the order

Click **Plan**. The order:

* gets its number;
* takes the operations from the phases of the process if they have not already been pre-filled;
* takes the components of the bill of materials into the list of products to consume;
* takes the current date and time as planned start date if none is set, and computes its planned end date from the planning of the operations;
* creates and plans the stock move of the components, from the components stock location to the maintenance virtual stock location;
* moves to the **Planned** status.

The source stock location of the components is the stock location of the phase, otherwise the **Production stock location** of the maintenance process, otherwise the maintenance components stock location of the stock configuration. When consumption is managed on phases, a stock move is created for each operation.

## Carry out the order

The buttons of the **Actions** panel move the order forward:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Button Starting status Effect|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Plan** Draft, Canceled Moves the order to the **Planned** status.| **Start** Planned Moves the order to the **In progress** status. If the process consumes components **On Start**, the component stock move is realized.| **Pause** In progress Moves the order to the **Standby** status.| **Resume** Standby Moves the order back to the **In progress** status.| **Consume in stock moves** In progress Realizes the component consumption stock moves without waiting for the end of the order.|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Finish** In progress Finishes the order (see below).|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Cancel** All except Canceled Cancels the order, with a cancel reason.|  |  |  | | --- | --- | --- | | **Outsource declaration** Outsourced order Records the shipment of materials to the subcontractor. | | | | | | | | | | | | | | | | | | | | | | | | | | |

When the order is finished:

* the operations that are not finished are started if needed, then finished automatically;
* the component consumption stock moves still to realize are realized. No finished product stock move is created;
* the cost price of the order is computed;
* the real end date is filled in and the order moves to the **Finished** status.

In the list of orders, buttons on each row let you start, pause, finish or cancel an order. The **Print** and **Plan** buttons of the toolbar apply to the selected orders.

Operations are carried out according to the same rules as for a manufacturing order. See [Manufacturing order](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders).

## Form tabs

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tab Content|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Maintenance operations** Operations of the order, taken from the phases of the process.|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Dates** **Planned dates** (start date, end date, total planned duration, total lead duration) and, once the order has started, **Real dates**. The cancel reason is displayed here for a canceled order.| **Stock moves** From the Planned status, when consumption is not managed on phases: the **Moves In** of components to the maintenance virtual stock location.| **Consumed products** From the Planned status, when consumption is not managed on phases: products to consume, real consumption lines, editable as long as the order is not finished, and gaps between planned and real. When consumption is managed on phases, consumptions are followed up on each operation.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Cost** From the In progress status: **Compute cost price** button, **Cost price** and cost sheets. The cost of a maintenance order includes the consumed components, valued at their cost price, labor and machines.| **Outsourcing** Visible if the order or one of its operations is outsourced: outsourcing purchase orders and outgoing outsource stock moves.|  |  |  |  | | --- | --- | --- | --- | | **Quality** Visible if the Quality app is installed: **Add a control entry** button and list of the control entries of the order.| **Note** Free comment. | | | | | | | | | | | | | | | | | |

Consumed products tab of a maintenance order in progress: products to consume, consumed products and differences.

![Consumed products tab of a maintenance order in progress: products to consume, consumed products and differences.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-order-consumed-products.png)

## Maintenance orders in the MRP

The components of maintenance orders are taken into account by the material requirements planning (MRP) through the **Need / Maintenance order** MRP type. The orders taken are those whose maintenance process **Production stock location** is among the MRP stock locations. The needs match the components of the order's planned consumption stock moves; they are dated on the planned start date of the order.

By default, only **Planned** and **In progress** maintenance orders are taken. The statuses taken into account are set on the MRP type form, in the **Statuses to take into account** field. See [MRP](https://docs.axelor.com/aos/en/aos/stock/mrp).

## Print

The **Reports** menu of the form offers:

* **Print**: prints the maintenance order with the company's maintenance order template. Available once the order is planned;
* **Print Production Process**: prints the maintenance process of the order.

Print templates are set in the company's production configuration (see [Configuration](https://docs.axelor.com/aos/en/aos/maintenance/configuration)).
