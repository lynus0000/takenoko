"""広告視聴コマンド。Sprint 1 で導入、Sprint 3 で日次制限を追加、Sprint 4 で VIP 対応。"""

from __future__ import annotations

from datetime import datetime

from underidol.models import POINTS_PER_AD_VIEW, AdView
from underidol.storage import JsonStorage
from underidol.time_helpers import is_same_jst_date


def watch_ad(storage: JsonStorage, user_id: str, now: datetime) -> int:
    """広告を 1 回視聴したことにして、ポイントを加算する。

    Returns:
        加算後の保有ポイント。

    Raises:
        ValueError: ユーザーが存在しない、または日次上限超過。
    """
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
    limit = user.daily_ad_limit()
    if today_count >= limit:
        raise ValueError(
            f"本日の広告視聴は上限（{limit} 回）に達しました"
        )

    # ポイント加算 + ログ追記
    user.points = user.points + POINTS_PER_AD_VIEW
    ad_views.append(AdView(user_id=user_id, viewed_at=now))

    # 全部成功してから保存
    storage.save_users(users)
    storage.save_ad_views(ad_views)

    return user.points
