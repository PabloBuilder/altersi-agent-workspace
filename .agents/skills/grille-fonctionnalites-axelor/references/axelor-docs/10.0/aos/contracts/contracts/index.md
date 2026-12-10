Source: https://docs.axelor.com/aos/en/aos/contracts/contracts

Version: 10.0

Retrieved: 2026-12-08

# Create a contract

**Access** : Contracts → Customer contracts → **+** or Contracts → Supplier contracts → **+**

You can create a contract in 2 different ways:

1. **Template**: create a contract using a template that has already been set up to make it easier to enter the data. In the box at the top right, you can select your template, then click on the 'Contact template to use’ button. All the information and settings will be applied automatically.
2. **Manually**: create a contract by configuring it manually, in the same way as a template.
3. Fill in the required fields: the type (customer or supplier), the company and the currency (which may be different from the company currency) used to generate the invoice, if applicable. You can link a contract to a project (Enterprise feature).
4. **Supposed activation date/supposed end date** : define the estimated start and end dates for the contract, and set the end date for the first invoicing period. If the pro rata calculation for the first period is activated, you will need to specify the end date of the first invoicing period.

The ‘First period invoicing end date’ cannot be earlier than the ‘Supposed activation date’. If no supposed activation date is filled in, it cannot be earlier than today. In both cases, a blocking message is displayed and the entered date is cleared. Likewise, if you enter a supposed activation date later than the first period invoicing end date, this activation date is cleared.

## Configuration tab

Here you can configure all the options relating to billing, payments, renewal and commitment.

### Invoicing settings (Configuration tab)

You can choose whether or not to manage invoicing on contracts. If there is no invoicing, you can create the contract, attach the signed contract and track the versions of this contract (for example, you can track the history of signed documents).

* **Invoicing management**: when this option is activated, the invoicing content table appears on the contract. These items are what you will invoice (either periodically or all at once).
  You can add contract lines by clicking on ‘new’. Select the product, quantity and tax. Invoice content cannot be modified while the contract is in progress.
* **Additional benefit management**: these are items that you can add to a contract over a period of time (the current month, for example). Each added line is invoiced only once.

tip

Price and quantity are not contractual, so the user can specify any price and any quantity.

* **Consumption management**: when you activate consumption management, add the line in the invoicing content, then add the consumption line just below it. It must be exactly the same product/service already indicated in the invoicing content (i.e. all products must be declared). If another product/service is indicated, there will be an error during invoicing. Select the payment method. The payment terms will appear on the invoice.
* **Automatic invoicing**: there is a possibility to activate automatic invoicing. This means that the system can generate invoices automatically in bulk via a pre-configured batch. If bulk invoicing is activated, the system will generate a single invoice for all the contracts of the same customer/supplier with the same invoice dates.
* **Invoicing moment**: select when you wish to invoice, for example at the start or at the end of the period. This field is displayed whether automatic invoicing is enabled or not.
* **Periodic invoicing**: you can choose to invoice for the entire contract period or activate periodic invoicing, which will generate invoices at a pre-defined frequency. When periodic invoicing is activated, you can activate **Prorata temporis**. You can either activate the **Prorate temporally** option, or you can activate the **Prorate according to versions** option. The prorata is calculated on the basis of the first invoicing period.
* **Payment terms**: used to set the due date. Example: if you start a contract during the month (on the 10th), the first invoice will only take into account the concerned period, i.e. from the 10th to the end of the month. You also need to specify the end date of the invoicing period.

### Renewal configurations

**Tacit renewal**: in the Configuration tab, apply a tacit renewal to the contract. If the tacit renewal option is activated, the contract will renew automatically for a specific period.

**Auto enable version on renew**: ticking the ‘Activate version automatically on renewal’ option enables a new version to be activated at each renewal.

### Engagement configurations

**With engagement**: in the Configuration tab, you can choose to activate the commitment and define a duration. As long as the contract is under commitment, you cannot terminate it.

**With prior notice**: you can also choose to activate a notice period for which you define the duration. The contract cannot be terminated before the end of the notice period.

## Content tab

In this tab, there might be several panels, depending on the current configurations:

1. Invoicing content panel (what has been billed to the customer or what the supplier should bill you for, periodically or all at once).
2. Consumption table for the next invoice (this table can be modified even if the contract is in progress). When you duplicate a contract, its consumption lines are not copied.
3. Additional services table (this table can still be modified even if the contract is in progress).

### Pack lines

Pack lines group several lines of the invoicing content or of the additional benefits, for example to present an offer made of several services with a sub-total.

**Access**: Application config › Apps management › Contracts, configure → in the Invoicing section, enable the **Pack management** option. This option appears when the **Configurable contract** and **Invoicing management** options are enabled.

When the option is enabled, the **Type** field of the contract line offers two additional types:

* **Start of pack**: marks the start of the pack. The standard lines placed after it, up to the end of pack line, make up the pack.
* **End of pack**: marks the end of the pack. Its label is filled in by default with "End of pack" and can be changed, for example to "Sub-total".

Like title lines, start and end of pack lines have no product and no quantity, and they are not included in the yearly totals of the contract. On an **End of pack** line, two boxes are available:

* **Show Total**: the line shows the total excluding and including tax of the pack lines, computed when the contract is saved. If the box is not ticked, the amounts of the line remain at zero.
* **Hide Unit Amounts**: this box appears when **Show Total** is ticked. It hides the unit amounts of the lines making up the pack on the printed invoice.

When the contract is invoiced, the start and end of pack lines are copied to the invoice with these options. They are also copied to the orders generated from the contract.

Content tab of a customer contract: a Start of pack line (Pack infra), two service lines and an End of pack line (Total pack) showing the pack total.

