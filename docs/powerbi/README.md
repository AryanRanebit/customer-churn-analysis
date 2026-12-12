# Power BI build kit: customer churn dashboard

A step-by-step kit to build the churn dashboard in Power BI Desktop (free, Windows). It uses the same
data and the same measure definitions as `dashboard/dashboard_spec.md`, so every number can be checked.
This repo holds the kit only. The finished `.pbix` is built by hand in Power BI Desktop; add its
screenshots under `docs/powerbi/screenshots/` once it exists.

Files:
- `build.md`: the numbered click-through, start to finish. Follow this one.
- `layout.md`: exact position and size of every visual on the 3 pages.
- `churn_powerbi_model.csv`: the import file (7,043 rows, prepared types, two sort columns).
- `churn_measures.dax`: the 10 measures, ready to paste.
- `churn_theme.json`: colours and fonts (View > Themes > Browse for themes).
- `preview/page1.png`: what page 1 should look like when it is done. A render from the same CSV,
  not a Power BI screenshot.
- `build_model_csv.py`: regenerates the import file from `dashboard/churn_dashboard_dataset.csv`.
- This README: the numbers each visual must show, and how to talk about the dashboard.

## 1. Load the data (5 min)

Import `churn_powerbi_model.csv`, not the raw export: same 7,043 rows and values, plus
`tenure_band_order` and `contract_order` so the two text columns sort correctly. Steps 1-7 of
`build.md` are the click-by-click version.

1. Home > Get data > Text/CSV > `docs/powerbi/churn_powerbi_model.csv` > Transform Data.
2. Types: `tenure`, `addon_count`, `SeniorCitizen`, `churned`, `tenure_band_order`, `contract_order` = Whole number; `MonthlyCharges`, `TotalCharges` = Decimal number. `TotalCharges` has 11 blanks (customers at tenure 0); leave them null. Close & Apply.
3. Rename the table to `churn` (the measures use that name).
4. View > Themes > Browse for themes > `churn_theme.json`.
5. Create the measures from `churn_measures.dax`.
6. Sort `tenure_band` by `tenure_band_order` and `Contract` by `contract_order` (Data view > Column tools > Sort by column).

Rate visuals: use the measure `Churn Rate` (format as %, 1 decimal). Do not use the `churned` column as an average. A rate is churned customers divided by customers in that group.

## 2. Number check (do this before styling)

Every value must match. If one is off, the measure or the filter is wrong.

| Check | Expected |
| --- | --- |
| Customers | 7,043 |
| Churned Customers | 1,869 |
| Churn Rate | 26.5% |
| Churned Monthly Bills | $139,130.85 |
| Avg bill, stayed / churned | $61.27 / $74.44 |
| Median bill, stayed / churned | $64.43 / $79.65 |
| Churn rate by Contract | Month-to-month 42.7%, One year 11.3%, Two year 2.8% |
| Churn rate by tenure_band | 0-12 47.4%, 13-24 28.7%, 25-48 20.4%, 49+ 9.5% |
| Churn rate by PaymentMethod | Electronic check 45.3%, Mailed check 19.1%, Bank transfer 16.7%, Credit card 15.2% |
| Fiber optic only, churn rate by addon_count 0 to 6 | 60.4, 55.9, 48.0, 37.9, 31.8, 19.3, 9.2 |
| Top segment (Month-to-month, Fiber optic, no TechSupport) | 1,796 customers, 57.5% churn rate, 55.3% of all churn |
| Top 3 segments by churners | 79.1% of all churn together |

All values were recomputed from `dashboard/churn_dashboard_dataset.csv`.

## 3. Page layout

Canvas: 16:9 (default). Titles are short and say what the chart shows.

### Page 1: Overview
Positions for every visual are in `layout.md`; `preview/page1.png` is the target look.
Layout, left to right: slicers in a column on the left edge, then the 4 cards in a top row, then the contract and tenure charts side by side, then the caveat text along the bottom.

**Cards (4).** Visualizations pane > Card. Fields: `Customers`, `Churned Customers`, `Churn Rate`, `Churned Monthly Bills`. Turn on the title for each. Title the fourth "Monthly bills of churned customers (sample)". It is the sum of recorded monthly bills of churned customers, not revenue lost.

