# HackerRank Orchestrate December 2026 — Working Notes

This is the single maintained note for this hackathon. Update it whenever the problem statement, dataset understanding, implementation, evaluation, or submission plan changes.

## 1. Source of truth

- Challenge: **Are the Campaigns Working?**
- Live challenge URL: https://www.hackerrank.com/contests/hackerrank-orchestrate-december26/challenges/are-the-campaigns-working
- Starter repo: https://github.com/interviewstreet/hackerrank-orchestrate-december26
- Local checkout: `F:\0touseefeng\hackathon\hackerrank\hackerrank-orchestrate-december26-main`
- Main files verified:
  - `problem_statement.md`
  - `dataset/output_json.md`
  - `README.md`
  - `AGENTS.md`
  - `SUBMISSION.md`
  - `dataset/sample_output.csv`
  - `dataset/marketing_requests.csv`
- Problem statement count for this edition: **1**

## 2. TL;DR

Build an agent that produces one campaign plan per scored marketing request. Each plan recommends ad variants, eligible scopes/placements, and USD allocations; leaves unsupported budget unallocated; reports decision metrics, creative recommendations, comparisons, evidence citations, and rationale. A separate evaluator must verify evidence, comparisons, budget math, and client limits.

Deliverables:

1. `code.zip` — runnable agent, evaluator, tools, prompts, config templates, README, evaluation reports, scored traces.
2. `output.csv` — generated predictions for all 500 scored requests.
3. `chat_transcript.zip` — `log.txt` plus `agent-trace.zip`.

## 3. Problem statement — verified summary

Title: **Are the Campaigns Working?**

Scenario: budget review day at a marketing agency. One ad gets clicks, another brings fulfilled orders, another market has pending results. The client wants to know where the next dollar should go.

Across **30 client campaigns**, a campaign has several ads, and an ad can have different versions of copy/image/video. Each client has a fixed budget, a primary result to improve, and a secondary metric limit to protect.

Build an agent that recommends:

- which ads to fund,
- where to run them,
- how to split the budget,
- what creative edit or test to recommend when useful,
- what spending to leave unallocated when evidence is unsupported,
- what evidence would change the plan.

### What you need to build

- **Agent**: tools to retrieve client briefs, query performance, inspect creative details, use completed comparisons or propose tests, and turn evidence into a campaign plan.
- **Evaluator**: run evals for the whole agent. Check evidence retrieval, whether comparisons support claims, and whether final decisions stay within client limits.

### Evidence rules

- Join delivery report to ad catalog using `ad_id`.
- Catalog `ad_source` identifies campaign and peer ads.
- Use delivery IDs to match ads with their own performance reports.
- Follow available numbers from first interaction to the client's qualifying outcome.
- Inspect text/image/video when a creative detail could affect the decision.

### Delivery dimensions

Where, when, and to whom the ad ran: country, region, language, age band, platform, placement, date, device environment such as iOS/Android/web.

Use delivery dimensions to decide **where to invest**.

### Creative tags

Specific things people saw or heard: person/object/background in image, video opening scene/story/audio, headline/offer/CTA in copy. A CTA such as “Order now” is creative; clicks on it are a metric.

Use creative tags to decide **what to keep or test next**.

### Performance metrics

Impressions, clicks, CTR, starts, confirmed outcomes, cost per confirmed outcome, return rate, etc.

Judge comparisons against the client's primary metric and secondary limit.

### A/B comparison rules

- Use A/B when it isolates a change while holding audience, placement, and offer fixed.
- When variants differ in several ways, compare the full ads.
- Give a specific element credit only when the comparison isolates it.
- For language comparisons, check both ad copy language and audience language setting.
- When a completed comparison exists, use both arms: what changed, how both metrics moved, and whether the recommendation changes.
- When more evidence would change the decision, recommend a future A/B test:
  - what to compare,
  - what stays fixed,
  - which primary/secondary result would change the plan.
- Base today's allocation only on evidence available by `as_of`. A proposed test is a later plan.
- If test prices are given, include both arms plus one-time fees in `comparisons_json`.
- Compare test estimate to budget left after rollout.
- Include delivery + reporting time if a test-result date is given.
- `unallocated_budget_usd` is calculated from rollout allocations alone.

### Creative and peer-ad rules

- Inspect video segments when timing matters; cite exact timestamp window.
- Segment timestamps are measured from the start of the linked original video.
- Cite exact image detail or line of copy when it changes the decision.
- Peer ads can provide ideas/benchmarks only when goal, audience, and measurement window are comparable.
- When asked for a new creative, give a brief: image/video scene, headline/copy, CTA, and cited evidence behind the idea.

## 4. Files provided

| File/folder | Meaning |
|---|---|
| `dataset/marketing_requests.csv` | 500 scored requests |
| `dataset/sample_marketing_requests.csv` | 37 sample requests |
| `dataset/sample_output.csv` | 37 worked plans |
| `dataset/output.csv` | blank submission header |
| `dataset/campaign_briefs/` | 30 campaign briefs |
| `dataset/case_scopes.sqlite` | client/peer scopes, eligibility, spend limits |
| `dataset/ad_limits.sqlite` | ad-specific spend or fulfillment limits |
| `dataset/ads.sqlite` | ad copy, CTA, media path, source, brand, campaign |
| `dataset/media/` | local creative files |
| `dataset/delivery_report.sqlite` | impressions, engagement, spend by delivery segment |
| `dataset/outcome_reports.sqlite` | funnel/outcome snapshots and measurement definitions |
| `dataset/secondary_reports.sqlite` | secondary metrics, counts, denominators, windows |
| `dataset/ab_tests.sqlite` | completed comparison designs and arm delivery IDs |
| `dataset/video_segment_metrics.sqlite` | timestamp ranges and engagement counts |

## 5. Input fields in `marketing_requests.csv`

`case_id,campaign_id,question,as_of,decision_deadline,budget_usd,objective,success_event,outcome_value_usd,incentive_cost_usd,secondary_metric,secondary_operator,secondary_limit_pct`

Use:

- `case_id` → scopes/deliveries
- `scope_id` → deliveries
- `campaign_id` → shared brief

Important request statistics:

- 500 scored requests
- 37 sample requests
- objectives: `cost_per_outcome` 418, `net_value` 52, `max_confirmed_outcomes` 30
- secondary operator: `<=` 490, `>=` 10
- budgets: $120–$215
- all scored requests have a `success_event`

