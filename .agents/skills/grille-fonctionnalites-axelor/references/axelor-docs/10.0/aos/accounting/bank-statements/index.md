Source: https://docs.axelor.com/aos/en/aos/accounting/bank-statements

Version: 10.0

Retrieved: 2026-12-08

# Bank statements

## What is a bank statement?

**Access**: Accounting → Bank statements → Bank statements

A bank statement or account statement shows you all recorded transactions on your bank account and the account balance for a given period.

Statements are issued quarterly, monthly (most common), or daily, depending on the bank or the services subscribed to by the company.

Paper statements are becoming less common and are being replaced by e-statements.

A statement is structured as follows:

1. **Header**: contains the account holder's details and address
2. **Body**: this is a table listing all transactions with the opening balance for the period at the top and the balance after the list of transactions. You will find the following columns:

* Transaction date;
* Value date;
* Transaction description;
* Debit (for disbursements);
* Credit (for receipts).

3. Companies can subscribe to services from their bank to retrieve bank statements in electronic format (for the most commonly used formats in France):

* CFONB120 in text format.
* CAMT53 in XML format (ISO20022).

1.1. Access: Accounting → Bank statements → Bank statements.

![1.1. Access: Accounting → Bank statements → Bank statements.](https://docs.axelor.com/aos/en/img/en/version-8.5/treasuryEN/bank-statementEN/01BankStatement.png)

### Prerequisites for bank statements - Set up a bank account

**Access**: Application Config → Users/Companies → Companies → on a company file, open the Bank details tab

**The Bank details tab** on the company file allows you to activate the company's various bank accounts, including the default bank details.

caution

Note that when it comes to reconciliation, the bank details may indicate the associated accounting account and the journal (make sure you have created these items before configuring them so that you can link them).

1.1. Bank details tab. Access : Application Config → Users/Companies → Companies → on a company file, open the Bank details tab.

![1.1. Bank details tab. Access : Application Config → Users/Companies → Companies → on a company file, open the Bank details tab.](https://docs.axelor.com/aos/en/img/en/version-8.5/treasuryEN/bank-statementEN/02Bank-Details-tab.png)

### Bank statements

To access bank statements:

**Access**: Accounting → Bank statements → Bank statements

The Bank statements menu gives access to the list of bank statements: those you imported from a file, and those received automatically from your bank if AOS is connected to it through EBICS (Enterprise feature).

tip

**View bank statement lines**: click on this button in the Bank statements menu to display all bank statement lines.

1. From the list view, click on the **+** icon to create a new record, which will open with preloaded values.
2. To access the statement, click on the line and the statement will be displayed. The Start date and End date indicate the period covered by the statement.
3. **Status**: the “Status” column shows whether the statement is being created or imported.
4. A statement is made up of lines. From the list view, a button allows you to open the bank statement lines to perform searches.
5. Proceed to load the bank statement.

note

As a reminder, the bank account and associated statement lines are represented by the Bank details column.

### Load a bank statement

**Access**: Accounting → Bank statements → Bank statements

1. From the bank statement list view, click + and fill in the header fields.
2. **Import**: once the main fields have been filled in, the “Import” button will appear highlighted. Click on the button.

* Make sure that the uploaded file and the file format are compatible.
* The cfonb120 format allows you to upload .txt and .fdl extensions, although it is the encoding that is most important.
* The lines will then be imported. Check that the link to the bank account has been created correctly. If not, this will block future operations, including reconciliation.

### Printing the statement

**Print**: in the toolbar on the statement form view, the “Print” button allows you to print the statement.

You can also print bank statements from the statement line list view.

### Structure of bank statements

A statement consists of a header with a label, the file used to load the statement (and its format), a start date and end date corresponding to the transaction dates, and a status (by default “Received”, then “Imported” once the import is complete).

You will therefore find the following elements on the file: a header, lines, and a color legend for the lines.

For a statement in the CFONB120 format, the lines table shows the totals of the Debit, Credit and Amount remaining to reconcile columns at the bottom of the list.

caution

A statement can cover multiple bank accounts (see the Bank details column).

The blue lines are balance lines (no reconciliation required).

The red lines are transaction lines (lines to be reconciled).

### View bank balances and details

To access bank balances:

**Access**: Accounting → Bank statements → Bank details tree OR Application config → Users/Companies → Configuration → Bank details tree

The list view is as follows:

1. At the end of the line, the Balances are displayed with the date of the last balance update (which corresponds to the last statement import date).
2. Clicking on the Magnifying Glass icon at the end of the line will open the list of statement lines.
3. Clicking on the List icon at the end of the line will open the list of balances.

1.1. Bank details tree. Access: Accounting → Bank statements → Bank details tree OR Application config → Users/Companies → Configuration → Bank details tree.

![1.1. Bank details tree. Access: Accounting → Bank statements → Bank details tree OR Application config → Users/Companies → Configuration → Bank details tree.](https://docs.axelor.com/aos/en/img/en/version-8.5/treasuryEN/bank-statementEN/03Bank-details-tree.png)

## CAMT 053

### Introduction

**CAMT 053**: is a bank statement of financial accounts. It is an internationally standardized file (ISO 20022 standard) used between institutions for electronic data exchange. This file contains a set of accounting data, bringing together information on expenses, taxes, credits, and debits. CAMT 053 can be supplemented by CAMT 054.

### Download the CAMT 053 file

**Access**: Accounting → Bank Statements → Bank Statements

1. Create a new bank statement.
2. Enter the essential information: the description / dates / file format (e.g., camt 053).
3. **File**: select the file.
4. **Import**: click on the button to start the import.
5. **Bank statement lines**: the table of bank statement lines will then be filled in.
