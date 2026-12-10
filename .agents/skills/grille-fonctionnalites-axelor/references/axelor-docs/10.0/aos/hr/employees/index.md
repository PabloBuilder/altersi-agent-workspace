Source: https://docs.axelor.com/aos/en/aos/hr/employees

Version: 10.0

Retrieved: 2026-12-08

# Employee file

An employee form is created following the hiring of a candidate (click on the "Hire Candidate" button, **access**: HR → Recruitment → Applicants).

**Hiring stage** : in order for the “Hire candidate” button to appear, fill all the fields, and select “Hired” in the “Hiring stage” field.

Additionally, you can directly create this form from the cards/grid view in the list of employees by clicking on the **+** (**access**: HR → Employees Management → List of employees → +New).

The employee form is organized in tabs:

* **General information**: the first tab groups the identity and contact information of the employee.
  + The employee's photo, with the "HR manager" and "External" checkboxes.
  + The identity and contact details of the contact linked to the employee: civility, first name, name, then, in the "Contact details" section, the email, fixed phone, mobile phone and main address.
  + **HR information**: the employee's manager and export code.
  + **Personal information**: birth date, marital status, sex, country, department and city of birth, citizenship, marital name, dependent children, maiden name (if the sex is F), social security number and, if the "Manage multi banks" option of the Base app is enabled, bank details. In read mode, this information is shown as a summary; in edit mode, it is shown as fields to fill in.
  + **Contacts**: work phones and the contact in case of emergency (name, phone and relationship).

HR › Employees Management › List of employees: General information tab of the employee form, with the photo, identity, contact details, HR information and the personal information summary.

![HR › Employees Management › List of employees: General information tab of the employee form, with the photo, identity, contact details, HR information and the personal information summary.](https://docs.axelor.com/aos/en/img/en/version-9.2/hr/employee-general-information.png)

* Various tabs containing specific information, for example, employment contracts, leave list, timesheets, etc. (these tabs correspond to the different functionalities of the HR app, and you can find their own entry menus in the HR app, such as timesheets).

1.1. Accès: HR → Recruitment → Applicants. In order for the “Hire candidate” button to appear, fill all the fields, and select “Hired” in the “Hiring stage” field.

![1.1. Accès: HR → Recruitment → Applicants. In order for the “Hire candidate” button to appear, fill all the fields, and select “Hired” in the “Hiring stage” field.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/EmployeeFile/01Applicant.png)

### Employment Contracts

**Access**: HR → Employees Management → Employment contracts

On each employee form, there is an Employment contracts tab. Open the employment contract on the employee form or open the menu “Employment contracts” that contains all existing contracts.

In this menu, create a new contract by clicking on the “+” to create a new contract or modify an existing one.

The fields "Pay Company" and "Employee" are compulsory. You will then find a list of fields inherent to the work contract, all of which are configurable in the submenu configuration of the "Employees Management" menu.

It is possible to print the contract in PDF if a template if it has been previously specified, and to generate a payroll note from a contract.

The Employment contracts tab of the employee form is divided into several parts:

* Contractual information;
* Plannings;
* Main employment contract: summary of the employee's main employment contract, showing the pay company, executive status, employment and company department. When no main contract is selected, the message "No main employment contract selected" is shown instead.

The Plannings and Main employment contract parts are collapsed by default. Below these parts, the "Employment contracts" table lists all the contracts of the employee.

Employment contracts tab of the employee form: Main employment contract part expanded, with the pay company, executive status, employment and company department summary, then the contracts table.

![Employment contracts tab of the employee form: Main employment contract part expanded, with the pay company, executive status, employment and company department summary, then the contracts table.](https://docs.axelor.com/aos/en/img/en/version-9.2/hr/employee-employment-contracts.png)

info

The employment contract contains important information for payroll preparation, with details on the department, contract type, start dates, probationary periods, etc.

1.1. Accès: HR → Employees Management → Employment contracts.

![1.1. Accès: HR → Employees Management → Employment contracts.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/EmployeeFile/02EmploymentContract.png)

### Leave List

In the Leave List tab on the employee form, you will find the Leave List table, which contains files on leaves. For example, you could find a file for "Legal and Seniority Paid Leave" and another for "Unpaid Leave."

### Timesheets

In this tab, you have the option to define how time is recorded for an employee.

**Time logging preference** : here, add the time recording unit (hours/days/minutes).

**Default activity product** : note that you also have the option to add a product for the time that has been spent.

For more information on timesheets, refer to the dedicated chapter on timesheets.

### Benefits and expenses

In this tab, you will find information about lunch vouchers, expense reports, expense report limits, advances, vehicles, and bonuses. Click on the relevant section to open it.

Regarding lunch vouchers, you can configure the format of the lunch vouchers and their percentage in paper format.

* In the Expenses section, if necessary, fill in the field "Expense paid with company's credit card". When analytic accounting is managed, you can also fill in an "Analytic distribution template": it takes priority on the lines of the employee's expense reports (see the chapter dedicated to expenses).
* In the Vehicle section, enter the mileage counter to calculate mileage expenses.
* In the Bonuses section, calculate the bonuses.

You will find more information in the chapters dedicated to these tabs.

### Training

In the Training tab, you will find the sections Skills, Training, and Appraisals.

* In Skills, you can record acquired skills.
* In Training, you can record a training that took place.
* In the Appraisals section, you will gradually record the employee's evaluations.

### Files

You can manage the files of each employee on their personal file. These files can be inherited from the candidate file (the link will be maintained) or added over time by the HR department.

When you add a file, you can configure several fields.

1. **File type**: the type is configurable, and it indicates whether an expiration date is associated with this file.
2. **File**: upload a file here by clicking the button.
3. **Record date**: the date on which the file was entered. The date can be corrected.
4. **Expiration Date**: this date can be automatically calculated from the recording date or entered manually.
5. **Description**: add a description.

### Medical visit

On the employee form, in the Medical visit tab, you will find the "List of medical visits" table.

Thanks to this tab, the HR department can plan and track the medical visits of its employees.

When you create a new medical visit, you can add a new file in the "List of medical visits" table, as well as advance the visit by updating the statuses (Draft → Planned → Realized → Canceled).

This workflow allows you to follow its progress. Once planned, an event is generated and appears in the schedule of the employee and their manager.

In the "List of medical visits" table, click on + to add a new medical visit. A new pop-up window will open. You will find the following fields:

**Start and End Dates**: these dates will be used to generate the event in the schedule of the employee and their manager.

**Medical visit file**: upload a medical visit file.

**Medical visit reason**: in this field, record information that helps categorize medical visits. Note, there is no automatic process. A medical reason should be configured beforehand (**Access**: HR → Employees management → Configuration)

**Note**: add more information.

**Plan**: click on this button when all the information has been entered to plan the medical visit. Once you have clicked the button, you will see that an event is displayed in the Event field.

info

This event will appear in the calendar. Once the medical visit is completed, the date will be updated.

1.1. In the employee form, in the Medical visit tab, you will find the List of medical visits table.

![1.1. In the employee form, in the Medical visit tab, you will find the List of medical visits table.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/EmployeeFile/03MedicalVisit.png)
