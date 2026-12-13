# Campaign Budget Pilot

Backend solution and local API demo for the HackerRank Orchestrate December 2026 challenge, **Are the Campaigns Working?**

This repository contains the decision engine, evaluator, JSON API, local API-connected demo, audit and trace reports, generated submission artifacts, and design notes.

---

## 1. What this project does

The challenge asks for one campaign plan per marketing request. Each plan recommends:

- which ad variants to fund,
- where to run them,
- how to split the budget,
- what evidence supports the decision,
- what creative edit or future test is worth considering,
- what spending should stay unallocated.

The agent reads the provided CSV and SQLite files, classifies the request, builds eligible ad/scope options, applies client limits, allocates budget, validates the row, and writes `output.csv`.

The system is deliberately built as a careful decision tool, not a chatbot guesser:

```text
AI reads and explains.
Code calculates, filters, validates, and writes.
```

---

## 2. Current status

- Scored output: **500 rows**
- Worked sample allocation match: **37/37**
- Local evaluator summary: **0 review cases**
- Local evaluator errors: **0 budget, 0 cap, 0 eligibility, 0 funded-limit failures**
- Backend API: implemented and tested, including Campaign Performance, Evidence Audit Trail, and artifact downloads
- Self-check: `py code/selftest.py`
- Campaign Performance self-check: `py code/performance_selftest.py`
- Codex verification: `CODEX_VERIFICATION.md` — final verdict **PASS**
- UI controls: real-data case navigation, refresh checks, and artifact downloads verified in browser
- No mock data in the connected dashboards
- Hidden HackerRank scores: **unknown until official evaluation**

---

## 3. Repository map

| Path | Purpose |
|---|---|
| `code/` | Python backend, evaluator, CLI, API, and self-check |
| `dataset/` | Provided challenge data and campaign briefs |
| `ui-templates/` | Five design templates plus two API-connected browser demos |
| `agent-trace/` | Staged coding-agent traces |
| `output.csv` | Generated 500-row predictions |
| `code.zip` | Submission code archive |
| `chat_transcript.zip` | `log.txt` plus `agent-trace.zip` |
| `HACKATHON_NOTES.md` | Main working notes and full build record |
| `BACKEND_FEATURE_MAP.md` | Backend feature-by-feature design map |
| `USE_CASE_MAP.md` | Every worked case and all 500 scored case IDs by label |
| `FRONTEND_FEATURE_MAP.md` | Future frontend feature plan |
| `INTERVIEW_PREP.md` | 30-minute AI interview preparation |
| `CODEX_VERIFICATION.md` | Codex verification report |
| `TODO.md` | Completed work and remaining manual steps |
| `APP_BACKEND.md` | API endpoints and usage |
| `log.txt` | Append-only development transcript |

---

## 4. Architecture

The implemented workflow is:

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
  -> output.csv or JSON API response
```

The evaluator and self-check sit beside the chain and verify the output after generation.

### Core modules

| File | Role |
|---|---|
| `code/config.py` | Paths and exact output columns |
| `code/data_layer.py` | CSV/SQLite loading and case assembly |
| `code/case_router.py` | Case-type classification |
| `code/request_features.py` | Test cost and timing extraction |
| `code/campaign_performance.py` | Cutoff-safe performance totals and ad/scope breakdown |
| `code/performance_selftest.py` | Performance calculator self-check |
| `code/evidence_audit.py` | Traceable evidence rows with cutoff checks and decision impact |
| `code/evidence_audit_selftest.py` | Evidence Audit Trail self-check |
| `code/decision_engine.py` | Options, scoring, allocation, comparisons, evidence, rationale |
| `code/evaluator.py` | Final gate and full-output evaluation |
| `code/main.py` | CLI runner |
| `code/app_backend.py` | JSON API |
| `code/selftest.py` | 37-case worked-output verification |
| `code/sample_audit.py` | Field-by-field sample reference audit |
| `code/trace_report.py` | Readable scored-case trace report |
| `code/model_client.py` | Optional cached model adapter |

---

## 5. Case types handled

The router labels each request into one of these families:

- `cost_per_outcome`
- `net_value`
- `block_outcomes`
- `ab_test`
- `pending_evidence`
- `eligibility_trap`
- `creative_test_only`
- `standard_allocation`

Each family changes how evidence is interpreted, but all money decisions go through the same cap, eligibility, cutoff, and final-gate logic.

---

## 6. Allocation rules

- Use full caps, not arbitrary partial spend.
- Default to one funded ad per scope.
- Hard ad caps are explicit booking slots.
- Explicit two-booking cases can fill the second booking with the remaining budget.
- Explicit top-up cases can reuse remaining room in a scope.
- Unsupported spending stays unallocated.
- Proposed test costs are never counted in `unallocated_budget_usd`.

---

## 7. A/B comparison support

The backend:

- reads `ab_tests.sqlite`,
- filters records to case delivery IDs,
- ignores records reported after `as_of`,
- groups by `comparison_id`,
- reports both arms,
- computes outcome count, spend, cost per outcome, secondary metric value, and limit status,
- extracts varied and held-fixed elements,
- adds proposed tests when the request asks for one,
- includes estimated test cost, room, shortfall, and timing when the request states them.

---

## 8. Evaluation

Run:

```bash
py code/main.py --evaluate
```

Reports are written to:

```text
code/evaluation/evaluation.md
code/evaluation/usage_report.md
code/evaluation/sample_field_audit.md
code/evaluation/trace_report.md
```

`py code/main.py --audit` writes only the sample audit; `py code/main.py --trace` writes only scored traces. Evaluation also refreshes both reports.

The evaluator checks:

- exact header,
- 500 case coverage,
- valid JSON arrays,
- budget reconciliation,
- eligible scopes,
- scope/ad caps using cutoff-aware records,
- funded secondary-limit failures.

---

## 9. Quick start

From the repository root:

```bash
# Generate the 37-sample check output
py code/main.py --sample

