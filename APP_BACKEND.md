# App Backend

A small backend API is included for the Campaign Budget Pilot agent, along with a standalone browser demo and no external runtime dependencies.

## Run

From the repository root:

```bash
py code/app_backend.py --host 127.0.0.1 --port 8765
```

## Endpoints

### Browser access (CORS)

JSON responses include `Access-Control-Allow-Origin: *`, methods `GET, POST, OPTIONS`, and headers `Content-Type, Accept`. `OPTIONS` preflight requests return `204`. This supports the local standalone page in `ui-templates/06-api-connected.html`; keep the service bound to localhost for local use.

### `GET /health`

Returns service health.

```json
{"status":"ok","service":"campaign-budget-pilot"}
```

### `GET /cases?limit=50`

Returns the first scored case IDs.

### `GET /cases?router=<label>&limit=50`

Returns case IDs filtered by router label, such as `ab_test` or `net_value`.

### `GET /summary/<case_id>`

Returns request metadata and router label for one case.

### `GET /evidence/<case_id>`

Returns a traceable Evidence Audit Trail for one case.

- `summary` includes case/campaign name, client goal, secondary safety limit, `as_of`, decision status, included/excluded counts, and unallocated budget.
- `rows` includes source ID, source type, plain-language support, metric/value used, cutoff status and reason, decision impact, linked ad/scope, exact source record fields, and the `as_of` rule result.
- `next_test` gives the recommended evidence/test for fresh or pending-data cases.
- Included evidence is settled and visible by the request cutoff; pending, late, ineligible, or blocked records are marked `Excluded`.
- The endpoint is read-only and does not change `output.csv`.

### `GET /performance/<case_id>`

Returns cutoff-safe Campaign Performance data for one case.

- `data_status` is `Confirmed (as of <date>)` or `No confirmed data yet`.
- `summary` contains impressions, clicks, CTR, historical observed spend from source records, qualifying outcomes, primary goal metric with status, and secondary safety metric with operator, limit, and Pass/Fail status.
- `budget_context` separates the new `decision_budget_usd`, the `recommended_rollout_spend_usd` read from the submitted allocation, the unallocated amount, and the historical observed spend from evidence records. This prevents past delivery spend from being mistaken for money spent from the new budget.
- `rows` contains the same fields per ad and scope, plus evidence IDs and scope cap.
- `next_test` gives the recommended test and the result that would justify spending.
- Values come only from eligible scopes and records visible and settled by the request `as_of` cutoff. Missing or pending values are `Unavailable`; they are never guessed.
- The overall secondary rate is weighted by summed numerator and denominator counts, so it reconciles with the raw safety reports.

### `GET /usecases`

Returns total case counts by router label and objective.

### `GET /evaluation`

Returns the current evaluation summary and report availability.

### `GET /selfcheck`

Runs the sample self-check in memory and returns checked count, exact allocation matches, and failures.

### `GET /plan/<case_id>`

Builds and returns one validated campaign plan, for example:

```text
GET /plan/case_36
```

### `GET /artifacts/<name>`

Returns a real submission file for the local frontend.

- Allowed names: `output.csv`, `code.zip`, `chat_transcript.zip`
- Unknown names and path traversal return JSON 404.
- Responses use `Content-Disposition: attachment` and CORS headers.
- The frontend download buttons call this endpoint; no file is generated in the browser.

### `POST /run`

Runs the backend and writes `output.csv`.

Sample run:

```json
{"sample":true}
```

Full scored run:

```json
{"sample":false}
```

Response:

```json
{"rows":500,"path":"F:\\...\\output.csv"}
```

## Safety

- The backend uses the same final gate as the CLI.
- It does not call external model APIs.
- It does not read or display secrets.
- It returns one plan or writes the full output file only when requested.

## Reports and CLI

`py code/main.py --evaluate` writes evaluation, usage, sample field audit, and scored trace reports. Use `--audit` or `--trace` to write just that report. The sample audit builds all 37 plans in memory and reads the worked reference; it does not write `output.csv`.

The standalone API demo calls `/health`, `/cases`, `/summary/<case_id>`, `/plan/<case_id>`, and `/usecases`. Start the API above, then open `ui-templates/06-api-connected.html` and set the base URL.

## Continuous integration

`.github/workflows/ci.yml` runs compileall, selftest, sample audit, full output generation, and evaluation on pushes and pull requests with Python 3.11. It requires no secrets.
