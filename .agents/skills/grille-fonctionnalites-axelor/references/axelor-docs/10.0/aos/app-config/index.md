Source: https://docs.axelor.com/aos/en/aos/app-config

Version: 10.0

Retrieved: 2026-12-08

# Application Config

The **Application Config** menu gathers the settings shared by all the apps of Axelor Open Suite. The functional administrator installs the apps and sets their options there (**Application Config › Apps management**), and manages the master data shared by all modules: partners, products, companies, currencies, sequences…

The **Base** app holds these data and the general settings: multi-company management, addresses, decimals, interfaces with external services (maps, Sirene API, exchange rates), printing and email sending. It is installed first, because all the other apps depend on it. Each other app (Sales, Purchases, Stock, Accounting…) adds its own configuration, general and, depending on the app, per company, and reuses the partners, products and companies defined here. The menu also gives access to tools: database backup and restore, batches, map and indicator configurators.

## Key concepts

* **App**: functional module to install and configure, with a general configuration and, depending on the app, a configuration per company. Installing an app also installs the apps it depends on.
* **Partner**: customer, supplier, prospect or contact, shared by all apps.
* **Product**: product or service that is sold, purchased, stored or manufactured.
* **Company**: legal entity that holds the per-company configurations, the bank details and the documents.
* **User**: login account, linked to roles, companies and, where relevant, a group.
* **Backup**: export of the database, which can be restored on another environment.
* **Indicator**: value computed by a scheduler and displayed on standard views.

## Before you start

* This menu is intended for functional administrators: access rights are set in [Administration](https://docs.axelor.com/aos/en/aos/admin/rights).
* Before installing an app, check the apps it installs along with it: see [Dependencies between applications](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies).
* After each change to the configuration of an app, save then refresh the browser: see [Base app configurations](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration).

## Pages in this section

[Base app configurationsEnable apps and set up the Base app: multi-company, partners, addresses, decimals, products, interfaces and emails.](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration)

[OSM ConfiguratorCreate map views without development by choosing the objects to display, their address field, their filter and the pop-up content.](https://docs.axelor.com/aos/en/aos/app-config/map-configurator)

[Partner FileCreate and set up customer and supplier records: partner types, subsidiaries, invoicing, accounting, outstanding amount and blocking.](https://docs.axelor.com/aos/en/aos/app-config/partners)

[Product fileCreate and set up your products and services: sales, purchases, stock, manufacturing, variants, packs and product models.](https://docs.axelor.com/aos/en/aos/app-config/products)

[API SireneConnect the INSEE Sirene API to fill in a partner record automatically from its SIREN or SIRET number.](https://docs.axelor.com/aos/en/aos/app-config/sirene-api)

[User managementCreate user records: login, group, roles, password, authorization period, and the companies and teams of each user.](https://docs.axelor.com/aos/en/aos/app-config/users)

[Company fileEnable multi-company and fill in the company record: information, per-app configurations, bank details and blocking messages.](https://docs.axelor.com/aos/en/aos/app-config/companies)

[BackupCreate a database backup with its options, download it and restore it on another environment.](https://docs.axelor.com/aos/en/aos/app-config/backup)

[Indicator configurationSet up indicators computed by formula or query, schedule their computation, display them on views and define alerts.](https://docs.axelor.com/aos/en/aos/app-config/indicator-configurator)
