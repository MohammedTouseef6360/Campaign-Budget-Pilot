from __future__ import annotations

import csv
import json
import re
from typing import Any

from case_router import classify_case
from config import OUTPUT_PATH
from data_layer import CaseData, group_by, query_table
from decision_engine import (
    as_of_visible,
    build_comparisons,
    build_creative_recommendations,
    rate_pass,
    settled,
)

NOT_AVAILABLE = "Unavailable"


def _number(value: Any) -> float:
    try:
        return float(value or 0)
    except (TypeError, ValueError):
        return 0.0


def _round(value: float) -> float:
    return round(value, 2)


def _metric_unit(objective: str) -> str:
    return "USD" if objective in {"cost_per_outcome", "net_value"} else "count"


def _status_for_deliveries(deliveries: list[dict[str, Any]], as_of: str) -> str:
    if not deliveries:
        return "No confirmed data yet"
    return f"Confirmed (as of {as_of})"


def _submitted_rollout_spend(case_id: str) -> float:
    try:
        with OUTPUT_PATH.open("r", encoding="utf-8", newline="") as handle:
            for row in csv.DictReader(handle):
                if row.get("case_id") != case_id:
                    continue
                allocations = json.loads(row.get("allocations_json") or "[]")
                return sum(
                    _number(item.get("allocation_usd"))
                    for item in allocations
                    if isinstance(item, dict)
                )
    except (OSError, ValueError, TypeError):
        return 0.0
    return 0.0


