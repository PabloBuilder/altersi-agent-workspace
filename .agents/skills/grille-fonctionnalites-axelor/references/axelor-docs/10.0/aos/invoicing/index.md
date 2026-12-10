Source: https://docs.axelor.com/aos/en/aos/invoicing

Version: 10.0

Retrieved: 2026-12-08

# Invoicing

The **Invoicing** app manages invoices and credit notes, for customers and suppliers alike. An invoice is entered manually or generated from another module: customer or supplier order, delivery or receipt, contract, subscription or business project (Enterprise feature). It then takes over the partner, products, prices, taxes, payment condition and payment mode of the source document.

When it is ventilated, the invoice receives its final number and generates its sale or purchase move in [accounting](https://docs.axelor.com/aos/en/aos/accounting); with the **Skip ventilation** option, it is ventilated as soon as it is validated. An advance payment invoice does not generate a move: it stays in the Validated status. Invoice terms, computed from the payment condition, are then used by payments, debt recovery for late customers, bank orders and [cash management](https://docs.axelor.com/aos/en/aos/cash-management).

This section also covers the features that complement invoices: advance payment invoices, invoices with several terms and financial discounts, printed statements and late payment interest invoicing.

## Key concepts

* **Customer invoice, supplier invoice**: sale or purchase document, with the status Draft, Validated, Ventilated or Canceled.
* **Credit note**: document that cancels all or part of an invoice, entered directly or generated from an invoice or a return slip.
* **Subtype**: specifies the kind of invoice (standard, advance payment, balance, subscription…) and determines its processing and statements.
* **Ventilation**: step that locks the invoice, assigns its number and generates the accounting move.
* **Payment condition and invoice terms**: rule that computes the due dates and amounts; an invoice can have several terms and a holdback.
* **Financial discount**: discount granted to the customer for early payment.
* **Invoice statements**: legal or commercial texts printed on the invoice, including the statement linked to the **invoice category** (goods, services or mixed).
* **Late payment interest invoice**: invoice for a flat fee and the interest computed on the overdue, unpaid terms of an invoice, when their remaining amount reaches a threshold.

## Before you start

* Install the **Invoicing** app (**Application Config › Apps management**). It relies on the **Accounting** app.
* Set up the company's accounting configuration (journals, customer and supplier accounts, invoice sequences): see [Accounting app configurations](https://docs.axelor.com/aos/en/aos/accounting/configuration).
* Define payment conditions (see [Payment schedule & discount](https://docs.axelor.com/aos/en/aos/invoicing/invoice-terms-discounts)) and payment modes (see [Payment entries](https://docs.axelor.com/aos/en/aos/accounting/payments/configuration)).
* Invoices with several terms, financial discounts and late payment interest depend on options of the **Accounting** app, disabled by default: see [Payment schedule & discount](https://docs.axelor.com/aos/en/aos/invoicing/invoice-terms-discounts) and [Late payment interest invoicing](https://docs.axelor.com/aos/en/aos/invoicing/late-payment-interest).
* Adjust the app options: see [Invoicing app settings](https://docs.axelor.com/aos/en/aos/invoicing/configuration).

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Applies to business project invoicing (Business project module) and to issuing electronic invoices.

## Pages in this section

[Invoicing app settingsConfigure the Invoicing app and review invoice types and subtypes, invoice workflow, currency decimals and global discount.](https://docs.axelor.com/aos/en/aos/invoicing/configuration)

[Create an invoiceCreate standard, advance payment, contract, subscription or multi-term invoices, manually or from an order, then ventilate them.](https://docs.axelor.com/aos/en/aos/invoicing/invoices)

[Credit noteIssue a credit note directly, from an invoice or from a return slip, and merge several credit notes into a single document.](https://docs.axelor.com/aos/en/aos/invoicing/credit-notes)

[Payment schedule & discountDefine payment conditions, invoice terms and holdbacks, then grant a financial discount for early payment.](https://docs.axelor.com/aos/en/aos/invoicing/invoice-terms-discounts)

[Statements on invoicesConfigure the statements printed on invoices (invoice nature, legal statements, bank details) and review the invoice notes list.](https://docs.axelor.com/aos/en/aos/invoicing/invoice-mentions)

[Invoicing late paymentsSet up products, threshold and interest rates, then generate the late payment interest invoice from an overdue invoice.](https://docs.axelor.com/aos/en/aos/invoicing/late-payment-interest)
