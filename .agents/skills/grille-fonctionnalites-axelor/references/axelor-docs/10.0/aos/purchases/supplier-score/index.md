Source: https://docs.axelor.com/aos/en/aos/purchases/supplier-score

Version: 10.0

Retrieved: 2026-12-08

# Supplier score

The supplier score rates each supplier from 0 to 100 from indicators computed over a rolling period: compliance with delivery dates, conformity of receptions and, when the Quality app is installed, open quality improvements and non-conformities. The score is displayed on the supplier record and a monthly history lets you follow how it changes.

## Enable and configure the supplier score

**Access**: Application config › Apps management › Supplychain, configure › **Supplier score** panel

* **Manage supplier score**: enables the computation of the score and its display on supplier records.
* **Supplier score rolling period (months)**: number of months preceding the current date over which the indicators are computed. Default: 12.

**Weights**: weight of each indicator in the score. A weight of 0 excludes the indicator from the score.

* **On-time delivery weight**: default 1.
* **Reception conformity weight**: default 1.
* **Open quality improvement weight**: default 1. Displayed when the Quality app is installed.
* **Non-conformity weight**: default 0.5. Displayed when the Quality app is installed.

**Gravity weights** (Quality app): number of non-conformities a quality improvement counts for according to its gravity, in the non-conformity rate.

* **Critical**: default 10.
* **Major**: default 3. A quality improvement without gravity counts as major.
* **Minor**: default 1.

**Quality trend** (Quality app):

* **Quality trend period (months)**: number of months between the current quality score and the monthly snapshot it is compared with. Default: 3.
* **Quality trend tolerance (points)**: variation of the quality score, in points on the 0-100 scale, up to which (inclusive) the trend is considered stable. Default: 5.

**Automatic computation**: one switch per indicator (on-time delivery rate, reception conformity rate and, with the Quality app, open quality improvement rate and non-conformity rate). All are enabled by default. When the switch of an indicator is disabled, its rate is entered manually on the supplier record and is never overwritten by the automatic computation.

Supplychain app configuration, Supplier score panel: weights, gravity weights, quality trend and automatic computation.

![Supplychain app configuration, Supplier score panel: weights, gravity weights, quality trend and automatic computation.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/app-supplychain-supplier-score.png)

## View the score on the supplier record

**Access**: Purchases › Suppliers › supplier record › **Supplier** tab

When the supplier score is enabled, the **Supplier score** panel is displayed below the supplier quality rating:

* **Supplier score**: overall score, displayed as a progress bar.
* **Supplier score computed on**: date of the last computation.
* **Compute supplier score**: saves the record and recomputes the score and the indicators.
* The indicators described below, then the **Supplier score history**.

The score is also recomputed automatically:

* when a supplier arrival is realized, and when a realized supplier arrival is canceled;
* when a supplier dispute is saved;
* when a quality improvement linked to the supplier is saved (Quality app);
* by the snapshot batch (see [Score history](https://docs.axelor.com/aos/en/aos/purchases/supplier-score#score-history)).

Only partners with the **Supplier** box checked have a score.

Supplier tab of a supplier record, Supplier score panel: score, indicators, quality score with its trend, and supplier score history.

![Supplier tab of a supplier record, Supplier score panel: score, indicators, quality score with its trend, and supplier score history.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/partner-supplier-score.png)

## Score indicators

All indicators are computed over the rolling period: from N months ago up to the current date. An indicator stays empty when there is no data to rate over the period.

### On-time delivery rate (%)

Share of purchase order lines fully received on or before their estimated receipt date.

* The rated lines are the lines of the supplier's validated or finished orders, with a product and an **Estimated receipt date** within the period, as soon as this date is past or the line is fully received. A line whose date is past without being fully received therefore counts as late.
* Title lines and lines without an estimated receipt date are not rated.
* The receipt date used is the **Supplier delivery date** entered on the arrival, or otherwise the date the arrival was realized (see [Supplier delivery date](https://docs.axelor.com/aos/en/aos/stock/stock-moves#supplier-delivery-date)). When a line is received in several arrivals, the last one counts.

### Reception conformity rate (%)

Share of assessed receptions without any non-compliant line.

* A reception is **assessed** when at least one of its lines has the **Conformity** field set to Compliant or Non-compliant. Receptions with no assessed line are ignored.
* **Assessed receptions**: number of receptions realized over the period that feed this rate. Reversions are not taken into account.

### Quality indicators

When the Quality app is installed, the Supplier score panel also shows the following indicators. They are computed from the quality improvement records whose supplier is filled in on the Identification tab (see [Quality improvement sheet](https://docs.axelor.com/aos/en/aos/quality/quality-improvements)), relative to the number of receptions of the supplier realized over the period.

* **Open quality improvement rate (%)**: 100 when the supplier has no open quality improvement (neither closed nor cancelled), whatever its creation date. The rate decreases to 0 when there is at least one open quality improvement per reception of the period.
* **Non-conformity rate (%)**: 100 when the supplier caused no non-conformity over the period. The rate decreases to 0 when the number of non-conformities, weighted by gravity, reaches the number of receptions. All the supplier's non-cancelled quality improvements count, dated by their reception when they have one, otherwise by their creation date.
* **Quality score**: weighted average of the two previous rates, using their supplier score weights. An arrow shows its trend: rising (improving), horizontal (stable) or falling (degrading). The trend compares the quality score with the one of the latest monthly snapshot taken at least the configured number of months earlier; it stays empty while the history is too short.

info

The gravity is required to close a quality improvement linked to a supplier. This way, a record without gravity never weighs less than a record whose gravity is filled in.

### Score computation

The **Supplier score** is the weighted average of the available indicators. Empty indicators and indicators with a weight of 0 are ignored, and the weights of the other indicators are spread again. The score stays empty when no indicator is available.

The dispute indicators (average resolution time, disputes settled in our favour, closed disputes) are displayed in the Supplier disputes panel of the record and stored in the history, but are not part of the score (see [Supplier disputes](https://docs.axelor.com/aos/en/aos/purchases/supplier-disputes)).

### Manual entry of rates

When the automatic computation of an indicator is disabled in the configuration, its rate can be edited on the supplier record. The score is recomputed as soon as you change a rate. Automatic recomputations do not change the rates entered manually.

## Score history

**Access**: Application config › Batches › Supplychain batches

The score history is fed by a batch that takes, each month, a snapshot of the score of each supplier.

1. Create a batch with the **Supplier score snapshot** action.
2. In the **Supplier score snapshot** panel, select the **Suppliers** to process. If the list is empty, all suppliers are processed.
3. Click **Create supplier score snapshots**.

For each supplier, the batch recomputes the score, then saves a snapshot for the current month. A supplier that already has a snapshot for the month is skipped: the snapshot of a month is never recomputed. No snapshot is created for a supplier whose score is empty. The batch report gives the number of snapshots created and of anomalies.

The batch requires the **Manage supplier score** option to be enabled. To build the history without any action, schedule it once a month with a schedule (see [Management of schedules](https://docs.axelor.com/aos/en/aos/admin/schedulers-modules-help)).

Each line of the **Supplier score history**, on the supplier record, shows the **Snapshot date**, the **Period** (month of the snapshot), the **From date** and **To date** of the rolling period, the score, the indicators, and the batch that created it. The history is read-only.

Supplychain batch with the Supplier score snapshot action: suppliers to process and Create supplier score snapshots button.

![Supplychain batch with the Supplier score snapshot action: suppliers to process and Create supplier score snapshots button.](https://docs.axelor.com/aos/en/img/en/version-9.2/purchases/supplychain-batch-supplier-score-snapshot.png)
