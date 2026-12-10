Source: https://docs.axelor.com/aos/en/enterprise/case_manage/purchase_from_case7

Version: 10.0

Retrieved: 2026-12-08

# Purchase via business project

## Introduction

It is possible to generate a purchase from a project task, either from the task tree or from the Purchase tab of the task.

On the (business) Project file, click on the ‘Show financial data’ and open the Purchases tab.

Here, you will find the different panels: quotations, purchase orders, purchase order lines and supplier arrivals. It is also possible to generate a quotation directly from this tab.

This example is the continuation of the previous functional example (Follow-up of customer order on the project), i.e. the data from the previous example has been entered and taken into account (such as the ‘Project generation method’ field, where it was necessary to select ‘One task per line’).

### Functional example

1. **Generate a quotation**: click on the ‘generate a quotation’ button on the project sheet. A new page will open. Fill in the essential information. In the example, this is subcontracting.
2. In the Content tab, add a new purchase order line. As a product, select the ‘project manager’ service for one day.
3. **Requested**: click on the ‘Request’ button once you have added a purchase order line.
4. **Validate**: click on ‘validate’ to validate the quotation.

info

Once the task linked to the purchase order has been set to **Validated** status, the pre-tax amount of the order is allocated to the actual costs of the task, and those of the project.

The project and task linked to the supplier order can be viewed in the ‘Business project’ tab of the order.

tip

To manage a purchase that is not linked to a specific task, simply go to the Purchases tab of the (business) project.

5. **Generate Supplier arrival**: click on ‘generate Supplier arrival’ to generate an associated goods receipt. This will then open a stock movement form.
6. **Complete**: click on ‘complete’ to complete the receipt of the order on the stock movement form.
7. Return to the (business) Project form, click on the ‘Show financial details’ and open the Purchases tab. You will find the order that has been added, as well as the receipts.

### Add a purchase from a task

You can add purchases that are associated with a task. The purchase will be associated with the business project and the task at the same time. In addition, you will find a Purchases tab on the task sheet with all the information concerning the purchases that are linked to the task.

**Access**: Project management → Business project → Business project task → on the file, click on the button "Show financial data" → open Purchases tab → click on the button "Generate purchase order"

1. **Generate purchase order**: open the Purchases tab and click on the button "Generate purchase order".
2. **Confirm purchase order generation**: clicking on the button will open the pop-up window ‘Confirm purchase order generation’. Here, select a supplier and click on the button ‘Confirm purchase order generation’. Once you have clicked on this button, the purchase order form will open.
3. **Requested**: on the purchase order form (which takes the form of a quotation), click on the button ‘Requested’.
4. **Validate**: then click on the ‘Validate’ button.
5. Go back to the business project file.
6. **Compute project totals**: click on the ‘Tools’ button and then click on the ‘Compute project totals’ action.
7. **Tasks tab**: once you have calculated the project totals, open the tasks tab and click on the task in the ‘Task tree’ table. You will see that this task is linked to a customer order line (because you have Project generation method).
8. **Financial data**: in the ‘Task’ pop-up window, click on the ‘Financial data’ tab. Here, you will find information concerning the costs associated with the purchase request.

caution

If the times spent have not been generated, the costs will only come from the purchase.
