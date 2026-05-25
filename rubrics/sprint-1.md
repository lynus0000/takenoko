# Rubric: Sprint 1 — User と AdView

> 担当者向け。

---

## 機械評価（合否判定）

```bash
cd users/<新人名>/
uv run pytest ../../tests/test_sprint1.py -v       # 完了条件
uv run pytest tests/test_sprint1.py -v             # 新人自作テスト
uv run ruff check .
uv run mypy --strict src
```

すべて PASS で **Sprint 1 合格**。

- [ ] 完了条件 pytest（10 件）全 PASS
- [ ] 自作テストが 10 個以上
- [ ] ruff エラー 0（warning OK）
- [ ] mypy --strict で重大エラーなし

---

## 担当者観察項目（評価ではなく記録）

| 観察ポイント | 1〜5 | メモ |
|---|---|---|
| 関数が副作用と戻り値、どちらでロジックを表現しているか（どちらでも可、意識しているか） |  |  |
| `now` を引数で受け取る設計になっているか（Sprint 3 への布石） |  |  |
| ファイル書き込みのタイミングを意識しているか |  |  |
| エラーメッセージが日本語で意味あるものか |  |  |
| 異常系テストを書いているか（正常系だけでない） |  |  |
| Typer の慣用（型ヒントで CLI スキーマ）を理解しているか |  |  |
| AI への依頼が具体的か |  |  |
| エラーメッセージを読んでから動いているか |  |  |
| 同期との対話量（質問・教え合い） |  |  |

---

## Sprint 1 で特に見たいこと

### `now` を引数で受け取っているか

`watch_ad(storage, user_id, now: datetime)` のシグネチャになっていれば OK。
`watch_ad(storage, user_id)` で内部 `datetime.now()` を呼んでいる場合、Sprint 3 で必ず詰まる。
**ここで指摘するのではなく Sprint 3 で詰まらせるのが教育的**。担当者は黙ってメモする。

### 副作用と戻り値の好み

Pydantic Model を再生成して返すか（イミュータブル指向）、mutate するか（オブジェクト指向）。
本人がどちらか選んで一貫性があれば OK。混在しているなら次 Sprint で指摘。

---

## ペアトーク（15:00）の話題

- 「あなたの `register` 関数は副作用ですか？戻り値ですか？」
- 「もし `now` を引数で受け取らなかったら、テストはどう書きますか？」

---

## reference との差分

Sprint 1 終了後、`reference/sprint1-answer/` を開放。
新人が `memo.md` に「自分と reference の違い」を 5 行書くまでが Sprint 1。

---

## ちゅんに上げる事項

- `now` を引数で受け取らない新人が **複数いる** 場合 → Day 5 マテリアルの強化検討
- Typer の使い方で全員が同じ質問 → templates の改善材料
