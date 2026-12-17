"""Tests for maintainer determinations (reviews.yaml, reviews.py).

A determination replaces a cell's verdict only as data, bound to the landing
page it was made for, and always visibly: the automated verdict stays in the
results and every report marks the cell.
"""

from __future__ import annotations

import json

import pytest
from typer.testing import CliRunner

from basic_check import cli, report, reviews

ENTRY = """\
reviews:
  - node: lv
    points: [5b, 5c]
    verdict: PASS
    url: https://lv.example/en/
    date: 2026-12-17
    evidence:
      - the terms of use page
    note: The policy is two hops away.
"""


def _write(tmp_path, text=ENTRY):
    p = tmp_path / "reviews.yaml"
    p.write_text(text, encoding="utf-8")
    return p


def _res(pid, verdict="FAIL"):
    return {"point_id": pid, "title": f"Point {pid}", "verdict": verdict,
            "message": "no AUP link found", "evidence": ["https://lv.example/en/"],
            **({"reviewer_action": "Ask the node to link it."} if verdict == "FAIL" else {})}


def _row(url="https://lv.example/en"):
    return {"id": "lv", "name": "Latvia", "url": url,
            "results": [_res("4", "PASS"), _res("5b"), _res("5c")],
            "results_depth_1": [_res("5b"), _res("5c")], "fetch": {}}


def test_load_returns_the_entries_and_the_file_hash(tmp_path):
    dets, meta = reviews.load(_write(tmp_path))
    assert dets[0]["points"] == ["5b", "5c"] and dets[0]["date"] == "2026-12-17"
    assert meta["source"] == "reviews.yaml" and len(meta["sha256"]) == 64


def test_no_file_or_no_reviews_means_no_determinations(tmp_path):
    assert reviews.load(None)[0] == []
    assert reviews.load(tmp_path / "absent.yaml")[0] == []


@pytest.mark.parametrize("old,new,msg", [
    ("    date: 2026-12-17\n", "    date: 2026-12-17\n    reviewer: A Person\n", "name no person"),
    ("    evidence:\n      - the terms of use page\n", "", "missing evidence"),
    ("verdict: PASS", "verdict: MAYBE", "verdict must be"),
    ("[5b, 5c]", "[5b, 9]", "unknown point"),
    ("date: 2026-12-17", "date: yesterday", "YYYY-MM-DD"),
    ("- the terms of use page", "- the page says: yes", "plain text"),
])
def test_malformed_entries_are_rejected_with_the_field(tmp_path, old, new, msg):
    with pytest.raises(reviews.ReviewError, match=msg):
        reviews.load(_write(tmp_path, ENTRY.replace(old, new)))


def test_apply_keeps_the_automated_verdict_at_both_depths(tmp_path):
    dets, _ = reviews.load(_write(tmp_path))
    row = _row()
    assert reviews.apply(row, dets) == []
    for key in ("results", "results_depth_1"):
        for r in row[key]:
            if r["point_id"] in ("5b", "5c"):
                assert r["verdict"] == "PASS" and r["automated_verdict"] == "FAIL"
                assert set(r["review"]) == {"date", "evidence", "note"}
                assert r["message"] == "no AUP link found"
    assert "review" not in row["results"][0]


def test_apply_twice_does_not_lose_the_automated_verdict(tmp_path):
    dets, _ = reviews.load(_write(tmp_path))
    row = _row()
    reviews.apply(row, dets)
    reviews.apply(row, dets)
    assert row["results"][1]["automated_verdict"] == "FAIL"


def test_a_determination_for_another_url_does_not_apply(tmp_path):
    dets, _ = reviews.load(_write(tmp_path))
    row = _row(url="https://lv.example/new/")
    stale = reviews.apply(row, dets)
    assert row["results"][1]["verdict"] == "FAIL" and "review" not in row["results"][1]
    assert stale[0]["configured_url"] == "https://lv.example/new/"


