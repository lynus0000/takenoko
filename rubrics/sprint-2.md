# Rubric: Sprint 2 — Performance と Ticket

> 担当者向け。

---

## 機械評価（合否判定）

```bash
cd users/<新人名>/
uv run pytest ../../tests/test_sprint2.py -v       # 完了条件
uv run pytest tests/test_sprint2.py -v             # 新人自作テスト
uv run ruff check .
uv run mypy --strict src
```

- [ ] 完了条件 pytest（14 件）全 PASS
- [ ] 自作テストが 15 個以上
- [ ] **少なくとも 1 つは `pytest.mark.parametrize` を使っている**
- [ ] ruff エラー 0
- [ ] mypy --strict で重大エラーなし

---

## 担当者観察項目

| 観察ポイント | 1〜5 | メモ |
|---|---|---|
| 「同一公演 1 人 1 枚」を User 側で表現したか Ticket 側か（どちらでも可、意識的か） |  |  |
| ポイント不足を `if` で書いたか、型に押し込めようとしたか |  |  |
| エラーメッセージが原因を特定できる粒度か |  |  |
| 複数集約の保存順序を意識しているか |  |  |
| 境界値テスト（199, 200 など）を書いているか |  |  |
| capacity と sold_seats の関係を `model_validator` で表現しているか |  |  |

---

## Sprint 2 で特に見たいこと

### 集約境界の選択

「同一公演 1 人 1 枚」の判定をどこで行うか:

- **User 側**: `user.purchased_performances` に `performance_id` を持つ（reference 方式）
- **Ticket 側**: `tickets` 全体を走査して `(user_id, performance_id)` のペアを探す
- **両方**: 冗長だが確実

どれを選んでも「なぜそれを選んだか」を説明できれば OK。

### エラーメッセージの質

❌ 弱い例: `Error`、`Invalid`、`Not allowed`
✅ 強い例: `ポイントが足りません。必要: 200pt、保有: 150pt`

数値や ID を **メッセージに埋め込んでいる**かを見る。

### 複数集約の更新順序

`buy` で User の points 減算、Performance の sold_seats 増加、Ticket 追加が一度に起こる。
中途半端な保存で壊れないか、新人がどう設計したか観察:

- 「全部 in-memory で更新 → 全部成功したら順に save」順
- それとも各 save を 1 つずつ

reference は前者。後者でも「途中で例外が出ない保証」があれば OK。

---

## 朝の講義（Day 9）

担当者は [lectures/ddd-and-boundary-value-testing.md](../lectures/ddd-and-boundary-value-testing.md) を
朝 30 分で読み合わせる。

---

## reference との差分

Sprint 2 終了後、`reference/sprint2-answer/` を開放。

---

## ちゅんに上げる事項

- 全員が同じ集約境界の選択をした場合 → 教材が誘導しすぎていないか確認
- パラメタライズドテストを全員が書けない場合 → Day 5 教材の補強
