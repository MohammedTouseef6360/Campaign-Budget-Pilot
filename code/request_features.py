from __future__ import annotations

import re
from typing import Any


def extract_test_economics(question: str, remaining_budget: float | None = None) -> dict[str, Any]:
    text = question.strip()
    result: dict[str, Any] = {}

    per_arm_patterns = (
        r"\$\s*(\d+(?:\.\d+)?)\s+(?:of media\s+)?for each arm",
        r"\$\s*(\d+(?:\.\d+)?)\s*[- ]?per[- ]arm",
        r"each arm[^$]{0,40}\$\s*(\d+(?:\.\d+)?)",
    )
    per_arm_values: list[float] = []
    for pattern in per_arm_patterns:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            value = float(match.group(1))
            if value not in per_arm_values:
                per_arm_values.append(value)

    fee_patterns = (
        r"(?:one[- ]time|setup)[^$]{0,60}\$\s*(\d+(?:\.\d+)?)",
        r"\$\s*(\d+(?:\.\d+)?)[^.]{0,60}(?:one[- ]time fee|setup fee)",
    )
    fee_values: list[float] = []
    for pattern in fee_patterns:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            value = float(match.group(1))
            if value not in fee_values:
                fee_values.append(value)

    if per_arm_values:
        per_arm = per_arm_values[-1]
        fee = sum(fee_values)
        minimum = round(per_arm * 2 + fee, 2)
        result["per_arm_cost_usd"] = per_arm
        result["estimated_test_cost_usd"] = minimum
        result["cost_basis"] = "two arms plus stated one-time fees"
        if remaining_budget is not None:
            result["budget_after_rollout_usd"] = round(float(remaining_budget), 2)
            result["test_room_usd"] = round(float(remaining_budget) - minimum, 2)
            result["test_shortfall_usd"] = round(max(0.0, minimum - float(remaining_budget)), 2)

    day_matches = re.findall(r"(\d+)\s*(?:calendar\s+)?days?", text, re.IGNORECASE)
    if day_matches:
        result["result_timing_days"] = int(day_matches[-1])
    date_matches = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)
    if date_matches:
        result["result_needed_by"] = date_matches[-1]
    if re.search(r"delivery and reporting", text, re.IGNORECASE):
        result["timing_includes"] = ["delivery", "reporting"]

    return result
