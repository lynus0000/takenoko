"""pytest 全テスト共通の fixture。"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from underidol.storage import JsonStorage

SEED_PERFORMANCES = {
    "PERF-001": {
        "performance_id": "PERF-001",
        "name": "第1回単独公演",
        "show_datetime": "2026-06-13T18:00:00+09:00",
        "capacity": 5,
        "sold_seats": 0,
    },
    "PERF-002": {
        "performance_id": "PERF-002",
        "name": "第2回単独公演",
        "show_datetime": "2026-06-14T18:00:00+09:00",
        "capacity": 5,
        "sold_seats": 0,
    },
    "PERF-003": {
        "performance_id": "PERF-003",
        "name": "第3回単独公演",
        "show_datetime": "2026-06-20T18:00:00+09:00",
        "capacity": 5,
        "sold_seats": 0,
    },
    "PERF-004": {
        "performance_id": "PERF-004",
        "name": "第4回単独公演",
        "show_datetime": "2026-06-21T18:00:00+09:00",
        "capacity": 5,
        "sold_seats": 0,
    },
}


@pytest.fixture
def storage(tmp_path: Path) -> JsonStorage:
    s = JsonStorage(tmp_path)
    (tmp_path / "performances.json").write_text(
        json.dumps(SEED_PERFORMANCES, ensure_ascii=False),
        encoding="utf-8",
    )
    return s
