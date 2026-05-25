"""ユーザー登録（Sprint 1 から変更なし）。"""

from __future__ import annotations

from underidol.models import User
from underidol.storage import JsonStorage


def register_user(storage: JsonStorage, user_id: str) -> User:
    users = storage.load_users()
    if user_id in users:
        raise ValueError(f"ユーザーはすでに存在します: {user_id}")
    user = User(user_id=user_id)
    users[user_id] = user
    storage.save_users(users)
    return user
