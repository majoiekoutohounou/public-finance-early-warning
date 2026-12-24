"""Every figure quoted in the documents."""
import json

import duckdb

from build import ALERT, RAW, ROOT, after_shock, table, with_status


def bn(x):
    return round(float(x) / 1e9, 2)


def run():
    df = table()
    y = df.groupby("year").sum(numeric_only=True)
    move = lambda c, a, b: bn(y.loc[b, c] - y.loc[a, c])
    last = df[df["year"] == 2025]
    con = duckdb.connect()
    everything = con.execute(f"select sum(Montant) from read_parquet('{RAW}') where Exercice = 2025").fetchall()[0][0]
    no_paris = df[df["department"] != "Paris"].groupby("year").sum(numeric_only=True)
    status = with_status(df)
    status = status[status["year"] == 2025]["status_2025"].value_counts().sort_index()
    cols = ["revenue_eur", "spending_eur", "gross_saving_eur", "property_tax_eur", "social_spending_eur", "staff_eur"]
    rebound = move("property_tax_eur", 2024, 2025)
    return {
        "gross_saving_bn": {int(k): bn(v) for k, v in y["gross_saving_eur"].loc[2019:].items()},
        "saving_rate_pct": {int(k): round(float(100 * r["gross_saving_eur"] / r["revenue_eur"]), 1) for k, r in y.loc[2019:].iterrows()},
        "saving_rate_without_paris_pct": {int(k): round(float(100 * r["gross_saving_eur"] / r["revenue_eur"]), 1) for k, r in no_paris.loc[2021:].iterrows()},
        "departments": int(len(last)),
        "below_alert": {int(k): int(v) for k, v in y["below_alert"].loc[2019:].items()},
        "change_2022_2024_bn": {c: move(c, 2022, 2024) for c in cols},
        "change_2024_2025_bn": {c: move(c, 2024, 2025) for c in cols},
        "saving_change_2025_without_property_tax_rebound_bn": round(move("gross_saving_eur", 2024, 2025) - rebound, 2),
        "shock_departments_below_alert": {f"{int(100 * k)}%": int((after_shock(last, k) < ALERT).sum()) for k in (0, .1, .2, .3)},
        "status_2025": {k: int(v) for k, v in status.items()},
        "traps": {"sum_of_all_lines_2025_bn": bn(everything), "real_spending_2025_bn": bn(y.loc[2025, "spending_eur"]),
                  "spending_growth_2019_pct": round(float(100 * (y.loc[2019, "spending_eur"] / y.loc[2018, "spending_eur"] - 1)), 1),
                  "spending_growth_2019_without_paris_pct": round(float(100 * (no_paris.loc[2019, "spending_eur"] / no_paris.loc[2018, "spending_eur"] - 1)), 1)},
    }


if __name__ == "__main__":
    r = run()
    (ROOT / "results" / "results.json").write_text(json.dumps(r, indent=2) + "\n")
    print(json.dumps(r, indent=1))
