"""Checks that the dashboard builds and carries all the data."""
import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_dashboard_builds(tmp_path):
    out = tmp_path / "index.html"
    subprocess.run([sys.executable, "scripts/build_dashboard.py", str(out)], cwd=ROOT, check=True)
    html = out.read_text(encoding="utf-8")
    assert html.startswith("<!DOCTYPE html>")
    assert "d3.min.js" in html
    with open(ROOT / "data" / "indicators.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            assert f'"key": "{r["key"]}"' in html


def test_built_dashboard_is_up_to_date(tmp_path):
    out = tmp_path / "index.html"
    subprocess.run([sys.executable, "scripts/build_dashboard.py", str(out)], cwd=ROOT, check=True)
    assert out.read_text(encoding="utf-8") == (ROOT / "dashboard" / "index.html").read_text(encoding="utf-8")
