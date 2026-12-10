Source: https://docs.axelor.com/aos/en/aos/hr/recruitment

Version: 10.0

Retrieved: 2026-12-08

# Hiring Process

### Create a Job Offer

**Access**: HR → Recruitment → Job positions

Enter the necessary information. Afterwards, you can publish the job offer. Once you have finished creating an offer, you will be able to create a job application.

1. **Job title**: enter a name for the job offer.
2. **Company**: select a company for which the offer will be active.
3. **Location**: indicate where the job offer is located.
4. **Department**: this list is based on the departments that have been configured for a selected company.
5. **Hiring Manager**: specify who will be in charge of managing the recruitment process.
6. **Nb of open jobs**: indicate the number of open positions for this job offer.
7. **Nb of people hired**: this read-only field displays how many people have already been hired for this offer.
8. **Job email**: if email management is configured in the application, this field will automatically create job applications. Every time an email is received at this address, a job application will be created with automatic retrieval of attached documents.
9. **Contract Type**: permanent, temporary, internship, etc. The contract type is configured in the Employee Management app settings.
10. **Position Status**: Executive, Technician, etc.

info

The workflow is displayed at the top of the screen and allows following the job offer cycle. You move from one stage to the next by user action and by clicking the corresponding button on the right side of the screen.

Several statuses are available:

Draft → Open → On hold → Closed → Cancel

1.1. Access : HR → Recruitment → Job positions.

![1.1. Access : HR → Recruitment → Job positions.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/hiring-EN/01Job-position.png)

## Create an application

Once you have finished with the job offer creation, you will be able to create a job application.

**Access**: HR → Recruitment → Applicants

An application compiles information about the person who responded to a job offer.

At the top of the form, the step bar shows the **Hiring stage** of the application. Then enter the candidate's identity and contact details: photo, civility, first name (required), last name, title, function, date of birth, citizenship, family status, email, mobile phone, address and LinkedIn profile.

The rest of the form is organized in tabs: Application information, Career, CV, HR information, Contractual information and Actions.

1.1. Access : HR → Recruitment → Applicants.

![1.1. Access : HR → Recruitment → Applicants.](https://docs.axelor.com/aos/en/img/en/version-8.5/HR-EN/hiring-EN/02Applicant.png)

### Hiring stages

Configure the hiring stages in: HR → Recruitment → Configuration → Hiring Stage.

Example of stages: Received → Interviews → Offered → Hired → Application rejected → Offer rejected → Cancel

When an application is created, its stage is initialized with the “Default hiring status” defined in the Recruitment app configuration.

### Application information tab

1. **Applied job**: the job offer the application responds to. When you select the offer, the offer's manager is copied into the Manager field of the HR information tab.
2. **Source**: in this field, indicate through which channel the application arrived. It is based on a configured list (HR → Recruitment → Configuration → Source).
3. **Application date**: the date on which the application arrived.
4. **Availability from**: the candidate's availability date.
5. **Evaluation**: free-text assessment of the application.

### Career tab

* **Skills**: the skills acquired by the candidate (configured in HR → Recruitment → Configuration → Skills).
* **Languages**: the languages spoken by the candidate.
* **Educations**: the education of the candidate.
* **Experiences**: the candidate's professional experience.
* **Certifications**: the certificates obtained by the candidate.

### CV tab

In this tab, on the application form, you can upload resumes in order to view them.

### HR information tab

1. **Manager**: the person in charge of the recruitment. If the manager is specified within the job offer, this field will be automatically filled.
2. **HR Manager**: the HR employee who follows the application.
3. **Company** and **Company Department**: the company and department concerned by the recruitment.

### Contractual information tab

1. **Contract type**: copied automatically from the job offer.
2. **Current salary**: enter the candidate's current salary (free text field).
3. **Desired Salary (range)**: enter the salary requested by the candidate (free text field).
4. **Currency**: the currency of the salaries.
5. **Proposed contracts**: track the history of all employment contracts offered to the candidate.
6. **Commentary**: enter additional information.

### Actions tab

Plan and manage the events of the application, for example a meeting. The “Create a meeting”, “Create a call”, “Create a task” and “Create a note” buttons create an event linked to the application, and the “Show all events” button displays them. The “Events” table lists the events of the application.

## Hiring a Candidate

When the hiring stage of the application matches the configured hiring status (for example "Hired"), the button **Hire candidate** will appear.

caution

Be sure to configure the hiring statuses in the application settings.

**Access**: Application Config → Apps management → Recruitment, Configure

* **First Step**: to carry out the hiring process, the first step is to set up the Recruitment module in Application Config → Apps management → Recruitment, configure. Once in the menu, select the hiring status (here Hired in the example).
* **Second Step**: when the recruitment stage of an application reaches the status set in the first step, if the candidate's first name is filled in and if no employee has yet been created from this application, a button **Hire candidate** will appear.
* **Third Step**: when you click on the Hire candidate button, a new window appears with the candidate's hiring form.

This is carried out by following a workflow in four stages: Basic information → Employment contract → Leaves and timesheets → User creation.

tip

If you need to customize hiring stages, you can do so in the Hiring stage menu.

**Access** : HR → Recruitment → Configuration → Hiring stage

Configure the sequence (an order of each stage) and the title of each stage.

## Employee Management

When you click on the “Hire candidate” button, a new window appears with the candidate's hiring form (Employee form). Fill in the necessary information. Some information will be automatically transferred.

You will notice that this form consists of several stages: Basic information → Employment contract → Leaves and timesheets → User creation.

### Basic information

1. **Personal information**: enter all personal information specific to the employee who is being hired.
2. **HR Information**: enter settings for the employee file in the ERP.
3. **Manager**: select the manager.
4. **Export code**: an export code is used in the payroll prep to link with the payroll software.
5. **Weekly plannings**: a selection of various schedules configured in the Application Config.
6. **HR manager**: define the employee as a member of the HR team who will then have access to all other employees' information.
7. **External**: with this checkbox, exclude the employee from the lunch voucher calculation. Useful for employees who are external to the company.

### Employment contract

Once you have finished with the basic information, you will move on to the "Employment contract" stage.

1. **Date of hire**: enter the date on which the employee was hired.
2. **Seniority date**: the date considered for seniority. May be earlier than the hire date.
3. **Coefficient for bonus**: set a coefficient that will then be applied to all bonuses.
4. **Profit-sharing beneficiary**: check this box if the employee is to be considered for profit-sharing payments.
5. **Weekly work hours**: the number of weekly work hours on the contract.
6. **Daily work hours**: the number of daily work hours on the contract.
7. **Hourly rate**: the hourly rate on the contract.
8. **Pay Company**: define which company is responsible for the employee's salary.
9. **Executive Status**: Executive / Non-executive.
10. **Employment**: Job title.
11. **Company department**: select a department to which the employee will be assigned.

### Create a new user

**Create new user**: click this button in order to create a new user if the employee is going to use the ERP.

**Attach to**: attach this employee to the user who was previously created by the employer.

**Finish**: Once you have finished filling in all information, you can click on the "Finish" button. Clicking on this button will grant access to a new employee form.
