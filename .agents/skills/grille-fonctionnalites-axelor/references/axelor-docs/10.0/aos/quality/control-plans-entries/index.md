Source: https://docs.axelor.com/aos/en/aos/quality/control-plans-entries

Version: 10.0

Retrieved: 2026-12-08

# Control plan & control entries

## Introduction

Control plans and control entries are used to check and record results.
Thanks to this function, you can set up and create control plans, create statements, and take and record control results. This makes it possible to provide proof of control for the purchase, production or sale of products or services.

## Configuration - Control type fields

**Access**: Quality → Configuration → Control type fields

A control type field describes a controlled value. It can be:

* a reference value, entered in the control plan. For example, a nominal dimension and its tolerances;
* a value recorded by the inspector on each sample of the control entry. For example, the measured dimension.

The same field can be used by several control types. The form of a field contains the following information:

* **Name**: label of the field, displayed in control plans and control entries. For example, “Nominal dimension”.
* **Code**: key used in the conformity formula of the control type. The code is unique, starts with a letter or an underscore and only contains letters, digits and underscores. For example, “acceptedDimension”.
* **Type**: Decimal, Text, Boolean or Selection. The type determines the input offered in control plans and control entries.
* **Required**: a required field blocks the conformity check as long as its value is empty.
* **Allowed values**: Selection type only. List of the values offered for selection, taken from the characteristics properties (**Access**: Application Config › Referential › Configuration › Characteristics properties). For example: Brand new, Good condition, Scratched, Damaged.

info

As soon as a field is used by control plan or control entry lines, a message says so on its form and its type can no longer be changed. A field attached to a control type cannot be deleted.

Access: Quality → Configuration → Control type fields. Form of a Selection field: name, code, type, Required box and allowed values.

![Access: Quality → Configuration → Control type fields. Form of a Selection field: name, code, type, Required box and allowed values.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/control-type-field.png)

## Configuration - Control types

**Access**: Quality → Configuration → Control type

A control type describes what is controlled and how. It groups the controlled fields and the formula that determines whether a sample is compliant or not compliant.

The control type form contains the following elements:

* **Name**: name of the control type. For example, “Dimension”.
* **Control plan fields**: table of the fields carrying the reference values. These values are entered on each control plan line of this type.
* **Control entry fields**: table of the fields carrying the values recorded by the inspector on each sample.

  In both tables, each line gives the field and its sequence, which sets the display order. You can select an existing field or create one directly from the line, and reorder the lines by drag and drop.
* **Formula description**: plain-language explanation of the conformity rule. It is displayed on the control plan lines and on the sample lines of this type, to guide the inspector.
* **Formula** tab: formula evaluated when the inspector clicks **Check conformity** in the control entry. It must return “true” (compliant) or “false” (not compliant).
* **Formula help** tab: reminder of the syntax and formula examples.

In the formula, reference values are read as “plan.code” and recorded values as “entry.code”, where “code” is the code of the field. A decimal field gives a number, a text field a character string, a boolean field true or false, and a selection field the selected value, whose label is read with “.name”.

**Example**: the “Dimension” control type checks that a measured dimension stays within the tolerance interval defined in the control plan.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Table Field Code Type|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Control plan fields Nominal dimension acceptedDimension Decimal|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Control plan fields Min tolerance minTolerance Decimal|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | Control plan fields Max tolerance maxTolerance Decimal|  |  |  |  | | --- | --- | --- | --- | | Control entry fields Measured dimension mesuredDim Decimal | | | | | | | | | | | | | | | | | | | |

Formula:

```
return (entry.mesuredDim >= plan.acceptedDimension - plan.minTolerance) && (entry.mesuredDim <= plan.acceptedDimension + plan.maxTolerance);
```

Other formula examples:

