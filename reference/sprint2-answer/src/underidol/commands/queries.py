"""読み取り専用クエリ（Sprint 2 版）。"""

from __future__ import annotations

from dataclasses import dataclass

from underidol.models import Performance, Ticket
from underidol.storage import JsonStorage


def list_performances(storage: JsonStorage) -> list[Performance]:
    perfs = storage.load_performances()
    return sorted(perfs.values(), key=lambda p: p.show_datetime)


def my_tickets(storage: JsonStorage, user_id: str) -> list[Ticket]:
    return [t for t in storage.load_tickets() if t.user_id == user_id]


@dataclass
class UserStatus:
    user_id: str
    points: int
    purchased_performances: list[str]


def get_status(storage: JsonStorage, user_id: str) -> UserStatus:
    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    u = users[user_id]
    return UserStatus(
        user_id=u.user_id,
        points=u.points,
        purchased_performances=sorted(u.purchased_performances),
    )