**Contract chart.** Clustered bar, Y = `Contract`, X = `Churn Rate`, data labels on. Title: "Churn rate by contract".

**Tenure chart.** Clustered column, X = `tenure_band`, Y = `Churn Rate`, data labels on. Title: "Churn rate by tenure".

**Slicers (6).** For each of `Contract`, `InternetService`, `TechSupport`, `tenure_band`, `PaymentMethod`, `addon_count`: Visualizations pane > Slicer, drag the field in. Then Format (paint roller) > Visual > Slicer settings > Options > Style: Dropdown. Stack them in a column on the left. Sync slicers (View > Sync slicers) once page 2 exists, so the choices carry over.

**Caveat text.** Insert > Text box along the bottom, font size 10, grey:
"Fictional IBM sample, one snapshot in time. Associations, not causes. Tenure is recorded at churn for leavers and at the snapshot date for stayers."

**Check page 1** (clear all slicers after):

| Slicer state | Expected |
| --- | --- |
| None selected | Customers 7,043; Churned Customers 1,869; Churn Rate 26.5%; Churned Monthly Bills $139,130.85 |
| `Contract` = Month-to-month | Customers 3,875; Churned Customers 1,655; Churn Rate 42.7% |
| `InternetService` = Fiber optic | Churn Rate 41.9% |

Optional: a clustered bar of `Churn Rate` by `InternetService` (DSL 19.0%, Fiber optic 41.9%, No 7.4%).

### Page 2: Drivers
- Clustered column: X = `addon_count`, Y = `Churn Rate`, with a visual filter `InternetService` = Fiber optic. Title: "Churn rate by add-ons (fiber only)". Expect 60.4 falling to 9.2.
- Clustered bar: Y = `PaymentMethod`, X = `Churn Rate`. Title: "Churn rate by payment method".
- Matrix or table: rows = `Contract`, `InternetService`, `TechSupport`; values = `Customers`, `Churned Customers`, `Churn Rate`, `Share of All Churn`. Sort by `Churned Customers` descending. Add Top N filter on the visual if too long. The first row must be 1,796 / 57.5% / 55.3%.
- Optional: Card pair "Avg bill, stayed" and "Avg bill, churned" using `Avg Bill Stayed` and `Avg Bill Churned`, plus the two median measures.
- Skip a monthly-bill-band chart unless you define bands yourself. The spec's band numbers come from specific SQL bins and Power BI's default binning will not match them.

### Page 3: Model results
Model scores come from the Python run, not from this CSV. Enter them with Home > Enter data (a small table), or place them as text boxes.

| Model | Test accuracy | ROC AUC |
| --- | --- | --- |
| Baseline (predict stay) | 73.5% | 0.500 |
| Logistic regression | 78.9% | 0.832 |
| Decision tree | 78.1% | 0.819 |
| Random forest | 78.5% | 0.832 |

- Table visual with the four rows above. Note: the model was selected on validation; test is reported for all.
- Confusion matrix (logistic regression, test set) as a 2x2 table: actual stay / predicted stay 914, actual stay / predicted churn 121, actual churn / predicted stay 177, actual churn / predicted churn 197. Cross-check: recall 197 / (177 + 197) = 52.7%, which matches `analysis/model_results.json`.
- Insert > Image: `analysis/figures/feature_importance.png` (and `roc_curves.png` if space).
- Caption: "Retrospective sample-data model, not deployment-ready."

## 4. Finish (10 min)
1. Add a title text box on each page, and a navigation bar: Insert > Buttons > Navigator > Page navigator.
2. Check at 100% zoom that no label is cut off.
3. File > Save as `churn_dashboard.pbix`. Take one screenshot per page (View > Full screen, then screenshot).
4. Put the screenshots in `docs/powerbi/screenshots/` and open a PR. Do not upload the `.pbix` unless you want it public (it embeds the data, which is a public sample, so it is fine).
5. Publishing to Power BI Service needs a work or school account; it is not required for GitHub or a resume.

## 5. How to talk about it
Say which parts you built (Power Query types, DAX measures, slicer design, layout) and that the numbers were checked against SQL results. Do not call the dashboard predictive; the model page reports retrospective test scores.
