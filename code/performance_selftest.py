from __future__ import annotations

import sys
from dataclasses import replace
from typing import Any

from campaign_performance import build_campaign_performance
from data_layer import CaseData, load_all_requests, load_case


def _checked(condition: bool, label: str, failures: list[str]) -> None:
    if not condition:
        failures.append(label)


def run_performance_selftest() -> tuple[int, list[str]]:
    failures: list[str] = []
    checks = 0
    requests = load_all_requests()

    net_case = load_case("case_36", requests)
    net = build_campaign_performance(net_case)
    checks += 1
    _checked(net["data_status"].startswith("Confirmed (as of "), "case_36 data status", failures)
    checks += 1
    _checked(net["summary"]["primary"]["name"] == "net_value", "case_36 primary name", failures)
    checks += 1
    _checked(net["summary"]["primary"]["value"] == 11760.0, "case_36 net value", failures)
    checks += 1
    _checked(all(row["primary"]["status"] != "Unavailable" for row in net["rows"]), "case_36 row status", failures)

    sample_requests = load_all_requests(sample=True)
    cost_case = load_case("case_01", sample_requests)
    cost = build_campaign_performance(cost_case)
    checks += 1
    _checked(cost["summary"]["primary"]["name"] == "cost_per_outcome", "case_01 primary name", failures)
    checks += 1
    _checked(cost["summary"]["qualifying_outcomes"] > 0, "case_01 outcomes", failures)
    checks += 1
    _checked(all(row["ctr_pct"] is None or row["ctr_pct"] >= 0 for row in cost["rows"]), "case_01 ctr", failures)

    fresh_request = dict(next(row for row in requests if row["case_id"] == "case_36"))
    fresh_request["as_of"] = "1999-01-01"
    fresh_case = CaseData(request=fresh_request, scopes=net_case.scopes, deliveries=(), ads=())
    fresh = build_campaign_performance(fresh_case)
    checks += 1
    _checked(fresh["data_status"] == "No confirmed data yet", "fresh status", failures)
    checks += 1
    _checked(fresh["rows"] == [], "fresh rows", failures)
    checks += 1
    _checked(fresh["summary"]["spend_usd"] is None, "fresh spend", failures)
    checks += 1
    _checked(fresh["summary"]["qualifying_outcomes"] is None, "fresh outcomes", failures)
    checks += 1
    _checked(bool(fresh["next_test"]), "fresh next test", failures)

    return checks, failures


def main() -> int:
    checks, failures = run_performance_selftest()
    if failures:
        print(f"PERFORMANCE SELFTEST FAILED: {len(failures)} issue(s) of {checks} check(s)")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print(f"PERFORMANCE SELFTEST PASSED: {checks} check(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
