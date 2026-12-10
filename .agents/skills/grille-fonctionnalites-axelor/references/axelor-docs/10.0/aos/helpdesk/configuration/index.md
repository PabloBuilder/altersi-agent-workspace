Source: https://docs.axelor.com/aos/en/aos/helpdesk/configuration

Version: 10.0

Retrieved: 2026-12-08

# Helpdesk configuration

The **Helpdesk › Configuration** menu gathers the reference data of the app: SLA policies, ticket statuses and ticket types. The activation of the app and its options are described in the [overview](https://docs.axelor.com/aos/en/aos/helpdesk/overview).

## Ticket statuses

**Access**: Helpdesk › Configuration › Ticket statuses

Statuses describe the steps of a ticket's life cycle. The **New**, **In progress**, **Resolved** and **Closed** statuses are created when the app is installed; you can rename them or add others.

On a status form, fill in:

* **Name**: label of the status, displayed on tickets.
* **Priority**: required. Progress rank of the status in the life cycle: the higher the value, the further the ticket has progressed. SLA policies rely on this value to know whether a ticket has reached the target stage. By default, priorities range from 1 (New) to 4 (Closed).

In the status list, drag the lines to set the display order of the statuses in the status bar at the top of the ticket form.

info

Four statuses play a specific role: the default status, the on going status, the resolved status and the closed status. They are chosen in the app configuration (**Application Config › Apps management › Helpdesk › Configure**) and are applied by the ticket buttons. The other statuses you create are not applied by any button: a ticket moves to one of them when you drag it to the matching kanban column.

## Ticket types

**Access**: Helpdesk › Configuration › Ticket types

Ticket types classify requests, for example: Technical support, Functional support, Bug, Updates. A type only has a **Name**.

Once the type is saved, its form displays:

* the **Tickets by ticket type** table, which lists the tickets of this type;
* the **Percentage of repartition tickets per state** chart, which gives the distribution by status of the tickets of this type.

The type of a ticket can also be used to choose the SLA policy applied to it (see below).

## SLA policies

**Access**: Helpdesk › Configuration › SLA policies

This menu is visible when the **SLA** option is enabled in the app configuration.

An SLA policy (Service Level Agreement) sets a processing target: moving a ticket to a given status within a given time. For example: "urgent tickets of the Support team must be resolved within 4 hours".

### Create an SLA policy

On the policy form, fill in:

1. **SLA policy name**: required. This name is displayed on the tickets the policy applies to.
2. **Apply on** part: the criteria that determine the tickets concerned. A criterion left empty applies to all values.

   * **Team**: active team of the user the ticket is assigned to;
   * **Minimum priority**: priority of the ticket (Low, Normal, High or Urgent). The policy applies to the tickets of this priority and of higher priorities;
   * **Ticket type**: type of the ticket.
3. **Target** part:

   * **Reach stage**: status the ticket must reach, for example Resolved;
   * **Reach in**: time allowed to reach this status, in **days** and **hours**;
   * **Working Days**: check this box to count the days of the time limit as working days (see below).
4. **Description** tab: free text, for example the commitments made to the customer.

SLA policy form: application criteria (team, priority, ticket type) and target (stage to reach and time limit).

![SLA policy form: application criteria (team, priority, ticket type) and target (stage to reach and time limit).](https://docs.axelor.com/aos/en/img/en/version-9.1/helpdesk/helpdesk-sla-form.png)

info

The team of a ticket is the **active team** of the user it is assigned to. It is set on the user form (see [Users](https://docs.axelor.com/aos/en/aos/app-config/users)). Teams are described in [Teamwork](https://docs.axelor.com/aos/en/aos/teamwork/teamwork).

### Choice of the policy applied to a ticket

The SLA policy of a ticket is determined automatically when the ticket is saved, and when you change its type, its priority or the assigned user.

1. The app keeps the policies whose every filled-in criterion (team, priority, ticket type) matches the ticket.
2. Among them, only the policies whose target stage has not yet been reached by the ticket are kept: the priority of the ticket status must be lower than the priority of the target stage.
3. The remaining policy is applied to the ticket. If several policies remain, only one is kept, in this order: the one with a team filled in, then the one with a ticket type filled in, then the one with the highest minimum priority (an empty minimum priority counts as the lowest), then the one whose target stage is the closest (status with the lowest priority), and finally the oldest one (smallest identifier).

You can therefore define several successive policies for the same scope, for example a pick-up policy (In progress stage within 2 hours) then a resolution policy (Resolved stage within 2 days). When the ticket reaches the stage of the first policy, the next one applies.

### Deadline computation

The deadline of the ticket is computed from its **Start date** and the time limit of the policy:

* **Working Days** unchecked: the deadline is the start date plus the number of days, then the number of hours of the time limit.
* **Working Days** checked: the days of the time limit are counted from the day after the start date, skipping the non-working days of the company's **Weekly planning** and the public holidays of its **Public Holiday Planning**. The hours of the time limit are then added. The company used is the active company of the assigned user, or failing that, that of the logged-in user. If this company has no weekly planning, the time limit is counted in calendar days.

For example, for a ticket started on Friday at 10:00 with a time limit of 2 days and 4 hours in working days (Monday to Friday planning), the deadline is the following Tuesday at 14:00.

When the **SLA** option is enabled, the deadline of tickets can no longer be changed manually. If no policy applies to a ticket, its deadline is cleared.

tip

A policy is **met** when the ticket reaches the target stage no later than its deadline. The **Reportings › SLA** dashboard shows the compliance rate of policies per team and per user (see [Reports](https://docs.axelor.com/aos/en/aos/helpdesk/reports)).
