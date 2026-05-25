"""広告視聴（Sprint 3 版: 日次制限を実装。INVARIANT-4）。"""

from __future__ import annotations

from datetime import datetime

from underidol.models import DAILY_AD_LIMIT, POINTS_PER_AD_VIEW, AdView
from underidol.storage import JsonStorage
from underidol.time_helpers import ensure_aware, is_same_jst_date


def watch_ad(storage: JsonStorage, user_id: str, now: datetime) -> int:
    ensure_aware(now, "now")

    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user = users[user_id]

    # Sprint 3: 日次上限チェック
    ad_views = storage.load_ad_views()
    today_count = sum(
        1
        for a in ad_views
        if a.user_id == user_id and is_same_jst_date(a.viewed_at, now)
    )
    if today_count >= DAILY_AD_LIMIT:
        raise ValueError(f"本日の広告視聴は上限（{DAILY_AD_LIMIT} 回）に達しました")

    user.points = user.points + POINTS_PER_AD_VIEW
    ad_views.append(AdView(user_id=user_id, viewed_at=now))

    storage.save_users(users)
    storage.save_ad_views(ad_views)
    return user.points
