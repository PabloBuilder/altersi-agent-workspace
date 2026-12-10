Source: https://docs.axelor.com/aos/en/aos/accounting/reports/accounting-reports

Version: 10.0

Retrieved: 2026-12-08

# Accounting reports

## Introduction

An accounting report allows you to gather the necessary information (dates, product consumption, closing, VAT, etc.) for the purpose of accounting within a company.

Axelor offers many types of accounting reports to meet the needs of your company.

### Creating an accounting report

**Access**: Accounting → Accounting Exports/Reports → Accounting reports

1. **Companies**: enter the company or companies for which the accounting report is being created. By default, the field takes the active company of the user. The selected companies determine the report types offered:

* with a single company, all the report types of this company are offered, including custom report types;
* with several companies, only the custom report types (“Custom state” printing output) linked to at least one of the selected companies are offered.

Changing the companies clears the report type already selected.

2. **Cut-off date**: enter the cut-off date.
3. **Report type**: select the report type, for example, Aged Balance.
4. **Export type**: select the export type (PDF / XLSX / ODS).
5. **Period**: enter the information in the Period section (fiscal year / period / dates). The most commonly used period is the monthly period.

info

The “Fiscal year” field is not mandatory.

6. **Filter**: the “Filter” tab allows you to filter the accounts.

* **Origin currency**: when you want to filter by currency, select the currency. For example, you want to print the aged balance with invoices in dollars.
* **Journal**: select the journal if necessary. This option is non-compulsory.
* **Accounts**: select the financial accounts (you can select several). For example, if you select accounting accounts 411, you will have an aged balance for customers only.
* **Partners**: select the third party (you can select more than one).

7. **Tags**: in the “Tags” section, select tags or general ledger account tags. For example, you can apply a “Key account” partner tag.

info

Tags can be configured in advance.

8. **Printing information**: define the print rules.

* **Amounts**: you can choose to display a detailed amount.

9. **Moves**: select which entries will be displayed when printing.

* **Move statuses**: select the statuses of entries that will be visible when printing.
* **Display closing accounting moves**: enable this option if you want to display closing entries.
* **Display opening accounting moves**: enable this option if you want to display opening entries.

10. **Print**: click on the “Print” button to print the report.

1.1. Access : Accounting → Accounting Exports/Reports → Accounting reports.

![1.1. Access : Accounting → Accounting Exports/Reports → Accounting reports.](https://docs.axelor.com/aos/en/img/en/version-8.5/accounting/AccountReport/EN-Account_Report.png)

### Report types and export types

The types used by accounting reports and the types used by accounting exports are set up in two separate menus.

**Access**: Accounting → Configuration → Exports/Imports → Report types

Report types are selected on accounting reports (Accounting → Accounting Exports/Reports → Accounting reports). Their **Printing output** field offers the reports (trial balance, general ledger, custom state, etc.).

**Access**: Accounting → Configuration → Exports/Imports → Export types

Export types are selected on accounting exports (Accounting → Accounting Exports/Reports → Accounting exports). Their **Printing output** field only offers the export formats:

* Export journal entry -> Administration;
* Export journal entry -> Acc. Soft.;
* Export general balance -> Acc. Soft.;
* Export N4DS.

### Analytic general ledger

The Analytic general ledger is used to analyze all amounts associated with analytical entries on the same axis/analytical account.

info

When entering accounting moves (entries), the analytical features must be enabled on the financial account (on a financial account, in the Settings tab, enable analytic distribution and select the analytic distribution model).

Once these settings have been configured, you will be able to view the Accounts and analytical journals with the axes in the dedicated table, and you can add another one by clicking on **+**.

1. **Filter**: when you are on the Analytical Balance sheet accounting report form, you can filter by several criteria. For an Analytical Balance sheet, it may be useful to filter by analytical accounts/axes rather than by journals. However, if you want to print all the information, there is no need to filter.

### Revenue and expenditure state

1. **Report type**: select the report type. For example, “Revenue and expenditure state”.

caution

In order to print the “Revenue and expenditure state” report, the expenditure budget must be validated. As for invoices, they must be broken down ("ventilated").

2. **Period**: in the period section, enter the period and fiscal year.
3. **Budget**: if you want to filter by budget, select a budget in this field. Otherwise, the report will include all budgets.

caution

When printing, the difference will be updated when the expected amount is less than the actual amount.

### Other features

Depending on the type of report, the user will be able to fill in other fields specific to these types of reports.

1. **Comparative balance**: in the General Balance (Ledger), you can activate the “Comparative balance” option. The comparative balance allows you to compare one year to another.

* **Comparative period**: when the “Comparative balance” option is activated, fill in the “Comparison period” section.

1.1. In the General Balance (Ledger), you can activate the “Comparative balance” option. The comparative balance allows you to compare one year to another. It will make appear Comparative period fields.

![1.1. In the General Balance (Ledger), you can activate the “Comparative balance” option. The comparative balance allows you to compare one year to another. It will make appear Comparative period fields.](https://docs.axelor.com/aos/en/img/en/version-8.5/accounting/AccountReport/02ENComparedBalance.png)
