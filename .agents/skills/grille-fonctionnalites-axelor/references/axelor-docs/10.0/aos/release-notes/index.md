Source: https://docs.axelor.com/aos/en/aos/release-notes

Version: 10.0

Retrieved: 2026-12-08

# Release notes for version 10.0

Axelor Open Suite 10.0 was released on 2026-10-30, at the same time as version 9.2. It includes the features of 9.2, described in the [release notes for version 9.2](https://docs.axelor.com/aos/en/9.2/aos/release-notes), and runs on a new version of the platform: Axelor Open Platform 10.

This page presents what changes in 10.0 compared with 9.2.

## Platform

* **Axelor Open Platform 10**: AOS 10.0 runs on version 10.0 of the platform. See the [Axelor Open Platform 10 documentation](https://docs.axelor.com/adk/10.0/index.html).
* **Apps management**: loading and installing the apps and importing their data (**Application Config › Apps management**) are now provided by the Axelor Foundation module. AOS no longer depends on Axelor Studio: the Studio is only available when it is added to the application.

## Users

* **Connection history**: every user with a base role can view their own connection history, in their preferences and on their user form. See [Users](https://docs.axelor.com/aos/en/aos/app-config/users#connection-history).

## Upgrade notes

* The migration to Axelor Open Platform 10 is covered by the [AOP technical documentation](https://docs.axelor.com/adk/10.0/index.html).
* Custom reports, scripts and templates referring to the tables or objects of the Studio apps must be updated: the App and Filter objects have moved to Axelor Foundation, and the other app configuration objects stay in AOS, with a new package and new tables.
* To keep using the Studio, the Axelor Studio module must be added to the application.
