"""読み取り専用クエリ（Sprint 1 版: status のみ）。"""

from __future__ import annotations

from dataclasses import dataclass

from underidol.storage import JsonStorage


@dataclass
class UserStatus:
    user_id: str
    points: int


def get_status(storage: JsonStorage, user_id: str) -> UserStatus:
    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user = users[user_id]
    return UserStatus(user_id=user.user_id, points=user.points)
