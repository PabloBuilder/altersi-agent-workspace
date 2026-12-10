Source: https://docs.axelor.com/aos/en/aos/accounting/reports/custom-reports

Version: 10.0

Retrieved: 2026-12-08

# Custom Reports

## Introduction

Custom reports serve several purposes: first of all, they allow you to quickly build an accounting report without prior knowledge of Birt. On the other hand, custom reports allow users to retrieve journal entries based on rules set in the report type. Finally, custom reports allow the display of a result, which depends on the debit and credit of the journal entries.

For example, in **old custom reports**, the rules in the report type were defined in the following manner:

* by line (a line corresponds directly to a line in the report);
* with the possibility of defining complex rules in JavaScript (for example, the sales margin that follows the formula “sales of goods + direct cost of purchases”);
* simple table with dynamic rows and fixed columns.

In **the new custom reports**, the rules are still defined in the report types. The rules are defined:

* by line (one rule corresponds to one line. For example, a sale including tax will be a rule in the report);
* by column (the same principle now applies to columns. For example, the amount or the percentage);
* by group (for example, a custom rule “group the situation period”);
* with the possibility of defining complex rules in Groovy (allows you to use syntax in AOS. For example, a difference between the situation period and the comparison period).

note

There will be as many lines as there are columns.

info

New features include:

* definition of groups in columns;
* detailing lines by selected accounts/account types;
* calculation of percentages;
* hiding/not calculating certain values;
* application of style by line/column.

### Create a report type

**Access**: Accounting → Configuration → Exports/Imports → Report types

1. **Printing output - Custom state**: on an accounting report, select the “Custom state” print format. As a consequence, the “Column rules” and “Line rules” tables will appear.
2. **Report title**: give the report a title.
3. **Line rules**: add a new line by clicking on **+**.

* **Type**: select the type. For a line rule, this will always be the “Value” type.
* **Rule type**: select the rule type (no value / sum of accounts / custom rule). “No value”: concerns the label, which will be displayed as is. “Sum of accounts”: the sum of all accounts (all the lines you will retrieve).

4. **Result**: select the result. For example, debit-credit.
5. **Account code**: in the Line rule window, enter the account code, for example, 7%. All accounts beginning with 7 will be affected. In addition, you can add a regular expression (SQL).

info

The accounting code field allows you to add all accounts whose code matches the regular expression entered. This regular expression must be in SQL. Useful terms are:

**\_** to replace with any character.

**%** to replace with any character.

**,** to separate multiple expressions with an “OR” logic.

6. **Analytical account code**: enter the analytical code.
7. **Accounting accounts**: select the accounting accounts. The selected accounting account must match the accounting account code.
8. **Column rules**: add a new line by clicking on **+**.

* **Type**: select the type (value/group/group by account).
* **Rule type**: select the rule type (no value/sum of accounts/custom rule).

caution

The information, that has been entered in the line and column rules, must be consistent. If it is not, there will be no results.

9. **Percentage**: it is possible to calculate the percentage. To do this, add a rule and open the Column Rule window.

* **Rule type**: select “Percentage” as the rule type.
* **Column to be used**: in the “Column to be used” field, select the column in which you want to calculate the percentage.

10. **Compute on comparison period**: in the rule pop-up window, Configs tab, enable this option if you want to perform a calculation over a comparison period.
11. **Comparison**: select the data to be used for the comparison. For example, “Previous year.” If you do not want to perform a comparison, select “No comparison.”
12. **Number of periods**: specify the number of periods, for example, 3. The comparison will then be made over 3 years.
13. Fill in the rest of the information and save the changes.

info

You also have the option to detail the lines by account and by selected account type.
For example, you have selected financial account code 7.

When you activate the option to detail the lines by account, the document to be printed will have a column with as many lines as there are financial accounts that begin with the specified code.

tip

In the pop-up window for a column rule, you can enable or disable many options in the Configurations tab.

For example, it is possible to hide/not calculate certain values.

1. In the report type, open a rule line.
2. In the pop-up window, open Configurations.
3. **Hidden**: check the box to hide this column.
4. **Do not compute intersections**: this option must be checked at the line rule and corresponding column rule levels. As a result, their intersection (a cell) will not be calculated.
5. **Compute previous year**: this option allows you to display the content of the second part of the table (with comparison periods) in a column instead of the table, which will be hidden.
6. **Groups without this column**: allows you to exclude the column from groups (you must enter the group code).
7. **Period’s start balance**: before the selected period, view the balance at the beginning of the fiscal year.

Next, open the Accounting Report form. **Access**: Accounting → Accounting Exports/Reports → Accounting reports

Custom reports are created from the same menu as the other accounting reports. In the **Companies** field of the report, you can select one or several companies: with several companies, only the custom report types linked to at least one of the selected companies are offered.

1. **Report type**: select the report type you have just configured.
2. **Fiscal year**: select the fiscal year.
3. **Period**: Select the period.
4. Fill in the rest of the necessary information.
5. **Print**: Click on the “Print” button.
6. On the accounting report ready for printing, you will find all the information that you configured beforehand in the custom rules for the report type.

tip

On the printed accounting report, you can select the style by line/column.

1. On the report type, open a line.
2. In the pop-up window for a rule, click on the Configurations tab.
3. **Style**: select the style.
4. **Priority**: each style will have a priority. The highest priority wins (style interceptions are not managed).

1.1. Access : Accounting → Configuration → Exports/Imports → Report types. Select as Printing output a Custom state

![1.1. Access : Accounting → Configuration → Exports/Imports → Report types. Select as Printing output a Custom state](https://docs.axelor.com/aos/en/img/en/version-8.5/accounting/AccountReport/02EN-CustomReport.png)

### Group type column rule

**Access**: Accounting → Configuration → Exports/Imports → Report types

info

It is possible to have custom rules in your Group type column rules.

In your groups, you can use all the codes from all the elements (line, columns, and groups).

Open the report type and create line rules and column rules.

1. Open a column rule.
2. **Type**: select “Group” as the type.
3. **Rule type**: select the “Sum of accounts” rule type (you must always select the “Sum of accounts” rule type).
4. **Result**: select “Same as line.”

caution

For each line/column rule, you must select the result as “Same as line.”

5. **Compute on comparison period**: enable this option (Configs tab).
6. Next, open the accounting report and select the custom report type you just created.
7. **Print**: click the “Print” button.
