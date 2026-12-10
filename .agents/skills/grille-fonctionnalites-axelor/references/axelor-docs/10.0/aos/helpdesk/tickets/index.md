Source: https://docs.axelor.com/aos/en/aos/helpdesk/tickets

Version: 10.0

Retrieved: 2026-12-08

# Tickets

A ticket records a customer's support request. It is numbered automatically, assigned to a user, and goes through the life cycle statuses configured in the app (see [Configuration](https://docs.axelor.com/aos/en/aos/helpdesk/configuration)).

## Ticket lists

**Access**: Helpdesk › Current tickets, My tickets, My team tickets, Not assigned tickets, Late tickets or All tickets

Each menu shows a selection of tickets:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Menu Tickets displayed|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Current tickets** Tickets, shown in the kanban board to follow their processing.|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **My tickets** Tickets whose **Assigned to** field is the logged-in user.| **My team tickets** Tickets assigned to a user who has the same **active team** as the logged-in user.| **Not assigned tickets** Tickets whose **Assigned to** field is empty.| **Late tickets** Tickets finished after their deadline (end date later than the deadline), or tickets without an end date whose deadline has passed.|  |  | | --- | --- | | **All tickets** All tickets. | | | | | | | | | | | | | |

Tickets are displayed in three views:

* **Kanban** (default view): one column per status. Each card shows the number, the subject, a progress bar, the project and the ticket type. The color of the card depends on the ticket priority, and cards are sorted by priority. Drag a card to another column to change the ticket status.
* **List**: number, subject, type, dates, assigned user, priority, status and progress. Buttons on each line let you process the ticket without opening it (see [Process a ticket](https://docs.axelor.com/aos/en/aos/helpdesk/tickets#process-a-ticket)).
* **Calendar**: tickets are placed between their start date and their end date, with one color per assigned user.

Access: Helpdesk › Current tickets. Tickets kanban by status; the border color shows the priority.

![Access: Helpdesk › Current tickets. Tickets kanban by status; the border color shows the priority.](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-ticket-kanban.png)

## Create a ticket

**Access**: Helpdesk › All tickets › **+**

On creation, the ticket gets the default status defined in the app configuration, and its **Start date** is filled in with the current date and time. When it is saved, it receives a number (**Ticket N°**), for example TKT0001, assigned by the **Ticket** sequence.

### Header

* **Status**: status bar at the top of the form, read-only. The status changes with the ticket buttons (see below).
* **Progress (%)**: progress of the processing, from 0% to 100% in steps of 10%.
* **Subject**: required. Summary of the request.

When an SLA policy applies to the ticket, its name is displayed in a red badge at the top of the form, as long as the stage targeted by the policy has not been reached.

### Customer and project

* **Project**: project concerned by the request. When you select a project, the customer and the customer contact of the project are copied to the ticket.
* **Customer**: only customer partners can be selected. If the user creating the ticket is linked to a customer partner, this customer is proposed by default.
* **Customer contact**: the list is limited to the contacts of the selected customer.

The **Description** tab contains the detailed description of the request, in rich text.

### Characteristics panel

* **Ticket type**: type of the request (see [Ticket types](https://docs.axelor.com/aos/en/aos/helpdesk/configuration#ticket-types)).
* **Priority**: Low, Normal (default value), High or Urgent.
* **SLA Policy** and **Stage to reach**: visible when the **SLA** option is enabled. Read-only, they show the policy applied to the ticket and the status it must reach.
* **Deadline**: date by which the ticket must be processed. When the **SLA** option is enabled, it is computed from the SLA policy and cannot be changed. Otherwise, you enter it freely.

### Follow-up panel

* **Assigned to**: user processing the ticket. Their active team is used to determine the SLA policy of the ticket.
* **User in charge of the issue**: user responsible for the ticket, for example the support manager or the account manager.

### Dates panel

* **Start date**, **End date** and **Duration**: these three fields are linked. When you fill in two of them, the third one is computed. For example, when you enter a duration, the end date is computed from the start date.

Ticket in progress with its SLA policy, target status and deadline, and the Resolve and Close buttons.

![Ticket in progress with its SLA policy, target status and deadline, and the Resolve and Close buttons.](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-ticket-form.png)

The message thread at the bottom of the form lets you exchange messages and add followers to the ticket.

## Take charge of a ticket

To assign a ticket to yourself:

* from the list, click the **Take charge** button on the ticket line. The button does not appear if the ticket is already assigned to you;
* for several tickets, select them in the list then click **Assign to me** in the toolbar.

The **Assigned to** field of the tickets is then filled in with your user. You can also fill in this field directly on the ticket form.

## Process a ticket

The buttons of the ticket form move the ticket forward in its life cycle:

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Button Available Effect|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Start** As long as the ticket is neither in progress, resolved nor closed. The ticket moves to the on going status. The start date is updated with the current date and time. If the timer is enabled, it starts.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Resolve** As long as the ticket is neither resolved nor closed. The ticket moves to the resolved status and its progress to 100%. The end date is filled in with the current date and time and the duration is computed. The timer is stopped.|  |  |  | | --- | --- | --- | | **Close** As long as the ticket is not closed. The ticket moves to the closed status. The timer is stopped. | | | | | | | | | | | |

The statuses applied by these buttons are the ones chosen in the app configuration (**On going status**, **Resolved status**, **Closed status**).

In the ticket list, the same actions are available on each line with icons: start (if the timer is enabled), pause the timer, resolve and close. These buttons are inactive on closed tickets.

## Track time spent

This tracking is available when the **Manage Timer** option is enabled in the app configuration.

Once the ticket is saved, the **Timer** panel is displayed on the form. Each user has their own timer on the ticket. The timer is launched by the **Start** button of the ticket. As long as the ticket is in the on going status, the panel then offers the buttons:

* **Stop**: pauses the timer;
* **Start**: restarts the timer;
* **Cancel**: clears the time recorded by your timer.

The panel displays:

* **Total duration (Hours)**: total time recorded by the timers of all users on the ticket;
* **Real total duration (Hours)**: time spent retained for the ticket. When you resolve or close the ticket, this field is filled in with the timer duration if it is still zero. You can change it to correct the time spent.

In the ticket list, the start and pause icons let you start and stop the timer without opening the ticket.

## Follow the SLA deadline

When the **SLA** option is enabled, the SLA policy of the ticket and its deadline are recomputed each time the ticket is saved and when you change its type, its priority or the assigned user (see [SLA policies](https://docs.axelor.com/aos/en/aos/helpdesk/configuration#sla-policies)).

The ticket meets its policy when it reaches the **Stage to reach** no later than its **Deadline**. Tickets whose deadline has passed appear in the **Late tickets** menu.

## View the tickets of a customer

On a partner form, the **Tickets** tab lists the tickets for which it is the customer. You can search for a ticket there and open it.

tip

When you duplicate a ticket, the copy starts again from the default status, with no progress, and with the current date and time as start date. It receives a new number when it is saved.