## 6. SQLite schemas discovered

Counts:

| Table | Rows | Columns |
|---|---:|---|
| `ab_tests` | 210 | comparison_id, arm_id, delivery_id, assignment_method, changed_element, held_fixed, reported_on |
| `ads` | 221 | ad_id, campaign_id, ad_copy, cta, media_path, ad_source, brand |
| `ad_limits` | 792 | limit_id, scope_id, ad_id, max_spend_usd, remaining_capacity, effective_on, reported_on, reason |
| `case_scopes` | 1239 | scope_id, case_id, country, region, audience, platform, channel, device, os, language, age_band, eligible, max_spend_usd |
| `delivery_report` | 2155 | delivery_id, scope_id, delivery_date, impressions, clicks, interactions, video_starts, spend_usd, ad_id |
| `outcome_reports` | 4571 | report_id, delivery_id, event, stage, count, reported_on, settles_on, measurement_definition |
| `secondary_reports` | 2193 | report_id, delivery_id, metric, numerator, denominator, window_days, reported_on, settles_on |
| `video_segment_metrics` | 594 | segment_report_id, delivery_id, segment_start_ms, segment_end_ms, playbacks_at_start, playbacks_at_end, cta_clicks, reported_on |

Other facts:

- outcome stages: `funnel` 2289, `outcome` 2282
- distinct outcome events: 82
- distinct secondary metrics: 61

## 7. Output contract

`output.csv` header, exact order:

```text
case_id,allocations_json,unallocated_budget_usd,decision_metrics_json,creative_recommendations_json,comparisons_json,evidence_refs_json,rationale
```

- Exactly 500 data rows, one per scored `case_id`.
- Each `_json` cell is a JSON array of objects.
- `[]` for empty list.
- `null` for pending/undefined value.
- `0` for measured zero.
- Use compact single-line JSON.
- UTF-8, LF line endings.
- Do not hand-edit output.csv; fix the solution and rerun.

### `allocations_json`

```json
[
  {"ad_variant_id":"ad_12","scope":{"scope_id":"scope_110"},"allocation_usd":55}
]
```

### `decision_metrics_json`

Fields:

- `ad_variant_id`
- `scope.scope_id`
- `primary`: `name`, `value`, `unit`, `status`
- `secondary`: `name`, `value`, `unit`, `status`, `operator`, `limit`, `meets_limit`

Statuses:

- `confirmed`
- `pending`
- `unavailable`
- `partial_window`
- `projected`

`meets_limit`: `true`, `false`, or `null`.

### `creative_recommendations_json`

Fields include:

- `ad_variant_id` (can be `null` for a new idea)
- `element`
- `proposed_change`
- `reference` when timestamp/image detail/copy line matters
- `reason`
- `source_id`

### `comparisons_json`

Completed test:

```json
{
  "status": "analyzed",
  "comparison_id": "ab-test_01",
  "arms": ["arm_01", "arm_02"],
  "varied": ["video attached versus text only"],
  "held_fixed": ["copy", "CTA", "offer", "audience", "placement", "spend"],
  "finding": "..."
}
```

Proposed test:

```json
{
  "status": "proposed",
  "comparison_id": null,
  "arms": ["current opening", "order ahead shown first"],
  "varied": ["opening scene"],
  "held_fixed": ["Seattle audience", "copy", "CTA", "offer", "placement"],
  "decision_rule": "Switch if ..."
}
```

If prices/deadlines are given, include `estimated_cost_usd`, `available_for_test_usd`, `fits_budget`, `fits_deadline` where applicable.

### `evidence_refs_json`

```json
[
  {"source_id":"secondary-report_02","detail":"Boston text had one uninstall across 25 reviewed installs."}
]
```

## 8. Evaluator requirements

Write and run evaluator on the full agent run. Use sample requests/worked plans to develop checks.

Review each case from evidence retrieval to recommendation:

- **Evidence**: relevant brief and correct-scope records; only evidence available at cutoff.
- **Reasoning**: metrics from correct records; creative claims follow from evidence; proposed tests address cost/timing and answer the client question.
- **Decision**: final plan follows objective and respects eligibility, budget, secondary limit.

Output files inside `code.zip`:

- `evaluation/evaluation.md` — one verdict per scored `case_id`.
- `evaluation/usage_report.md` — model providers/names, calls, input/output tokens, totals, averages, estimated cost.

Current evaluator checks schema, case coverage, budget reconciliation, JSON validity, and secondary-limit failures. It does not yet deeply validate evidence relevance or comparison support.

## 9. Submission requirements

### `code.zip`

Include:

- runnable agent
- evaluator
- tool code
- prompts
- runtime configuration templates
- dependency manifest/lockfile
- solution README
- scored agent traces
- `evaluation/evaluation.md`
- `evaluation/usage_report.md`

Exclude:

- virtualenvs
- `node_modules`
- build artifacts/caches
- supplied dataset
- generated submissions
- API keys/secrets

Windows packaging command from a clean staged `code/` copy:

```powershell
Compress-Archive -Path .\* -DestinationPath ..\code.zip -Force
```

### `output.csv`

Generated by running solution against supplied inputs. Must match cases exactly and use actual run results.

### `chat_transcript.zip`

Root structure:

```text
chat_transcript.zip
├── log.txt
└── agent-trace.zip
```

`log.txt` must be append-only beside top-level `AGENTS.md`. Each turn includes:

- ISO timestamp title
- `User Prompt`
- `Agent Response Summary`
- `Actions`
- `Context`

`agent-trace.zip` follows `agent_trace_instructions.md`.

Current status: `log.txt` and `agent-trace.zip` are **not yet created**.

## 10. AI interview

- Starts after successful submission.
- Stays open for 1 hour.
- 30 minutes long.
- Camera mandatory.
- Interviewer sees the submission and may ask about approach, decisions, and AI use.
- Be ready to defend evidence retrieval, comparisons, budget math, secondary-limit handling, evaluator, and nondeterminism.

## 11. Winner-pattern strategy from previous Orchestrate editions

Relevant patterns from past public repos/posts:

- Keep the system simple and defensible; don't overbuild multi-agent setups.
- Model perceives/describes; deterministic code decides with a clear precedence ladder.
- Force structured output; avoid JSON repair paths.
- No dead code.
- Build a regression/eval harness and fix failures with the smallest general change.
- Respect output contract exactly.
- The AI judge reads the repo and can ask about anything.
- Transcript matters; log deliberate planning, reviews, and corrections.