* `return plan.acceptedExternalCondition == entry.observedExternalCondition;`: the observed external condition must be the one accepted in the control plan (Selection fields).
* `return !plan.isLabelRequired || entry.isLabelPresent;`: when the control plan requires a label, the sample is only compliant if the label is present (Boolean fields).

tip

The “Comment”, “Dimension”, “Label presence” and “External condition” control types are created with their fields when the Quality app is installed. They can be used as models.

Access: Quality → Configuration → Control type. Dimension control type: control plan fields, control entry fields, formula description and Formula tab.

![Access: Quality → Configuration → Control type. Dimension control type: control plan fields, control entry fields, formula description and Formula tab.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/control-type-dimension.png)

## Control plans

**Access** : Quality → Control plans

The control plan is the media that will be included in the control report.

Enter following information :

1. **Code**: mandatory field, free code
2. **Name**: compulsory field, free name
3. **Frequency**: control frequency
4. **Description**: description of control range

caution

Only ranges with ‘Applicable’ status can be used in control reports.

### Control plan lines

A control plan line corresponds to the control of one or more elements of the same type within a control.

Enter following information :

1. **Priority**: optional, line order, free increment.
2. **Type**: control type. It displays the “Control type configuration” section at the bottom of the line.
3. **Characteristic**: control characteristic.
4. **Name**: mandatory, free name given to the control line.
5. **Control device type**: optional, used to select a type of control device to be used for the control. This field only appears if the Manufacturing app is installed.
6. **Customised frequency**: optional, used to customise a control frequency different from the rest of the range for this control operation.
7. **Description**: optional.
8. **Control type configuration**: this section displays the formula description of the control type and the list of its control plan fields, in the order defined on the type. Enter the value of each field with the input matching its type (number, text, checkbox or list of allowed values). These reference values are compared, during the control, with the recorded values to determine whether the control is compliant.
9. **Refresh fields**: if the control type was modified after the line was created (field added, removed or reordered), this button updates the fields of the line. The values already entered are kept.

## Use - control report

**Access**: Quality → Control entries

1. **Step 1**: Create the control statement header

**Name**: mandatory but free, can be a code ;

**Sampling date**: can be modified ;

**Controller**: operator connected ;

**Number of samples**: used to generate as many sample lines as required ;

**Control range**: support range for this control statement.

2. **Step 2**: Generate the samples. Use the ‘Create samples’ button to create and pre-label the sample lines with the elements of the control plan.

### Use - Sampling lines

**Step 3**: fill in the sampling line which contains as many control lines as control plan lines (two in this example).

* **Number**: optional, free ;
* **Reference**: optional, free;
* **Result**: not inspected, compliant or non-compliant.

### Usage - Control lines

**Step 4**: Fill in the fields to be checked. Each sample line displays the formula description of the control type and two tabs:

* **Measures**: the control entry fields of the control type, to be filled in by the inspector. For example, enter the measured value, or tick a box according to the finding made on the part;
* **Targets**: the reference values of the control plan line, read-only. They are read directly from the control plan;
* Use the ‘Check conformity’ button to apply the formula (type of check) and automatically determine whether the check conforms or not. If a required field is empty, the check is blocked and a message lists the missing values.

The result of the sample is updated from its lines: it is “Not compliant” as soon as one line is not compliant, “Compliant” when all the lines are compliant, and stays “Not controlled” as long as one line has not been checked.

Control entry sample line of the Dimension type: formula description, Measures tab filled in, Targets tab and Check conformity button.

![Control entry sample line of the Dimension type: formula description, Measures tab filled in, Targets tab and Check conformity button.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/sample-line-measures.png)

tip

The mobile application makes it easier to enter control reports than the standard web application. It is best used for entering test reports with many test lines in each sample.

## Case study

In this example, you will see how to set up a control type that checks a dimension against a tolerance interval, then use it in a control plan.

**Access**: Quality → Configuration → Control type fields → +New

