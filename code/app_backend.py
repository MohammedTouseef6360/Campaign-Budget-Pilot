from __future__ import annotations

import argparse
import json
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any
from urllib.parse import parse_qs, urlparse

import config
from campaign_performance import build_campaign_performance
from case_router import classify_case
from data_layer import load_all_requests, load_case
from decision_engine import build_plan
from evaluator import validate_plan
from evidence_audit import build_evidence_audit
from selftest import run_selftest


def load_requests() -> list[dict[str, str]]:
    return load_all_requests(sample=False)


def case_summary(request: dict[str, str]) -> dict[str, Any]:
    router = classify_case(request)
    return {
        "case_id": request["case_id"],
        "campaign_id": request["campaign_id"],
        "objective": request["objective"],
        "secondary_metric": request["secondary_metric"],
        "secondary_operator": request["secondary_operator"],
        "secondary_limit_pct": request["secondary_limit_pct"],
        "budget_usd": request["budget_usd"],
        "as_of": request["as_of"],
        "decision_deadline": request["decision_deadline"],
        "success_event": request["success_event"],
        "router": router["case_type"],
        "router_reason": router["reason"],
    }


def get_plan(case_id: str) -> dict[str, Any]:
    requests = load_requests()
    request = next((row for row in requests if row["case_id"] == case_id), None)
    if request is None:
        raise KeyError(case_id)
    case = load_case(case_id, requests)
    plan = build_plan(case)
    problems = validate_plan(plan, request)
    if problems:
        raise ValueError(f"gate failed: {', '.join(problems)}")
    return plan


def run_output(sample: bool = False) -> dict[str, Any]:
    requests = load_all_requests(sample=sample)
    plans = []
    for request in requests:
        plan = build_plan(load_case(request["case_id"], requests))
        problems = validate_plan(plan, request)
        if problems:
            raise ValueError(f"{request['case_id']}: {', '.join(problems)}")
        plans.append(plan)

    with config.OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        import csv

        writer = csv.DictWriter(handle, fieldnames=config.OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(plans)

    return {"rows": len(plans), "path": str(config.OUTPUT_PATH)}


class Handler(BaseHTTPRequestHandler):
    server_version = "CampaignBudgetPilot/1.0"

    def _json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept")
        self.send_header("Access-Control-Max-Age", "600")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"

        if parsed.path.startswith("/artifacts/"):
            name = parsed.path.removeprefix("/artifacts/")
            allowed = {"output.csv", "code.zip", "chat_transcript.zip"}
            if name not in allowed or "/" in name or "\\" in name or parsed.path != f"/artifacts/{name}":
                self._json(404, {"error": "artifact not found"})
                return
            artifact_path = (config.REPO_ROOT / name).resolve()
            repo_root = config.REPO_ROOT.resolve()
            if artifact_path.parent != repo_root or not artifact_path.is_file():
                self._json(404, {"error": "artifact not found"})
                return
            body = artifact_path.read_bytes()
            content_type = "text/csv; charset=utf-8" if name.endswith(".csv") else "application/zip"
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "Content-Type, Accept")
            self.send_header("Content-Disposition", f'attachment; filename="{name}"')
            self.end_headers()
            self.wfile.write(body)
            return

        if path == "/health":
            self._json(200, {"status": "ok", "service": "campaign-budget-pilot"})
            return

        if path == "/cases":
            query = parse_qs(parsed.query)
            limit = int(query.get("limit", ["50"])[0])
            router_filter = query.get("router", [None])[0]
            requests = load_requests()
            if router_filter:
                requests = [row for row in requests if classify_case(row)["case_type"] == router_filter]
            self._json(200, {"count": len(requests), "case_ids": [row["case_id"] for row in requests[:limit]]})
            return

        if path == "/evaluation":
            evaluation_path = config.REPO_ROOT / "code" / "evaluation" / "evaluation.md"
            usage_path = config.REPO_ROOT / "code" / "evaluation" / "usage_report.md"
            evaluation_text = evaluation_path.read_text(encoding="utf-8") if evaluation_path.exists() else ""
            usage_text = usage_path.read_text(encoding="utf-8") if usage_path.exists() else ""
            summary_line = next((line for line in evaluation_text.splitlines() if line.startswith("Summary:")), "")
            self._json(
                200,
                {
                    "summary": summary_line.removeprefix("Summary:").strip() or None,
                    "evaluation_available": bool(evaluation_text),
                    "usage_report_available": bool(usage_text),
                },
            )
            return

        if path == "/selfcheck":
            checked, exact_matches, failures = run_selftest()
            self._json(
                200,
                {
                    "checked": checked,
                    "exact_matches": exact_matches,
                    "failures": failures,
                },
            )
            return

        if path == "/usecases":
            requests = load_requests()
            summaries = [case_summary(row) for row in requests]
            self._json(
                200,
                {
                    "cases": len(summaries),
                    "by_router": dict(sorted(Counter(row["router"] for row in summaries).items())),
                    "by_objective": dict(sorted(Counter(row["objective"] for row in summaries).items())),
                },
            )
            return

        if path.startswith("/evidence/"):
            case_id = path.split("/")[-1]
            requests = load_requests()
            request = next((row for row in requests if row["case_id"] == case_id), None)
            if request is None:
                self._json(404, {"error": "case not found", "case_id": case_id})
                return
            self._json(200, build_evidence_audit(load_case(case_id, requests)))
            return

        if path.startswith("/performance/"):
            case_id = path.split("/")[-1]
            requests = load_requests()
            request = next((row for row in requests if row["case_id"] == case_id), None)
            if request is None:
                self._json(404, {"error": "case not found", "case_id": case_id})
                return
            self._json(200, build_campaign_performance(load_case(case_id, requests)))
            return

        if path.startswith("/summary/"):
            case_id = path.split("/")[-1]
            request = next((row for row in load_requests() if row["case_id"] == case_id), None)
            if request is None:
                self._json(404, {"error": "case not found", "case_id": case_id})
                return
            self._json(200, case_summary(request))
            return

        if path.startswith("/plan/"):
            case_id = path.split("/")[-1]
            try:
                self._json(200, get_plan(case_id))
            except KeyError:
                self._json(404, {"error": "case not found", "case_id": case_id})
            except Exception as exc:
                self._json(500, {"error": str(exc)})
            return

        self._json(404, {"error": "not found"})

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path.rstrip("/") or "/"
        if path != "/run":
            self._json(404, {"error": "not found"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            sample = bool(body.get("sample", False))
            result = run_output(sample=sample)
            self._json(200, result)
        except Exception as exc:
            self._json(500, {"error": str(exc)})


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Campaign Budget Pilot backend at http://{args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