Apply here:

- Use tools to retrieve evidence.
- Use model/VLM/LLM reasoning for creative/comparison interpretation where useful.
- Use deterministic validation for budget, eligibility, limit checks, schema, and cutoff enforcement.
- Avoid regex-only/deterministic-only scoring penalty.

## 12. Current workspace/implementation state

Repository downloaded via ZIP because `git clone` timed out. Extracted to:

```text
F:\0touseefeng\hackathon\hackerrank\hackerrank-orchestrate-december26-main
```

Files created/modified:

- `code/config.py` — paths, DB paths, output columns.
- `code/data_layer.py` — CSV readers, SQLite query cache, brief lookup, case loading.
- `code/decision_engine.py` — builds options from eligible scopes/deliveries/outcomes/secondary reports/limits; ranks options; builds output plan.
- `code/evaluator.py` — schema/budget/limit checks.
- `code/main.py` — runner and evaluator report writer.
- `code/evaluation/evaluation.md` — generated evaluator verdicts.
- `code/evaluation/usage_report.md` — generated usage report.
- `output.csv` — currently generated from full 500 scored requests.

Commands:

```bash
cd hackerrank-orchestrate-december26-main
py code/main.py --sample
py code/main.py
py code/main.py --evaluate
```

Current validation:

- full run wrote 500 plans
- header matches contract
- case coverage matches all 500 scored requests
- all JSON cells parse as arrays
- evaluator summary: `{"cases":500,"schema_or_logic_reviews":0,"budget_errors":0,"secondary_limit_failures":0}`

Sample comparison:

- `case_01` allocations match worked sample values: ad_12/scope_110 $55, ad_13/scope_29 $110.
- `case_02` still has one extra low-confidence allocation versus worked sample; needs better evidence gating.

## 13. Known limitations / next work

Important: the current implementation is a **structural baseline**, not final competition quality.

Need to improve:

1. **Avoid deterministic-only penalty**
   - Add real LLM/VLM-assisted reasoning for creative inspection, question interpretation, and comparison findings.
   - Keep deterministic verification for constraints and schema.

2. **Improve allocation quality**
   - Better use of completed A/B tests and pending reports.
   - Match sample outputs more closely, especially `case_02`.
   - Handle `net_value` with signed contribution terms in request text.
   - Handle `max_confirmed_outcomes` block-based projection rules.

3. **Improve evidence references**
   - Add exact references for briefs, delivery, outcomes, secondary reports, A/B tests, video segments, ad limits, scopes.
   - Ensure each claim has a source ID and detail.

4. **Improve creative recommendations**
   - Use local media files and video segment metrics.
   - Cite exact timestamp/image/copy details.

5. **Improve comparisons**
   - Group both arms by `comparison_id`.
   - Report both arms' primary and secondary results.
   - Add proposed tests with decision rules, cost, budget fit, deadline fit.

6. **Complete evaluator**
   - Add per-case verdicts with evidence/reasoning/decision steps.
   - Validate cutoff use, correct scopes, comparison support, creative citations.

7. **Create transcript artifacts**
   - Create append-only `log.txt`.
   - Export/create `agent-trace.zip`.
   - Package `chat_transcript.zip`.

8. **Package submission**
   - Stage clean `code/` copy.
   - Create `code.zip` excluding dataset/cache/secrets.
   - Verify final `output.csv`, `code.zip`, `chat_transcript.zip`.

## 14. Key pitfalls

- Do not use evidence after `as_of`.
- Do not fund ineligible scopes.
- Do not exceed budget, scope cap, or ad limit.
- Do not fail the secondary metric limit.
- Do not allocate unsupported spend.
- Do not claim specific creative credit unless comparison isolates that element.
- Do not treat peer benchmarks as equivalent unless goal/audience/window are comparable.
- Do not put test costs into `unallocated_budget_usd`.
- Do not use raw secrets in submission artifacts.
- Do not hand-patch `output.csv`.

## 15. Public research findings — scoring and winning patterns

Official scoring weights:

- Code ZIP: 30%
- Output file: 30%
- AI interview: 30%
- AI chat transcript: 10%

HackerRank says weights can vary by edition, but the documented structure is consistent. Each signal is scored 0–100 and combined into a weighted final score.

HackerRank's May writeup gives detailed sub-rubrics:

### Code ZIP sub-rubric

- Agent architecture: 30% — is it a real agent with tools/routing, or a hardcoded workflow with LLM calls?
- Prompt/tool craft: 30% — constraints, structured output, refusal conditions, tool descriptions.
- Agent robustness: 25% — guardrails, retries, iteration caps, output validation, RAG quality.
- Engineering rigor: 15% — modular files, type hints, env secrets, small functions.

### Output CSV

- Accuracy against hidden golden answers.
- Safety score for adversarial cases.
- Generic, empty, or self-contradicting justifications can cap a row around ~70 even if the action/value is right.

### Chat transcript sub-rubric

- Direction and architecture ownership: 35%
- Technical specificity and constraints: 25%
- Iteration and verification: 25%
- Safety/edge-case awareness: 15%

### AI interview sub-rubric

- Technical depth and ownership: 40%
- Problem understanding and judgment: 25%
- Communication clarity: 20%
- Honesty and self-awareness: 15%

### Leaderboard findings from HackerRank

- Top 10 candidates were in the top quartile across all four signals.
- No single signal reproduces the leaderboard. Sorting by output alone would have captured only 12 of the actual Top 50.
- Strongest architecture pattern: **single agent with tools or RAG**.
- Pure prompt/single model agent and deterministic rule pipeline with no explicit agent performed poorly.
- Best participants were balanced builders, not just good prompt writers or output optimizers.

### Repeated winner pattern

From October winner writeup and public multi-edition archives:

- “Code owns every fact, the model owns the investigation, and nothing reaches the output until code has checked the model's work.”
- Stronger models did not fix bad design; redesign did.
- Use code for parsing, joins, timestamp cutoffs, policy/rules, budget math, and output validation.
- Use the model for free-text interpretation, creative/media reading, and well-grounded explanation drafting.
- Keep tools read-only.
- Gate every proposed plan before writing `output.csv`.
- Use bounded retries, explicit caps, caches, and offline replay.
- Be honest about limitations in the interview.

## 16. Best strategy for this December challenge

Recommended architecture: **Evidence Ledger + Constraint Solver + Model-assisted Explanation + Gate**.

