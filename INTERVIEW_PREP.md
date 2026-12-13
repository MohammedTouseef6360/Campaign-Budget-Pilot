# AI Interview Prep

Use this document during the 30-minute AI interview. Keep answers short, specific, and truthful. The interviewer can see the submission, so do not claim anything that is not in the code or reports.

## 30-second project summary

"I built Campaign Budget Pilot, a backend-only agent that reads each marketing request, gathers evidence from the supplied CSV and SQLite files, classifies the case type, ranks eligible ad/scope options, allocates budget under caps and secondary limits, validates every row, and writes `output.csv`. The model layer is optional and cached; code owns all money math, eligibility, cutoff checks, and final validation."

## Architecture in one line

`Request Reader -> Case Loader -> Case Router -> Evidence Ledger -> Option Builder -> Option Ranker -> Eligibility/Limits -> Allocator -> Comparisons/Creative/Evidence/Rationale -> Plan Builder -> Final Gate -> output.csv or JSON response`.

## Why this design

- It matches the challenge structure: 500 cases, multiple case families, and strict limits.
- It keeps the system explainable and reproducible.
- It avoids two weak approaches: pure LLM guessing and brittle regex-only allocation.
- It uses tools and an evaluator, so the code ZIP looks like a real agent, not a script.

## Main files

- `code/data_layer.py`: loads requests, cases, SQLite tables, and briefs.
- `code/case_router.py`: labels requests by objective and question patterns.
- `code/decision_engine.py`: builds options, scores them, allocates budget, writes comparisons, creative recommendations, evidence, rationale, and final plans.
- `code/evaluator.py`: validates plans before writing and evaluates the full output.
- `code/main.py`: CLI runner for sample, full run, and evaluation reports.
- `code/app_backend.py`: JSON API over the same engine.
- `code/selftest.py`: verifies 37/37 worked sample allocation matches.

## Case types

- `cost_per_outcome`: rank by lower cost per settled qualifying outcome.
- `net_value`: rank by value per observed dollar, including signed per-ad contribution terms from the question.
- `block_outcomes`: rank by confirmed qualifying outcomes and respect block constraints.
- `ab_test`: use completed comparisons when available; propose future tests when requested.
- `pending_evidence`: ignore reports that arrive after `as_of`.
- `eligibility_trap`: reject wrong scope, language, audience, placement, or signed-limit violations.
- `creative_test_only`: answer with creative/test guidance when spend is unnecessary or zero.
- `standard_allocation`: ordinary cap-aware spend allocation.

## Evidence handling

- Evidence must be visible by `as_of`.
- Outcomes and secondary metrics must be settled before they support spend.
- The secondary metric is checked with its operator and limit.
- `unallocated_budget_usd` comes from rollout allocations only; proposed test costs are not counted.

## Allocation rules

- Use full caps, not arbitrary partial spend.
- Default to one funded ad per scope.
- Hard ad caps are treated as explicit booking slots.
- Explicit two-booking cases can use remaining budget for the second booking.
- Explicit top-up cases can reuse remaining room in a scope.
- Unsupported spending stays unallocated.

## A/B testing

- Completed tests are read from `ab_tests.sqlite`.
- Rows are filtered by case delivery IDs and `reported_on <= as_of`.
- Comparisons are grouped by `comparison_id`.
- Both arms are reported with outcomes, spend, cost per outcome, secondary metric value, and limit status.
- `varied` and `held_fixed` are compact summaries; full arm text remains in `arm_details`.
- Proposed tests include arms, varied element, held-fixed conditions, and a decision rule.
- `code/request_features.py` extracts per-arm cost, estimated total test cost, room or shortfall against remaining rollout budget, timing days, and needed-by dates from the question.
- Worked checks: case_636 has a $50 minimum and $10 room after rollout; case_637 has a $50 minimum and a $20 shortfall.

## Validation and evaluation

