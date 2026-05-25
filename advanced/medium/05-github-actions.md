# Medium 05: GitHub Actions で CI を組む

## 目的

push のたびにテストが自動で走る体験。本番リポジトリでは標準。

## やること

1. `.github/workflows/test.yml` を作る
2. `push` と `pull_request` でトリガー
3. `uv sync --extra dev` → `uv run pytest` → `uv run ruff check` → `uv run mypy --strict src` を走らせる
4. 失敗するブランチを作って、CI で赤くなることを確認
5. main マージ前に CI 通過を必須にする設定（branch protection）

## 完了条件

- ブランチを push したら CI が走る
- 失敗を検知できる

## ヒント

- `actions/setup-python` ではなく **`astral-sh/setup-uv`** を使う
- secrets は不要（テストだけ）

## 学び

- CI = 機械的な合否判定の自動化
- 「テストを書く」ことの本当の意味（人間が走らせなくても自動で守られる）
