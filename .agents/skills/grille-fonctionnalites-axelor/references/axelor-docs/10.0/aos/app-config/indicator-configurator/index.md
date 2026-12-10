Source: https://docs.axelor.com/aos/en/aos/app-config/indicator-configurator

Version: 10.0

Retrieved: 2026-12-08

# Indicator configuration

This feature allows you to configure the calculation of certain indicators that will be displayed on standard views.

Indicators are used for many reasons. For example, you can apply them to track margins on sale orders.

**Access**: Application config → Indicator configuration

### Indicator Scheduler

In order to start calculating indicators, you must first configure an Indicator Scheduler (**access**: Administration → Job Management → All schedules).

1. **Name**: give it a name. Here, ‘Indicator’.
2. **Job**: select the desired action. Here, the indicator computation job (com.axelor.apps.base.job.IndicatorComputeJob).
3. **Cron**: enter the Cron to set the frequency of indicator execution (for example, the indicator will be executed every five minutes/every day at a specific time etc).

For each indicator configurator, it will execute the formulas/queries. The values will be extracted and the result will be calculated. The result (the execution history) will be displayed in the ‘Results’ table.

info

What does the result contain? It contains pre-defined values that were calculated using a formula.

**The target**: if the indicator value is lower than the target (indicator < target), an alert will be displayed.

1.1. In order to start calculating indicators, you must first configure an Indicator Scheduler (Access: Administration → Job Management → All schedules).

![1.1. In order to start calculating indicators, you must first configure an Indicator Scheduler (Access: Administration → Job Management → All schedules).](https://docs.axelor.com/aos/en/img/en/version-8.5/admin/configurators-indicators/02ENPlanificator.png)

### Configuring indicators

**Access**: Application config → Indicator configuration

1. **Name**: give it a name.
2. **Query**: in the first field, enter a JPQL query. This query defines how the information is extracted. For example: extract all partners (i.e third parties) present on an invoice. Consequently, a calculation will be performed on all third parties appearing on an invoice.

* **Testing query**: you can perform a query test. The testing query checks all concerned results.
* **Check value**: click on the ‘Check value’ button in order to check query result. If there is an error, a message indicating that the query is incorrect will appear.

3. **Related object**: select the related object to which the formula will be applied. For example, a third party or an invoice.
4. **Indicator expression**: select the formula that will be applied (Groovy / Javascript / JPQL). This allows you to determine how the indicator is calculated. For example, the amount paid by a third party. If the result of the indicator expression is lower than the target indicator, an alert will be triggered.

* **Testing expression**: test the expression in the ‘Testing expression’ section.
* **Select a record**: in the Testing expression section, you can select a record. The provided list will vary depending on the linked object.
* **View expression result**: click on the button to display the result.

5. **Indicator target expression**: here, you must specify the expression for the indicator, target i.e. the objective with which the comparison will be made.
6. **Alert expression type**: for example, JavaScript.
7. **Indicator alert expression**: here, specify the condition that should trigger the alert. There is no single alert formula. The formula can be entered according to the user's needs.

1.1. Access: Application config → Indicator configuration.

![1.1. Access: Application config → Indicator configuration.](https://docs.axelor.com/aos/en/img/en/version-8.5/admin/configurators-indicators/01EN-Configurator.png)

### Indicator alert

**Access**: Application config → Indicator configuration

1. **Results**: open the Results section.
2. When you click on a period, a list of results will be displayed.
3. Click on a result to display more details.
4. **Indicator alerts**: if, for example, the indicator value is lower than the target’s one, an alert will be displayed in the ‘Indicator alerts’ table. This allows you to identify the records that are in alert.
5. **Verified**: open the alert. You can confirm that this alert has been verified by clicking on the ‘Verified’ button.

### Indicator display configuration

**Access**: Application config → Indicator configuration

Still on the indicator page, go to the Display configuration section.

1. **Display in the record view**: select from None / Button in top menu / Panel at the end of view.

* **None**: no information will be displayed on a view, only a calculation will be performed. In this case, the user can view the results in the list in the Results table.
* **Button in top menu**: for example, on the User form, click on the ‘View indicators’ button at the top (**access**: Application config → Users/Companies → Users OR Administration → User management → Users).
* **Panel at the end of view**: this option allows you to add an ‘Indicators’ box to the form view of the selected object. When this option is enabled, you can **display bar chart** by ticking the corresponding box (in the box on the form view). In addition, it is possible to set the display of indicators **for the last N results** when there is a lot of data and you want to limit the number of results.

1.1. Access : Application config → Indicator configuration. In the image : Display configurations.

![1.1. Access : Application config → Indicator configuration. In the image : Display configurations.](https://docs.axelor.com/aos/en/img/en/version-8.5/admin/configurators-indicators/03EN-Display.png)