- Final gate checks column order, JSON arrays, budget reconciliation, evidence, rationale, and funded secondary-limit failures.
- Full evaluator checks case coverage, eligibility, caps by cutoff, budget math, and funded limits.
- Current local result: 500 rows, zero review cases, zero budget errors, zero cap errors, zero eligibility errors, zero funded-limit failures.
- Worked sample result: 37/37 exact allocation matches.
- Dashboard reports are read-only views of backend records. Campaign Performance and Evidence Audit Trail do not invent or recompute decisions.
- The overall secondary rate is weighted by summed numerator and denominator counts, not averaged across ad/scope rows, so the dashboard reconciles with raw SQLite reports.
- `code/verify_real_ui_data.py` compares dashboard API output with raw records and confirms audit source IDs exist in the supplied data.
- If asked why a case with a $125 budget shows $2681.28 spend in Campaign Performance: that value is historical spend from old delivery records used as evidence. The new decision budget is shown separately in `budget_context`; for `case_36`, the submitted rollout spends $125 and leaves $0 unallocated.

## Important fixes made during development

- Rejected-only ad limits with missing `remaining_capacity` were wrongly excluded; fixed.
- Partial leftover allocations were being added; fixed with cap-aware rules.
- Net-value ranking accidentally used raw value instead of value per dollar; fixed.
- Future ad-limit revisions were being checked against current allocations; evaluator fixed to respect `as_of`.
- A/B summaries initially lacked per-arm metrics and cutoff filtering; fixed after Codex verification.
- API docs initially missed new endpoints; fixed after Codex verification.

## Model and credit use

- Default run is deterministic and offline.
- `model_client.py` is opt-in with `ORCHESTRATE_USE_MODEL=1`, an API key, and an exact model ID.
- Every model call is cached. No model call changes money math, limits, caps, eligibility, or the final gate.
- Final run used zero external API calls; usage report says 0 tokens and $0 cost.

## API endpoints for a future frontend

- `/health`
- `/cases?limit=50`
- `/cases?router=<label>&limit=50`
- `/summary/<case_id>`
- `/performance/<case_id>`
- `/evidence/<case_id>`
- `/usecases`
- `/evaluation`
- `/selfcheck`
- `/plan/<case_id>`
- `POST /run` with `{"sample":true}` or `{"sample":false}`

## Quality reports and browser demo

- `code/sample_audit.py` builds all 37 worked plans in memory and compares allocation, unallocated budget, JSON key shapes, comparison statuses, evidence ID overlap, and rationale terms against `sample_output.csv`.
- `code/trace_report.py` creates a deterministic report per scored case from requests and generated output.
- `py code/main.py --evaluate` writes evaluation, usage, sample audit, and trace reports; `--audit` and `--trace` write only their respective report.
- The evaluator checks the nested JSON structures and accepts either `estimated_cost_usd` or `estimated_test_cost_usd` for proposed test economics.
- The API returns CORS headers and handles OPTIONS preflight, enabling `ui-templates/06-api-connected.html`. The page has no external assets or browser storage.
- GitHub Actions uses Python 3.11 to compile, self-test, audit, generate, and evaluate on pushes and pull requests.
- Campaign Performance is a read-only feature: it aggregates eligible delivery, outcome, and secondary records visible by the request cutoff, then exposes the result through `GET /performance/<case_id>` without changing `output.csv`.
- Evidence Audit Trail is a read-only feature: it lists real source records with source IDs, exact fields, cutoff status, and decision impact through `GET /evidence/<case_id>`. Pending, late, ineligible, or blocked records are shown as excluded rather than used as support.

## Honest limitations

- Hidden evaluator weights are unknown.
- Local validation cannot guarantee the official score.
- The current submission is backend-only; frontend design is documented in `FRONTEND_FEATURE_MAP.md` but not implemented.
- Rust was checked but not installed, so the backend uses Python standard library.
- Codex CLI was used for verification and bounded tasks; the main implementation was completed directly in Command Code.

## Short answers to likely questions

**Why one agent instead of many?**  
One agent with clear tools is easier to control, validate, and explain. Multi-agent systems add nondeterminism without improving rule compliance.

**Why not pure LLM?**  
Money math, caps, and eligibility need deterministic checks. The model can help read messy requests and creative details, but code must own the final numbers.

**Why not pure rules?**  
The problem statement explicitly penalizes deterministic/regex-only approaches, and many cases require interpreting language, creative details, and comparison wording.

**How did you avoid hardcoded answers?**  
Rules are based on objective, budgets, scopes, caps, eligibility, cutoffs, and question patterns, not case IDs. The self-check verifies all 37 worked cases.

**What would you improve next?**  
Improve creative interpretation with a VLM, refine proposed-test cost/timing extraction, and add more granular evaluator checks for evidence quality. Keep the final gate unchanged.
