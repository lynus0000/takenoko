"""チケット購入コマンド。

Sprint 2 で導入（不変条件 2/3/7/9）、Sprint 3 で解禁チェック、Sprint 4 で VIP 価格対応。
"""

from __future__ import annotations

from datetime import datetime

from underidol.models import Performance, Ticket, User
from underidol.storage import JsonStorage
from underidol.time_helpers import ensure_aware, release_datetime_for_show


def buy_ticket(
    storage: JsonStorage,
    user_id: str,
    performance_id: str,
    now: datetime,
) -> Ticket:
    """チケットを 1 枚購入する。

    Raises:
        ValueError: ユーザー / 公演不在、解禁前、重複購入、ポイント不足、満席、いずれか。
    """
    ensure_aware(now, "now")

    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user: User = users[user_id]

    performances = storage.load_performances()
    if performance_id not in performances:
        raise ValueError(f"公演が見つかりません: {performance_id}")
    perf: Performance = performances[performance_id]

    # 解禁チェック（Sprint 3 で追加）
    release = release_datetime_for_show(perf.show_datetime)
    if now < release:
        raise ValueError(
            f"公演 {performance_id} はまだ販売開始前です。解禁: {release.isoformat()}"
        )

    # 重複購入チェック
    if performance_id in user.purchased_performances:
        raise ValueError(f"すでにチケットを購入済みです: {performance_id}")

    # 満席チェック
    if perf.sold_seats >= perf.capacity:
        raise ValueError(f"公演 {performance_id} は満席です")

    # ポイントチェック（Sprint 4 で VIP 価格対応）
    price = user.ticket_price()
    if user.points < price:
        raise ValueError(
            f"ポイントが足りません。必要: {price}pt、保有: {user.points}pt"
        )

    # ---- ここから集約更新（全部 in-memory で完了させてから一括 save） ----
    user.points = user.points - price
    user.purchased_performances = user.purchased_performances | {performance_id}

    new_perf = perf.model_copy(update={"sold_seats": perf.sold_seats + 1})
    performances[performance_id] = new_perf

    tickets = storage.load_tickets()
    ticket = Ticket(user_id=user_id, performance_id=performance_id, purchased_at=now)
    tickets.append(ticket)

    # 全部 in-memory で更新できたので保存
    storage.save_users(users)
    storage.save_performances(performances)
    storage.save_tickets(tickets)

    return ticket
