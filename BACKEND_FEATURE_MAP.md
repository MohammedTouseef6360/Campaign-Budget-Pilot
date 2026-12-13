# Backend Feature Map

This document describes every backend feature in **Campaign Budget Pilot** and how the features connect. It is intended to help redesign or extend any part without changing the whole system.

## 1. Request Reader

- **File:** `code/data_layer.py`, `code/config.py`
- **What it does:** Loads `dataset/marketing_requests.csv` or `dataset/sample_marketing_requests.csv`.
- **Input:** CSV paths from `config.py`.
- **Output:** Request rows with `case_id`, `campaign_id`, `objective`, `secondary`, `budget_usd`, `as_of`, `decision_deadline`, and `question`.
- **Connects to:**
  - Case Loader, because every request ID is expanded into a full case.
  - Case Router, because the request text and objective decide the case type.
  - Final Gate, because the request budget and cutoff are used to validate the plan.

## 2. Case Loader

- **File:** `code/data_layer.py`
- **What it does:** Builds one `CaseData` object per request.
- **Input:** One request row plus the SQLite tables and campaign briefs.
- **Output:** Request, eligible scopes, matching deliveries, and matching ads.
- **Connects to:**
  - Request Reader, which supplies the request row.
  - Evidence Ledger, which consumes the loaded records.
  - Option Builder, which uses scopes, deliveries, and ads to create candidate placements.

## 3. SQLite Table Query Layer

- **File:** `code/data_layer.py`, `code/config.py`
- **What it does:** Reads all required SQLite tables through one cached helper.
- **Tables:** `case_scopes`, `ads`, `ad_limits`, `delivery_report`, `outcome_reports`, `secondary_reports`, `ab_tests`, `video_segment_metrics`.
- **Input:** Table name.
- **Output:** List of row dictionaries.
- **Connects to:**
  - Case Loader, which joins scopes, deliveries, and ads.
  - Evidence Ledger, which gathers performance and limit records.
  - Evaluator, which checks eligibility and caps.

## 4. Campaign Brief Reader

- **File:** `code/data_layer.py`
- **What it does:** Reads the campaign brief markdown for a `campaign_id`.
- **Input:** `campaign_id`.
- **Output:** Brief text containing goal, audience, qualifying outcome, budget, and deadline context.
- **Connects to:**
  - Evidence Ledger, which treats the brief as source evidence.
  - Rationale Builder, which can explain why the plan fits the client goal.

## 5. Case Router

- **File:** `code/case_router.py`
- **What it does:** Labels each request into one case type.
- **Case types:**
  - `net_value`
  - `block_outcomes`
  - `ab_test`
  - `pending_evidence`
  - `eligibility_trap`
  - `creative_test_only`
  - `standard_allocation`
- **Input:** Request objective and question text.
- **Output:** `case_type` and human-readable reason.
- **Connects to:**
  - Request Reader, which supplies objective and question.
  - Plan Builder, which uses the label to shape rationale and special handling.
  - Optional Model Layer, which can propose a label when enabled.

## 6. Request Feature Parser

- **File:** `code/request_features.py`
- **What it does:** Extracts proposed-test economics and timing from request text.
- **Input:** Request question and optional remaining rollout budget.
- **Output:** Per-arm cost, estimated total test cost, cost basis, room/shortfall against remaining budget, result timing days, needed-by date, and whether delivery plus reporting time is required.
- **Connects to:**
  - Comparison Builder, which adds these fields to proposed tests.
  - Rationale Builder, which can explain feasibility without changing rollout allocations.

## 7. Evidence Ledger

- **File:** `code/decision_engine.py`
- **What it does:** Creates source-backed facts for each candidate ad and scope.
- **Input:** Case deliveries, ads, outcomes, secondary reports, ad limits, cutoffs.
- **Output:** Evidence references with source IDs and supporting notes.
- **Important checks:**
  - `as_of_visible`: only evidence available by the cutoff.
  - `settled`: only settled outcomes and secondary metrics can support spend.
  - `rate_pass`: checks the client’s secondary limit.