1. Create the four fields of the control type: “Nominal dimension” (code acceptedDimension), “Min tolerance” (code minTolerance), “Max tolerance” (code maxTolerance) and “Measured dimension” (code mesuredDim), all of the Decimal type and required.

**Access**: Quality → Configuration → Control type → +New

2. **Name**: enter the name of the control type. For example, “Dimension”.
3. **Control plan fields**: add the “Nominal dimension”, “Min tolerance” and “Max tolerance” fields, in this order.
4. **Control entry fields**: add the “Measured dimension” field.
5. **Formula description**: explain the rule to the inspector. For example, “The measured dimension must stay within the interval defined by the nominal dimension, minus the min tolerance and plus the max tolerance.”
6. **Formula**: enter the formula that checks whether the control is compliant or not. Here, `return (entry.mesuredDim >= plan.acceptedDimension - plan.minTolerance) && (entry.mesuredDim <= plan.acceptedDimension + plan.maxTolerance);`.
7. Save. On the control plan lines of the “Dimension” type, the “Control type configuration” section then displays the three reference fields to fill in. On the sample lines of the control entries, the “Measures” tab displays the “Measured dimension” field.

## Other control range parameters

### Control frequency

**Access** : Quality → Configuration → Control plan frequencies → +New

The control plan frequency is used to define how often controls are carried out, or to determine the number of parts to be sampled for a control. They are indicative and will be displayed in the range. In this example, 10% of parts will be sampled.

1. **Sample type**: sampling/systematic. Here, it is ‘sampling’.

tip

If necessary, use the conversion between units to create a mixed frequency.

2. **Sample quantity**: 1.
3. **Unit**: unit.
4. **Frequency of withdrawal**: 10.00.
5. **Unit**: unit.
6. Save.

Access : Quality → Configuration → Control plan frequencies → +New.

![Access : Quality → Configuration → Control plan frequencies → +New.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/controlplanEN/01ControlPlanFrequency.png)

### Control plan characteristics

**Access**: Quality → Configuration → Control plan characteristics

You can then create control plan characteristics. Control plan characteristics are used for information purposes. For example, ‘Surface finish’ and ‘Cleanliness’.

1. Open a new control plan characteristic sheet. Give it a name. Save.

Access : Quality → Configuration → Control plan characteristics. You can then create control plan characteristics. Control plan characteristics are used for information purposes. For example, ‘Longitude’ and ‘Cleanliness’.

![Access : Quality → Configuration → Control plan characteristics. You can then create control plan characteristics. Control plan characteristics are used for information purposes. For example, ‘Longitude’ and ‘Cleanliness’.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/controlplanEN/03ControlPlanCarac.png)

## Control plan

**Access** : Quality → Control plans

Once all the elements are ready, you can create a control plan. A control plan is defined by a code and a name.

1. **Code**: enter a code. For example, GC001.
2. **Name**: enter a name. For example, ‘Training range’.
3. **Frequency**: select a frequency from the drop-down list. Please note that it is necessary to create a frequency beforehand.
4. **Description**: add a description.
5. **Control plan lines**: click on **+** to add a control plan line.

* **Type**: select a control type. Here it is ‘Dimension’. This displays the control plan fields of this type in the “Control type configuration” section.
* **Characteristics**: select the characteristic to be inspected from the list created (Surface condition/Cleanliness). For example, ‘Cleanliness’.
* **Name**: Next, choose a name for the range line. For example, ‘Aspect Control’.
* **Type of control device**: it is possible to add a control device type from the list of machine types in the Axelor Production menu. This field only appears if the Manufacturing app is installed.
* **Custom frequency**: if required, you can modulate the control frequency of this line by a custom frequency, 5% or 1% if necessary.
* **Description**: a description allows you to specify what you expect in terms of appearance and cleanliness control.
* **Control type configuration**: enter the reference values of the control type. For example, for the ‘Dimension’ type: Nominal dimension 50, Min tolerance 0.1, Max tolerance 0.2. These are the reference values which will be compared with the measured value during the control. Use **Refresh fields** to take into account a later modification of the control type; the values already entered are kept.

