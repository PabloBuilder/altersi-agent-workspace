Source: https://docs.axelor.com/aos/en/aos/quality/non-compliant-receptions

Version: 10.0

Retrieved: 2026-12-08

# Non-compliant receptions and quarantine

## Introduction

When a supplier reception line is declared non-compliant, the Quality app can, when the reception is realized:

* move the received quantity to a **quarantine stock location** instead of its planned destination, so that it is not used as long as the non-conformity is not handled;
* automatically create a **quality improvement** for each non-compliant line, prefilled with the product, the quantity, the reception, the order and the supplier.

These two features are independent: you can enable one, the other or both. They are disabled by default.

## Configuration

### Quality app options

**Access**: Application Config › Apps management › Quality, configure

* **Redirect non-compliant reception lines to quarantine**: when this option is enabled, the received quantity of a non-compliant supplier reception line is moved to the quarantine stock location at realization, instead of its destination. The quarantine stock location must then be configured on the destination stock location or in the quality configuration of the company, otherwise the realization is blocked.
* **Create a quality improvement on non-compliant reception lines**: when this option is enabled, a quality improvement is created automatically for each non-compliant supplier reception line at realization, using the detection for reception non-conformities of the quality configuration of the company.

Access: Application Config › Apps management › Quality, configure. Options Redirect non-compliant reception lines to quarantine and Create a quality improvement on non-compliant reception lines.

![Access: Application Config › Apps management › Quality, configure. Options Redirect non-compliant reception lines to quarantine and Create a quality improvement on non-compliant reception lines.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/app-quality-reception-options.png)

### Quality configuration of the company

**Access**: Application Config › Apps management › Quality, configure, then open the configuration of the company. You can also go through the company form, **Quality config** button.

The **Non-compliant receptions** section contains two fields:

* **Quarantine stock location**: internal stock location of the company receiving the non-compliant supplier reception lines, unless the destination stock location of the line defines its own quarantine stock location.
* **Detection for reception non-conformities**: detection used for the quality improvements created automatically when a non-compliant supplier reception line is realized. Only detections with the Supplier origin can be selected (see [Quality module configurations](https://docs.axelor.com/aos/en/aos/quality/configuration)).

This detection is also proposed by default when you manually create a quality improvement from a supplier reception line.

Quality configuration of the company, Non-compliant receptions section: quarantine stock location and detection for reception non-conformities.

![Quality configuration of the company, Non-compliant receptions section: quarantine stock location and detection for reception non-conformities.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/quality-config-non-compliant-receptions.png)

### Quarantine stock location per destination stock location

**Access**: Stock management › Stock locations, Configuration tab

On a stock location of the Internal type, the **Quarantine stock location** field defines a quarantine stock location specific to the receptions whose destination is this stock location. It is chosen among the other internal stock locations of the same company. When empty, the quarantine stock location of the company quality configuration is used.

This field only appears if the Quality app is installed. See [Stock location](https://docs.axelor.com/aos/en/aos/stock/stock-locations).

tip

So that products in quarantine are not considered as available, you can tick the **Don't take in consideration on MRP** and **Don't take in consideration for the stock computation** options on the quarantine stock location.

## Declare a reception line non-compliant

The conformity of a reception line is held by the **Conformity** field of the stock move line (Quality section). It can be empty, Compliant or Non-compliant. It is filled in:

* manually, on the reception line;
* automatically, when you finish a control entry related to the reception line: the line becomes Non-compliant if at least one sample is not compliant, and Compliant if all the samples are compliant and the conformity was not filled in yet. See [Control plan & control entries](https://docs.axelor.com/aos/en/aos/quality/control-plans-entries).

A line is handled as a non-compliant reception line when all the following conditions are met:

* the stock move is a reception (incoming move) from a supplier, and not a return;
* the conformity of the line is Non-compliant;
* the product is a storable product;
* the real quantity of the line is greater than zero.

## Realize a reception with non-compliant lines

When you click **Realize** on the reception, the application first checks the configuration. If a non-compliant line must be handled and the detection for reception non-conformities (quality improvement creation option enabled) or the quarantine stock location (redirection option enabled) is missing, the realization is blocked and a message gives the company configuration to complete.

### Redirection to quarantine

If the **Redirect non-compliant reception lines to quarantine** option is enabled:

1. The destination stock location of each non-compliant line is replaced by the quarantine stock location: the one defined on the destination stock location of the line if any, otherwise the one of the company quality configuration.
2. If the real quantity is lower than the planned quantity, the line is split first: the received quantity goes to quarantine, and the remaining quantity stays on a separate line with the original destination.
3. The reception is then realized as usual. Compliant lines are stored in their usual destination stock location.

The quantity redirected to quarantine is not allocated automatically at reception, even if the **Auto allocate stock on receipt** option is enabled in the Supply chain configuration of the company (see [Allocations and reservations](https://docs.axelor.com/aos/en/aos/stock/allocations-reservations)).

### Automatic creation of quality improvements

If the **Create a quality improvement on non-compliant reception lines** option is enabled, a Product quality improvement is created for each non-compliant line, once the reception is realized. No quality improvement is created for a line that already has an open quality improvement.

The created quality improvement has the default status (the first status that is neither closed nor cancelled), belongs to the company of the reception and uses the detection for reception non-conformities. Its Identification tab is prefilled with:

* the product, the lot quantity and the non-conforming quantity (the real quantity received);
* the stock move and the stock move line;
* the purchase order, the purchase order line and the supplier.

You then complete the quality improvement (gravity, defects, decisions, analysis) as any other quality improvement. See [Quality improvement sheet](https://docs.axelor.com/aos/en/aos/quality/quality-improvements).

Quality improvement created automatically when a supplier reception is realized: the Identification tab shows the reception, the line, the supplier, the order, the product and the quantities.

![Quality improvement created automatically when a supplier reception is realized: the Identification tab shows the reception, the line, the supplier, the order, the product and the quantities.](https://docs.axelor.com/aos/en/img/en/version-9.2/quality/quality-improvement-reception.png)

## Manually create a quality improvement from a reception line

On a saved and non-compliant supplier reception line, the **Add a quality improvement** button (Quality section of the line) opens the quality improvement creation window:

* the **Type** is “Product” by default;
* the proposed **Detection** is the detection for reception non-conformities of the company quality configuration; otherwise, the only Product detection with the Supplier origin, if there is just one.

If quality improvements are already open for this line, a message lists them and asks you to confirm the creation of a new one. The created quality improvement is prefilled in the same way as with the automatic creation.

## Cancel a realized reception

When you cancel a realized supplier reception that gave rise to automatically created quality improvements, a confirmation message tells you what happens to them:

* the quality improvements that have not been worked on yet are cancelled: they still have the default status, no analysis method, no defect or decision in the Resolution tab, and no cause, task, distribution or objective in the Analysis tab;
* the quality improvements that have already been worked on stay open.

A cancelled status must be configured for quality improvements (see [Quality module configurations](https://docs.axelor.com/aos/en/aos/quality/configuration)).

Manually created quality improvements are not changed by the cancellation of the reception.
