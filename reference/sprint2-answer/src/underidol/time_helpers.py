"""時刻ヘルパー（Sprint 2 版: aware 強制まで）。"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def ensure_aware(dt: datetime, field_name: str) -> datetime:
    if dt.tzinfo is None:
        raise ValueError(
            f"{field_name} はタイムゾーン付き datetime である必要があります（aware datetime）"
        )
    return dt
