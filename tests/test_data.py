"""Checks that every figure in the data files is complete and sourced."""
import csv
from pathlib import Path

import pytest

DATA = Path(__file__).resolve().parent.parent / "data"
FILES = ["indicators.csv", "forecasts_fy27.csv"]


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.mark.parametrize("name", FILES)
def test_keys_are_unique(name):
    keys = [r["key"] for r in rows(name)]
    assert len(keys) == len(set(keys))


@pytest.mark.parametrize("name", FILES)
def test_every_value_is_a_number(name):
    for r in rows(name):
        float(r["value"])


@pytest.mark.parametrize("name", FILES + ["credit_ratings.csv"])
def test_every_row_has_a_source_link(name):
    for r in rows(name):
        assert r["source_url"].startswith("https://"), r


@pytest.mark.parametrize("name", FILES)
def test_dates_are_iso_or_blank(name):
    for r in rows(name):
        if r["date"]:
            y, m, d = r["date"].split("-")
            assert len(y) == 4 and len(m) == 2 and len(d) == 2


def test_percentages_are_plausible():
    for r in rows("indicators.csv"):
        if r["unit"] == "%":
            assert -50 < float(r["value"]) < 100, r


def test_headline_figures():
    by_key = {r["key"]: float(r["value"]) for r in rows("indicators.csv")}
    assert by_key["rem_fy26"] == 35.56
    assert by_key["infl_2026_11"] == 7.97
    assert by_key["npl_2026_09"] == 33.8


def test_every_row_cites_a_reference():
    ids = {r["id"] for r in rows("references.csv")}
    for name in FILES + ["credit_ratings.csv"]:
        for r in rows(name):
            assert r["ref"] in ids, r
