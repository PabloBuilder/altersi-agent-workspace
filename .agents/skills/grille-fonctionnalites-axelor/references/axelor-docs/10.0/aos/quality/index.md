Source: https://docs.axelor.com/aos/en/aos/quality

Version: 10.0

Retrieved: 2026-12-08

# Quality

The **Quality** app helps you run a quality approach, for example according to the ISO 9001 standard. It covers three needs: controlling (control plans and control entries, compliance control of batches from their characteristics), auditing (quality processes, audits with control points and corrective actions) and handling problems (quality alerts and quality improvements, with defect identification, cause analysis, decisions, action plan and costs).

It relies on the data of the other apps. Control entries and quality improvements are linked to products, suppliers, [stock moves](https://docs.axelor.com/aos/en/aos/stock/stock-moves), tracking numbers and, with the **Manufacturing** app, to [manufacturing orders](https://docs.axelor.com/aos/en/aos/production/manufacturing-orders) and their operations. Non-compliant supplier receipts can be redirected to a quarantine location and automatically create their quality improvements, and quality data feeds the [supplier score](https://docs.axelor.com/aos/en/aos/purchases/supplier-score).

An audit can be linked to a product, a supplier or a project (including a business project, with business project management, Enterprise feature). Linked audits are displayed on the product and supplier forms.

## Key concepts

* **Control plan**: list of the controls to carry out on a product or a production process phase, with their types and frequencies.
* **Control entry**: results of a control, linked to a product, a stock move line, a tracking number, a manufacturing order or a manufacturing order operation.
* **Quality process**: model of control points and corrective actions, copied into audits.
* **Quality audit**: planned control linked to a product, a supplier or a project, with its control points, corrective actions and signature.
* **Quality alert**: report of a problem on a product, with its corrective and preventive actions.
* **Quality improvement**: record used to handle a non-conformity, from defect identification to resolution. When it concerns a supplier, the **Create supplier dispute** button links a [supplier dispute](https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes) to it.
* **Characteristic**: property of a product, of the Measurable, List or Comment type, used to check the compliance of a batch.
* **Required document**: versioned document with a status, linked to a sale order or a project and tracked in the Documents menu. See [Required documents](https://docs.axelor.com/aos/en/aos/documents/documents#required-documents).

## Before you start

* Install the **Quality** app (**Application Config › Apps management**), then create the sequences and reference data: see [Quality module configurations](https://docs.axelor.com/aos/en/aos/quality/configuration). Installing Quality also installs the Supplychain and Employees Management apps: see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies).
* Create your quality teams, whose members are users, for audits and quality alerts.
* Install the **Manufacturing** app to link controls and quality improvements to manufacturing orders and their operations.

## Pages in this section

[Quality module configurationsSet up the Quality app, the sequences and the quality improvement reference data, such as statuses, defects and causes.](https://docs.axelor.com/aos/en/aos/quality/configuration)

[Control plan & control entriesConfigure control types, create control plans and record the control entries that prove your checks.](https://docs.axelor.com/aos/en/aos/quality/control-plans-entries)

[Quality auditsDefine quality processes and their control points, then carry out, sign and validate your quality audits.](https://docs.axelor.com/aos/en/aos/quality/quality-audits)

[Links between quality audits, control entries and quality improvementsLink quality audits, control entries and quality improvements to products, partners, stock moves and manufacturing orders.](https://docs.axelor.com/aos/en/aos/quality/quality-audit)

[Quality alertsReport a problem on a product with a quality alert, define corrective actions and follow its resolution.](https://docs.axelor.com/aos/en/aos/quality/quality-alerts)

[Quality improvement sheetCreate a quality improvement, identify the defect, analyze its causes and follow the action plan and related costs.](https://docs.axelor.com/aos/en/aos/quality/quality-improvements)

[Quality: characteristics and compliance controlConfigure the quality characteristics of products and check the compliance of a batch from its tracking number.](https://docs.axelor.com/aos/en/aos/quality/characteristics)

[Chemical Products safetyFill in the chemical safety data of a product, such as the CLP regulation and hazard statements, in the Safety tab.](https://docs.axelor.com/aos/en/aos/quality/chemical-safety)

[Non-compliant receptions and quarantineRedirect non-compliant receipt lines to a quarantine location and automatically create the matching quality improvements.](https://docs.axelor.com/aos/en/aos/quality/non-compliant-receptions)
