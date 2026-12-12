# Build sheet: churn dashboard in Power BI Desktop

Start to finish about 45 minutes the first time. Every click is numbered. The number each visual must
show is in `README.md`; where each visual sits is in `layout.md`; the target look is
`preview/page1.png`.

You need: Windows, Power BI Desktop (free, Microsoft Store), this repo on the laptop, `docs/powerbi/`
open in File Explorer, and Notepad for the DAX file.

## A. Load (1-7, about 8 min)

1. Power BI Desktop > **Blank report**.
2. **File > Save as** > `Documents\churn_dashboard.pbix`. Keep it out of the repo: it is a binary and
   git does not need it.
3. **Home > Get data > Text/CSV** > pick `docs/powerbi/churn_powerbi_model.csv` > **Transform Data**.
4. Check the status bar at the bottom of Power Query: **7,043 rows**. Anything else means the wrong file.
5. Set types by clicking the icon in each column header:
   - Whole number: `tenure`, `addon_count`, `SeniorCitizen`, `churned`, `tenure_band_order`, `contract_order`
   - Decimal number: `MonthlyCharges`, `TotalCharges`
   - Everything else stays Text. `TotalCharges` shows 11 nulls: those are the tenure-0 customers, leave them null.
6. **Home > Close & Apply**.
7. In the Data pane, right-click the table `churn_powerbi_model` > **Rename** > `churn`. The measures use that exact name.

## B. Model (8-12, about 7 min)

8. **View > Themes > Browse for themes** > `docs/powerbi/churn_theme.json`. The page turns light grey; that is the theme.
9. Open `churn_measures.dax` in Notepad. Make the 10 measures: Data view (left rail, table icon) >
   right-click `churn` > **New measure** > paste one block > Enter. Repeat for each.
10. Select `Churn Rate` > Measure tools > Format > **Percentage**, 1 decimal.
11. Select `Churned Monthly Bills` > Measure tools > Format > **Currency**, 2 decimals.
12. Sort the two text columns: Data view > click `tenure_band` > Column tools > **Sort by column** >
    `tenure_band_order`. Then `Contract` > Sort by column > `contract_order`. Without this the charts
    sort alphabetically and 49+ lands in the wrong place.

## C. Page 1, Overview (13-20, about 15 min)

13. Rename the page tab to `Overview`. Click empty canvas > Format page (paintbrush) > Canvas settings >
    **16:9, 1280 x 720**.
14. **Insert > Text box** twice: the title and the subtitle, wording in `layout.md`.
15. **4 cards.** Visualizations > **Card**, drag `Customers` into Fields. Select the visual >
    Format > General > Properties > Size and style, and type the position from `layout.md`. Repeat for
    `Churned Customers`, `Churn Rate`, `Churned Monthly Bills`. Title the fourth
    `Monthly bills of churned customers (sample)`.
16. **Churn rate by contract.** Visualizations > **Clustered bar chart**. Y-axis `Contract`,
    X-axis `Churn Rate`. Format > Visual > Data labels > On. Title `Churn rate by contract`.
17. **Churn rate by tenure.** Visualizations > **Clustered column chart**. X-axis `tenure_band`,
    Y-axis `Churn Rate`, data labels on, title `Churn rate by tenure`.
18. **6 slicers.** Visualizations > **Slicer**, drag the field in, then Format > Visual >
    Slicer settings > Options > Style = **Dropdown**. One each for `Contract`, `InternetService`,
    `TechSupport`, `tenure_band`, `PaymentMethod`, `addon_count`. Stack them down the left column.
19. **Caveat.** Insert > Text box, 10 pt grey, the three sentences in `layout.md`.
20. **Number check.** Clear every slicer (the eraser icon in each slicer header). You must see
    7,043 / 1,869 / 26.5% / $139,130.85, contract 42.7 - 11.3 - 2.8, tenure 47.4 - 28.7 - 20.4 - 9.5.
    Then set `Contract` = Month-to-month: 3,875 customers, 1,655 churned, 42.7%. Set
    `InternetService` = Fiber optic: 41.9%. Clear again before moving on.

## D. Page 2, Drivers (21-25, about 12 min)

21. New page (the **+** at the bottom), rename `Drivers`, add the title text box.
22. Clustered column: X `addon_count`, Y `Churn Rate`. In the Filters pane drag `InternetService` into
    "Filters on this visual" and tick only **Fiber optic**. Title `Churn rate by add-ons (fiber only)`.
    Expect 60.4 falling to 9.2 as add-ons go 0 to 6.
23. Clustered bar: Y `PaymentMethod`, X `Churn Rate`. Expect 45.3 / 19.1 / 16.7 / 15.2.
24. Matrix: Rows `Contract`, `InternetService`, `TechSupport`. Values `Customers`, `Churned Customers`,
    `Churn Rate`, `Share of All Churn`. Click the `Churned Customers` column header to sort descending.
    Top row must read 1,796 / 57.5% / 55.3%.
25. Four small cards from the bill measures: `Avg Bill Stayed` 61.27, `Avg Bill Churned` 74.44,
    `Median Bill Stayed` 64.43, `Median Bill Churned` 79.65.

## E. Page 3, Model results (26-29, about 8 min)

26. New page, rename `Model results`.
27. **Home > Enter data**: three columns (Model, Test accuracy, ROC AUC) and the 4 rows from
    `README.md`. Name the table `model_scores` > Create. Then a **Table** visual with those columns.
28. Confusion matrix as a small typed table (also Enter data): actual stay / predicted stay 914,
    actual stay / predicted churn 121, actual churn / predicted stay 177, actual churn / predicted churn 197.
    Cross-check: recall 197 / (177 + 197) = 52.7%, which is what `analysis/model_results.json` says.
29. **Insert > Image** > `analysis/figures/feature_importance.png`. Caption text box:
    `Retrospective sample-data model, not deployment-ready.`

## F. Finish (30-33, about 5 min)

30. **Insert > Buttons > Navigator > Page navigator**, then place it top right on each page.
31. **View > Sync slicers.** Page 1: tick Sync and Visible for all 6 slicers. Pages 2 and 3: tick Sync,
    leave Visible unticked, so the filter selection carries over without the slicers taking space.
32. **View > Page view > Actual size.** Nothing may be cut off or overlapping.
33. **Screenshot each page.** View > Full screen, then Win + Shift + S, save as
    `docs/powerbi/screenshots/page1.png`, `page2.png`, `page3.png`. Send them over before using them
    anywhere: every number gets checked against the CSV first.

## If a number is wrong

| Symptom | Cause |
| --- | --- |
| Rate shows 0.27 instead of 27% | `Churn Rate` not formatted as Percentage (step 10) |
| Churn rate above 100% | the `churned` column was averaged with the wrong filter, or `Customers` is counting rows after a filter you did not mean to apply |
| Card shows 7,044 | header row imported as data: re-import and tick "Use first row as headers" |
| Tenure chart order looks odd | step 12 was skipped |
| $139,130.85 missing cents | number format on the measure, not the data |
