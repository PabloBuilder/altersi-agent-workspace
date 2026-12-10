Source: https://docs.axelor.com/aos/en/aos/stock/stock-revaluation

Version: 10.0

Retrieved: 2026-12-08

# Stock revaluation

Stock revaluation lets you depreciate or revalue the weighted average price (WAP) of stored products. For example, it is used at closing to depreciate products that rotate slowly or are no longer sold.

The principle is as follows:

1. Each product gets a **stock rotation category** (fast movers, slow movers, dead stock…), computed by a formula or set manually.
2. **Revaluation rates** are defined by product, product category, product family or stock rotation category.
3. A **stock revaluation** computes, for the selected products, the rate to apply and the resulting value gap. After checking, the revaluation is applied: the WAP of the products is updated in all the related stock locations.

The menus are in **Stock management › Stock revaluation**.

## Configure stock rotation categories

**Access**: Stock management › Stock revaluation › Configuration › Stock rotation categories

A stock rotation category classifies products according to how fast their stock is consumed. On the category form, fill in:

* **Sequence**: evaluation order of the categories. Categories with a lower sequence are evaluated first.
* **Code** and **Name**: required. The code must be unique.
* **Color**: color of the category tag, displayed in particular on product forms and on revaluation lines.
* **Formula**: expression that returns *true* when a product belongs to the category. The “Available variables” section lists the variables you can use:

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Variable Description|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | `coverageInDays` Stock coverage in days = currentStock / (salesLast12Months / 360)|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | `salesLast12Months` Sum of outgoing quantities over the last 12 months|  |  |  |  | | --- | --- | --- | --- | | `currentStock` Current total quantity (non-virtual stock locations)|  |  | | --- | --- | | `stock6MonthsAgo` Approximated stock quantity 6 months ago | | | | | | | | | |

* **Description**: free text.

The formula is checked when the category is saved: an invalid formula is refused.

Formula examples:

|  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Category Formula|  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | | Fast movers `coverageInDays > 0 && coverageInDays < 60`| Slow movers `coverageInDays >= 180 && coverageInDays < 365`| Dead stock `salesLast12Months == 0 && currentStock > 0`| Accumulating stock `stock6MonthsAgo > 0 && currentStock > stock6MonthsAgo * 1.5` | | | | | | | | | |

tip

Ordering matters: put the most specific rules first (lowest sequence). The last category can use the formula `true` as a catch-all fallback.

Form of a stock rotation category, with the Available variables section expanded and the formula.

