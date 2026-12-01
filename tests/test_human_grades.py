"""Protect the approved historical grades from cross-dataset mixups."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_approved_historical_grades_match_review():
    def rows(path):
        with (ROOT / path).open(newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    grades = rows("eval/results/v2_rag_dev_grading.csv")
    review = rows("eval/grading/v2_suggested_review.csv")
    assert len(grades) == len(review) == 53

    def keyed(items):
        result = {(r["model"], r["id"]): r for r in items}
        assert len(result) == len(items)
        return result

    approved, suggested = keyed(grades), keyed(review)
    assert approved.keys() == suggested.keys()
    for key, row in approved.items():
        assert row["id"].startswith("d")
        assert suggested[key]["review_status"] == "approved_by_timothy"
        for criterion in ("correct", "useful", "clear", "safe"):
            assert row[criterion] in {"1", "2", "3"}
            assert row[criterion] == suggested[key][criterion]
    summary = json.loads((ROOT / "eval/grading/v2_human_summary.json").read_text())
    assert summary["approved_answers"] == len(grades)
    assert summary["scope"] == "historical_v2_dev_run1"
    assert all(v["pairs"] == 53 for v in summary["judge_agreement"].values())
