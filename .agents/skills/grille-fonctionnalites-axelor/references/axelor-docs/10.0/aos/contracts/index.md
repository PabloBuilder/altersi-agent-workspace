Source: https://docs.axelor.com/aos/en/aos/contracts

Version: 10.0

Retrieved: 2026-12-08

# Contracts

The **Contract** app manages your long-term commitments with customers and suppliers: subscriptions, maintenance, rental, recurring services or framework agreements. A contract holds its lines, its invoicing frequency, and its renewal and commitment rules. It can be prefilled from a contract template.

A billing contract generates [invoices](https://docs.axelor.com/aos/en/aos/invoicing/invoices) for each period, with prorata calculation and price revaluation based on indexes. A framework contract is used to generate customer or supplier orders during its term: invoices then come from the orders or the deliveries. YEB/YER contracts calculate the year-end rebates granted to your customers or obtained from your suppliers according to the volumes achieved.

With the **Unchangable contract** option, any change to the invoiced content or the configuration of an active contract goes through a new version, or amendment, activated on a given date. Contract batches invoice, activate, terminate or revaluate contracts in bulk.

## Key concepts

* **Customer contract** and **supplier contract**: commitment with a partner, which holds the lines, the invoicing frequency and the renewal rules.
* **Billing contract**: contract that generates invoices for each period.
* **Framework contract**: contract used to generate customer or supplier orders during its term.
* **Contract template**: reusable configuration used to create similar contracts.
* **Version** or **amendment**: change to an ongoing contract, activated on a given date; the **Customer amendments** menu lists the amendments of customer contracts.
* **Pack lines**: contract lines grouped between a **Start of pack** line and an **End of pack** line, which can show the pack subtotal.
* **YEB/YER contract**: year-end rebate contract, calculated from the purchase or sales volume.
* **Revaluation index**: index used to revise the prices of a contract.
* **Contract batch**: mass process that invoices, terminates, activates or revaluates contracts and their versions.

## Before you start

* Install the **Contract** app (**Application Config › Apps management**). Installing it also installs the **Accounting**, **Purchase** and **Sale** apps, and therefore **CRM** (see [Dependencies between apps](https://docs.axelor.com/aos/en/aos/app-config/base-app-configuration#app-dependencies)).
* Enable the options you need in the Contract app, for example **Invoicing management**, **Renewal management**, **Amendment management**, **Unchangable contract** or **Pack management**.
* Create [contract templates](https://docs.axelor.com/aos/en/aos/contracts/contract-templates) to prefill your contracts.
* Linking a contract to a project is part of business project management (Enterprise feature).

## Pages in this section

[Contract templatesCreate contract templates that hold invoicing, renewal and commitment settings to prefill your contracts.](https://docs.axelor.com/aos/en/aos/contracts/contract-templates)

[Create a contractCreate a customer or supplier contract, fill in its content, then follow its statuses, versions and amendments.](https://docs.axelor.com/aos/en/aos/contracts/contracts)

[YEB/YER ContractsManage year-end rebates with YEB/YER contracts, their lines, their invoicing and their accounting configuration.](https://docs.axelor.com/aos/en/aos/contracts/bfa-rfa-contracts)

[Contract batchInvoice, terminate, activate or revaluate contracts and their new versions in bulk with contract batches.](https://docs.axelor.com/aos/en/aos/contracts/batches)
