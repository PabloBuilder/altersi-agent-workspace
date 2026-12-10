Source: https://docs.axelor.com/aos/en/aos/gdpr

Version: 10.0

Retrieved: 2026-12-08

# GDPR

The **GDPR** app helps your company comply with the General Data Protection Regulation. It handles the requests of people who exercise their right of access or their right to erasure: search for the person among partners, leads and the other configured objects, export of their data or pseudonymisation of their records, then reply by email.

Pseudonymisation replaces personal data with fake values without deleting the records or their links with the invoices, orders or accounting moves that the company must keep. The processing register handles in bulk the data that has exceeded its retention period: depending on its rules, it archives the data, pseudonymises it, or both.

## Key concepts

* **GDPR request**: access or erasure request from a person, with its origin, reply deadline and the records found.
* **Pseudonymisation template**: list of the objects and fields to replace with fake data.
* **Faker API field**: generator of consistent fake data used by pseudonymisation templates.
* **Search configuration**: objects and search keys (name, first name, email, phone) used to find a person.
* **Processing register**: rules that archive and/or pseudonymise the data that exceeds a retention period; both archiving and pseudonymisation are optional.

## Before you start

* Install the **GDPR** app (**Application Config › Apps management**). The installation pre-fills its configuration: reply time (30 days), reply email templates, request origins and search configurations. You only have to choose the **Pseudonymizer**.
* A “GDPR pseudonymiser” pseudonymisation template is provided: adapt it or create your own in **Application Config › Technical maintenance › Pseudonymisation**.
* Configure an outgoing email account to reply to requests.

## Pages in this section

[Pseudonymisation, GDPR requests and processing registerSet up pseudonymisation, process access and erasure requests and archive data with the processing register.](https://docs.axelor.com/aos/en/aos/gdpr/gdpr)
