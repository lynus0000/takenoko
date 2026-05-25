"""Sprint 2 完了条件 + 追加テスト（合計 15 件以上）。"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

from underidol.commands.buy import buy_ticket
from underidol.commands.queries import get_status, list_performances, my_tickets
from underidol.commands.register import register_user
from underidol.models import Performance, Ticket, User

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 5, 22, 9, 0, tzinfo=JST)


def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


# ---- モデル不変条件 ----
def test_performance_oversold_raises():
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P", name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=5, sold_seats=6,
        )


def test_performance_negative_sold_raises():
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P", name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=5, sold_seats=-1,
        )


def test_performance_capacity_zero_raises():
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P", name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=0,
        )


def test_user_purchased_performances_default_empty():
    assert User(user_id="U1").purchased_performances == set()


def test_ticket_naive_datetime_raises():
    with pytest.raises(ValidationError):
        Ticket(user_id="U1", performance_id="P", purchased_at=datetime(2026, 5, 22, 0, 0))


# ---- buy 正常系 ----
def test_buy_success(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    t = buy_ticket(storage, "U1", "PERF-001", now=NOW)
    assert t.performance_id == "PERF-001"
    assert storage.load_users()["U1"].points == 0
    assert "PERF-001" in storage.load_users()["U1"].purchased_performances
    assert storage.load_performances()["PERF-001"].sold_seats == 1


# ---- buy 境界値 ----
@pytest.mark.parametrize("user_points,should_succeed", [
    (0, False),
    (199, False),
    (200, True),
    (400, True),
])
def test_buy_point_boundary(storage, user_points, should_succeed):
    register_user(storage, "U1")
    _give_points(storage, "U1", user_points)
    if should_succeed:
        buy_ticket(storage, "U1", "PERF-001", now=NOW)
    else:
        with pytest.raises(ValueError, match="ポイントが足りません"):
            buy_ticket(storage, "U1", "PERF-001", now=NOW)


# ---- buy 異常系 ----
def test_buy_duplicate_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 400)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    with pytest.raises(ValueError, match="購入済み"):
        buy_ticket(storage, "U1", "PERF-001", now=NOW)


def test_buy_sold_out_raises(storage):
    for i in range(1, 6):
        register_user(storage, f"U{i}")
        _give_points(storage, f"U{i}", 200)
        buy_ticket(storage, f"U{i}", "PERF-001", now=NOW)
    register_user(storage, "U6")
    _give_points(storage, "U6", 200)
    with pytest.raises(ValueError, match="満席"):
        buy_ticket(storage, "U6", "PERF-001", now=NOW)


def test_buy_unknown_user_raises(storage):
    with pytest.raises(ValueError, match="ユーザーが見つかりません"):
        buy_ticket(storage, "U1", "PERF-001", now=NOW)


def test_buy_unknown_performance_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="公演が見つかりません"):
        buy_ticket(storage, "U1", "PERF-X", now=NOW)


def test_buy_naive_now_raises(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError, match="aware"):
        buy_ticket(storage, "U1", "PERF-001", now=datetime(2026, 5, 22, 9, 0))


# ---- 異なるユーザーは同じ公演を別々に買える ----
def test_buy_different_users_same_performance(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    register_user(storage, "U2")
    _give_points(storage, "U2", 200)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    buy_ticket(storage, "U2", "PERF-001", now=NOW)
    assert storage.load_performances()["PERF-001"].sold_seats == 2


# ---- queries ----
def test_list_performances(storage):
    perfs = list_performances(storage)
    assert [p.performance_id for p in perfs] == ["PERF-001", "PERF-002"]


def test_my_tickets(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 400)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    buy_ticket(storage, "U1", "PERF-002", now=NOW)
    ts = my_tickets(storage, "U1")
    assert {t.performance_id for t in ts} == {"PERF-001", "PERF-002"}


def test_status_includes_purchased(storage):
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    s = get_status(storage, "U1")
    assert "PERF-001" in s.purchased_performances
    assert s.points == 0
