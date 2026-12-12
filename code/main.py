from __future__ import annotations

import argparse
import csv
import json

import config
from data_layer import load_all_requests, load_case, read_csv
from decision_engine import build_plan
from evaluator import evaluate, validate_plan
from sample_audit import main as write_sample_audit
from trace_report import main as write_trace_report


def run(sample: bool = False) -> None:
    requests = load_all_requests(sample=sample)
    plans = []
    gate_errors: dict[str, list[str]] = {}
    for request in requests:
        case = load_case(request["case_id"], requests)
        plan = build_plan(case)
        problems = validate_plan(plan, request)
        if problems:
            gate_errors[request["case_id"]] = problems
        plans.append(plan)

    if gate_errors:
        preview = ", ".join(f"{case_id}: {','.join(problems)}" for case_id, problems in list(gate_errors.items())[:10])
        raise SystemExit(f"Final gate failed for {len(gate_errors)} cases: {preview}")

    with config.OUTPUT_PATH.open("w", encoding="utf-8", newline="\n") as handle:
        writer = csv.DictWriter(handle, fieldnames=config.OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(plans)
    print(f"wrote {len(plans)} plans to {config.OUTPUT_PATH}")


def write_evaluation() -> None:
    result = evaluate(config.OUTPUT_PATH, sample=len(read_csv(config.OUTPUT_PATH)) == 37)
    evaluation_dir = config.REPO_ROOT / "code" / "evaluation"
    evaluation_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Evaluation",
        "",
        f"Summary: {json.dumps(result['summary'])}",
        "",
    ]
    for verdict in result["verdicts"]:
        lines.append(f"- `{verdict['case_id']}`: **{verdict['verdict']}** — {verdict['reason']}")
    (evaluation_dir / "evaluation.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (evaluation_dir / "usage_report.md").write_text(
        "# Token Usage and Cost Analysis\n\nNo external model API calls were made in this run.\n\n- model calls: 0\n- input tokens: 0\n- output tokens: 0\n- estimated cost: $0\n",
        encoding="utf-8",
    )
    write_trace_report()
    write_sample_audit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--evaluate", action="store_true")
    parser.add_argument("--audit", action="store_true", help="write only the sample field audit")
    parser.add_argument("--trace", action="store_true", help="write only the scored trace report")
    args = parser.parse_args()
    if args.audit and args.trace:
        parser.error("--audit and --trace are separate report-only modes")
    if args.audit:
        write_sample_audit()
    elif args.trace:
        write_trace_report()
    elif args.evaluate:
        write_evaluation()
    else:
        run(sample=args.sample)
