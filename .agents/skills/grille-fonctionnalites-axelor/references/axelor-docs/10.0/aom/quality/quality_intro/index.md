Source: https://docs.axelor.com/aos/en/aom/quality/quality_intro

Version: 10.0

Retrieved: 2026-12-08

# Quality

## Introduction

Use the Quality module to track and complete control reports.

### Tracking control entries

**Access**: Quality → Control entries

On the control entries, you will find:

1. **Filter by sampling date**: use this filter to find a control entry based on the sampling date.
2. **Percentage of report completion**: the percentage of report completion is displayed directly on each report, in a bar that fills up as you go along.
3. **Percentage of survey completion for this sample**: on each survey, you will also be able to see the percentage of survey completion for this sample.
4. **Start the survey**: click on a survey. On the survey form, to start it, click on the icon next to the percentage bar at the top of the page.
5. **Filling method**: once you have started filling in the survey, select a filling method (by sample/by characteristic).

* **By sample**: for each sample, you must go through all the characteristics.
* **By characteristic**: for each characteristic, you must go through all the samples.

6. **Survey completion status**: once the survey has been completed and the filling method has been selected, you will be able to view the survey completion status, which will be displayed.
7. **Buttons at the bottom of the page**: you will find buttons on the survey form. These buttons allow you to navigate between the survey lines depending on the filling mode selected. The icon indicates the type of the next survey: new characteristic or new sample.
8. **Validate**: click on the “Validate” button (in the form of a check mark) to validate compliance.

## Quality module

Starting from the version 8.4, the following feature has been added to the Quality module:

1. Management of non-compliant quality improvement sheets. The following menus are now available:

* Quality → Inspection reports
* Quality → Quality improvement

### Quality improvement menu

1. **Quality improvement**: when you open the Quality improvement menu, the List view will open. In the List view, you can do following actions:

* **+**: click on **+** to create a new record.
* **Search/Status/Severity**: search by author, status, or severity of the record.
* **Edit**: click on the pencil icon to edit the record. Editing is possible as long as the status is at the first level (for example, the “New” status).

tip

Statuses can be configured from AOS. They will be then visible in AOM.

**Access**: Quality → Configuration → Quality Improvement → Statuses

### Quality Improvement - Form View

1. When you create a new Quality Improvement record, you will be taken to the form view.

info

There are several ways to create a Quality Improvement record:

* From the Quality Improvement menu, click **+**.
* From Order/Manufacturing Operation, click the quick action icon.
* From Customer Delivery, click on the quick action icon.
* From Supplier Receipt, click on the quick action icon.

2. **Detection**: select the detection mode in the Detection field.
3. **Type**: select the type (product or system).
4. **Gravity**: select the level of gravity (minor / major / critical).
5. **Analysis Method**: select the analysis method.
6. **Next**: once you have finished filling in this information, click on the “Next” button to proceed to the next step .
7. Next, you will need to configure one of three files. The type of file depends on the selected detection mode:

* Customer;
* Supplier;
* Internal.

9. **Defect**: the new Defect window will open. Enter the defects that have been noticed.

* Enter the defect;
* Enter the quantity of parts that have a defect.
* Add a description if necessary.

10. **Add and continue**: click on the “Add and continue” button to add another defect.

info

**Add and continue**: this button allows you to add multiple defects.

11. **Send**: click on the Send button to send and save.

info

Since version 8.5, new features are now available.

1. Taking into account the web configuration that defines the default IQ detection mode.
   **Access**: Application configuration → Application management → Axelor mobile settings, configure → Quality tab → Default detection for FAQs.

This is a default value when creating a new record.

2. **File management**: file management has been added to defect records. When creating or modifying a defect, you can add files (for example, you can add a photo of a scratch on a product and attach it as evidence). It is possible to attach new files or select existing files.
