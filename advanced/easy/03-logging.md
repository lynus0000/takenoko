# Easy 03: logging を導入する

## 目的

`print` ではなく `logging` モジュールを使う体験。本番系で必須。

## やること

1. `src/underidol/log.py` を作って `logger = logging.getLogger("underidol")` を export
2. `commands/` 内の主要操作（register、buy、cancel）で `logger.info(...)` を呼ぶ
3. CLI に `--log-level` オプションを追加
4. `--log-level DEBUG` で詳細ログが出ることをテスト

## 完了条件

- `uv run underidol --log-level INFO register --user-id U1` で 1 行ログが出る
- テストで `caplog` fixture を使ってログ内容を assert する

## 学び

- print と logger の違い: ログレベル、ファイル出力、フォーマット
