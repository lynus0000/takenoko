"""広告視聴（Sprint 1 版: 日次制限なし）。"""

from __future__ import annotations

from datetime import datetime

from underidol.models import POINTS_PER_AD_VIEW, AdView
from underidol.storage import JsonStorage
from underidol.time_helpers import ensure_aware


def watch_ad(storage: JsonStorage, user_id: str, now: datetime) -> int:
    """広告 1 回視聴 → +50pt。

    Sprint 1 では「1 日 3 回まで」の制限は実装しない（INVARIANT-4 は Sprint 3 へ）。
    """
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
