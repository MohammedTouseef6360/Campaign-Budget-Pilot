# Sample Field Audit

Built 37 plans in memory and compared them with `sample_output.csv`.

| Field check | Result |
|---|---:|
| Exact allocation matches | 37/37 |
| Unallocated matches | 37/37 |
| Decision-metric key-shape matches | 37/37 |
| Creative key-shape matches | 34/37 |
| Comparison status matches | 36/37 |
| Evidence source ID overlap (cases) | 37/37 |
| Evidence source ID overlap (mean reference coverage) | 32% |
| Rationale term coverage (mean) | 18% |

## Mismatches

- `case_30`: creative key shape differs; comparison statuses or required fields differ
- `case_32`: creative key shape differs
- `case_33`: creative key shape differs
