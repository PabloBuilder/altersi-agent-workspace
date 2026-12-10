Source: https://docs.axelor.com/aos/en/aos/admin

Version: 10.0

Retrieved: 2026-12-08

# Administration

The **Administration** menu is intended for the administrators of the application. Its first purpose is to control who can do what: roles, made of object permissions, field permissions and authorized menus, are given to the user directly or through their group, which is optional. Permissions can also be held directly by the user or by the group. For each user action, the application checks these layers to allow or deny it: without a permission on an object, access is denied. The admin user and the members of the group with the “admins” code are not subject to these checks.

The menu also gives access to the structure of the application: models and their fields, views, menus, actions, selections and translations. These screens help to understand how a form behaves and to adapt it (custom fields, view customization). Schedulers run jobs at regular intervals, for example the batches configured in the apps or the computation of indicators. Installed modules and contextual help are managed from the same menu.

## Key concepts

* **User**: login account to the application, described in [Application Config](https://docs.axelor.com/aos/en/aos/app-config/users).
* **Group**: optional set of users who share the same job, with its roles, permissions, menus and dashboard.
* **Role**: set of rights on a given scope, for example the Sale Read, Sale User and Sale Manager roles provided with the Sale app.
* **Permission**: read, write, create, delete, import or export right on an object, with optional conditions.
* **Field permission**: read, write, import or export right on a field of an object, with hide or read-only conditions.
* **Model and view**: object of the application and screens that display it.
* **Scheduler**: job run automatically according to a Cron expression.

## Before you start

* Create users in **Administration › User management › Users**: see [User management](https://docs.axelor.com/aos/en/aos/app-config/users).
* Define roles, then give them to users, directly or through a group.

## Pages in this section

[Management of rightsAssign access rights by user, group and role, and generate object permissions with the dedicated wizard.](https://docs.axelor.com/aos/en/aos/admin/rights)

[Role managementCreate roles that group permissions, field permissions and authorized menus, and import the roles provided by the apps.](https://docs.axelor.com/aos/en/aos/admin/roles)

[Groups managementCreate user groups per job, give them roles, permissions, menus and a dashboard, and manage their menus with the wizard.](https://docs.axelor.com/aos/en/aos/admin/groups)

[Model & view managementView and customize the models, fields, views, menus, actions, selections and translations of the application.](https://docs.axelor.com/aos/en/aos/admin/models-views)

[Management of schedules, modules and helpSchedule jobs with schedulers and their Cron expression, view the installed modules and add help to views and menus.](https://docs.axelor.com/aos/en/aos/admin/schedulers-modules-help)
