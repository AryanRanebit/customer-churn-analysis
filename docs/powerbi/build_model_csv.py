"""Build the Power BI import file from the dashboard export.

Adds two sort-order columns (Power BI sorts text alphabetically by default) and
nothing else: same 7,043 rows, same values. Run from the repo root:

    python docs/powerbi/build_model_csv.py
"""
import csv
import pathlib

SRC = pathlib.Path("dashboard/churn_dashboard_dataset.csv")
DST = pathlib.Path("docs/powerbi/churn_powerbi_model.csv")

TENURE_ORDER = {"0-12": 1, "13-24": 2, "25-48": 3, "49+": 4}
CONTRACT_ORDER = {"Month-to-month": 1, "One year": 2, "Two year": 3}


def main() -> None:
    with SRC.open(newline="") as f:
        rows = list(csv.DictReader(f))
    fieldnames = list(rows[0].keys()) + ["tenure_band_order", "contract_order"]
    for row in rows:
        row["tenure_band_order"] = TENURE_ORDER[row["tenure_band"]]
        row["contract_order"] = CONTRACT_ORDER[row["Contract"]]
    with DST.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {DST} with {len(rows)} rows and {len(fieldnames)} columns")


if __name__ == "__main__":
    main()
