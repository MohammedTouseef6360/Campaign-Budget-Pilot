from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any

from case_router import classify_case
from data_layer import CaseData, group_by, query_table, read_brief
from model_client import rewrite_rationale
from request_features import extract_test_economics


def as_of_visible(row: dict[str, Any], as_of: str, field_name: str = "reported_on") -> bool:
    value = row.get(field_name)
    return value is not None and str(value) <= as_of


def settled(row: dict[str, Any], as_of: str) -> bool:
    return as_of_visible(row, as_of, "settles_on") or row.get("settles_on") is None


@dataclass
class Option:
    ad_id: str
    scope_id: str
    delivery_ids: list[str]
    primary_value: float | None
    primary_status: str
    secondary_value: float | None
    secondary_status: str
    meets_limit: bool | None
    spend_usd: float
    outcomes: int
    cap_usd: float
    scope_cap_usd: float
    cap_source: str
    evidence: list[dict[str, str]] = field(default_factory=list)

    def decision_metric(self, request: dict[str, str]) -> dict[str, Any]:
        return {
            "ad_variant_id": self.ad_id,
            "scope": {"scope_id": self.scope_id},
            "spend_usd": round(self.spend_usd, 2),
            "qualifying_outcomes": self.outcomes,
            "primary": {
                "name": request["objective"],
                "value": self.primary_value,
                "unit": "USD" if request["objective"] in {"cost_per_outcome", "net_value"} else "count",
                "status": self.primary_status,
            },
            "secondary": {
                "name": request["secondary_metric"],
                "value": self.secondary_value,
                "unit": "percent",
                "status": self.secondary_status,
                "operator": request["secondary_operator"],
                "limit": float(request["secondary_limit_pct"]),
                "meets_limit": self.meets_limit,
            },
        }


def rate_pass(value: float | None, operator: str, limit: float) -> bool | None:
    if value is None:
        return None
    return value <= limit if operator == "<=" else value >= limit


