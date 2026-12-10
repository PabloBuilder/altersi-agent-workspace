Source: https://docs.axelor.com/aos/en/aos/maintenance/machine-unavailability

Version: 10.0

Retrieved: 2026-12-08

# Machines unavailable

**Access**: Maintenance › Machines unavailable

This menu shows a monthly calendar of the maintenance requests related to a machine. It shows at a glance which machines are, or will be, stopped for maintenance.

## Displayed requests

The calendar shows the maintenance requests:

* whose equipment is linked to a machine;
* at the **Planned**, **In progress** or **Completed** status. Canceled requests are not displayed.

Each event bears the name of the equipment. Its color depends on the request status. The calendar is read-only: click an event to view the request.

Monthly unavailability calendar: one color per request status (planned, in progress, completed).

![Monthly unavailability calendar: one color per request status (planned, in progress, completed).](https://docs.axelor.com/aos/en/img/en/version-9.1/maintenance/maintenance-machine-unavailability.png)

## Unavailability period

The displayed period is computed when the request is saved, depending on the action type:

|  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Action Start End|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Corrective** **Request date** Day after the completion date (**Done on**) or, if empty, the **Expected date**.| **Preventive** **Done on** or, if empty, the **Expected date** Same day as the start. | | | | | | | | |

A corrective request therefore covers the whole period between the report and the repair, whereas a preventive request only takes up the day of the intervention.

tip

Enter a realistic expected date on corrective requests: as long as the request is not completed, it sets the end of the unavailability in the calendar.

The same dates are used by the calendar view of the **Current requests**, **My Maintenance requests** and **Request history** menus, where events are colored by assigned user. See [Maintenance equipment and requests](https://docs.axelor.com/aos/en/aos/maintenance/maintenance-requests).
