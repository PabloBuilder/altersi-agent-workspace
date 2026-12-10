Source: https://docs.axelor.com/aos/en/aos/app-config/companies

Version: 10.0

Retrieved: 2026-12-08

# Company file

## Enable Multi-company

If you want to manage multiple companies, it is necessary to enable the multi-company option in the configuration of the Base module.

**Access**: Application config → Apps management → Base, configure → activate the "Enable multi-company management" option.

caution

If the multi-company options do not appear at the bottom of each app page, click the "Generate configurations..." button. All existing companies will then be displayed and available for separate configuration.

info

In the case of multi-company, note that the configurations available upon opening an app apply to all companies. However, the configurations specific to each company are available at the bottom of the page in the Company section. Click on a company to add configurations to that particular company.

1.1. Access: Application config → Apps management → Base, configure → activate the 'Enable multi-company management' option.

![1.1. Access: Application config → Apps management → Base, configure → activate the 'Enable multi-company management' option.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/company/01Activate_enable_multicompany.PNG)



1.2. If the multi-company options do not appear at the bottom of each app page (for example, you open the purchase app via Application config → Apps management → Purchases, configure → find company files at the bottom of the page), click the 'Generate configurations...' button. All existing companies will then be displayed and available for separate configuration.

![1.2. If the multi-company options do not appear at the bottom of each app page (for example, you open the purchase app via Application config → Apps management → Purchases, configure → find company files at the bottom of the page), click the 'Generate configurations...' button. All existing companies will then be displayed and available for separate configuration.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/company/02Generate_config.PNG)

## Company file

### Information Tab

**Access**: Application config → Users/Companies → Companies

1. Enter essential information.
2. Attach a third party. This third party can be defined as a customer, supplier, etc. By attaching it, you will find the general information about this third party.
3. In the "Configurations" tab, select the printing settings. Without specifying the printing settings, it will be impossible to save the company's sheet.
4. Once the sheet has been created and saved, module-specific configurations will appear on the right. Accessing these module configurations allows you to open configurations by company directly.
5. **Services**: on the company sheet, find the different services of the company. Either click on "Select" to choose services from a list or click on +New to create a new service. It is also possible to create a new service in the configurations. Access: Application config → Users/Companies → Configuration → Departments. The newly created service will be available in the list, and you simply need to click on "Select" in the "Services" section on the company sheet.
6. **Legal information** and **Legal form and capital**: enter the legal mentions of the company (for example its trade register number) and its legal form with the amount of its capital (for example "SAS with a capital of €10,000"). The **Legal information** field accepts a long, formatted text, on several lines if needed, to hold all the legal mentions. When a customer invoice or credit note is ventilated, these texts are copied into the invoice notes and appear on the printed invoice.
7. **Workshops**: if the Production app is active with the **Manage workshop** option, a table lists the company stock locations defined as workshops.

info

If you have companies with a company defined as a parent on the company filz, you will be able to find its parent tree.

**Access:** Application config → Users/Companies → Company tree → click on the parent company to view attached companies.

1.1. Information tab on the company file.

![1.1. Information tab on the company file.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/company/03Company-file_info_tab.PNG)

### Configurations Tab

1. **Currency**: define the currency. The currency will be used in all company transactions.
2. **Print settings**: define the print settings. When it comes to default settings, you will find the standard configuration of the different BIRT templates. These standard settings include a company header and a company footer. For example, this information is used for printing a customer quote.
3. **Third-party type**: select from Company or Individual. That is, when creating a third party, the type will be predefined as Company. However, it is always possible to change the third-party type when creating the third-party sheet.
4. **Default third-party category**: select from Customer or Supplier. That is, when creating a third party, the category will be predefined as Customer, for example. However, it is always possible to change the third-party category when creating the third-party sheet.
5. **Customer payment term (average in days)**: indicate here the default customer payment term.
6. **Supplier payment term (average in days)**: indicate here the default supplier payment term.
7. **Weekly schedule**: create the schedule directly from the company sheet or select a pre-existing weekly schedule. Access: HR → Employees Management → Configuration → Plannings → Weekly planning. These data are used in the HR module (example: Timesheet entry, Leave management).
8. **Holiday schedule**: create the schedule directly on the company sheet, or select a pre-existing holiday schedule. Access: HR → Employees Management → Configuration → Plannings → Public holidays planning. These data are used in the HR module (example: Timesheet entry, Leave management).
9. **Location**: select the country and language. The chosen language (English or French) will be used by default on all documents and message templates / BIRT templates.
10. **VAT numbers**: enable VAT in the Base module and then enter the VAT on the company sheet. Access: Application config → Apps management → Base, configure → Enable VAT numbers. Then, enter the VAT numbers on the company sheet.

1.1. Configurations tab on the company file.

![1.1. Configurations tab on the company file.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/company/04Config_tab.PNG)

### Bank details tab

When invoices are generated or an invoice is created, the system automatically retrieves the bank details entered on the company file. On the company file, click on the Bank detail tab and select a default bank account to apply to the company. If the bank account is unavailable, you must create one. It is possible to configure multiple bank accounts for the same company.

**Access**: Application config → Users/Companies → Configuration → Bank details.

1. Click on +.
2. Add new bank details.
3. Save.
4. On the company file, in the Bank details tab, select a default bank account.

1.1. On the company file, click on the Bank detail tab and select a default bank account to apply to the company. If the bank account is unavailable, you must create one.

![1.1. On the company file, click on the Bank detail tab and select a default bank account to apply to the company. If the bank account is unavailable, you must create one.](https://docs.axelor.com/aos/en/img/en/version-8.0/base/company/05Bank_details.PNG)

### Order blocked message

The message displayed when a sale order is blocked because the customer's accepted credit is exceeded is not configured on the company record, but in the sales configuration of the company, **Order blocked message** field (see [Sales configuration by company](https://docs.axelor.com/aos/en/aos/sales/configuration#sales-configuration-by-company)).
