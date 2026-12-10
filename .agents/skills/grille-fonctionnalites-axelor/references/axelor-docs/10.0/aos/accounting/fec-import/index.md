Source: https://docs.axelor.com/aos/en/aos/accounting/fec-import

Version: 10.0

Retrieved: 2026-12-08

# FEC Import

## Introduction

**FEC**: “fichier des écritures comptables” in French or the Accounting entries file in English.

The FEC is a document that contains all accounting entries from all journals. In the event of an audit, it must be presented to the tax inspector.

Since January 1, 2014, taxpayers who keep their accounts using computerized systems must present them in the form of electronic files during an audit by the tax authorities (Article L.47 A-I of the Tax Procedures Code).

These accounting entry files must comply with the standards codified in Article A.47 A-1 of the Book of Tax Procedures (source in French: <https://www.economie.gouv.fr/dgfip/outil-de-test-des-fichiers-des-ecritures-comptables-fec>).

## FEC Import

**Access**: Accounting → Configuration → FEC Import

**Access**: Accounting → Configuration → Exports/Imports → Import FEC Type

AOS lets you perform FEC imports.

No prior installation or configuration is necessary: the menu entry is available directly.

caution

Before launching the FEC import, remember to configure a FEC import type beforehand.

### Create an FEC import type

**Access**: Accounting → Configuration → Exports/Imports → Import FEC type

The FEC import type is important because it is involved in field mapping.
Two types of FEC imports are available in AOS by default:

* FEC
* FEC with VAT

info

Users are free to create other types of FEC imports.

### Create an FEC import

Imported entries will have a sequence number that will be reflected on their entry sheet.

**Access**: Accounting → Configuration → FEC Import

1. Create a new FEC import.
2. **Name**: give it a name.
3. **Import FEC type**: define the FEC import type (for example, FEC with VAT).

caution

In order to select a FEC import type, it must be configured beforehand.

4. **Move description**: add a description of the entry if necessary.
5. **Description**: add a description if necessary.
6. **Data file**: select the data file to download.
7. **Validate the generated move**: check this box if you want the imported entries to have the status “Daybook” (**note**: remember to enable the option that allows daybook entries) or the status “Accounted”.

For the imported entries to have the status “Daybook,” this option must be enabled beforehand. If the Daybook option is not enabled, the entries will be accounted.

When the “Validate the generated move” option is enabled, the system will check the consistency of the entries. Entries without anomalies will be validated with the status ‘Daybook’ or “Accounted” and inconsistent entries will be marked as anomalies.

When this option is disabled, imported entries will have the status “New”.

note

For entries to have the Daybook status, you must enable the option in the Accounting application and in the accounting journals.

1. First, enable this option in the Accounting application settings. **Access**: Application config → Apps management → Accounting, configure → click on the company file → in the Accounting entries status section, enable the “Accounting Daybook” option.
2. Next, activate the daybook mode on the journals. **Access**: Accounting → Configuration → Financial → Journals → Configurations tab → activate the “Allow accounting daybook” option

7. **Run FEC Import**: click on the “Import” button. The imported entries can be found in the list of accounting entries (**access**: Accounting → Moves → Moves/Move lines. To find the imported lines, use the filter at the top of the page).

info

It is possible to import all entries at once.

However, data processing may take some time.

In this case, the user can import the entries journal by journal.

note

Negative amounts in the file are normalized at import: a negative debit is recorded as a credit of the same amount (in absolute value), and a negative credit as a debit.

8. **Generate tax lines**: once the entry lines have been imported, you can open an accounting entry and generate the tax lines by clicking on the “Generate tax lines” button (**access**: Accounting → Moves).

1.1. Access : Accounting → Configuration → FEC Import.

![1.1. Access : Accounting → Configuration → FEC Import.](https://docs.axelor.com/aos/en/img/en/version-8.5/accounting/FECimport/02ENImport-FEC.png)
