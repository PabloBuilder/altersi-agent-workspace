Source: https://docs.axelor.com/aos/en/aos/production/manufacturing-orders

Version: 10.0

Retrieved: 2026-12-08

# Manufacturing orders

**Access** : Manufacturing → Manufacturing Orders → **+**

The manufacturing order is used to plan and produce a BOM associated with a production process.

When you create a manufacturing order, you must select a Bill of Material, a Production process and a Production Quantity. You can link this manufacturing order to a customer or directly to one or more sales orders.

## Configuring the manufacturing order

1. Open the Manufacturing Orders menu (**Access** : Manufacturing → Manufacturing Orders).
2. This is where you will find the list of manufacturing orders with different statuses (draft / planned / in progress / completed etc).
3. Click on **+** to create a new manufacturing order.
4. **BOM**: on the manufacturing order file, select a bill of materials.

info

The BOM has been associated with a production process. As a result, the ‘Production process’ field is automatically filled in.

5. **Economic manuf qty**: ‘Economic manufacturing quantity’ field is also automatically filled in, as the economic quantity has been entered in the product production information (product form).
6. **Producible quantity**: this quantity is defined on the basis of the product components (in the example, the bolted assembly) in the BOM. Consequently, the quantities of these components in stock are sufficient to produce a defined quantity (for example, 595).
7. **Quantity**: this field is used to indicate the quantity to be manufactured.
8. **Customer**: link the manufacturing order to a customer.
9. **Sales Order**: link the manufacturing order to a sales order.
10. **To be invoiced**: tick this box if this manufacturing order is to be invoiced or not.
11. **Pre-fill operations**: click on this button once you have filled in the essential information.
12. **Manufacturing Operations**: you will see that the Manufacturing Operations table has now been filled in (Manufacturing Operations tab). Here you will find the two phases linked to the product. You can click on a phase in the table to view its details (priority, work center, associated machine, etc.). However, in the ‘Dates’ section you may find that no date has been entered. In this case, click on the Dates tab.

### Dates tab

On the Manufacturing order form, click on the Dates tab.

1. Here, select a date on which you wish to carry out your manufacturing order.
2. Enter a start date and an end date.

info

Once you have clicked on the ‘Schedule’ button for the manufacturing order, you will see that the dates that have been entered in the Dates tab are now visible in the ‘Manufacturing operation’ lines (phases). Simply click on a line in the table and consult the ‘Manufacturing’ section.

### Production orders tab

Here you will find the production orders linked to a manufacturing order.

### Plan button

Click on the **Plan** button once the manufacturing order form has been completed.
Pressing the ‘Plan’ button will enable the manufacturing operations to be scheduled in the ERP.

The scheduled dates entered for each phase take into account various parameters:

* Start and end dates of the manufacturing order
* Machine schedules

caution

If you want the planning to take account of the availability of work centers, you need to take the advanced stock training course that explains the concept of finite capacity.

### Stock moves tab

Once you have launched planning, you will find new tabs on the Manufacturing order file. In this tab, you can monitor stock moves in/out.

For example, to manufacture a product, an input move with components for a product to be manufactured will be made. In the outward movement, you will find a product you want to manufacture. The output move may also include residual products.

In this tab, you will also find the **Outgoing moves** panel (which corresponds to customer delivery).

### Real cost tab

The **Real cost** tab appears once the manufacturing order is planned. It compares the real cost of the manufacturing order with its theoretical cost. The amounts are computed when the manufacturing order is opened; the **Refresh costs** button computes them again.

* **Material cost**: value of the consumed components, on the realized stock moves of the manufacturing order and of its operations. Each consumed line is valued at the weighted average price recorded on the line when the stock move was realized, or otherwise at its unit price.
* **Labor cost** and **Machine cost**: costs of the manufacturing operations, computed from the real durations of the operations (an operation in progress is counted up to the current time) and from the costs of the work center, or of the production process phase when the “Cost per process line” option is enabled in the Manufacturing app. Depending on the cost type (Per hour, Per Cycle, Per piece), the amount is computed on the real duration, on the number of cycles or on the produced quantity. The labor cost covers the work centers of the Human type, the machine cost the work centers of the Machine type; a Human and Machine work center feeds both. Outsourced operations are not counted.
* **Subcontracting cost**: total excluding tax (in the company currency) of the purchase orders linked to the manufacturing order, in the validated or finished status.
* **Total real cost**: sum of the four costs above.
* **Theoretical cost**: cost price of the BOM multiplied by the quantity of the manufacturing order.
* **Variance amount** and **Variance (%)**: displayed when the manufacturing order is finished. The variance is the difference between the total real cost and the theoretical cost, and its percentage is relative to the theoretical cost.

