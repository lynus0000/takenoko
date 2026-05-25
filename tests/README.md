# tests/ — 各 Sprint の完了条件 pytest

このディレクトリのテストは **新人の成果物に対して走る合否判定** です。
新人は自分の作業ディレクトリ（`users/<自分>/`）でテストを実行してください。

## 走らせ方

新人の作業ディレクトリで:

```bash
cd users/<自分>/
uv run pytest ../../tests/test_sprint0.py
uv run pytest ../../tests/test_sprint1.py
# ...
```

または `users/<自分>/pyproject.toml` の `[tool.pytest.ini_options]` で
`testpaths = ["../../tests"]` を設定して `uv run pytest -k sprint1` 等で実行。

## reference 実装で走らせる場合

`reference/sprintN-answer/` には各 Sprint 完了時の正解実装が含まれます。
担当者がテストの妥当性を確認したい場合:

```bash
cd reference/sprint1-answer
uv run pytest ../../tests/test_sprint1.py
```

reference の同階層に置かれた `tests/test_sprintN.py` は **より網羅的な reference 内テスト**で、
このディレクトリの `test_sprintN.py` は **新人合否判定の最小セット** です。

## 合否ルール

- 該当 Sprint の `test_sprintN.py` が全部 PASS すれば Sprint 完了
- `ruff check` でエラーなし、`mypy --strict src` で重大エラーなし
- 担当者の主観評価は入らない
