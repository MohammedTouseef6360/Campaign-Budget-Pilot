from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from campaign_performance import build_campaign_performance
from case_router import classify_case
from config import BRIEFS_DIR
from data_layer import CaseData, query_table
from decision_engine import as_of_visible, build_plan, rate_pass, settled

EXCLUDED = "Excluded"
INCLUDED = "Included"


def _jsonable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    return str(value)


def _clean_row(row: dict[str, Any]) -> dict[str, Any]:
    return {key: _jsonable(value) for key, value in row.items()}


def _array(value: str) -> list[Any]:
    try:
        parsed = json.loads(value)
        return parsed if isinstance(parsed, list) else []
    except (TypeError, json.JSONDecodeError):
        return []


def _brief_meta(campaign_id: str) -> dict[str, Any]:
    for path in sorted(BRIEFS_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if f"`{campaign_id}`" not in text:
            continue
        title = next((line.lstrip("# ").strip() for line in text.splitlines() if line.startswith("#")), path.stem)
        return {
            "campaign_name": title,
            "source_id": campaign_id,
            "raw": {"campaign_id": campaign_id, "file": str(path.relative_to(path.parent.parent)), "brief_text": text},
        }
    return {
        "campaign_name": campaign_id,
        "source_id": campaign_id,
        "raw": {"campaign_id": campaign_id, "file": None, "brief_text": None},
    }


def _cutoff(
    kind: str,
    row: dict[str, Any],
    as_of: str,
    eligible_scope_ids: set[str],
    scope_by_delivery: dict[str, str],
    success_event: str,
    secondary_metric: str,
) -> tuple[bool, str, bool]:
    if kind == "Brief":
        return True, "Brief is a standing source with no reporting cutoff", True

    if kind == "Scope":
        scope_id = str(row.get("scope_id"))
        if scope_id not in eligible_scope_ids or int(row.get("eligible") or 0) != 1:
            return False, "Scope is not eligible for this client decision", False
        return True, "Scope is eligible for this case", True

    if kind == "Limit":
        reported = str(row.get("reported_on") or "")
        effective = str(row.get("effective_on") or "")
        if reported and reported > as_of:
            return False, f"Limit reported {reported}, after cutoff {as_of}", False
        if effective and effective > as_of:
            return False, f"Limit effective {effective}, after cutoff {as_of}", False
        if float(row.get("max_spend_usd") or 0) <= 0:
            return False, "Limit has no positive spend capacity", False
        remaining = row.get("remaining_capacity")
        if remaining is not None and int(remaining) <= 0:
            return False, "Limit has no remaining capacity", False
        return True, f"Limit visible and effective by {as_of}", True

    scope_id = scope_by_delivery.get(str(row.get("delivery_id")), "")
    if scope_id and scope_id not in eligible_scope_ids:
        return False, "Linked scope is not eligible", False

    if kind == "Delivery":
        delivered = str(row.get("delivery_date") or "")
        if delivered and delivered > as_of:
            return False, f"Delivery date {delivered} is after cutoff {as_of}", False
        return True, f"Delivery date {delivered or 'unspecified'} is at or before cutoff {as_of}", True

    if kind in {"Outcome", "Secondary Metric"}:
        reported = str(row.get("reported_on") or "")
        settles = row.get("settles_on")
        if reported and reported > as_of:
            return False, f"Report date {reported} is after cutoff {as_of}", False
        if settles is not None and str(settles) > as_of:
            return False, f"Report settles {settles}, after cutoff {as_of}", False
        if kind == "Outcome" and row.get("event") != success_event:
            return False, f"Event {row.get('event')} is not the client success event", False
        if kind == "Secondary Metric" and row.get("metric") != secondary_metric:
            return False, f"Metric {row.get('metric')} is not the client safety metric", False
        return True, f"Report visible and settled by {as_of}", True

    if kind == "A/B Test":
        reported = str(row.get("reported_on") or "")
        if reported and reported > as_of:
            return False, f"Test reported {reported}, after cutoff {as_of}", False
        return True, f"Test visible by {as_of}", True

    if kind == "Creative":
        reported = str(row.get("reported_on") or "")
        if reported and reported > as_of:
            return False, f"Creative report date {reported} is after cutoff {as_of}", False
        return True, f"Creative source visible by {as_of}", True

    return False, "Unknown source type", False


def _metric_value(kind: str, row: dict[str, Any], request: dict[str, str]) -> str:
    if kind == "Brief":
        return (
            f"objective={request['objective']}; success_event={request['success_event']}; "
            f"secondary={request['secondary_metric']} {request['secondary_operator']} "
            f"{request['secondary_limit_pct']}%"
        )
    if kind == "Scope":
        return f"max_spend_usd={row.get('max_spend_usd')}; eligible={row.get('eligible')}"
    if kind == "Limit":
        return (
            f"max_spend_usd={row.get('max_spend_usd')}; remaining_capacity={row.get('remaining_capacity')}; "
            f"reason={row.get('reason') or 'not stated'}"
        )
    if kind == "Delivery":
        impressions = float(row.get("impressions") or 0)
        clicks = float(row.get("clicks") or 0)
        ctr = round(100 * clicks / impressions, 2) if impressions else None
        return (
            f"impressions={row.get('impressions')}; clicks={row.get('clicks')}; ctr={ctr}%; "
            f"spend_usd={row.get('spend_usd')}"
        )
    if kind == "Outcome":
        return f"event={row.get('event')}; stage={row.get('stage')}; count={row.get('count')}"
    if kind == "Secondary Metric":
        numerator = float(row.get("numerator") or 0)
        denominator = float(row.get("denominator") or 0)
        rate = round(100 * numerator / denominator, 2) if denominator else None
        return (
            f"metric={row.get('metric')}; numerator={row.get('numerator')}; "
            f"denominator={row.get('denominator')}; value={rate}%"
        )
    if kind == "A/B Test":
        return f"arm={row.get('arm_id')}; comparison={row.get('comparison_id')}; changed={row.get('changed_element')}"
    if kind == "Creative":
        if "segment_report_id" in row:
            return (
                f"segment={row.get('segment_start_ms')}–{row.get('segment_end_ms')} ms; "
                f"cta_clicks={row.get('cta_clicks')}; playbacks_start={row.get('playbacks_at_start')}; "
                f"playbacks_end={row.get('playbacks_at_end')}"
            )
        return f"copy={row.get('ad_copy')}; cta={row.get('cta')}; media_path={row.get('media_path')}"
    return "no metric"


def _support_detail(kind: str, row: dict[str, Any], request: dict[str, str]) -> str:
    if kind == "Brief":
        return f"Client brief for {request['campaign_id']}; defines the goal and safety limit."
    if kind == "Scope":
        return f"Placement scope {row.get('scope_id')} with a spend cap of ${row.get('max_spend_usd')}."
    if kind == "Limit":
        return f"Ad-specific cap {row.get('limit_id')}: {row.get('reason') or 'spend limit'}."
    if kind == "Delivery":
        return f"Delivery {row.get('delivery_id')} records impressions, clicks, and spend for ad {row.get('ad_id')}."
    if kind == "Outcome":
        return (
            f"Outcome report {row.get('report_id')} records {row.get('count')} "
            f"{request['success_event']} outcomes."
        )
    if kind == "Secondary Metric":
        return (
            f"Secondary report {row.get('report_id')} records the {request['secondary_metric']} safety result."
        )
    if kind == "A/B Test":
        return f"A/B arm {row.get('arm_id')} in {row.get('comparison_id')} documents the tested change."
    if kind == "Creative":
        if "segment_report_id" in row:
            return f"Video segment {row.get('segment_report_id')} supports the cited timestamp."
        return f"Ad catalog record {row.get('ad_id')} supplies the copy, CTA, and media path."
    return "Supports the decision."


def _impact(
    kind: str,
    included: bool,
    source_id: str,
    ad_id: str | None,
    scope_id: str | None,
    funded_keys: set[tuple[str, str]],
    used_ids: set[str],
    decision_status: str,
    secondary_failed: bool,
) -> str:
    if not included:
        return "Excluded from today's spend decision"
    if kind == "Brief":
        return "Context only; not a spend amount"
    key = (ad_id or "", scope_id or "")
    funded_scope = bool(scope_id) and any(paired_scope == scope_id for _, paired_scope in funded_keys)
    if decision_status.startswith("Unallocated"):
        return "Reviewed; left unallocated because no safe funded plan was supported"
    if kind == "Limit" and key in funded_keys:
        return f"Capped spend for {ad_id} at {scope_id}"
    if kind == "Secondary Metric" and secondary_failed and key not in funded_keys:
        return "Blocked by safety limit"
    if kind == "Scope" and funded_scope:
        return f"Funded within the {scope_id} scope cap"
    if key in funded_keys and kind in {"Delivery", "Outcome", "Secondary Metric"}:
        return f"Supports the funded {ad_id} at {scope_id} decision"
    if source_id in used_ids and key in funded_keys:
        return f"Used to fund {ad_id} at {scope_id}"
    if kind in {"A/B Test", "Creative"}:
        return "Supporting comparison or creative guidance; not a spend amount"
    if source_id in used_ids or funded_scope:
        return "Reviewed; not funded"
    return "Reviewed; not funded"


def build_evidence_audit(case: CaseData) -> dict[str, Any]:
    request = case.request
    as_of = request["as_of"]
    case_id = case.case_id
    campaign_id = request["campaign_id"]

    all_scopes = [row for row in query_table("case_scopes") if row["case_id"] == case_id]
    eligible_scope_ids = {str(row["scope_id"]) for row in all_scopes if int(row.get("eligible") or 0) == 1}
    scope_by_delivery = {
        str(row["delivery_id"]): str(row["scope_id"])
        for row in query_table("delivery_report")
        if row["scope_id"] in {str(scope["scope_id"]) for scope in all_scopes}
    }
    delivery_ids = set(scope_by_delivery)
    ad_ids = {
        str(row["ad_id"])
        for row in query_table("delivery_report")
        if str(row["delivery_id"]) in delivery_ids
    }

    plan = build_plan(case)
    allocations = _array(plan["allocations_json"])
    funded_keys = {
        (str(item.get("ad_variant_id")), str((item.get("scope") or {}).get("scope_id")))
        for item in allocations
        if isinstance(item, dict)
    }
    used_ids: set[str] = set()
    for item in _array(plan["evidence_refs_json"]):
        if isinstance(item, dict) and item.get("source_id"):
            used_ids.add(str(item["source_id"]))
    for item in _array(plan["comparisons_json"]) + _array(plan["creative_recommendations_json"]):
        if isinstance(item, dict) and item.get("source_id"):
            used_ids.add(str(item["source_id"]))
        if isinstance(item, dict) and item.get("comparison_id"):
            used_ids.add(str(item["comparison_id"]))

    allocated = sum(float(item.get("allocation_usd") or 0) for item in allocations if isinstance(item, dict))
    budget = float(request["budget_usd"])
    if not allocations:
        decision_status = "Unallocated (No confirmed safe evidence)"
    elif allocated + 0.02 >= budget:
        decision_status = "Funded"
    else:
        decision_status = "Partially Funded"

    brief = _brief_meta(campaign_id)
    rows: list[dict[str, Any]] = []

    def add_row(
        kind: str,
        source_id: str,
        row: dict[str, Any],
        ad_id: str | None,
        scope_id: str | None,
    ) -> None:
        included, reason, settled_state = _cutoff(
            kind,
            row,
            as_of,
            eligible_scope_ids,
            scope_by_delivery,
            request["success_event"],
            request["secondary_metric"],
        )
        secondary_failed = False
        if kind == "Secondary Metric" and row.get("metric") == request["secondary_metric"] and included:
            numerator = float(row.get("numerator") or 0)
            denominator = float(row.get("denominator") or 0)
            value = 100 * numerator / denominator if denominator else None
            secondary_failed = rate_pass(
                value,
                request["secondary_operator"],
                float(request["secondary_limit_pct"]),
            ) is False
        rows.append(
            {
                "source_id": source_id,
                "source_type": "Scope/Limit" if kind in {"Scope", "Limit"} else kind,
                "supports": _support_detail(kind, row, request),
                "metric_value": _metric_value(kind, row, request),
                "cutoff_status": INCLUDED if included else EXCLUDED,
                "cutoff_reason": reason,
                "settled": settled_state,
                "decision_impact": _impact(
                    kind,
                    included,
                    source_id,
                    ad_id,
                    scope_id,
                    funded_keys,
                    used_ids,
                    decision_status,
                    secondary_failed,
                ),
                "linked_ad": ad_id,
                "linked_scope": scope_id,
                "record": _clean_row(row),
                "as_of_rule": {
                    "as_of": as_of,
                    "reported_on": _jsonable(row.get("reported_on")),
                    "settles_on": _jsonable(row.get("settles_on")),
                    "effective_on": _jsonable(row.get("effective_on")),
                    "delivery_date": _jsonable(row.get("delivery_date")),
                    "eligible": _jsonable(row.get("eligible")),
                    "included": included,
                    "reason": reason,
                },
            }
        )

    add_row("Brief", brief["source_id"], brief["raw"], None, None)

    for row in all_scopes:
        add_row("Scope", str(row["scope_id"]), _clean_row(row), None, str(row["scope_id"]))

    deliveries = [row for row in query_table("delivery_report") if str(row["delivery_id"]) in delivery_ids]
    delivery_by_id = {str(row["delivery_id"]): row for row in deliveries}
    for row in deliveries:
        add_row("Delivery", str(row["delivery_id"]), row, str(row["ad_id"]), str(row["scope_id"]))

    for row in query_table("outcome_reports"):
        if str(row["delivery_id"]) not in delivery_ids:
            continue
        delivery = delivery_by_id[str(row["delivery_id"])]
        add_row("Outcome", str(row["report_id"]), row, str(delivery["ad_id"]), str(delivery["scope_id"]))

    for row in query_table("secondary_reports"):
        if str(row["delivery_id"]) not in delivery_ids:
            continue
        delivery = delivery_by_id[str(row["delivery_id"])]
        add_row(
            "Secondary Metric",
            str(row["report_id"]),
            row,
            str(delivery["ad_id"]),
            str(delivery["scope_id"]),
        )

    for row in query_table("ab_tests"):
        if str(row["delivery_id"]) not in delivery_ids:
            continue
        delivery = delivery_by_id[str(row["delivery_id"])]
        add_row("A/B Test", str(row["arm_id"]), row, str(delivery["ad_id"]), str(delivery["scope_id"]))

    for row in query_table("ad_limits"):
        if str(row["ad_id"]) not in ad_ids:
            continue
        scope_id = str(row.get("scope_id") or "")
        add_row("Limit", str(row["limit_id"]), row, str(row["ad_id"]), scope_id)

    for row in query_table("ads"):
        if str(row["ad_id"]) not in ad_ids:
            continue
        add_row("Creative", str(row["ad_id"]), row, str(row["ad_id"]), None)

    for row in query_table("video_segment_metrics"):
        if str(row["delivery_id"]) not in delivery_ids:
            continue
        delivery = delivery_by_id[str(row["delivery_id"])]
        add_row(
            "Creative",
            str(row["segment_report_id"]),
            row,
            str(delivery["ad_id"]),
            str(delivery["scope_id"]),
        )

    included_count = sum(1 for item in rows if item["cutoff_status"] == INCLUDED)
    excluded_count = len(rows) - included_count
    performance = build_campaign_performance(case)
    router = classify_case(request)
    safe_evidence = bool(included_count and decision_status != "Unallocated (No confirmed safe evidence)")

    return {
        "case_id": case_id,
        "campaign_id": campaign_id,
        "campaign_name": brief["campaign_name"],
        "client_goal": request["objective"],
        "secondary_safety_limit": f"{request['secondary_metric']} {request['secondary_operator']} {request['secondary_limit_pct']}%",
        "as_of": as_of,
        "decision_status": decision_status,
        "router": router["case_type"],
        "safe_evidence_status": "Confirmed safe evidence" if safe_evidence else "No confirmed safe evidence yet",
        "summary": {
            "evidence_items": len(rows),
            "included": included_count,
            "excluded": excluded_count,
            "funded_placements": len(funded_keys),
            "unallocated_budget_usd": plan["unallocated_budget_usd"],
        },
        "next_test": performance["next_test"],
        "rows": rows,
    }
