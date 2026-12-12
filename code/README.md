# Campaign Budget Pilot — December 2026

Backend-only solution for the HackerRank Orchestrate December challenge.

## What it does

The agent reads each marketing request, classifies the case type, gathers evidence from the supplied CSV/SQLite/media files, ranks eligible ad and scope options, allocates budget up to allowed caps, validates every row, and writes `output.csv`.

The architecture is:

```text
Request Reader → Evidence Ledger → Case Router → Case Playbook → Cap-aware Allocator → Final Gate → output.csv
```

## Case router

`code/case_router.py` labels each request as one of:

- `ab_test`
- `pending_evidence`
- `eligibility_trap`
- `net_value`
- `block_outcomes`
- `creative_test_only`
- `standard_allocation`

The label drives the rationale and comparison/creative handling. It is deterministic and does not use case IDs.

## Model use

`code/model_client.py` is opt-in. External model calls happen only when:

- `ORCHESTRATE_USE_MODEL=1`
- an API key is available in `OPENAI_API_KEY` or `CODEX_API_KEY`
- `ORCHESTRATE_MODEL` is set to an exact model ID

Every call is cached. If the model is unavailable, the deterministic fallback is used. The model never changes money numbers, eligibility, caps, limits, or the final gate.

## Setup

Python 3.11+ is recommended. The solution uses the Python standard library.

From the repository root:

```bash
py code/main.py --sample
py code/main.py
py code/main.py --evaluate
py code/selftest.py
```

`py code/main.py` writes `output.csv` at the repository root. `py code/selftest.py` builds the 37 sample plans in memory, checks the output contract, and verifies that allocations match `dataset/sample_output.csv` exactly.

## Evaluation

`code/evaluator.py` checks:

- exact output header
- 500 case coverage
- JSON arrays in all `_json` columns
- budget reconciliation
- eligible scopes
- scope and ad caps
- funded secondary-limit failures
- non-empty evidence and rationale

Reports are written to:

```text
code/evaluation/evaluation.md
code/evaluation/usage_report.md
```

## App backend

`code/app_backend.py` starts a no-dependency JSON API:

```bash
py code/app_backend.py --host 127.0.0.1 --port 8765
```

Endpoints:

- `GET /health`
- `GET /cases?limit=50`
- `GET /cases?router=<label>&limit=50`
- `GET /summary/<case_id>`
- `GET /evidence/<case_id>`
- `GET /performance/<case_id>`
- `GET /usecases`
- `GET /evaluation`
- `GET /selfcheck`
- `GET /plan/<case_id>`
- `POST /run` with `{"sample":true}` or `{"sample":false}`

The backend uses the same plan builder and final gate as the CLI. It does not call external model APIs.

## Notes on comparisons and creatives

Completed A/B records are grouped by `comparison_id` and summarized with both arms, varied elements, held-fixed conditions, and a finding. Proposed tests are added when the request asks for a future test. Video recommendations use `video_segment_metrics.sqlite` and cite timestamp ranges.

## Nondeterminism

The default run is deterministic. If model rewriting is enabled, results are cached by prompt and model ID; the deterministic gate still controls the final output.

## Reference documents

- `BACKEND_FEATURE_MAP.md` explains every backend feature and how the features connect.
- `USE_CASE_MAP.md` indexes all worked cases, all scored cases, router labels, and maintenance rules.
- `FRONTEND_FEATURE_MAP.md` is the future client-side design document and connects to the JSON backend.
- `INTERVIEW_PREP.md` contains truthful 30-minute interview notes and likely answers.
