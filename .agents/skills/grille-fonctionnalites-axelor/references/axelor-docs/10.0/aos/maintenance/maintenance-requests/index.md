Source: https://docs.axelor.com/aos/en/aos/maintenance/maintenance-requests

Version: 10.0

Retrieved: 2026-12-08

# Maintenance equipment and requests

A **maintenance equipment** represents an asset to maintain: a production machine, a tool, a vehicle, a building… Each intervention on an equipment is recorded as a **maintenance request**, either corrective (repair after a breakdown) or preventive (planned upkeep).

## Maintenance equipment

**Access**: Maintenance › Equipement maintenances

The equipment is displayed as cards with its image, category and machine. A list view is also available.

### Create an equipment

On the form, fill in:

* **Image**: picture of the equipment;
* **Name**: name of the equipment, required;
* **Code**: assigned automatically on save from the Maintenance sequence. It cannot be modified;
* **Maintenance Category**;
* **Machine**: related production machine, if any. If the name is empty, it takes the name of the machine.

The **Maintenance periods** section states how often the equipment needs preventive upkeep. It is used by the preventive maintenance batch (see below). The **Generate request each** field is entered in:

* **Days**: interval between two preventive maintenances;
* **Hours of production**: only visible if a machine is set. Number of operating hours of the machine between two preventive maintenances.

Then complete:

* **Next maintenance date**: date of the next preventive maintenance. The preventive maintenance batch updates it for each generated request;
* **Create maintenance request** (visible if a machine is set): **First reached** or **All reached**, to specify how the periods in days and in hours of production are combined;
* **Operating hours ref. at last maintenance** (visible if a machine is set, read-only): operating hours of the machine recorded when the last preventive request was generated;
* **Maintenance Procedure**: operating procedure of the upkeep, as formatted text;
* **Maintenance File**: attached document (manual, drawing…).

At the bottom of the form, the **Maintenance Requests** list shows the requests of the equipment. You can create a request directly from it: the equipment and its machine are then filled in automatically.

Maintenance equipment form: machine, maintenance periods, procedure and maintenance requests.

![Maintenance equipment form: machine, maintenance periods, procedure and maintenance requests.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-equipment-form.png)

## Create a maintenance request

A request is created from one of the request menus, from an equipment form, or from the mobile app.

**Access**: Maintenance › Current requests › **+**

On the form, fill in:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Equipement maintenance** Related equipment. Required.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Machine** Machine of the equipment, filled in automatically. Cannot be modified.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Request date** Today's date by default. Required.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Request By** Logged-in user by default.|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Expected date** Date by which the intervention must be carried out. Required.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Assigned to** User in charge of the intervention. Logged-in user by default.|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Duration (Hours)** Estimated duration of the intervention.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Maintenance task** Description of the intervention, as formatted text.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Action** **Corrective** or **Preventive**.| **Maintenance order** Maintenance order linked to the request (see below).|  |  | | --- | --- | | **Done on** Completion date. It is filled in automatically when the request is completed. | | | | | | | | | | | | | | | | | | | | | | | |

Exchanges about the request take place in the message thread at the bottom of the form.

Preventive maintenance request in Planned status, with the Start and Cancel buttons.

![Preventive maintenance request in Planned status, with the Start and Cancel buttons.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-request-form.png)

### Link a maintenance order

When the intervention requires planned operations on a machine, link a maintenance order to the request. The **Maintenance order** field can be edited as soon as the equipment and the expected date are set. It only offers maintenance orders.

If you create the order from this field, it is prefilled with:

* the **Machine** of the request, which cannot be modified, and its **Machine type**;
* the **planned start date**: the completion date if set, otherwise the expected date.

