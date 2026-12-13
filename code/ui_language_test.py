from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ROOT / "ui-templates" / "07-dribbble-connected.html",
    ROOT / "ui-templates" / "06-api-connected.html",
    Path(r"F:\0touseefeng\hackathon\hackerrank\ui-designs-fresh\06-dribbble-finance-dashboard.html"),
]
BAD_PATTERNS = {
    '<span class="nav-icon">01</span>': "navigation still shows numeric prefix 01",
    '<span class="nav-icon">02</span>': "navigation still shows numeric prefix 02",
    '<span class="nav-icon">03</span>': "navigation still shows numeric prefix 03",
    '<span class="nav-icon">04</span>': "navigation still shows numeric prefix 04",
    '<span class="nav-icon">05</span>': "navigation still shows numeric prefix 05",
    "· ${s.router||'Unavailable'}`": "page header still renders raw router value",
    "$('routerBadge').textContent=s.router||'Unavailable'": "router badge still renders raw router value",
    "$('mObjective').textContent=s.objective||'Unavailable'": "objective still renders raw metric name",
    "$('mSecondary').textContent=[s.secondary_metric": "secondary metric still renders raw metric name",
    "Run &amp; check": "navigation still uses ampersand wording",
    "Run & check": "navigation still uses ampersand wording",
    "Goal: ${d.client_goal||'Unavailable'}": "audit summary still renders raw client goal",
    "Safety: ${d.secondary_safety_limit||'Unavailable'}": "audit summary still renders raw safety limit",
}

failures = []
for path in FILES:
    text = path.read_text(encoding="utf-8")
    for pattern, message in BAD_PATTERNS.items():
        if pattern in text:
            failures.append(f"{path.name}: {message}")

if failures:
    print("UI LANGUAGE TEST FAILED")
    for failure in failures:
        print("-", failure)
    raise SystemExit(1)

print("UI LANGUAGE TEST PASSED: rendered labels no longer expose navigation numbers or raw backend names")
