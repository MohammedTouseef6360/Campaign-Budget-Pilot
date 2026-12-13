# UI Feature Test Report

Native Python Playwright is not installed in either available Python environment, so `code/ui_feature_test.py` cannot launch Chromium here. Browser verification was completed instead with the Command Code browser tool against the live localhost API and UI servers.

## Browser checks

| Check | Result | Detail |
|---|---|---|
| API health | PASS | `campaign-budget-pilot` returned ok. |
| 07 auto-connect | PASS | 500 real cases loaded. |
| 07 case selector | PASS | 500 options; selected case came from `/cases`. |
| 07 overview values | PASS | Case, campaign, cutoff, request type, budget, allocation, unallocated amount, and rationale came from backend responses. |
| 07 navigation pages | PASS | Overview, Cases, Metrics, Evidence, and Run and check rendered real data. |
| 07 detail tabs | PASS | Evidence and Creative rendered backend data. Comparisons was legitimately empty for `case_36`. |
| 07 Campaign Performance | PASS | Real summary, two per-ad/per-scope rows, and next-test guidance. |
| 07 Evidence Audit Trail | PASS | 26 real evidence rows; row-click drawer showed exact record fields and decision impact. |
| 07 exact case search | PASS | `case_37` matched only `case_37`. |
| 07 self-check/evaluation | PASS | 37 exact matches and evaluation summary loaded from backend. |
| 07 previous/next case | PASS | Next changed to `case_37`; previous returned to `case_36`; both loaded real plans. |
| 07 refresh checks | PASS | Refresh returned 37 exact matches from `/selfcheck`. |
| 07 downloads | PASS | Buttons target `/artifacts/output.csv`, `/artifacts/code.zip`, and `/artifacts/chat_transcript.zip`. |
| 06 auto connect | PASS | Connected health and 500 real cases. |
| 06 case navigation | PASS | Next and previous loaded real cases and plans. |
| 06 refresh checks | PASS | Real self-check and evaluation JSON displayed. |
| 06 downloads | PASS | Download controls present and wired through the JS handlers. |
| Artifact endpoint | PASS | All three allowlisted files returned 200 with correct content types. Traversal returned 404. |
| Console errors | PASS | No page console errors during browser checks. |
| Plain English labels | PASS | No numeric navigation prefixes or raw metric names in visible text. |
| Backend sample allocation match | PASS | 37/37. |
| Full output | PASS | 500 rows; regenerated to full run after browser run tests. |

## Note

The sample/full run buttons were exercised through the API/browser during earlier verification. Because the full run writes `output.csv`, the final file was regenerated with `py code/main.py` and re-evaluated before packaging.
