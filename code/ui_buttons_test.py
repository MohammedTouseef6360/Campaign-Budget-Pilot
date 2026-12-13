from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ROOT / "ui-templates" / "07-dribbble-connected.html",
    ROOT / "ui-templates" / "06-api-connected.html",
    Path(r"F:\0touseefeng\hackathon\hackerrank\ui-designs-fresh\06-dribbble-finance-dashboard.html"),
]
REQUIRED = [
    "btnPrevCase",
    "btnNextCase",
    "btnRefreshChecks",
    "btnDownloadOutput",
    "btnDownloadCode",
    "btnDownloadTranscript",
]

failures = []
for path in FILES:
    text = path.read_text(encoding="utf-8")
    for element_id in REQUIRED:
        if f'id="{element_id}"' not in text:
            failures.append(f"{path.name}: missing button id {element_id}")

if not (ROOT / "code" / "app_backend.py").read_text(encoding="utf-8").startswith("from __future__"):
    failures.append("app_backend.py: unexpected header")

backend = (ROOT / "code" / "app_backend.py").read_text(encoding="utf-8")
if "/artifacts/" not in backend:
    failures.append("app_backend.py: missing allowlisted artifact endpoint")

if failures:
    print("UI BUTTON TEST FAILED")
    for failure in failures:
        print("-", failure)
    raise SystemExit(1)

print("UI BUTTON TEST PASSED: all documented controls are present")