- **Connects to:**
  - SQLite Query Layer, which supplies rows.
  - Option Builder, which uses facts to score candidates.
  - Evaluator, which checks the same evidence rules.

## 8. Option Builder

- **File:** `code/decision_engine.py`
- **What it does:** Creates one candidate option for each valid `ad + scope` pair.
- **Input:** Eligible scopes, deliveries, ads, outcome reports, secondary reports, ad limits, request cutoff.
- **Output:** `Option` objects with spend, outcomes, primary value, secondary rate, cap, and eligibility status.
- **Connects to:**
  - Case Loader, which supplies ad and scope records.
  - Evidence Ledger, which supplies cutoff-safe facts.
  - Option Ranker, which orders candidates.
  - Allocator, which turns selected options into spend amounts.

## 9. Option Ranker

- **File:** `code/decision_engine.py`
- **What it does:** Scores candidate options by the client objective.
- **Objectives:**
  - `cost_per_outcome`: lower cost is better.
  - `net_value`: value per observed dollar is better.
  - `max_confirmed_outcomes`: more settled outcomes are better.
- **Input:** Candidate options and objective.
- **Output:** Ordered options with a score.
- **Connects to:**
  - Option Builder, which supplies candidates.
  - Allocator, which follows the ranking.
  - Decision Metrics Builder, which records why options were compared.

## 10. Eligibility and Limit Engine

- **File:** `code/decision_engine.py`
- **What it does:** Rejects options that cannot be funded.
- **Checks:**
  - Scope must be eligible.
  - Ad limit must be greater than zero.
  - `remaining_capacity` may be missing, but a value of zero or less blocks the option.
  - Secondary metric must pass or be unavailable according to the request.
  - Reports after `as_of` cannot support today’s spend.
- **Input:** Option facts and request cutoff.
- **Output:** `eligible`, `meets_limit`, and status fields.
- **Connects to:**
  - Option Builder, which marks candidates.
  - Allocator, which only spends on eligible options.
  - Evaluator, which rechecks funded options.

## 11. Allocation Engine

- **File:** `code/decision_engine.py`
- **What it does:** Turns ranked eligible options into final allocations.
- **Rules:**
  - Use full caps, not partial leftover spend.
  - Default to one funded ad per scope.
  - Hard ad caps are treated as explicit booking slots and can be funded first.
  - Explicit two-booking requests can fill the second booking with the remaining budget.
  - Explicit top-up requests can reuse remaining room in a scope.
  - Unsupported money stays unallocated.
- **Input:** Ranked options, request budget, case type, question text.
- **Output:** `allocations_json` and `unallocated_budget_usd`.
- **Connects to:**
  - Option Ranker, which supplies order.
  - Eligibility Engine, which filters unsafe options.
  - Final Gate, which verifies budget and caps.

## 12. Decision Metrics Builder

- **File:** `code/decision_engine.py`
- **What it does:** Creates the comparison table that supports the allocation.
- **Input:** Ranked options, spend, qualifying outcomes, primary value, secondary rate, limit status.
- **Output:** `decision_metrics_json`.
- **Connects to:**
  - Option Ranker, which supplies scoring order.
  - Allocator, which supplies funded options.
  - Evaluator, which checks funded secondary failures.

## 13. A/B Comparison Builder

- **File:** `code/decision_engine.py`
- **What it does:** Summarizes completed tests and proposes future tests.
- **Input:** `ab_tests.sqlite`, request text, delivery IDs, budget context.
- **Output:** `comparisons_json`.
- **Features:**
  - Groups records by `comparison_id`.
  - Describes both arms.
  - States what changed and what stayed fixed.
  - Uses completed results only when available by cutoff.
  - Adds proposed tests when the request asks for one.
