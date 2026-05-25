"""
templates/time-helpers.py

Sprint 3 で使う時刻ヘルパーの「空の骨格」。
新人は users/<自分>/src/underidol/time_helpers.py にコピーして埋める。

【ゴール】
  以下の関数を実装する:
    - release_datetime_for(performance) -> datetime  # INVARIANT-5
    - is_same_jst_date(a, b) -> bool                  # INVARIANT-4 の判定用

【教育的コメント】
  - now は **必ず引数で受け取る**。datetime.now() を関数内で直接呼ばない
  - JST は zoneinfo.ZoneInfo("Asia/Tokyo") を使う
    （timezone(timedelta(hours=9)) でもよいが、夏時間や歴史的変更を考えると ZoneInfo が無難）
  - naive datetime は本研修では完全禁止。tz 不明な datetime をもらったら ValueError
"""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def _ensure_aware(dt: datetime, field_name: str) -> datetime:
    """naive datetime を受け取ったら ValueError。タイムゾーン情報がない値を排除する。"""
    if dt.tzinfo is None:
        raise ValueError(f"{field_name} はタイムゾーン付き datetime である必要があります（aware datetime）")
    return dt


def release_datetime_for(performance: object) -> datetime:
    """
    公演の解禁日時を返す（INVARIANT-5）。

    定義:
      公演日（JST 日付）の直前または同日の金曜から 14 日引いた金曜の 00:00:00 JST。

    例:
      2026-06-07(日) 公演 → 2026-06-05(金) → -14 日 → 2026-05-22(金) 00:00 JST
      2026-06-14(日) 公演 → 2026-06-12(金) → -14 日 → 2026-05-29(金) 00:00 JST
    """
    # TODO: Sprint 3 で実装
    raise NotImplementedError


def is_same_jst_date(a: datetime, b: datetime) -> bool:
    """
    2 つの aware datetime が JST で見て同じ日付か。

    Sprint 3 の「日次広告制限」で使う。
    """
    # TODO: Sprint 3 で実装
    # ヒント:
    #   _ensure_aware(a, "a"); _ensure_aware(b, "b")
    #   return a.astimezone(JST).date() == b.astimezone(JST).date()
    raise NotImplementedError
