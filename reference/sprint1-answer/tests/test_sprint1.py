"""Sprint 1 完了条件 + 追加テスト（合計 10 件以上）。"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest
from pydantic import ValidationError

from underidol.commands.queries import get_status
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad
from underidol.models import AdView, User

JST = timezone(timedelta(hours=9))
NOW = datetime(2026, 5, 22, 9, 0, tzinfo=JST)


# ---- モデル ----
def test_user_negative_points_raises():
    with pytest.raises(ValidationError):
        User(user_id="U1", points=-1)


def test_user_empty_id_raises():
    with pytest.raises(ValidationError):
        User(user_id="")


def test_ad_view_naive_datetime_raises():
    with pytest.raises(ValidationError):
        AdView(user_id="U1", viewed_at=datetime(2026, 5, 22, 9, 0))


# ---- register ----
def test_register_creates_user(storage):
    register_user(storage, user_id="U1")
    users = storage.load_users()
    assert "U1" in users
    assert users["U1"].points == 0


def test_register_duplicate_raises(storage):
    register_user(storage, user_id="U1")
    with pytest.raises(ValueError, match="すでに存在"):
        register_user(storage, user_id="U1")


def test_register_persists_across_storage_reload(storage, tmp_path):
    register_user(storage, user_id="U1")
    from underidol.storage import JsonStorage
    storage2 = JsonStorage(tmp_path)
    assert "U1" in storage2.load_users()


# ---- watch-ad ----
def test_watch_ad_adds_50_points(storage):
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=NOW)
    assert storage.load_users()["U1"].points == 50


def test_watch_ad_unknown_user_raises(storage):
    with pytest.raises(ValueError, match="ユーザーが見つかりません"):
        watch_ad(storage, user_id="X", now=NOW)


def test_watch_ad_naive_now_raises(storage):
    register_user(storage, user_id="U1")
    with pytest.raises(ValueError, match="aware"):
        watch_ad(storage, user_id="U1", now=datetime(2026, 5, 22, 9, 0))


def test_watch_ad_multiple_times_unbounded(storage):
    """Sprint 1 では日次制限なし（INVARIANT-4 は Sprint 3）。"""
    register_user(storage, user_id="U1")
    for _ in range(10):
        watch_ad(storage, user_id="U1", now=NOW)
    assert storage.load_users()["U1"].points == 500


def test_watch_ad_records_log(storage):
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=NOW)
    watch_ad(storage, user_id="U1", now=NOW)
    assert len(storage.load_ad_views()) == 2


# ---- status ----
def test_status_returns_points(storage):
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=NOW)
    s = get_status(storage, user_id="U1")
    assert s.user_id == "U1"
    assert s.points == 50


def test_status_unknown_user_raises(storage):
    with pytest.raises(ValueError, match="ユーザーが見つかりません"):
        get_status(storage, user_id="X")
