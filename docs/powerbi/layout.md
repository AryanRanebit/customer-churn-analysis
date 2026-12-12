# Layout spec: 3 pages, 1280 x 720

Canvas: Format page > Canvas settings > **16:9, 1280 x 720**. Positions below are pixels from the
top-left corner: `x, y, width, height`. They are the same numbers used in `preview/page1.png`.

Design rules: one colour per chart, data labels on every rate chart, no axis titles (the visual title
says it), percentages to one decimal, money to two, no pie charts and no 3D.

## Page 1, Overview

What a reader should get in five seconds: how many customers, how many left, the rate, the money
attached to them, and that the two things that move with churn are contract type and early tenure.

| # | Visual | Field(s) | x | y | w | h |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Title text box | `Customer churn: telecom sample`, 20 pt semibold, #14304F | 28 | 16 | 700 | 34 |
| 2 | Subtitle text box | `7,043 customers, one snapshot in time. Churn rate 26.5%. Fictional IBM sample.` 9.5 pt grey | 28 | 50 | 900 | 20 |
| 3 | Slicer | `Contract`, dropdown | 28 | 84 | 172 | 54 |
| 4 | Slicer | `InternetService`, dropdown | 28 | 146 | 172 | 54 |
| 5 | Slicer | `TechSupport`, dropdown | 28 | 208 | 172 | 54 |
| 6 | Slicer | `tenure_band`, dropdown | 28 | 270 | 172 | 54 |
| 7 | Slicer | `PaymentMethod`, dropdown | 28 | 332 | 172 | 54 |
| 8 | Slicer | `addon_count`, dropdown | 28 | 394 | 172 | 54 |
| 9 | Card | `Customers` | 220 | 84 | 252 | 100 |
| 10 | Card | `Churned Customers` | 484 | 84 | 252 | 100 |
| 11 | Card | `Churn Rate` | 748 | 84 | 252 | 100 |
| 12 | Card | `Churned Monthly Bills`, title `Monthly bills of churned customers (sample)` | 1012 | 84 | 252 | 100 |
| 13 | Clustered bar | Y `Contract`, X `Churn Rate` | 220 | 200 | 512 | 372 |
| 14 | Clustered column | X `tenure_band`, Y `Churn Rate` | 748 | 200 | 504 | 372 |
| 15 | Text box, caveat | see below, 8 pt grey | 28 | 588 | 1224 | 58 |
| 16 | Text box, footer | `Source: dashboard/churn_dashboard_dataset.csv, 7,043 rows. Built in Power BI Desktop (free). Page 1 of 3: Overview.` 7.5 pt grey | 28 | 656 | 1224 | 18 |

Caveat text (steps 15):
> Fictional IBM sample, one snapshot in time. Associations, not causes: a higher churn rate in a
> segment does not mean the segment causes churn. Tenure is recorded at churn for leavers and at the
> snapshot date for stayers. Card 4 is the sum of churned customers' monthly bills, not revenue lost.

Colours: card values #14304F; contract chart #2563EB; tenure chart #DC2626; gridlines #CBD5E1;
page background #E6ECF4; cards white.

## Page 2, Drivers

| # | Visual | Field(s) | x | y | w | h |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Title text box | `What moves with churn` | 28 | 16 | 700 | 34 |
| 2 | Clustered column | X `addon_count`, Y `Churn Rate`, visual filter `InternetService` = Fiber optic | 28 | 70 | 620 | 300 |
| 3 | Clustered bar | Y `PaymentMethod`, X `Churn Rate` | 664 | 70 | 588 | 300 |
| 4 | Matrix | Rows `Contract`, `InternetService`, `TechSupport`; values `Customers`, `Churned Customers`, `Churn Rate`, `Share of All Churn`; sort by `Churned Customers` desc | 28 | 386 | 780 | 300 |
| 5 | Card | `Avg Bill Stayed` | 824 | 386 | 206 | 140 |
| 6 | Card | `Avg Bill Churned` | 1044 | 386 | 208 | 140 |
| 7 | Card | `Median Bill Stayed` | 824 | 534 | 206 | 140 |
| 8 | Card | `Median Bill Churned` | 1044 | 534 | 208 | 140 |

Titles: `Churn rate by add-ons (fiber only)`, `Churn rate by payment method`,
`Where churn concentrates` (matrix), `Monthly bill, stayed vs churned` (the four cards as a group).

## Page 3, Model results

| # | Visual | Field(s) | x | y | w | h |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Title text box | `Model results, and what they do not prove` | 28 | 16 | 800 | 34 |
| 2 | Table | `model_scores`: Model, Test accuracy, ROC AUC (4 rows) | 28 | 70 | 600 | 220 |
| 3 | Table | confusion matrix, 2x2 typed table | 28 | 310 | 600 | 220 |
| 4 | Image | `analysis/figures/feature_importance.png` | 660 | 70 | 592 | 460 |
| 5 | Text box | `Retrospective sample-data model, not deployment-ready.` 8 pt grey | 28 | 560 | 600 | 60 |

## Notes

- `preview/page1.png` was rendered from `dashboard/churn_dashboard_dataset.csv` with matplotlib to fix
  the layout before the build. It is a design target, not a Power BI screenshot. The screenshot that
  goes in `docs/powerbi/screenshots/` has to come from your own Power BI Desktop.
- Power BI snaps to a grid: if a typed position refuses to stick, drag the visual roughly into place
  and then type the numbers again. The grid does not affect the numbers on the page, only the pixels.