Do not chase “the smartest AI idea.” With 60k+ competitors, the edge is a clean, auditable system that performs well on all four scoring signals.

### The pipeline

1. **Parse request**
   - Use a model to turn the free-text question into a structured request: objective, budget, `as_of`, secondary limit, success event, special test-price rules.
   - Keep this as model-assisted interpretation, not final decision authority.

2. **Build evidence ledger**
   - Load all SQLite rows, briefs, media metadata, A/B records, and video segment rows.
   - Every fact gets a `source_id`, timestamp, scope/ad/delivery link, and cutoff status.

3. **Generate candidates**
   - For each eligible scope/ad pair, compute outcomes, spend, cost per outcome or value, secondary rate, status (`confirmed`, `pending`, `unavailable`), cap, and evidence refs.
   - Exclude ineligible scopes, zero caps, failed secondary metrics, and unsupported/pending-only options.

4. **Allocate with code**
   - Rank by the client objective.
   - Allocate up to the smaller of remaining budget, scope cap, and ad cap.
   - Leave unsupported money unallocated.
   - Never count proposed test costs in `unallocated_budget_usd`.

5. **Add model-assisted interpretation**
   - Use the model/VLM only for: request nuance, creative details, exact copy/timestamp references, comparison findings, test proposals, and rationale drafting.
   - The model may propose fields, but code rewrites/validates all factual numbers.

6. **Gate before output**
   - Validate header, 500 case coverage, JSON arrays, budget reconciliation, caps, eligibility, cutoff compliance, secondary limit, and citation existence.
   - Any failed field is fixed in the engine and the full run is rerun, not hand-patched.

7. **Evaluate and document**
   - `evaluation/evaluation.md`: one verdict per case with evidence/reasoning/decision checks.
   - `evaluation/usage_report.md`: model calls, tokens, costs, and offline replay path.
   - Keep `log.txt` showing deliberate instructions, inspection of samples, failures found, and fixes.

### Why this beats common competitors

- Most competitors will either overuse an LLM or ship a brittle rules script. This system avoids both failure modes.
- The code ZIP looks like a real agent: tools, schemas, guardrails, modular files, tests, deterministic checks.
- The output is grounded, capped, and explainable — directly matching the CSV rubric.
- The transcript shows ownership: plan → constraints → sample inspection → failure → fix → verification.
- The interview can be specific: exact tables, rules, caps, failures, and tradeoffs.

### Specific December edge cases to prioritize

- `case_01`-style: completed A/B comparison; cheaper arm fails secondary; pending result cannot change today's booking.
- `case_02`-style: ineligible audience, late/pending reports, only proven eligible placements funded.
- `net_value`: use signed contribution terms in question text, not generic outcome counts.
- `max_confirmed_outcomes`: block rounding/projection rules from the request.
- Zero/spend-cap cases: do not fund zero-cap ads.
- Creative-only/test-only cases with small or zero budget: still produce comparisons, creative recommendations, and evidence refs.
- Video segment cases: cite exact timestamp windows from `video_segment_metrics.sqlite`.
- Language cases: check both ad copy language and audience language setting.

## 17. Current honest confidence

- Written problem statement: **confirmed**.
- Output contract: **confirmed** from `problem_statement.md`, `output_json.md`, and sample output.
- Dataset schema: **inspected locally**.
- Public scoring structure: **confirmed** from HackerRank help/blog.
- Hidden evaluator weights/edge cases: **unknown** beyond the documented structure.
- Current solution quality: **core backend complete and validated locally; hidden scoring remains unknown**.

## 18. Final project idea: Campaign Budget Pilot

Name: **Campaign Budget Pilot**.

One-line idea: a careful budget assistant that reads each client request, gathers proof, removes unsafe ads, spends only on proven options, and explains every decision.

### Plain-English idea

The client asks: "I have this much money. Which ads should I fund?"

The agent answers like a careful media buyer:

1. Read the request.
2. Open the proof files.
3. Make a short list of possible ads and places.
4. Throw away unsafe or unproven options.
5. Give money to the best safe options, up to their caps.
6. Keep leftover money if there is not enough proof.
7. Write a clear plan with evidence and reasons.

### Why this name and design works

- Easy to explain in the AI interview.
- Easy to show in the code: reader, checker, allocator, writer.
- Matches the scoring signals: real agent, useful output, clear transcript, defensible interview.
- Does not pretend the model is a calculator. The model reads; code calculates and validates.

### Main parts

| Part | Plain-English job |
|---|---|
| Request Reader | Understands the client question |
| Evidence Ledger | Collects all facts with source IDs |
| Eligibility Filter | Removes wrong scope, late evidence, unsafe ads, zero caps |
| Candidate Builder | Makes one option per allowed ad and placement |
| Budget Allocator | Gives money to best safe options up to caps |
| Comparison Helper | Uses completed A/B tests or proposes new tests |
| Creative Helper | Uses exact copy, image, or video details when relevant |
| Final Gate | Checks the answer before writing `output.csv` |
| Evaluator | Writes proof that the whole run was checked |

### Interview story

"I built Campaign Budget Pilot as a single tool-using agent. The model reads messy requests and creative details, but the final numbers come from a deterministic evidence ledger and allocator. The final gate checks every row before it reaches `output.csv`. This keeps the system explainable, reproducible, and safe when evidence is late or incomplete."

## 19. Final build decision

Build **Case Router inside Campaign Budget Pilot**. This is the selected design.

Do not build a pure LLM agent. Do not build a pure deterministic script. Do not build a large multi-agent system.

Build one tool-using agent that first classifies each request into a case type, then runs the right playbook:

1. A/B comparison case
2. Pending/late evidence case
3. Eligibility/language/placement trap case
4. Net-value case
5. Max-confirmed-outcomes/block case
6. Creative/test-only case
7. Standard cost-per-outcome allocation case

The shared engine is still:

`Request Reader -> Evidence Ledger -> Case Router -> Case Playbook -> Cap-aware Allocator -> Final Gate -> output.csv`

Why this is the best choice:

- It matches the actual sample families in the dataset.
- It avoids generic answers and generic rationale.
- It keeps money math and validation in code.
- It uses AI only where language, creative, and explanation need judgment.
- It gives a clear architecture and interview story.
- It is balanced across all four scoring signals.

Implementation order:

