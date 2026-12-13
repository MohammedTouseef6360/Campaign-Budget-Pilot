# UI Templates

This folder contains seven standalone Campaign Budget Pilot templates. All files use inline CSS/JavaScript, contain no secrets, and use no external runtime assets beyond the optional Google Fonts link in the Dribbble-inspired template.

## Design-only templates

| File | Theme |
|---|---|
| `01-clean-dashboard.html` | Clean light dashboard |
| `02-dark-command.html` | Dark command center |
| `03-warm-editorial.html` | Warm editorial report |
| `04-mobile-first.html` | Mobile-first stacked cards |
| `05-high-contrast.html` | High-contrast accessibility-first |

These five templates use mock data only. They show the intended layout, theme, and information structure without calling the backend.

All six templates include a separate `Feature Buttons` section containing the `Campaign Performance` button. Clicking it opens a dedicated `Campaign Performance` panel. The five design-only templates show a safe empty-state message; the API-connected demo loads real metrics.

## API-connected demo

`06-api-connected.html` is a runnable local demo. It provides an API base URL input, health check, case list, router/objective counts, case ID entry, case summary, and a detailed plan view with allocations, unallocated budget, decision metrics, evidence, comparisons, creative recommendations, and rationale.

It calls `/health`, `/cases`, `/usecases`, `/summary/<case_id>`, `/performance/<case_id>`, `/evidence/<case_id>`, and `/plan/<case_id>` using `fetch()`. The Campaign Performance panel shows overall and per-ad/per-scope impressions, clicks, CTR, spend, outcomes, primary metric, secondary safety metric, data status, and next-test guidance. The Evidence Audit Trail panel shows real source records, cutoff status, decision impact, and a row-click detail drawer. Start the API with:

```bash
py code/app_backend.py --host 127.0.0.1 --port 8765
```

Then open `06-api-connected.html` in a browser. The API's CORS headers allow the local page to connect.

## Dribbble-inspired connected template

`07-dribbble-connected.html` is a second real API-connected frontend with a Dribbble-inspired neumorphic design. It has:

- a configurable API base URL, health check, and real case list;
- real plan rendering from `/summary/<case_id>` and `/plan/<case_id>`;
- real run actions through `POST /run`;
- real evaluation/self-check results from `/evaluation` and `/selfcheck`;
- a separate `Feature Buttons` section with both `Campaign Performance` and `Evidence Audit Trail`;
- live performance data from `/performance/<case_id>`;
- live evidence audit rows and exact-record drawer from `/evidence/<case_id>`.

It was connected with Codex CLI and verified in the browser against the local backend: 500 cases loaded, `case_36` selected, sample run returned 37 rows, and full run restored 500 rows.
