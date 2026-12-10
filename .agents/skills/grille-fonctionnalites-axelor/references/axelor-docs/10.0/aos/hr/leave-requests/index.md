Source: https://docs.axelor.com/aos/en/aos/hr/leave-requests

Version: 10.0

Retrieved: 2026-12-08

# Management of leave requests

The management of leave reasons is carried by the reason itself and not by batch processing. A scheduler creation assistant is available in the configuration of the leave management app.

Three leave types are available, with the capability to automatically increment leave counters:

* **Leave managed every month**: a leave counter line will be created every month.
* **Leave managed every year**: a leave counter line will be created every year.
* **Exceptional leave**: no leave counter will be managed for this reason of leave.

Additionally, it is possible to:

* Prorate based on the hire date;
* Annually reset with the possibility to transfer remaining leaves to another reason type (example: leave N → N-1).

In addition, the "Leave correction" action of HR batches allows mass corrections of leaves when needed.

### Configuration of Leave reasons

**Access**: HR → Leave Requests → Configuration → Leave reason

Once the “Leave reason” menu is opened, you can create a leave reason. On the form of leave reason, the following fields are available:

1. **Leave reason**: define the reason for the leave in this field. For example, "Legal paid leave and seniority".
2. **Allow negative value for leaves**: when this option is active, it becomes possible to take a leave even if the leave counter is at 0 or has a negative value.

tip

If you allow negative values for leaves, it’s necessary to activate the configuration in the application.

**Access**: Application Config → Apps management → Leave Management, Configure → activate the option "Allow negative values for employee leaves".

3. **Allow Injection**: this checkbox allows for making a request to inject additional days for a leave reason.
4. **Default day number gain**: number of days added to the employees' counters at each automatic incrementation ("Increment leave" action of HR batches).
5. **Instruction**: this field helps the employee to better understand the purpose of the leave reason when selecting a reason.
6. **Unit**: define the unit of leave. Four units are available. They determine how the duration of leave requests is computed:

* **Days**: working days according to the employee's weekly planning, excluding Saturdays and Sundays, with public holidays deducted;
* **Hours**: working hours according to the employee's weekly planning;
* **Calendar days**: all the days of the period, including weekends and public holidays, regardless of the employee's planning (a half-day counts as 0.5);
* **Business days**: as for the Days unit, but only Sundays are excluded: Saturdays are counted when they are part of the employee's weekly planning.

7. **Can only be selected by HR Management**: in a leave request, this reason for leave will be selectable only by HR. For example, in cases of sickness leave.
8. **Export for payroll preparation**: if the absence type needs to be considered in payroll elements, this box must be checked. When checked, an export code will appear.

tip

If the checkbox “Export for payroll preparation” is not available on the Leave reason file, then it means that it was not activated previously in the app configuration.

**Access**: Application Config → Apps management → Leave Management, Configure → activate the option “Enable payroll preparation export”.

1.1. Accès: HR → Leave Requests → Configuration → Leave reason.

![1.1. Accès: HR → Leave Requests → Configuration → Leave reason.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/LeaveRequestEN/01LeaveReason.png)

### Leave list on an employee form

1. **Leave list**: it’s a tab where you will find a leave list that contains leaves of an employee.

In this tab, track leave requests for each employee based on existing requests. In the "Leave list" table, you can add different types of absences.

For example, in this table, you could have "Leave to justify", "Legal Paid Leave and Seniority", etc.

In this table, you will have three columns: Acquired / Remaining / Waiting for validation.

* **Acquired**: the quantity of acquired days. This number of days can be increased either manually or automatically with a batch.
* **Remaining**: the quantity of remaining days.
* **Waiting for validation**: the days submitted by the employee waiting for its validation.

2. **Allow negative value for leaves**: check this box if you allow the employee to take leaves when his leave counter is at 0 or negative. As mentioned earlier, it is necessary to activate this option at the application configuration level. Once activated, you can check the "Allow negative values" box on the employee's form under the Leave Accounts tab.

**Access**: Application config → Apps Management → Leave Management, configure → activate the option "Allow Negative Values for Employee Leaves".

### Leave Configuration on a Company file

**Access**: Application config → Apps Management → Employees management → open the company file → open the tab “Leaves”

**Leave Requests Notification Email**: activate the notifications via email for leave requests.

For example, the employee's HR manager will receive an email for a leave request. If it is validated, the employee will receive a validation of the leave. Otherwise, they will receive a rejection/cancellation email.

You can add leave templates in the corresponding fields (template for sent leave request / template for validated leave request / template for denied leave request / template for cancelled leave request).

**Leave reason for leave to justify**: select in this field the reasons for absences that need to be justified.

**Leave Batch rules**: in this table, configure the rules of leave batches, linked to the contract type. Use a Groovy formula for the calculations of leaves.

