Source: https://docs.axelor.com/aos/en/aos/app-config/sirene-api

Version: 10.0

Retrieved: 2026-12-08

# API Sirene

## Introduction

The API SIRENE, provided by INSEE, allows you to retrieve information about a company using its SIRET number (establishment) or its SIREN number (company).

Axelor integrates this API and can therefore automatically collect various data, such as:

* first and last name,
* title,
* type (individual or company),
* VAT number,
* category (if specified in AOS),
* NAF code,
* address.

The system distinguishes between natural persons and legal entities, ensuring appropriate management of each partner.

**Access**: Application config → Apps management → Base, configure → Interfaces → API Sirene configuration

caution

The user only has to fill in two fields: Sirene URL and API Sirene Key.

1.1. Access : Application config → Apps management → Base, configure → Interfaces → API Sirene configuration. The user only has to fill in two fields: Sirene URL and API Sirene Key

![1.1. Access : Application config → Apps management → Base, configure → Interfaces → API Sirene configuration. The user only has to fill in two fields: Sirene URL and API Sirene Key](https://docs.axelor.com/aos/en/img/en/version-8.5/base/siren/01EN-ConfigApiSiren.png)

### Configure Api Sirene

To retrieve the API key:

1. Open the INSEE API Sirene website.
2. Create a new account or log in to your existing account.
3. **Applications**: click on the “Applications” button.
4. **Create an app**: click on the “Create an app” button to create a new application.
5. **My subscription**: click on “My subscription” and subscribe to the API Sirene. In the “Subscription” section, you will find your subscription to the Api Sirene.
6. **Subscription**: open your subscription to the Api Sirene.
7. **Api keys**: on the page that has just opened, you will find Api keys. In this field, retrieve the API key.
8. Return to the Configurations page and enter the API key in the dedicated field.

info

No further configuration is required.

### Partners

**Access**: Application config → Referential → Partners

1. Open the list of partners.
2. **Create from Api Sirene**: at the top of the page, click on the “Create via Api Sirene” button. This button allows you to create a partner via Api Sirene.
3. **Fill from Api Sirene**: when you open a partner file, click on the Tools button and select the “Fill in via Api Siren” action.
4. **Call to the Api Sirene**: clicking on the “Fill via Api Sirene” button opens the “Call to the Api Sirene” window.
5. **Search by**: choose **SIRET** to search for an establishment by its SIRET number (14 digits) or **SIREN** to search for a company by its SIREN number (9 digits), then enter the number in the **Siret/Siren number** field. When you fill a partner whose SIRET or SIREN is already entered, the search is suggested on this number, which then cannot be modified. With a search by SIREN, the information is taken from the head office establishment of the company.
6. **Retrieve data**: click on the “Retrieve data” button to retrieve data on the partner.

Sirene API call window (Partners › Create from Sirene API): Search by SIRET / SIREN choice, number field and Fetch data button.

![Sirene API call window (Partners › Create from Sirene API): Search by SIRET / SIREN choice, number field and Fetch data button.](https://docs.axelor.com/aos/en/img/en/version-9.2/app-config/sirene-api-search-by.png)

The “Create from Sirene API” button is also available in the **Tools** menu of the **Customers** and **Suppliers** lists.

When you fill an existing partner from the Sirene API, the **Prospect**, **Customer** and **Supplier** boxes of the partner form are kept: retrieving the data does not change them.

1.1. Access : Application config → Referential → Partners. Open the list of partners. At the top of the page, click on the “Create from Api Sirene” button. This button allows you to create a partner via Api Sirene. Or, open the partner file click on the Tools button and select the “Fill from Api Siren” action.

![1.1. Access : Application config → Referential → Partners. Open the list of partners. At the top of the page, click on the “Create from Api Sirene” button. This button allows you to create a partner via Api Sirene. Or, open the partner file click on the Tools button and select the “Fill from Api Siren” action.](https://docs.axelor.com/aos/en/img/en/version-8.5/base/siren/02ENCreateSiren.png)



1.2. Access : Application config → Referential → Partners. Open the list of partners. At the top of the page, click on the “Create from Api Sirene” button. This button allows you to create a partner via Api Sirene. Or, open the partner file, click on the Tools button and select the “Fill from Api Siren” action.

![1.2. Access : Application config → Referential → Partners. Open the list of partners. At the top of the page, click on the “Create from Api Sirene” button. This button allows you to create a partner via Api Sirene. Or, open the partner file, click on the Tools button and select the “Fill from Api Siren” action.](https://docs.axelor.com/aos/en/img/en/version-8.5/base/siren/03ENFillSiren.png)
