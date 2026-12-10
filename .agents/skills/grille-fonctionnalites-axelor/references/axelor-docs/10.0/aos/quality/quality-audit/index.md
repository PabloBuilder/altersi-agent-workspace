Source: https://docs.axelor.com/aos/en/aos/quality/quality-audit

Version: 10.0

Retrieved: 2026-12-08

# Links between quality audits, control entries and quality improvements

## Introduction

Quality audits, control entries and quality improvements are linked to other objects of the application to make the Quality module easier to use.

Quality tabs on the related forms make it easier to navigate between these objects.

### Quality audits

**Access**: Quality → Quality audits → Quality audits

**Related to**: it is possible to link an audit to:

* A project;
* A product;
* A partner.

info

**Access**: Sales → Products & Services → Quality tab → view the Quality Audits table

**Quality tab**: for example, when a product is related to a quality audit, this link is visible on the Product sheet in the Quality tab, in the “Quality Audits” table.

**Access**: Purchases → Suppliers → Quality tab → view the Quality Audit table

The same tab with the “Quality Audit” table is available on the Supplier type Partner file. It is therefore also possible to view audits Related to a particular supplier from this table.

Access : Quality → Quality audits → Quality audits.

![Access : Quality → Quality audits → Quality audits.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/qualityauditEN/00AuditQualityEN.png)



Access : Sales → Products & Services → Quality tab → view the Quality Audits table.

![Access : Sales → Products & Services → Quality tab → view the Quality Audits table.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/qualityauditEN/01QualitytabEN.png)

### Control entries

**Access**: Quality → Control entries

**Related to**: the “Related to” field is available on the Control entries form.

For the Control plan, you can select from the “Related to” field:

* A Product;
* ProdProcessLine (for example: Assembly - CM - Proc.- Mém / Quality control / Packaging).

For Inspection Reports, it is possible to select from this field “Related to”:

* Stock Movement (StockMove)
* Stock Movement Line (StockMoveLine)
* Manufacturing Order (ManufOrder)
* Manufacturing Operation (OperationOrder)
* Product (Product)
* Tracking Number (Tracking number)

info

You can also create different control types.

**Access**: Quality → Configuration → Control type

Access : Quality → Control entries. The “Related to” field on the control entries form.

![Access : Quality → Control entries. The “Related to” field on the control entries form.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/qualityauditEN/02RelatedtoEN.png)

### Add a Control entry

info

When you add a Control entry, you must enter a Control plan in the Control plan field. The Control plan must be created in advance from the dedicated menu (Control plans).

**Access**: Quality → Control plans

When you add a Control entry, you must enter a Control plan in the Control plan field. The Control plan must be created in advance from the dedicated menu (Control plans). Access: Quality → Control plans

![When you add a Control entry, you must enter a Control plan in the Control plan field. The Control plan must be created in advance from the dedicated menu (Control plans). Access: Quality → Control plans](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/qualityauditEN/03ENControlPlan.png)

**Add an inspection report**: the “Add a control entry” button is available on the following objects:

1. Stock Movement (StockMove). The stock move form has no “Add a control entry” button. Add the control entry from a line of the stock move (see next item), or select the stock move in the “Related to” field of the control entry form.
2. Stock movement line (StockMoveLine). **Access**: Stock management → Deliveries → Customer deliveries → BL lines tab → click on a Product line → the Stock movement line window will open → in the Quality section, click on the “Add a control entry” button.
3. Manufacturing Order (ManufOrder). **Access**: Manufacturing → Manufacturing orders → click on the Quality tab → click on the “Add a control entry” button.

Alternatively, proceed as follows:

* **Control plan**: create a Control plan (**Access**: Quality → Control plans).
* **Control entry**: open the Control entry file and in the “Control plan” field, add the control plan you have just created (**Access**: Quality → Control entries).
* **Related to**: still on the Control entry form, in the “Related to” field, select ManufOrder (manufacturing order) and specify which manufacturing order it is.
* **Manufacturing order**: open the relevant manufacturing order file. In the Quality tab, in the Control entry table, you will find the Control entry line you have just created. If the line does not appear, remember to refresh the table.

4. Manufacturing operation (OperationOrder). **Access**: Manufacturing → Manufacturing orders → click on a Manufacturing Operation in the “Manufacturing Operations” table → in the Operation pop-up window, you will find the Quality section with the “Add a control entry” button.
5. Product. **Access**: Sales → Products & Services or Application Config → Referential → Products → Products

* Open the Product file.
* On the Product file, you will find the Control plan table
* **Add a control plan**: click on the button to add an inspection range.
* **Add a control entry**: click on the button to add an inspection report.

6. Tracking number

**Access**: Stock management → Configuration → Tracking Numbers → open a tracking number file → open the Quality tab → click on the “Add a control entry” button

note

A control entry created with the “Add a control entry” button is linked to the original record (“Related to” field). This link is kept when you then select the control plan on the control entry.

info

It is possible to add a quality improvement directly from the Control entry file.

### Quality improvement

**Access**: Quality → Quality improvements

On the Quality improvement file, you will find the following fields:

* **Quality control**: open the Identification tab. In the Control section, fill in the Quality control field.
* **Control entry**: open the Identification tab. In the Control section, fill in the Control entry field.

info

It is possible to add a Quality Improvement form directly from the Control entry form.

When creating a Quality Improvement form, fill in:

1. **Type**: for example, product.
2. **Detection**: select a detection, for example, “Causal analysis involving a purchase.”
3. **Create quality improvement**: click on the “Create quality improvement” button. If the selected type had an Inspection Report, it will then be automatically displayed on the Quality Improvement form in the Identification tab.

info

You can link a customer/supplier/product to the Quality Improvement form in the dedicated field (Identification tab).

On a partner's form, in the Quality tab, you will always find all the links to the Quality Improvement form.

Access : Quality → Quality improvements. On the Quality improvement file, you will find the Quality control and Control entry fields.

![Access : Quality → Quality improvements. On the Quality improvement file, you will find the Quality control and Control entry fields.](https://docs.axelor.com/aos/en/img/en/version-8.5/qualityEN/qualityauditEN/04ENQualityImprovement.png)

### Customer Quality

The Customer form also has a Quality tab.

For example:

* A customer has been entered on the Quality Improvement form (Identification tab, Partner section, Customer field).
* Open the file for concerned customer.
* **Quality tab**: in the Quality tab, you will find the “Customer quality improvement” table. Here, you will be able to view all the quality improvements related to the customer.