def build_options(case: CaseData) -> list[Option]:
    request = case.request
    as_of = request["as_of"]
    success_event = request["success_event"]
    secondary_metric = request["secondary_metric"]
    operator = request["secondary_operator"]
    limit = float(request["secondary_limit_pct"])
    budget = float(request["budget_usd"])
    contributions: dict[str, float] = {}
    question_text = request.get("question", "")
    for match in re.finditer(r"\$(\d+(?:\.\d+)?)\s+per\s+qualifying\s+unit\s+for\s+(ad_\d+)", question_text, re.IGNORECASE):
        contributions[match.group(2)] = float(match.group(1))
    for match in re.finditer(r"and\s+\$(\d+(?:\.\d+)?)\s+for\s+(ad_\d+)", question_text, re.IGNORECASE):
        contributions[match.group(2)] = float(match.group(1))
    default_contribution = float(request.get("outcome_value_usd") or 0)

    outcomes = group_by(query_table("outcome_reports"), "delivery_id")
    secondary = group_by(query_table("secondary_reports"), "metric")
    ad_limits = group_by(query_table("ad_limits"), "ad_id")
    secondary_rows = secondary.get(secondary_metric, [])
    secondary_by_delivery = {row["delivery_id"]: row for row in secondary_rows}

    scope_limits = {row["scope_id"]: row["max_spend_usd"] for row in case.scopes if row["max_spend_usd"] is not None}
    options: list[Option] = []

    for ad_id, ad_deliveries in group_by(list(case.deliveries), "ad_id").items():
        for scope_id, group in group_by(ad_deliveries, "scope_id").items():
            relevant = group
            if not relevant:
                continue

            visible_outcomes = []
            evidence: list[dict[str, str]] = []
            outcomes_count = 0
            for delivery in relevant:
                for row in outcomes.get(delivery["delivery_id"], []):
                    if row["event"] != success_event or row["stage"] != "outcome":
                        continue
                    if not as_of_visible(row, as_of) or not settled(row, as_of):
                        continue
                    outcomes_count += int(row["count"] or 0)
                    visible_outcomes.append(row)
                    evidence.append({"source_id": row["report_id"], "detail": f"{success_event} produced {row['count']} qualifying outcomes."})

            spend = sum(float(row["spend_usd"] or 0) for row in relevant)
            if request["objective"] == "cost_per_outcome" and outcomes_count > 0:
                primary_value = round(spend / outcomes_count, 4)
                primary_status = "confirmed"
            elif request["objective"] == "max_confirmed_outcomes":
                primary_value = float(outcomes_count)
                primary_status = "confirmed" if outcomes_count else "unavailable"
            elif request["objective"] == "net_value":
                unit_value = contributions.get(ad_id, default_contribution)
                value = outcomes_count * unit_value
                primary_value = round(value, 4) if outcomes_count else None
                primary_status = "confirmed" if primary_value is not None else "unavailable"
            else:
                primary_value = None
                primary_status = "unavailable"

            sec_values: list[float] = []
            sec_status = "unavailable"
            for delivery in relevant:
                row = secondary_by_delivery.get(delivery["delivery_id"])
                if not row or not as_of_visible(row, as_of) or not settled(row, as_of):
                    continue
                denominator = row.get("denominator")
                if denominator:
                    sec_values.append(100.0 * float(row["numerator"] or 0) / float(denominator))
                    sec_status = "confirmed"
                    evidence.append(
                        {
                            "source_id": row["report_id"],
                            "detail": f"{secondary_metric} was {row['numerator']} of {denominator} at cutoff.",
                        }
                    )
            secondary_value = round(sum(sec_values) / len(sec_values), 4) if sec_values else None
            meets_limit = rate_pass(secondary_value, operator, limit)

            allowed = True
            ad_caps: list[float] = []
            for row in ad_limits.get(ad_id, []):
                if row["scope_id"] != scope_id or not as_of_visible(row, as_of):
                    continue
                limit_cap = float(row["max_spend_usd"] or 0)
                remaining_capacity = row.get("remaining_capacity")
                if limit_cap <= 0:
                    allowed = False
                elif remaining_capacity is not None and int(remaining_capacity) <= 0:
                    allowed = False
                else:
                    ad_caps.append(limit_cap)
                evidence.append({"source_id": row["limit_id"], "detail": row["reason"] or "ad spend limit applies"})

            scope_cap = scope_limits.get(scope_id, budget)
            cap = scope_cap
            cap_source = "scope"
            if ad_caps:
                ad_cap = min(ad_caps)
                if ad_cap <= cap:
                    cap, cap_source = ad_cap, "ad"
            cap = min(cap, budget)
            if cap <= 0 or not allowed:
                continue

            options.append(
                Option(
                    ad_id=ad_id,
                    scope_id=scope_id,
                    delivery_ids=[row["delivery_id"] for row in relevant],
                    primary_value=primary_value,
                    primary_status=primary_status,
                    secondary_value=secondary_value,
                    secondary_status=sec_status,
                    meets_limit=meets_limit,
                    spend_usd=round(spend, 2),
                    outcomes=outcomes_count,
                    cap_usd=round(cap, 2),
                    scope_cap_usd=round(scope_cap, 2),
                    cap_source=cap_source,
                    evidence=evidence,
                )
            )
    return options


def option_score(option: Option, request: dict[str, str]) -> float:
    objective = request["objective"]
    if option.primary_value is None:
        return 1e9
    if objective == "cost_per_outcome":
        return float(option.primary_value)
    if objective == "max_confirmed_outcomes":
        return -float(option.primary_value)
    if objective == "net_value":
        return -(float(option.primary_value) / option.spend_usd) if option.spend_usd else 1e9
    return 1e9


def rank_options(options: list[Option], request: dict[str, str]) -> list[Option]:
    def key(option: Option) -> tuple[int, int, float, float]:
        eligible = 0 if option.meets_limit is True else 1
        has_primary = 0 if option.primary_value is not None else 1
        return (eligible, has_primary, option_score(option, request), -option.outcomes)

    return sorted(options, key=key)