def _run(tmp_path):
    dets, meta = reviews.load(_write(tmp_path))
    row = _row()
    reviews.apply(row, dets)
    pts = [{"id": p, "title": f"Point {p}", "requirement": "r", "decidable": True}
           for p in ("4", "5b", "5c")]
    run = {"run_id": "t", "generated_at": "2026-12-17T10:00:00+00:00",
           "checklist": {"checklist_version": "3.2", "checklist_date": "2026-01-01", "points": pts},
           "nodes": [row]}
    run["reviews"] = reviews.summary(run, meta, [])
    return run


def test_summary_lists_the_reviewed_cells(tmp_path):
    applied = _run(tmp_path)["reviews"]["applied"]
    assert [(a["point_id"], a["automated_verdict"], a["verdict"]) for a in applied] == [
        ("5b", "FAIL", "PASS"), ("5c", "FAIL", "PASS")]


def test_every_report_marks_the_reviewed_cells(tmp_path):
    run = _run(tmp_path)
    md = report.render_markdown(run, tmp_path / "r.md").read_text(encoding="utf-8")
    assert "Maintainer determinations." in md and "maintainer determination of 2026-12-17" in md
    assert "The tool's own verdict:" in md and "no AUP link found" in md
    page = report.render_html(run, tmp_path / "index.html").read_text(encoding="utf-8")
    # two cells in each of the depth-1 and depth-2 matrices
    assert page.count('class="v pass reviewed"') == 4
    assert "Maintainer determination" in page and "automated verdict FAIL" in page
    assert "Reviewer action:" not in page
    csv = report.render_csv(run, tmp_path / "r.csv").read_text(encoding="utf-8").splitlines()
    assert csv[0].endswith("automated_verdict,reviewed_on")
    assert [ln.split(",")[-2:] for ln in csv[1:]] == [["", ""], ["FAIL", "2026-12-17"],
                                                      ["FAIL", "2026-12-17"]]


def test_an_unreviewed_run_shows_no_review_marks(tmp_path):
    run = _run(tmp_path)
    node = run["nodes"][0]
    for r in node["results"] + node["results_depth_1"]:
        r.pop("review", None)
        r.pop("automated_verdict", None)
    run["reviews"] = {"source": None, "applied": [], "not_applied": []}
    page = report.render_html(run, tmp_path / "index.html").read_text(encoding="utf-8")
    assert "v pass reviewed" not in page and report.REVIEW_MARK not in page


def _evidence_dir(tmp_path):
    import shutil
    out = tmp_path / "results"
    shutil.copytree(cli.ROOT / "results" / "evidence", out / "evidence")
    return out


def test_the_committed_latvia_determination_applies_and_no_reviews_reverts_it(tmp_path):
    out = _evidence_dir(tmp_path)
    if not (out / "evidence" / "eosc-lv.json").exists():
        pytest.skip("no evidence for eosc-lv")
    r = CliRunner().invoke(cli.app, ["assess", "--results", str(out), "--only", "eosc-lv"],
                           catch_exceptions=False)
    assert r.exit_code == 0, r.output
    lv = json.loads((out / "results.json").read_text())["nodes"][0]
    cells = {x["point_id"]: x for x in lv["results"]}
    assert cells["5b"]["verdict"] == cells["5c"]["verdict"] == "PASS"
    assert cells["5b"]["automated_verdict"] == "FAIL"
    r = CliRunner().invoke(cli.app, ["assess", "--results", str(out), "--only", "eosc-lv",
                                     "--no-reviews"], catch_exceptions=False)
    assert r.exit_code == 0, r.output
    data = json.loads((out / "results.json").read_text())
    cells = {x["point_id"]: x for x in data["nodes"][0]["results"]}
    assert cells["5b"]["verdict"] == "FAIL" and "review" not in cells["5b"]
    assert data["reviews"]["applied"] == []
