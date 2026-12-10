Source: https://docs.axelor.com/aos/en/aos/messenger

Version: 10.0

Retrieved: 2026-12-08

# Messaging

The **Messaging** app is the internal messenger of Axelor Open Suite. It adds a discussion thread at the bottom of business records (quotations, invoices, leads, orders…): users exchange messages, attach files and see the change history of the record there. Discussions thus stay attached to the record they concern instead of being scattered across personal emails.

Each user can follow a record or add colleagues as followers. New messages are signaled by the notification icon and gathered in the inbox, from which you can reply directly. The notifications of the thread, that is the tracked changes (for example a status change), can also be sent by email to the followers; discussion messages stay in the application.

## Key concepts

* **Discussion thread**: messages and change history displayed at the bottom of a record's form.
* **Follower**: user who follows a record and receives its new messages.
* **Inbox**: messages from the discussion threads you follow (**Messaging › Inbox**).
* **Mailing list**: topic-based discussion thread that users follow to receive its messages (**Messaging › Mailing lists**).

## Before you start

* The **Messaging** option (enabled by default) of the Base app configuration (**Application Config › Apps management**, Base app, **Configuration** tab) displays the **Messaging** menu. The discussion thread of records works without it.
* To send notifications by email to followers, enable the **Activate sending email** and **Activate stream email sending** options (the latter is disabled by default), and configure a sending email account ([Base app configuration](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration)). Each follower must also keep the **Receive notifications by email** box of their preferences checked (checked by default) and choose the followed objects in the **Entities you wish to follow by email** field, empty by default.

## Pages in this section

[Discussions and inboxDiscuss records with colleagues, follow their activity, attach files and reply to messages from your inbox.](https://docs.axelor.com/aos/en/aos/messenger/messenger)