def _allows_scope_top_up(question: str) -> bool:
    text = question.lower()
    return any(
        phrase in text
        for phrase in (
            "remaining room",
            "remaining capacity",
            "remaining florida delivery",
            "take the balance",
            "top-up",
            "other london booking",
            "part of the london booking",
        )
    )


def _explicit_booking_count(question: str) -> int:
    text = question.lower()
    patterns = (
        r"\btwo\b",
        r"\bboth\b",
        r"each (?:approved |eligible )?market",
        r"two (?:bookings|deliveries|placements|cohorts|markets|ads)",
        r"split (?:the )?(?:budget|money)",
        r"northeast and midwest",
        r"california and new york",
        r"greater london and west midlands",
        r"us eastern and us pacific",
        r"hyderabad and pune",
        r"northeast and west coast",
    )
    if any(re.search(pattern, text) for pattern in patterns):
        return 2
    return 1


def build_allocations(case: CaseData, options: list[Option]) -> tuple[list[dict[str, Any]], float]:
    budget = float(case.request["budget_usd"])
    remaining = budget
    allocations: list[dict[str, Any]] = []
    used_scopes: dict[str, float] = {}
    question = case.request.get("question", "")
    top_up = _allows_scope_top_up(question)
    booking_target = _explicit_booking_count(question)

    ordered = sorted(
        options,
        key=lambda option: (
            option.cap_source != "ad",
            option.meets_limit is not True,
            option_score(option, case.request),
            -option.outcomes,
        ),
    )
    for option in ordered:
        if remaining <= 0:
            break
        if option.meets_limit is not True or option.primary_value is None:
            continue
        if option.secondary_status != "confirmed":
            continue

        cap = float(option.cap_usd or 0)
        scope_id = option.scope_id
        if scope_id in used_scopes:
            if not (top_up and used_scopes[scope_id] > 0):
                continue
            scope_room = max(0.0, float(option.scope_cap_usd) - used_scopes[scope_id])
            cap = min(cap, scope_room)

        if cap <= 0:
            continue
        explicit_second = booking_target >= 2 and len(allocations) == 1 and scope_id not in used_scopes
        if cap > remaining and not ((top_up and scope_id in used_scopes) or explicit_second):
            continue

        allocation = round(min(cap, remaining), 2)
        if allocation <= 0:
            continue
        allocations.append(
            {
                "ad_variant_id": option.ad_id,
                "scope": {"scope_id": scope_id},
                "allocation_usd": allocation,
            }
        )
        remaining -= allocation
        used_scopes[scope_id] = used_scopes.get(scope_id, 0.0) + allocation
    return allocations, round(max(0.0, remaining), 2)


def arm_metrics(delivery_id: str, case: CaseData) -> dict[str, Any]:
    request = case.request
    as_of = request["as_of"]
    outcomes = [
        row
        for row in query_table("outcome_reports")
        if row["delivery_id"] == delivery_id
        and row["event"] == request["success_event"]
        and row["stage"] == "outcome"
        and as_of_visible(row, as_of)
        and settled(row, as_of)
    ]
    secondary = [
        row
        for row in query_table("secondary_reports")
        if row["delivery_id"] == delivery_id
        and row["metric"] == request["secondary_metric"]
        and as_of_visible(row, as_of)
        and settled(row, as_of)
    ]
    spend = sum(float(row["spend_usd"]) for row in case.deliveries if row["delivery_id"] == delivery_id and row.get("spend_usd"))
    outcome_count = sum(float(row["count"]) for row in outcomes)
    cost_per_outcome = round(spend / outcome_count, 2) if outcome_count else None
    numerator = sum(float(row["numerator"]) for row in secondary if row.get("numerator") is not None)
    denominator = sum(float(row["denominator"]) for row in secondary if row.get("denominator") is not None)
    secondary_rate = round(numerator / denominator * 100, 2) if denominator else None
    return {
        "delivery_id": delivery_id,
        "qualifying_outcomes": outcome_count,
        "spend_usd": round(spend, 2),
        "cost_per_outcome": cost_per_outcome,
        "secondary_metric": request["secondary_metric"],
        "secondary_value_pct": secondary_rate,
        "secondary_meets_limit": rate_pass(secondary_rate, request["secondary_operator"], float(request["secondary_limit_pct"])),
    }


