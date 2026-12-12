# App Backend

A small backend API is included for the Campaign Budget Pilot agent. It has no frontend and no external dependencies.

## Run

From the repository root:

```bash
py code/app_backend.py --host 127.0.0.1 --port 8765
```

## Endpoints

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
