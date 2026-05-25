"""チケットキャンセルコマンド。Sprint 4 で新規追加。

仕様:
  - 公演日の 3 日前までキャンセル可能
  - キャンセル時、ポイントは 50% 返金（VIP は 75pt、通常は 100pt）
  - sold_seats を 1 減らし、user.purchased_performances から外す
"""

from __future__ import annotations

from datetime import datetime, timedelta

from underidol.models import CANCEL_REFUND_RATIO, User
from underidol.storage import JsonStorage
from underidol.time_helpers import JST, ensure_aware

CANCEL_DEADLINE_DAYS = 3


def cancel_ticket(
    storage: JsonStorage,
    user_id: str,
    performance_id: str,
    now: datetime,
) -> int:
    """チケットを 1 枚キャンセルする。

    Returns:
        返金後の保有ポイント。

    Raises:
        ValueError: ユーザー / 公演 / チケット不在、または締切超過。
    """
    ensure_aware(now, "now")

    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user: User = users[user_id]

    performances = storage.load_performances()
    if performance_id not in performances:
        raise ValueError(f"公演が見つかりません: {performance_id}")
    perf = performances[performance_id]

    if performance_id not in user.purchased_performances:
        raise ValueError(f"購入済みチケットがありません: {performance_id}")

    # 締切チェック: 公演日時の 3 日前まで
    deadline = perf.show_datetime - timedelta(days=CANCEL_DEADLINE_DAYS)
    if now > deadline:
        raise ValueError(
            f"キャンセル期限を過ぎています。期限: {deadline.astimezone(JST).isoformat()}"
        )

    # 返金額計算
    price = user.ticket_price()
    refund = int(price * CANCEL_REFUND_RATIO)

    # 集約更新
    user.points = user.points + refund
    user.purchased_performances = user.purchased_performances - {performance_id}

    new_perf = perf.model_copy(update={"sold_seats": max(0, perf.sold_seats - 1)})
    performances[performance_id] = new_perf

    tickets = storage.load_tickets()
    tickets = [
        t for t in tickets
        if not (t.user_id == user_id and t.performance_id == performance_id)
    ]

    storage.save_users(users)
    storage.save_performances(performances)
    storage.save_tickets(tickets)

    return user.points
