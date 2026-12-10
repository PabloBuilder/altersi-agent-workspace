Source: https://docs.axelor.com/aos/en/aos/project/tasks

Version: 10.0

Retrieved: 2026-12-08

# Create a task

## Create a task: a functional example

caution

In this example on tasks, the user has added task categories to the project sheet.

Follow next steps in order to create tasks on a Project file.

**Access** : Project management → Projects → Projects → **+**

1. **Categories?**: open the Configurations tab, and tick the Categories checkbox in the Task configuration section.
2. **Type of authorized categories**: in the ‘Type of authorized categories’ field, select the categories, for example, ‘Drafting’ and ‘Requirements analysis’.

Then follow these steps to create a new task.

1. **Tasks**: once the categories have been added, open the Tasks tab in order to access Task tree table.
2. **New Task**: click on the ‘New Task’ button. The ‘Task’ window will then open.
3. **Task**: in the Task window, fill in the essential information about your task.
4. Enter the subject.
5. **Project**: in the Project field, link this task to another project, if necessary.
6. **Parent task**: link the task to a parent task. This will allow you to create a tree structure.
7. **Assigned to**: assign this task to a member of this project.
8. **Category**: select a category in the ‘Characteristics’ section, in the ‘Category’ field. In this example, the options are ‘Needs analysis’ and ‘Drafting’.

info

In order to be able to select categories on this field in the ‘Task’ window, make sure you have added categories in the Configuration tab on the Project file.

It's necessary to create categories to select from beforehand. **Access**: Project management → Configuration → Category

9. **Priority**: here, select a priority level (High / Low / Normal / Urgent).
10. **Target version**: indicate the version if it is an IT project.
11. **Start date** and **Due date**: enter the start and due dates.
12. **Task deadline**: a task deadline represents the deadline associated with this assignment.
13. **Label**: add labels so that you can search for tasks more precisely.
14. **Progress**: in this field, enter the percentage of progress.
15. **Time unit**: select a time unit, for example, day or hour.

1.1. Access : Project management → Projects → Projects → +. Open a Tasks tab and add a new line in order to add a new task

![1.1. Access : Project management → Projects → Projects → +. Open a Tasks tab and add a new line in order to add a new task](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/projecttask/01CreateNewTaskProjectFile.jpg)

### Time follow-up tab

In the ‘Task’ pop-up window, you will find other tabs offering other configurations, such as ‘Time follow-up’ tab.

Time follow-up tab allows you to monitor the progress of the task.

1. **Estimated time**: this is an estimated time associated with this task.
2. **Planned time**: the time planned for the completion of this task.
3. **Spent time**: the time that has been spent completing this task.

### Log times tab

On a project file, open the log times tab. The time tracking tab allows you to track the progress of the task.

1. **Estimated time**: Enter the estimated time here. This is the time sold to the customer.
2. **Time spent**: open the time spent tab where you can add lines in order to indicate what task was accomplished and how much time did it take carrying out this task.

### Purchases tab Enterprise

Enterprise feature

This feature is part of the Enterprise edition of Axelor Open Suite. It is not available in the Community edition.

Business project module.

**Show financial data**: click on the button in order to display Purchases tab. In the Purchases tab, you can associate and link purchase orders to a task.

## Create a child task

Open the Tasks tab in a project file. Add a new task that will become child task in Tasks table. When configuring the child task, select a parent task.

1. **New task**: click on the ‘New task’ button.
2. **Subject**: enter the subject. Here, it’s ‘Writing’.
3. **Parent task**: enter the parent task. In the example, it is ‘#28 Functional Audit’.
4. **Assigned to**: assign this task to a team member.
5. **Category**: select a new category. In this example, it is Writing.
6. **Priority**: select the priority (High / Low / Normal / Urgent).
7. **Dates**: select the set of dates. It’s the deadline associated with this mission.

info

**Time unit**: you will notice that the time unit will correspond to the time unit defined in the parent task.

8. Fill in the necessary information in all the tabs as described in the chapter ‘Creating tasks ’.

* Financial data tab (Enterprise feature)

1. Enter the different content of the parent task, for example, in the ‘Product’ field, you will enter ‘Consultant’ instead of ‘Project Manager’.
2. Enter the quantity.
3. Fill in the rest of the missing information.
4. Save your changes.

1.1. Open the Tasks tab in a project file. Add a new task that will become child task in Tasks table. When configuring the child task, select a parent task.

![1.1. Open the Tasks tab in a project file. Add a new task that will become child task in Tasks table. When configuring the child task, select a parent task.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/projecttask/01ENCreate-child-task.png)

### Task tree

While in a project file (Editing mode), in the Tasks tab, click on a child task. Then, open the Tasks tab. There, you will find the Task Tree table.

In the ‘Task Tree’ table you will find a tree structure that has just been created. Here you will find the parent task and the child task. You can click on the parent task to open or hide the child task.

Note that in the header of a task, you can select a parent task. This allows you to organise and subdivide the tasks in a project. As mentioned above, the financial data (Enterprise feature) for a child task is carried over to the parent task.

You can view the task tree via :

