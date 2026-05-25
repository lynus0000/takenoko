"""完了条件 pytest 用の共通 fixture。

走らせる場所（新人 users/<自分>/ または reference/sprintN-answer/）の
カレントディレクトリに `src/underidol/` を期待する。
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

# Sprint 1 以降は cwd/src を sys.path に通す
_cwd_src = Path.cwd() / "src"
if _cwd_src.exists() and str(_cwd_src) not in sys.path:
    sys.path.insert(0, str(_cwd_src))


SEED_PERFORMANCES = {
    "PERF-001": {
        "performance_id": "PERF-001", "name": "第1回単独公演",
        "show_datetime": "2026-06-13T18:00:00+09:00",
        "capacity": 5, "sold_seats": 0,
    },
    "PERF-002": {
        "performance_id": "PERF-002", "name": "第2回単独公演",
        "show_datetime": "2026-06-14T18:00:00+09:00",
        "capacity": 5, "sold_seats": 0,
    },
    "PERF-003": {
        "performance_id": "PERF-003", "name": "第3回単独公演",
        "show_datetime": "2026-06-20T18:00:00+09:00",
        "capacity": 5, "sold_seats": 0,
    },
    "PERF-004": {
        "performance_id": "PERF-004", "name": "第4回単独公演",
        "show_datetime": "2026-06-21T18:00:00+09:00",
        "capacity": 5, "sold_seats": 0,
    },
}


@pytest.fixture
def storage(tmp_path: Path):
    """完了条件用 storage fixture（Sprint 2+ では公演シードあり）。"""
    from underidol.storage import JsonStorage

    s = JsonStorage(tmp_path)
    (tmp_path / "performances.json").write_text(
        json.dumps(SEED_PERFORMANCES, ensure_ascii=False), encoding="utf-8"
    )
    return s


@pytest.fixture
def empty_storage(tmp_path: Path):
    """公演シードなしの storage。Sprint 1 用。"""
    from underidol.storage import JsonStorage
    return JsonStorage(tmp_path)
