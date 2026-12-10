Source: https://docs.axelor.com/aos/en/aos/helpdesk

Version: 10.0

Retrieved: 2026-12-08

# Helpdesk

The **Helpdesk** app handles your customers' support requests as tickets: incidents, questions or change requests. Each ticket is linked to a customer and a contact, possibly to a [project](https://docs.axelor.com/aos/en/aos/project/projects), assigned to a user, and follows a lifecycle made of customisable statuses, shown in a kanban board.

SLA policies set processing times per team, minimum priority and ticket type, and automatically compute the deadline of each ticket, in calendar days or working days. A timer measures the time spent on each ticket, and dashboards track the volume of tickets processed and SLA compliance per team and per user. A customer's tickets can also be viewed from their partner form.

## Key concepts

* **Ticket**: support request from a customer, numbered, assigned to a user and followed up until it is resolved.
* **Ticket status**: lifecycle step of a ticket. Four reference statuses are set in the app: the default status, applied when the ticket is created, then the three statuses applied by the **Start**, **Resolve** and **Close** buttons.
* **Ticket type**: classification of requests (technical support, bug…), also used to choose the SLA policy.
* **SLA policy**: processing target (status to reach within a time limit) applied to tickets according to team, type and **Minimum priority** (the policy applies to that priority and the higher ones). A criterion left empty applies to all tickets.
* **Team**: active team of the assigned user, which determines the SLA policy and the team tickets.

## Before you start

* Install the **Helpdesk** app (**Application Config › Apps management**) and choose its SLA and timer options (see [Helpdesk overview](https://docs.axelor.com/aos/en/aos/helpdesk/overview)).
* Import the Helpdesk roles and assign them to users (see [Role management](https://docs.axelor.com/aos/en/aos/admin/roles)).
* For SLA policies per team, fill in the users' active team (see [User management](https://docs.axelor.com/aos/en/aos/app-config/users) and [Teamwork](https://docs.axelor.com/aos/en/aos/teamwork/teamwork)).
* To count SLA deadlines in working days, fill in the company's **Weekly planning**; without it, deadlines are counted in calendar days.

## Pages in this section

[Helpdesk overviewInstall the Helpdesk app, choose its SLA and timer options and reference statuses, and find your way around its menus.](https://docs.axelor.com/aos/en/aos/helpdesk/overview)

[Helpdesk configurationConfigure the ticket statuses, ticket types and SLA policies that compute the deadline of tickets.](https://docs.axelor.com/aos/en/aos/helpdesk/configuration)

[TicketsCreate, assign and process Helpdesk tickets, and track the time spent and SLA deadlines.](https://docs.axelor.com/aos/en/aos/helpdesk/tickets)

[Helpdesk reportsMonitor support activity and SLA policy compliance with the Helpdesk ticket and SLA dashboards.](https://docs.axelor.com/aos/en/aos/helpdesk/reports)
