Source: https://docs.axelor.com/aos/en/aos/cash-management/cash-forecasts

Version: 10.0

Retrieved: 2026-12-08

# Entering and tracking forecasts

### Introduction

This application allows you to create and monitor cash flow forecasts, either manually or automatically.

**Manual Forecasts**: find this menu in configurations. It’s used to create manual forecasts.

**Forecast Recaps**: this is a forecast summary.

**Forecast Reports**: is a detailed forecast report with the option of filtering by user.

**Configuration - Forecast Assistants**: find this menu in configurations. An assistant that allows you to create several forecasts automatically.

### Enter budget or cash flow forecasts

**Access**: Cash management → Configuration → Manual forecasts

1. **Type - In/Out**: select the type of cash flow, incoming or outgoing.
2. **Amount**: indicate the expected amount.
3. **Dates**: indicate the estimated and realization dates.
4. **Reason**: you must also indicate a reason for this forecast.

info

Create reasons in ‘Forecast Recap line Types’ menu. **Access**: Cash management → Configuration → Forecast Recap line Types.

Then, a Forecast Recap line type can be selected as a reason on a forecast file.

1.1. Access : Cash management → Configuration → Manual forecasts.

![1.1. Access : Cash management → Configuration → Manual forecasts.](https://docs.axelor.com/aos/en/img/en/version-8.5/cash-managementEN/01ManualForecast.png)

### Use a forecast assistant

**Access** : Cash management → Configuration → Forecast Assistants

**Forecast assistant**: you can also use an assistant (**access** : Cash management → Configuration → Forecast Assistants) to create several forecasts automatically. It is used to create recurring forecasts.

The assistant allows you to specify a period over which you wish to generate forecasts, and the frequency of these forecasts, for example a monthly forecast over a given period, for a given amount.

Once the fields have been filled in, click on the ‘Generate’ button to have the various forecasts generated automatically.

The ‘Company’ and ‘Bank’ fields are filled in by default according to the company of the active user, but they can still be modified manually in the case of multiple companies and multiple banks.

1.1. Access : Cash management → Configuration → Forecast Assistants.

![1.1. Access : Cash management → Configuration → Forecast Assistants.](https://docs.axelor.com/aos/en/img/en/version-8.5/cash-managementEN/02Forecast-Assistant.png)

### Create custom reports

**Access** : Cash management → Forecast Recaps

You can generate reports to monitor various forecasts according to certain criteria.

First, select the bank on which you wish to produce a summary of your forecasts, the period you are interested in and indicate a starting balance.

info

**Take into account opportunities**: the ‘Take into account opportunities’ field will allow you to indicate whether you want the various commercial opportunities to be taken into account in the cash flow forecasts, and if so, you must indicate whether the forecasts should be based on the basic amount of the opportunities, or on the expected amount in the best case or in the worst case.

1.1. Access : Cash management → Forecast Recaps.

![1.1. Access : Cash management → Forecast Recaps.](https://docs.axelor.com/aos/en/img/en/version-8.5/cash-managementEN/03ForecastRecap.png)

info

**Sale and purchase orders**: the amount of an order is split according to the terms of its payment condition (failing that, the payment condition of the partner). The due dates are computed from the expected realisation date of the order (failing that, its estimated delivery or receipt date, otherwise its creation date), increased by the “Estimated duration after order creation (in days)” defined on the forecast recap line type (**Access**: Cash management → Configuration → Forecast Recap line Types).

caution

**Overlapping periods**: when clicking on “Populate” or “Update”, a non-blocking warning is displayed if another forecast recap or report already covers part of the same period for the same company and the same bank accounts. Data may then appear duplicated in the treasury dashboard.

tip

Archived forecast recaps and reports are not taken into account in the treasury dashboard (**Access**: Cash management → Cash Management Dashboard).
