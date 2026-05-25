"""Sprint 4 完了条件 pytest（案C 新ルール対応、AI 連携で導入された 3 つの仕様変更を検証）。

走らせ方:
    cd users/<自分>/      # または cd reference/sprint4-answer/
    uv run pytest ../../tests/test_sprint4.py

【検証対象の仕様変更】
- チケット 1: 広告ポイント 50 → 30
- チケット 2: VIP ユーザー（is_vip フィールド、視聴 5 回、価格 150pt）
- チケット 3: cancel コマンド（3 日前まで、50% 返金）

【時刻定数（新ルール: PERF-001 = 2026-06-13(土) 公演）】
  解禁: 2026-06-05 00:00 JST
  cancel 締切: 2026-06-10 18:00 JST（公演の 3 日前）
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pytest

JST = timezone(timedelta(hours=9))
T_AFTER_RELEASE = datetime(2026, 6, 5, 9, 0, tzinfo=JST)


def _give_points(storage, user_id, points):
    users = storage.load_users()
    users[user_id].points = points
    storage.save_users(users)


# ---- チケット 1: 広告ポイント 30 ----
def test_watch_ad_now_30_points(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=T_AFTER_RELEASE)
    assert storage.load_users()["U1"].points == 30


# ---- チケット 2: VIP ----
def test_user_is_vip_field_exists():
    from underidol.models import User
    assert "is_vip" in User.model_fields


def test_user_is_vip_default_false():
    from underidol.models import User
    assert User(user_id="U1").is_vip is False


def test_vip_watch_ad_5_times(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1", is_vip=True)
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(5):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    assert storage.load_users()["U1"].points == 30 * 5


def test_vip_watch_ad_6th_raises(storage):
    from underidol.commands.register import register_user
    from underidol.commands.watch_ad import watch_ad
    register_user(storage, "U1", is_vip=True)
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for h in range(5):
        watch_ad(storage, "U1", now=base + timedelta(hours=h))
    with pytest.raises(ValueError):
        watch_ad(storage, "U1", now=base + timedelta(hours=5))


def test_vip_ticket_price_150(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1", is_vip=True)
    _give_points(storage, "U1", 150)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE)
    assert storage.load_users()["U1"].points == 0


# ---- チケット 3: cancel ----
def test_cancel_refund_50pct_normal(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.cancel import cancel_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE)
    # 公演 = 2026-06-13 18:00、3 日前 = 2026-06-10 18:00 までキャンセル可
    pts = cancel_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 9, 12, 0, tzinfo=JST))
    assert pts == 100
    assert storage.load_performances()["PERF-001"].sold_seats == 0


def test_cancel_after_deadline_raises(storage):
    from underidol.commands.buy import buy_ticket
    from underidol.commands.cancel import cancel_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    _give_points(storage, "U1", 200)
    buy_ticket(storage, "U1", "PERF-001", now=T_AFTER_RELEASE)
    with pytest.raises(ValueError):
        cancel_ticket(
            storage, "U1", "PERF-001",
            now=datetime(2026, 6, 10, 18, 0, 1, tzinfo=JST),
        )


def test_cancel_no_ticket_raises(storage):
    from underidol.commands.cancel import cancel_ticket
    from underidol.commands.register import register_user
    register_user(storage, "U1")
    with pytest.raises(ValueError):
        cancel_ticket(storage, "U1", "PERF-001", now=datetime(2026, 6, 9, 12, 0, tzinfo=JST))
