Source: https://docs.axelor.com/aos/en/aos/helpdesk/reports

Version: 10.0

Retrieved: 2026-12-08

# Helpdesk reports

The **Helpdesk › Reportings** menu offers two dashboards: one on the volume of processed tickets, the other on SLA policy compliance.

## Ticket dashboard

**Access**: Helpdesk › Reportings › Tickets

The **Ticket dashboard** contains three bar charts:

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Chart Tickets taken into account|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **My tickets** Tickets assigned to the logged-in user.|  |  |  |  | | --- | --- | --- | --- | | **My team tickets** Tickets assigned to the members of the logged-in user's active team.|  |  | | --- | --- | | **All tickets** All tickets. | | | | | | | |

Each chart compares two bars:

* **ALL**: number of tickets created over the period;
* **Resolved**: among these tickets, number of tickets that are in the resolved status defined in the app configuration.

The period is set with the **From Date** and **To Date** fields of each chart. By default, it covers the last month.

Access: Helpdesk › Reportings › Tickets. Tickets created and resolved over the period, for the user, the user's team and all tickets.

![Access: Helpdesk › Reportings › Tickets. Tickets created and resolved over the period, for the user, the user's team and all tickets.](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-ticket-dashboard.png)

## SLA dashboard

**Access**: Helpdesk › Reportings › SLA

This menu is visible when the **SLA** option is enabled in the app configuration.

The **SLA dashboard** measures the compliance with an SLA policy. A ticket is counted as **Solved** when it has reached the stage targeted by its policy no later than its deadline, and as **Unsolved** otherwise.

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Chart Content|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Percentage of tickets per SLA & per team** Pie chart of the tickets solved and unsolved on time for the selected policy. Only tickets assigned to users whose active team is the team of the policy are taken into account.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Percentage of tickets per SLA & per user** Same distribution for the tickets of the policy assigned to the selected user.|  |  |  |  | | --- | --- | --- | --- | | **Number of tickets per SLA & per team** Number of tickets solved and unsolved on time for the selected policy and its team, as bars.|  |  | | --- | --- | | **Number of tickets per SLA & per user** Same count for the selected user. | | | | | | | | | |

In each chart, first select the **SLA** to analyze. For the per-user charts, then select the **User**: the list offers the members of the policy's team.

Access: Helpdesk › Reportings › SLA. Charts by team for the selected SLA policy.

![Access: Helpdesk › Reportings › SLA. Charts by team for the selected SLA policy.](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-sla-dashboard.png)

## Distribution of tickets by type

**Access**: Helpdesk › Configuration › Ticket types › open a type

The form of a ticket type displays the list of tickets of this type and the **Percentage of repartition tickets per state** chart, which gives the share of these tickets in each status.

tip

As with the other dashboards of the application, you can rearrange the charts by drag and drop and export the data of a chart from its menu.