def build_campaign_performance(case: CaseData) -> dict[str, Any]:
    """Build cutoff-safe campaign performance from supplied source records."""
    request = case.request
    as_of = request["as_of"]
    success_event = request["success_event"]
    secondary_metric = request["secondary_metric"]
    operator = request["secondary_operator"]
    limit = float(request["secondary_limit_pct"])
    objective = request["objective"]
    question = request.get("question", "")
    contributions: dict[str, float] = {}
    for match in re.finditer(r"\$(\d+(?:\.\d+)?)\s+per\s+qualifying\s+unit\s+for\s+(ad_\d+)", question, re.IGNORECASE):
        contributions[match.group(2)] = float(match.group(1))
    for match in re.finditer(r"and\s+\$(\d+(?:\.\d+)?)\s+for\s+(ad_\d+)", question, re.IGNORECASE):
        contributions[match.group(2)] = float(match.group(1))
    default_contribution = _number(request.get("outcome_value_usd"))

    eligible_scopes = {row["scope_id"] for row in case.scopes if int(row.get("eligible") or 0) == 1}
    visible_deliveries = [
        row
        for row in case.deliveries
        if row["scope_id"] in eligible_scopes and str(row["delivery_date"]) <= as_of
    ]
    visible_ids = {row["delivery_id"] for row in visible_deliveries}

    outcomes_by_delivery = group_by(query_table("outcome_reports"), "delivery_id")
    secondary_by_delivery = group_by(query_table("secondary_reports"), "delivery_id")

    ad_names = {row["ad_id"]: row.get("brand") or row["ad_id"] for row in query_table("ads")}
    scope_cap_by_id = {
        row["scope_id"]: row.get("max_spend_usd")
        for row in case.scopes
        if int(row.get("eligible") or 0) == 1 and row.get("max_spend_usd") is not None
    }
    by_ad_scope: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for delivery in visible_deliveries:
        key = (delivery["ad_id"], delivery["scope_id"])
        by_ad_scope.setdefault(key, []).append(delivery)

    rows: list[dict[str, Any]] = []
    total_impressions = 0.0
    total_clicks = 0.0
    total_spend = 0.0
    total_outcomes = 0.0
    total_net_value = 0.0
    total_secondary_numerator = 0.0
    total_secondary_denominator = 0.0

    for (ad_id, scope_id), deliveries in sorted(by_ad_scope.items()):
        delivery_ids = {row["delivery_id"] for row in deliveries}
        impressions = sum(_number(row["impressions"]) for row in deliveries)
        clicks = sum(_number(row["clicks"]) for row in deliveries)
        spend = sum(_number(row["spend_usd"]) for row in deliveries)

        outcome_rows = [
            row
            for delivery_id in delivery_ids
            for row in outcomes_by_delivery.get(delivery_id, [])
            if row["event"] == success_event
            and row["stage"] == "outcome"
            and as_of_visible(row, as_of)
            and settled(row, as_of)
        ]
        outcome_count = sum(_number(row["count"]) for row in outcome_rows)
        outcome_status = "confirmed" if outcome_rows else "unavailable"

        secondary_rows = [
            row
            for delivery_id in delivery_ids
            for row in secondary_by_delivery.get(delivery_id, [])
            if row["metric"] == secondary_metric and as_of_visible(row, as_of) and settled(row, as_of)
        ]
        numerator = sum(_number(row["numerator"]) for row in secondary_rows if row.get("numerator") is not None)
        denominator = sum(_number(row["denominator"]) for row in secondary_rows if row.get("denominator") is not None)
        total_secondary_numerator += numerator
        total_secondary_denominator += denominator
        secondary_value = _round(100 * numerator / denominator) if denominator else None

        ctr = _round(100 * clicks / impressions) if impressions else None
        if objective == "cost_per_outcome":
            primary_value = _round(spend / outcome_count) if outcome_count else None
        elif objective == "max_confirmed_outcomes":
            primary_value = _round(outcome_count) if outcome_rows else None
        elif objective == "net_value":
            unit_value = contributions.get(ad_id, default_contribution)
            primary_value = _round(outcome_count * unit_value) if outcome_rows and unit_value else None
        else:
            primary_value = None

        if objective == "net_value" and primary_value is not None:
            total_net_value += primary_value

        passes = rate_pass(secondary_value, operator, limit)
        secondary_status = "Pass" if passes is True else "Fail" if passes is False else NOT_AVAILABLE
        rows.append(
            {
                "ad_variant_id": ad_id,
                "ad_name": ad_names.get(ad_id, ad_id),
                "scope": {"scope_id": scope_id},
                "impressions": int(impressions),
                "clicks": int(clicks),
                "ctr_pct": ctr,
                "spend_usd": _round(spend),
                "qualifying_outcomes": int(outcome_count),
                "primary": {
                    "name": objective,
                    "value": primary_value,
                    "unit": _metric_unit(objective),
                    "status": (
                        "confirmed" if primary_value is not None else "unavailable"
                    ) if objective == "net_value" else outcome_status,
                },
                "secondary": {
                    "name": secondary_metric,
                    "value": secondary_value,
                    "operator": operator,
                    "limit": limit,
                    "status": secondary_status,
                    "source_ids": sorted({row["report_id"] for row in secondary_rows}),
                },
                "success_event": success_event,
                "scope_cap_usd": _round(_number(scope_cap_by_id.get(scope_id))),
                "evidence": {
                    "delivery_ids": sorted(delivery_ids),
                    "outcome_report_ids": sorted({row["report_id"] for row in outcome_rows}),
                    "secondary_report_ids": sorted({row["report_id"] for row in secondary_rows}),
                },
                "data_status": _status_for_deliveries(deliveries, as_of),
            }
        )
        total_impressions += impressions
        total_clicks += clicks
        total_spend += spend
        total_outcomes += outcome_count

    if objective == "cost_per_outcome":
        overall_primary = _round(total_spend / total_outcomes) if total_outcomes else None
    elif objective == "max_confirmed_outcomes":
        overall_primary = _round(total_outcomes) if total_outcomes else None
    elif objective == "net_value":
        overall_primary = _round(total_net_value) if total_net_value else None
    else:
        overall_primary = None

    overall_secondary = (
        _round(100 * total_secondary_numerator / total_secondary_denominator)
        if total_secondary_denominator
        else None
    )
    overall_pass = rate_pass(overall_secondary, operator, limit)

    router = classify_case(request)
    creative = build_creative_recommendations(case)
    proposed = next(
        (item for item in build_comparisons(case, None, creative) if item.get("status") == "proposed"),
        None,
    )
    decision_rule = (
        f"Fund only if {objective.replace('_', ' ')} improves and "
        f"{secondary_metric.replace('_', ' ')} stays {operator} {limit}% after both delivery and reporting settle."
    )
    decision_budget = _number(request.get("budget_usd"))
    rollout_spend = _submitted_rollout_spend(case.case_id)
    if proposed is None:
        proposed = {
            "recommended_test": (
                creative[0].get("proposed_change")
                if creative
                else f"Run a small controlled test of the strongest eligible creative for {success_event.replace('_', ' ')}."
            ),
            "decision_rule": decision_rule,
        }

    if not visible_deliveries:
        summary = {
            "impressions": None,
            "clicks": None,
            "ctr_pct": None,
            "spend_usd": None,
            "qualifying_outcomes": None,
            "primary": {"name": objective, "value": None, "unit": _metric_unit(objective), "status": "unavailable"},
            "secondary": {
                "name": secondary_metric,
                "value": None,
                "operator": operator,
                "limit": limit,
                "status": NOT_AVAILABLE,
            },
        }
    else:
        summary = {
            "impressions": int(total_impressions),
            "clicks": int(total_clicks),
            "ctr_pct": _round(100 * total_clicks / total_impressions) if total_impressions else None,
            "spend_usd": _round(total_spend),
            "qualifying_outcomes": int(total_outcomes),
            "primary": {
                "name": objective,
                "value": overall_primary,
                "unit": _metric_unit(objective),
                "status": "confirmed" if total_outcomes else "unavailable",
            },
            "secondary": {
                "name": secondary_metric,
                "value": overall_secondary,
                "operator": operator,
                "limit": limit,
                "status": "Pass" if overall_pass is True else "Fail" if overall_pass is False else NOT_AVAILABLE,
            },
        }

    return {
        "case_id": case.case_id,
        "as_of": as_of,
        "objective": objective,
        "success_event": success_event,
        "router": router["case_type"],
        "data_status": _status_for_deliveries(visible_deliveries, as_of),
        "budget_context": {
            "decision_budget_usd": _round(decision_budget),
            "recommended_rollout_spend_usd": _round(rollout_spend),
            "unallocated_budget_usd": _round(decision_budget - rollout_spend),
            "historical_observed_spend_usd": _round(total_spend),
            "meaning": "Decision budget is new money for this request. Historical observed spend is past delivery evidence, not money spent from this budget.",
        },
        "summary": summary,
        "rows": rows,
        "next_test": proposed,
    }