- **Connects to:**
  - SQLite Query Layer, which supplies test records.
  - Case Router, which flags A/B cases.
  - Rationale Builder, which explains whether the test changes the plan.

## 14. Creative Recommendation Builder

- **File:** `code/decision_engine.py`
- **What it does:** Produces keep/edit/make recommendations based on creative evidence.
- **Input:** Ad copy, call-to-action, image details, video segments, campaign results.
- **Output:** `creative_recommendations_json`.
- **Features:**
  - Cites exact copy lines, image details, or video timestamp ranges.
  - Uses `video_segment_metrics.sqlite` for segment engagement.
  - Can propose a test brief when the request asks for a new creative.
- **Connects to:**
  - SQLite Query Layer, which supplies ad and segment records.
  - Case Router, which flags creative/test-only cases.
  - Evidence Ledger, which supplies source IDs.

## 15. Evidence Reference Builder

- **File:** `code/decision_engine.py`
- **What it does:** Produces source-backed proof for each plan.
- **Input:** Brief, scope, delivery, outcome, secondary, ad-limit, comparison, and creative records.
- **Output:** `evidence_refs_json`.
- **Connects to:**
  - Evidence Ledger, which supplies valid sources.
  - Rationale Builder, which uses the same facts.
  - Evaluator, which checks that evidence exists.

## 16. Rationale Builder

- **File:** `code/decision_engine.py`
- **What it does:** Writes a short explanation of the final plan.
- **Input:** Allocations, metrics, case type, evidence, unallocated budget.
- **Output:** `rationale`.
- **Features:**
  - Explains the client goal.
  - Explains why funded options were selected.
  - Explains why money was left unallocated.
  - Explains pending, ineligible, or comparison evidence when relevant.
- **Connects to:**
  - Case Router, which adds case-specific framing.
  - Allocation Engine, which supplies the final decision.
  - Optional Model Layer, which can rewrite wording without changing facts.

## 17. Plan Builder

- **File:** `code/decision_engine.py`
- **What it does:** Combines every feature into one output row.
- **Input:** `CaseData`.
- **Output:** Dictionary with the exact `output.csv` columns.
- **Connects to:**
  - Case Router, Option Builder, Ranker, Allocator, Comparison Builder, Creative Builder, Evidence Builder, and Rationale Builder.
  - Final Gate, which validates the assembled row.

## 18. Final Gate

- **File:** `code/evaluator.py`
- **What it does:** Validates each plan before it is written.
- **Checks:**
  - Column order.
  - Case ID match.
  - JSON arrays.
  - Allocation shape.
  - Budget reconciliation.
  - Evidence and rationale presence.
  - Funded secondary-limit failures.
- **Input:** One planned row and its request.
- **Output:** List of problems; empty list means the row can be written.
- **Connects to:**
  - Plan Builder, which supplies the row.
  - CLI Runner and App Backend, which refuse to write invalid output.

## 19. Evaluator

- **File:** `code/evaluator.py`
- **What it does:** Reviews the full generated output.
- **Input:** `output.csv` and request files.
- **Output:** `code/evaluation/evaluation.md` verdicts and summary counts.
- **Checks:**
  - Exact header.
  - Case coverage.
  - JSON validity.
  - Budget reconciliation.
  - Eligible scopes.
  - Scope and ad caps by cutoff.
  - Funded secondary-limit failures.
- **Connects to:**
  - SQLite Query Layer, which supplies eligibility and cap records.
  - Final Gate, which shares validation logic.
  - Usage Report, which is written beside the evaluation report.

## 20. CLI Runner

- **File:** `code/main.py`
- **What it does:** Runs the full pipeline from the command line.
- **Commands:**
  - `py code/main.py --sample`
  - `py code/main.py`
  - `py code/main.py --evaluate`
- **Input:** Request files and backend modules.
- **Output:** `output.csv` and evaluation reports.
- **Connects to:**
  - Request Reader, Plan Builder, Final Gate, and Evaluator.

