Source: https://docs.axelor.com/aos/en/aos/project/projects

Version: 10.0

Retrieved: 2026-12-08

# Create and configure a project

## Introduction

At Axelor, a project and a business project (Enterprise feature) are two distinct things and are managed differently. The purpose of a project is to be managed internally, whereas a business project is attached to a customer.

## Organisation of the Project Management menu and form

**Access**: Project management → Projects → Projects

The menus and form views (project, business, tasks) are organised to make them easier for users to understand and navigate.

1. **Show planning**: at the top of the page, click on the ‘Show planning’ button for direct access to task planning.
2. Find the tabs grouped together on the Project file: Overview / Dashboard / Tasks / Wiki / Check list / Roadmap / Configurations.

info

The project dashboard and the ‘Activities’ panel are located in a dedicated ‘Dashboard’ tab. This tab gathers the project indicators (Task tracking, Members, Spent time, Subprojects) and, once the project has been saved, the ‘Activities’ panel. Its content is only loaded when the tab is opened, which speeds up the opening of the project form.

3. Find a group of buttons in the same dashlet (Tasks tab): +New task / +New ticket / Remove lines / All tasks.
4. **Configuration tab**: configurations are divided into different panels, offering numerous settings available directly in the Project file.

1.1. At the top of the page, click on the ‘Show planning’ button for direct access to task planning. Configuration tab: configurations are divided into different panels, offering numerous settings available directly in the Project file.

![1.1. At the top of the page, click on the ‘Show planning’ button for direct access to task planning. Configuration tab: configurations are divided into different panels, offering numerous settings available directly in the Project file.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/Configtab&ShowPlanning01.png)

**Project**:

* Project structure (contains Members & Characteristics) ;
* General configuration ;
* Task configuration ;
* View configuration ;
* Custom fields (contains Task fields).

## My active project

### Configurations

**Access** : Application Config → Apps management → Base, configure → in the ‘Activate changes shortcut for’ field, select ‘Active project’.

1. **Activate changes shortcut for**: with the ‘Active project’ value, this configuration displays a list in the top menu bar that lets you quickly change your active project. The items of the active project are then available from the dedicated ‘My project’ menu.

info

**Active project**: a list of projects can be accessed from the top menu bar, next to the favourites (at the very top of the page, next to the ‘Favourites’ icon). The projects that are displayed in this list, are those of which the user is a member. If the user is not a member of any project, the menu will remain hidden.

2. **Active project - user record**: it is also possible to select a user's active project from the user record, in the ‘Active project’ field. When an active project is selected, the displayed elements and derived projects will be updated in these new menus.

## Custom fields management

### Configuration from the Projects app

**Access** : Application config → Apps management → Projects, configure

**Custom fields**: two tables allow you to configure custom fields, either for tasks or projects.

**Required**: when you add a new custom field, click on. the line that has been added to the table. There will be the ‘Required’ box. Tick the ‘Required’ box to specify whether the field will be required.

**Type**: the type of a task custom field can no longer be modified once this field is filled in on at least one existing task. If you change the ‘Select’ or ‘MultiSelect’ type to another type, the selection linked to the field is cleared.

1.1. Access : Application config → Apps management → Projects, configure. Custom fields: two tables allow you to configure custom fields, either for tasks or projects.

![1.1. Access : Application config → Apps management → Projects, configure. Custom fields: two tables allow you to configure custom fields, either for tasks or projects.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/Customfield02EN.png)



1.2. Required: when you add a new custom field, there will be the Required box. Click on the line in the Custom table and tick the Required box to specify whether the field will be required.

![1.2. Required: when you add a new custom field, there will be the Required box. Click on the line in the Custom table and tick the Required box to specify whether the field will be required.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/Required03EN.png)

### Configuration from the project category

**Access**: Project Management → Configuration → Category

**Task fields**: on a project category file, a table allows you to create custom fields for tasks.

### Configuration on a project file

From the Project file, in the Configuration tab, create custom fields for tasks in a ‘Task fields’ table. It is also possible to filter the custom fields that will be used for this project, by selecting the configuration source(s) : Project app / Project / Category.

caution

If the Project option is not selected, the table of custom fields below won’t be accessible.

## Managing task statuses

In a project file, in the Configurations tab, find ‘Task configuration’ panel. There, several task status configurations are possible:

**No status management**: when this option is active, there will no longer be any notion of status associated with the tasks in this project.

**Manage by category**: when this option is active, task status is managed by category. A ‘Type of authorised categories’ field is then displayed to select the authorised categories for this project.

