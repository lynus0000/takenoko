"""時刻ヘルパーの境界値テスト（案C 新ルール対応）。"""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from underidol.time_helpers import JST, ensure_aware, is_same_jst_date, release_datetime_for_show


@pytest.mark.parametrize(
    "show_dt,expected_release",
    [
        # 2026-06-13(土) → 同週金曜 6/12 → -7 日 → 2026-06-05(金)
        (
            datetime(2026, 6, 13, 18, 0, tzinfo=JST),
            datetime(2026, 6, 5, 0, 0, tzinfo=JST),
        ),
        # 2026-06-14(日) → 同週金曜 6/12 → -7 日 → 2026-06-05(金)
        (
            datetime(2026, 6, 14, 18, 0, tzinfo=JST),
            datetime(2026, 6, 5, 0, 0, tzinfo=JST),
        ),
        # 2026-06-20(土) → 同週金曜 6/19 → -7 日 → 2026-06-12(金)
        (
            datetime(2026, 6, 20, 18, 0, tzinfo=JST),
            datetime(2026, 6, 12, 0, 0, tzinfo=JST),
        ),
        # 2026-06-21(日) → 同週金曜 6/19 → -7 日 → 2026-06-12(金)
        (
            datetime(2026, 6, 21, 18, 0, tzinfo=JST),
            datetime(2026, 6, 12, 0, 0, tzinfo=JST),
        ),
        # 金曜公演: 同日金曜起点 → -7 日 → 1 週間前の金曜
        (
            datetime(2026, 6, 12, 18, 0, tzinfo=JST),
            datetime(2026, 6, 5, 0, 0, tzinfo=JST),
        ),
        # UTC で渡しても JST に正規化される
        (
            datetime(2026, 6, 13, 9, 0, tzinfo=UTC),  # = 2026-06-13 18:00 JST
            datetime(2026, 6, 5, 0, 0, tzinfo=JST),
        ),
    ],
)
def test_release_datetime_for_show(show_dt, expected_release):
    assert release_datetime_for_show(show_dt) == expected_release


def test_release_datetime_naive_raises():
    with pytest.raises(ValueError, match="aware"):
        release_datetime_for_show(datetime(2026, 6, 13, 18, 0))


def test_is_same_jst_date_same():
    a = datetime(2026, 6, 5, 23, 59, tzinfo=JST)
    b = datetime(2026, 6, 5, 0, 0, 1, tzinfo=JST)
    assert is_same_jst_date(a, b) is True


def test_is_same_jst_date_across_midnight():
    a = datetime(2026, 6, 5, 23, 59, tzinfo=JST)
    b = datetime(2026, 6, 6, 0, 0, 1, tzinfo=JST)
    assert is_same_jst_date(a, b) is False


def test_is_same_jst_date_utc_normalization():
    # UTC 2026-06-05 15:00 = JST 2026-06-06 00:00
    utc_dt = datetime(2026, 6, 5, 15, 0, tzinfo=UTC)
    jst_dt = datetime(2026, 6, 6, 0, 0, tzinfo=JST)
    assert is_same_jst_date(utc_dt, jst_dt) is True


def test_ensure_aware_naive_raises():
    with pytest.raises(ValueError):
        ensure_aware(datetime(2026, 6, 5, 10, 0), "field")


def test_ensure_aware_aware_ok():
    dt = datetime(2026, 6, 5, 10, 0, tzinfo=JST)
    assert ensure_aware(dt, "field") == dt