![Content tab of a customer contract: a Start of pack line (Pack infra), two service lines and an End of pack line (Total pack) showing the pack total.](https://docs.axelor.com/aos/en/img/en/version-9.2/contracts/contrat-lignes-pack.png)

## Contract workflow

### Contract status

The statuses below are those of the contract version, shown at the top of the form. The contract itself has a Draft, Active or Closed status.

* **Draft**: when you create a contract, it is automatically in draft status. At this stage, the entire contract can still be modified. Put the contract on hold by clicking on the button 'Put on hold' at the top right.
* **Waiting**: when the contract is on hold, it remains on hold and can be modified until its activation date. You can either activate it manually, or automatically via an activation batch that will activate the contracts on the scheduled date.
* **Ongoing**: the contract's status changes to current when it is activated, either manually or automatically via the contract batch. If invoicing is activated, an invoicing tab will appear on the contract. In this tab you will find the invoicing dates for the next invoicing period. You will also find the current invoicing date, which is calculated at the time of invoicing.

For example, if you have a contract that is invoiced monthly and started on 1 January, the start date will be 1 January of the first invoiced period and 31 January will be the end date of the first invoiced period.

If you have an invoice without a period, the invoice date will also be 31/01.

* **Invoicing**: the ‘Invoicing’ button just below allows you to generate the invoice manually. When you validate the invoice, the invoice will be created and will appear in the table.
* **Batch**: if you need to, use the batch function to create the invoice automatically.
* **Terminated**: when the contract is closed, its version changes to ‘Terminated’ status and the contract to ‘Closed’ status.

### Version management / amendments

If you want to change the invoicing content while the contract is still in progress, you need to create a new version of the contract. This means that the contract cannot be modified as long as it is in ‘Ongoing’ status. All versions of a contract and the invoicing content for each version must be logged.

1. **New version**: click on the ‘New version’ button (an addendum to your contract).
2. Indicate the new start dates. The new version will be activated from this date.
3. Modify the invoicing content (e.g. change the quantity).
4. You can also modify the configurations. For example, you can change the ‘Invoicing time’ field - Start of period.
5. Save the changes you have made.
6. **Put on hold**: click on the ‘Put on hold’ button.
7. **Activate Contract**: Click on the ‘Activate Contract’ button to activate the contract. This button allows you to activate the contract manually.

tip

You can also schedule a batch to activate this version automatically.

## Track contracts and amendments

### Contract list totals

Contract lists, for example **Contracts › Customer contracts** and **Contracts › Supplier contracts**, display a summary bar computed on the current version of each contract:

* **Selected initial total** and **Selected revalued total**: sums of the **Initial ex tax total per year** and **Yearly ex tax total revalued** columns of the checked contracts;
* **Total initial** and **Total revalued**: the same sums for all the contracts matching the filters applied to the list.

Contracts › Customer contracts: with two contracts checked, the summary bar shows the selected initial and revalued totals, then those of the list.

![Contracts › Customer contracts: with two contracts checked, the summary bar shows the selected initial and revalued totals, then those of the list.](https://docs.axelor.com/aos/en/img/en/version-9.2/contracts/contracts-summary-bar.png)

### Customer amendments

**Access**: Contracts › Customer amendments

This menu lists the amendments of customer contracts that are not yet activated, that is to say the new versions created with the ‘New version’ button and still in ‘Draft’ or ‘Waiting’ status. For each amendment, the list shows the **Contract ID**, the **Contract name**, the **Customer** and the **Status** of the amendment. Open an amendment to view or modify it.

**Set to waiting**: select amendments in the list, then click this toolbar button to switch them to ‘Waiting’ status all at once. Only amendments in ‘Draft’ status are processed: the others are skipped, and a message shows the number of amendments set to waiting and the number of amendments skipped. The amendments set to waiting are then activated as described in the **Version management / amendments** section above.

Contracts › Customer amendments: amendments in Draft and Waiting status, with the Set to waiting button in the toolbar.

![Contracts › Customer amendments: amendments in Draft and Waiting status, with the Set to waiting button in the toolbar.](https://docs.axelor.com/aos/en/img/en/version-9.2/contracts/customer-amendments-set-to-waiting.png)

## Functional example

### Creating a customer contract

Once you have filled in the information in the Configuration tab and the content lines in the Content tab on a contract template sheet, you can move on to creating a customer contract.

**Access** : Contracts → Customer contracts → **+**

1. Fill in the essential information (company; partner ; invoiced partner).
2. **Contract template to use**: select the contract template you created earlier. Here, it is "IT hosting all options".
3. **Use this template**: click this button to use the selected template. All the settings in the contract template will be copied.
4. **Dates**: enter the estimated activation date and the estimated end date. In the example, the forecast activation date is 15/01/2024.

caution

If you have activated the Prorata temporis option, the system will use the end date of the first invoicing period as the required date. In the example, the end of month date has been indicated. In the example, the first prorata period will be invoiced from 15/01 to 31/01.

5. **Put on hold**: the contract is put on hold and will be activated automatically on the scheduled activation date with the batch.

tip

**Activate contract**: if you do not wish to activate the contract automatically via a batch, you can activate it manually using the ‘Activate contract’ button. When the contract is activated, it changes its status to ‘Ongoing’.

6. **Invoicing tab**: the Invoicing tab appears once the contract has been activated. In this tab, you will find the start date of the next invoicing period and the end date of the next invoicing period, as well as the invoicing date.
7. **Invoicing**: the ‘Invoicing’ button on the Invoicing tab allows you to invoice the contract manually. Alternatively, you can do this automatically via the batch by waiting for the specific invoicing date. When you click on the ‘Invoicing’ button, the system will generate a proforma invoice.
