import json
import sys
import urllib.request
from pathlib import Path

ROOT = "http://127.0.0.1:8765"
URLS = [
    "http://127.0.0.1:8770/07-dribbble-connected.html",
    "http://127.0.0.1:8770/06-api-connected.html",
]
REPORT = Path(__file__).resolve().parent / "evaluation" / "ui_feature_test_report.md"
PLACEHOLDERS = ("unavailable", "not loaded", "not available", "", "loading")


def backend(path):
    request = urllib.request.Request(ROOT + path, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.loads(response.read().decode("utf-8"))


def real_text(value):
    text = str(value or "").strip()
    low = text.lower()
    return bool(text) and not any(item in low for item in PLACEHOLDERS)


def record(results, name, ok, detail=""):
    results.append((name, bool(ok), detail))


def run_url(browser, url):
    results = []
    console_errors = []
    page_errors = []
    page = browser.new_page()
    page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
    page.on("pageerror", lambda error: page_errors.append(str(error)))
    try:
        response = page.goto(url, wait_until="networkidle", timeout=90000)
        record(results, "Navigate and networkidle", response is not None and response.ok, "HTTP " + str(response.status if response else "no response"))
        is_dribbble = "07-dribbble" in url
        api_cases = backend("/cases?limit=500")
        case_ids = api_cases["case_ids"]
        if is_dribbble:
            page.wait_for_function("document.querySelectorAll('#caseSelect option').length === 500", timeout=90000)
        else:
            page.locator("#connect").click()
            page.wait_for_function("document.querySelector('#health').textContent.includes('Connected') && document.querySelectorAll('.case-button').length > 0", timeout=90000)
            page.locator("#caseId").fill(case_ids[0])
            page.locator("#loadPlan").click()
            page.wait_for_function("document.querySelector('#planStatus').textContent === 'Plan loaded.'", timeout=90000)
        if is_dribbble:
            status = page.locator("#healthStatus").inner_text()
            record(results, "Auto-connect status and 500 cases", "connected" in status.lower() and "500 cases" in status.lower(), status)
            options = page.locator("#caseSelect option").count()
            selected = page.locator("#caseSelect").input_value()
            record(results, "Case selector has 500 backend cases", options == 500, f"options={options}")
            record(results, "Selected case comes from /cases", selected in case_ids, f"selected={selected}")
            expected = backend("/summary/" + selected)
            plan = backend("/plan/" + selected)
            fields = {
                "case ID": ("#mCase", expected["case_id"]),
                "cutoff": ("#mCutoff", expected["as_of"]),
                "router/request type": ("#routerBadge", expected["router"]),
                "budget": ("#heroBudget", float(expected["budget_usd"])),
                "allocation": ("#heroAlloc", sum(float(x.get("allocation_usd", x.get("amount_usd", x.get("allocated_usd", x.get("amount", x.get("budget_usd", 0)))))) for x in json.loads(plan["allocations_json"]))),
                "unallocated amount": ("#miniUnalloc", float(plan["unallocated_budget_usd"])),
                "rationale": ("#rationale", plan["rationale"]),
            }
            for label, (selector, value) in fields.items():
                actual = page.locator(selector).inner_text().strip()
                matches = real_text(actual) and (str(value) in actual if label in ("case ID", "cutoff", "router/request type", "rationale") else abs(float(actual.replace("$", "").replace(",", "")) - float(value)) < 0.02)
                record(results, "Backend overview " + label, matches, f"UI={actual!r}; API={value!r}")
            for tab in page.locator(".nav-item[data-page]").all():
                label = tab.inner_text().strip()
                key = tab.get_attribute("data-page")
                tab.click()
                panel = page.locator("#page-" + key)
                visible = panel.is_visible()
                content = panel.inner_text().strip()
                record(results, "Navigation tab " + label, visible and real_text(content), content[:180])
            for tab in page.locator(".tab[data-tab]").all():
                label = tab.inner_text().strip()
                tab.click()
                content = page.locator("#detail").inner_text().strip()
                record(results, "Detail tab " + label, real_text(content) and "No records returned" not in content, content[:180])
            page.locator(".feature-buttons button", has_text="Campaign Performance").click()
            page.wait_for_function("document.querySelector('#performanceStatus').textContent && !document.querySelector('#performanceStatus').textContent.includes('Loading')", timeout=60000)
            p_data = backend("/performance/" + selected)
            summary_text = page.locator("#performanceSummary").inner_text().strip()
            row_text = page.locator("#performanceRows").inner_text().strip()
            record(results, "Campaign Performance summary has backend values", bool(p_data.get("summary")) and real_text(summary_text) and "Unavailable" not in summary_text, summary_text[:220])
            record(results, "Campaign Performance per-ad/per-scope rows", bool(p_data.get("rows")) and page.locator("#performanceRows tr").count() == len(p_data["rows"]) and real_text(row_text), f"API rows={len(p_data.get('rows', []))}; UI rows={page.locator('#performanceRows tr').count()}; {row_text[:180]}")
            page.locator(".feature-buttons button", has_text="Evidence Audit Trail").click()
            page.wait_for_function("document.querySelector('#auditRows tr') && document.querySelector('#auditRows tr').children.length > 1", timeout=60000)
            audit = backend("/evidence/" + selected)
            first = page.locator("#auditRows tr").first
            first.click()
            expected_record = audit["rows"][0]["record"]
            shown_record = json.loads(page.locator("#auditDrawerRecord").inner_text())
            impact = page.locator("#auditDrawerImpact").inner_text()
            record(results, "Evidence Audit Trail rows", bool(audit.get("rows")) and page.locator("#auditRows tr").count() == len(audit["rows"]), f"API rows={len(audit.get('rows', []))}; UI rows={page.locator('#auditRows tr').count()}")
            record(results, "Evidence drawer exact source fields", not page.locator("#auditDrawer").evaluate("el => el.hidden") and shown_record == expected_record, json.dumps(shown_record, ensure_ascii=False)[:300])
            record(results, "Evidence drawer decision impact", real_text(impact) and impact == "Decision impact: " + str(audit["rows"][0]["decision_impact"]), impact)
            search_id = case_ids[-1]
            page.locator("#search").fill(search_id)
            visible_ids = page.locator("#caseList .case-id").all_text_contents()
            record(results, "Search filters case list by real case ID", visible_ids == [search_id], f"query={search_id}; visible={visible_ids[:8]}")
            page.locator('.nav-item[data-page="run"]').click()
            sc = backend("/selfcheck")
            ev = backend("/evaluation")
            self_text = page.locator("#selfCheckExact").inner_text().strip()
            eval_text = page.locator("#evalList").inner_text().strip()
            record(results, "Self-check/evaluation has real backend values", real_text(self_text) and str(sc["exact_matches"]) in self_text and real_text(eval_text) and ("cases" in eval_text.lower() or ev.get("summary") is not None), f"self={self_text!r}; evaluation={eval_text[:220]!r}; API checked={sc.get('checked')}, exact={sc.get('exact_matches')}, failures={len(sc.get('failures', []))}")
        else:
            status = page.locator("#health").inner_text()
            record(results, "Connected health status and 500 backend cases", "connected" in status.lower() and api_cases["count"] == 500, f"UI={status}; API count={api_cases['count']}")
            count = page.locator(".case-button").count()
            record(results, "Case list exposes all 500 cases", count == 500, f"visible case buttons={count}; backend cases={api_cases['count']}")
            selected = page.locator("#caseId").input_value()
            record(results, "Selected case comes from /cases", selected in case_ids, f"selected={selected}")
            summary = page.locator("#summary").inner_text()
            plan = page.locator("#plan").inner_text()
            record(results, "Selected case summary and plan have real values", real_text(summary) and real_text(plan) and "Rationale" in plan, (summary + " " + plan)[:300])
            page.locator("#cp-performance-button").click()
            page.wait_for_function("document.querySelector('#cp-status').textContent && !document.querySelector('#cp-status').textContent.includes('Loading')", timeout=60000)
            p_data = backend("/performance/" + selected)
            cp_summary = page.locator("#cp-summary").inner_text().strip()
            cp_rows = page.locator("#cp-rows").inner_text().strip()
            record(results, "Campaign Performance summary has backend values", bool(p_data.get("summary")) and real_text(cp_summary) and "Unavailable" not in cp_summary, cp_summary[:220])
            record(results, "Campaign Performance per-ad/per-scope rows", bool(p_data.get("rows")) and page.locator("#cp-rows tr").count() == len(p_data["rows"]) and real_text(cp_rows), f"API rows={len(p_data.get('rows', []))}; UI rows={page.locator('#cp-rows tr').count()}; {cp_rows[:180]}")
            page.locator("#ea-audit-button").click()
            page.wait_for_function("document.querySelector('#ea-rows tr') && document.querySelector('#ea-rows tr').children.length > 1", timeout=60000)
            audit = backend("/evidence/" + selected)
            page.locator("#ea-rows tr").first.click()
            shown_record = json.loads(page.locator("#ea-drawer-record").inner_text())
            impact = page.locator("#ea-drawer-impact").inner_text()
            record(results, "Evidence Audit Trail rows", bool(audit.get("rows")) and page.locator("#ea-rows tr").count() == len(audit["rows"]), f"API rows={len(audit.get('rows', []))}; UI rows={page.locator('#ea-rows tr').count()}")
            record(results, "Evidence drawer exact source fields", not page.locator("#ea-drawer").evaluate("el => el.hidden") and shown_record == audit["rows"][0]["record"], json.dumps(shown_record, ensure_ascii=False)[:300])
            record(results, "Evidence drawer decision impact", real_text(impact) and impact == "Decision impact: " + str(audit["rows"][0]["decision_impact"]), impact)
            record(results, "Navigation tabs", False, "The 06 API demo has no navigation tab controls.")
            record(results, "Search case filter", False, "The 06 API demo has no case search input.")
            record(results, "Self-check/evaluation area", False, "The 06 API demo has no self-check/evaluation area.")
    except Exception as error:
        record(results, "Unhandled test execution error", False, f"{type(error).__name__}: {error}")
    record(results, "Browser console errors", not console_errors, "; ".join(console_errors) if console_errors else "none")
    record(results, "Browser page errors", not page_errors, "; ".join(page_errors) if page_errors else "none")
    page.close()
    return results


def main():
    all_results = []
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True)
            for url in URLS:
                all_results.append((url, run_url(browser, url)))
            browser.close()
    except Exception as error:
        all_results.append(("Playwright startup", [("Launch Chromium and test", False, f"{type(error).__name__}: {error}")]))
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    lines = ["# UI Feature Test Report", "", "Read-only Playwright run against the configured localhost services. No `/run` request was made.", ""]
    total = 0
    failed = 0
    for target, results in all_results:
        lines.extend([f"## {target}", "", "| Check | Result | Detail |", "|---|---|---|"])
        for name, passed, detail in results:
            total += 1
            failed += not passed
            detail = str(detail).replace("|", "\\|").replace("\n", " ")
            lines.append(f"| {name} | {'PASS' if passed else 'FAIL'} | {detail} |")
        lines.append("")
    lines.extend([f"**Summary: {'PASS' if failed == 0 else 'FAIL'} — {total - failed}/{total} checks passed; {failed} failed.**", ""])
    REPORT.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"UI feature test: {'PASS' if failed == 0 else 'FAIL'} ({total - failed}/{total}); report: {REPORT}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
