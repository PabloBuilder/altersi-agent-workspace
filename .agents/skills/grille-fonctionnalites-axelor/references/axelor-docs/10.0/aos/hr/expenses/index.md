Source: https://docs.axelor.com/aos/en/aos/hr/expenses

Version: 10.0

Retrieved: 2026-12-08

# Expenses and extra hours

## Configuration at the Module Level

Before using the expense reports, be sure you have configured the necessary features.

**Access**: Application Config → Apps Management → Employees Management, configure → click on the Company file → open the Expense tab.

1. **Expense Templates**: in this tab, find templates for expense reports (email notifications that can be automatically sent depending on the status of the expense report).
2. **Kilometric expense product**: this is the default product for kilometric expenses. When you create a kilometric fees line, an expense line will be created with the type of expense you have defined here. Expense types are created and configured in the Expense type menu.

**Access**: HR → Expenses → Configuration → Expense Type

In this menu, find associated expense types. These types are automatically transferred from the entry of an expense report (an airplane ticket, hotels, meals, etc.). These items can be created as a product.

caution

Remember to associate an accounting family for a product that is related to an expense reports, in order to be able to allocate the expense report correctly.

3. **Expense sequence**: go back to the HR configuration page of the company (**access**: Application Config → Apps Management → Employees Management, configure → click on the company file, open Expense tab). In this tab you will find the expense report sequence. The sequence of expense reports will determine a sequence for each expense report.
4. **Kilometric allowance rate**: on the company's HR configuration page, you will also find the kilometric allowance rate. Note that you first need to configure other elements.

* **Kilometric allowance params**: configure the kilometric allowance params (fiscal horsepower). Define the different rates of kilometric allowance. Enter different fiscal horsepowers with a personalized rate for each horsepower. **Access**: HR → Expenses → Configuration → Kilometric Allowance Params. Give a name and a code. Once you have determined the name and the code, you can add a rate that will be associated with the fiscal horsepower.
* **Kilometric allowance rate**: click on the fiscal power contained in the table of kilometric allowance rates. The Kilometric allowance Rate pop-up window will appear. In this window, you will find the rules for kilometric expenses. It is advisable to apply rules for kilometric expenses with a legally defined rate. Note that it is possible to update the rates annually. When you have finished configuring the kilometric allowance rates, return to the employee file.

5. **Benefits and expense reports**: open the employee file (**access** : HR → Employees management → List of Employees → open an Employee file → open “Benefits and expense” tab). In the "Benefits and Expense" tab, you will find the configurations for the employee's vehicle. It is important that the Kilometric allowance params (fiscal horsepower) have been entered beforehand.

info

If activated, an option becomes available in the "Expense Management" application configuration,, for kilometric expenses.

Kilometric expenses correspond to the number of kilometers between the departure and arrival addresses. This number will be automatically calculated thanks to a web service that connects to Google Maps or Open Street Map (determined in the base app, "Interfaces" tab, Mapping section).

1.1. Before using the expense reports, be sure you have configured the necessary features. Access : Application config → Apps Management → Employees Management, configure → click on the Company file → open the Expense tab.

![1.1. Before using the expense reports, be sure you have configured the necessary features. Access : Application config → Apps Management → Employees Management, configure → click on the Company file → open the Expense tab.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/expenses/01Expense-Tab.png)



1.1. Before using the expense reports, be sure you have configured the necessary features. Access : Application config → Apps Management → Employees Management, configure → click on the Company file → open the Extra hours tab.

![1.1. Before using the expense reports, be sure you have configured the necessary features. Access : Application config → Apps Management → Employees Management, configure → click on the Company file → open the Extra hours tab.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/expenses/02Extra-hoursEN.png)

### Configuration of Expense Types and Vehicles

The creation of expense types is necessary for entering a product in an expense report.

Accounting information must be entered in order to "ventilate" (breakdown) an expense report. It is necessary to configure the vehicle(s) before entering the expense reports.

**Access**: HR → Expenses → Configuration → Expense Type

## Executing an Expense Report

info

It is possible to create an expense report in a currency other than the company's currency. For each line of the expense report, as well as for the expense report as a whole, the amounts are displayed in both the selected currency and the company's currency.

When settling the expense report using the “Record a payment” button, the payment entry is generated in the currency of the expense report and then automatically converted into the company's currency.

Furthermore, when project-based billing (Enterprise feature) is used, an invoice is also created in the currency of the expense report.

**Access**: HR → Expenses → Expenses to Validate / Expenses to Ventilate

Enter necessary information on an expense report.

1. General information will be automatically retrieved (the company, the employee, the currency, etc.).
2. **Period**: select a period.
3. **Expenses paid with company’s credit card**: indicate here whether the expense report was paid with the company's credit card or not.
4. **General expenses**: in this tab, enter the products. You can attach a note to a project.

* Select an expense type (configured in advance) and indicate the date of expenditure.
* Remember to enter the amount.
* **To Invoice**: check the box. When active, bill clients especially when it concerns a project.
* **Justification**: attach a justification, if you have one.
* **Comment**: leave a comment when needed.

5. **Kilometric allowances**: you have the possibility to add kilometric expenses to a project on a specific date.

