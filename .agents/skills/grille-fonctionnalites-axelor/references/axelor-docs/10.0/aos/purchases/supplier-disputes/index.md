Source: https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes

Version: 10.0

Retrieved: 2026-12-08

# Supplier disputes

A supplier dispute lets you track a disagreement with a supplier: non-compliant product, missing quantity, late delivery, price gap… The dispute gathers the related documents (order, arrival, invoice, contract, quality improvement), the exchanges with the supplier and the solution obtained. Each step is time-stamped, and closed disputes feed indicators on the supplier record.

**Access**: Purchases › Supplier disputes

The menu is available when the Supplychain app is installed.

## Configure supplier disputes

### Sequence

Each dispute gets a reference when it is first saved. This reference comes from the **Supplier dispute** sequence of the company (default prefix `SD` followed by the year). If the company has no sequence of this type, the dispute cannot be saved: create it from **Application config › General data › Sequences**.

### Message templates

**Access**: Application config › Apps management › Purchase, configure › company record › **Supplier disputes** panel

* **Supplier dispute opening message template**: email template proposed by the **Send to supplier** button while the dispute is Open.
* **Supplier dispute awaiting response message template**: email template proposed by the **Send to supplier** button while the dispute is Awaiting supplier response.

Only templates whose model is **Supplier dispute** can be selected. Templates are created from **Application config › Message › Templates**.

Purchase configuration of the company, Supplier disputes panel: opening and awaiting response message templates.

![Purchase configuration of the company, Supplier disputes panel: opening and awaiting response message templates.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/purchase-config-supplier-disputes.png)

## Create a dispute

You can create a dispute from the **Purchases › Supplier disputes** menu, or directly from the related document. The dispute is then prefilled:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| From Button Prefilled fields|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Supplier record, Supplier tab, **Supplier disputes** panel **Create supplier dispute** Supplier|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Realized supplier arrival **Create supplier dispute** Supplier, arrival, and purchase order when the arrival comes from a single order|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Supplier invoice or refund, **Supplier disputes** tab **Create supplier dispute** Supplier, invoice, purchase order|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Quality improvement linked to a supplier (Quality app) **Create supplier dispute** Supplier, contact, purchase order, arrival, quality improvement, product, disputed quantity (non-conforming quantity), Quality type|  |  |  | | --- | --- | --- | | Supplier contract, **Supplier disputes** tab (Contracts app) **Create supplier dispute** Supplier, contract | | | | | | | | | | | | | | | | | |

On each of these records, the **Supplier disputes** list shows the disputes linked to the document. On a supplier arrival, this list is in the Links tab.

### Dispute form

The header of the form contains:

* **Reference**: assigned automatically when the dispute is first saved.
* **Company**: by default, the active company of the user.
* **Supplier**: required. Only the suppliers of the company are offered.
* **Contact**: contact of the supplier, default recipient of the emails.
* **Type**: Quality, Quantity, Delay, Price or Other.
* **Priority**: Low, Normal (default), High or Urgent.
* **Assigned to**: by default, the user who creates the dispute.
* **Supplier response due date**: date by which you expect the supplier's answer. It is used by the **Awaiting response past due** filter.

The form then has three tabs:

* **Details**: the description of the dispute.
* **Links**: the related documents. The selection lists are filtered on the supplier and the company of the dispute.

  + **Purchase order**, **Contract** (Contracts app, supplier contracts only), **Reception**, **Quality improvement** (Quality app), **Invoice** (supplier invoices and refunds), **Product**.
  + **PFP Status**: passed-for-payment status of the linked invoice, displayed when passed for payment is enabled in the Accounting app.
  + **Disputed quantity** and **Disputed amount**.
* **Resolution**: the **Resolution outcome** (Accepted, Refused, Partially accepted, Credit note or Replacement) and the **Resolution** description. The **History** panel shows, for each step, the user and the date: opening, start of the investigation, sending for supplier response, resolution, closing and cancellation.

Supplier dispute in Under investigation status: header, Links tab with the purchase order, reception and invoice, and Actions panel.

![Supplier dispute in Under investigation status: header, Links tab with the purchase order, reception and invoice, and Actions panel.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/supplier-dispute-form.png)

## Move the dispute forward

The status of the dispute is displayed at the top of the form. The buttons of the **Actions** panel change it:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Button From status New status|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Start investigation** Open, Awaiting supplier response Under investigation|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Await supplier response** Open, Under investigation Awaiting supplier response|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Resolve** Under investigation, Awaiting supplier response Resolved|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Close** Resolved Closed|  |  |  | | --- | --- | --- | | **Cancel** Open, Under investigation, Awaiting supplier response Cancelled | | | | | | | | | | | | | | | | | |

* The dispute is in **Open** status when it is created.
* To **Resolve** the dispute, first fill in the **Resolution outcome** in the Resolution tab.
* **Cancel** asks for a confirmation.
* A **Closed** or **Cancelled** dispute can no longer be modified and the Actions panel is hidden.

Each status change is tracked in the discussion thread of the form.

### Send an email to the supplier

The **Send to supplier** button is available when the dispute is saved and in Open or Awaiting supplier response status. It generates an email from the template configured for the status of the dispute (see [Message templates](https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes#message-templates)) and opens it so that you can review it before sending. If the template defines no recipient, the email is addressed to the contact of the dispute, or otherwise to the supplier.

### Put the invoice in PFP litigation

When passed for payment is enabled in the Accounting app and an invoice is linked to the dispute, the **Put invoice in PFP litigation** button lets you block the payment of the invoice during the dispute. After confirmation, the refusal-to-pay window of the invoice opens. The button is only displayed to the users allowed to refuse the passed for payment of this invoice, and as long as the dispute is neither closed nor cancelled.

## Track disputes

### Filters

The disputes list offers the following filters:

* **Open disputes**: Open, Under investigation or Awaiting supplier response disputes.
* **My disputes**: disputes assigned to the logged-in user.
* **Awaiting response past due**: Awaiting supplier response disputes whose supplier response due date is past.

### Indicators on the supplier record

When the supplier score is enabled (see [Supplier score](https://docs.axelor.com/aos/en/aos/purchases/supplier-score)), the **Supplier disputes** panel of the Supplier tab shows three indicators, computed on the disputes closed over the rolling period of the supplier score:

* **Average dispute resolution time (days)**: average number of days between the opening and the closing of the disputes.
* **Disputes settled in our favour (%)**: share of the closed disputes whose outcome is a credit note or a replacement.
* **Closed disputes**: number of disputes closed over the period. Only these disputes feed the two previous indicators.

These indicators are recomputed each time a dispute of the supplier is saved. They are also stored in the supplier score history, but are not part of the score computation.

Supplier tab of a supplier record, Supplier disputes panel: indicators, Create supplier dispute button and list of disputes.

![Supplier tab of a supplier record, Supplier disputes panel: indicators, Create supplier dispute button and list of disputes.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/partner-supplier-disputes-panel.png)

### Chart

**Access**: Purchases › Reportings › Purchase Manager

The **Supplier disputes per supplier** chart counts the disputes opened between two dates, per supplier, excluding cancelled disputes. By default, the period displayed is the rolling period of the supplier score.
