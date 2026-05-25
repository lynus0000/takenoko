"""
templates/cli-skeleton.py

Sprint 1 以降で使う Typer CLI の「空の骨格」テンプレ。
新人はこれを users/<自分>/src/underidol/cli.py にコピーして埋めていく。

【ゴール】
  underidol register --user-id U1
  underidol watch-ad --user-id U1
  underidol status --user-id U1
  などのサブコマンドが --help で表示される最小形を作る。

【教育的コメント】
  - Typer は Click を引数アノテーションで包んだもの
  - 「型ヒント = CLI のスキーマ」というのが Typer の思想
  - Click や argparse は本研修では使わない（CLAUDE.md §2）
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import typer

app = typer.Typer(
    help="地下アイドル単独公演チケット CLI",
    no_args_is_help=True,
)


# ---- グローバルオプションを受け取るためのコンテキスト ----
# 実装の際は @app.callback() を使うのが Typer 流。
# ここでは雛形だけ書く。
@app.callback()
def main(
    ctx: typer.Context,
    now: str | None = typer.Option(
        None,
        "--now",
        help="現在時刻を上書き（ISO8601、タイムゾーン必須）。例: 2026-05-22T00:00:00+09:00",
    ),
    data_dir: Path = typer.Option(
        Path("./data"),
        "--data-dir",
        help="JSON データ保存先ディレクトリ",
    ),
) -> None:
    """グローバルオプションを ctx.obj に詰める。"""
    # TODO: now が None なら datetime.now(JST) を使う実装にする（Sprint 3）
    # TODO: data_dir を Storage に渡す
    ctx.obj = {"now": now, "data_dir": data_dir}


@app.command()
def register(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id", help="ユーザー ID"),
) -> None:
    """ユーザーを新規登録する。"""
    # TODO: Sprint 1 で実装
    typer.echo(f"register: {user_id} (未実装)")


@app.command(name="watch-ad")
def watch_ad(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    """広告を視聴する。50pt が付与される。"""
    # TODO: Sprint 1 で実装
    typer.echo(f"watch-ad: {user_id} (未実装)")


@app.command(name="list-performances")
def list_performances(ctx: typer.Context) -> None:
    """購入可能な公演を一覧表示する。"""
    # TODO: Sprint 2 で実装
    typer.echo("list-performances (未実装)")


@app.command()
def buy(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
    performance_id: str = typer.Option(..., "--performance-id"),
) -> None:
    """公演のチケットを購入する。"""
    # TODO: Sprint 2 で実装、Sprint 3 で解禁チェック追加
    typer.echo(f"buy: {user_id} -> {performance_id} (未実装)")


@app.command(name="my-tickets")
def my_tickets(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    """自分の購入済みチケット一覧を表示する。"""
    # TODO: Sprint 2 で実装
    typer.echo(f"my-tickets: {user_id} (未実装)")


@app.command()
def status(
    ctx: typer.Context,
    user_id: str = typer.Option(..., "--user-id"),
) -> None:
    """ポイント・本日の視聴回数・購入済みチケットを表示する。"""
    # TODO: Sprint 1 で実装
    typer.echo(f"status: {user_id} (未実装)")


if __name__ == "__main__":
    app()
