Source: https://docs.axelor.com/aos/en/aos/accounting/bank-orders/bank-orders

Version: 10.0

Retrieved: 2026-12-08

# Create/cancel a bank order

### Creating bank orders

Bank orders can be generated in various ways in AOS (a red “Origin” label indicates the origin in the top right corner):

* Manually;
* By recording a payment on a supplier invoice;
* By batch (distinction between LCR and Batch);
* By payment session (see the documentation on payment entry);
* By payment voucher, from the payments assistant (see below);
* By expense reports (for reimbursement).

Bank orders can be viewed in AOS under the menu item Accounting → Bank Orders, and include the following submenus:

* Direct debits ;
* LCR: opens the list of LCR bank orders directly. This menu is shown when the “Manage bill of exchange” option is enabled in the Bank Payment app;
* Transfers ;
* Bank-to-bank transfers ;
* Send a bank order (see the documentation on [EBICS](https://docs.axelor.com/aos/en/enterprise/ebics/), Enterprise feature).

### Manual creation: Standard transfers

To create a standard transfer, open one of the tabs:

**Access**: Accounting → Bank Orders → Credit Transfers → SEPA Credit Transfers

**Access**: Accounting → Bank Orders → Credit Transfers → International Credit Transfers

From the list view, click on the **+** icon to create a new record, which will open with the values preloaded. To make a SEPA transfer, you must complete the header fields:

1. **Payment mode**: this field is mainly used for accounting and certain associated settings.
2. **Partner type**: select from Supplier, Employee, Customer, Company (internal), Others.
3. **Order type**: depending on the choice made here, third parties will be filtered on the lines.
4. **File format**: depends on the Bank order type and indirectly on the payment method. For a SEPA credit transfer, the pain.001.001.02.sct, pain.001.001.03.sct and pain.001.001.09.sct (version 9) formats are supported.
5. **Accounting move trigger select**: select when to launch the accounting entries, upon bank order confirmation or realization.
6. Once the Payment mode and Partner type have been selected, two new panels appear:

* **Sender info**: all the information that will appear in the header of the transfer file (except for the due date and sequence or internal order number).
* **Bank order lines**: information about the recipient(s) of the transaction.

7. **Sender info** includes the following main fields:

* **Company**: company associated with the bank order (filled in with the user's company by default)
* **Bank account**: bank account of the company that will be used to carry out the transaction. If using EBICS (Enterprise feature), this account must be associated with an EBICS contract.
* **Total amount and currency**: calculated automatically based on the bank order lines. The currency depends on several invoices but in SEPA, it must be EURO.
* **Total amount in company currency and company currency**: calculated automatically. If the order currency is different from the company currency, the amount will be converted into the company currency.
* **Reference**: internal reference given to the order by the sender, which will appear on the bank statement.
* **Description**: internal description supplementing the reference.

The lines of the bank order include the following main fields:

1. **Partner**: the third party beneficiary of the transfer. Bear in mind that there may be lines for the same third party (unless the grouping option is enabled for the payment method) or different third parties.
2. **Bank account**: bank account of the third party beneficiary of the transfer order line.
3. **Bank order amount and currency**: amount of the transaction to be debited from the account and sent to the beneficiary third party in the currency specified.
4. **Total company currency amount and company currency**: calculated automatically. If the order currency is different from the company currency, the amount will be converted into the company currency.
5. **Reference**: reference that will be sent to the order recipient to help them identify the origin of the transaction (and which will appear on their statement).
6. **Description**: description that will be sent to the internal order recipient in addition to the reference.
7. **Origins**: when the line comes from an invoice or an invoice term, the Origins section lists the source documents. The “Display the invoice” button (PDF icon) displays the files attached to the invoice, including the printed PDF of the invoice.

tip

To add a new line in editor mode (setting in the Bank Payment App), click on the **+** icon. To delete, click on **x** (otherwise classic line table).

info

The different statuses of Bank Orders are:

**Draft**: initial status, but a sequence is assigned when saved.

**Pending signature**: available only if the EBICS module (Enterprise feature) is installed.

**Confirmed**: requires clicking on the Confirm button and generates a file that is stored on the server (with a clickable link to download it).

**Carried out**: 1. If there is no connection to the bank, indicates the final status; nothing is sent, this is only a status. 2. If an EBICS connection exists, indicates that the order has been sent to the bank (a checkbox “Sent to bank” displaying a tag at the top right) allows you to confirm the sending.

**Cancelled**: status indicating that the order has been cancelled via the cancel button. Final status with no possibility of reversal.

caution

**Postal address check**: when the file format has a Structured or Hybrid “Postal address format” (see the bank order configuration), AOS checks at file generation that the address of the sender company and the address of the partner of each line are filled in, with at least a town and a country. Otherwise, a blocking message lists the addresses to complete.

1.1. Create a standard transfer. Access : Accounting → Bank Orders → Credit Transfers → SEPA Credit Transfers OR Access : Accounting → Bank Orders → Credit Transfers → International Credit Transfers.

![1.1. Create a standard transfer. Access : Accounting → Bank Orders → Credit Transfers → SEPA Credit Transfers OR Access : Accounting → Bank Orders → Credit Transfers → International Credit Transfers.](https://docs.axelor.com/aos/en/img/en/version-8.5/treasuryEN/bank-orderEN/createBankOrderEN/01StandardTransfer.png)

### Creating bank orders from a batch: standard transfers

A batch accounting file can be used to generate transfers. Open the “Batch accounting” menu :

**Access**: Application config → Batches → Accounting batches

1. **Credit Transfer**: from the list view, click on the + icon to create a new record, which opens as shown below with the values preloaded, then select “Transfer” as the action.
2. Then select the BBAN / IBAN or bank account associated with the selected company from the header, which will be used as the initiator account for the transfer (account to be debited).
3. **Credit Transfer configuration**: the accounting batch has a dedicated tab for the Transfer type: “Credit Transfer configuration.”

Three types of batches can be triggered here:

* Expense payment;
* Supplier payment;
* Customer Reimbursement.

4. **Payment mode**: select the associated payment method, which will then define the format of the transfer files and the associated accounting configuration.
5. **Due date**: enter the due date for which the transfers will be generated (supplier invoices with a date earlier than the invoice due date).
6. **Currency**: the currency in which the transfer will be made.
7. You also have the option to include other bank accounts.

1.1. Access : Application config → Batches → Accounting batches.

![1.1. Access : Application config → Batches → Accounting batches.](https://docs.axelor.com/aos/en/img/en/version-8.5/treasuryEN/bank-orderEN/createBankOrderEN/02AccountingBatch.png)

### Creating bank orders from a batch: direct debits

An accounting batch allows you to generate Direct Debits. To launch an accounting batch, go to the menu entry:

**Access**: Application config → Batches → Accounting batches

1. **Direct Debit**: from the list view, click on the **+** icon to create a new record, which will open as shown below with the preloaded values, then select “Direct Debit” as the action.
2. Then select the BBAN / IBAN or bank account associated with the selected company in the header, which will be used as the initiator account for the direct debit (account to be debited).
3. The accounting batch has a dedicated tab for the Direct Debits type: “Direct debit configuration”. Select one of three direct debit data type:

* Customer invoices;
* Payment schedules (rarely used);
* Monthly payment schedules (rarely used).

4. **Payment mode**: select the associated payment method, which will then define the transfer file format and the associated accounting configuration (filter on the direct debit type).
5. **Due date**: enter the due date for which the direct debits will be generated (customer invoices whose due date is equal to or earlier than the date specified in the batch).
6. **Currency**: indicate the currency in which the direct debit will be made.
7. You have the option to include other bank accounts.

info

To generate Direct Debit bank orders, the payment method must be correctly configured.
Currently, six direct debit file formats are supported by AOS:

* pain.008.001.01.sbb: SDD BtoB
* pain.008.001.01.sdd: SDD CORE
* pain.008.001.02.sbb: SDD BtoB version 2
* pain.008.001.02.sdd: SDD CORE version 2
* pain.008.001.08.sbb: SDD BtoB version 8
* pain.008.001.08.sdd: SDD CORE version 8

CORE files can be sent to individual or business customers and are less restrictive than BtoB files, but they may be rejected by the third-party payer up to 8 days after the direct debit.

B2B files can only be sent to businesses and require prior validation by the bank, but they are more difficult for the payer to contest.

In all cases, the payer must have an active UMR in order to trigger the transfer order.

8. **Batch direct debit**: to launch the batch, click on the “Batch Direct Debit” button.
   Entering a payment on an invoice with a Direct Debit payment method also allows you to generate Bank Orders, provided that the “Generate Bank Orders” option is enabled for the payment method.

The way direct debit orders work is then similar to the way transfer orders work, with a few exceptions:

* Checks are performed on the UMR and ICS numbers. If, for example, you have forgotten to configure the ICS number, an alert message will appear. If there is no UMR for a third party who is going to make the direct debit, an alert message will appear.
* IBAN validity (during the check, if the IBAN is not valid, you will not be able to validate the bank order).

### Creating bank orders from a batch: Exchanges (LCR)

An accounting batch allows you to generate LCR direct debits. To do this, go to the menu entry:

**Access**: Application Config → Batches → Accounting batches

1. **Exchanges**: from the list view, click on the **+** icon to create a new record that opens with the preloaded values, then select “Exchanges” as the action.
2. **BBAN**: then select the BBAN or bank account associated with the selected company in the header, which will be used as the initiator account for the LCRs (the account to be debited).
3. The accounting batch has a dedicated tab for the Exchange type: “Bill of exchange configuration.” Processing is done in three steps:

* Generating bills: adding to portfolio;
* Sending invoice statements;
* Generating the bank order.

4. **Bill of exchange data type**: select Customer invoices to process whole invoices, or Customer invoice terms to process invoice terms one by one (see [Bills of exchange on customer invoice terms](https://docs.axelor.com/aos/en/aos/accounting/bank-orders/bank-orders#bills-of-exchange-on-customer-invoice-terms)).
5. **Bill of exchange type**: select Direct bank LCR.
6. **Bill of exchange journal**: journal in which bank orders will be stored.
7. **Payment mode**: select the associated payment method, which will then define the transfer file format and the associated accounting configuration (filter on bill of exchange type).
8. **Due date**: the due date for which LCR direct debits will be generated (customer invoices, or customer invoice terms, whose due date is equal to or earlier than the date specified in the batch).
9. **Currency**: the currency in which the direct debit will be made.
10. You have the option to include other bank accounts.

caution

To generate bank orders of the Bill of exchange type (Direct Debits), the payment method must be correctly configured.

Currently, only the format pain.xxx.cfonb160.dco is supported by AOS. If the “Multidate” box is checked on this format, each line of the bank order keeps its own date, which is used in the file (see the bank order configuration).

In the accounting configuration of the payment method, which will be sent in step 2, you will need to configure the email template for payment notifications.

11. **Bill of exchange batch**: to launch the batch, click on the “Bill of exchange batch” button (see below for an example of a batch before execution).
12. **Display invoices to be processed**: this button displays the invoices that meet the batch filter criteria before execution. With the Customer invoice terms data type, it is replaced by the **Display invoice terms to be processed** button, which opens the list of invoice terms to be processed.

info

**Changes to invoices**: processable invoices that have been included in the LCR batch Step 1 have undergone certain changes:

* Portfolio allocation has resulted in a change in the accounting tab for accounting entries;
* The initial invoice entry has been moved to Old accounting document;
* The portfolio entry has become the reference entry;
* The invoice is marked as “LCR posted”;
* The third-party accounting account has been replaced by the one in the accounting configuration for the company “Accounts receivable”;
* At this stage, no payment has been generated.

13. **Send invoice statements / Bill of exchange batch**: to move on to step 2, simply click on the arrow in the center of the “Send invoice statements” step bar. Then click on the “Bill of exchange batch” button.

The system will generate payment notification emails (make sure you have an SMTP server for sending emails). These can be found in the Messages menu. In the Messages menu, you will also find any emails that have not been sent.

14. To move on to step 3, simply click on the arrow to the right of the “Generate bank order” step bar.
15. **Bill of exchange batch**: then click on the “Bill of exchange batch” button.
16. The system will now generate the payments (according to the accounting configuration in the mode) and, most importantly, generate the bank orders. The LCR batch has generated the bank orders according to the payment mode configuration (for example, this may be Automatic Confirmation). The operation of LCR orders is then similar to that of transfer orders.

#### Bills of exchange on customer invoice terms

With the **Customer invoice terms** data type, the batch processes each invoice term separately instead of the whole invoice. An invoice with several terms can thus be put in portfolio term by term, as their due dates come. Sale moves entered without an invoice are also taken into account.

The payment mode of the batch must have the “Generate Bank order” option checked.

The invoice terms that can be processed are the unpaid terms, with a remaining amount, whose payment mode is the one of the batch and which come from:

* a ventilated customer invoice, without pending payment, not yet LCR accounted and not blocked for bills of exchange (or blocked until a date earlier than the due date of the batch);
* a sale move without invoice, in Daybook or Accounted status.

The batch filters apply to the invoice terms: due date, currency, company and company bank details (with the other bank accounts if the option is checked). The customer bank details must be filled in and active: bank details of the third-party payer if there is one, otherwise bank details of the invoice term or of the invoice.

The three steps of the batch apply to the invoice terms:

1. **Bill of exchange generation**: for each invoice term, a portfolio move is generated in the bill of exchange journal of the batch. It settles the invoice term on the customer account and carries its amount over to the “Bill of exchange receivable account” of the company accounting configuration. The original invoice term is settled and replaced by an invoice term on this account, with the same due date and the same bank details, marked as “LCR accounted” (LCR column of the invoice term list). No payment is generated at this stage.
2. **Send invoice statements**: an invoice statement is generated and sent by email to each customer for its LCR accounted invoice terms. The statement lists the related invoices and moves.
3. **Generate bank order**: one LCR bank order groups the LCR accounted invoice terms that are not already on a pending bank order, with one line per invoice term. If the file format is multidate, each line uses the due date of its invoice term.

Accounting batch with the Exchanges action, Bill of exchange configuration tab, with the Customer invoice terms data type and the Display invoice terms to be processed button.

![Accounting batch with the Exchanges action, Bill of exchange configuration tab, with the Customer invoice terms data type and the Display invoice terms to be processed button.](https://docs.axelor.com/aos/en/img/en/version-9.2/accounting/bank-orders/bill-of-exchange-batch-invoice-terms.png)

### Creating bank orders from a payment voucher

**Access**: Accounting › Payments › Payments assistant

When the payment mode of a payment voucher has the “Generate bank orders” option checked, confirming the voucher (“Confirm payment” button) generates a bank order:

* the order has the **Payment voucher** origin, shown in the red label in the top right corner of the bank order;
* it contains one line for the partner of the voucher, for the paid amount, on the payment date;
* the sender bank details are those of the voucher, or else the default bank details of the company;
* it is confirmed automatically if the “Auto confirm bank orders” option is checked on the payment mode.

The generated bank order is shown, read-only, in the **Bank Order** field of the payment voucher.

The generation of the payment entry depends on the “Move generation trigger settings” of the payment mode:

* **Immediate**: the payment entry is generated when the voucher is confirmed, as for a voucher without a bank order. The invoice payments are linked to the bank order.
* **Bank order confirmation** or **Bank order realization**: confirming the voucher creates **Pending** payments on the invoices. The payment entry is generated when the bank order is confirmed or carried out, on the bank order date; the invoice payments are then validated.

Canceling a payment voucher also cancels its bank order.

## Cancellation of bank orders: Classic transfers

A bank order can only be canceled on the system when it has the status “Draft,” “Pending Signature” (only if you have EBICS, Enterprise feature), or “Confirmed.”

Cancellation (by clicking on the “Cancel” button) triggers the following actions:

* The order is changed to “Cancelled” status;
* Any accounting entries generated are reversed.

tip

“Cancelled” status is final; a cancelled order cannot be modified.
