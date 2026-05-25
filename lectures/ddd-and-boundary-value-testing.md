# Day 9 朝の講義: 集約境界と境界値テスト

> 担当者が新人 7 名に向けて 30 分で話すスクリプト風資料。
> Sprint 2 の朝、コーヒーを飲みながら読み合わせる。

---

## このドキュメントの使い方

- 担当者は「読み上げる」のではなく、**質問を投げて新人に考えさせる**
- 30 分の内訳: 集約境界 15 分、境界値テスト 10 分、Q&A 5 分

---

## Part 1: 集約境界（15 分）

### 問い: 「同一公演 1 人 1 枚」、どこにこのルールを書きますか？

ホワイトボード（または紙）に書き出して、新人に手を挙げさせる:

- (A) `User.purchased_performances: set[str]` を持って、buy のときに「すでにあるか」を見る
- (B) `Ticket` 一覧全体を走査して、`(user_id, performance_id)` のペアを探す
- (C) `Performance.buyers: set[str]` を持って、Performance 側で管理する
- (D) どこにも書かない、エラーは買おうとしたときに検出するだけ

それぞれの選択肢の **メリット・デメリット**を新人に出させる。

### 集約とは何か

**集約 (Aggregate)** = 一貫性が保たれる単位。

例: 「ユーザーとその購入履歴」が 1 つの集約だとすると、
ユーザーを保存するときには購入履歴も同時に保存される。

- 集約の **ルート** = 集約の入り口になるエンティティ（例: User）
- 集約の **境界** = どこまでが「同時に保存されるべき」か

### 地下アイドル CLI の集約

reference 実装の選択:

- 集約 1: User（ルート） + 自分の `purchased_performances` set
- 集約 2: Performance（ルート） + `sold_seats` カウンタ
- 集約 3: Ticket（ルート） — 履歴用、単独で存在

`buy` は **3 つの集約を同時に更新** する操作。これが Sprint 2 で詰まりやすい点。

### 集約をまたぐ更新の順序

```python
# ❌ 危険: 途中で例外が出ると壊れる
storage.save_users(users)  # この時点で user.points は減った
storage.save_performances(performances)  # ここで例外 → 不整合
storage.save_tickets(tickets)

# ✅ reference 方式: 全部 in-memory で更新 → 全部成功してから順に save
user.points -= 200          # in-memory
user.purchased_performances |= {pid}
new_perf = perf.model_copy(update={"sold_seats": perf.sold_seats + 1})
ticket = Ticket(...)
# ここまで全部成功すれば
storage.save_users(users)
storage.save_performances(performances)
storage.save_tickets(tickets)
```

本格的なトランザクションは Sprint 範囲外。「中途半端な状態にならない設計」を意識すれば OK。

### Q&A（5 分）

- 「他に集約をまたぐ操作はありますか？」 → cancel（Sprint 4）も同じ構造
- 「なぜ DB を使わないんですか？」 → 研修範囲を狭めるため。発展課題で SQLite に置き換える人もいる

---

## Part 2: 境界値テスト（10 分）

### 問い: あなたの `buy` のテスト、何ケース書きましたか？

新人に手で数えさせる。多くは 3〜5 ケースだが、足りない。

### 境界値の見つけ方

「数値 / 日付 / 個数」が出てくる仕様には、必ず境界がある:

| 仕様 | 境界候補 |
|---|---|
| ポイントは 200 以上 | 0, 199, 200, 201 |
| capacity 5 | 0, 1, 4, 5, 6（capacity を超える） |
| 1 日 3 回 | 0, 2, 3, 4（リセット直後の翌日 0:00） |
| 解禁日時 | release-1秒、release、release+1秒 |

### parametrize で書く

```python
@pytest.mark.parametrize("points,should_succeed", [
    (0, False),
    (199, False),
    (200, True),   # 境界の内側
    (201, True),
    (10_000, True),
])
def test_buy_point_boundary(storage, points, should_succeed):
    register_user(storage, "U1")
    _give_points(storage, "U1", points)
    if should_succeed:
        buy_ticket(storage, "U1", "PERF-001", now=NOW)
    else:
        with pytest.raises(ValueError):
            buy_ticket(storage, "U1", "PERF-001", now=NOW)
```

1 関数 5 テストケース。これが境界値テスト。

### 境界値テストの嬉しさ

- 仕様変更（200pt → 150pt）に対しても境界値ケースが残るので、リファクタが安全
- AI に「VIP 価格 150pt を追加して」と言ったとき、parametrize の境界値配列を渡せば仕様共有がはやい

### Q&A

- 「全部のケースを書くと多すぎませんか？」 → 1 軸ずつなら境界値だけ、複数軸なら **代表値** で削る
- 「カバレッジ 100% を目指すべき？」 → 95% で十分（発展課題でやる）

---

## Part 3: Sprint 2 に向けて（5 分）

- 集約境界は「正解」がない。**選んで理由を言える**ことが目標
- 境界値テストは「面倒」だが、AI に書かせれば 1 分。**自分で境界候補を出す**力が重要
- 詰まったら `sprints/sprint-2-ticket.md` の脱出口セクションを見る

---

## 担当者向け補足

- 新人が「(D) どこにも書かない」を選んだら、「3 回目に同じ公演を買ったときどうなる？」と問う
- 集約境界の議論で「DDD」「Aggregate Root」と用語を出してもよいが、**深掘りしない**
- 境界値テストで「ピンとこない」新人には、reference の `test_buy_point_boundary` を一緒に読む
