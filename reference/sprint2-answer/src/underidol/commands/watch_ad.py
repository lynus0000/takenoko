"""広告視聴（Sprint 2 版: 日次制限なし、Sprint 3 で追加予定）。"""

from __future__ import annotations

from datetime import datetime

from underidol.models import POINTS_PER_AD_VIEW, AdView
from underidol.storage import JsonStorage
from underidol.time_helpers import ensure_aware


def watch_ad(storage: JsonStorage, user_id: str, now: datetime) -> int:
    ensure_aware(now, "now")

    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user = users[user_id]
    user.points = user.points + POINTS_PER_AD_VIEW

    ad_views = storage.load_ad_views()
    ad_views.append(AdView(user_id=user_id, viewed_at=now))

    storage.save_users(users)
    storage.save_ad_views(ad_views)
    return user.points
