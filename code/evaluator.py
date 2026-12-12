from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from config import OUTPUT_COLUMNS, REQUESTS_PATH
from data_layer import group_by, query_table, read_csv


def parse_json_array(value: str) -> list[Any] | None:
    try:
        parsed = json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return None
    return parsed if isinstance(parsed, list) else None


def validate_plan(plan: dict[str, Any], request: dict[str, str]) -> list[str]:
    problems: list[str] = []
    if list(plan) != OUTPUT_COLUMNS:
        problems.append("column_order")
    if plan["case_id"] != request["case_id"]:
        problems.append("case_id")

    arrays = {
        name: parse_json_array(plan[name])
        for name in (
            "allocations_json",
            "decision_metrics_json",
            "creative_recommendations_json",
            "comparisons_json",
            "evidence_refs_json",
        )
    }
    for name, parsed in arrays.items():
        if parsed is None:
            problems.append(name)

    if any(problems):
        return problems

    allocations = arrays["allocations_json"]
    decision_metrics = arrays["decision_metrics_json"]
    evidence = arrays["evidence_refs_json"]

    budget = float(request["budget_usd"])
    allocated = 0.0
    for item in allocations:
        if not isinstance(item, dict) or "ad_variant_id" not in item or "scope" not in item:
            problems.append("allocation_shape")
            continue
        scope = item["scope"]
        if not isinstance(scope, dict) or "scope_id" not in scope:
            problems.append("allocation_scope")
            continue
        try:
            amount = float(item.get("allocation_usd"))
        except (TypeError, ValueError):
            problems.append("allocation_amount")
            continue
        if amount <= 0:
            problems.append("nonpositive_allocation")
        allocated += amount

    unallocated = float(plan["unallocated_budget_usd"])
    if abs(allocated + unallocated - budget) > 0.02:
        problems.append("budget_reconciliation")

    if not evidence:
        problems.append("missing_evidence")
    if not str(plan["rationale"]).strip():
        problems.append("missing_rationale")

    funded = {
        (item.get("ad_variant_id"), item.get("scope", {}).get("scope_id"))
        for item in allocations
        if isinstance(item, dict)
    }
    for metric in decision_metrics:
        if not isinstance(metric, dict):
            continue
        key = (metric.get("ad_variant_id"), metric.get("scope", {}).get("scope_id"))
        if key in funded and metric.get("secondary", {}).get("meets_limit") is False:
            problems.append("funded_limit_fail")
    return sorted(set(problems))


def evaluate(output_path: Path, sample: bool = False) -> dict[str, Any]:
    requests = read_csv(REQUESTS_PATH.parent / ("sample_marketing_requests.csv" if sample else "marketing_requests.csv"))
    outputs = read_csv(output_path)
    by_case = {row["case_id"]: row for row in outputs}

    scopes_by_case = group_by(query_table("case_scopes"), "case_id")
    ad_limits_by_ad = group_by(query_table("ad_limits"), "ad_id")

    verdicts: list[dict[str, Any]] = []
    budget_errors = 0
    limit_errors = 0
    schema_errors = 0
    eligibility_errors = 0
    cap_errors = 0

    for request in requests:
        case_id = request["case_id"]
        row = by_case.get(case_id)
        if row is None:
            verdicts.append({"case_id": case_id, "verdict": "fail", "reason": "missing output row", "steps": []})
            schema_errors += 1
            continue

        notes = []
        if list(row) != OUTPUT_COLUMNS:
            notes.append("header")

        arrays = {
            name: parse_json_array(row[name])
            for name in (
                "allocations_json",
                "decision_metrics_json",
                "creative_recommendations_json",
                "comparisons_json",
                "evidence_refs_json",
            )
        }
        for name, parsed in arrays.items():
            if parsed is None:
                notes.append(name)

        allocations = arrays["allocations_json"] or []
        decision_metrics = arrays["decision_metrics_json"] or []
        allocated = 0.0
        eligible_scope_ids = {
            scope["scope_id"]
            for scope in scopes_by_case.get(case_id, [])
            if scope.get("eligible") == 1
        }
        scope_caps = {
            scope["scope_id"]: float(scope["max_spend_usd"])
            for scope in scopes_by_case.get(case_id, [])
            if scope.get("eligible") == 1 and scope.get("max_spend_usd") is not None
        }

        for item in allocations:
            if not isinstance(item, dict):
                notes.append("allocation_shape")
                continue
            scope_id = item.get("scope", {}).get("scope_id")
            ad_id = item.get("ad_variant_id")
            if scope_id not in eligible_scope_ids:
                notes.append("ineligible_scope")
                eligibility_errors += 1
            try:
                amount = float(item.get("allocation_usd"))
            except (TypeError, ValueError):
                notes.append("allocation_amount")
                continue
            allocated += amount

            caps = [scope_caps.get(scope_id, float(request["budget_usd"]))]
            as_of = request["as_of"]
            for limit_row in ad_limits_by_ad.get(ad_id, []):
                if limit_row.get("scope_id") != scope_id:
                    continue
                reported_on = str(limit_row.get("reported_on") or "")
                effective_on = str(limit_row.get("effective_on") or "")
                if reported_on and reported_on > as_of:
                    continue
                if effective_on and effective_on > as_of:
                    continue
                max_spend = float(limit_row.get("max_spend_usd") or 0)
                if max_spend > 0:
                    caps.append(max_spend)
            if amount > min(caps) + 0.02:
                notes.append("cap_exceeded")
                cap_errors += 1

        unallocated = float(row["unallocated_budget_usd"])
        budget = float(request["budget_usd"])
        if abs(allocated + unallocated - budget) > 0.02:
            notes.append("budget_reconciliation")
            budget_errors += 1

        funded = {
            (item.get("ad_variant_id"), item.get("scope", {}).get("scope_id"))
            for item in allocations
            if isinstance(item, dict)
        }
        for metric in decision_metrics:
            if not isinstance(metric, dict):
                continue
            key = (metric.get("ad_variant_id"), metric.get("scope", {}).get("scope_id"))
            if key in funded and metric.get("secondary", {}).get("meets_limit") is False:
                notes.append("funded_limit_fail")
                limit_errors += 1
                break

        notes = sorted(set(notes))
        schema_errors += 1 if notes else 0
        verdicts.append(
            {
                "case_id": case_id,
                "verdict": "pass" if not notes else "review",
                "reason": ", ".join(notes) if notes else "schema, budget, eligibility, cap, and funded-limit checks passed",
                "steps": ["evidence_retrieval", "metric_check", "allocation_check", "limit_check", "final_gate"],
            }
        )

    return {
        "verdicts": verdicts,
        "summary": {
            "cases": len(requests),
            "review_cases": schema_errors,
            "budget_errors": budget_errors,
            "funded_limit_failures": limit_errors,
            "eligibility_errors": eligibility_errors,
            "cap_errors": cap_errors,
        },
    }
