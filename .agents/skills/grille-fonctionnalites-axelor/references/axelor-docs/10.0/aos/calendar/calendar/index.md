Source: https://docs.axelor.com/aos/en/aos/calendar/calendar

Version: 10.0

Retrieved: 2026-12-08

# Events, synchronization and sharing

## Activate the calendar

Activate the calendar from the configuration of the Base app.

**Access**: Application Config → Apps management → Base, configure → Activate the Calendar option (Configuration tab, General configurations section)

The Calendar entry menu will then appear on the left.

Events are visible from the Calendar. Events can be created from different modules.

In the Calendar, navigate among the different views available (month / week / day).

1.1. Activate the calendar from the configuration of the Base app. Access: Application Config → Apps management → Base, configure → Activate the Calendar option (Configuration tab, General configurations section).

![1.1. Activate the calendar from the configuration of the Base app. Access: Application Config → Apps management → Base, configure → Activate the Calendar option (Configuration tab, General configurations section).](https://docs.axelor.com/aos/en/img/en/version-8.0/base/calendar/01Activate_calendar.PNG)

### View Events

If you wish to view an existing event, click on this event in the calendar and then click on "Edit."

**Edit an event**: if you wish to edit an event, click on the event in the Calendar, and then click on the pencil icon to edit it.

**Delete an event**: if you wish to delete an event, click on the event in the Calendar, and then click on the Delete icon to delete this event.

1.1. If you wish to view an existing event, click on this event in the calendar and then click on the pencil icon to Edit. To delete an existing event, click on Delete.

![1.1. If you wish to view an existing event, click on this event in the calendar and then click on the pencil icon to Edit. To delete an existing event, click on Delete.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/calendar/02Delete_modify_event.PNG)

### Create an Event from Calendar

Click on the day in the Calendar for which you wish to create an event. The event creation form will open.

1. Give a name to the event and then fill in the essential information, such as start and end dates. Add guests.
2. Fill in the description in the Description tab.
3. In the Organization tab, you can fill in geographical data (coordinates, an organizer, and to whom it's assigned to).
4. In the Information tab, fill in the fields "Type," "Visibility," "Availability," and "State." In the Type field, select the type of event (Event / Note / Call / Meeting / Task / Leave).

### Synchronize a Calendar

**Access**: Calendar → Configuration → My Calendars

1. If you wish to synchronize a calendar, do it in "My Calendars."
2. Fill in the essential information and define the owner.
3. Fill in the connection settings in the "Connection Settings" tab.
4. To synchronize your email calendar (Google), for example, with the Axelor Open Suite interface, you must configure this synchronization. You must fill in the fields as follows:

* **URL**: calendar.google.com (for GCAL).
* **Type**: the type of your external agenda, for example, GCAL for Google Calendar.
* **Enable SSL if needed**: the SSL protocol secures synchronization by encrypting the transport layer.
* **Advanced Synchronization**: it is very important to specify the type of event to synchronize. By specifying that it is a CRM synchronization, when a modification is made from the remote calendar, the CRM event will be modified not only in the remote calendar but also in the CRM module calendar.
* **Synchronization duration (week)**: the number of weeks before and after the synchronization date; only events from this period will be synchronized, and this choice can also impact synchronization processing time. It is not recommended to exceed 1 week for performance reasons.
* **Keep remote**: by checking this box, you prioritize the remote calendar when synchronizing the two calendars.
* **Identification**: before any identification, it is necessary to authorize the ERP to connect to your external account; for Google Calendar, simply check this box via the following link “[https://myaccount.google.com/lesssecureapps“](https://myaccount.google.com/lesssecureapps%E2%80%9C). Log in.

5. Click on the “Actions” button (you can find it at the top of the page): the Actions button allows you to Export / Import / Synchronize the calendar. Note that it is essential to fill in the fields in the "Connection Settings" tab if you wish to export / import / synchronize the calendar.
6. Existing events will be displayed in the Events table.

info

In the Events tab, you can click on the gear icon to Refresh or Export the list of events.

caution

Once synchronization is enabled, deleting any event from the tool will be reflected in the remote calendar.

### Share a Calendar

**Access**: Calendar → Configuration → My Calendars

1. While creating your calendar, click on the Sharing Settings tab.
2. Select a user with whom you wish to share the calendar by clicking on +.
3. Then, define the rights of this user i.e if he can only read the info or does he have a right to edit it (select “Read-only” or “Modification”).

info

View the calendars that are shared with you here: Calendar → Configuration → Shared with me.