1.1. Accès: Application config → Apps Management → Employees management → open the company file → open the tab “Leaves”.

![1.1. Accès: Application config → Apps Management → Employees management → open the company file → open the tab “Leaves”.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/LeaveRequestEN/02LeavesTab.png)

## Making a Leave Request

**For Employees**: MyHR → Leave Requests

**For HR Manager**: HR → Leave Requests → Leave Requests to Validate

info

The leave request form is identical for the MyRH and HR applications.

By default, the active employee and company are automatically filled in. On the leave request form, you will find the buttons “Send” and “Cancel”.

1. **Reason**: enter the reason for the leave request.

tip

For admin-type users, it may be possible to select ALL types of absences.

2. **Available Quantity**: as soon as you select a reason, the available quantity will be displayed. For example, on the employee's record, in the Leave Counters tab, the employee has taken 10 days and has 3 days remaining. Therefore, the quantity of 3 days will be displayed as the available quantity.
3. **Inject/Consume**: by default, you will find yourself with a request type of "Consume" (i.e., the available quantity will be consumed).
4. **From / To**: select the dates.
5. **Starts on**: define when the leave request starts (in the morning or afternoon).
6. **Ends on**: define when the leave request ends (in the morning or afternoon).
7. **Duration**: based on the provided information, a calculation of the duration will be automatically performed. For example, the duration may be equal to 2 days.
8. **Send**: the "Send" button sends the request to the hierarchical manager listed in the employee's record. Subsequently, the leave request will move to the "Waiting Validation" status.
9. **Cancel**: the "Cancel" button cancels the leave request, and it will automatically move to the "Cancelled" status.

info

The manager will be able to act on their subordinates' requests from a menu entry "Leave Requests to Validate".

From the "Leave Requests to Validate" menu, open the concerned leave request. You can either validate or deny it.

1. **Refuse**: the "Refuse" button triggers the appearance of a popup allowing you to enter a reason for its rejection.

Upon validation of the reason, it will be recorded on the file, and the request will move to the "Denied" status.

The information related to the user and the date of denial will appear on the leave request file.

2. **Validate**: the "Validate" button allows the status to move from "Waiting Validation" to "Validated". The employee's leave list is thus updated. The information related to the user and the date of validation will appear on the leave request file.

tip

If you have configured notification emails at the application configurations level, on the company file in the Leave tab, a notification email will subsequently be sent.

**Leave List Tab**: if you open the Leave List tab on the employee's record (after refreshing it), you will notice that the days of leave contained in the "Leave List" table have been deducted from the remaining days.

1.1. Accès: MyHR → Leave Requests (for employees).

![1.1. Accès: MyHR → Leave Requests (for employees).](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/LeaveRequestEN/03LeaveRequest.png)

### Configuration of Templates

**Access**: Application config → Apps Management → Employees management → open the company file → open the tab “Leaves”

**Email Templates**: in the application configuration by company of the employee management, there is the possibility to configure email templates related to actions in the leave request process (Leave Tab).

**Leave management batch rule list** : this table corresponds to the rules for obtaining seniority leaves. Define rules for obtaining seniority leaves linked to the contract type "Executive" - "Non-executive". The Groovy formula is called in the calculation of these leaves in batches.

### HR Batches (Leave Management Tab)

**Access**: Application Config → Batches → HR batches

The "Leave correction" action of the HR batch adds a number of leave days to a defined population. A batch can be coupled with a scheduler to automate the process.

Example: add 2.5 days of paid leave for all full-time employees.

1. **Action**: select the action "Leave correction". In the Leave Management tab, you have the possibility to fill in several fields.
2. **Leave Reasons** or **Leave type**: select the leave reasons concerned, or a leave type (leave managed every month / every year).
3. **Number of days**: enter the number of days to add, for example 2.5.
4. **Plannings**: associate one or more plannings.
5. **Employees**: select directly the employees benefiting from this type of leave.

The batch is combined with a scheduler, and this scheduler will launch the process at the defined time, and as a result, the increment will be realized through the batch. This increment of acquired days will be visible on the employee's record, in the Leave List tab.

### Automatic leave incrementation

The "Increment leave" action of the HR batch increments the counters of the leave reasons whose **Automatic incrementation** is enabled, for the selected **Leave type** (leave managed every month or every year). For each employee concerned (employees whose weekly planning is one of the leave reason's plannings, or all employees if no planning is set), the number of days added is the leave reason's **Default day number gain**, prorated with the hire date if that option is enabled, minus the imposed days of the period and, depending on the configuration, adjusted by the weekly planning coefficient.

The "Increment leave" batches and their schedulers (monthly and annual) are created from the Leave Management app configuration, with the "Create or update a scheduler" button (**access**: Application Config → Apps management → Leave Management, Configure).
