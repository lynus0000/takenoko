# Easy 02: CLI のヘルプメッセージを充実させる

## 目的

Typer の良さを引き出す。`--help` だけで仕様が読めるレベルにする。

## やること

1. `app = typer.Typer(help="...")` の help を 3 行以上で書く
2. 各 `@app.command()` に `help=` を書く
3. 各 `typer.Option(...)` に `help=` を書く
4. `uv run underidol --help` と `uv run underidol buy --help` で出る内容が
   仕様書を読まなくてもわかるレベルにする

## 完了条件

- `--help` の出力が「新人ではない人」が読んでも理解できる
- 担当者に画面を見せて 1 分でレビュー

## 学び

- CLI = ドキュメント。help を真面目に書くと運用が楽になる
