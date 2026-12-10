Source: https://docs.axelor.com/aos/en/aos/accounting/loans-configuration

Version: 10.0

Retrieved: 2026-12-08

# Loan configuration

Loan management tracks the company's bank loans: financial conditions, amortization schedule, posting of installments and year-end closing adjustments. It relies on one or more **loan configurations** per company, which provide the journal, the sequence, the default conditions and the accounts used by the accounting entries.

Using loans is described in [Loans](https://docs.axelor.com/aos/en/aos/accounting/loans).

## Prerequisites

Before creating a configuration, check that the following exist for the company:

* **A sequence** to number the loans. The **Loan** document type is available on sequences.
* **A journal** for the loan entries, for example a miscellaneous operations journal. If the **Authorized functional origin** field of the journal is filled in, add the **Loan** origin (installment entries) and the **Loan closure** origin (closing adjustment entries).
* **The accounts** listed below, active in the company.

## Create a loan configuration

**Access**: Accounting › Loans › Configurations › Loan configurations

The list shows the name, company, journal and sequence of each configuration. Click **+** to create one.

Loan configuration form with the Configuration, Default conditions and Accounts panels (Accounting › Loans › Configurations › Loan configurations).

![Loan configuration form with the Configuration, Default conditions and Accounts panels (Accounting › Loans › Configurations › Loan configurations).](https://docs.axelor.com/aos/en/img/en/version-9.2/accounting/loan-configuration-form.png)

### Configuration panel

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Name** Label identifying the configuration. Required.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Company** Company the configuration applies to. Required.|  |  |  |  | | --- | --- | --- | --- | | **Journal** Journal in which the loan entries are booked. Required.|  |  | | --- | --- | | **Loan sequence** Sequence used to assign the loan reference on validation. | | | | | | | | | |

### Default conditions panel

These values are copied onto a new loan that uses the configuration. They can still be changed on the loan while it is in Draft status.

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Annual interest rate** Annual rate, as a percentage.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Computation mode** Constant payment, Constant capital or In fine (see [Loans](https://docs.axelor.com/aos/en/aos/accounting/loans)).| **Duration in month** Number of monthly installments.|  |  | | --- | --- | | **Monthly insurance amount** Insurance amount added to each installment. | | | | | | | | | |

### Accounts panel

Each field only offers the active accounts of the company, filtered on the technical type of their account type.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Use Usual account Technical type of the account type|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Borrowing debt account** Principal debt owed to the lender, debited with the capital share of each installment. 164 Debt|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Interest expense account** Interest charge of each installment and of the accrued interest at closing. 661 Charge|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Insurance expense account** Insurance premium of each installment. 616 Charge|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Bank account** Cash account credited with the total amount of each installment. 512 Cash|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Accrued interest account** Accrued interest not yet due, recorded at closing. 16884 Debt|  |  |  |  | | --- | --- | --- | --- | | **Prepaid expense account** Share of insurance paid in advance, recorded at closing. 486 All except View | | | | | | | | | | | | | | | | | | | | | | | | | | | |

The accrued interest and prepaid expense accounts are only used by the closing adjustments. To post installments, the journal and the bank account are always required; the borrowing debt, interest expense and insurance expense accounts are only required when the installment has a matching amount (capital, interest or insurance).

## Using the configuration on a loan

* When a loan is created, if the company has only one loan configuration, it is selected automatically. Otherwise, choose it in the **Loan configuration** field, which only offers the configurations of the loan's company.
* When the configuration is selected, the journal, the accounts and the default conditions are copied onto the loan. The accounts are shown, read-only, in the **Accounts** tab of the loan.
* Later changes to the configuration do not affect loans already created: they keep the copied values.
* A loan cannot be validated if no configuration is set or if the configuration has no sequence.