## 21. JSON API Backend

- **File:** `code/app_backend.py`
- **What it does:** Exposes the same pipeline as JSON endpoints.
- **Endpoints:**
  - `GET /health`
  - `GET /cases?limit=50`
  - `GET /cases?router=<label>&limit=50`
  - `GET /summary/<case_id>`
  - `GET /usecases`
  - `GET /plan/<case_id>`
  - `POST /run` with a JSON body containing `sample`.
- **Input:** HTTP requests.
- **Output:** JSON plans or run summaries.
- **Connects to:**
  - Case Loader, Plan Builder, Final Gate, and output writer.
  - It does not add new decision logic; it reuses the same backend engine.

## 22. Self-Check

- **File:** `code/selftest.py`
- **What it does:** Builds the 37 sample plans in memory and checks them.
- **Checks:**
  - Output columns.
  - JSON arrays.
  - Final gate.
  - Budget reconciliation.
  - Exact allocation match with `dataset/sample_output.csv`.
- **Output:** `SELFTEST EXACT ALLOCATION MATCHES: 37/37`.
- **Connects to:**
  - Request Reader, Plan Builder, Final Gate, and worked sample output.

## 23. Optional Model Layer

- **File:** `code/model_client.py`
- **What it does:** Optionally uses a remote model for case classification or rationale rewriting.
- **Activation requirements:**
  - `ORCHESTRATE_USE_MODEL=1`
  - API key in `OPENAI_API_KEY` or `CODEX_API_KEY`
  - Exact model ID in `ORCHESTRATE_MODEL`
- **Features:**
  - SHA-256 cache by prompt and model.
  - Temperature set to zero.
  - Falls back silently when unavailable.
  - Never changes money values, eligibility, caps, limits, or final output structure.
- **Connects to:**
  - Case Router, which can use the model label.
  - Rationale Builder, which can use rewritten wording.
  - Final Gate, which still controls validity.

## 24. Submission Packaging

- **Files:** `package_submission.py`, `code.zip`, `output.csv`, `chat_transcript.zip`, `agent-trace.zip`
- **What it does:** Packages the backend, final predictions, transcript, and traces.
- **Input:** `code/`, `output.csv`, `log.txt`, `agent-trace/`.
- **Output:** Upload-ready artifacts.
- **Connects to:**
  - CLI Runner, which produces `output.csv`.
  - Evaluator, which produces reports inside `code.zip`.
  - Development transcript files, which feed `chat_transcript.zip`.

## 25. Main Design Rule

- Every feature keeps one job.
- Request data moves forward only through this chain:

```text
Request Reader
  -> Case Loader
  -> Case Router
  -> Evidence Ledger
  -> Option Builder
  -> Option Ranker
  -> Eligibility and Limit Engine
  -> Allocation Engine
  -> Decision / Comparison / Creative / Evidence / Rationale Builders
  -> Plan Builder
  -> Final Gate
  -> output.csv or JSON response
```

- The evaluator and self-check sit beside the chain and verify it after generation.
- The optional model layer can suggest wording or labels, but code owns every number and final decision.

## 26. Sample Field Audit

- **File:** `code/sample_audit.py`
- **What it does:** Builds all 37 sample plans in memory and compares every output field with `dataset/sample_output.csv`; writes `code/evaluation/sample_field_audit.md` with match counts and per-case mismatch reasons.
- **CLI:** `py code/sample_audit.py` or `py code/main.py --audit`.
- **Connects to:** Plan Builder, Final Gate, and the worked sample reference. It does not write `output.csv`.

## 27. Scored Trace Report

- **File:** `code/trace_report.py`
- **What it does:** Produces deterministic per-case traces from `output.csv` and `marketing_requests.csv`, including router, objective, budget, allocations, metrics, evidence IDs, comparison status, and rationale.
- **Output:** `code/evaluation/trace_report.md`.
- **CLI:** `py code/trace_report.py` or `py code/main.py --trace`.

