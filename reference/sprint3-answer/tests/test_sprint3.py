"""Sprint 3 完了条件 + 時刻境界値テスト（案C 新ルール対応）。

【新ルール（reference 解釈）】
公演日と同日含む直前金曜の 7 日前金曜 00:00 JST が解禁:
  2026-06-13(土) 公演 → 2026-06-05(金) 00:00 JST 解禁
  2026-06-14(日) 公演 → 2026-06-05(金) 00:00 JST 解禁
  2026-06-20(土) 公演 → 2026-06-12(金) 00:00 JST 解禁
  2026-06-21(日) 公演 → 2026-06-12(金) 00:00 JST 解禁
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta, timezone

import pytest

from underidol.commands.buy import buy_ticket
from underidol.commands.queries import get_status
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad
from underidol.time_helpers import (
    ensure_aware,
    is_same_jst_date,
    release_datetime_for_show,
)

JST = timezone(timedelta(hours=9))


def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


# ---- release_datetime_for_show ----
@pytest.mark.parametrize("show,expected", [
    (datetime(2026, 6, 13, 18, 0, tzinfo=JST), datetime(2026, 6, 5, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 14, 18, 0, tzinfo=JST), datetime(2026, 6, 5, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 20, 18, 0, tzinfo=JST), datetime(2026, 6, 12, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 21, 18, 0, tzinfo=JST), datetime(2026, 6, 12, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 12, 18, 0, tzinfo=JST), datetime(2026, 6, 5, 0, 0, tzinfo=JST)),  # 金公演
])
def test_release_datetime(show, expected):
    assert release_datetime_for_show(show) == expected


def test_release_datetime_naive_raises():
    with pytest.raises(ValueError, match="aware"):
        release_datetime_for_show(datetime(2026, 6, 13, 18, 0))


def test_ensure_aware_naive_raises():
    with pytest.raises(ValueError):
        ensure_aware(datetime(2026, 5, 20, 10, 0), "x")


# ---- buy: 解禁チェック ----
def test_buy_before_release_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="販売開始前"):
        buy_ticket(
            storage, "U1", "PERF-001",
            now=datetime(2026, 6, 4, 23, 59, 59, tzinfo=JST),
        )


def test_buy_at_release_succeeds(storage):
    """解禁の瞬間（2026-06-05 00:00 JST）は買える。"""
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(
        storage, "U1", "PERF-001",
        now=datetime(2026, 6, 5, 0, 0, 0, tzinfo=JST),
    )


def test_buy_after_release_succeeds(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(
        storage, "U1", "PERF-001",
        now=datetime(2026, 6, 5, 9, 0, tzinfo=JST),
    )


# ---- watch-ad: 日次制限 ----
def test_watch_ad_3_times_in_one_day_ok(storage):
    register_user(storage, "U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    assert storage.load_users()["U1"].points == 150


def test_watch_ad_4th_in_one_day_raises(storage):
    register_user(storage, "U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    with pytest.raises(ValueError, match="上限"):
        watch_ad(storage, "U1", now=base + timedelta(hours=3))


def test_watch_ad_across_midnight_resets(storage):
    register_user(storage, "U1")
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 30, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 50, tzinfo=JST))
    # 翌日: 4 回目だが日が変わったので OK
    watch_ad(storage, "U1", now=datetime(2026, 5, 21, 0, 0, 30, tzinfo=JST))
    assert storage.load_users()["U1"].points == 200


def test_watch_ad_at_midnight_boundary(storage):
    """ちょうど 00:00:00 は「翌日」扱いになるか境界確認。"""
    register_user(storage, "U1")
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 59, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 59, 500_000, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 59, 999_999, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 21, 0, 0, 0, tzinfo=JST))
    assert storage.load_users()["U1"].points == 200


def test_watch_ad_naive_raises(storage):
    register_user(storage, "U1")
    with pytest.raises(ValueError, match="aware"):
        watch_ad(storage, "U1", now=datetime(2026, 5, 20, 10, 0))


# ---- is_same_jst_date ----
def test_is_same_jst_date_jst_midnight_split():
    a = datetime(2026, 6, 5, 23, 59, tzinfo=JST)
    b = datetime(2026, 6, 6, 0, 0, tzinfo=JST)
    assert is_same_jst_date(a, b) is False


def test_is_same_jst_date_utc_normalization():
    utc_dt = datetime(2026, 6, 5, 15, 0, tzinfo=UTC)
    jst_dt = datetime(2026, 6, 6, 0, 0, tzinfo=JST)
    assert is_same_jst_date(utc_dt, jst_dt) is True


# ---- status に today_ad_count ----
def test_status_includes_today_ad_count(storage):
    register_user(storage, "U1")
    now = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    watch_ad(storage, "U1", now=now)
    watch_ad(storage, "U1", now=now)
    s = get_status(storage, "U1", now=now)
    assert s.today_ad_count == 2
    assert s.daily_limit == 3
