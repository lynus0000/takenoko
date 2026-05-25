"""Sprint 1 完了条件 pytest（最小合否セット、10 件）。

走らせ方:
    cd users/<自分>/      # または cd reference/sprint1-answer/
    uv run pytest ../../tests/test_sprint1.py
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 5, 22, 9, 0, tzinfo=JST)


def test_user_model_imports():
    from underidol.models import User  # noqa: F401


def test_user_negative_points_raises():
    from underidol.models import User
    with pytest.raises(ValidationError):
        User(user_id="U1", points=-1)


def test_register_creates_user(empty_storage):
    from underidol.commands.register import register_user
    register_user(empty_storage, user_id="U1")
    users = empty_storage.load_users()
    assert "U1" in users
    assert users["U1"].points == 0


def test_register_duplicate_raises(empty_storage):
    from underidol.commands.register import register_user
    register_user(empty_storage, user_id="U1")
    with pytest.raises(ValueError):
        register_user(empty_storage, user_id="U1")


def test_watch_ad_adds_50_points(empty_storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(empty_storage, user_id="U1")
    watch_ad(empty_storage, user_id="U1", now=NOW)
    assert empty_storage.load_users()["U1"].points == 50


def test_watch_ad_unknown_user_raises(empty_storage):
    from underidol.commands.watch_ad import watch_ad
    with pytest.raises(ValueError):
        watch_ad(empty_storage, user_id="X", now=NOW)


def test_watch_ad_naive_raises(empty_storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(empty_storage, user_id="U1")
    with pytest.raises(ValueError):
        watch_ad(empty_storage, user_id="U1", now=datetime(2026, 5, 22, 9, 0))


def test_watch_ad_records_log(empty_storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(empty_storage, user_id="U1")
    watch_ad(empty_storage, user_id="U1", now=NOW)
    watch_ad(empty_storage, user_id="U1", now=NOW)
    assert len(empty_storage.load_ad_views()) == 2


def test_status_returns_points(empty_storage):
    from underidol.commands.queries import get_status
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(empty_storage, user_id="U1")
    watch_ad(empty_storage, user_id="U1", now=NOW)
    s = get_status(empty_storage, user_id="U1")
    assert s.points == 50


def test_status_unknown_user_raises(empty_storage):
    from underidol.commands.queries import get_status
    with pytest.raises(ValueError):
        get_status(empty_storage, user_id="X")
