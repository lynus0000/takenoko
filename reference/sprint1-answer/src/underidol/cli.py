"""Typer CLI（Sprint 1 版: register, watch-ad, status）。"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import typer

from underidol.commands.queries import get_status
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad
from underidol.storage import JsonStorage
from underidol.time_helpers import JST, ensure_aware

app = typer.Typer(help="地下アイドル CLI (Sprint 1)", no_args_is_help=True)


def _resolve_now(now_str: str | None) -> datetime:
    if now_str is None:
        return datetime.now(JST)
    dt = datetime.fromisoformat(now_str)
    return ensure_aware(dt, "--now")


@app.callback()
def main(
    ctx: typer.Context,
    now: str | None = typer.Option(None, "--now"),
    data_dir: Path = typer.Option(Path("./data"), "--data-dir"),
) -> None:
    ctx.obj = {"now": _resolve_now(now), "storage": JsonStorage(data_dir)}


@app.command()
def register(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    register_user(ctx.obj["storage"], user_id=user_id)
    typer.echo(f"登録しました: {user_id}")


@app.command(name="watch-ad")
def watch_ad_cmd(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    points = watch_ad(ctx.obj["storage"], user_id=user_id, now=ctx.obj["now"])
    typer.echo(f"広告視聴完了。保有ポイント: {points}pt")


@app.command()
def status(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    s = get_status(ctx.obj["storage"], user_id=user_id)
    typer.echo(f"user={s.user_id} pts={s.points}")


if __name__ == "__main__":
    app()
