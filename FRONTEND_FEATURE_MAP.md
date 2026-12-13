# Frontend Feature Map

This document describes client-side features for Campaign Budget Pilot, including the implemented local demo. It is separate from `BACKEND_FEATURE_MAP.md`, which stays backend-only.

## Implemented standalone API demo

`ui-templates/06-api-connected.html` is a self-contained browser client with a base URL field, health check, case list, router/objective counts, case summary and ID input, and plan panels for allocations, unallocated budget, metrics, evidence, comparisons, creative recommendations, and rationale. It uses `fetch()` for `/health`, `/cases`, `/summary/<case_id>`, `/plan/<case_id>`, and `/usecases`. It has inline styles and script, no external assets, and no local storage. The API enables CORS for browser requests.

The frontend should be a thin layer over the JSON API. It should not recompute allocations, limits, or scores. The backend remains the source of truth.

## 1. Service health panel

- **Purpose:** Show whether the backend is available.
- **Backend connection:** `GET /health`
- **Expected response:** `{"status":"ok","service":"campaign-budget-pilot"}`
- **What it should show:**
  - connected
  - disconnected
  - backend service name
  - last checked time
- **Behavior:**
  - Check on load.
  - Recheck when the user retries a connection.
  - Disable plan/run actions when disconnected.

## 2. Case list

- **Purpose:** Load and browse available `case_id` values.
- **Backend connection:** `GET /cases?limit=50` or `GET /cases?router=<label>&limit=50`
- **Expected response:** total count after filtering plus a list of case IDs.
- **What it should show:**
  - total case count
  - case IDs
  - optional search/filter by case ID
  - router-label filter using the available router endpoint
- **Behavior:**
  - Load a default batch of 50 cases.
  - Allow increasing the limit or paging if the backend is extended.
  - Selecting a case loads its plan.

## 3. Case summary

- **Purpose:** Load request metadata and router label before requesting a full plan.
- **Backend connection:** `GET /summary/<case_id>`
- **Expected response:** `case_id`, `campaign_id`, `objective`, secondary metric fields, budget, cutoff, deadline, success event, router label, and router reason.
- **What it should show:**
  - client objective
  - secondary metric and limit
  - budget and cutoff date
  - router label and why it was selected
- **Behavior:**
  - Use this endpoint for case-list previews.
  - Do not infer the router label from wording in the client.

## 4. Use-case distribution

- **Purpose:** Show total case counts by router label and objective.
- **Backend connection:** `GET /usecases`
- **Expected response:** total cases, counts by router, and counts by objective.
- **What it should show:**
  - number of scored cases
  - router-label totals
  - objective totals
- **Behavior:**
  - Treat these counts as backend metadata.
  - Do not recompute router labels from the client side.

## 5. Case selector

- **Purpose:** Choose one case to inspect.
- **Backend connection:** `GET /plan/<case_id>`
- **Expected input:** a valid case ID from the case list.
- **What it should show:**
  - current case ID
  - previous/next case navigation
  - direct case ID entry
- **Behavior:**
  - Load the selected plan from the backend.
  - Show a not-found state when the backend returns 404.
  - Show the backend error message when the final gate fails.

## 6. Plan summary

- **Purpose:** Give a fast overview of the recommendation.
- **Data source:** `GET /plan/<case_id>`
- **Fields used:**
  - `case_id`
  - `allocations_json`
  - `unallocated_budget_usd`
  - `rationale`
- **What it should show:**
  - total allocated money
  - unallocated money
  - number of funded placements
  - short rationale
  - budget reconciliation status
- **Behavior:**
  - Recalculate display totals from `allocations_json` only for presentation.
  - Do not change the backend’s unallocated value.
  - Highlight when allocation plus unallocated equals the case budget.

## 7. Allocation table

- **Purpose:** Show exactly which ad and scope are funded.
- **Data source:** `allocations_json`
- **Fields per row:**
  - `ad_variant_id`
  - `scope.scope_id`
  - `scope` details such as country, platform, placement, and audience if present
  - `allocation_usd`
- **What it should support:**
  - sort by ad ID, scope ID, or amount
  - show one row per funded placement
  - show a clear empty state when no money is allocated
- **Behavior:**
  - Treat the backend allocation list as final.
  - Do not allow manual editing unless a future backend write API exists.

## 8. Decision metrics view

