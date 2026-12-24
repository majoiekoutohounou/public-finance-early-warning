"""One row per department and year, main budget only."""
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "ofgl-base-departements.parquet"
OUT = ROOT / "data" / "quicksight" / "departments.csv"
MEASURES = {
    "revenue_eur": "Recettes de fonctionnement",
    "spending_eur": "Dépenses de fonctionnement",
    "gross_saving_eur": "Epargne brute",
    "net_saving_eur": "Epargne nette",
    "property_tax_eur": "DMTO avant péreq.",
    "social_spending_eur": "Dépenses d'intervention",
    "staff_eur": "Frais de personnel",
    "debt_eur": "Encours de dette",
}
ALERT = 7.0  # gross saving below 7% of revenue: threshold commonly used in France


def table():
    con = duckdb.connect()
    sums = ", ".join(f"coalesce(sum(Montant) filter (\"Agrégat\" = '{v.replace(chr(39), chr(39) * 2)}'), 0) as {k}"
                     for k, v in MEASURES.items())
    df = con.execute(f"""
        select Exercice as year, "Nom 2025 Département" as department, "Nom 2025 Région" as region,
               "Rural / urbain" as area_type, max("Population totale") as population, {sums}
        from read_parquet('{RAW}')
        where "Type de budget" = 'Budget principal'
        group by all order by year, department""").df()
    df["saving_rate_pct"] = (100 * df["gross_saving_eur"] / df["revenue_eur"]).round(2)
    df["below_alert"] = (df["saving_rate_pct"] < ALERT).astype(int)
    return df


def after_shock(d, drop):
    """Saving rate if property tax fell by this share and nothing else moved."""
    lost = drop * d["property_tax_eur"]
    return 100 * (d["gross_saving_eur"] - lost) / (d["revenue_eur"] - lost)


def with_status(df):
    """Status of each department in the last year."""
    last, before = df["year"].max(), df["year"].max() - 1
    d = df[df["year"] == last].set_index("department")
    low_before = df[df["year"] == before].set_index("department")["below_alert"]
    status = pd.Series("3. No alert", index=d.index)
    status[after_shock(d, 0.20) < ALERT] = "2. Exposed to a 20% property tax drop"
    status[d["below_alert"] == 1] = "1. Below the alert this year"
    status[(d["below_alert"] == 1) & (low_before == 1)] = "0. Below the alert two years running"
    return df.merge(status.rename("status_2025"), left_on="department", right_index=True)


if __name__ == "__main__":
    out = with_status(table())
    out = out[out["year"] >= 2019].sort_values(["year", "department"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)
    print(len(out), "rows,", out["department"].nunique(), "departments")
