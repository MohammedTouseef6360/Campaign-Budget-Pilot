# UI Templates

This folder contains six standalone Campaign Budget Pilot templates. All files use inline CSS/JavaScript, contain no secrets, and use no external assets.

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