- **Purpose:** Explain why options were ranked.
- **Data source:** `decision_metrics_json`
- **Fields commonly present:**
  - `ad_variant_id`
  - `scope`
  - `spend_usd`
  - `qualifying_outcomes`
  - `primary`
  - `secondary`
  - `meets_limit`
- **What it should show:**
  - candidate ad and scope
  - primary metric value
  - secondary metric value
  - pass/fail against the client limit
  - which funded options passed
- **Behavior:**
  - Visually separate funded and unfunded candidates.
  - Do not hide failed candidates; they explain why alternatives were rejected.

## 9. Evidence reference view

- **Purpose:** Show the proof behind the plan.
- **Data source:** `evidence_refs_json`
- **Fields commonly present:**
  - `source_id`
  - `detail`
  - `supports`
- **What it should show:**
  - evidence IDs
  - what each source supports
  - links to campaign briefs, reports, comparisons, or creatives when available
- **Behavior:**
  - Keep evidence readable without requiring interpretation.
  - Show an empty state only when the backend returns an empty array.

## 10. Comparison view

- **Purpose:** Explain completed A/B tests and proposed future tests.
- **Data source:** `comparisons_json`
- **What it should show:**
  - completed comparison vs proposed comparison
  - arms
  - what changed
  - what stayed fixed
  - primary and secondary movement
  - estimated cost and timing when present
- **Behavior:**
  - Do not turn proposed tests into current allocations.
  - Keep proposed tests visually separate from completed evidence.

## 11. Creative recommendation view

- **Purpose:** Explain keep/edit/make guidance.
- **Data source:** `creative_recommendations_json`
- **What it should show:**
  - recommendation type
  - ad variant
  - creative element
  - exact copy line, image detail, or video timestamp
  - reason
- **Behavior:**
  - Render timestamp ranges clearly.
  - Do not infer missing creative details.

## 12. Rationale panel

- **Purpose:** Present the backend explanation in plain language.
- **Data source:** `rationale`
- **What it should show:**
  - why the selected ads were funded
  - why money was left unallocated
  - how the plan respects the secondary limit
  - how pending or ineligible evidence was handled
- **Behavior:**
  - Display backend text as-is.
  - Do not rewrite or summarize it in a way that changes facts.

## 13. Full-run control

- **Purpose:** Regenerate `output.csv` through the backend.
- **Backend connection:** `POST /run`
- **Request body:**
  - `{"sample":true}` for 37 sample rows
  - `{"sample":false}` for 500 scored rows
- **Expected response:**
  - `rows`
  - `path`
- **What it should show:**
  - run status
  - number of rows written
  - output path
  - success or error message
- **Behavior:**
  - Confirm before a full run because it overwrites `output.csv`.
  - Disable duplicate run actions while a run is in progress.

## 14. Evaluation report view

- **Purpose:** Show backend validation results.
- **Data source:** `GET /evaluation`, backed by generated files from `code/main.py --evaluate`
- **Files:**
  - `code/evaluation/evaluation.md`
  - `code/evaluation/usage_report.md`
- **What it should show:**
  - review case count
  - budget errors
  - cap errors
  - eligibility errors
  - funded limit failures
  - token and cost report
- **Behavior:**
  - Treat this as read-only reporting.
  - Do not modify evaluation verdicts from the client side.

## 15. Self-check status

- **Purpose:** Show whether the current backend still matches the worked cases.
- **Backend connection:** `GET /selfcheck`
- **Expected result:**
  - `37/37 exact allocation matches`
  - pass or fail
- **What it should show:**
  - last self-check result
  - exact match count
  - failure list if any
- **Behavior:**
  - Do not claim 37/37 unless the backend script actually returned it.

## 16. Error and empty states

- **Purpose:** Keep the client predictable when data is missing or invalid.
- **States to support:**
  - backend offline
  - case not found
  - invalid case ID
  - empty allocations
  - empty comparisons
  - empty creative recommendations
  - gate failure
  - run failure
  - malformed JSON from backend
- **Behavior:**
  - Show the backend error text when safe.
  - Never invent missing plan values.
  - Never fill empty arrays with placeholder decisions.

## 17. Export and download actions

- **Purpose:** Provide access to generated artifacts.
- **Files:**
  - `output.csv`
  - `code.zip`
  - `chat_transcript.zip`
- **Backend connection:** current API does not expose downloads; add a file-serving endpoint or serve static files separately.
- **Behavior:**
  - Only offer a file after confirming it exists.
  - Do not generate files on the client side.

