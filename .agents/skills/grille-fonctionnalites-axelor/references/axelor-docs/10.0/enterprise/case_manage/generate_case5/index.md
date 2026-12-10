Source: https://docs.axelor.com/aos/en/enterprise/case_manage/generate_case5

Version: 10.0

Retrieved: 2026-12-08

# Generate a business project from a sale quotation

## Introduction

It is possible to generate a business project from a quotation or a sales order. Generation can also be done automatically if you activate the ‘Automatic Project’ option in the configurations of Job costing app (this app corresponds to ‘Business project management’).

info

The generation of a project can also be done automatically if you activate the **Automatic Project** option in the configurations of Job costing app.

**Access**: Application config → Apps management → Job costing, configure → activate the **Automatic project** option at the very top in the ‘Project generation from sale orders’ section.

## Example: sale quotation

**Access**: Sales → Sale quotation → **+**

1. Select a customer.
2. Enter the necessary information.
3. **Content tab**: then add content.
4. **Detail lines**: click on **+** and add a new line.
5. A Sales Order Line pop-up window will appear.

caution

For the generation of a business project, the content must be of the service type.

In addition, the product must have a ‘Produce’ supply method.

6. **Product**: as mentioned above, the content must be of the service type. For example, Project Manager.
7. **Quantity**: enter the quantity. For example, three days.
8. Click on OK. Save the changes made.

### Project generation method: project only

When you are on a sale quotation form, click on the Business project tab.

info

You can generate a business project from a draft of sale quotation and finalise it with a confirmed order.

1. **Project**: in the Business project tab, you can select a project associated with this customer in the Project field.
2. **Project generation method**: find the different types of project generation in this field. In the example, ‘Project only’ has been selected.
3. **Start date**: enter the project start date here.
4. **Generate project**: once the project has been selected, click on the ‘Generate project’ button.
5. **Project sheet**: a project has been generated. You will be redirected to the Project sheet.
6. **Code**: enter the project code.
7. Modify the project title if necessary.
8. **Task tab**: you will find that this tab is empty and has no data.
9. Proceed to create a project. For more information, use the existing documentation on **Project management: creating a business project/a project.**

note

Some data will be transferred from a sale quotation, such as customer information.

### Project generation method: sub-project per line

Click on the Business project tab when you are on a sale quotation form, .

1. **Project**: in the Business project tab, select a project associated with this customer in the Project field.
2. **Project generation method**: find the different types of project generation in this field. In the example, ‘sub-project per line’ has been selected.
3. **Start date**: enter the project start date here.
4. **Generate project**: once the project has been selected, click on the ‘Generate project’ button.
5. **Project form**: a project has been generated. You will be redirected to the project form.
6. **Code**: enter the project code.
7. Modify the project title if necessary.
8. The customer data has been transmitted correctly.
9. **Display sub-projects**: you will notice the difference between a single project and sub-projects. By activating this option, you will be able to create a sub-project in the ‘Sub-project’ section.
10. **Sub-project**: you can open the sub-project file by clicking on the file. On the file, you will find the parent project which can be found in the Characteristics section.

* The sub-project will have the name associated with the product that was selected beforehand on the sale quotation. For example, ‘147-Project Manager’.

### Project generation method: task per line

When you are on a sale quotation form, click on the Business project tab.

1. **Project**: in the Business project tab, you can select a project associated with this customer in the Project field.
2. **Project generation method**: find the different types of project generation in this field. In the example, ‘Task per line’ has been selected.
3. **Start date**: enter the project start date here.
4. **Generate project**: once the project has been selected, click on the ‘Generate project’ button.
5. **Project form**: a project has been generated. You will be redirected to the project form.
6. **Code**: enter the project code.
7. Modify the project title if necessary.
8. The client data has been transmitted correctly.
9. **Task tab**: in the Task tab, you will find the ‘Task tree’ table with the tasks that have been transmitted.

info

Click on a task line. You will find information associated with a sale quotation.

When you click on a task, the Task window will open. You will find that this task is associated with the service (for example, Consultant).

Still in the Task window, you will find financial data present by default and associated with the selected order/quotation. Click on the Financial Data tab.

### Quotation with a product, type product

1. On a sale quotation, select a product of the type product in the Content tab. Therefore, given its type, it will not have a ‘supply method to produce’.
2. **Business project**: open the Business project tab on a sale quotation form.
3. **Project generation method**: in the example, ‘the task per line’ has been selected.
4. **Generate project**: once the project has been selected, click on the ‘Generate project’ button.
5. **Task tab**: on the project sheet, in the Task tab, in the ‘Task tree’ table, you will only find the quotation lines with the described configuration.

### Project generation method: task by line with a subtask template

**Subtask template**: Project management → Templates → Task templates

In the Task templates list, you will find the various existing task templates.

1. Click on a task. For example, ‘Project management’.
2. By default, the financial data associated with the task corresponds to 2 days (quantity that was defined at creation).
3. If necessary, configure a custom task template by filling in the essential information and defining the parent task.

info

You can define a parent task.

Some task templates can have parent tasks. For example, the ‘Research’ template can have a parent task ‘Project management’.

tip

Items and services can have default task templates assigned to them.

For example, the ‘Feasibility study’ service will have task templates assigned by default (Research and Project Management).

For example:

You have selected a ‘Feasibility study’ service on a sale quotation. What will the result be?

1. On a sale quotation form, add a detail line.
2. **Product**: select ‘Feasibility study’.
3. **Business project**: open the business project tab.
4. **Project generation method**: in the example, ‘The task per line with sub-task templates’ has been selected.
5. **Generate project**: once the project has been selected, click on the ‘Generate project’ button.
6. **Task tab**: on the project sheet, in the Task tab, on the ‘Task tree’ table, you will find the ‘Project management’ task, as the pre-selected service had task templates assigned by default.

The task ‘Project management’ will contain two subtasks, ‘Research’ and ‘Meeting’. They are subtasks because these task templates have ‘Project management’ as their parent task.