# Generate the full 500-row submission
py code/main.py

# Run evaluator
py code/main.py --evaluate

# Verify worked sample allocations
py code/selftest.py

# Verify Campaign Performance calculations
py code/performance_selftest.py

# Verify the Evidence Audit Trail
py code/evidence_audit_selftest.py
```

The generated full submission is written to `output.csv`.

---

## 10. JSON API

Start the backend:

```bash
py code/app_backend.py --host 127.0.0.1 --port 8765
```

Endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/cases?limit=50` | List case IDs |
| GET | `/cases?router=<label>&limit=50` | Filter case IDs by router label |
| GET | `/summary/<case_id>` | Request metadata and router label |
| GET | `/evidence/<case_id>` | Evidence Audit Trail with source records and cutoff results |
| GET | `/performance/<case_id>` | Campaign Performance summary and ad/scope breakdown |
| GET | `/usecases` | Counts by router and objective |
| GET | `/evaluation` | Evaluation summary and report availability |
| GET | `/selfcheck` | Run the sample self-check in memory |
| GET | `/plan/<case_id>` | One validated campaign plan |
| POST | `/run` | Regenerate sample or full output |

`POST /run` body:

```json
{"sample": false}
```

All API responses support browser CORS (`*` origin; `GET, POST, OPTIONS`; `Content-Type, Accept`). Preflight requests receive `204` from `OPTIONS`.

---

## 11. Output schema

`output.csv` columns, in exact order:

```text
case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale
```

Each `_json` column is a JSON array of objects. Empty arrays use `[]`.

---

## 12. Safety and reproducibility

- No API key is stored in the repository.
- Model calls are opt-in through `model_client.py`.
- The default run is offline and deterministic.
- Generated output is never hand-patched; fixes are made in code and rerun.
- Secret-like strings are checked before packaging and before GitHub push.
- Local caches, virtual environments, keys, and auth files are excluded by `.gitignore`.

---

## 13. API-connected demo

Open `ui-templates/06-api-connected.html` in a browser, enter the backend base URL, and select **Check connection**. The page uses `/health`, `/cases`, `/summary/<case_id>`, `/plan/<case_id>`, and `/usecases`. Start the local API first; browser CORS is enabled. It has inline CSS/JS and uses no external assets or browser storage.

GitHub Actions runs compileall, the self-test, sample audit, full output generation, and evaluation on push and pull requests using Python 3.11.

## 14. UI design templates

`ui-templates/06-api-connected.html` is the standalone API-connected demo. See `ui-templates/README.md` and `FRONTEND_FEATURE_MAP.md` for details.

---

## 14. Documentation index

- `HACKATHON_NOTES.md` — full working record
- `BACKEND_FEATURE_MAP.md` — backend features and connections
- `USE_CASE_MAP.md` — all cases and expected patterns
- `FRONTEND_FEATURE_MAP.md` — future frontend features
- `INTERVIEW_PREP.md` — interview answers
- `CODEX_VERIFICATION.md` — independent verification record
- `APP_BACKEND.md` — API reference
- `TODO.md` — completion checklist

---

## 15. Final submission files

Upload these three files to HackerRank:

```text
code.zip
output.csv
chat_transcript.zip
```

The live challenge URL is:

```text
https://www.hackerrank.com/contests/hackerrank-orchestrate-december26/challenges/are-the-campaigns-working
```

---

## 16. Honest limitations

- Hidden HackerRank scoring details are not public.
- The current UI files are design templates, not a connected frontend.
- Rust was checked but unavailable in the build environment; the backend uses Python standard library.
- Codex CLI was used for bounded verification and template generation; the main backend was completed directly in the working environment.
- Local validation is strong but does not guarantee an official score.

---

## 17. Design principle

The system is built around one rule:

> The agent may understand messy language and creative evidence, but code must own every number, limit, cap, cutoff, and final output field.
