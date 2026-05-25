"""時刻ヘルパー（Sprint 3 で導入、Sprint 4 でも仕様変更なし）。

【INVARIANT-5 の reference 解釈】
仕様本文（spec/underground-idol-cli.md §3）は **土日公演のみ** をルール化している:
  - 土曜公演 → 公演日の 8 日前の 24:00 JST 解禁
  - 日曜公演 → 公演日の 9 日前の 24:00 JST 解禁

reference 実装は **「公演日と同日含む直前金曜の 7 日前金曜 00:00 JST」** と一般化した。
2026 年カレンダーで計算すると:
  2026-06-13(土) → 同週金曜 = 6/12 → -7 日 = 2026-06-05(金) 00:00 JST
  2026-06-14(日) → 同週金曜 = 6/12 → -7 日 = 2026-06-05(金) 00:00 JST
  2026-06-20(土) → 同週金曜 = 6/19 → -7 日 = 2026-06-12(金) 00:00 JST
  2026-06-21(日) → 同週金曜 = 6/19 → -7 日 = 2026-06-12(金) 00:00 JST

⚠️ 仕様文との微妙なズレ（意図的な余白）
  - 仕様文「土曜公演は 8 日前の 24:00」を素直に datetime 化すると 6/13(土) の 8 日前
    24:00 = 6/5(金) 24:00 = **6/6(土) 00:00 JST** になる
  - reference 実装は **6/5(金) 00:00 JST**（仕様より 1 日早い解禁）にしている
  - つまり reference は仕様の「土曜公演は 8 日前」を、実質的に「公演週金曜の 1 週前金曜 00:00」
    と読み替えており、これは仕様文より 24 時間早い

これは「仕様の意図的な余白」であり、新人は **自分の解釈** を選んでテストで固定するのが
Sprint 3 のゴール。spec §3 補足「Sprint 3 で気づくこと」も参照。
"""

from __future__ import annotations

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def ensure_aware(dt: datetime, field_name: str) -> datetime:
    """naive datetime を受け取ったら ValueError。"""
    if dt.tzinfo is None:
        raise ValueError(
            f"{field_name} はタイムゾーン付き datetime である必要があります（aware datetime）"
        )
    return dt


def release_datetime_for_show(show_datetime: datetime) -> datetime:
    """公演日時から解禁日時を計算する（INVARIANT-5 の reference 解釈）。

    定義: 公演日と同日含む直前金曜の 7 日前金曜の 00:00:00 JST。

    具体例:
      2026-06-13(土) → 直前金曜 2026-06-12 → -7 日 → 2026-06-05(金) 00:00 JST
      2026-06-14(日) → 直前金曜 2026-06-12 → -7 日 → 2026-06-05(金) 00:00 JST
      2026-06-20(土) → 直前金曜 2026-06-19 → -7 日 → 2026-06-12(金) 00:00 JST
      2026-06-21(日) → 直前金曜 2026-06-19 → -7 日 → 2026-06-12(金) 00:00 JST
    """
    ensure_aware(show_datetime, "show_datetime")
    show_date_jst = show_datetime.astimezone(JST).date()
    # 金曜 = weekday 4。直前または同日の金曜まで戻る日数。
    days_back_to_friday = (show_date_jst.weekday() - 4) % 7
    friday_of_or_before_show = show_date_jst - timedelta(days=days_back_to_friday)
    release_friday = friday_of_or_before_show - timedelta(days=7)
    return datetime(
        release_friday.year,
        release_friday.month,
        release_friday.day,
        0,
        0,
        0,
        tzinfo=JST,
    )


def is_same_jst_date(a: datetime, b: datetime) -> bool:
    """2 つの aware datetime が JST で見て同じ日付か。

    Sprint 3 の「日次広告制限」で使う。
    """
    ensure_aware(a, "a")
    ensure_aware(b, "b")
    return a.astimezone(JST).date() == b.astimezone(JST).date()