![Form of a stock rotation category, with the Available variables section expanded and the formula.](https://docs.axelor.com/aos/en/img/en/version-9.1/stock/12-stock-rotation-category.png)

## Assign a rotation category to products

### Revaluation panel of the product form

On the form of a storable product managed in stock, the Stock tab contains the **Revaluation** panel, below the WAP:

* **Rotation stock category**: category of the product. It can only be changed if the next box is unchecked.
* **Auto-assign rotation stock category**: checked by default. When it is checked, the category is computed automatically by the “Update stock history” batch. Uncheck it to choose the category manually: the batch then no longer changes this product.
* **Revaluation rate**: read-only. Last rate applied to the product by a stock revaluation. It is negative for a depreciation and positive for a valorization.

### Automatic computation of the categories

**Access**: Application Config › Batches › Supplychain batches

Create a batch with the **“Update stock history”** action, fill in the company and the period, then run it with the “Update stock history” button.

For each processed product whose “Auto-assign rotation stock category” box is checked, the batch evaluates the formulas of the rotation categories in the order of their sequence. The first category whose formula returns *true* is assigned to the product. If no formula returns *true*, the category of the product is not changed.

caution

Only products that have a stock rotation category can be revalued. Run this batch before your first stock revaluation.

## Configure revaluation rates

**Access**: Stock management › Stock revaluation › Configuration › Stock revaluation rate configuration

Each configuration line defines a depreciation or valorization rate:

* **Type**: required.

  + **Depreciation**: the rate decreases the WAP.
  + **Valorization**: the rate increases the WAP.
* **Configuration Level**: fill in one or more dimensions among **Product**, **Product category**, **Product family** and **Rotation stock category**. The configuration applies to a product only if it matches all the dimensions set on the line.
* **Rates**:

  + **Min. rate** and **Max. rate**: acceptable bounds of the rate. A rate to apply outside these bounds is flagged and prevents the revaluation from being applied.
  + **Default rate**: rate proposed by the calculation, as a percentage.

For example:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Type Rotation stock category Min. rate Max. rate Default rate|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Depreciation Slow movers 10 30 20|  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | Depreciation Non-movers 40 90 75|  |  |  |  |  | | --- | --- | --- | --- | --- | | Valorization New items 0 10 5 | | | | | | | | | | | | | | | | | | | |

info

When several configurations apply to the same product, their rates are combined. For example, a 10% depreciation and a 5% depreciation give a 14.5% depreciation (0.90 × 0.95 = 0.855). The bounds used are the strictest among the configurations of the resulting type. If no configuration applies, the proposed rate is 0.

List of stock revaluation rates: a valuation rate and depreciation rates by rotation category.

![List of stock revaluation rates: a valuation rate and depreciation rates by rotation category.](https://docs.axelor.com/aos/en/img/en/version-9.1/stock/12-revaluation-rate-configuration.png)

## Customer-dedicated stock locations

On a stock location form, the **“Customer dedicated”** box indicates that the location contains stock dedicated to customers. It is used as a filter when computing a stock revaluation (see below).

## Compute a stock revaluation

**Access**: Stock management › Stock revaluation › Stock revaluation › **+**

A stock revaluation goes through the **Draft**, **Stock revaluation computed** and **Stock revaluation updated** statuses.

1. The **Calculation number** is assigned automatically. Enter a **Name**, which is required, and if needed a description in the Description tab.
2. Select the products to revalue with one or more filters:

* **Products**: only storable products, managed in stock and having a stock rotation category, can be selected.
* **Product categories**: check **“Take in account sub categories”** to also include the products of the sub-categories. This box also lets a rate defined on a parent category apply to the products of its sub-categories.
* **Product families**.
* **Stock rotation categories**.
* **Customer dedicated**: if the box is checked, only the products present in at least one “Customer dedicated” location are kept. Otherwise, only the products present in at least one location that is not customer dedicated are kept.

caution

At least one product, category, family or stock rotation category must be selected. If no product matches the filters, a message reminds you that products must have a stock rotation category and suggests running the “Update stock history” batch.

3. Click on **“Run calculation”**. The revaluation moves to the “Stock revaluation computed” status and the **Calculation date** is filled in. As long as the revaluation is not applied, you can change the filters (Filters tab) and run the calculation again: the lines are then recomputed.

Stock revaluation once computed: Results tab and side panel buttons.

![Stock revaluation once computed: Results tab and side panel buttons.](https://docs.axelor.com/aos/en/img/en/version-9.1/stock/12-stock-revaluation-form.png)

### Result lines

The **Results** tab contains one line per product:

* **Stock rotation category** of the product.
* **Type**: Depreciation or Valorization, deduced from the rate configurations.
* **Quantity**: current total quantity of the product in non-virtual stock locations, and its **Unit**.
* **Stock unit value**: current WAP of the product.
* **Total value**: quantity × stock unit value.
* **Previous rate**: revaluation rate currently stored on the product.
* **Min. rate** and **Max. rate**: bounds from the rate configurations.
* **Rate to apply**: proposed rate, editable.
* **Computed value**: new WAP after applying the rate. For a depreciation, unit value × (1 − rate); for a valorization, unit value × (1 + rate).
* **Valued gap**: quantity × (computed value − stock unit value). It is negative for a depreciation and positive for a valorization.

You can change the **Type** and the **Rate to apply** of a line: the computed value and the valued gap are recomputed. A line whose rate to apply is outside the bounds is displayed in red, and a message asks you to check the minimum or maximum rate. A line without a type is ignored when the revaluation is applied.

The **Revaluation by product family** table, below the lines, totals the total value and the total value gap by product family.

### Export and import the rates

* **Export**: generates a CSV file of the lines (product code and name, computed value, rate to apply), attached to the stock revaluation record.
* **Import**: in the “Stock revaluation computed” status, imports a CSV file with the same format to update the rates to apply. The lines are found by product code, then the computed value and the valued gap are recomputed.

## Apply the stock revaluation

In the “Stock revaluation computed” status, click on **“Update rates”**.

The update is refused if a line has a type but no rate to apply, or if a rate is outside its bounds. Otherwise, for each line that has a type:

1. The rate is stored in the “Revaluation rate” field of the product (negative for a depreciation).
2. The WAP of the product is multiplied by (1 − rate) or (1 + rate) in each of its non-virtual stock locations.
3. A line is added to the history of each updated stock location line, with the **“Stock revaluation”** type and an origin that shows the applied rate, for example “Stock depreciation (-20%)” or “Stock valorization (+5%)”.
4. The overall WAP of the product is recomputed.

The revaluation moves to the “Stock revaluation updated” status and the **Update costs date** is filled in. Its filters and lines can no longer be changed.

info

The history of a stock location line can be viewed from the “Location content” tab of a stock location form (see [Stock locations](https://docs.axelor.com/aos/en/aos/stock/stock-locations)).