* The Tree view tab from within a task, allowing you to view the subjacent child tasks
* The task tab on a project file, to view all tasks and unfold child tickets.

Each task gets a level (‘Level’ field) computed from the tree: for example 1 for a parent task, 1.1 and 1.2 for its sub-tasks. This level is recomputed each time a task is saved and is used to sort the tasks in the Tasks tab of the project. For more details, see [Project management](https://docs.axelor.com/aos/en/aos/project/projects).

1.1. While in a project file (Editing mode), in the Tasks tab, click on a child task. Then, open the Tasks tab. There, you will find the Task Tree table.

![1.1. While in a project file (Editing mode), in the Tasks tab, click on a child task. Then, open the Tasks tab. There, you will find the Task Tree table.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/projecttask/02ENTask-Tree.png)

### Tasks & Tools

On the toolbar at the top of the page, you will find two buttons, Tasks and Tools.

1. **Tasks**: here you will find four available actions.

* **My open tasks**: selecting this action will bring up a list of your currently open tasks.
* **Tasks created by me**: selecting this action displays a list of your tasks that have been created by the user.
* **All open tasks**: selecting this action will display a list of your currently open tasks.
* **All Tasks**: a list of all tasks.

2. **Tools**: the Tools menu offers a number of actions available to the user. Here are a few of them.

**Gantt**: this action allows you to access the Gantt schedule. Here you can create associated tasks and then manipulate them in the Gantt view.

From this view, you can easily :

* Create and organise a task;
* Highlight functional dependencies;
* Easily modify the duration of the task and its start and end dates;
* Easily view the progress associated with the task;
* Print the schedule.

**Task editor**: click on this action to access the task editor. This feature is a way to manage a project's tasks. With the task editor, you can:

* Create new tasks;
* Easily modify their start and end dates;
* Easily view the progress associated with the task;
* Indicate relationships between tasks;
* Easily modify task assignments;
* Easily create a task and a task section/organise by section.

**By status (Kanban view)**: click on this action to display items in Kanban view by status. Here, you can easily move tasks according to their progress.

**By status (calendar):** Click on this action to display items in calendar view. You can create tasks, move them around, and easily view existing tasks on the project.

It is also possible to sort tasks by status. For example, click on "New" to display new tasks, or click on "In progress" to display tasks that are currently being completed.

It is possible to open the calendar view by filtering by section.

**By section**: use this action to sort tasks by section.

**By user:** open the Calendar view associated with each user (this is useful when tasks are distributed among several users). Easily sort by clicking on the user you are interested in to view the associated tasks in Calendar view.

1.1. On the toolbar at the top of the page, you will find two buttons, Tasks and Tools. Multiple actions are available.

![1.1. On the toolbar at the top of the page, you will find two buttons, Tasks and Tools. Multiple actions are available.](https://docs.axelor.com/aos/en/img/en/version-8.5/projectEN/projecttask/02Tasks&Tools1.jpg)

## My projects dashboard

**Access**: Project management › Reportings › My projects

This dashboard shows the tasks assigned to you whose status is not a completed status. They are split into two lists according to their “Due Date”:

* **My tasks to do**: tasks whose due date is today or later;
* **My tasks due**: tasks whose due date has passed.

Tasks without a due date do not appear in either list.

A status is considered completed when the “Completed ?” box is ticked on the status (Project management › Configuration › Task status), or when it is set as the “Completed task status” in the Projects app configuration.

## Overdue and to-do task notifications

A project batch notifies each assignee of the tasks that are coming due and of the overdue tasks.

**Access**: Application config › Batches › Project batches

On the batch record, select the **Notify overdue and to-do tasks** action. A batch of this type, with the code PROJECT\_TASK\_NOTIFICATION, is provided. The **Task notifications** section contains three settings:

* **To-do anticipation (days)**: tasks whose due date falls between today and this number of days are notified as to do (7 days by default).
* **Overdue lookback (days)**: only tasks whose due date has passed within this number of days are notified as overdue; older overdue tasks are ignored (30 days by default).
* **Overdue reminder frequency (days)**: once notified as overdue, the assignee is reminded every N days while the task remains overdue. The value 0, by default, disables reminders.

The **Fetch limit** field sets the number of tasks processed at a time.

Only tasks that have an assignee, a due date and a status that is not completed are processed. For each task, the batch adds the assignee to the task followers and posts on the task a "Task to do" or "Task overdue" notification, tagged **To do** or **Overdue**, with its due date. The assignee receives it in their notifications. A task is notified only once per category for a given due date and assignee: if the due date or the assignee changes, a new notification is sent.

Click **Run batch** to run the batch. To run it automatically, a scheduler launches this batch every day at 6:00 a.m.; check that it is active in the schedulers (see [Management of schedules, modules and help](https://docs.axelor.com/aos/en/aos/admin/schedulers-modules-help)).

PROJECT\_TASK\_NOTIFICATION project batch record: Notify overdue and to-do tasks action and Task notifications section.

![PROJECT_TASK_NOTIFICATION project batch record: Notify overdue and to-do tasks action and Task notifications section.](https://docs.axelor.com/aos/en/img/en/version-9.2/project/batch-projet-notifications-taches.png)
