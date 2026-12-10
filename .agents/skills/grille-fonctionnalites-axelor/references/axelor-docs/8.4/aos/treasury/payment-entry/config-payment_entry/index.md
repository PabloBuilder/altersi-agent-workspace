Source: https://docs.axelor.com/aos/en/8.4/aos/treasury/payment-entry/config-payment_entry

Version: 8.4

Retrieved: 2026-12-08

# Payment entries

## Payment-related settings

Remember to enable the feature of Payment assistant in the Accounting app for suppliers and customers.

**Access**: Application config → Apps management → Accounting, configure → enable “Payment vouchers on customer invoice” and “Payment vouchers on supplier invoice”

caution

Payment Assistant is referred to as “Payment voucher” in the settings of the Accounting application.

### Settings per company

**Access**: Application config → Users / Company → Company → click on the Account configuration

You will then be taken to the accounting settings page.

**Default payment modes / condition**: here, in the Accounting tab of the company account configuration, the application allows you to define following payment modes & a payment condition (these settings can be found at the bottom of the page):

* Default incoming payment mode;
* Default outgoing payment mode;
* Default payment condition.

These settings will be assigned by default to the Partner records when they are created (if the Partner is associated with the company).

### Application config - Bank payment

**Access**: Application config → Apps management → Bank payment, configure

Here you will find the settings form for managing the different payment methods and associated bank orders in AOS (see documentation on bank orders):

* Direct debit;
* Transfer (SEPA and International);
* Interbank transfer (cash);
* Commercial paper (LCR);
* The “Editor” option allows you to enable or disable the integrated form view for transfer lines. This facilitates data entry but is not suitable for large bank orders.

### Company settings - Bank accounts (bank details)

**Access**: Application config → User/Company → Company → open a Company file → Bank details tab

**Bank details**: the Bank details tab on the company file allows you to activate the company's various bank accounts, including the default bank details.

The bank details are important for configuring payment methods.

For example, the linked accounting account and journal can be specified on the bank details.

caution

Please note that these elements (the journal and the accounting account) must be created beforehand in order to be linked.

## Payment-related settings

### Payment modes

The different payment modes can be configured via the menu:

**Access**: Accounting → Configuration → Payments → Payment modes

A payment mode is defined by:

* A label (translatable) and a Code;
* A type: has a significant impact on the rest of the configurations. Select from : Transfer, Check, Cash, Direct debit, Credit card, Cash, Bills, Web, TIP, TIP + Check;
* A direction In / Out: Incoming (collection) or Outgoing (disbursement).

### The General accounting config tab

On the payment mode file, the General accounting config tab contains additional settings:

1. **Move generation trigger settings**: parameter for triggering the generation of accounting entries (moves in AOS):

* **None**: no entries will be generated (but not effective everywhere)
* **Immediate**: immediate generation of payment entries

2. If bank orders are enabled and if the type of transfer/direct debit is:

* Confirmation of bank orders.
* Execution of bank orders.
* For incoming checks: Value for collection (see cheque deposit)

3. A table of accounting configurations allows each company and the associated bank account to configure:

* An accounting journal (even if it can be taken from the bank account details);
* A payment account (cash account);
* A sequence, but only used for generating payment assistants ;
* Depending on the payment methods, you will find an email template for payment
  notifications (direct debit, transfer, etc.);
* Depending on the payment methods, you will find an interbank code corresponding to the transaction performed (for bank reconciliation).

### Bank order settings tab

For the types below (provided they have been enabled in the Bank payment app), a Bank order settings tab allows you to configure the following uses. In other words, define here for which payment types the bank orders will be generated. You can configure the following fields:

1. Outgoing transfer.
2. Incoming direct debit.
3. Incoming bills.
4. **Generate bank orders**: on the payment mode file, the “Generate bank orders” box must be checked for a payment mode to generate bank orders. Once checked, several other options are displayed:

* **Auto-confirm bank orders**: change to “Confirmed” status without user confirmation.
* **Consolidate bank orders by partner**: allows you to consolidate bank order lines for the same third party in order to limit the number of transactions.

5. **Bank order type**: you can choose from the AOS bank order types.

* SEPA transfer;
* International transfer;
* National cash transfer;
* International cash transfers.

6. **Bank order export folder**: folder on the server, normally indicates the value “/tmp/”.
7. **File format**: the choice of format depends on the selected type of bank order and allows you to select a record from the list of available formats.

## Payment settings - Partners

**Access**: Application config → Referential → Partners

**Invoicing/Payment tab & Accounting situation tab**: the settings associated with cash flow information on Partner records are stored on the “Invoicing/Payment” tab and also on the “Accounting situation” tab (payment modes and payment conditions are automatically taken from the Company Accounting Configuration):

1. Outgoing payment method.
2. Incoming payment method.
3. Payment terms.
4. Bank details.
5. SEPA direct debit.

The tab also contains following information:

* **Bank account details**: a statement is defined by: the name of the account holder, according to the bank's settings (BIC), the IBAN or BBAN, the address associated with the BIC, an internal identification label, and a setting to indicate the default bank account details.
* **RUMs** are required for direct debits (see the advanced cash management training course).