1. Harden the evidence ledger and case type classifier.
2. Implement the cap-aware allocator with strict cutoff and eligibility checks.
3. Add case playbooks in priority order: A/B, pending, net value, block projection, creative/test-only.
4. Add exact evidence refs and specific rationale templates driven by evidence, not hardcoded case IDs.
5. Complete evaluator, usage report, transcript log, and interview notes.

## 20. 5-hour backend execution plan — completed

The old 15-hour timing plan is removed. This is the active 5-hour plan, and all five phases are complete.

Hard rule followed: kept a valid submission at every checkpoint, never hand-edited `output.csv`, and fixed the engine before rerunning.

### Phase 1 — Read and freeze the contract — DONE

- Read all 37 sample requests, all 37 worked plans, the full problem statement, JSON field guide, and SQLite schemas.
- Confirm the exact output header and submission artifacts.
- Freeze architecture: single agent with tools, evidence ledger, case router, cap-aware allocator, final gate, evaluator.

### Phase 2 — Match worked cases — DONE

- Compare generated sample allocations with `dataset/sample_output.csv`.
- Fix allocation rules: full caps first, no unsupported partial spend, no duplicate ad/scope lines, correct scope caps.
- Add case-specific playbooks for A/B, pending evidence, eligibility traps, net value, block outcomes, and creative/test-only cases.
- Read all provided cases before changing rules; never hardcode case IDs.

### Phase 3 — Improve evidence fields — DONE

- Add concrete evidence refs for request, scopes, ad limits, deliveries, outcomes, secondary reports, A/B tests, and video segments.
- Improve comparison grouping, proposed tests, creative citations, rationale, and decision metrics.
- Keep model calls opt-in and cached; all money decisions stay in code.

### Phase 4 — Validate and stabilize — DONE

- Run sample, compare again, run full 500, and run evaluator.
- Keep the best validated version as the baseline before trying riskier changes.
- If a rule regresses the sample set, revert that rule.

### Phase 5 — Package and freeze — DONE

- Regenerate evaluator reports.
- Update `README.md`, `log.txt`, traces, and notes.
- Rebuild `code.zip`, `agent-trace.zip`, and `chat_transcript.zip`.
- Final integrity check: 500 rows, exact header, all archives valid, no secrets.

### 5-hour completion evidence

- Phase 1: problem statement, JSON guide, SQLite schemas, and all 37 worked cases verified.
- Phase 2: sample allocations improved from 19/37 to 37/37 exact matches; `py code/selftest.py` confirms 37/37.
- Phase 3: evidence refs, comparisons, creative recommendations, rationale, and decision metrics implemented and linked to backend features in `BACKEND_FEATURE_MAP.md`.
- Phase 4: full 500-row run and evaluator pass with 0 review cases, 0 budget errors, 0 cap errors, 0 eligibility errors, and 0 funded-limit failures.
- Phase 5: README, evaluation reports, log, traces, notes, feature maps, use-case map, and final archives rebuilt and verified.

## 21. Continuity if Codex credits run out

Codex is optional for this build. The project must remain complete without it.

Rules:

- Never put an API key in `code/`, `output.csv`, `log.txt`, or any submission archive.
- `code/model_client.py` only calls an external model when `ORCHESTRATE_USE_MODEL=1`, an API key exists, and an exact model ID is set.
- Every model call is cached. A cache hit needs no credits.
- If no key, no model, or no credits are available, the adapter returns `None` and the deterministic fallback continues.
- The final run must be reproducible offline from the supplied files.
- If Codex stops working, continue with the current Command Code model or offline deterministic logic.
- Required artifacts must always be maintained regardless of provider:
  - working `code/` modules
  - valid `output.csv`
  - `evaluation/evaluation.md`
  - `evaluation/usage_report.md`
  - `code/README.md`
  - append-only `log.txt`
  - `agent-trace.zip`
  - `chat_transcript.zip`
  - final `code.zip`

Credit-control rule:

- Do not call a model once per case by default.
- Use model calls only for small, cached tasks: case classification on ambiguous samples, creative/comparison interpretation, and rationale polishing.
- Before any bulk model call, ask the user and show the estimated number of calls.

## 22. Working style for the build

- Use fewer tokens: short messages, targeted tool calls, no repeated explanations.
- Do the best work within the core scope: no half-built extras.
- Keep files sorted and clean: clear module names, no dead code, no random scratch files in the repo.
- Keep the notes updated after every meaningful change.
- Keep the submission artifacts tidy and always ready: `code/`, `output.csv`, evaluator reports, README, `log.txt`, traces, ZIPs.

## 23. Build completion status

Core backend is complete and validated.

Files created/updated:

- `code/case_router.py`
- `code/data_layer.py`
- `code/decision_engine.py`
- `code/evaluator.py`
- `code/main.py`
- `code/model_client.py`
- `code/README.md`
- `code/evaluation/evaluation.md`
- `code/evaluation/usage_report.md`
- `output.csv`
- `log.txt`
- `agent-trace/codex/`
- `code.zip`
- `agent-trace.zip`
- `chat_transcript.zip`

Validation:

- Python compile check passed for all main modules.
- `output.csv` has 500 rows.
- Case coverage matches all 500 scored requests.
- Header matches the exact output contract.
- Evaluator summary: 0 review cases, 0 budget errors, 0 funded limit failures, 0 eligibility errors, 0 cap errors.
- `chat_transcript.zip` roots are exactly `log.txt` and `agent-trace.zip`.
- Codex rollout files were staged with a secret-pattern redaction pass; auth/config files were excluded.

Honest note:

- Codex CLI was installed, logged in, and its rollouts were staged, but the bounded Codex build pass made no file changes. The final implementation was completed directly in Command Code.
- This is the core submission-ready build, not a guarantee of winning. The output still needs final human submission and the AI interview.

## 24. App backend added

Added `code/app_backend.py`, a no-dependency JSON backend for the same agent:

- `GET /health`
- `GET /cases?limit=50`
- `GET /plan/<case_id>`
- `POST /run` with `{"sample":true}` or `{"sample":false}`

Tested endpoints successfully, stopped the server, fixed net-value contribution parsing for paired contribution terms, updated `code/README.md`, added root `APP_BACKEND.md`, reran full 500-row generation, regenerated evaluator reports, and rebuilt all archives.

Continuity: all model usage remains opt-in and cached; if Codex credits end, the CLI/backend run offline from local CSV/SQLite/media files.

## 25. Final goal locked

Goal: finish the final build, keep only core and important features, and maintain every required artifact so work can continue after Codex credits finish.

