"""Sprint 1-4 のコマンドロジックを通しでテストする。"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

from underidol.commands.buy import buy_ticket
from underidol.commands.cancel import cancel_ticket
from underidol.commands.queries import get_status, list_performances, my_tickets
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad

JST = timezone(timedelta(hours=9))

# 解禁日時（案C 新ルール: 公演日と同日含む直前金曜の 7 日前金曜 00:00 JST）:
#   PERF-001 (2026-06-13 土) → 2026-06-05 00:00 JST
#   PERF-002 (2026-06-14 日) → 2026-06-05 00:00 JST
#   PERF-003 (2026-06-20 土) → 2026-06-12 00:00 JST
#   PERF-004 (2026-06-21 日) → 2026-06-12 00:00 JST
T_AFTER_RELEASE_001 = datetime(2026, 6, 5, 9, 0, tzinfo=JST)
T_BEFORE_RELEASE_001 = datetime(2026, 6, 4, 23, 59, 59, tzinfo=JST)


# ---- register ----
def test_register_creates_user(storage):
    register_user(storage, user_id="U1")
    users = storage.load_users()
    assert "U1" in users
    assert users["U1"].points == 0
    assert users["U1"].is_vip is False


def test_register_vip(storage):
    register_user(storage, user_id="U1", is_vip=True)
    assert storage.load_users()["U1"].is_vip is True


def test_register_duplicate_raises(storage):
    register_user(storage, user_id="U1")
    with pytest.raises(ValueError, match="すでに存在"):
        register_user(storage, user_id="U1")


# ---- watch-ad ----
def test_watch_ad_adds_30_points(storage):
    """Sprint 4 変更: 50 → 30 pt。"""
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=T_AFTER_RELEASE_001)
    assert storage.load_users()["U1"].points == 30


def test_watch_ad_unknown_user_raises(storage):
    with pytest.raises(ValueError, match="ユーザーが見つかりません"):
        watch_ad(storage, user_id="X", now=T_AFTER_RELEASE_001)


def test_watch_ad_3_times_normal_ok(storage):
    register_user(storage, user_id="U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=h))
    assert storage.load_users()["U1"].points == 90


def test_watch_ad_4th_normal_raises(storage):
    register_user(storage, user_id="U1")
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(3):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=h))
    with pytest.raises(ValueError, match="上限"):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=3))


def test_watch_ad_vip_5_times_ok(storage):
    """Sprint 4: VIP は 1 日 5 回まで。"""
    register_user(storage, user_id="U1", is_vip=True)
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(5):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=h))
    assert storage.load_users()["U1"].points == 30 * 5


def test_watch_ad_vip_6th_raises(storage):
    register_user(storage, user_id="U1", is_vip=True)
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(5):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=h))
    with pytest.raises(ValueError, match="上限"):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=5))


def test_watch_ad_across_midnight_resets(storage):
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, tzinfo=JST))
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, 30, tzinfo=JST))
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, 50, tzinfo=JST))
    # 翌日: 4 回目だが日が変わったので OK
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 21, 0, 0, 30, tzinfo=JST))
    assert storage.load_users()["U1"].points == 30 * 4


# ---- buy ----
def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


def test_buy_success_normal(storage):
    register_user(storage, user_id="U1")
    _give_points(storage, "U1", 200)
    ticket = buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    assert ticket.performance_id == "PERF-001"
    assert storage.load_users()["U1"].points == 0
    assert storage.load_performances()["PERF-001"].sold_seats == 1


def test_buy_success_vip_cheaper(storage):
    """Sprint 4: VIP は 150pt で買える。"""
    register_user(storage, user_id="U1", is_vip=True)
    _give_points(storage, "U1", 150)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    assert storage.load_users()["U1"].points == 0


@pytest.mark.parametrize(
    "user_points,is_vip,should_succeed",
    [
        (199, False, False),
        (200, False, True),
        (149, True, False),
        (150, True, True),
    ],
)
def test_buy_point_boundary(storage, user_points, is_vip, should_succeed):
    register_user(storage, user_id="U1", is_vip=is_vip)
    _give_points(storage, "U1", user_points)
    if should_succeed:
        buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    else:
        with pytest.raises(ValueError, match="ポイントが足りません"):
            buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)


def test_buy_duplicate_raises(storage):
    register_user(storage, user_id="U1")
    _give_points(storage, "U1", 400)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    with pytest.raises(ValueError, match="購入済み"):
        buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)


def test_buy_when_sold_out_raises(storage):
    # 5 人が U1..U5 で買って満席にしてから U6 で買おうとする
    for i in range(1, 6):
        uid = f"U{i}"
        register_user(storage, uid)
        _give_points(storage, uid, 200)
        buy_ticket(storage, uid, "PERF-001", now=T_AFTER_RELEASE_001)
    register_user(storage, "U6")
    _give_points(storage, "U6", 200)
    with pytest.raises(ValueError, match="満席"):
        buy_ticket(storage, "U6", "PERF-001", now=T_AFTER_RELEASE_001)


def test_buy_before_release_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="販売開始前"):
        buy_ticket(storage, "U1", "PERF-001", now=T_BEFORE_RELEASE_001)


def test_buy_at_release_succeeds(storage):
    """解禁の瞬間（2026-06-05 00:00 JST）は買える。"""
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(
        storage, "U1", "PERF-001",
        now=datetime(2026, 6, 5, 0, 0, 0, tzinfo=JST),
    )


def test_buy_unknown_performance_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="公演が見つかりません"):
        buy_ticket(storage, "U1", "PERF-X", now=T_AFTER_RELEASE_001)


def test_buy_naive_now_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="aware"):
        buy_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 5, 9, 0))  # naive


# ---- cancel (Sprint 4) ----
def test_cancel_normal_refund_50pct(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    # 公演日 2026-06-13 18:00 JST、3 日前 = 2026-06-10 18:00 JST まで OK
    pts = cancel_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 9, 12, 0, tzinfo=JST))
    assert pts == 100  # 200 * 50% = 100 返金
    assert storage.load_performances()["PERF-001"].sold_seats == 0
    assert "PERF-001" not in storage.load_users()["U1"].purchased_performances


def test_cancel_vip_refund_50pct(storage):
    register_user(storage, "U1", is_vip=True)
    _give_points(storage, "U1", 150)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    pts = cancel_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 9, 12, 0, tzinfo=JST))
    assert pts == 75  # 150 * 50% = 75 返金


def test_cancel_after_deadline_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE_001)
    # 期限 = 2026-06-10 18:00 JST、それより 1 秒後はアウト
    with pytest.raises(ValueError, match="キャンセル期限"):
        cancel_ticket(
            storage, "U1", "PERF-001",
            now=datetime(2026, 6, 10, 18, 0, 1, tzinfo=JST),
        )


def test_cancel_no_ticket_raises(storage):
    register_user(storage, "U1")
    with pytest.raises(ValueError, match="購入済みチケット"):
        cancel_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 9, 12, 0, tzinfo=JST))


# ---- queries ----
def test_list_performances(storage):
    perfs = list_performances(storage)
    assert [p.performance_id for p in perfs] == ["PERF-001", "PERF-002", "PERF-003", "PERF-004"]


def test_my_tickets_empty(storage):
    register_user(storage, "U1")
    assert my_tickets(storage, "U1") == []


def test_status(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 50)
    s = get_status(storage, "U1", now=T_AFTER_RELEASE_001)
    assert s.points == 50
    assert s.is_vip is False
    assert s.daily_limit == 3
    assert s.today_ad_count == 0