* **K.A.P**: kilometric allowance params (fiscal horsepower). Select a fiscal horsepower (configured in advance).
* **Type**: select a type of kilometric expense (one-way or round-trip).
* **Distance traveled**: enter the distance that has been traveled. The traveled distance can be automatically calculated if you activate the option "Calculate distance with a web service" (see details below).
* **City of departure / arrival**: enter the cities (mandatory field). You can do this manually, or activate an option via Apps Management that will allow calculating the distance automatically. **Access**: Application config → Apps Management → Expense management, configure → activate the option "Compute distance with a web service". When this option is activated, the computation will be done automatically.

tip

The web service must be configured at the level of the Base module.

**Access**: Application config → Apps Management → Base, configure → "Interfaces" tab → Mapping → select a service (Open street map or Google).

Distances computed with Google use the Google "Routes" API. This API must be enabled for your API key in Google Cloud. See [Base app configurations](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration), "Mapping" section.

* **Total A.T.I.**: the total amount of all taxes is calculated automatically if you have activated the option "Compute distance with a web service".

6. **Send expenses**: once you have entered all information, you can send the expense report by clicking on the "Send expenses" button.

info

When you send an expense report, it will appear in the menu "Expenses to Validate" (**access**: HR → Expenses → Expenses to Validate).

### Analytic distribution of expense lines

When analytic accounting is managed ("Manage analytic accounting" option of the Accounting app), each general expense line and kilometric allowance line carries an analytic distribution template. It is displayed in the "Analytic distribution template" column of the "General expenses" and "Kilometric Allowances" tables.

This template is filled in automatically on the line, in the following order:

1. **Employee**: the analytic distribution template of the employee form ("Benefits and expenses" tab, "Expenses" section) takes priority.
2. **Expense type**: if the employee has no template, the template is determined from the expense type (product) of the line for the company: product, then family or accounting account. This requires the analytic distribution type of the company to be "Per product/family/account" or "Free".

The template is determined again, and the analytic distribution of the line recomputed, when you change the expense type, the project or the task of the line. If you select another template on the line, the analytic distribution lines are regenerated from that template.

**Analytic Accounting**: in the "Account information" tab of the expense report, this panel lists, read-only, the analytic lines of all the lines of the expense report ("Related Analytic Movelines" table). It is displayed when the "Manage analytic accounting" option is enabled both in the Accounting app and in the accounting configuration of the expense report's company.

### Refuse or Validate an Expense Report

A manager can see a list of his collaborators' expense reports to validate from the menu “Expenses to validate”.

1. **Refuse**: when a manager refuses an expense report, the entry of a refusal reason will be available. The note will move to the status "Refused". There is a possibility to return the expense report to the draft state.
2. **Validate**: when a manager validates the expense report, it changes its status to "Validated". The expense report can be allocated by the HR manager later; it will be available in the submenu "Expenses to Ventilate".
3. **Ventilate & Account**: once validated, the expense report can be “ventilated”. You can ventilate it and then generate the accounting entries associated with this expense report. Then, click on the “Account” button. Consequently, the accounting information with the date of the entry will appear.

* **Show related moves**: on a validated or reimbursed expense report, this button in the "Account information" tab opens the accounting moves linked to the expense report (ventilation move and payment move). If there is only one move, it opens directly. If no move is linked, a message tells you so.

4. **Register a payment**: indicate a payment method and a payment date to reimburse the expense report. Click on the "Register payment" button. This button is also available when the expense report was paid with the company's credit card ("Expense paid with company's credit card" field).

## Configuration of Templates and Extra hours types

For overtime, open configurations by Company.

**Access**: Application Config → Apps Management → Employees Management, configure → click on the company file → open the "Extra Hours" tab.

Here, you can configure email notifications.

1. **Extra hours notification mail**: here, you have the possibility to attach email templates to notify users of the validation of an overtime request.
2. **Configuration of various extra hour types**: before a user enters an overtime, it is possible to configure its type. Moreover, it is possible to configure an export code for overtime in the "Export" tab of the Employee Management module by company.

### Entering Overtime

Configure the types of overtime beforehand.

**Access**: HR → Extra hours → Extra hours type

1. Give a title.
2. Indicate the increase in %.
3. If this type of overtime is taken into account in the payroll prep, check the box "Export for payroll preparation".
4. **Export code** : remember to enter its export code (the Export Code field appears when you check the payroll prep box). Afterward, open the Extra hours menu to enter extra hours.

**Access**: HR → Extra hours → Extra hours to validate

1. Enter the essential information.
2. **+New**: enter overtime in the Extra hours table by clicking on +New. Indicate the date, the number of hours, and select the extra hours type. You can attach the overtime to a project and provide a description. Confirm the line.
3. **Confirm**: once the entry of overtime is completed at the table level, you can confirm the entry by clicking on the "Confirm" button. Once the form is completed and confirmed, it moves to the "Waiting for validation" status.
4. **Validate / Refuse**: following confirmation, the manager will have a request to validate in the dedicated menu entry. Once the request is validated, the information on validated extra hours will be visible on the extra hours request.

1.1. Configure the types of overtime beforehand. Access : HR → Extra hours → Extra hours type.

![1.1. Configure the types of overtime beforehand. Access : HR → Extra hours → Extra hours type.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/expenses/03ExtrahoursTYPE.png)
