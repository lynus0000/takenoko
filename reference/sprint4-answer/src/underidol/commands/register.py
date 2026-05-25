"""ユーザー登録コマンド。Sprint 1 で導入。"""

from __future__ import annotations

from underidol.models import User
from underidol.storage import JsonStorage


def register_user(storage: JsonStorage, user_id: str, is_vip: bool = False) -> User:
    """新規ユーザーを登録する。

    Raises:
        ValueError: 既に同じ user_id のユーザーが存在する。
    """
    users = storage.load_users()
    if user_id in users:
        raise ValueError(f"ユーザーはすでに存在します: {user_id}")
    user = User(user_id=user_id, is_vip=is_vip)
    users[user_id] = user
    storage.save_users(users)
    return user
