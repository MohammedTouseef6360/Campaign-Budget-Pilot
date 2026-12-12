"""Read-only smoke checks for the sample request planning pipeline.

Run from the repository root with ``py code/selftest.py``. This builds plans
in memory and does not write or modify submission artifacts.
"""
from __future__ import annotations

import json
import sys

from config import OUTPUT_COLUMNS, SAMPLE_OUTPUT_PATH
from data_layer import load_all_requests, load_case, read_csv
from decision_engine import build_plan
from evaluator import parse_json_array, validate_plan


JSON_COLUMNS = (
    "allocations_json",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
)


def normalize_allocations(value: str) -> list[tuple[str, str, float]]:
    return sorted(
        (item["ad_variant_id"], item["scope"]["scope_id"], round(float(item["allocation_usd"]), 2))
        for item in json.loads(value)
    )


def run_selftest() -> tuple[int, int, list[str]]:
    """Build, validate, and compare every sample plan with the worked output."""
    requests = load_all_requests(sample=True)
    worked = {row["case_id"]: row for row in read_csv(SAMPLE_OUTPUT_PATH)}
    failures: list[str] = []
    exact_matches = 0
    if not requests:
        return 0, 0, ["sample request list is empty"]

    seen: set[str] = set()
    for request in requests:
        case_id = request["case_id"]
        if case_id in seen:
            failures.append(f"{case_id}: duplicate sample case_id")
            continue
        seen.add(case_id)

        try:
            plan = build_plan(load_case(case_id, requests))
        except Exception as exc:  # Surface a case-specific pipeline failure.
            failures.append(f"{case_id}: plan build failed: {type(exc).__name__}: {exc}")
            continue

        if list(plan) != OUTPUT_COLUMNS:
            failures.append(f"{case_id}: output columns or order do not match contract")
        failures.extend(f"{case_id}: final gate: {issue}" for issue in validate_plan(plan, request))
        for column in JSON_COLUMNS:
            if parse_json_array(plan.get(column)) is None:
                failures.append(f"{case_id}: {column} is not a JSON array")

        try:
            budget = float(request["budget_usd"])
            unallocated = float(plan["unallocated_budget_usd"])
            allocations = json.loads(plan["allocations_json"])
            allocated = sum(float(item["allocation_usd"]) for item in allocations)
            if abs(allocated + unallocated - budget) > 0.02:
                failures.append(f"{case_id}: allocations do not reconcile to request budget")
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            failures.append(f"{case_id}: budget reconciliation could not be checked: {exc}")

        gold = worked.get(case_id)
        if gold is None:
            failures.append(f"{case_id}: missing worked output")
            continue
        if normalize_allocations(plan["allocations_json"]) == normalize_allocations(gold["allocations_json"]) and abs(
            float(plan["unallocated_budget_usd"]) - float(gold["unallocated_budget_usd"])
        ) <= 0.02:
            exact_matches += 1
        else:
            failures.append(f"{case_id}: allocations do not match worked output")

    economics_expectations = {
        "case_636": {"estimated_test_cost_usd": 50.0, "test_room_usd": 10.0},
        "case_637": {"estimated_test_cost_usd": 50.0, "test_shortfall_usd": 20.0},
    }
    for case_id, expected in economics_expectations.items():
        if not any(row["case_id"] == case_id for row in requests):
            continue
        plan = build_plan(load_case(case_id, requests))
        comparisons = json.loads(plan["comparisons_json"])
        proposed = next((item for item in comparisons if item.get("status") == "proposed"), {})
        for field, value in expected.items():
            if abs(float(proposed.get(field, -1)) - value) > 0.02:
                failures.append(f"{case_id}: {field} expected {value}, got {proposed.get(field)}")

    return len(seen), exact_matches, failures


def main() -> int:
    try:
        checked, exact_matches, failures = run_selftest()
    except Exception as exc:
        print(f"SELFTEST ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

    print(f"SELFTEST EXACT ALLOCATION MATCHES: {exact_matches}/{checked}")
    if failures:
        print(f"SELFTEST FAILED: {len(failures)} issue(s) across {checked} sample case(s)")
        for failure in failures[:20]:
            print(f"- {failure}")
        return 1

    print(f"SELFTEST PASSED: {checked} sample case(s) built, validated, and matched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
