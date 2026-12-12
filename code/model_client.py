from __future__ import annotations

import hashlib
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from config import REPO_ROOT

CACHE_DIR = REPO_ROOT / "code" / "model_cache"
CACHE_DIR.mkdir(parents=True, exist_ok=True)


def enabled() -> bool:
    return os.getenv("ORCHESTRATE_USE_MODEL", "0") == "1"


def model_name() -> str | None:
    return os.getenv("ORCHESTRATE_MODEL") or None


def api_key() -> str | None:
    return os.getenv("OPENAI_API_KEY") or os.getenv("CODEX_API_KEY") or None


def base_url() -> str:
    return os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")


def cached_call(system: str, user: str) -> str | None:
    if not enabled() or not api_key() or not model_name():
        return None
    payload = json.dumps(
        {"model": model_name(), "system": system, "user": user},
        sort_keys=True,
        separators=(",", ":"),
    )
    key = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    cache_path = CACHE_DIR / f"{key}.txt"
    if cache_path.exists():
        return cache_path.read_text(encoding="utf-8")

    body = json.dumps(
        {
            "model": model_name(),
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0,
            "max_tokens": 500,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        f"{base_url()}/chat/completions",
        data=body,
        headers={
            "Authorization": f"Bearer {api_key()}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
        text = result["choices"][0]["message"]["content"].strip()
    except (urllib.error.URLError, KeyError, IndexError, ValueError, TimeoutError):
        return None

    cache_path.write_text(text, encoding="utf-8")
    return text


def classify_case(question: str) -> dict[str, Any] | None:
    system = (
        "Classify this marketing request for a budget agent. Return JSON only with keys "
        "case_type and reason. case_type must be one of: ab_test, pending_evidence, "
        "eligibility_trap, net_value, block_outcomes, creative_test_only, standard_allocation."
    )
    text = cached_call(system, f"Marketing request:\n{question}")
    if not text:
        return None
    try:
        value = json.loads(text)
    except json.JSONDecodeError:
        return None
    allowed = {
        "ab_test",
        "pending_evidence",
        "eligibility_trap",
        "net_value",
        "block_outcomes",
        "creative_test_only",
        "standard_allocation",
    }
    if value.get("case_type") not in allowed:
        return None
    return value


def rewrite_rationale(facts: str, fallback: str) -> str:
    system = (
        "Rewrite the rationale in 2-3 plain-English sentences. Use only the supplied facts. "
        "Do not add numbers, source IDs, claims, or recommendations that are not in the facts. "
        "Return plain text only."
    )
    text = cached_call(system, f"Facts:\n{facts}\n\nCurrent rationale:\n{fallback}")
    return text or fallback
