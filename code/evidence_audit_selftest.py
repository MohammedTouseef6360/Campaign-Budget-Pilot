from __future__ import annotations

import sys
from dataclasses import replace
from typing import Any

from data_layer import load_all_requests, load_case
from evidence_audit import build_evidence_audit


def _check(condition: bool, label: str, failures: list[str]) -> None:
    if not condition:
        failures.append(label)


def run_evidence_audit_selftest() -> tuple[int, list[str]]:
    failures: list[str] = []
    checks = 0
    requests = load_all_requests()
    case = load_case("case_36", requests)
    audit = build_evidence_audit(case)

    checks += 1
    _check(audit["case_id"] == "case_36", "case id", failures)
    checks += 1
    _check(audit["summary"]["evidence_items"] > 0, "evidence rows", failures)
    checks += 1
    _check(all(row.get("source_id") for row in audit["rows"]), "source IDs", failures)
    checks += 1
    _check(all(row.get("cutoff_status") in {"Included", "Excluded"} for row in audit["rows"]), "cutoff status", failures)
    checks += 1
    _check(any(row["source_type"] == "Brief" for row in audit["rows"]), "brief evidence", failures)
    checks += 1
    _check(any(row["source_type"] == "Outcome" for row in audit["rows"]), "outcome evidence", failures)
    checks += 1
    _check(any(row["source_type"] == "Scope/Limit" for row in audit["rows"]), "scope or limit evidence", failures)
    checks += 1
    _check(all(isinstance(row.get("record"), dict) for row in audit["rows"]), "raw record fields", failures)
    checks += 1
    _check(all("as_of_rule" in row for row in audit["rows"]), "as_of rule detail", failures)
    checks += 1
    _check(audit["decision_status"] in {"Funded", "Partially Funded", "Unallocated (No confirmed safe evidence)"}, "decision status", failures)
    checks += 1
    _check(
        any(
            row["source_type"] in {"Delivery", "Outcome", "Secondary Metric", "Scope/Limit"}
            and (
                "funded" in row["decision_impact"].lower()
                or "capped" in row["decision_impact"].lower()
                or "blocked" in row["decision_impact"].lower()
            )
            for row in audit["rows"]
        ),
        "decision impact",
        failures,
    )

    fresh_request = dict(case.request)
    fresh_request["as_of"] = "1999-01-01"
    fresh_case = replace(case, request=fresh_request)
    fresh = build_evidence_audit(fresh_case)
    checks += 1
    _check(fresh["safe_evidence_status"] == "No confirmed safe evidence yet", "fresh safe status", failures)
    performance_types = {"Delivery", "Outcome", "Secondary Metric", "A/B Test"}
    checks += 1
    _check(
        all(
            row["cutoff_status"] == "Excluded"
            for row in fresh["rows"]
            if row["source_type"] in performance_types
        ),
        "fresh performance evidence excluded",
        failures,
    )
    checks += 1
    _check(fresh["decision_status"] == "Unallocated (No confirmed safe evidence)", "fresh decision status", failures)
    checks += 1
    _check(bool(fresh["next_test"]), "fresh next test", failures)

    return checks, failures


def main() -> int:
    checks, failures = run_evidence_audit_selftest()
    if failures:
        print(f"EVIDENCE AUDIT SELFTEST FAILED: {len(failures)} issue(s) of {checks} check(s)")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"EVIDENCE AUDIT SELFTEST PASSED: {checks} check(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
