"""Sprint 2 完了条件 pytest（最小合否セット、15 件）。

走らせ方:
    cd users/<自分>/      # または cd reference/sprint2-answer/
    uv run pytest ../../tests/test_sprint2.py
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 6, 5, 9, 0, tzinfo=JST)


def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


def test_performance_oversold_raises():
    from underidol.models import Performance
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P", name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=5, sold_seats=6,
        )


def test_performance_capacity_zero_raises():
    from underidol.models import Performance
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P", name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=0,
        )


def test_user_purchased_performances_default_empty():
    from underidol.models import User
    assert User(user_id="U1").purchased_performances == set()


def test_ticket_naive_datetime_raises():
    from underidol.models import Ticket
    with pytest.raises(ValidationError):
        Ticket(user_id="U1", performance_id="P", purchased_at=datetime(2026, 6, 5, 0, 0))


def test_buy_success(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    assert storage.load_users()["U1"].points == 0
    assert storage.load_performances()["PERF-001"].sold_seats == 1


@pytest.mark.parametrize("user_points,should_succeed", [
    (0, False),
    (199, False),
    (200, True),
])
def test_buy_point_boundary(storage, user_points, should_succeed):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", user_points)
    if should_succeed:
        buy_ticket(storage, "U1", "PERF-001", now=NOW)
    else:
        with pytest.raises(ValueError):
            buy_ticket(storage, "U1", "PERF-001", now=NOW)


def test_buy_duplicate_raises(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 400)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    with pytest.raises(ValueError):
        buy_ticket(storage, "U1", "PERF-001", now=NOW)


def test_buy_sold_out_raises(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    for i in range(1, 6):
        register_user(storage, f"U{i}")
        _give_points(storage, f"U{i}", 200)
        buy_ticket(storage, f"U{i}", "PERF-001", now=NOW)
    register_user(storage, "U6")
    _give_points(storage, "U6", 200)
    with pytest.raises(ValueError):
        buy_ticket(storage, "U6", "PERF-001", now=NOW)


def test_buy_unknown_user_raises(storage):
    from underidol.commands.buy import buy_ticket
    with pytest.raises(ValueError):
        buy_ticket(storage, "U1", "PERF-001", now=NOW)


def test_buy_unknown_performance_raises(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    with pytest.raises(ValueError):
        buy_ticket(storage, "U1", "PERF-X", now=NOW)


def test_list_performances(storage):
    from underidol.commands.queries import list_performances
    perfs = list_performances(storage)
    assert {p.performance_id for p in perfs} >= {"PERF-001", "PERF-002"}


def test_my_tickets(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.queries import my_tickets
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=NOW)
    ts = my_tickets(storage, "U1")
    assert {t.performance_id for t in ts} == {"PERF-001"}
