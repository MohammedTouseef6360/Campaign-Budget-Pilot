from __future__ import annotations

import re
from typing import Any


def _has(text: str, patterns: tuple[str, ...]) -> bool:
    return any(re.search(pattern, text, re.IGNORECASE) for pattern in patterns)


def classify_case(request: dict[str, str]) -> dict[str, Any]:
    question = request.get("question", "")
    objective = request.get("objective", "")

    if objective == "net_value":
        return {
            "case_type": "net_value",
            "reason": "Request objective is net value, so rank by value per observed dollar.",
        }

    if objective == "max_confirmed_outcomes":
        return {
            "case_type": "block_outcomes",
            "reason": "Request objective is confirmed outcomes, so rank by settled qualifying count.",
        }

    if _has(question, (r"\bA/B\b", r"finished test", r"completed comparison", r"comparison", r"reference extract", r"delivery_\d+", r"compare\b", r"compare[sd]\b")):
        return {
            "case_type": "ab_test",
            "reason": "Question asks for a completed comparison or A/B interpretation.",
        }

    if _has(question, (r"pending", r"arrives", r"due", r"late report", r"not yet", r"cannot change today", r"latest results")):
        return {
            "case_type": "pending_evidence",
            "reason": "Question asks how later or pending evidence affects today's decision.",
        }

    if _has(question, (r"language", r"eligib", r"out of scope", r"ineligible", r"signed", r"must be displayed", r"storefront", r"clearance", r"names the other market")):
        return {
            "case_type": "eligibility_trap",
            "reason": "Question contains an eligibility, language, or placement constraint.",
        }

    if _has(question, (r"creative edit", r"new creative", r"opening", r"timestamp", r"image detail", r"line of copy", r"follow-up test", r"give the client a brief")):
        return {
            "case_type": "creative_test_only",
            "reason": "Question asks for creative analysis or a future test rather than standard spend only.",
        }

    if float(request.get("budget_usd") or 0) == 0:
        return {
            "case_type": "creative_test_only",
            "reason": "No budget is available, so the useful output is creative/test guidance.",
        }

    return {
        "case_type": "standard_allocation",
        "reason": "Standard budget allocation from settled evidence and client limits.",
    }