**Manage via the project**: when this option is active, task status management is carried out by the project itself. An ‘Authorised status type’ field is then displayed to select the categories authorised for this project, as well as a ‘Completed task status’ field to determine the status defining the end of a task. Once a task is linked to the project, it is no longer possible to modify this selection.

caution

In order to manage statuses by category, it is necessary to configure the statuses of authorised tasks and the status of completed tasks beforehand, from within the category.

### Task status colour

A colour can be associated with each task status.

**Access**: Project management › Configuration › Task status

On the status file, choose a colour in the ‘Color’ field. In task lists, the status is then displayed as a tag in this colour.

1.1. In a project file, in the Configurations tab, find ‘Task configuration’ panel. There, several task status configurations are possible : no status management / manage by category / manage via project.

![1.1. In a project file, in the Configurations tab, find ‘Task configuration’ panel. There, several task status configurations are possible : no status management / manage by category / manage via project.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/TaskConfig04.png)

## Automatic task progression

### Configuring task progress by status

**Access**: Application config → Apps management → Projects, configure → enable the ‘Enable task progress by status’ option → save the changes and refresh the browser.

**Enable task progress by status**: the ‘Enable task progress by status’ option enables automatic assignment of progress to project tasks by status.

**Default progress**: when this option is ticked, the ‘Default progress’ field (**access**: Project Management → Configuration → Task status) is accessible from the task status and is used to define a default progress percentage per status. When a task changes status, the task progress is then automatically updated with the default status progress.

### Configuring status progress by category

info

In order for 'Enable status progress by category’ option to appear in the Project file, activate ‘Enable task progress by status’ option beforehand in the Projects configurations as mentioned above.

**Access**: Project management → Projects → Projects → Configuration tab, activate the ‘Enable status progress by category’ option.

From the Configuration tab on the project sheet, in the Task Configuration panel, the ‘Enable status progress by category’ option enables the automatic assignment of progress to project tasks by category. When this option is ticked, the automatic progress of tasks in this project is updated according to the status progress configuration in the category.

caution

Configure the progress by status beforehand on a category file.

info

The ‘Progression by status’ table becomes accessible on the category file on a condition : the two options in the Projects app must be activated first.

These features are :

* ‘Enable status management by task category’ ;
* ‘Enable task progress by status’.

1.1. Access: Project management → Projects → Projects → Configuration tab, activate the ‘Enable automatic task progress by category’ option.

![1.1. Access: Project management → Projects → Projects → Configuration tab, activate the ‘Enable automatic task progress by category’ option.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/StatusProgressbyCategory05.png)

## Relation tasks

### Project task relation types

**Access**: Project management → Configuration → Project task relation types

It is possible to configure the types of relation between tasks, by configuring the relation type and the opposing relation (example: Blocked / Blocked by). On a project file, the ‘Project task relation types’ field is used to select a relation type that can be used on this project (by default all).

### Manage relations

**Access**: Project management → Projects / Business project (Enterprise feature) → Project tasks / Business tasks → ‘Manage relation’ tab

Links are defined on a task file in the ‘Manage relations’ tab.

The selection of tasks to relate depends on the configuration of the associated projects: if the two projects have different configurations, the link cannot be generated and an error message will be displayed. Once the link has been generated, you will find the opposite link in the associated ticket.

## Check list

### Check list management

**Access:**

* Project management → Projects → Projects
* Project management → Projects → Project tasks
* Project management → Configuration → Check list templates

**Check list tab**: a ‘Check list’ tab is available on a project or task file. This view is used to create a check list for a task or project. It is also possible to configure check list templates beforehand and use them from within projects or tasks.

## Create a project

A project can be linked to a customer. When it is invoiced (purchases and/or sales made with an external partner), it is a business project (Enterprise feature).

**Access** : Project management → Projects → Projects → **+**

Each project has a workflow. The statuses are as follows: New → In progress → Done → Cancelled → Done paid

1. On the new project file, enter a code.
2. Then enter a name.
3. Select a company that is specific to this project.
4. Select a customer.
5. Select a customer contact.
6. **Parent project**: select a parent project in the dedicated field in the Characteristics section.
7. **Show sub-projects**: open the Configurations tab. Activate this option to display current sub-projects.

1.1. Access: Project management → Projects → Projects. On the image : a project file.

![1.1. Access: Project management → Projects → Projects. On the image : a project file.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/ENProject06.png)

### Tasks tab

The tasks tab is used to manage all the tasks associated with the project.

The Tasks tab only appears once the project has been saved.

