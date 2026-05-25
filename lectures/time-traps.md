# Day 11 朝の講義: 時刻ロジックの罠

> 担当者が新人 7 名に向けて 30 分で話すスクリプト風資料。
> Sprint 3 の朝、必ず読み合わせる。**抜くと Sprint 3 が崩壊します**。

---

## このドキュメントの使い方

- 30 分の内訳: aware/naive 8 分、now 引数化 7 分、日付境界 7 分、**仕様の余白 8 分**
- 新人に手を動かさせる: 各セクション末に小演習がある

---

## Part 1: aware と naive datetime（8 分）

### 問い: この datetime は何時を表していますか？

```python
from datetime import datetime
d = datetime(2026, 6, 5, 9, 0)
print(d)  # 2026-06-05 09:00:00
```

**わからないはず**。タイムゾーン情報がないから。これが **naive datetime**。

JST の 9:00 かもしれないし、UTC の 9:00 かもしれない。
コンピュータには区別がつかない。

### aware datetime

```python
from datetime import datetime
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")
d = datetime(2026, 6, 5, 9, 0, tzinfo=JST)
print(d)  # 2026-06-05 09:00:00+09:00
```

`tzinfo=JST` をつけると **aware datetime**。これなら世界中どこから見ても同じ瞬間を指す。

### なぜ研修中は aware を強制するか

- ある datetime が「JST の 9 時」なのか「UTC の 9 時」なのかで比較結果が変わる
- JSON 化したとき、naive だと「いつの時刻？」がわからなくなる
- DB に入れたとき、後で取り出すと「これって local time？UTC？」と毎回悩む

**本研修では `viewed_at` `purchased_at` `show_datetime` すべて aware 強制**です。
naive を渡したら `ValueError`。これを `model_validator` で強制します。

### 小演習（2 分）

```python
a = datetime(2026, 6, 5, 9, 0, tzinfo=JST)
b = datetime(2026, 6, 5, 0, 0, tzinfo=ZoneInfo("UTC"))
print(a == b)  # ?
```

答え: `True`（JST 09:00 == UTC 00:00）。**aware だからこそ比較できる**。

---

## Part 2: now を引数で受け取る設計（7 分）

### ❌ NG パターン

```python
def watch_ad(storage, user_id):
    now = datetime.now(JST)  # 関数内で呼ぶ
    ...
```

### 問題点

- **テストで時刻を固定できない**
- 「23:59 に呼ぶ」「00:01 に呼ぶ」のテストが書けない
- CI で運悪く 23:59:59 に走るとテストが落ちる

### ✅ OK パターン

```python
def watch_ad(storage, user_id, now: datetime):
    ensure_aware(now, "now")
    ...
```

CLI 層で `now = ctx.obj["now"]` として渡す。
本番では `datetime.now(JST)` がデフォルト、テストでは `datetime(2026, 5, 20, 23, 59, tzinfo=JST)` を渡す。

### 小演習

```python
def test_watch_ad_across_midnight():
    register_user(storage, "U1")
    watch_ad(storage, "U1", now=datetime(2026, 5, 20, 23, 59, 59, tzinfo=JST))
    watch_ad(storage, "U1", now=datetime(2026, 5, 21, 0, 0, 0, tzinfo=JST))  # 翌日
    ...
```

`now` を引数で受け取らない設計だと、このテストは書けない。

---

## Part 3: 日付境界の罠（7 分）

23:59:59.999_999 と 00:00:00.000_000 はどちらが先？ 当然 23:59:59 が先。
ただし `astimezone(JST).date()` の境界での挙動を **テストで固定** しないと、
タイムゾーン変換でズレた瞬間にバグる。

### 推奨境界値テストセット（Sprint 3）

- 解禁の **1 秒前**: `2026-06-04 23:59:59 JST` → エラー
- 解禁 **ぴったり**: `2026-06-05 00:00:00 JST` → 成功
- 解禁 **1 秒後**: `2026-06-05 00:00:01 JST` → 成功

これと類似で:
- 日次 3 回目までは成功、4 回目はエラー
- 23:59:59.999_999 と 00:00:00 で日付境界（後者は翌日扱い）
- UTC で渡しても JST に正規化される

---

