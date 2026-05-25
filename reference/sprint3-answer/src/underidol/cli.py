"""Typer CLI（Sprint 3 版: 時刻ロジック反映、status に today_ad_count 追加）。"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import typer

from underidol.commands.buy import buy_ticket
from underidol.commands.queries import get_status, list_performances, my_tickets
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad
from underidol.storage import JsonStorage
from underidol.time_helpers import JST, ensure_aware

app = typer.Typer(help="地下アイドル CLI (Sprint 2)", no_args_is_help=True)


def _resolve_now(now_str: str | None) -> datetime:
    if now_str is None:
        return datetime.now(JST)
    return ensure_aware(datetime.fromisoformat(now_str), "--now")


@app.callback()
def main(
    ctx: typer.Context,
    now: str | None = typer.Option(None, "--now"),
    data_dir: Path = typer.Option(Path("./data"), "--data-dir"),
) -> None:
    ctx.obj = {"now": _resolve_now(now), "storage": JsonStorage(data_dir)}


@app.command()
def register(ctx: typer.Context, user_id: str = typer.Option(..., "--user-id")) -> None:
    register_user(ctx.obj["storage"], user_id=user_id)
    typer.echo(f"登録しました: {user_id}")


@app.command(name="watch-ad")
def watch_ad_cmd(ctx: typer.Context, user_id: str = typer.Option(..., "--user-id")) -> None:
    points = watch_ad(ctx.obj["storage"], user_id=user_id, now=ctx.obj["now"])
    typer.echo(f"広告視聴完了。保有ポイント: {points}pt")


@app.command(name="list-performances")
def list_performances_cmd(ctx: typer.Context) -> None:
    for p in list_performances(ctx.obj["storage"]):
        typer.echo(
            f"{p.performance_id}: {p.name} @ {p.show_datetime.isoformat()} "
            f"({p.sold_seats}/{p.capacity})"
        )


@app.command()
def buy(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
    performance_id: str = typer.Option(..., "--performance-id"),
) -> None:
    t = buy_ticket(
        ctx.obj["storage"],
        user_id=user_id,
        performance_id=performance_id,
        now=ctx.obj["now"],
    )
    typer.echo(f"購入完了: {t.performance_id} @ {t.purchased_at.isoformat()}")


@app.command(name="my-tickets")
def my_tickets_cmd(ctx: typer.Context, user_id: str = typer.Option(..., "--user-id")) -> None:
    tickets = my_tickets(ctx.obj["storage"], user_id=user_id)
    if not tickets:
        typer.echo("購入済みチケットはありません。")
        return
    for t in tickets:
        typer.echo(f"{t.performance_id} @ {t.purchased_at.isoformat()}")


@app.command()
def status(ctx: typer.Context, user_id: str = typer.Option(..., "--user-id")) -> None:
    s = get_status(ctx.obj["storage"], user_id=user_id, now=ctx.obj["now"])
    typer.echo(
        f"user={s.user_id} pts={s.points} "
        f"今日の広告={s.today_ad_count}/{s.daily_limit} "
        f"購入={','.join(s.purchased_performances) or '-'}"
    )


if __name__ == "__main__":
    app()
