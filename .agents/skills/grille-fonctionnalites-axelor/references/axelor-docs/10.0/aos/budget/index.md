Source: https://docs.axelor.com/aos/en/aos/budget

Version: 10.0

Retrieved: 2026-12-08

# Budget management

The **Budget** app builds a company's budgets and tracks their consumption. A global budget is split into sections, then into budget lines and budget items, which carry the planned amounts per period. It can be entered manually, created from a template, imported from an Excel file or generated from budget scenarios.

Once the budget is validated, amounts are allocated to its lines through budget distributions, entered on the lines of purchase and sale orders, invoices and accounting moves. AOS computes the committed, realized and available amounts of each line and can warn or block the user when the budget is exceeded. The income and expenditure statement is then printed from the [accounting](https://docs.axelor.com/aos/en/aos/accounting) reports.

## Key concepts

* **Global budget**: top-level budget of a given type (revenue, expense, investment, expense and investment), with the status Draft, Validated structure, Validated or Archived.
* **Section**: group of budget lines, on as many levels as needed.
* **Budget line**: level that carries the accounts, budget key, person in charge and amounts.
* **Budget item**: period and initial amount of a budget line.
* **Budget distribution**: allocation of all or part of an order, invoice or move line to a budget line.
* **Committed, realized and available amounts**: follow-up of budget consumption, updated by orders, invoices and accounting moves.
* **Budget template, scenario and generator**: tools to create budgets from a standard structure and variables.
* **Budget key**: combination of accounts and analytic accounts that automatically identifies the budget line to use.
* **Budget version**: new distribution of the amounts of a budget whose structure is validated (status Validated structure or Validated).

## Before you start

* Install the **Budget** app (**Application Config › Apps management**) and set its options: available budget check, multiple budgets on lines, budget exceed alerts. Installing it also installs the **Contract** and **Employees Management** apps, and therefore **Accounting**, **Purchase**, **Sale** and **CRM** (see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* Configure the company's accounting, as budget lines rely on accounts: see [Accounting app configurations](https://docs.axelor.com/aos/en/aos/accounting/configuration).
* To use budget keys, enable [analytic accounting](https://docs.axelor.com/aos/en/aos/accounting/analytic), then, in the Analytic tab of the company's accounting configuration, check **Enable budget key** and, on the analytic axes to include, **Include in budget key**: see [Budget key](https://docs.axelor.com/aos/en/aos/budget/budget-keys).

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Applies to the link between budgets and projects.

## Pages in this section

[Introduction into budget managementUnderstand budget types, the level structure (global budget, sections, lines, items) and the statuses of a budget.](https://docs.axelor.com/aos/en/aos/budget/overview)

[Configuration of a budgetCreate a budget manually, from a template or by import, or generate it from scenarios with the budget generator.](https://docs.axelor.com/aos/en/aos/budget/budgets)

[Budget distributionAllocate purchases, invoices and moves to budget lines, check available amounts and spread them over several periods.](https://docs.axelor.com/aos/en/aos/budget/distribution)

[Budget follow-upTrack how the committed, realized and available amounts of a budget change with orders, invoices and accounting moves.](https://docs.axelor.com/aos/en/aos/budget/follow-up)

[Budget keyBuild budget keys from accounts and analytic accounts to find the right budget line automatically.](https://docs.axelor.com/aos/en/aos/budget/budget-keys)

[Budget versions managementCreate a new version of a budget, from the Validated structure status onwards, to change its amounts, then switch from one budget version to another.](https://docs.axelor.com/aos/en/aos/budget/versions)

[Budget reportPrint the income and expenditure statement by period and by budget from the accounting reports.](https://docs.axelor.com/aos/en/aos/budget/regulatory-reports)