Each task gets a level (‘Level’ field) that reflects its position in the tree: 1, 2, 3… for tasks without a parent task, 1.1, 1.2… for the sub-tasks of task 1, 1.1.1 for a sub-task of task 1.1, and so on. Tasks of the same level are numbered in their order of creation. The levels of all the tasks of the project are recomputed each time a task is saved. The tasks of the Tasks tab are sorted by this level: each sub-task appears under its parent task.

You'll find :

* **The plus icon**: create a new child task.
* **The caddy icon** (Enterprise feature): generate a purchase (supplier order). Clicking on it opens the sale quotation form directly.
* **The cross icon**: delete a task.
* **The square icon**: opens a task in a new window.

You can also click on the buttons :

* **New task**: to create a new task.
* **New Ticket**: to create a new ticket.
* **All tasks**: this button opens a new window in list view with all the tasks.

### Planning tab

Use this tab to schedule time for teams.

### Resource booking

From this tab, book physical resources.

### Analytic Tab Enterprise

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business project module.

The Analytic tab allows you to monitor your business analytically.

### Wiki tab

The Wiki tab is used to list essential project information, such as useful links.

### Roadmap tab

The Roadmap tab is used to track versioning. This tab is very useful for IT projects.

### Announcement tab Enterprise

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business support module.

In this tab, list important announcements.

### Configuration tab: configure a project

In the Configuration tab, you will find different features in order to tab to configure a project.

1. **Type of authorized activities**: in general configuration, select an activity. For example, if it is a consulting project, you can authorise access to activities for project leaders, managers and consultants.
2. **Project folders**: it allows you to organise your projects.
3. **Number of hours a day**: in this field, select the number of hours per day. The number of hours per day is taken into account by default for a project. In the example, the number of hours per day has been set to 7.
4. **Project time unit**: select a project time unit. For exemple, a day or an hour.
5. **Type of authorized status**: in the Configuration tab, Task configuration section, you can modify the statuses according to your needs. These statuses will then be added to the project workflow (New / In progress / Completed / Cancelled).
6. **Type of authorized priorities**: modify the statuses associated with the tasks.
7. **Type of authorized categories**: it is also possible to authorise certain types or categories of task.
8. **Time Spent / Enable Gantt View / Kanban View** and other checkboxes: these functions allow you to control the time spent, display the different views, or enable views on the calendar. For example, activating the 'Topic' checkbox will allow you to discuss topics relating to the project.
9. You can also make the project chargeable to HR timesheets (or not).
10. Authorise access to task categories (low / normal / high / urgent).
11. **Custom fields** : in the Configurations tab, you will find custom fields. Custom fields are used to list information specific to your trade. Custom fields can be configured in the application configuration in the Project module.
12. Save the changes you have made.

info

Members features are located in the Configurations tab.

You can easily import project members from the Members tab.

1. Select a team.
2. **Import all members**: if you are importing members, click on the ‘Import all members’ button.
3. **Synchronise**: you can also synchronise the team.

## Create a project from a template

You can create a project template from the menu entry: Project management → Templates → Project templates → +.

1. **Create project from this template**: in a template, you can define default parameters to be applied to a project by clicking on the ‘Create project from this template’ button.
2. There are following parameters :

* In the Task Templates tab, set up default tasks. These templates can be configured from the menu entry Project management → Templates → Task templates.
* Define default Members in the Members tab.
* Default Wiki.
* Define default Configurations: Types of authorised activities / Types of authorised task categories / Project folder / Project allocation on HR timesheets.

1.1. Access : Project management → Templates → Project templates → +. Create a project from a template.

![1.1. Access : Project management → Templates → Project templates → +. Create a project from a template.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/ENTemplate07.png)

## Duplicate a project

From a project file, the ‘Duplicate’ action creates a copy of the project. The tasks of the original project are copied as well, when the copy is saved for the first time, keeping the hierarchy between parent tasks and child tasks.

On the copy:

* the project code is cleared: enter a new code before saving, unless the ‘Generate sequence for project’ option is enabled in the Projects app configuration;
* the copied tasks are linked to the new project: parent tasks, recurrences and dependencies between tasks point to the copied tasks, not to those of the original project;
* the copied tasks get new numbers (‘Enable per project task sequence’ option), starting again from 1 for the new project;
* the active sprint of the tasks is cleared, because sprints belong to the original project;
* sub-projects, wiki pages and resource bookings are not copied.

## Project folders

A project folder is used to group projects together in a common folder.

**Access** : Project management → Configuration → Project folders → **+**

1. Enter a name.
2. Enter a description.
3. Select a project by clicking on the magnifying glass icon. In addition, the project folder can be selected from a project file in the Configuration tab.
