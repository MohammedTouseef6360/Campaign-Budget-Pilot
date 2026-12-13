from __future__ import annotations

import csv
import json
from pathlib import Path

from config import OUTPUT_PATH
from data_layer import load_all_requests, load_case
from performance_selftest import build_campaign_performance


def _number(value: object) -> float:
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def _round(value: float) -> float:
    return round(value, 2)


def main() -> int:
    requests = load_all_requests(False)
    failures: list[str] = []
    checked = 0

    for request in requests:
        case_id = request["case_id"]
        case = load_case(case_id, requests)
        performance = build_campaign_performance(case)
        context = performance["budget_context"]
        budget = _number(request["budget_usd"])
        expected_spend = 0.0

        with OUTPUT_PATH.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                if row.get("case_id") != case_id:
                    continue
                allocations = json.loads(row.get("allocations_json") or "[]")
                expected_spend = sum(
                    _number(item.get("allocation_usd"))
                    for item in allocations
                    if isinstance(item, dict)
                )
                break

        expected = {
            "decision_budget_usd": _round(budget),
            "recommended_rollout_spend_usd": _round(expected_spend),
            "unallocated_budget_usd": _round(budget - expected_spend),
        }
        for key, value in expected.items():
            if _number(context.get(key)) != value:
                failures.append(f"{case_id}: {key}={context.get(key)} expected {value}")

        if expected_spend > budget + 0.01:
            failures.append(f"{case_id}: rollout spend {expected_spend} exceeds budget {budget}")

        historical = _number(context.get("historical_observed_spend_usd"))
        if historical < 0:
            failures.append(f"{case_id}: negative historical spend {historical}")

        checked += 1

    report_path = Path("code/evaluation/budget_context_report.md")
    lines = [
        "# Budget Context Report",
        "",
        f"Cases checked: {checked}",
        f"Failures: {len(failures)}",
        "",
        "Budget context separates new decision budget, submitted rollout spend, unallocated budget, and historical observed spend from source records.",
        "",
    ]
    if failures:
        lines.extend([f"- {failure}" for failure in failures])
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if failures:
        print(f"BUDGET CONTEXT FAILED: {len(failures)} problem(s); report: {report_path}")
        return 1

    print(f"BUDGET CONTEXT PASSED: {checked}/{checked} cases; report: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
