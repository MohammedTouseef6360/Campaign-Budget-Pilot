from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = REPO_ROOT / "dataset"
OUTPUT_PATH = REPO_ROOT / "output.csv"

REQUESTS_PATH = DATASET_DIR / "marketing_requests.csv"
SAMPLE_REQUESTS_PATH = DATASET_DIR / "sample_marketing_requests.csv"
SAMPLE_OUTPUT_PATH = DATASET_DIR / "sample_output.csv"
BRIEFS_DIR = DATASET_DIR / "campaign_briefs"

DB_PATHS = {
    "case_scopes": DATASET_DIR / "case_scopes.sqlite",
    "ads": DATASET_DIR / "ads.sqlite",
    "ad_limits": DATASET_DIR / "ad_limits.sqlite",
    "delivery_report": DATASET_DIR / "delivery_report.sqlite",
    "outcome_reports": DATASET_DIR / "outcome_reports.sqlite",
    "secondary_reports": DATASET_DIR / "secondary_reports.sqlite",
    "ab_tests": DATASET_DIR / "ab_tests.sqlite",
    "video_segment_metrics": DATASET_DIR / "video_segment_metrics.sqlite",
}

OUTPUT_COLUMNS = [
    "case_id",
    "allocations_json",
    "unallocated_budget_usd",
    "decision_metrics_json",
    "creative_recommendations_json",
    "comparisons_json",
    "evidence_refs_json",
    "rationale",
]
