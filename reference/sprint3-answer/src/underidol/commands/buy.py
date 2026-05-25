"""チケット購入（Sprint 3 版: 解禁チェック追加）。"""

from __future__ import annotations

from datetime import datetime

from underidol.models import TICKET_PRICE, Ticket
from underidol.storage import JsonStorage
from underidol.time_helpers import ensure_aware, release_datetime_for_show


def buy_ticket(
    storage: JsonStorage,
    user_id: str,
    performance_id: str,
    now: datetime,
) -> Ticket:
    ensure_aware(now, "now")

    users = storage.load_users()
    if user_id not in users:
        raise ValueError(f"ユーザーが見つかりません: {user_id}")
    user = users[user_id]

    performances = storage.load_performances()
    if performance_id not in performances:
        raise ValueError(f"公演が見つかりません: {performance_id}")
    perf = performances[performance_id]

    # Sprint 3: 解禁チェック
    release = release_datetime_for_show(perf.show_datetime)
    if now < release:
        raise ValueError(
            f"公演 {performance_id} はまだ販売開始前です。解禁: {release.isoformat()}"
        )

    if performance_id in user.purchased_performances:
        raise ValueError(f"すでにチケットを購入済みです: {performance_id}")

    if perf.sold_seats >= perf.capacity:
        raise ValueError(f"公演 {performance_id} は満席です")

    if user.points < TICKET_PRICE:
        raise ValueError(
            f"ポイントが足りません。必要: {TICKET_PRICE}pt、保有: {user.points}pt"
        )

    # 集約更新（全部 in-memory → 一括 save）
    user.points = user.points - TICKET_PRICE
    user.purchased_performances = user.purchased_performances | {performance_id}

    new_perf = perf.model_copy(update={"sold_seats": perf.sold_seats + 1})
    performances[performance_id] = new_perf

    tickets = storage.load_tickets()
    ticket = Ticket(user_id=user_id, performance_id=performance_id, purchased_at=now)
    tickets.append(ticket)

    storage.save_users(users)
    storage.save_performances(performances)
    storage.save_tickets(tickets)

    return ticket