## 28. Structured JSON Validation

- **File:** `code/evaluator.py`
- **What it does:** Validates nested allocation, metric, creative, comparison, evidence, and rationale shapes, alongside existing budget and funded-limit checks. Proposed test-cost fields accept both `estimated_cost_usd` and `estimated_test_cost_usd`.
- **Connects to:** Final Gate, CLI evaluation, and API plan responses.

## 29. Cross-Origin CORS and CI

- **Files:** `code/app_backend.py`, `.github/workflows/ci.yml`.
- **What it does:** Adds CORS response headers and `OPTIONS` preflight handling for cross-origin API clients. CI compiles the backend, runs selftest, campaign performance selftest, and sample audit, generates full output, and evaluates it on pushes and pull requests with Python 3.11; no secrets are configured.

## 30. Campaign Performance Calculator

- **File:** `code/campaign_performance.py`
- **What it does:** Builds cutoff-safe performance totals and per-ad/per-scope rows from `delivery_report`, `outcome_reports`, `secondary_reports`, eligible scopes, and scope caps.
- **Rules:**
  - Uses only eligible scopes.
  - Uses delivery records with `delivery_date <= as_of`.
  - Uses outcome and secondary records that are visible and settled by `as_of`.
  - Reports `Unavailable` for missing or pending values and `No confirmed data yet` when no visible delivery history exists.
  - Computes impressions, clicks, CTR, spend, qualifying outcomes, primary metric with status, and secondary metric with operator, limit, and Pass/Fail status.
  - Supplies recommended next-test guidance for fresh or pending-data cases.
- **API:** `GET /performance/<case_id>`.
- **Aggregation rule:** The overall secondary rate is computed from summed numerator and denominator counts, not by averaging per-row percentages. This makes the panel reconcile with raw source records.
- **Self-check:** `code/performance_selftest.py` verifies real net-value math, confirmed cost-per-outcome data, and the fresh-client safe state.
- **Reconciliation:** `code/verify_real_ui_data.py` recomputes performance totals from raw SQLite rows and confirms that audit source IDs exist in the supplied data.
- **Connects to:** Case Router for case context, Creative Recommendation Builder for fresh-client guidance, and the JSON API for read-only delivery.

## 31. Evidence Audit Trail

- **File:** `code/evidence_audit.py`
- **What it does:** Builds a traceable audit view from real source records: briefs, scopes, ad limits, delivery reports, outcome reports, secondary reports, A/B tests, ad catalog entries, and video segment reports.
- **Rules:**
  - Every row has a real source ID, exact record fields, a plain-language support statement, metric/value used, cutoff status, cutoff reason, linked ad/scope, and decision impact.
  - Dated records are `Included` only when visible and settled by `as_of`.
  - Pending, late, ineligible, or blocked records are `Excluded` and are never used for today's spend decision.
  - Fresh clients show `No confirmed safe evidence yet` plus recommended next evidence/test.
- **API:** `GET /evidence/<case_id>`.
- **Self-check:** `code/evidence_audit_selftest.py` verifies source IDs, cutoff states, raw records, decision impact, and fresh-client handling.
- **Connects to:** Plan Builder for funded keys and evidence IDs, Campaign Performance for next-test guidance, and the JSON API for read-only delivery.

## 32. Artifact Download Endpoint

- **File:** `code/app_backend.py`
- **What it does:** Serves the three real submission artifacts to the local frontend.
- **Endpoint:** `GET /artifacts/<name>`.
- **Allowlist:** `output.csv`, `code.zip`, `chat_transcript.zip`.
- **Safety:** Unknown names and path traversal return JSON 404. Files resolve only inside the repository root.
- **Response:** Real file bytes, correct content type, `Content-Disposition: attachment`, and CORS headers.
- **Connects to:** Packaging, because the buttons only expose files that already exist.
