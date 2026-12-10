Source: https://docs.axelor.com/aos/en/aos/helpdesk/overview

Version: 10.0

Retrieved: 2026-12-08

# Helpdesk overview

The **Helpdesk** app lets you manage your customers' support requests as **tickets**. Each ticket describes a request (incident, question, change request…), is assigned to a user and follows a life cycle made of customizable statuses.

With the app, you can in particular:

* record tickets and link them to a customer, a contact and optionally a project;
* dispatch tickets between users and follow your team's tickets;
* follow the progress of tickets in a kanban board, a list or a calendar;
* define **SLA policies** (service level agreements) that automatically compute the processing deadline of tickets;
* measure the time spent on a ticket with a timer;
* monitor the support activity and SLA compliance in dashboards.

## Enable the app

**Access**: Application Config › Apps management

Install the **Helpdesk** app. The **Helpdesk** menu then appears in the main menu.

On installation, four ticket statuses are created: **New**, **In progress**, **Resolved** and **Closed**. They are linked to the app statuses described below. A **Ticket** sequence is also created to number tickets.

tip

From the app card, the **Import roles** button creates the roles *Helpdesk Read* (read only), *Helpdesk User* (creation and modification of tickets) and *Helpdesk Manager* (all rights, access to the Configuration menu). See [Roles](https://docs.axelor.com/aos/en/aos/admin/roles).

## Configure the app

**Access**: Application Config › Apps management › Helpdesk › Configure

The **App helpdesk** page contains the following options:

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Option Effect|  |  |  |  | | --- | --- | --- | --- | | **SLA** Enables service level agreements. The **Configuration › SLA policies** menu and the **Reportings › SLA** report appear. On tickets, the applicable SLA policy and the deadline are computed automatically.| **Manage Timer** Enables the timer on tickets, to precisely measure the time spent processing them. The **Timer** panel appears on the ticket form, and start and pause buttons appear in the ticket list. | | | | | |

The second part of the page links a ticket status to each step of the ticket life cycle:

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Role|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Default status** Status of tickets when they are created.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **On going status** Status applied by the **Start** button of the ticket.| **Resolved status** Status applied by the **Resolve** button of the ticket.| **Closed status** Status applied by the **Close** button of the ticket. | | | | | | | | | |

The statuses themselves are managed in **Helpdesk › Configuration › Ticket statuses** (see [Configuration](https://docs.axelor.com/aos/en/aos/helpdesk/configuration)).

caution

All four statuses must be filled in. If one of them is empty, creating a ticket or clicking the related button displays a message asking you to configure the missing status.

Helpdesk app configuration: SLA and Manage timer options, and the four reference statuses.

![Helpdesk app configuration: SLA and Manage timer options, and the four reference statuses.](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-app-config.png)

## Menus

The **Helpdesk** menu contains the following entries:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Menu Content|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Current tickets** Kanban board of tickets, one column per status.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **My tickets** Tickets assigned to the logged-in user.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **My team tickets** Tickets assigned to the members of the logged-in user's active team.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Not assigned tickets** Tickets that are not assigned to any user.|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Late tickets** Tickets whose deadline has passed.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **All tickets** All tickets.|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Reportings › Tickets** Dashboard of the number of created and resolved tickets.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Reportings › SLA** Dashboard of SLA policy compliance. Visible if the **SLA** option is enabled.| **Configuration › SLA policies** SLA policies. Visible if the **SLA** option is enabled.| **Configuration › Ticket statuses** Statuses of the ticket life cycle.|  |  | | --- | --- | | **Configuration › Ticket types** Ticket types (technical support, bug…). | | | | | | | | | | | | | | | | | | | | | | | |

To go further:

* [Configuration](https://docs.axelor.com/aos/en/aos/helpdesk/configuration): statuses, ticket types and SLA policies;
* [Tickets](https://docs.axelor.com/aos/en/aos/helpdesk/tickets): creating, processing and following tickets;
* [Reports](https://docs.axelor.com/aos/en/aos/helpdesk/reports): helpdesk dashboards.