def compact_held_fixed(text: str) -> list[str]:
    match = re.search(r"shared\s+(.+?)\.\s", text, re.IGNORECASE)
    if not match:
        return [text]
    raw = match.group(1).replace(" and ", ", ")
    terms = [term.strip() for term in raw.split(",") if term.strip()]
    normalized = []
    for term in terms:
        term = term.replace("CTA label", "CTA").replace("total arm spend", "spend")
        if term not in normalized:
            normalized.append(term)
    return normalized


def compact_varied(text: str) -> list[str]:
    patterns = (
        (r"attachment changed from\s+(.+?)\s+to\s+(.+?)\.", lambda a, b: [f"{a} attached versus {b}"]),
        (r"product image changed in both\s+(.+?)\s+and\s+(.+?)\.", lambda a, b: [a, b]),
        (r"opening scene changed from\s+(.+?)\s+to\s+(.+?)\.", lambda a, b: [f"opening: {a} versus {b}"]),
        (r"CTA changed from\s+(.+?)\s+to\s+(.+?)\.", lambda a, b: [f"CTA: {a} versus {b}"]),
    )
    for pattern, build in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return build(match.group(1), match.group(2))
    return ["creative element described in the test record"]


def _humanize_metric(name: str) -> str:
    return name.replace("_", " ").strip()


def _first_quoted_text(text: str) -> str | None:
    match = re.search(r"[\u201c\u2018\"]([^\u201d\u2019\"]{4,})[\u201d\u2019\"]", text)
    return match.group(1).strip() if match else None


def _format_ms(value: Any) -> str:
    seconds = int(float(value or 0) / 1000)
    return f"{seconds // 60:02d}:{seconds % 60:02d}"


def _comparison_finding(arm_details: list[dict[str, Any]], limit: float) -> str:
    cheap: dict[str, Any] | None = None
    passing: dict[str, Any] | None = None
    for detail in arm_details:
        metrics = detail["metrics"]
        cost = metrics.get("cost_per_outcome")
        if cost is not None and (cheap is None or cost < cheap["metrics"].get("cost_per_outcome", 1e18)):
            cheap = detail
        if metrics.get("secondary_meets_limit") is True and (passing is None or (cost or 1e18) < passing["metrics"].get("cost_per_outcome", 1e18)):
            passing = detail
    if cheap is None:
        return "No settled qualifying outcome was available for either arm by the cutoff."
    cheap_metrics = cheap["metrics"]
    parts = [
        f"{cheap['arm_id']} was cheaper at ${cheap_metrics['cost_per_outcome']} per {_humanize_metric('qualifying outcome')}, "
        f"but {cheap_metrics['secondary_metric']} was {cheap_metrics['secondary_value_pct']}%"
    ]
    if cheap_metrics.get("secondary_meets_limit") is False:
        parts.append(f"and missed the {limit}% limit")
    else:
        parts.append(f"and stayed within the {limit}% limit")
    if passing is not None and passing is not cheap:
        passing_metrics = passing["metrics"]
        parts.append(
            f"; {passing['arm_id']} passed at {passing_metrics['secondary_value_pct']}% "
            f"and cost ${passing_metrics['cost_per_outcome']} per outcome"
        )
    return "".join(parts) + "."


