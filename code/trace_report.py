from __future__ import annotations

import json
from pathlib import Path

from case_router import classify_case
from config import OUTPUT_PATH, REQUESTS_PATH
from data_layer import read_csv

OUT = Path(__file__).resolve().parent / "evaluation" / "trace_report.md"


def decode(row: dict, name: str) -> list:
    try:
        value = json.loads(row.get(name, "[]"))
        return value if isinstance(value, list) else []
    except (TypeError, json.JSONDecodeError):
        return []


def compact(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def build_report(output_path: Path = OUTPUT_PATH, requests_path: Path = REQUESTS_PATH) -> str:
    requests = read_csv(requests_path)
    outputs = {row["case_id"]: row for row in read_csv(output_path)}
    lines = ["# Scored Agent Traces", "", f"Cases: {len(requests)}", ""]
    for request in requests:
        cid = request["case_id"]
        row = outputs.get(cid)
        router = classify_case(request)
        lines.extend([f"## {cid}", "", f"- Router: `{router['case_type']}` — {router['reason']}", f"- Objective: {request.get('objective', '')}", f"- Budget: ${float(request.get('budget_usd') or 0):,.2f}"])
        if row is None:
            lines.extend(["- Output: missing", ""])
            continue
        allocations = decode(row, "allocations_json")
        metrics = decode(row, "decision_metrics_json")
        evidence = decode(row, "evidence_refs_json")
        comparisons = decode(row, "comparisons_json")
        lines.extend([
            f"- Allocations: `{compact(allocations)}`",
            f"- Unallocated: ${float(row.get('unallocated_budget_usd') or 0):,.2f}",
            f"- Top decision metrics: `{compact(metrics[:3])}`",
            f"- Evidence source IDs: `{compact(sorted({x.get('source_id') for x in evidence if isinstance(x, dict) and x.get('source_id')}))}`",
            f"- Comparison statuses: `{compact([x.get('status') for x in comparisons if isinstance(x, dict)])}`",
            f"- Rationale: {row.get('rationale', '').strip()}",
            "",
        ])
    return "\n".join(lines)


def main() -> int:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build_report(), encoding="utf-8", newline="\n")
    print(f"wrote trace report to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