When the manufacturing order is finished and cost sheets of the “End of production” or “Partial end of production” type are linked to it (Cost tab), the real cost is taken from the lines of these cost sheets.

Manufacturing › Manufacturing orders: Real cost tab of a finished manufacturing order, with the material and labor costs, the theoretical cost and the variance.

![Manufacturing › Manufacturing orders: Real cost tab of a finished manufacturing order, with the material and labor costs, the theoretical cost and the variance.](https://docs.axelor.com/aos/en/img/en/version-9.2/production/mo-real-cost-tab.png)

### Consumed products

In this tab, you will find the products to be consumed.

tip

Fill in the tracking numbers for consumed products.

* **Update planned quantities (Components and FP)** : click on this button to update the planned quantities (components and finished products) at manufacturing order level.

info

“FP” stands for “finished product”.

### Multi-level tab

Multi-level planning creates the manufacturing orders of the finished and semi-finished products that are part of the BOM of the product to manufacture, and those of their own components to manufacture. The **Multi-level** tab of the manufacturing order groups the related fields:

* **Plan only product with missing quantities**: when this option is enabled, only the components of the manufacturing order that have a missing quantity are proposed for planning, together with their own sub-orders.
* **Multi-level planning**: opens the window used to plan the sub-orders. This button is not shown on a finished or permanent manufacturing order.
* **Parent MO**: manufacturing order of which the current manufacturing order is a sub-order.
* **Open MO tree**: displays the tree of the manufacturing order and its sub-orders, starting from its parent MO if it has one.
* **Children MO**: list of all the sub-orders of the manufacturing order, at every level.

Manufacturing › Manufacturing orders: Multi-level tab of a planned manufacturing order, with the Multi-level planning button and the created sub-order in the Children MO list.

![Manufacturing › Manufacturing orders: Multi-level tab of a planned manufacturing order, with the Multi-level planning button and the created sub-order in the Children MO list.](https://docs.axelor.com/aos/en/img/en/version-9.2/production/mo-multi-level-tab.png)

To plan the sub-orders:

1. Click on the **Multi-level planning** button. The manufacturing order is saved and the “Multi-level planning” window opens.
2. The “Manufacturing orders” list shows at once all the sub-orders to plan, at every level of the BOM, with for each one the **Parent product**, the **Product**, the quantity and the unit. A sub-order is proposed for each component that is a finished or semi-finished product whose BOM has a production process. Its quantity is computed from the quantity of the parent order.
3. Tick the orders to plan. A sub-order can only be planned together with its parent order: if you tick a sub-order without ticking the parent order proposed in the same list, the message “The manufacturing order for product '…' cannot be planned without its parent order.” is displayed.
4. Click on **Plan selected orders**. If no order is ticked, the message “Please select at least one MO” is displayed.
5. The ticked orders are created in the “Planned” status, linked to their parent MO and to its customer; the orders that are not ticked are not created. The list of the created manufacturing orders opens.

Multi-level planning window: the sub-order to plan, with its parent product, is ticked before clicking Plan selected orders.

![Multi-level planning window: the sub-order to plan, with its parent product, is ticked before clicking Plan selected orders.](https://docs.axelor.com/aos/en/img/en/version-9.2/production/mo-multi-level-planning.png)

On the original manufacturing order, the created orders appear in the **Children MO** list of the Multi-level tab.

## Generate manufacturing orders from a sale order

On a confirmed sale order, the **“Generate production order”** button creates the manufacturing orders of the lines to produce.

If no manufacturing order can be generated for some lines, a message lists these lines with the reason for each of them:

* the supply method of the line is neither “Produce” nor “Stock and produce”;
* production is blocked for the line;
* the line has no product, or the product is not storable;
* the product has no bill of materials, or its bill of materials has no production process;
* a manufacturing order already covers the quantity to produce;
* the available stock already covers the quantity to produce.

When the bill of materials of the product contains semi-finished products that have their own bill of materials, manufacturing orders are also generated for these sub-bills of materials. Their quantities are computed from the quantity to produce of the parent manufacturing order, not from the ordered quantity: if part of the order is covered by stock, the manufacturing orders of the sub-bills of materials are reduced accordingly.

### Generate production orders with a batch

**Access**: Application Config › Batches › Production batches

A production batch with the **Generate production order for sale orders** action generates in one go the production orders and the manufacturing orders of the confirmed sale orders, without using the button of each order.

1. Create a production batch and select the **Generate production order for sale orders** action.
2. Enter a **Code**. The **Company** is filled with the active company. The **Fetch limit** sets the number of lines processed per batch; when it is 0, the value configured in the Base app is used.
3. Click **Generate production orders**, in the Actions panel.

The batch processes the lines of the orders with the “Order confirmed” status that meet all these conditions:

* the supply method of the line is “Produce” or “Stock and produce”;
* a quantity remains to be produced, which is not already covered by draft manufacturing orders or by a planned or realized production;
* production is not blocked for the line, or the end date of the blocking is past.

For each selected line, manufacturing orders are generated for the remaining quantity to produce, in a production order linked to the sale order. If the **One production order per sale order** option is activated in the Manufacturing app, the existing production order of the sale order is reused; otherwise, a production order is created for each line.

At the end of the process, the batch gives the number of processed lines and the number of anomalies. The runs of the batch are listed in the Information tab.

Application Config › Batches › Production batches: batch with the Generate production order for sale orders action and its Generate production orders button.

![Application Config › Batches › Production batches: batch with the Generate production order for sale orders action and its Generate production orders button.](https://docs.axelor.com/aos/en/img/en/version-9.2/production/batch-production-generer-ordres-production.png)

## Allocate resources to phases

### Employee scheduling

To assign resources to the phases of a manufacturing order, activate certain options in the manufacturing app configuration.

1. **Employee scheduling**: Application config → Apps management → Manufacturing, configure → in the ‘Main configurations’ tab, activate the ‘Employee scheduling’ option.
2. In addition, in the ‘Production process’ section, activate the **Generate timesheet line on manufacturing operations** option (Enterprise feature).

tip

**Generate timesheet line on manufacturing operations** option appears only when certain options are activated first.

1. Activate “Manage business production”. “Enable timesheet on manufacturing orders” option will appear.
2. Activate “Enable timesheet on manufacturing orders”. “Generate timesheet line on manufacturing operations” option will appear.
3. Activate “Generate timesheet line on manufacturing operations”.

3. Remember to save the changes you have made and refresh the browser.

Return to your manufacturing order file.

1. Click on a line (first operation) in the ‘Manufacturing operations’ table.
2. **Employees**: In the ‘Operation’ window, in the ‘Resources’ section, click on the ‘Employees’ field. Here, select employees.
3. Thanks to this configuration, you will find this operation on a calendar. **Access** : Manufacturing → Calendars → Calendar per employee → Employee planned operations (Enterprise feature) → on the calendar, you will find the phase (operation) planned for the employee who was selected beforehand on the ‘Operation’ window.

## Manifacturing sequence

### Start / Pause / Finish

Planned operations can be monitored from a manufacturing order or from the menu entry: Manufacturing → Manufacturing operations.

You must first create a manufacturing order and then proceed with the other steps. The sequence of operations is as follows:

1. Planned status:

* **Start**: you can start the operation via the ‘Start’ button, the actual start date is filled in on the operation.

tip

You can start an operation by clicking on a line in the ‘Manufacturing operations’ table. The ‘Operation’ window then opens, where you can click on the ‘Start’ button.

2. In Progress status:

* **Pause**: you can pause the operation by clicking on ‘Pause’ (a stop date is filled in the ‘Manufacturing order durations’ panel).
* **Partial finish** : you can partially complete the operation by clicking on the button ‘Partial Finish’ , which allows you to carry out the stock moves without completing the operation. In other words, the operation will be in ‘In progress’ status while the associated stock moves are being carried out.
* **Finish**: you can finish your operation, which completes the actual end date and allows you to deduct the actual duration of the operation (visible in the Operation window, in the ‘Real dates’ section).

3. In Standby status:

* **Resume**: you can resume your operation by clicking on the ‘Resume’ button, creating a new duration in the associated panel.

info

When a manufacturing order is started, a message shows the production comments copied from the sale order and its line (“Please take the following comment into account:”), then, under the “Warning :” title, the hazard phrases of each operation with their designation.

When an operation is started, the message shows the hazard phrases of its phase.

The hazard phrases are the ones entered on the phases of the production process, when the “Enable products safety” option is activated in the Base app (see [Bill of materials](https://docs.axelor.com/aos/en/aos/production/boms-processes)).

### Tracking manufacturing times

Once the operations have been carried out, you can consult the actual durations of the manufacturing operations:

* By operation from a manufacturing order or from the menu entry: Manufacturing → Manufacturing operations.
* In the Dates tab, you can consult the entire manufacturing order.
* Timesheet lines (Enterprise feature) can be found on the line of an operation (manufacturing order file → manufacturing operation → click on a line → in the Operation window, find the Timesheet Lines section).

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business production module: generation of timesheet lines from manufacturing operations.

Activate the **Generate timesheet line** function in the Manufacturing app so that you can generate automatically calculated timesheets directly from the manufacturing operation sequence. This timesheet is completed for an active user.

## Final control and conformity declaration

When the Quality app is installed, the manufacturing order can be subject to a final control: when the manufacturing order is finished, the application checks that a compliant control entry exists for the manufactured products. A conformity declaration can then be printed for the finished manufacturing order.

### Configuration

**Access**: Application Config › Apps management › Quality, configure, then open the configuration of the company. You can also go through the company form, **Quality config** button.

The **Final control of manufacturing orders** section contains two fields:

* **Final control check at manufacturing order completion**: behaviour when a manufacturing order is finished without a compliant final control entry.

  + **No check** (default value): no check is made.
  + **Warning**: a message reports the issue and the user can finish the manufacturing order anyway.
  + **Blocking**: the manufacturing order cannot be finished.
* **Conformity declaration template**: print template used for the conformity declaration of a finished manufacturing order. Only print templates of the manufacturing order can be selected. The “Conformity declaration” template is provided.

See also [Quality module configurations](https://docs.axelor.com/aos/en/aos/quality/configuration).

### Final control entries

The final control applies to a manufacturing order when a control plan with the “Applicable” status is attached to its product. Maintenance manufacturing orders are not concerned.

The control entries taken into account are the entries based on a control plan of the product and linked:

* either to the manufacturing order: use the **Add a control entry** button of the Quality tab of the manufacturing order;
* or to a tracking number produced by the manufacturing order: use the **Add a control entry** button of the tracking number form.

Only control entries with the “Finished” status count. The final control is:

* **compliant** when a finished control entry linked to the manufacturing order has all its samples compliant, or when each produced tracking number is covered by a finished control entry whose samples are all compliant;
* **not compliant** when a finished control entry has at least one non-compliant sample;
* **missing** in the other cases: no finished control entry, finished control entry with samples not controlled yet, or produced tracking numbers not covered by a compliant control entry. The message then lists the control entries or tracking numbers concerned.

See [Control plan & control entries](https://docs.axelor.com/aos/en/aos/quality/control-plans-entries).

### Finish the manufacturing order

When you click **Finish** on the manufacturing order, or on the last operation that is not finished yet (which also finishes the manufacturing order), the application evaluates the final control according to the company configuration:

* in **Warning** mode, if the final control is not compliant, a message describes the issue and asks whether you want to finish anyway. If you confirm, the manufacturing order is finished and a “Manufacturing order finished without a compliant final control” notification, giving the details of the issue, is sent to the user;
* in **Blocking** mode, if the final control is not compliant, a message says that the manufacturing order cannot be finished, with the reason. Create or finish the required control entries, then finish the manufacturing order again.

### Print the conformity declaration

**Access**: manufacturing order form, **Reports** menu › **Print conformity declaration**

This menu appears when the manufacturing order has the “Finished” status. The declaration can only be printed if the final control is compliant: otherwise, a message explains why it cannot be printed (no applicable control plan attached to the product, non-compliant or missing control entry). The conformity declaration template must be filled in in the quality configuration of the company.

The conformity declaration contains:

* the manufacturing order, the product, the produced quantity, the start and end dates and the sale orders;
* a statement that the manufactured products passed the final quality control and comply with the applicable control plan;
* the table of final controls: control entry, control date, inspector, control plan, tracking numbers, then, for each sample, the characteristic, the reference values, the measured values and the result;
* a signature area (name, date, signature).

Conformity declaration of a finished manufacturing order: manufacturing order header, table of final controls and signature area.

![Conformity declaration of a finished manufacturing order: manufacturing order header, table of final controls and signature area.](https://docs.axelor.com/aos/en/img/en/version-9.2/production/mo-conformity-declaration.png)

## Example: manufacturing order file

### Start, Pause, Finish, Partial finish

On the manufacturing order file :

1. You have created a manufacturing order.
2. The manufacturing order is in ‘Planned’ status (the manufacturing operation has been planned).
3. Click on the ‘Start’ button. It will start the manufacturing.
4. You can start an operation by clicking on a line. Click directly on a line in the ‘Manufacturing operation’ table. The ‘Operation’ window will open. In this window, click on the ‘Start’ button.

info

In addition, the ‘Start’, ‘Pause’ and ‘Finish’ buttons are directly available in the ‘Manufacturing operation’ table in the form of icons for each operation line. It is therefore possible to start an operation without opening the ‘Operation’ window and without clicking on the operation line.

5. In the Operation window, once you have clicked on ‘Start’, the actual start date will be entered.
6. When you press ‘Pause’, you will notice that the time measurement has stopped. You can resume the operation and complete it by clicking on the ‘Finish’ button. Clicking on the ‘Finish’ button completes the actual end and deducts the actual duration of the operation.

If you click on ‘Partial finish’, the operation will be in ‘In progress’ status and the associated stock moves will be carried out.

7. Timesheet lines (Enterprise feature) are created automatically from various entries. As soon as you press Start and End an operation, a timesheet entry is made.

tip

Activate the ‘Generate timesheet line’ function in the Manufacturing app.

Access: Application config → Apps management → Manufacturing, configure → activate the ‘Generate timesheet line’ option.

**Generate timesheet line on manufacturing operations** option appears only when certain options are activated first.

1. Activate “Manage business production”. “Enable timesheet on manufacturing orders” option will appear.
2. Activate “Enable timesheet on manufacturing orders”. “Generate timesheet line on manufacturing operations” option will appear.
3. Activate “Generate timesheet line on manufacturing operations”.

8. The operation is complete. The manufacturing order is also complete.
9. On the manufacturing order file, click on the Stock movements tab: the associated moves have been carried out.
10. On the manufacturing order file, click on the ‘Consumed products’ tab. The consumed products have been tracked.
11. On the Finished Products tab, you will find the finished products that have been manufactured.
12. If this was the Child MO (manufacturing order), go back to the Parent manufacturing order. You will notice on the Parent MO file that the Child MO has the status ‘Finished’.
13. In the example, on the Parent MO file you have the option of carrying out two operations. You can click directly on the ‘Start’ icon located on an operation line. Starting an operation will automatically fill in the actual start date. Completing an operation will automatically fill in the actual end date. Timesheets are generated.

info

Select when the consumption will take place: “at start”.

If the selection is made at the beginning, the stock moves will be carried out.

info

If ‘Manage consumption by phase’ is present in the manufacturing process, resources that are going to be consumed must be added by phase.

Depending on whether or not manufacturing operations have been carried out, stock moves will be carried out consistently.

14. Complete the operations. You will find residual products in the ‘Residual products’ tab. You will find finished products in the ‘Finished products’ tab.

### Consumption monitoring

Manufacturing in AOS is simulated via stock moves. Input moves are linked to the components of the product that will be manufactured. Output moves are linked to a product that has been created from the virtual manufacturing stock location.

When a manufacturing order is planned, in your manufacturing order, you will find in your **Inventory movements** tab, all the stock movements: Inward / Outward / Customer delivery (if there is a linked order).

* **Consumed products** tab allows you to track products that will be consumed and products that are already consumed. You can also update scheduled quantities on the manufacturing order. The manufacturing orders of the semi-finished products defined as components in the BOM are planned from the Multi-level tab (see [Multi-level tab](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders#multi-level-tab)). It is in this tab that you can track or complete the tracking numbers for consumed products to ensure traceability.
* **Finished Products** tab allows you to trace products that will be manufactured (“products to produce” in AOS), manufactured products (i.e.”produced products”) and waste. You can also update planned quantities and the quantities that have been actually produced on the manufacturing order. In the same tab, you can also find “Residual products”.
* **Residual Products**: in this section, you will find the residual products that have appeared after a manufacturing process.

1.1. Finished products tab in the Manufacturing order.

![1.1. Finished products tab in the Manufacturing order.](https://docs.axelor.com/aos/en/img/en/version-8.5/production/mo/02ENFinishedProducts.png)