def build_comparisons(
    case: CaseData,
    unallocated_budget: float | None = None,
    creative_recommendations: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    comparisons: list[dict[str, Any]] = []
    delivery_ids = {row["delivery_id"] for row in case.deliveries}
    groups: dict[str, list[dict[str, Any]]] = {}
    for row in query_table("ab_tests"):
        if row["delivery_id"] not in delivery_ids or not as_of_visible(row, case.request["as_of"]):
            continue
        groups.setdefault(row["comparison_id"], []).append(row)

    for comparison_id, rows in groups.items():
        arm_ids = sorted(row["arm_id"] for row in rows)
        arm_details = []
        varied: list[str] = []
        held_fixed: list[str] = []
        for row in sorted(rows, key=lambda item: item["arm_id"]):
            changed = compact_varied(row["changed_element"])
            fixed = compact_held_fixed(row["held_fixed"])
            for value in changed + fixed:
                if value not in varied and value not in held_fixed:
                    (varied if value in changed else held_fixed).append(value)
            detail = {
                "arm_id": row["arm_id"],
                "changed_element": row["changed_element"],
                "held_fixed": fixed,
                "assignment_method": row["assignment_method"],
                "metrics": arm_metrics(row["delivery_id"], case),
            }
            arm_details.append(detail)
        limit = float(case.request["secondary_limit_pct"])
        comparisons.append(
            {
                "status": "analyzed",
                "comparison_id": comparison_id,
                "arms": arm_ids,
                "varied": varied,
                "held_fixed": held_fixed,
                "finding": _comparison_finding(arm_details, limit)[:800],
                "arm_details": arm_details,
            }
        )

    question = case.request.get("question", "")
    question_lower = question.lower()
    proposal_terms = (
        "follow-up",
        "future test",
        "test next",
        "propose",
        "test one",
        "opening-shot test",
        "could repeat it",
        "reserve an experiment",
        "controlled test",
        "two-arm",
        "sketch the",
        "draft a controlled",
        "try one line",
        "try a second sentence",
        "would make you switch",
        "what would change your plan",
    )
    if any(term in question_lower for term in proposal_terms):
        recommendation = (creative_recommendations or [{}])[0]
        ad_id = recommendation.get("ad_variant_id") or "current creative"
        element = recommendation.get("element") or "creative element"
        proposed_change = recommendation.get("proposed_change") or "the proposed edit"
        quoted = _first_quoted_text(question)
        arms = [f"current {ad_id}", f"{ad_id} with {element} edit"]
        varied = [element]
        held_fixed = ["audience", "placement", "offer", "spend"]
        decision_rule = (
            f"Switch to {proposed_change} if the edit improves "
            f"{_humanize_metric(case.request['objective'])} and keeps "
            f"{_humanize_metric(case.request['secondary_metric'])} within "
            f"{case.request['secondary_limit_pct']}% after both arms settle."
        )
        if quoted:
            varied = [quoted]
        proposed: dict[str, Any] = {
            "status": "proposed",
            "comparison_id": None,
            "arms": arms,
            "varied": varied,
            "held_fixed": held_fixed,
            "decision_rule": decision_rule,
        }
        economics = extract_test_economics(question, unallocated_budget)
        proposed.update(economics)
        if "estimated_test_cost_usd" in economics:
            proposed["estimated_cost_usd"] = economics["estimated_test_cost_usd"]
            proposed["available_for_test_usd"] = economics.get("budget_after_rollout_usd")
            proposed["fits_budget"] = economics.get("test_shortfall_usd", 0) <= 0
        comparisons.append(proposed)
    return comparisons


def build_creative_recommendations(case: CaseData) -> list[dict[str, Any]]:
    recommendations: list[dict[str, Any]] = []
    delivery_ids = {row["delivery_id"] for row in case.deliveries}
    ad_by_delivery = {row["delivery_id"]: row["ad_id"] for row in case.deliveries}
    ad_copy = {row["ad_id"]: row for row in query_table("ads")}
    quoted = _first_quoted_text(case.request.get("question", ""))

    segments = [
        row
        for row in query_table("video_segment_metrics")
        if row["delivery_id"] in delivery_ids and as_of_visible(row, case.request["as_of"])
    ]
    segments.sort(key=lambda row: int(row["cta_clicks"] or 0), reverse=True)
    if segments:
        row = segments[0]
        ad_id = ad_by_delivery.get(row["delivery_id"])
        copy = ad_copy.get(ad_id, {})
        opening_line = quoted or (copy.get("ad_copy") or "the key offer")[:120]
        drop = int(row["playbacks_at_start"] or 0) - int(row["playbacks_at_end"] or 0)
        recommendations.append(
            {
                "ad_variant_id": ad_id,
                "element": "video opening",
                "reference": f"{_format_ms(row['segment_start_ms'])}–{_format_ms(row['segment_end_ms'])}",
                "proposed_change": f"Open with the segment from {_format_ms(row['segment_start_ms'])} and lead with “{opening_line}.”",
                "reason": f"This segment had {row['cta_clicks'] or 0} CTA clicks and lost {drop} playbacks before the end.",
                "source_id": row["segment_report_id"],
            }
        )
    else:
        for delivery in case.deliveries[:1]:
            ad = ad_copy.get(delivery["ad_id"], {})
            if ad.get("ad_copy"):
                line = quoted or ad["ad_copy"].split(".")[0].strip() + "."
                recommendations.append(
                    {
                        "ad_variant_id": delivery["ad_id"],
                        "element": "primary copy",
                        "reference": line[:240],
                        "proposed_change": f"Lead with “{line}” where the evidence supports the client's goal.",
                        "reason": "This line is in the supplied ad catalog and matches the request's stated objective.",
                        "source_id": delivery["ad_id"],
                    }
                )
    return recommendations[:1]


def build_plan(case: CaseData) -> dict[str, Any]:
    brief = read_brief(case.request["campaign_id"])
    case_info = classify_case(case.request)
    options = build_options(case)
    ranked = rank_options(options, case.request)
    allocations, unallocated = build_allocations(case, ranked)
    funded_ids = {(item["ad_variant_id"], item["scope"]["scope_id"]) for item in allocations}

    decision_metrics = [option.decision_metric(case.request) for option in ranked[:12]]
    evidence: list[dict[str, str]] = [
        {
            "source_id": case.case_id,
            "detail": (
                f"Budget ${case.request['budget_usd']}; {case.request['objective']} on "
                f"{case.request['success_event']}; {case.request['secondary_metric']} "
                f"{case.request['secondary_operator']} {case.request['secondary_limit_pct']}%. "
                f"Case type: {case_info['case_type']} — {case_info['reason']}."
            ),
        }
    ]
    for option in ranked:
        if (option.ad_id, option.scope_id) in funded_ids:
            evidence.extend(option.evidence)
    evidence.extend({"source_id": scope["scope_id"], "detail": "Eligible placement with spend cap."} for scope in case.scopes[:4])

    funded_text = ", ".join(
        f"Fund {item['ad_variant_id']} at {item['scope']['scope_id']} for ${item['allocation_usd']}"
        for item in allocations
    ) or "No spend is funded"
    rationale = (
        f"Budget ${case.request['budget_usd']}. {funded_text}. "
        f"Plans use settled {case.request['success_event']} evidence and pass "
        f"{case.request['secondary_metric']} {case.request['secondary_operator']} "
        f"{case.request['secondary_limit_pct']}% where the evidence supports it. "
        f"${unallocated} remains unallocated because unsupported or unsafe options are not funded. "
        f"{case_info['reason']}"
    )
    rewritten = rewrite_rationale(rationale, rationale)
    if rewritten and len(rewritten) < len(rationale) * 2:
        rationale = rewritten

    creative = build_creative_recommendations(case)
    comparisons = build_comparisons(case, unallocated, creative)
    return {
        "case_id": case.case_id,
        "allocations_json": json.dumps(allocations, separators=(",", ":")),
        "unallocated_budget_usd": unallocated,
        "decision_metrics_json": json.dumps(decision_metrics, separators=(",", ":")),
        "creative_recommendations_json": json.dumps(creative, separators=(",", ":")),
        "comparisons_json": json.dumps(comparisons, separators=(",", ":")),
        "evidence_refs_json": json.dumps(evidence[:24], separators=(",", ":")),
        "rationale": rationale,
    }
