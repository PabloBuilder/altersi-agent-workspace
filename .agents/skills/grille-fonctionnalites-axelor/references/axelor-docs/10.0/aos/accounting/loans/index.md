Source: https://docs.axelor.com/aos/en/aos/accounting/loans

Version: 10.0

Retrieved: 2026-12-08

# Loans

A loan describes a loan granted to the company: amount, rate, duration and amortization mode. From these conditions, AOS computes the monthly schedule (interest, capital, insurance), posts each installment and generates the year-end closing adjustments.

**Access**: Accounting › Loans › Loans

The list shows the reference, company, lender, borrowed amount and status of each loan.

## Prerequisites

A loan configuration must exist for the company, with a journal, a sequence and the accounts. See [Loan configuration](https://docs.axelor.com/aos/en/aos/accounting/loans-configuration).

## Loan statuses

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Status Meaning|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Draft** Setting phase. The conditions can be changed, the schedule is generated with a button and cannot be edited line by line. Simulation and deferral are available.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Validated** The loan has its reference. The conditions are locked. Installments not yet posted can be edited or deferred.|  |  |  |  | | --- | --- | --- | --- | | **Ongoing** At least one installment is posted. The loan moves to this status automatically when the first installment is posted.|  |  | | --- | --- | | **Closed** All installments are posted. The loan moves to this status automatically when the last installment is posted. The schedule can no longer be edited. | | | | | | | | | |

## Create a loan

Click **+** in the loan list. The company and currency are taken from the user's active company.

Loan in Draft status: header, Financial conditions panel and the Actions, Simulation and Deferred side panels.

![Loan in Draft status: header, Financial conditions panel and the Actions, Simulation and Deferred side panels.](https://docs.axelor.com/aos/en/img/en/version-9.2/accounting/loan-form-draft.png)

### Header

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Reference** Assigned on validation, from the sequence of the configuration.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Company** Borrowing company.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Currency** Currency of the loan. Its number of decimals sets the rounding of the amounts.|  |  |  |  | | --- | --- | --- | --- | | **Lender** Partner granting the loan. It is used on the entry lines.|  |  | | --- | --- | | **Loan configuration** Required. Only the configurations of the company are offered. Selecting it copies the journal, the accounts and the default conditions. | | | | | | | | | | | |

These fields can no longer be changed after validation.

### Financial conditions panel

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Borrowed amount** Borrowed capital.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Annual interest rate** Annual rate as a percentage. The monthly rate applied is the annual rate divided by 12.|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Computation mode** Capital amortization mode (see below).|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Duration in month** Number of monthly installments.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **First installment date** Date of the first installment. The following installments fall on the same day of the following months.|  |  |  |  | | --- | --- | --- | --- | | **Monthly insurance amount** Insurance added to each installment.|  |  | | --- | --- | | **Monthly payment** Computed when the schedule is generated: interest and capital of the first installment, excluding insurance. | | | | | | | | | | | | | | | |

The panel is collapsed and its fields are read-only after validation.

### Computation modes

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Mode How it works|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Constant payment** The interest + capital amount is the same for each installment. The capital share grows over time and the interest share decreases.|  |  |  |  | | --- | --- | --- | --- | | **Constant capital** Each installment repays the same capital share (borrowed amount divided by the duration). Interest, and therefore the installment, decreases over time.|  |  | | --- | --- | | **In fine** Installments only include interest. The last installment repays the whole capital. | | | | | | | |

In all modes, the interest of an installment is computed on the remaining debt before the installment. The last installment absorbs rounding differences, so that the remaining debt after the last installment is zero.

## Simulate a loan

The **Simulation** panel, collapsed by default, is available in Draft status. It computes a monthly payment or a capital from the rate, duration, computation mode and insurance entered on the loan, without changing the loan.

* **Compute monthly payment**: from the **Simulated borrowable capital**, computes the **Simulated monthly payment**, insurance included. In Constant capital mode, this is the first and highest installment. In In fine mode, this is the monthly interest.
* **Compute borrowable capital**: from the **Simulated monthly payment**, computes the **Simulated borrowable capital**.

The simulated capital is prefilled with the borrowed amount. The rate, the duration and the amount or monthly payment to simulate must be filled in.

## Generate the schedule

In Draft status, click **Generate schedule**, at the top of the side panel. The amount, rate, duration, computation mode and first installment date must be filled in.

The **Schedule** tab shows one line per installment:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Column Description|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Installment date** Date of the installment.|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Remaining debt before** Capital owed before the installment.|  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Interest** Interest of the installment.|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Capital** Capital share repaid.|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Insurance** Insurance of the installment.|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Total** Interest + capital + insurance.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Remaining debt after** Capital owed after the installment.|  |  |  |  | | --- | --- | --- | --- | | **Accounting entry** Entry of the installment, once posted.|  |  | | --- | --- | | **Manually modified** Checked if the installment was edited manually or created by a deferral. | | | | | | | | | | | | | | | | | | | |

Each new generation fully recomputes the schedule from the conditions entered. The **Totals** panel then shows the sum of the capital, interest, insurance and installment amounts (**Total capital**, **Total interest**, **Total insurance**, **Total paid**). After validation, it also shows the **Remaining debt**.

Schedule tab of an ongoing loan: the first two installments are posted, the next ones show the Post button; the Totals panel is on the right.

![Schedule tab of an ongoing loan: the first two installments are posted, the next ones show the Post button; the Totals panel is on the right.](https://docs.axelor.com/aos/en/img/en/version-9.2/accounting/loan-schedule.png)

### Negotiate a deferral before validation

In Draft status, once the schedule is generated, the **Deferred** panel adds to the schedule a deferral negotiated with the lender on the first installments:

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | **Defer (installments)** Number of deferral installments, inserted at the start of the schedule. The original installments are shifted by the same number of months.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Interest added to remaining debt** If checked, the deferral installments do not pay interest: it is added to the remaining debt. Otherwise, the deferral installments pay the interest.|  |  |  |  | | --- | --- | --- | --- | | **Recompute installments** Visible if the previous box is checked. If checked, the following installments are recomputed on the capital increased by the deferred interest. Otherwise, the original installments are kept.|  |  | | --- | --- | | **Keep insurance** If checked, the insurance remains due during the deferral installments. | | | | | | | | | |

Deferral installments do not repay capital. Click **Apply deferral** to regenerate the schedule with the deferral, or **Remove deferral** to go back to the schedule without deferral.

The deferral is kept each time the schedule is generated again and on validation. After validation, it is part of the schedule and can no longer be cancelled.

## Validate the loan

The **Validate** button, at the top of the side panel, is shown once the schedule is generated. Validation:

* regenerates the schedule from the conditions entered, deferral included;
* assigns the loan reference from the sequence of the configuration;
* sets the **Remaining debt** to the borrowed amount;
* moves the loan to **Validated** status.

Duplicating a loan creates a new loan in Draft status, without reference or schedule.

## Edit installments

In Validated and Ongoing status, the **Interest**, **Capital** and **Insurance** amounts of installments not yet posted can be edited directly in the schedule or on the installment form. Installments cannot be added or deleted, and a posted installment can no longer be edited.

The edited installment is recomputed and checked **Manually modified**, then the following installments are adjusted according to the edited amount:

|  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Edited amount Effect on the installment Effect on the following installments|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | **Interest** The installment total is kept: the repaid capital is adjusted accordingly. They keep their capital share. The last installment repays the balance of the remaining debt.|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Capital** The total and the remaining debt after the installment are recomputed. They are recomputed according to the computation mode, on the new remaining debt and the number of remaining installments.|  |  |  | | --- | --- | --- | | **Insurance** The total is recomputed. They take the new insurance amount. | | | | | | | | | | | |

Amounts cannot be negative, and the repaid capital cannot exceed the remaining debt of the installment.

## Defer installments

In Validated and Ongoing status, the **Deferral** panel defers the next installments not yet posted, for example after a renegotiation with the lender. It has the same fields as the deferral before validation: **Defer (installments)**, **Interest added to remaining debt**, **Recompute installments** and **Keep insurance**.

Click **Defer**: the deferral installments are inserted at the date of the next installment not yet posted and checked **Deferral installment**. They do not repay capital. The following installments are shifted by the same number of months, keeping their amounts, manual edits included, or recomputed if **Recompute installments** is checked.

As long as the next installment to post is a deferral installment, the **Cancel deferral** button deletes the deferral installments not yet posted and moves the following installments back to their original dates. Installments created by a deferral negotiated before validation are not affected.

## Post installments

### From the schedule

On an installment of a validated or ongoing loan, click the **Post** icon at the end of the schedule line. Installments are posted in chronological order: an installment cannot be posted while an earlier installment is not.

The entry is generated and validated in the loan journal (with the Accounted status, or Daybook if the daybook mode is enabled):

* entry date: installment date;
* origin and description: loan reference;
* partner: lender of the loan;
* functional origin: **Loan**.

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Account Debit Credit|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Borrowing debt account (164) Capital |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Interest expense account (661) Interest |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Insurance expense account (616) Insurance |  |  |  | | --- | --- | --- | | Bank account (512) Installment total | | | | | | | | | | | | | | |

A line with a zero amount is not generated. The entry is linked to the installment, in the **Accounting entry** column.

After posting, the **Remaining debt** of the loan takes the value of the remaining debt after the installment. The loan moves to **Ongoing** status with the first posted installment, then to **Closed** status when all installments are posted.

note

The receipt of the borrowed funds is not generated by the loan. It is entered as a standard accounting entry.

### By batch

**Access**: Application Config › Batches › Accounting batches

1. Create a batch with the **Post loan installments** action and select the company.
2. In the **Post loan installments up to a date** panel, fill in **Up to date**. Without a date, today's date is used.
3. Click **Post loan installments**.

The batch posts, in chronological order, all installments not yet posted of the company's validated or ongoing loans whose date is on or before the chosen date. Each installment generates the same entry as a posting from the schedule. The batch report shows the number of installments posted and the number of anomalies.

## Closing adjustments

At fiscal year closing, a batch records for each loan:

* the **accrued interest not yet due**: interest accrued between the last installment and the closing date, computed on the remaining debt after this installment, at the annual rate, on a 360-day basis;
* the **prepaid insurance**: share of the insurance of the last installment covering the period between the closing date and the next installment, pro rata to the number of days.

**Access**: Application Config › Batches › Accounting batches

1. Create a batch with the **Post loan closing adjustments** action and select the company.
2. In the **Loan closing adjustments** panel, fill in the **Closing date**. Without a date, today's date is used.
3. Click **Post loan closing adjustments**.

For each validated or ongoing loan of the company, the batch generates and accounts an entry dated on the closing date, in the loan journal, with the **Loan closure** functional origin:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Account Debit Credit|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Interest expense account (661) Accrued interest |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Accrued interest account (16884) Accrued interest|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | Prepaid expense account (486) Prepaid insurance |  |  |  | | --- | --- | --- | | Insurance expense account (616) Prepaid insurance | | | | | | | | | | | | | | |

The entry is reversed automatically on the day after the closing date, that is the first day of the next fiscal year for a closing date at year end. No entry is generated for a loan with no amount to adjust, nor for a loan that already has a closing entry on the same date. The batch report shows the number of loans adjusted and the number of anomalies.

## Consistency check

In Validated and Ongoing status, the **Consistency check** panel compares the schedule with the entries posted on the borrowing debt account:

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Field Description|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | **Theoretical outstanding capital** Sum of the capital of the installments not yet posted.|  |  |  |  | | --- | --- | --- | --- | | **Debt account balance** Borrowed amount, less the capital debited on the borrowing debt account by the installment entries.|  |  | | --- | --- | | **Gap** Difference between the two amounts. | | | | | | | |

When the gap is not zero, a message states that the theoretical outstanding capital does not match the balance of the borrowing debt account. The amounts are computed when the form is opened.

Consistency check panel of an ongoing loan: theoretical outstanding capital, debt account balance and gap.

![Consistency check panel of an ongoing loan: theoretical outstanding capital, debt account balance and gap.](https://docs.axelor.com/aos/en/img/en/version-9.2/accounting/loan-consistency-check.png)
