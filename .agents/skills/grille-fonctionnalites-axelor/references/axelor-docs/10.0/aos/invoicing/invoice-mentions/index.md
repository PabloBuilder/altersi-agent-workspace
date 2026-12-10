Source: https://docs.axelor.com/aos/en/aos/invoicing/invoice-mentions

Version: 10.0

Retrieved: 2026-12-08

# Statements on invoices

In AOS, you can activate various statements that can then be displayed on invoices.

**Access**: Application config → Apps management → Accounting, configure → click on the company to access the settings for that company → Invoicing tab → Printing settings box

For example, for the Accounting application, you will find the available statements in the company configurations, in the Invoicing tab, in the Printing settings section.

You will find the following statements in the Printing settings section:

* **Display mention 'no financial discount applied' on printing**: the statement “No discount will be granted for early payment.” is added to sale invoices addressed to a legal entity that do not benefit from any financial discount.
* **Display a statement depending on the items category on the print.**: this option displays the “Invoice product statements” table. For each invoice category (Goods invoice, Services invoice, Mixed invoice), enter the statement to display. For example, for a Goods invoice: “This invoice only includes deliveries of goods.”
* **Default invoice category**: category used when the invoice contains both storable products and services, or lines without a product.
* **Legal note on sale invoices**: legal statement printed on sale invoices, for example the fixed compensation for recovery costs.
* **Penalty rate note**: statement about late payment penalties. It is entered separately from the legal note.
* **Terms and Conditions** and **Client box in invoice**: texts included in the general information of the invoice.

### Invoice category

When the option “Display a statement depending on the items category on the print.” is enabled, the **Invoice category** field appears in the Content tab of standard invoices and balance invoices, once they are validated. It is computed automatically from the invoice lines:

* **Goods invoice**: all lines concern storable products;
* **Services invoice**: all lines concern services;
* In the other cases (products and services mixed, lines without a product), the **Default invoice category** of the configuration is applied.

The field can be modified until the invoice is ventilated. The statement matching the invoice category is then added to the invoice.

## Invoice note types

**Access**: Accounting → Configuration → Financial → Invoice note types

Each statement added to an invoice is linked to a note type, defined by a **Code** and a **Name**. The codes follow the standard list of note subject codes (UNTDID 4451) used by electronic invoicing.

AOS uses the following codes to generate invoice statements automatically:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Code Generated statement|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | AAB Legal notice of the invoice financial discount or, failing that, the “no financial discount applied” statement if the option is enabled|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | AAI Terms and Conditions, completed by the client box in invoice|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | ABL Legal information of the company (“Legal information” field of the company form)|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | PMT Legal note on sale invoices|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | PMD Penalty rate note|  |  |  |  | | --- | --- | --- | --- | | REG Legal form and capital of the company, and statement linked to the invoice category|  |  | | --- | --- | | SUR Comment to display on invoice | | | | | | | | | | | | | | | |

caution

For a statement to be generated, the matching note type must exist with the code given above. If the note type does not exist, the statement is not added to the invoice.

### Specific note of a bank details record

On a bank details record of the company, the **Specific note on invoice** field lets you enter a statement specific to this bank account. When this statement is filled in, the **Invoice note type** field becomes required: it defines the note type to use.

At ventilation, if the invoice uses these company bank details, the statement is added to the invoice note list with the selected type.

### Electronic invoices & statements

Electronic invoices (Enterprise feature) are generated in XML format.

In the XML file, you must list all the statements present in the invoice, each one with its type.

In order to meet this requirement, the statements are stored in a table at the invoice level.

1. Open an invoice (**access**: Invoicing → Cust. invoices).
2. Printouts: open the Printing tab.
3. **Invoice note list**: the Printing tab contains the Invoice note list. When a customer invoice or a customer credit note is ventilated, this table is filled in automatically with all the configured statements (see the code table above), for example the financial discount statement, the legal notes, the penalty rate note or the statement linked to the invoice category.

info

Only statements with content are added. You can also add a note manually in the table.

4. **Invoice note**: open the invoice note. You will be able to view the following information:

* **Note type**: invoice note type (code and name).
* **Note**: text of the statement.

1.1. Access : Invoicing → Cust. invoices. In the image : Printing tab and the “Invoice note list” table.

![1.1. Access : Invoicing → Cust. invoices. In the image : Printing tab and the “Invoice note list” table.](https://docs.axelor.com/aos/en/img/en/version-8.5/invoicingEN/ENmentions/ENPrinting-tab.png)

tip

The VAT exemption reason of the invoice lines is printed in the VAT summary of the invoice. See the [tax configuration](https://docs.axelor.com/aos/en/aos/accounting/taxes) to set it up.