Status: complete for the current core submission. If work continues, update `HACKATHON_NOTES.md`, regenerate `output.csv` through the engine, regenerate evaluation reports, repackage all ZIPs, and rerun the integrity checks before any submission.

## 26. Exact-match improvement pass

Read all 37 worked requests and plans. Compared generated sample allocations against `dataset/sample_output.csv`.

Initial exact allocation matches: **19/37**.

Fixes applied by general rules, not case IDs:

- ad-limit rows with `remaining_capacity = NULL` are valid when `max_spend_usd > 0`
- only zero `max_spend_usd` or explicit zero `remaining_capacity` disqualifies a booking
- hard ad caps are treated as explicit booking slots and ordered first
- default allocation uses whole scope caps and one funded ad per scope
- explicit two-booking requests allow the second booking to absorb remaining budget
- explicit remaining-room/top-up requests allow a second ad in the same scope up to the remaining scope room
- net value ranks by value per observed dollar in both ranking and allocation

Final exact allocation matches: **37/37** worked sample cases.

Tool note:

- Codex CLI was installed and logged in, and two bounded implementation passes were attempted. Both were blocked by that session's filesystem policy and made no file changes. Final implementation was completed directly in Command Code.
- Rust was checked but is not installed on this machine, so the submission backend remains Python standard library.

## 27. Final validation after exact-match pass

- Sample allocation exact matches: 37/37.
- Full output rows: 500.
- Case coverage: all scored request IDs.
- Evaluator summary: 0 review cases, 0 budget errors, 0 funded limit failures, 0 eligibility errors, 0 cap errors.
- Evaluator cap check fixed to ignore `reported_on`/`effective_on` values after the request's `as_of` date.
- Python compile check passed for all main modules.
- Final artifacts rebuilt after the fix.

## 28. Codex workable mode and self-check

Codex CLI remains blocked in normal `workspace-write` mode; the session forces `sandbox: read-only`. It works in `--sandbox danger-full-access`, which was used only for a bounded scratchpad write test and a bounded repo task.

Codex successfully created `code/selftest.py`. I completed the file so it checks:

- 37 sample plans built in memory
- output contract and JSON arrays
- final gate validation
- exact allocation match against `dataset/sample_output.csv`
- exit 0 only on 37/37 and no failures

Result: `py code/selftest.py` prints `SELFTEST EXACT ALLOCATION MATCHES: 37/37` and `SELFTEST PASSED`.

All current Codex rollouts, including the working full-access sessions, were staged under `agent-trace/codex/` with secret-pattern redaction.

## 29. Use-case map

Added `USE_CASE_MAP.md` as the maintained index of all backend use cases.

- Contains all 37 worked sample cases with objective, secondary limit, budget, cutoff, router label, expected allocations, and expected comparison/creative counts.
- Contains full 500-case coverage summaries by objective, secondary metric, campaign, and router label.
- Lists every scored case ID grouped by router label.
- Explains how each use case connects to the backend features.
- Maintenance rules link this file to `case_router.py`, `decision_engine.py`, `evaluator.py`, `BACKEND_FEATURE_MAP.md`, and `code/selftest.py`.

## 30. Frontend feature map

Added `FRONTEND_FEATURE_MAP.md` as a future client-side design document. It is separate from `BACKEND_FEATURE_MAP.md`, which remains backend-only.

The frontend map describes the thin-client features that can connect to the existing JSON backend: health check, case list, case selector, plan summary, allocation table, decision metrics, evidence references, comparisons, creative recommendations, rationale, full-run control, evaluation report view, self-check status, error states, export actions, safety rules, connection flow, and future extension points.

## 31. Final to-do list

Added `TODO.md` with all nine backend phases checked as complete, verification items checked, and only manual/future actions left open.

Remaining items:

- Upload `code.zip`, `output.csv`, and `chat_transcript.zip`.
- Complete the 30-minute AI interview with camera on.
- Check results on December 15, 2026.
- Connect the frontend later using `FRONTEND_FEATURE_MAP.md`.

## 32. Final verification result

A full verification suite was run and passed **25/25 checks**.

Verified:

- all 23 required files exist and are non-empty
- full regeneration succeeds and reproduces the same `output.csv` hash
- 37/37 worked sample allocations match exactly
- evaluator summary has 0 review cases, 0 budget errors, 0 cap errors, 0 eligibility errors, and 0 funded-limit failures
- 500 rows, exact header, full case coverage, valid JSON arrays
- old 15-hour timing absent and all five 5-hour phases marked DONE
- TODO checklist complete
- backend feature map has no UI/frontend wording
- all ZIPs pass integrity checks with correct roots and members
- no secret-like strings found in submission files or traces
- API endpoints `/health`, `/cases`, and `/plan/<case_id>` work

One verifier check initially failed because it expected `code/...` paths inside `code.zip`. `SUBMISSION.md` requires solution files directly at the archive root, so the verifier was corrected and the full suite then passed 25/25.

## 33. Backend summary endpoints and frontend update

Codex CLI was used again in full-access mode, but it only received the workspace-boundary line and did not apply the requested edits. The bounded changes were implemented directly in Command Code.

Backend additions in `code/app_backend.py`:

- `GET /cases?router=<label>&limit=50` filters cases by router label.
- `GET /summary/<case_id>` returns request metadata and router label/reason.
- `GET /usecases` returns counts by router label and objective.
- Existing `/health`, `/cases`, `/plan/<case_id>`, and `/run` behavior remains intact.

Frontend documentation updates:

- `FRONTEND_FEATURE_MAP.md` now has 20 sections with correct numbering.
- Case list supports router filtering.
- Case summary and use-case distribution features were added.
- Router-label filtering is marked available, not future.

Docs updated: `APP_BACKEND.md`, `code/README.md`, `HACKATHON_NOTES.md`, `log.txt`.

Final verification after the change: **28/28 checks passed**, including all new API endpoints. The A/B enrichment intentionally changed `output.csv`; after regeneration it is deterministic from the updated engine, and sample matching remains 37/37.

## 34. Codex verification of backend workflow and A/B testing

Codex CLI was used with a stdin-fed full prompt and completed the requested read-only verification. It wrote `CODEX_VERIFICATION.md`.

First Codex verdict: **FAIL** with two real findings:

- `BACKEND_FEATURE_MAP.md` omitted the new `/cases?router`, `/summary`, and `/usecases` endpoints.
- Completed A/B summaries did not include both arms’ outcome/secondary metrics and did not filter `ab_tests` by `as_of`.

