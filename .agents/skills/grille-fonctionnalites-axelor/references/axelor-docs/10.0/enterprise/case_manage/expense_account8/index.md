Source: https://docs.axelor.com/aos/en/enterprise/case_manage/expense_account8

Version: 10.0

Retrieved: 2026-12-08

# Expenses & Reporting

## Introduction

When you enter an expense report, you can enter a case on each expense report line. It is also possible to mark an expense as ‘to be invoiced’, so that it can be re-invoiced to the customer when the case is invoiced.

**Show financial data**: click on this button in order to have access to the Expenses tab. View the expense reports in the tab. .

**Show expense lines**: open the Expenses tab, then click on this button to view the expense report lines.

How to create an expense report?

1. **Access**: myHR → Expenses → **+**
2. **General expenses**: in the General expenses tab, select a project. Also select an expense type and then enter the start date. Then enter the amount with taxes and the total amount. For example :

* Project: training
* Type of expense: plane ticket
* Departure date: 05/02/2024
* Amount incl. taxes: €1,000
* Amount: €20

3. **Send expenses**: click on the Send expense report button.
4. **Validate**: once the expense claim has been sent, HR will be able to validate it.
5. **Waiting expenses**: once you have validated the expense, go back to the Project file. Open a Project file and click on a ‘Show financial data’ button.

* **Waiting expenses**: you will see that the ‘Waiting expenses’ table is empty.
* **Validated expenses**: the expense that has been validated will be found in the ‘Validated expenses’ table. The details of the expense report will be found in the **Expense Lines** table.

6. **To invoice**: this checkbox will appear when you activate ‘Invoicing expenses’ in the Invoicing tab (‘Show financial data’ button). Tick this box to trigger re-invoicing to the customer when invoicing the case.
7. **To invoice**: On the Expenses file (MyHR), you will be able to choose whether or not the expense note has been invoiced by clicking on it (General expenses tab).

info

To be invoiceable, each element (task, timesheet, expenses, etc.) has to be set with the checkbox "To invoice" as True.

## Project reporting

**Compute project totals**: all the fields in this tab are recalculated when you click the ‘Compute project totals’ button in the Tools menu of the toolbar. A batch can also be used to launch this process.

### Time follow-up

Time follow-up is done at task level and aggregated over the project in the Reports tab.

The unit (day/hour) is defined in the ‘Configuration’ tab of a project, as well as the desired conversion rate between days and hours.

### Financial follow-up

Find the financial follow-up on the Reports tab. Like time tracking, financial tracking is an aggregation of project task data.

In Financial follow-up, you will find following information :

* Project tasks (sold) ;
* Forecast ;
* Real ;
* Project tasks (Landing) ;
* Invoicing (all invoices to the project are taken into account in these calculations).

### Project history

Consult project history in Reporting tab.

info

Note : a ‘Save data to project history’ business batch is available. This batch allows to archive a value of indicators. It will also show the change in values between the last value that has been archived and the last update of the data. This information will be displayed via a pictogram.