## 18. Safety rules for frontend design

- The frontend must never compute final allocations.
- The frontend must never override backend limits, caps, eligibility, or cutoff rules.
- The frontend should treat these backend fields as authoritative:
  - `allocations_json`
  - `unallocated_budget_usd`
  - `decision_metrics_json`
  - `comparisons_json`
  - `creative_recommendations_json`
  - `evidence_refs_json`
  - `rationale`
- Any future write action needs a matching backend endpoint and validation gate.

## 19. Main connection flow

```text
Health check
  -> Case list
  -> Case selected
  -> Plan request
  -> Plan summary + allocations + metrics + evidence + comparisons + creatives + rationale
  -> Optional full run
  -> Evaluation report
```

## 20. Future extension points

- Router-label filtering is available through `GET /cases?router=<label>`, `GET /summary/<case_id>`, and `GET /usecases`.
- Add a cached plan endpoint for faster repeated inspection.
- Add an endpoint that serves evaluation reports as JSON.
- Add authentication only if the service is exposed beyond the local machine.
- CORS is implemented for the local demo. Add authentication before exposing the service beyond a trusted local environment.

## 21. Feature Buttons section

- **Purpose:** Provide standalone tools in a visually distinct section, separate from the main navigation/tabs and from plan, evidence, creative, or comparison controls.
- **Placement:** A dedicated section labelled `Feature Buttons`, placed after the main dashboard panels.
- **Button:** `Campaign Performance`.
- **Behavior:** Clicking the button opens the dedicated Campaign Performance panel; clicking again hides it.
- **Rule:** Do not mix this button into existing plan/evidence/creative/comparison controls.

## 22. Campaign Performance panel

- **Backend connection:** `GET /performance/<case_id>`
- **What it shows:**
  - overall summary: impressions, clicks, CTR, spend USD, qualifying outcomes, primary goal metric with status, secondary safety metric with operator/limit and Pass/Fail status, and data status;
  - per-ad/per-scope rows with the same metrics and evidence IDs;
  - `Confirmed (as of <date>)` when settled records are visible by the request cutoff;
  - `No confirmed data yet` plus recommended next test and decision rule when no reliable history exists;
  - `Unavailable` for missing or pending values instead of guessed numbers.
- **Behavior:** Use the backend response as the only source of performance numbers. The frontend must not recalculate eligibility, caps, cutoffs, or final metrics.

## 23. Evidence Audit Trail

- **Placement:** The `Evidence Audit Trail` button lives inside the existing separate `Feature Buttons` section, next to `Campaign Performance`. It is not part of the main navigation or plan/evidence/creative/comparison controls.
- **Backend connection:** `GET /evidence/<case_id>`
- **Summary header:** campaign/case name, client goal, secondary safety limit, `as_of` cutoff, decision status, included/excluded counts, and unallocated budget.
- **Evidence table:** source ID, source type, what it supports, metric/value used, cutoff check, linked ad/scope, and decision impact.
- **Detail drawer:** clicking a row reveals the exact source record fields, `as_of` rule result, and how the evidence funded, capped, blocked, or left a decision unallocated. Creative records show copy lines, image paths, or video timestamps when present.
- **Safety:** pending, late, ineligible, or blocked evidence is marked `Excluded`; fresh clients show `No confirmed safe evidence yet` and recommended next evidence/test.
- **Behavior:** The frontend must not invent evidence, recalculate cutoff rules, or override backend decision impact.

## 24. Missing controls added after verification

- **Previous case / Next case:** Move through the case IDs returned by `GET /cases` and load the selected plan through `/summary/<case_id>` and `/plan/<case_id>`.
- **Refresh checks:** Reload real results from `GET /selfcheck` and `GET /evaluation`.
- **Download output / Download code / Download transcript:** Call `GET /artifacts/<name>` for the three real submission files. The backend uses an allowlist and rejects traversal.
- **Rule:** These controls never generate files or values in the browser. They only move through backend-provided case IDs or download backend-provided files.

## UI design templates

The standalone connected demos are `ui-templates/06-api-connected.html` and `ui-templates/07-dribbble-connected.html`; their endpoint and dependency details are in `ui-templates/README.md`. All seven templates include the separate `Feature Buttons` section, the `Campaign Performance` button, and the `Evidence Audit Trail` button.
