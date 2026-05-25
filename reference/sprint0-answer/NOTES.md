# Sprint 0 reference NOTES

## このディレクトリの中身

- `invariants.md`: 不変条件抽出の正解例（9 個 + 暗黙 9 個）
- `data_models_skeleton.py`: Pydantic skeleton の正解例

## 解禁タイミング

Sprint 0 が終わり、各新人が自分の `invariants.md` を提出した時点で担当者が開放。
新人は `templates/diff-with-answer.md` を埋めて、自分との差分を言語化する。

## 動作確認

このディレクトリ単体では pytest を走らせる必要はない（Sprint 0 は実装なし）。
ただし `data_models_skeleton.py` 自体は import できることだけ確認しておく:

```bash
cd reference/sprint0-answer
uv run --with pydantic python -c "from data_models_skeleton import User, Performance, Ticket, AdView; print('OK')"
```
