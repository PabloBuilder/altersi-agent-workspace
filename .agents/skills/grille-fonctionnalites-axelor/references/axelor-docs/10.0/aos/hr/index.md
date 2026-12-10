Source: https://docs.axelor.com/aos/en/aos/hr

Version: 10.0

Retrieved: 2026-12-08

# HR

The **HR** module centralises the administrative management of your employees: employee record, employment contract, files, medical visits, leave counters, bonuses, lunch vouchers and payroll preparation. It also covers the employee journey, from recruitment (job offers, applications, hiring) to training and appraisals.

Employees enter their own leave requests, timesheets, expense reports and extra hours from the **MyHR** menu. Their manager approves them from the **HR** menu, and email templates can notify each step.

Logged times feed the time spent on tasks and [projects](https://docs.axelor.com/aos/en/aos/project/projects). Validated expense reports generate their accounting moves, then are reimbursed. Leave, extra hours, bonuses, lunch vouchers and expense reports to be reimbursed are carried over to payroll preparation, which is exported to your payroll software.

## Key concepts

* **Employee**: central record of each employee, holding personal information, contract, leave counters, benefits and training.
* **Employment contract**: payroll company, contract type, dates, working hours and pay; basis of payroll preparation.
* **Leave reason**: rule used to acquire and count a type of leave, which feeds the employees' leave counters.
* **Leave counter**: balance of an employee for a leave reason, increased by acquisitions and decreased by validated leave.
* **Plannings**: weekly planning (working days and hours) and public holiday planning, set on the company and on the employee; they are used to count leave days.
* **Leave request**: absence requested by an employee and approved by their manager, which updates their leave counter.
* **Timesheet**: time spent by an employee on projects and tasks over a period.
* **Expense report**: general and kilometric expenses of an employee, validated, posted in accounting, then reimbursed.
* **Extra hours**: hours entered by the employee, increased according to their type and approved by their manager.
* **Payroll preparation**: payroll data of an employee for a pay period, exported to the payroll software.
* **Job offer** and **application**: recruitment follow-up up to hiring, which creates the employee record.
* **Training**, **training session** and **appraisal**: development and follow-up of employee skills.

## Before you start

* Install the apps you need in **Application Config › Apps management**: **Employees Management** first, then **Leave Management**, **Timesheet Management**, **Expense Management**, **Extra hours**, **Recruitment**, **Training** and **Appraisal**. **Employees Management** also installs the **Accounting** app, and **Leave Management**, **Timesheet Management**, **Expense Management** and **Extra hours** also install the **Projects** app (see [Dependencies between applications](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* Payroll preparation, lunch vouchers, bonuses and medical visits are enabled by the **Payroll preparation**, **Lunch Voucher**, **Employee bonus** and **Medical visit** boxes in the configuration of the **Employees Management** app.
* Fill in the HR configuration of each company (leave, timesheets, expenses, lunch vouchers, payroll exports) from the configuration of the **Employees Management** app (see [Employee file](https://docs.axelor.com/aos/en/aos/hr/employees)).
* Create a user for each employee who needs to access the **MyHR** menu (see [User management](https://docs.axelor.com/aos/en/aos/app-config/users)).
* Posting expense reports in accounting requires a configured accounting (see [Accounting app configurations](https://docs.axelor.com/aos/en/aos/accounting/configuration)).

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Invoicing time spent and expenses to customers through business projects is part of the Business project module.

## Pages in this section

[Introduction to the HR appOverview of the HR module, from employee records to leave, timesheets, expenses, payroll, recruitment and training.](https://docs.axelor.com/aos/en/aos/hr/overview)

[Employee fileCreate employee records and fill in their employment contract, leave counters, benefits, files and medical visits.](https://docs.axelor.com/aos/en/aos/hr/employees)

[Bonuses / Lunch vouchers / Payroll PreparationCompute employee bonuses and lunch vouchers, then prepare payroll and export it to your payroll software.](https://docs.axelor.com/aos/en/aos/hr/payroll-lunch-vouchers-bonuses)

[Hiring ProcessPublish job offers, track applications through the recruitment steps and hire a candidate to create the employee record.](https://docs.axelor.com/aos/en/aos/hr/recruitment)

[Training and AppraisalCreate trainings and their sessions, register employees, rate their participation and manage their appraisals.](https://docs.axelor.com/aos/en/aos/hr/training-appraisals)

[Management of leave requestsSet up leave reasons and leave counters, then submit, approve or reject employee leave requests.](https://docs.axelor.com/aos/en/aos/hr/leave-requests)

[Batch leave requestCreate leave requests for several employees at once with the Leave request action of the HR batches.](https://docs.axelor.com/aos/en/aos/hr/leave-mass-requests)

[Expenses and extra hoursEnter expense reports and kilometric allowances, get them approved, ventilate them in accounting and manage extra hours.](https://docs.axelor.com/aos/en/aos/hr/expenses)

[TimesheetsEnter and validate employee timesheets, use the Start&Stop timer and configure the Timesheet Management app.](https://docs.axelor.com/aos/en/aos/hr/timesheets)