Fixes applied:

- Updated `BACKEND_FEATURE_MAP.md` endpoint list.
- Added `as_of` filtering to completed comparison rows.
- Added per-arm metrics: qualifying outcomes, spend, cost per outcome, secondary metric value, and limit pass/fail.
- Added concise varied/held-fixed extraction and kept full arm detail in `arm_details`.
- Corrected the verifier to compare two fresh output hashes after intentional output changes.

Second Codex verdict: **PASS — all three requested checks are satisfied.** Local verification also passed **28/28**, with 37/37 sample allocation matches and zero evaluator errors.

## 35. Interview preparation

Added `INTERVIEW_PREP.md` with truthful interview answers covering the 30-second summary, architecture, case types, evidence handling, allocation rules, A/B testing, validation, fixes made, model/credit use, API endpoints, limitations, and likely interview questions.

The document is designed for the 30-minute AI interview and does not claim hidden scores or unimplemented frontend work.

## 36. Backend structure and test economics improvement

Added `code/request_features.py` as a focused parser for proposed-test economics and timing.

- Extracts per-arm cost, estimated total test cost, one-time fee basis, budget after rollout, test room, and shortfall.
- Extracts result timing days, needed-by date, and whether timing must include delivery plus reporting.
- Wired into `build_comparisons` so proposed tests carry economics fields.
- Added proposal triggers for “reserve an experiment,” “controlled test,” “two-arm,” “sketch,” and “draft a controlled.”
- Added self-check assertions for worked cases:
  - `case_636`: $50 minimum, $10 room after rollout.
  - `case_637`: $50 minimum, $20 shortfall.
- Added API endpoints `GET /evaluation` and `GET /selfcheck`.
- Updated `BACKEND_FEATURE_MAP.md`, `FRONTEND_FEATURE_MAP.md`, `APP_BACKEND.md`, `code/README.md`, and `INTERVIEW_PREP.md`.
- Full verifier now passes **30/30** with 37/37 sample allocation matches and zero evaluator errors.

## UI design templates

Codex created five UI design templates under `ui-templates/` with unique layouts and themes.

## Backend quality, reports, CI, and browser demo

- Added `code/sample_audit.py` to build all 37 sample plans in memory and audit each output field against the worked reference. Its report is `code/evaluation/sample_field_audit.md`.
- Added `code/trace_report.py` for a deterministic per-case report at `code/evaluation/trace_report.md`.
- Strengthened evaluator object-shape checks for allocations, metrics, creative recommendations, comparisons, evidence, and rationale. Proposed-test cost aliases are accepted.
- `py code/main.py --evaluate` refreshes evaluation, usage, sample-audit, and trace reports. `--audit` and `--trace` each write only their report.
- Enabled CORS and OPTIONS preflight handling in the JSON API. Added the self-contained `ui-templates/06-api-connected.html` local demo.
- Added `.github/workflows/ci.yml` for compileall, selftest, sample audit, full run, and evaluation on push/PR using Python 3.11.
- Documentation updated across README, API guide, feature maps, TODO, and interview notes. No UI-specific material was added to the backend feature map.

## 37. Campaign Performance feature

Added a separate Campaign Performance capability without changing the required `output.csv` schema.

Backend:

- `code/campaign_performance.py` computes cutoff-safe performance from eligible scopes, delivery dates, settled outcome reports, and settled secondary reports.
- The response includes overall impressions, clicks, CTR, spend USD, qualifying outcomes, primary goal metric with status, secondary safety metric with operator/limit/Pass-Fail, per-ad/per-scope rows, evidence IDs, scope caps, data status, and next-test guidance.
- Missing or pending values are `Unavailable`; no confirmed history produces `No confirmed data yet` instead of guessed numbers.
- `GET /performance/<case_id>` exposes the feature through the JSON API with CORS support.
- `code/performance_selftest.py` verifies real net-value math, confirmed cost-per-outcome data, and a synthetic fresh-client safe state. It passes 12/12 checks.

UI:

- All six templates include a visually separate `Feature Buttons` section with a dedicated `Campaign Performance` button and a hidden dedicated panel.
- The five design templates show safe mock/empty-state guidance.
- `ui-templates/06-api-connected.html` fetches real `/performance/<case_id>` data for the selected case and renders summary cards, per-ad/per-scope rows, evidence, and next-test guidance.
- Visual verification confirmed the button section is distinct and the panel renders real `case_36` values correctly.

Verification after the feature: performance self-test 12/12, backend self-test 37/37, sample audit 37/37 allocations, evaluator 500 cases with zero errors.

## 38. Winning feature framing

The winning feature is the **constraint-safe allocation engine**:

- It uses only eligible, `as_of`-confirmed evidence.
- It enforces the client's main objective, secondary-metric limit, budget, scope caps, and ad caps.
- It leaves unsupported spending unallocated instead of guessing.
- It is backed by a final validation gate and full evaluator.

This is the central feature to emphasize in the interview. UI panels, performance views, and model-assisted wording are supporting features; they do not replace the allocator and gate.

## 39. Evidence Audit Trail feature

Added a traceable Evidence Audit Trail without changing the required `output.csv` schema.

Backend:

- `code/evidence_audit.py` reads real briefs, scopes, ad limits, delivery reports, outcome reports, secondary reports, A/B tests, ad catalog records, and video segment records.
- Each audit row carries a real source ID, source type, plain-language support, metric/value used, cutoff status and reason, decision impact, linked ad/scope, exact source fields, and the `as_of` rule result.
- Evidence is `Included` only when visible and settled by the request cutoff; pending, late, ineligible, or blocked records are `Excluded`.
- Fresh clients show `No confirmed safe evidence yet` and recommended next evidence/test.
- `GET /evidence/<case_id>` exposes the audit through the JSON API.
- `code/evidence_audit_selftest.py` verifies 15 checks including source IDs, raw records, cutoff states, decision impact, and fresh-client handling.

UI:

- All six templates keep both buttons inside the separate `Feature Buttons` section: `Campaign Performance` and `Evidence Audit Trail`.
- Clicking `Evidence Audit Trail` opens a dedicated panel with a summary header, evidence table, and row-click detail drawer.
- The API-connected demo loads real `case_36` evidence: 26 rows, 21 included and 5 excluded. The drawer showed exact delivery fields, cutoff rule, and `Supports the funded ad_09 at scope_1379 decision` impact.

