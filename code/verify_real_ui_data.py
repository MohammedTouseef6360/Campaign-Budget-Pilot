from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path
from typing import Any

from campaign_performance import build_campaign_performance
from config import REPO_ROOT
from data_layer import load_all_requests, load_case, query_table
from decision_engine import as_of_visible, settled
from evidence_audit import build_evidence_audit

API = "http://127.0.0.1:8765"
REPORT = Path(__file__).resolve().parent / "evaluation" / "real_data_reconciliation.md"
CASE_IDS = ["case_36", "case_37", "case_12", "case_637", "case_642", "case_643"]


def api_json(path: str) -> dict[str, Any]:
    with urllib.request.urlopen(API + path, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def number(value: Any) -> float:
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def rounded(value: float) -> float:
    return round(value, 2)


def contributions(question: str) -> dict[str, float]:
    found: dict[str, float] = {}
    for match in re.finditer(r"\$(\d+(?:\.\d+)?)\s+per\s+qualifying\s+unit\s+for\s+(ad_\d+)", question, re.IGNORECASE):
        found[match.group(2)] = float(match.group(1))
    for match in re.finditer(r"and\s+\$(\d+(?:\.\d+)?)\s+for\s+(ad_\d+)", question, re.IGNORECASE):
        found[match.group(2)] = float(match.group(1))
    return found


def independent_summary(case: Any) -> dict[str, Any]:
    request = case.request
    as_of = request["as_of"]
    eligible = {str(row["scope_id"]) for row in case.scopes if int(row.get("eligible") or 0) == 1}
    deliveries = [
        row
        for row in case.deliveries
        if str(row["scope_id"]) in eligible and str(row["delivery_date"]) <= as_of
    ]
    if not deliveries:
        return {
            "impressions": None,
            "clicks": None,
            "spend_usd": None,
            "qualifying_outcomes": None,
            "ctr_pct": None,
            "secondary_value": None,
        }

    delivery_ids = {str(row["delivery_id"]) for row in deliveries}
    impressions = sum(number(row["impressions"]) for row in deliveries)
    clicks = sum(number(row["clicks"]) for row in deliveries)
    spend = sum(number(row["spend_usd"]) for row in deliveries)

    outcomes = [
        row
        for row in query_table("outcome_reports")
        if str(row["delivery_id"]) in delivery_ids
        and row["event"] == request["success_event"]
        and row["stage"] == "outcome"
        and as_of_visible(row, as_of)
        and settled(row, as_of)
    ]
    outcome_count = sum(number(row["count"]) for row in outcomes)

    secondary = [
        row
        for row in query_table("secondary_reports")
        if str(row["delivery_id"]) in delivery_ids
        and row["metric"] == request["secondary_metric"]
        and as_of_visible(row, as_of)
        and settled(row, as_of)
    ]
    numerator = sum(number(row["numerator"]) for row in secondary if row.get("numerator") is not None)
    denominator = sum(number(row["denominator"]) for row in secondary if row.get("denominator") is not None)

    objective = request["objective"]
    by_ad_ids = {str(row["ad_id"]): {str(item["delivery_id"]) for item in deliveries if str(item["ad_id"]) == str(row["ad_id"])} for row in deliveries}
    values = contributions(request.get("question", ""))
    default_value = number(request.get("outcome_value_usd"))
    net_value = 0.0
    for ad_id, ids in by_ad_ids.items():
        ad_outcomes = [
            row
            for row in query_table("outcome_reports")
            if str(row["delivery_id"]) in ids
            and row["event"] == request["success_event"]
            and row["stage"] == "outcome"
            and as_of_visible(row, as_of)
            and settled(row, as_of)
        ]
        net_value += sum(number(row["count"]) for row in ad_outcomes) * values.get(ad_id, default_value)

    if objective == "cost_per_outcome":
        primary_value = rounded(spend / outcome_count) if outcome_count else None
    elif objective == "max_confirmed_outcomes":
        primary_value = rounded(outcome_count) if outcome_count else None
    elif objective == "net_value":
        primary_value = rounded(net_value) if net_value else None
    else:
        primary_value = None

    return {
        "impressions": int(impressions),
        "clicks": int(clicks),
        "spend_usd": rounded(spend),
        "qualifying_outcomes": int(outcome_count),
        "ctr_pct": rounded(100 * clicks / impressions) if impressions else None,
        "primary_value": primary_value,
        "secondary_value": rounded(100 * numerator / denominator) if denominator else None,
    }


def source_ids() -> dict[str, set[str]]:
    ids: dict[str, set[str]] = {
        "Scope": {str(row["scope_id"]) for row in query_table("case_scopes")},
        "Limit": {str(row["limit_id"]) for row in query_table("ad_limits")},
        "Delivery": {str(row["delivery_id"]) for row in query_table("delivery_report")},
        "Outcome": {str(row["report_id"]) for row in query_table("outcome_reports")},
        "Secondary Metric": {str(row["report_id"]) for row in query_table("secondary_reports")},
        "A/B Test": {str(row["arm_id"]) for row in query_table("ab_tests")},
        "Creative": {str(row["ad_id"]) for row in query_table("ads")}
        | {str(row["segment_report_id"]) for row in query_table("video_segment_metrics")},
    }
    return ids


def check_results(requests: list[dict[str, str]]) -> tuple[list[tuple[str, bool, str]], dict[str, Any]]:
    checks: list[tuple[str, bool, str]] = []
    ids = source_ids()
    audit_cases = CASE_IDS[:3]
    api_cases = CASE_IDS[:2]

    for case_id in CASE_IDS:
        if not any(row["case_id"] == case_id for row in requests):
            continue
        case = load_case(case_id, requests)
        builder = build_campaign_performance(case)
        raw = independent_summary(case)
        summary = builder["summary"]
        actual = {
            "impressions": summary["impressions"],
            "clicks": summary["clicks"],
            "spend_usd": summary["spend_usd"],
            "qualifying_outcomes": summary["qualifying_outcomes"],
            "ctr_pct": summary["ctr_pct"],
            "primary_value": summary["primary"]["value"],
            "secondary_value": summary["secondary"]["value"],
        }
        ok = actual == raw
        checks.append((f"{case_id} performance summary matches raw SQLite", ok, f"builder={actual}; raw={raw}"))

        body_ids = set()
        for row in builder["rows"]:
            body_ids.update(row["evidence"].get("delivery_ids", []))
            body_ids.update(row["evidence"].get("outcome_report_ids", []))
            body_ids.update(row["evidence"].get("secondary_report_ids", []))
        checks.append(
            (
                f"{case_id} performance evidence IDs exist",
                body_ids <= ids["Delivery"] | ids["Outcome"] | ids["Secondary Metric"],
                f"unknown={sorted(body_ids - (ids['Delivery'] | ids['Outcome'] | ids['Secondary Metric']))}",
            )
        )

        if case_id in audit_cases:
            audit = build_evidence_audit(case)
            real_ids = ids["Scope"] | ids["Limit"] | ids["Delivery"] | ids["Outcome"] | ids["Secondary Metric"] | ids["A/B Test"] | ids["Creative"]
            source_ids_seen = {row["source_id"] for row in audit["rows"]}
            unknown = sorted(source_ids_seen - real_ids - {case.request["campaign_id"]})
            checks.append(
                (
                    f"{case_id} audit source IDs exist",
                    not unknown,
                    f"rows={len(audit['rows'])}; unknown={unknown}",
                )
            )
            cutoff_ok = all(
                (row["cutoff_status"] == "Included") == bool(row["as_of_rule"]["included"])
                for row in audit["rows"]
            )
            checks.append((f"{case_id} audit cutoff status matches source rule", cutoff_ok, ""))

        if case_id in api_cases:
            try:
                api_performance = api_json("/performance/" + case_id)
                api_audit = api_json("/evidence/" + case_id)
                checks.append(
                    (
                        f"{case_id} API performance matches builder",
                        api_performance == builder,
                        "",
                    )
                )
                checks.append(
                    (
                        f"{case_id} API evidence matches builder",
                        api_audit == audit if case_id in audit_cases else bool(api_audit.get("rows")),
                        "",
                    )
                )
            except Exception as error:
                checks.append((f"{case_id} API reachable", False, f"{type(error).__name__}: {error}"))

    return checks, {"source_ids": {key: len(value) for key, value in ids.items()}}


def main() -> int:
    requests = load_all_requests(sample=False)
    checks, metadata = check_results(requests)
    failed = [item for item in checks if not item[1]]
    lines = [
        "# Real Data Reconciliation",
        "",
        "This report recomputes Campaign Performance totals from raw SQLite rows and confirms that every Evidence Audit Trail source ID exists in the supplied data.",
        "",
        f"Source ID counts: `{json.dumps(metadata['source_ids'], sort_keys=True)}`",
        "",
        "| Check | Result | Detail |",
        "|---|---|---|",
    ]
    for name, ok, detail in checks:
        lines.append(f"| {name} | {'PASS' if ok else 'FAIL'} | {str(detail).replace('|', '\\|')[:500]} |")
    lines.extend(
        [
            "",
            f"**Summary: {len(checks) - len(failed)}/{len(checks)} passed.**",
            "",
        ]
    )
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    for name, ok, detail in checks:
        if not ok:
            print("FAIL", name, detail[:300])
    print(f"REAL DATA RECONCILIATION: {len(checks) - len(failed)}/{len(checks)} passed; report: {REPORT}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
