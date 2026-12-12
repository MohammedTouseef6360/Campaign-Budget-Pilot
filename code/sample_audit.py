from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from config import SAMPLE_OUTPUT_PATH
from data_layer import load_all_requests, load_case, read_csv
from decision_engine import build_plan
from evaluator import parse_json_array, validate_plan

OUT = Path(__file__).resolve().parent / "evaluation" / "sample_field_audit.md"
FIELDS = ("allocations_json", "decision_metrics_json", "creative_recommendations_json", "comparisons_json", "evidence_refs_json")


def arr(row: dict, field: str) -> list:
    try:
        return json.loads(row[field])
    except (KeyError, TypeError, json.JSONDecodeError):
        return []


def keyshape(items: list, keys: tuple[str, ...]) -> bool:
    return all(isinstance(x, dict) and all(k in x for k in keys) for x in items)


def allocation_key(items: list) -> list:
    return sorted((x["ad_variant_id"], x["scope"]["scope_id"], round(float(x["allocation_usd"]), 2)) for x in items)


def terms(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 3}


def main() -> int:
    requests = load_all_requests(sample=True)
    gold_rows = {r["case_id"]: r for r in read_csv(SAMPLE_OUTPUT_PATH)}
    plans: dict[str, dict] = {}
    mismatches: dict[str, list[str]] = {}
    for request in requests:
        cid = request["case_id"]
        try:
            plan = build_plan(load_case(cid, requests))
            plans[cid] = plan
            problems = validate_plan(plan, request)
            if problems:
                mismatches.setdefault(cid, []).append("validator: " + ", ".join(problems))
        except Exception as exc:
            mismatches.setdefault(cid, []).append(f"plan build: {type(exc).__name__}")

    checks = {key: 0 for key in ("alloc", "unalloc", "metric", "creative", "comparison", "evidence", "rationale")}
    source_overlap_total = 0.0
    rationale_coverage_total = 0.0
    for request in requests:
        cid = request["case_id"]
        plan, gold = plans.get(cid), gold_rows.get(cid)
        if plan is None or gold is None:
            mismatches.setdefault(cid, []).append("missing generated or reference row")
            continue
        if plan.get("case_id") != gold.get("case_id"):
            mismatches.setdefault(cid, []).append("case_id differs")
        try:
            alloc_match = allocation_key(arr(plan, "allocations_json")) == allocation_key(arr(gold, "allocations_json"))
        except (KeyError, TypeError, ValueError):
            alloc_match = False
        if alloc_match: checks["alloc"] += 1
        else: mismatches.setdefault(cid, []).append("allocation values differ")
        if abs(float(plan["unallocated_budget_usd"]) - float(gold["unallocated_budget_usd"])) <= .02: checks["unalloc"] += 1
        else: mismatches.setdefault(cid, []).append("unallocated budget differs")

        pmetrics, gmetrics = arr(plan, "decision_metrics_json"), arr(gold, "decision_metrics_json")
        mkeys = ("ad_variant_id", "scope", "primary", "secondary")
        if keyshape(pmetrics, mkeys) and keyshape(gmetrics, mkeys): checks["metric"] += 1
        else: mismatches.setdefault(cid, []).append("decision metric key shape differs")
        pcreative, gcreative = arr(plan, "creative_recommendations_json"), arr(gold, "creative_recommendations_json")
        ckeys = ("ad_variant_id", "element", "proposed_change", "reason", "reference", "source_id")
        if keyshape(pcreative, ckeys) and keyshape(gcreative, ckeys): checks["creative"] += 1
        else: mismatches.setdefault(cid, []).append("creative key shape differs")
        pcomp, gcomp = arr(plan, "comparisons_json"), arr(gold, "comparisons_json")
        valid_comp = lambda xs: all(isinstance(x, dict) and x.get("status") in {"analyzed", "proposed"} and all(isinstance(x.get(k), list) for k in ("arms", "varied", "held_fixed")) and bool(x.get("finding") or x.get("decision_rule")) for x in xs)
        if valid_comp(pcomp) and valid_comp(gcomp) and sorted(x["status"] for x in pcomp) == sorted(x["status"] for x in gcomp): checks["comparison"] += 1
        else: mismatches.setdefault(cid, []).append("comparison statuses or required fields differ")
        pids = {x.get("source_id") for x in arr(plan, "evidence_refs_json") if isinstance(x, dict) and x.get("source_id")}
        gids = {x.get("source_id") for x in arr(gold, "evidence_refs_json") if isinstance(x, dict) and x.get("source_id")}
        overlap = len(pids & gids) / len(gids) if gids else float(not pids)
        source_overlap_total += overlap
        if overlap > 0: checks["evidence"] += 1
        else: mismatches.setdefault(cid, []).append("no evidence source ID overlap")
        gt, pt = terms(gold.get("rationale", "")), terms(plan.get("rationale", ""))
        coverage = len(gt & pt) / len(gt) if gt else float(not pt)
        rationale_coverage_total += coverage
        if coverage >= .5: checks["rationale"] += 1

    n = len(requests)
    rows = ["# Sample Field Audit", "", f"Built {len(plans)} plans in memory and compared them with `{SAMPLE_OUTPUT_PATH.name}`.", "", "| Field check | Result |", "|---|---:|"]
    rows += [
        f"| Exact allocation matches | {checks['alloc']}/{n} |",
        f"| Unallocated matches | {checks['unalloc']}/{n} |",
        f"| Decision-metric key-shape matches | {checks['metric']}/{n} |",
        f"| Creative key-shape matches | {checks['creative']}/{n} |",
        f"| Comparison status matches | {checks['comparison']}/{n} |",
        f"| Evidence source ID overlap (cases) | {checks['evidence']}/{n} |",
        f"| Evidence source ID overlap (mean reference coverage) | {source_overlap_total / n:.0%} |",
        f"| Rationale term coverage (mean) | {rationale_coverage_total / n:.0%} |",
        "",
        "## Mismatches",
        "",
    ]
    if mismatches:
        for cid in sorted(mismatches): rows.append(f"- `{cid}`: {'; '.join(dict.fromkeys(mismatches[cid]))}")
    else: rows.append("- None.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(f"SAMPLE FIELD AUDIT: allocations {checks['alloc']}/{n}; report {OUT}")
    return 0 if n == 37 and checks["alloc"] == 37 and checks["unalloc"] == 37 and len(plans) == n and not any("validator:" in ";".join(v) for v in mismatches.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
