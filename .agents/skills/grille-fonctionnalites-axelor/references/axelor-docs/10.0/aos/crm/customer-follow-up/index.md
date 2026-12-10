Source: https://docs.axelor.com/aos/en/aos/crm/customer-follow-up

Version: 10.0

Retrieved: 2026-12-08

# Contacts

Manage your contacts from the CRM module.

**Access:** CRM → Customer follow-up → Contacts

### Form view

In the Contacts menu, select between several views: Cards view / Grid view / Form view.

**Access:** CRM → Customer follow-up → Contacts

1. Open a contact file.
2. Consult the various tabs at the bottom of the file. For example, in the ‘Contact details’ tab you will find the contact details. These details are inherited from the converted lead file.
3. **Sales order** : in the ‘Sales orders’ tab, find the sale quotations and sale orders attached to the contact's partner.
4. **Partners** : in the ‘Partners’ tab, find all attached partners.
5. **Roles table**: click on the magnifying glass icon and assign a role to the contact. Roles are used to categorize contacts within the same company. Roles are configured in CRM → Configuration → Roles. When the contact has a main company, this table can no longer be edited: the roles come from the main company (see [Contact companies](https://docs.axelor.com/aos/en/aos/crm/customer-follow-up#contact-companies)).
6. **Related contacts**: in this table, find related contacts. In other words, these are contacts who share the same email domain. For example, the contact file has ‘[l.michel@apollo.fr](mailto:l.michel@apollo.fr)’ as its email address. Related contacts will also be associated with the appollo.fr email domain. Consequently, contacts who are part of the same organisation, are grouped together in the ‘Related contacts’ table.
7. **Reference**: is the number of the partner. It can be found on the right in the Settings section on the right side of the page.
8. **Localization**: find ‘Localization’ field in the Settings section on the right side of the page. Localization corresponds to the selected country and its language. This field is very important because the selected language will be the language used for generating the various documents.

caution

For the moment, the only languages that can be used when generating documents, are English and French.

9. **Account owner**: the user in charge of this account who is going to carry out the monitoring (usually a salesperson). You can find it in the ‘Assigned to’ section on the right side of the page.
10. **Team**: associate the contact with a team. You can find it in the ‘Assigned to’ section on the right side of the page.
11. **Companies associated to**: associate the contact with one or more companies. You can find it in the ‘Assigned to’ section on the right side of the page.
12. **Tools: Customer recovery**: here you will find the customer payment reminders linked to your contact.
13. **Report: Envelope** allows you to print the address in order to send a letter to the contact.

## Contact companies

A contact can work for several partners of type Company, for example a consultant working for several customers. Each attachment is a link between the contact and a partner, with its own contact details.

### Companies list

On the contact record, the **Companies** list shows the partners the contact is linked to. For each link, you can enter:

* **Company**: the partner of type Company. Only partners attached to one of the contact's companies are offered, and a given partner can appear only once in the list;
* **Function** and **Function / Business card**: the contact's function at this partner;
* **Email**, **Phone number** and **Direct phone number**: the contact's details at this partner;
* **Roles**: the contact's roles at this partner;
* **Active**: untick this box when the contact no longer works for this partner. The link is kept for history, but the contact no longer appears in the **Contacts** list of the partner record.

The list is editable: you can enter the links directly in the table or open a link to complete it.

Links are also created from a partner record: when you add a contact to the **Contacts** section of the partner, a link is created for this partner; when you remove it, the link is deleted. See [Partners](https://docs.axelor.com/aos/en/aos/app-config/partners).

Contact record: the Companies list contains the two partners the contact is linked to, the filled star marks the main company.

![Contact record: the Companies list contains the two partners the contact is linked to, the filled star marks the main company.](https://docs.axelor.com/aos/en/img/en/version-9.2/crm/contact-liste-societes.png)

### Main company

Only one link can be marked as the main company. To choose the main company, click the **Main company** star on the line: the filled star shows the main company. An inactive link cannot be the main company; if you deactivate the link of the main company, the contact no longer has a main company.

The partner marked as main company is shown in the **Main company** field of the contact record, as read-only. The details of this link are copied to the contact record: the **Email**, **Fixed phone**, **Function**, **Function / Business card** fields and the **Roles** table can then no longer be edited on the record; change them on the main company link. When the contact has no main company, these fields are entered directly on the contact record.

A contact created from the **Contacts** section of a partner has this partner as its main company.

### Contacts with the same name

Since one contact can be linked to several partners, two contacts with exactly the same full name cannot be saved. On saving, a message shows the existing contact and its main company: add a link to the new partner on the existing contact record instead.

## Check and merge duplicate contacts

In list view, check and merge duplicates. It works in the same way as for lead files.

* **Check Duplicate**: with this button, check whether duplicates exist.
* **Merge duplicated**: with this button, merge duplicates.

1. Find a duplicate by clicking on ‘Check Duplicate’.
2. Select two contact files and click on ‘Merge duplicated’.
3. Then select which file will be the original in the ‘Merge duplicated’ window.
4. On this window, once you have selected the original, click on the ‘Merge duplicated’ button.
