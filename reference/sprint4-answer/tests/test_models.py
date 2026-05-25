"""Sprint 0-4 通じてモデル不変条件をチェック。"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

from underidol.models import AdView, Performance, Ticket, User

JST = timezone(timedelta(hours=9))


def test_user_default_zero_points():
    assert User(user_id="U1").points == 0


def test_user_negative_points_raises():
    with pytest.raises(ValidationError):
        User(user_id="U1", points=-1)


def test_user_empty_id_raises():
    with pytest.raises(ValidationError):
        User(user_id="")


def test_user_vip_default_false():
    assert User(user_id="U1").is_vip is False


def test_performance_oversold_raises():
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P1",
            name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=5,
            sold_seats=6,
        )


def test_performance_naive_datetime_raises():
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P1",
            name="x",
            show_datetime=datetime(2026, 6, 7, 18, 0),  # naive
        )


def test_ticket_naive_datetime_raises():
    with pytest.raises(ValidationError):
        Ticket(
            user_id="U1",
            performance_id="P1",
            purchased_at=datetime(2026, 5, 22, 0, 30),  # naive
        )


def test_ad_view_naive_datetime_raises():
    with pytest.raises(ValidationError):
        AdView(user_id="U1", viewed_at=datetime(2026, 5, 20, 10, 0))  # naive
