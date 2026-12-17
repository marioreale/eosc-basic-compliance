"""Maintainer determinations: a person's verdict on a cell the tool got wrong or
could not decide, recorded in reviews.yaml and applied at assessment time.

The tool never edits its own verdicts by hand, and it does not here either. A
determination is data, committed next to nodes.yaml, with the date and
the evidence that was read. It names no person: published results carry no
personal data. When the results are assessed (by
`assess` or `run`, or for one row by --update-results-for-node), each
determination replaces the verdict of its cell and the automated verdict is
kept beside it, in `automated_verdict`, with the tool's own message and
evidence untouched. Every report marks such a cell as reviewed, so nothing
looks like the tool's own conclusion when it is not.

A determination is bound to the landing page URL it was made for. When the
node's URL in nodes.yaml changes, it stops applying (the page it judged is not
the one assessed any more), and the run lists it under `reviews.not_applied`.
It also applies to the depth-1 assessment of a depth-2 run, so the comparison
between the two depths still shows only what the crawl changed.
"""
from __future__ import annotations

import hashlib
from datetime import date
from pathlib import Path

import yaml

VERDICTS = ("PASS", "FAIL")
POINTS = ("1", "1R", "2", "3", "4", "5a", "5b", "5c", "6", "7")
REQUIRED = ("node", "points", "verdict", "url", "date", "evidence")


class ReviewError(ValueError):
    """reviews.yaml is malformed; the message names the entry and the field."""


def load(path: Path | None) -> tuple[list[dict], dict]:
    """The determinations in `path`, validated, and where they came from.

    No file (or path None, for --no-reviews) means no determinations: a run
    without reviews.yaml is the tool's verdicts alone.
    """
    if path is None or not path.exists():
        return [], {"source": None, "sha256": None}
    raw = path.read_bytes()
    data = yaml.safe_load(raw) or {}
    entries = data.get("reviews") or []
    if not isinstance(entries, list):
        raise ReviewError(f"{path.name}: 'reviews' must be a list")
    out = []
    for i, e in enumerate(entries, 1):
        where = f"{path.name}, entry {i}"
        if not isinstance(e, dict):
            raise ReviewError(f"{where}: not a mapping")
        if "reviewer" in e:
            # Published results carry no personal data: a determination names no one.
            raise ReviewError(f"{where}: 'reviewer' is not a field (determinations name no person)")
        missing = [k for k in REQUIRED if not e.get(k)]
        if missing:
            raise ReviewError(f"{where}: missing {', '.join(missing)}")
        points = [str(p) for p in (e["points"] if isinstance(e["points"], list) else [e["points"]])]
        bad = [p for p in points if p not in POINTS]
        if bad:
            raise ReviewError(f"{where}: unknown point(s) {', '.join(bad)}")
        if e["verdict"] not in VERDICTS:
            raise ReviewError(f"{where}: verdict must be one of {', '.join(VERDICTS)}")
        when = e["date"]
        if not isinstance(when, date):
            try:
                when = date.fromisoformat(str(when))
            except ValueError:
                raise ReviewError(f"{where}: date must be YYYY-MM-DD") from None
        evidence = e["evidence"] if isinstance(e["evidence"], list) else [e["evidence"]]
        if not all(isinstance(x, str) for x in evidence):
            # An unquoted "text: more" line is a YAML mapping, not a sentence.
            raise ReviewError(f"{where}: each evidence item must be plain text (quote it)")
        out.append({
            "node": str(e["node"]), "points": points, "verdict": e["verdict"],
            "url": str(e["url"]), "date": when.isoformat(),
            "evidence": [str(x) for x in evidence],
            "note": " ".join(str(e.get("note", "")).split()),
        })
    return out, {"source": path.name, "sha256": hashlib.sha256(raw).hexdigest()}


def apply(entry: dict, determinations: list[dict]) -> list[dict]:
    """Apply the determinations for this row in place; return those that did
    not apply because they were made for another URL of the node."""
    stale = []
    for d in determinations:
        if d["node"] != entry["id"]:
            continue
        if d["url"].rstrip("/") != entry["url"].rstrip("/"):
            stale.append({"node": d["node"], "points": d["points"], "url": d["url"],
                          "configured_url": entry["url"], "date": d["date"]})
            continue
        for key in ("results", "results_depth_1"):
            for res in entry.get(key, []):
                if res["point_id"] not in d["points"]:
                    continue
                res.setdefault("automated_verdict", res["verdict"])
                res["verdict"] = d["verdict"]
                res["review"] = {k: d[k] for k in ("date", "evidence", "note")}
    return stale


def summary(run: dict, meta: dict, stale: list[dict]) -> dict:
    """The run's `reviews` record: the file, and every cell a determination changed
    or confirmed (depth-2 results only, which are the ones the run reports)."""
    applied = []
    for node in run["nodes"]:
        for res in node.get("results", []):
            if res.get("review"):
                applied.append({
                    "node": node["id"], "point_id": res["point_id"], "verdict": res["verdict"],
                    "automated_verdict": res.get("automated_verdict"),
                    "date": res["review"]["date"],
                })
    return {**meta, "applied": applied, "not_applied": stale}
