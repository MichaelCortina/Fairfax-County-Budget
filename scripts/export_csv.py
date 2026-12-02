"""Writes the budget figures in data/ out as long-format CSV files in data/csv/.

Run: python3 scripts/export_csv.py
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "data"))
import general_fund as gf  # noqa: E402
import capital as cap  # noqa: E402

OUT = ROOT / "data" / "csv"
OUT.mkdir(parents=True, exist_ok=True)
YEARS = range(2018, 2028)
NEW, OLD = "FY 2021-2027 program areas", "FY 2018-2020 program areas"

rows = []
for y in YEARS:
    for c, v in zip(gf.R_CATS, gf.receipts[y]["vals"]):
        rows.append([y, "Receipts", "Category", c, "", v, "Revenue sources"])
    if y >= 2021:
        cats, vals, scheme = gf.D_CATS, gf.disb[y]["vals"], NEW
    else:
        cats, vals, scheme = gf.D_OLD_CATS, gf.disb_old[y]["vals"], OLD
    for c, v in zip(cats, vals):
        rows.append([y, "Disbursements", "Category", c, "", v, scheme])
    details = [
        ("Disbursements", "Schools", ["School operating transfer", "School debt service", "School construction (capital)"], gf.schools[y]),
        ("Receipts", "Local Taxes", ["Local sales tax", "BPOL tax", "Meals (food & beverage) tax", "Consumer utility taxes", "Other local taxes"], gf.local_tax[y]),
        ("Disbursements", "Public Safety", ["Police", "Fire and Rescue", "Sheriff (public safety portion)", "Other public safety"], gf.pubsafety[y]),
    ]
    for flow, parent, names, vals in details:
        for n, v in zip(names, vals):
            if v is not None:
                rows.append([y, flow, "Detail", n, parent, round(v * 1e6), ""])

with open(OUT / "general_fund.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["fiscal_year", "flow", "level", "category", "parent", "amount_usd", "category_scheme"])
    w.writerows(rows)

EX_NAMES = ["School construction", "Wastewater (sewers)", "Stormwater", "Transportation (C&I tax)", "Metro construction",
            "Affordable housing", "Commitments, contributions & facility maintenance", "Paydown projects",
            "NOVA Parks contribution (bonds)", "Other projects"]
SRC_NAMES = ["General obligation bonds", "Sewer revenue", "Stormwater service district", "Commercial & industrial tax",
             "Affordable housing real estate tax", "General Fund", "Other sources"]
crow = []
for y in YEARS:
    total, debt, capex = cap.SUM[y]
    crow += [[y, "Summary", "Total capital program", total], [y, "Summary", "Debt service", debt],
             [y, "Summary", "Capital expenditures", capex]]
    crow += [[y, "Projects", n, v] for n, v in zip(EX_NAMES, cap.EX[y])]
    crow += [[y, "Sources", n, v] for n, v in zip(SRC_NAMES, cap.SRC[y])]
    crow.append([y, "Bond detail", "School construction bonds", cap.SBOND[y]])

with open(OUT / "capital.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["fiscal_year", "view", "category", "amount_usd"])
    w.writerows(crow)

print(f"Wrote {len(rows)} rows to data/csv/general_fund.csv and {len(crow)} rows to data/csv/capital.csv")
