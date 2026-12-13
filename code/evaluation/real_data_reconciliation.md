# Real Data Reconciliation

This report recomputes Campaign Performance totals from raw SQLite rows and confirms that every Evidence Audit Trail source ID exists in the supplied data.

Source ID counts: `{"A/B Test": 2, "Creative": 815, "Delivery": 2155, "Limit": 792, "Outcome": 4571, "Scope": 1239, "Secondary Metric": 2193}`

| Check | Result | Detail |
|---|---|---|
| case_36 performance summary matches raw SQLite | PASS | builder={'impressions': 186158, 'clicks': 5504, 'spend_usd': 2681.28, 'qualifying_outcomes': 504, 'ctr_pct': 2.96, 'primary_value': 11760.0, 'secondary_value': 3.7}; raw={'impressions': 186158, 'clicks': 5504, 'spend_usd': 2681.28, 'qualifying_outcomes': 504, 'ctr_pct': 2.96, 'primary_value': 11760.0, 'secondary_value': 3.7} |
| case_36 performance evidence IDs exist | PASS | unknown=[] |
| case_36 audit source IDs exist | PASS | rows=26; unknown=[] |
| case_36 audit cutoff status matches source rule | PASS |  |
| case_36 API performance matches builder | PASS |  |
| case_36 API evidence matches builder | PASS |  |
| case_37 performance summary matches raw SQLite | PASS | builder={'impressions': 207956, 'clicks': 7006, 'spend_usd': 3200.34, 'qualifying_outcomes': 297, 'ctr_pct': 3.37, 'primary_value': 10.78, 'secondary_value': 7.06}; raw={'impressions': 207956, 'clicks': 7006, 'spend_usd': 3200.34, 'qualifying_outcomes': 297, 'ctr_pct': 3.37, 'primary_value': 10.78, 'secondary_value': 7.06} |
| case_37 performance evidence IDs exist | PASS | unknown=[] |
| case_37 audit source IDs exist | PASS | rows=40; unknown=[] |
| case_37 audit cutoff status matches source rule | PASS |  |
| case_37 API performance matches builder | PASS |  |
| case_37 API evidence matches builder | PASS |  |
| case_642 performance summary matches raw SQLite | PASS | builder={'impressions': 12122, 'clicks': 583, 'spend_usd': 225.4, 'qualifying_outcomes': 42, 'ctr_pct': 4.81, 'primary_value': 5.37, 'secondary_value': 0.99}; raw={'impressions': 12122, 'clicks': 583, 'spend_usd': 225.4, 'qualifying_outcomes': 42, 'ctr_pct': 4.81, 'primary_value': 5.37, 'secondary_value': 0.99} |
| case_642 performance evidence IDs exist | PASS | unknown=[] |
| case_643 performance summary matches raw SQLite | PASS | builder={'impressions': 12122, 'clicks': 575, 'spend_usd': 225.4, 'qualifying_outcomes': 42, 'ctr_pct': 4.74, 'primary_value': 5.37, 'secondary_value': 0.99}; raw={'impressions': 12122, 'clicks': 575, 'spend_usd': 225.4, 'qualifying_outcomes': 42, 'ctr_pct': 4.74, 'primary_value': 5.37, 'secondary_value': 0.99} |
| case_643 performance evidence IDs exist | PASS | unknown=[] |

**Summary: 16/16 passed.**