See [Maintenance orders](https://docs.axelor.com/aos/en/aos/maintenance/maintenance-orders).

## Statuses and actions

A maintenance request goes through the following statuses:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Status Meaning Available action|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Planned** Request created, intervention to do. **Start** moves the request to **In progress**.| **In progress** Intervention started. **Complete** moves the request to **Completed** and fills in **Done on** with today's date.| **Completed** Intervention done. —|  |  |  | | --- | --- | --- | | **Canceled** Request abandoned. **Replan** moves the request back to **Planned**. | | | | | | | | | | | | | | |

The **Cancel** button is available at all statuses except **Canceled**.

A duplicated request always starts again at the **Planned** status.

## Generate preventive maintenance requests

Preventive requests can be created automatically from the maintenance periods of the equipment, by a production batch.

**Access**: Application Config › Batches › Production batches

1. Create a batch and select the **Generate preventive maintenance requests** action.
2. In the **Preventive maintenance batch** section, fill in the **Anticipation horizon (days)**: number of days before the next maintenance date at which the request is created. Leave 0 to create the request on the planned maintenance date.
3. Click **Generate preventive maintenance requests**.

Production batch with the Generate preventive maintenance requests action and the anticipation horizon.

![Production batch with the Generate preventive maintenance requests action and the anticipation horizon.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-preventive-batch.png)

### Processed equipment

The batch processes the equipment that has a period in **Days**, or a period in **Hours of production** and a machine. An equipment that already has a **Planned** or **In progress** preventive request is skipped: the batch does not create a second request as long as the previous one is not completed or canceled.

### Trigger conditions

For each equipment, the batch evaluates the periods that are filled in:

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Period Maintenance is due when…|  |  |  |  | | --- | --- | --- | --- | | **Days** Today's date reaches the **Next maintenance date**, minus the anticipation horizon. If the next date is not set: the number of days since the completion date of the last completed preventive request exceeds the period, or the equipment has never had a preventive maintenance yet.| **Hours of production** The operating hours of the machine (**Operating duration** of the machine form) have increased by at least the period since the **Operating hours ref. at last maintenance**. If there is no reference yet, maintenance is due as soon as the machine has operated. | | | | | |

When both periods are filled in, the **Create maintenance request** field of the equipment states whether one of them is enough (**First reached**, by default) or whether all of them must be reached (**All reached**).

### Created request

When maintenance is due, the batch creates a maintenance request:

* with the **Preventive** action, at the **Planned** status;
* with the next maintenance date of the equipment as **Expected date** or, if empty, today's date plus the period in days (today's date if there is only a period in hours);
* with today's date as **Request date** and the user running the batch as requester and assignee.

The batch then updates the equipment: the **Next maintenance date** moves forward by the period in days, and the **Operating hours ref. at last maintenance** takes the current operating hours of the machine.

At the end of the process, the batch report states the number of created requests and the number of errors.

tip

Run this batch regularly, for example every day through a scheduled job: preventive requests then appear automatically in **Current requests**, with the lead time set by the anticipation horizon.

## Follow up requests

### Current requests

**Access**: Maintenance › Current requests

This menu shows **Planned** and **In progress** requests. Three views are available:

* **Kanban**: one column per status. Drag a card to change its status or its order in the column. Each card shows the category, the equipment, the dates, the requester and the assignee. It is highlighted in red as long as the completion date is empty, then in green;
* **Calendar**: requests by month, colored by assigned user;
* **List**.

Access: Maintenance › Current requests. Kanban of the planned and in progress requests.

![Access: Maintenance › Current requests. Kanban of the planned and in progress requests.](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-requests-kanban.png)

### My maintenance requests

**Access**: Maintenance › My Maintenance requests

Same view as **Current requests**, limited to the requests assigned to the logged-in user.

### Request history

**Access**: Maintenance › Request history

This menu shows all maintenance requests, whatever their status, including completed and canceled requests. It opens as a list; the kanban and calendar views are also available.

### Requests of a machine

The requests of the equipment linked to a machine also appear at the bottom of the machine form (**Maintenance › Configuration › Machines**).
