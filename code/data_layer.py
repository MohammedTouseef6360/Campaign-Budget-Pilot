from __future__ import annotations

import csv
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from config import BRIEFS_DIR, DB_PATHS, REQUESTS_PATH, SAMPLE_REQUESTS_PATH


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


@lru_cache(maxsize=None)
def query_table(table: str) -> list[dict[str, Any]]:
    connection = sqlite3.connect(DB_PATHS[table])
    connection.row_factory = sqlite3.Row
    try:
        return [dict(row) for row in connection.execute(f"SELECT * FROM {table}")]
    finally:
        connection.close()


def read_brief(campaign_id: str) -> str:
    matches = list(BRIEFS_DIR.glob(f"*.md"))
    for path in matches:
        text = path.read_text(encoding="utf-8")
        if f"`{campaign_id}`" in text:
            return text
    return ""


@dataclass(frozen=True)
class CaseData:
    request: dict[str, str]
    scopes: tuple[dict[str, Any], ...]
    deliveries: tuple[dict[str, Any], ...]
    ads: tuple[dict[str, Any], ...]

    @property
    def case_id(self) -> str:
        return self.request["case_id"]


def group_by(values: list[dict[str, Any]], key: str) -> dict[str, list[dict[str, Any]]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for value in values:
        grouped[str(value[key])].append(value)
    return grouped


def load_case(case_id: str, requests: list[dict[str, str]] | None = None) -> CaseData:
    all_requests = requests or read_csv(REQUESTS_PATH)
    request = next(row for row in all_requests if row["case_id"] == case_id)

    scopes = [row for row in query_table("case_scopes") if row["case_id"] == case_id and row["eligible"] == 1]
    scope_ids = {row["scope_id"] for row in scopes}
    deliveries = [row for row in query_table("delivery_report") if row["scope_id"] in scope_ids]

    campaign_ids = {request["campaign_id"]}
    ad_ids = {row["ad_id"] for row in deliveries}
    ads = [
        row
        for row in query_table("ads")
        if row["campaign_id"] in campaign_ids and row["ad_id"] in ad_ids
    ]
    return CaseData(request=request, scopes=tuple(scopes), deliveries=tuple(deliveries), ads=tuple(ads))


def load_all_requests(sample: bool = False) -> list[dict[str, str]]:
    return read_csv(SAMPLE_REQUESTS_PATH if sample else REQUESTS_PATH)
