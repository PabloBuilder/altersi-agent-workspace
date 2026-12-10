Source: https://docs.axelor.com/aos/en/8.4/aos/invoicing/mentions

Version: 8.4

Retrieved: 2026-12-08

# Statements on invoices

In AOS, you can activate various statements that can then be displayed on invoices.

**Access**: Application config → Apps management → Accounting, configure → click on the company to access the settings for that company → Invoicing tab → Printing settings box

For example, for the Accounting application, you will find the available statements in the company configurations, in the Invoicing tab, in the Printing settings section.

You will find the following statements in the Printing settings section:

* Display the mention “no financial discount applied” on printing.
* Display a statement depending on the items category on the print.
* You will also find references to the products in the invoice (the type and reference must be filled in).

info

From version 8.5 onwards, you will be able to automatically retrieve not only the reference, but also the type and details of the reference.

caution

However, electronic invoices work differently.

### Electronic invoices & statements

Electronic invoices are generated in XML format.

In the XML file, you must list all the statements that will be present in the invoice.

In order to meet this requirement, AOS will offer a possibility to create a table at the invoice level.

1. Open an invoice (**access**: Invoicing → Customer invoice).
2. Printouts: open the Printouts tab.
3. **List of invoice statements**: the Printouts tab contains the List of invoice statements. This table automatically includes all references. For example, following the breakdown of an invoice with a discount, the reference to the discount will be automatically added to the “List of invoice statements” table.

info

Currently, the statement is only added automatically with the discount.

4. **Invoice statement**: open the invoice statement. You will be able to view the following information:

* **Type of statement/invoice statement**.
