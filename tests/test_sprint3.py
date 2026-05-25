"""Sprint 3 完了条件 pytest（案C 新ルール対応、最小合否セット）。

走らせ方:
    cd users/<自分>/      # または cd reference/sprint3-answer/
    uv run pytest ../../tests/test_sprint3.py

【新ルール】
公演日と同日含む直前金曜の 7 日前金曜 00:00 JST を解禁とする reference 解釈:
  2026-06-13(土) / 2026-06-14(日) → 2026-06-05(金) 00:00 JST
  2026-06-20(土) / 2026-06-21(日) → 2026-06-12(金) 00:00 JST

ただし新人の解釈はこれと違っていてもよい（spec §3 補足参照）。
本完了条件 pytest は **reference 解釈** に対する合否判定です。
新人が別解釈を採るなら、自分の tests/ で別の境界をテストしてください。
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta, timezone

import pytest

JST = timezone(timedelta(hours=9))


def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


@pytest.mark.parametrize("show,expected", [
    (datetime(2026, 6, 13, 18, 0, tzinfo=JST), datetime(2026, 6, 5, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 14, 18, 0, tzinfo=JST), datetime(2026, 6, 5, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 20, 18, 0, tzinfo=JST), datetime(2026, 6, 12, 0, 0, tzinfo=JST)),
    (datetime(2026, 6, 21, 18, 0, tzinfo=JST), datetime(2026, 6, 12, 0, 0, tzinfo=JST)),
])
def test_release_datetime(show, expected):
    from underidol.time_helpers import release_datetime_for_show
    assert release_datetime_for_show(show) == expected


def test_release_datetime_naive_raises():
    from underidol.time_helpers import release_datetime_for_show
    with pytest.raises(ValueError):
        release_datetime_for_show(datetime(2026, 6, 13, 18, 0))


def test_buy_before_release_raises(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError):
        buy_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 4, 23, 59, 59, tzinfo=JST))


def test_buy_at_release_succeeds(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 5, 0, 0, 0, tzinfo=JST))


def test_watch_ad_3_times_ok(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    assert storage.load_users()["U1"].points == 150


def test_watch_ad_4th_raises(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    with pytest.raises(ValueError):
        watch_ad(storage, "U1", now=base + timedelta(hours=3))


def test_watch_ad_across_midnight_resets(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1")
    for s_ in (59, 30, 50):
        watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, s_, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 21, 0, 0, 30, tzinfo=JST))
    assert storage.load_users()["U1"].points == 200


def test_is_same_jst_date_midnight_split():
    from underidol.time_helpers import is_same_jst_date
    a = datetime(2026, 6, 5, 23, 59, tzinfo=JST)
    b = datetime(2026, 6, 6, 0, 0, tzinfo=JST)
    assert is_same_jst_date(a, b) is False


def test_is_same_jst_date_utc_normalization():
    from underidol.time_helpers import is_same_jst_date
    utc_dt = datetime(2026, 6, 5, 15, 0, tzinfo=UTC)
    jst_dt = datetime(2026, 6, 6, 0, 0, tzinfo=JST)
    assert is_same_jst_date(utc_dt, jst_dt) is True


def test_status_includes_today_ad_count(storage):
    from underidol.commands.queries import get_status
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1")
    now = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    watch_ad(storage, "U1", now=now)
    watch_ad(storage, "U1", now=now)
    s = get_status(storage, "U1", now=now)
    assert s.today_ad_count == 2
    assert s.daily_limit == 3
