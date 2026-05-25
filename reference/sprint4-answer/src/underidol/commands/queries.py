"""読み取り専用クエリ: list-performances, my-tickets, status."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from underidol.models import Performance, Ticket
from underidol.storage import JsonStorage
from underidol.time_helpers import is_same_jst_date


def list_performances(storage: JsonStorage) -> list[Performance]:
    perfs = storage.load_performances()
    return sorted(perfs.values(), key=lambda p: p.show_datetime)


def my_tickets(storage: JsonStorage, user_id: str) -> list[Ticket]:
    return [t for t in storage.load_tickets() if t.user_id == user_id]


@dataclass
class UserStatus:
    user_id: str
    points: int
    is_vip: bool
    today_ad_count: int
    daily_limit: int
    purchased_performances: list[str]


def get_status(storage: JsonStorage, user_id: str, now: datetime) -> UserStatus:
    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user = users[user_id]
    ad_views = storage.load_ad_views()
    today_count = sum(
        1
        for a in ad_views
        if a.user_id == user_id and is_same_jst_date(a.viewed_at, now)
    )
    return UserStatus(
        user_id=user.user_id,
        points=user.points,
        is_vip=user.is_vip,
        today_ad_count=today_count,
        daily_limit=user.daily_ad_limit(),
        purchased_performances=sorted(user.purchased_performances),
    )
