"""時刻ヘルパー（Sprint 1 版）。

Sprint 1 では「aware datetime を強制する」だけ持つ。
release_datetime_for_show と is_same_jst_date は Sprint 3 で導入する。
"""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def ensure_aware(dt: datetime, field_name: str) -> datetime:
    """naive datetime を受け取ったら ValueError。"""
    if dt.tzinfo is None:
        raise ValueError(
            f"{field_name} はタイムゾーン付き datetime である必要があります（aware datetime）"
        )
    return dt
