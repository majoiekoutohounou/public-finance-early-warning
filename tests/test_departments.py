import csv
import json
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from build import OUT, RAW, after_shock

pytestmark = pytest.mark.skipif(not (RAW.exists() and OUT.exists()), reason="public file not downloaded")


@pytest.fixture(scope="module")
def table():
    return pd.read_csv(OUT)


def test_one_row_per_department_and_year(table):
    assert not table.duplicated(["year", "department"]).any()
    assert (table.groupby("year")["department"].nunique() == 97).all()


def test_saving_is_revenue_minus_spending(table):
    gap = table["revenue_eur"] - table["spending_eur"] - table["gross_saving_eur"]
    assert gap.abs().max() < 1


def test_social_and_staff_are_inside_spending(table):
    assert (table["social_spending_eur"] + table["staff_eur"] <= table["spending_eur"]).all()


@pytest.mark.parametrize("year,official", [(2021, 16.4), (2022, 16.7), (2023, 10.2), (2024, 6.9)])
def test_close_to_the_official_rate_without_paris(table, year, official):
    g = table[(table["year"] == year) & (table["department"] != "Paris")]
    assert abs(100 * g["gross_saving_eur"].sum() / g["revenue_eur"].sum() - official) < 0.2


def test_no_shock_changes_nothing(table):
    assert (after_shock(table, 0).round(2) - table["saving_rate_pct"]).abs().max() < 0.011


def test_results_are_current():
    from analyse import run
    assert json.loads(json.dumps(run())) == json.loads((ROOT / "results" / "results.json").read_text())


def test_expected_answers_are_current():
    from expected_answers import questions
    rows = [tuple(r) for r in list(csv.reader(open(ROOT / "quicksight" / "expected_answers.csv")))[1:]]
    assert rows == questions() and len(rows) == 20


def test_every_field_is_described(table):
    assert [r["field"] for r in csv.DictReader(open(ROOT / "quicksight" / "fields.csv"))] == list(table.columns)
