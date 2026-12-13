# Final To-Do List

## Backend phases

- [x] **Phase 1 — Confirm baseline and freeze contract**
  - Read the full problem statement, JSON field guide, SQLite schemas, and all 37 worked cases.
  - Confirm the exact output header and submission artifacts.

- [x] **Phase 2 — Build evidence ledger and case router**
  - Add `code/data_layer.py`, evidence retrieval, and `code/case_router.py`.
  - Freeze the single-agent architecture: request reader → evidence ledger → case router → allocator → final gate → evaluator.

- [x] **Phase 3 — Harden allocator and final output gate**
  - Use full caps, correct eligibility, cutoff filtering, hard ad caps, two-booking rules, and top-up rules.
  - Validate every row before writing `output.csv`.

- [x] **Phase 4 — Add all case playbooks**
  - A/B comparison.
  - Pending evidence.
  - Eligibility/language/placement trap.
  - Net value.
  - Block outcomes.
  - Creative/test-only.
  - Standard cost-per-outcome allocation.

- [x] **Phase 5 — Improve evidence, rationale, and comparisons**
  - Add evidence refs, decision metrics, completed comparisons, proposed tests, creative recommendations, and specific rationale.

- [x] **Phase 6 — Full 500-row run and evaluator**
  - `output.csv` has 500 rows.
  - Evaluator reports zero review cases, zero budget errors, zero cap errors, zero eligibility errors, and zero funded-limit failures.

- [x] **Phase 7 — Documentation and clean code**
  - `code/README.md`
  - `BACKEND_FEATURE_MAP.md`
  - `USE_CASE_MAP.md`
  - `FRONTEND_FEATURE_MAP.md`
  - `HACKATHON_NOTES.md`
  - `code/evaluation/evaluation.md`
  - `code/evaluation/usage_report.md`

- [x] **Phase 8 — Transcript, traces, and packaging**
  - `log.txt`
  - `agent-trace/`
  - `code.zip`
  - `agent-trace.zip`
  - `chat_transcript.zip`

- [x] **Phase 9 — Freeze and final validation**
  - `py code/selftest.py` passes 37/37 exact allocation matches.
  - Python compile check passes.
  - All archives pass integrity checks.
  - No tracked background processes remain.

## Completed verification

- [x] Problem statement verified from the live challenge page and starter repo.
- [x] All 37 sample allocations match `dataset/sample_output.csv` exactly.
- [x] All 500 scored cases are covered by the backend.
- [x] Codex is workable in full-access mode and its rollouts are staged.
- [x] Backend JSON API is implemented and documented.
- [x] Future frontend features are documented separately from backend features.

## Remaining manual steps

- [ ] Upload `code.zip`, `output.csv`, and `chat_transcript.zip` to the HackerRank challenge page.
- [ ] Complete the 30-minute AI interview with camera on.
- [x] Prepare interview notes in `INTERVIEW_PREP.md`.
- [ ] Use `INTERVIEW_PREP.md`, `HACKATHON_NOTES.md`, `BACKEND_FEATURE_MAP.md`, and `USE_CASE_MAP.md` for interview explanations.
- [ ] Wait for results on December 15, 2026.

## Future work

- [ ] Connect the frontend later using `FRONTEND_FEATURE_MAP.md`.
- [ ] Keep the backend as the source of truth for all decisions, caps, limits, and validation.

## Backend quality extensions

- [x] Add field-level sample audit report generation without writing `output.csv`.
- [x] Strengthen nested JSON schema checks and preserve evaluator summary keys.
- [x] Add deterministic scored trace report generation.
- [x] Add CLI audit/trace modes and make evaluation refresh both reports.
- [x] Add browser CORS/preflight support and document the local API demo.
- [x] Add standalone API-connected browser page with no external dependencies or storage.
- [x] Add Python 3.11 GitHub Actions checks for compile, selftest, audit, full generation, and evaluation.

## Campaign Performance feature

- [x] Add cutoff-safe backend calculator for impressions, clicks, CTR, spend, outcomes, primary metric, and secondary metric.
- [x] Add per-ad/per-scope breakdown, data status, evidence IDs, scope caps, and next-test guidance.
- [x] Add `GET /performance/<case_id>` API endpoint.
- [x] Add a visually separate Feature Buttons section with a dedicated Campaign Performance button to all six templates.
- [x] Wire the API-connected demo to real performance data and keep design templates on safe mock/empty states.
- [x] Add `code/performance_selftest.py` and verify 12/12 checks.
- [x] Verify `output.csv` schema is unchanged.

## Evidence Audit Trail feature

- [x] Add cutoff-safe backend builder with real source IDs, exact fields, and decision impact.
- [x] Add `GET /evidence/<case_id>` API endpoint.
- [x] Add `Evidence Audit Trail` button inside the existing Feature Buttons section on all six templates.
- [x] Add dedicated audit panel with summary, evidence table, and row-click detail drawer.
- [x] Mark pending/late/ineligible evidence as excluded and show fresh-client next-test guidance.
- [x] Add `code/evidence_audit_selftest.py` and verify 15/15 checks.
- [x] Verify `output.csv` schema remains unchanged.

## Local launcher

- [x] Add `START_CAMPAIGN_PILOT.bat` to start the API, UI server, and connected dashboard.

## Full frontend test and missing controls

- [x] Test both connected dashboards against real backend data.
- [x] Remove numeric navigation prefixes and raw metric labels from visible text.
- [x] Fix exact case-ID search.
- [x] Add Previous case and Next case controls.
- [x] Add Refresh checks control using `/selfcheck` and `/evaluation`.
- [x] Add Download output, Download code, and Download transcript controls.
- [x] Add allowlisted `GET /artifacts/<name>` endpoint.
- [x] Verify traversal rejection and artifact downloads.
- [x] Regenerate the 500-row `output.csv` after browser run tests.
- [x] Add `code/ui_language_test.py` and `code/ui_buttons_test.py`.

## Real-data reconciliation

- [x] Add `code/verify_real_ui_data.py`.
- [x] Recompute performance totals from raw SQLite records.
- [x] Verify every audit source ID exists in the supplied data.
- [x] Fix secondary-rate weighting bug found by the checker.
- [x] Confirm 16/16 reconciliation checks pass.
- [x] Verify corrected values in the live browser.
- [x] Add `code/verify_budget_context.py` for all 500 cases.
- [x] Verify decision budget, rollout spend, unallocated budget, and historical spend for every case.