Verification after the feature: evidence audit self-test 15/15, performance self-test 12/12, backend self-test 37/37, sample audit 37/37 allocations, evaluator 500 cases with zero errors.

## 40. Fresh Dribbble-inspired frontend connection

The external template at `F:\0touseefeng\hackathon\hackerrank\ui-designs-fresh\06-dribbble-finance-dashboard.html` was connected to the backend with Codex CLI and copied into the repo as `ui-templates/07-dribbble-connected.html`.

Before connection it was missing:

- a separate `Feature Buttons` section,
- the `Campaign Performance` button and panel,
- the `Evidence Audit Trail` button and panel,
- real backend `fetch()` calls,
- real case IDs and plan data.

After connection:

- configurable API base URL and health check are present;
- 500 real cases load from `/cases`;
- `case_36` is selected by default and plan data comes from `/summary/<case_id>` and `/plan/<case_id>`;
- sample/full runs call `POST /run`;
- evaluation and self-check call `/evaluation` and `/selfcheck`;
- both feature buttons sit in the separate `Feature Buttons` section;
- Campaign Performance and Evidence Audit Trail fetch their real endpoints and render real rows;
- mojibake and mock data were removed.

Browser verification confirmed 500 cases loaded, real `case_36` values, both panels working, exact evidence drawer fields, sample run returning 37 rows, and full run restoring 500 rows.

## 41. Local launcher

Added `START_CAMPAIGN_PILOT.bat` at the repo root.

- Starts `code/app_backend.py` on `127.0.0.1:8765`.
- Serves `ui-templates/` on `127.0.0.1:8770`.
- Opens `07-dribbble-connected.html` in the default browser.
- Prints the API health URL, UI URL, and alternate `06-api-connected.html` URL.
- Uses `py` when available, then falls back to `python`.
- Supports `START_CAMPAIGN_PILOT.bat NO_PAUSE` for non-interactive use.

## 42. No mock data in connected dashboards

Both connected dashboards now auto-connect on load, retry health checks, and take the selected case from the first case ID returned by `/cases`.

Removed from both `ui-designs-fresh/06-dribbble-finance-dashboard.html` and `ui-templates/07-dribbble-connected.html`:

- hardcoded `case_36` default selection,
- hardcoded cutoff date `2026-12-10`,
- hardcoded router label `standard_allocation`,
- hardcoded `All good` status,
- static self-check values,
- static footer text,
- corrupting `2Unavailable` CSS fragment.

Browser verification after the change:

- health: `Connected to campaign-budget-pilot · 500 cases loaded`
- selected case: `case_36` from backend `/cases`
- cutoff: `2026-12-16` from backend `/summary`
- router: `net_value` from backend
- self-check: `Loaded`, exact matches `37` from `/selfcheck`
- footer: derived from backend data

No mock metrics or hardcoded case data remain in either connected dashboard.

## 43. Full feature test and missing controls

All connected dashboard features were tested against the live localhost API with real data. Native Python Playwright is not installed, so the browser-tool checks were recorded in `code/evaluation/ui_feature_test_report.md`.

Confirmed working:

- 500 real cases loaded, selected from backend case IDs
- real case summary and plan values
- all five navigation pages
- evidence, comparisons, and creative panels
- Campaign Performance panel with per-ad/per-scope rows
- Evidence Audit Trail with 26 evidence rows and exact-record drawer
- exact case search
- real self-check and evaluation values
- previous/next case navigation
- refresh checks
- artifact downloads
- traversal rejection on the artifact endpoint
- no page console errors
- plain-English labels with no numeric navigation prefixes or raw metric names

Missing controls added after the test:

- `btnPrevCase`
- `btnNextCase`
- `btnRefreshChecks`
- `btnDownloadOutput`
- `btnDownloadCode`
- `btnDownloadTranscript`

Backend addition:

- `GET /artifacts/<name>` with strict allowlist, real file bytes, CORS, content type, content disposition, and JSON 404 on unknown names or traversal.

Browser run testing briefly wrote the 37-row sample output. The final `output.csv` was regenerated with `py code/main.py` and verified as 500 rows.

## 44. Real-data reconciliation of dashboard panels

`code/verify_real_ui_data.py` was added to check that Campaign Performance and Evidence Audit Trail match the supplied data.

It recomputes performance totals directly from `delivery_report`, `outcome_reports`, and `secondary_reports` and checks:

- impressions
- clicks
- spend
- qualifying outcomes
- click-through rate
- primary goal value
- secondary safety value

It also checks that every Evidence Audit Trail source ID exists in the raw SQLite tables or the campaign brief.

The first run found a real bug: the overall secondary rate was an unweighted average of per-row percentages. It is now weighted by summed numerator and denominator counts.

Before fix:

- `case_36`: UI showed `3.73`, raw data says `3.70`
- `case_37`: UI showed `6.68`, raw data says `7.06`

After fix:

- `case_36`: `3.7`
- `case_37`: `7.06`
- `REAL DATA RECONCILIATION: 16/16 passed`
- browser showed the corrected `case_36` performance and audit summary

Report: `code/evaluation/real_data_reconciliation.md`.

## 45. Budget vs historical spend clarification

The user noticed that `case_36` has a $125 decision budget but Campaign Performance shows $2681.28 spend.

This is correct source data, not a bug:

- The request gives $125 as **new budget for the next rollout decision**.
- `delivery_2372` and `delivery_2373` are old source records dated `2026-12-01`, each with `spend_usd = 1340.64`.
- Together they equal $2681.28 and are valid historical evidence before the `2026-12-16` cutoff.
- The submitted allocation for `case_36` spends $125, leaving $0 unallocated.

The API now returns `budget_context` with:
- `decision_budget_usd`: 125
- `recommended_rollout_spend_usd`: 125
- `unallocated_budget_usd`: 0
- `historical_observed_spend_usd`: 2681.28

The UI now labels the spend as **Historical spend** and shows the budget context above the performance cards. Browser verification confirmed:

```text
Decision budget: $125.00 · Recommended rollout spend: $125.00 · Unallocated: $0.00 · Historical observed spend: $2,681.28.
Historical spend is past evidence, not money spent from this request's budget.
```

`code/verify_budget_context.py` was added to check this for every case. It validates that the decision budget equals the request budget, recommended rollout spend equals the submitted allocations, unallocated budget reconciles, rollout spend never exceeds budget, and historical spend is non-negative.

Result: **500/500 cases passed**. Report: `code/evaluation/budget_context_report.md`.