Control plan line of the Dimension type: the Control type configuration section shows the formula description, the Refresh fields button and the reference values.

![Control plan line of the Dimension type: the Control type configuration section shows the formula description, the Refresh fields button and the reference values.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/control-plan-line.png)

6. **Status**: once you closed the “Control plan line” click on the workflow at the top of the page to define the status of the range. For example, ‘Applicable’.

info

Control plans, like a number of other documents in Axelor, have a workflow that allows you to define the status of the plan. Simply click on a status to change it.

Once the control plan has been created, you can proceed to the control report.

Access : Quality → Control plans.

![Access : Quality → Control plans.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/controlplanEN/02ControlPlan.png)

## Control entries

**Access** : Quality → Control entries → +New

1. **Name**: a record is defined by a name or code, for example RC 001.
2. **Control plan**: select a control plan on which you are going to base this control report.
3. **Number of samples**: you must then define the number of samples to be taken as part of this test.
4. **Create control entry samples**: click on the ‘Create samples’ button to create the samples.
5. **Sample count**: the ‘Control entry samples’ table will then appear on the control statement form. Click on it. A pop-up window will open.

* **Number**: you can add a direct debit number.
* **Reference**: you can add a reference.

6. **Control entry sample lines**: here, click on a line (for example, ‘Dimension check’) to carry out the check and approve conformity. You must go to each control line to record the measurements.

info

Initially, the result is ‘unchecked’. You need to go to each control line to record the measurements.

For a line of the ‘Dimension’ type, measure the part and enter the value in the ‘Measured dimension’ field of the Measures tab. The Targets tab reminds you of the nominal dimension and the tolerances.

**Check conformity**: by clicking on this button, the formula of the control type is applied. The line is compliant if the measured dimension is within the tolerance interval.

**Finish**: once all the samples are checked, finish the control entry to be able to progress the workflow.

When the control entry relates to a stock move line (for example a receipt line), the **Finish** button also updates the conformity of this line: it becomes “Non-compliant” if at least one sample is not compliant, and “Compliant” if all the samples are compliant and the conformity of the line was not filled in yet. The conformity is not changed if the stock move is canceled. See [Non-compliant receptions and quarantine](https://docs.axelor.com/aos/en/aos/quality/non-compliant-receptions).

### Create a control entry from a document

When the Quality app is installed, the **Add a control entry** button is available on the product form (Quality tab), on the tracking number, on the stock move line, on the manufacturing order (Quality tab) and on the operation order. It is also offered directly on each line of the stock move lines table and of the operation orders table.

The button creates a control entry linked to the document, prefilled with the applicable control plan when it exists. If a control entry with the Draft or In progress status already exists for this document, the button opens the list of these entries instead of creating a new one.

### Create a quality improvement from a control entry

The control entry form lists the quality improvements linked to it, in the **Quality improvements** table.

The **Add a quality improvement** button opens a creation window:

* **Type**: “Product” by default.
* **Detection**: proposed according to the origin of the control entry. For a control entry on a supplier receipt line, it is a detection with the Supplier origin; for a customer delivery line, a detection with the Customer origin; otherwise, a detection with the Internal origin. The detection is proposed when a single Product detection exists for this origin.

If quality improvements are already open for this control entry, a message lists them and asks you to confirm the creation of a new one.

For a Product quality improvement, the created form is prefilled from the control entry: the person who detected the defect (the inspector), the non-conforming quantity (the number of non-compliant samples), the product and, depending on the controlled document, the stock move and stock move line, the order and the supplier or customer, or the manufacturing order and operation. See [Quality improvement sheet](https://docs.axelor.com/aos/en/aos/quality/quality-improvements).

Access : Quality → Control entries → +New.

![Access : Quality → Control entries → +New.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/controlplanEN/04ControlEntry.png)