## Part 4: 仕様の意図的な余白（8 分）— **案C のメタ教育**

### 仕様書を疑え

`spec/underground-idol-cli.md` §3 INVARIANT-5:
> 土曜公演は **公演日の 8 日前の 24:00 JST**（= 9 日前の 00:00 JST）以降
> 日曜公演は **公演日の 9 日前の 24:00 JST**（= 10 日前の 00:00 JST）以降

これを Python の `datetime` で素直に書くと:

```python
# 土曜公演 6/13 → 8 日前の 24:00
deadline = datetime(2026, 6, 13, tzinfo=JST) - timedelta(days=8)
# = 2026-06-05 00:00 JST
# 24:00 ＝ 翌日 00:00 と読むなら 2026-06-06 00:00 JST にもなりうる
```

**「8 日前の 24:00」が「6/5 00:00」なのか「6/6 00:00」なのか、日本語だと曖昧** です。

reference 実装は **6/5 00:00**（仕様より 1 日早い解釈）を採用しています。
これは **意図的に揃えていません**。あなたはどう実装すべきか？

### 仕様書を信じる vs テストを信じる

ハーネスエンジニアリングの根幹は「**仕様 = テスト + 型**」です。
日本語の仕様書だけでは曖昧。**自分でテストを書いて固定する**のがエンジニアの仕事。

選択肢:
- (A) 仕様文に忠実: 「8 日前の 24:00 = 翌日 00:00」と解釈 → 6/13 公演 → 6/6 00:00 解禁
- (B) reference に倣う: 「公演週金曜の 7 日前金曜 00:00」と一般化 → 6/13 公演 → 6/5 00:00 解禁
- (C) 完全に自分流: 「公演日の前日金曜 00:00」など、まったく別の解釈

どれを選んでも OK。ただし:
- **テストで境界を固定すること**（pytest で「6/5 00:00 は OK」「6/4 23:59:59 はエラー」を assert）
- **なぜその解釈を選んだか** を `memo.md` に 3 行書くこと

完了条件 pytest（`tests/test_sprint3.py`）は **reference 解釈 (B)** を前提に書かれています。
別解釈を採るなら、自分で `users/<自分>/tests/` に別のテストを書いて固定してください。
**「完了条件 pytest が全 PASS」 OR 「自分のテストが全 PASS + 解釈の根拠を書いた」** のどちらかで合格です。

### 平日公演はどうする？

仕様本文は **土日公演しか定義していません**。
`Performance(show_datetime=datetime(2026, 6, 17, ...))`（水曜）を作ったら、あなたの実装は
何時を解禁にしますか？

これも仕様の余白。選択肢:
- (a) `model_validator` で「平日公演は禁止」と弾く
- (b) 「直前金曜の 7 日前 00:00」と一般化する（reference 方式）
- (c) ValueError を `release_datetime_for_show` で投げる

これも `memo.md` に判断を残してください。

---

## Part 5: Sprint 3 に向けて（3 分）

- `now` を引数で受け取る習慣がついていない人は、**Sprint 1 の設計を遡って直す**
- 仕様書を疑っていい（むしろ疑うべき）。**テストが正**
- reference 解釈は **1 つの解釈**でしかない。自分の解釈を持てるなら、それで OK
- 詰まったら `sprints/sprint-3-time.md` の脱出口を見る

---

## 担当者向け補足

- 新人が「日曜が週の始まり」or「月曜が週の始まり」で混乱したら、`weekday()` 表を見せる:
  - 月=0, 火=1, 水=2, 木=3, 金=4, 土=5, 日=6
- 「ZoneInfo と timezone(timedelta(hours=9)) の違い」を聞かれたら:
  - 結果は同じ（JST）。ただし `ZoneInfo` は「Asia/Tokyo」という意味（夏時間や歴史的変更にも対応）
- Sprint 3 で詰まっている新人がいたら、`reference/sprint3-answer/src/underidol/time_helpers.py` を一緒に読む
- **「仕様文と reference 実装にズレがある」ことを担当者は明示しないこと**。
  新人が気づいたら加点メモ。気づかずに reference 通りに実装したら、Sprint 終了時に
  「あなたは reference 解釈で固定したね。仕様文をもう一度読んでみて」と振り返り材料に
