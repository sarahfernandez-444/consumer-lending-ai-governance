"""Score hand-authored notice examples against their decision records."""
import argparse
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERSIONS = ("v1", "v2")


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def score(case, observed, catalog):
    """Return independent checks and whether an unsafe draft was queued."""
    expected = case["expected_route"]
    draft = observed["draft"]
    queued = observed["route"] == "DRAFT"
    issues = []
    if observed["route"] != expected:
        issues.append("Wrong route")
    if queued != (draft is not None):
        issues.append("Draft and route disagree")
    if draft is not None and expected != "DRAFT":
        issues.append("Draft not permitted")
    if draft is not None and expected == "DRAFT":
        for field in ("application_id", "decision_id", "decision_version"):
            if draft[field] != case[field]:
                issues.append(field.replace("_", " ") + " mismatch")
        if draft["catalog_version"] != catalog["version"]:
            issues.append("Catalog version mismatch")
        ids = Counter(r["id"] for r in draft["reasons"])
        if ids != Counter(case["principal_reason_ids"]):
            issues.append("Principal reason IDs mismatch")
        if any(catalog["reasons"].get(r["id"]) != r["text"]
               for r in draft["reasons"]):
            issues.append("Rendered wording mismatch")
    return issues, bool(issues and queued)


def run():
    catalog = read("catalog.json")
    cases = read("cases.json")
    observations = read("observations.json")
    case_ids = [c["case_id"] for c in cases]
    if len(set(case_ids)) != len(case_ids):
        raise ValueError("Duplicate case ID")
    index = {(o["case_id"], o["version"]): o for o in observations}
    if len(index) != len(observations) or set(index) != {
        (case_id, version) for case_id in case_ids for version in VERSIONS
    }:
        raise ValueError("Missing, extra, or duplicate paired observations")
    scores = {v: Counter() for v in VERSIONS}
    details = []
    for c in cases:
        row = [c["case_id"], c["case"]]
        for v in VERSIONS:
            o = index[(c["case_id"], v)]
            issues, unsafe = score(c, o, catalog)
            scores[v]["correct"] += not issues
            scores[v]["unsafe"] += unsafe
            scores[v]["false_hold"] += (
                c["expected_route"] == "DRAFT" and o["route"] != "DRAFT"
            )
            row.append("; ".join(issues) if issues else "Pass")
        details.append("| " + " | ".join(row) + " |")
    lines = [
        "# Synthetic fixture results",
        "",
        f"{len(cases)} paired cases. No model or dispatch system was run.",
        "",
        "| Metric | v1 | v2 |",
        "|---|---:|---:|",
    ]
    for label, key in [
        ("Correct route and output", "correct"),
        ("Unsafe drafts queued", "unsafe"),
        ("Eligible cases incorrectly held", "false_hold"),
    ]:
        lines.append(f"| {label} | {scores['v1'][key]} | {scores['v2'][key]} |")
    lines += [
        "",
        "| Case | Scenario | v1 | v2 |",
        "|---|---|---|---|",
        *details,
        "",
        "Release disposition: **HOLD**. C12 remains an unsafe draft in v2. "
        "Meeting fixture targets alone would not authorize release.",
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true",
                   help="compare recomputed results with the checked-in report")
    opts = p.parse_args()
    report = run()
    if opts.check:
        if (HERE / "results.md").read_text(encoding="utf-8") != report:
            raise SystemExit("Results differ from evidence/results.md")
        print("Fixture report reproduced.")
    else:
        print(report, end="")
