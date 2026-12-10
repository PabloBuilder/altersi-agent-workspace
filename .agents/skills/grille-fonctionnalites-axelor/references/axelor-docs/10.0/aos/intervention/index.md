Source: https://docs.axelor.com/aos/en/aos/intervention

Version: 10.0

Retrieved: 2026-12-08

# Intervention

The **Intervention** app manages the operations carried out at your customers' sites on their [equipment](https://docs.axelor.com/aos/en/aos/assets-management/assets-management): regular maintenance, repairs or one-off interventions. An intervention can come from a customer request or be created directly; it is planned, assigned to a technician, started, suspended if needed, then finished.

Each intervention relies on a questionnaire built from its type and the equipment involved. The answers feed the intervention report. Follow-up actions are set manually on the intervention, with the **Commercial follow-up** (linked to a CRM opportunity), **After sale service sale order follow up** and **Technical follow up** switches. The questionnaire can also be filled in from the mobile app.

[Customer contracts](https://docs.axelor.com/aos/en/aos/contracts/contracts) cover equipment, set the guaranteed intervention and recovery times and generate recurring interventions automatically.

## Key concepts

* **Customer request**: request from a customer recorded with its source, subject, contract and equipment, followed up to the intervention.
* **Intervention**: operation planned at a customer's site, with its type, category, contract, equipment, questionnaire and report.
* **Intervention type**: groups the ranges of questions to ask during the intervention.
* **Range** and **question**: questions asked per piece of equipment or per equipment family, each with an answer type.
* **Contract**: customer contract that covers equipment, sets the guaranteed times and plans recurring interventions.

## Before you start

* Install the **Intervention** app (**Application Config › Apps management**). It relies on the **Contract** and **Employees Management** apps, and therefore also installs, through the Contract app, the **Accounting**, **Purchase**, **Sale** and **CRM** apps (see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* To fill in questionnaires from the mobile app, install the **Axelor Mobile Settings** app and tick its **Intervention** option, disabled by default.
* Describe your customers' equipment in the [Assets management](https://docs.axelor.com/aos/en/aos/assets-management/assets-management) menu.
* Set up intervention types, ranges, questions and answer types in **Intervention › Configuration** (see [Survey generation](https://docs.axelor.com/aos/en/aos/intervention/questionnaires)).

## Pages in this section

[Introduction into Intervention moduleOverview of the Intervention module, from customer equipment to planned interventions, their questionnaires and reports.](https://docs.axelor.com/aos/en/aos/intervention/overview)

[Survey generationSet up the ranges, questions and answer types that generate the questionnaire and report of interventions.](https://docs.axelor.com/aos/en/aos/intervention/questionnaires)

[Configure an interventionCreate, plan and start an intervention, fill in its report and review the equipment involved.](https://docs.axelor.com/aos/en/aos/intervention/interventions)

[Customer requestsRecord customer requests, track their processing and guaranteed times, then generate quotations and interventions.](https://docs.axelor.com/aos/en/aos/intervention/customer-requests)

[Contracts and batchesLink equipment and interventions to customer contracts, set guaranteed times and generate recurring interventions.](https://docs.axelor.com/aos/en/aos/intervention/contracts-batches)
