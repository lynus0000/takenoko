# Sprint 3: 時刻ロジック

**Day 11-12（2 日）**

> 時刻依存ロジックの設計とテストを身につける。
> **ここが DDD 的に一番難しい Sprint**。詰まっても普通です。

---

## 目的

- 解禁日時（INVARIANT-5）と日次広告制限（INVARIANT-4）を実装する
- 「現在時刻を引数で受け取る設計」の意味を体感する
- **仕様の余白を自分で固定する**経験をする（← Sprint 3 の最大の学び）

---

## 学習目標

- 「現在時刻」を引数として受け取る設計の意味を理解する
- タイムゾーン（JST）を明示する習慣をつける
- 解禁日時を関数で計算できる
- 日付境界（23:59 と 00:01）のテストを書ける
- **仕様の曖昧さを自分の判断でテストに落とせる**

---

## 朝の講義

Day 11 朝、担当者が [lectures/time-traps.md](../lectures/time-traps.md) を読みながら 30 分の朝講義をします。
**先にこの講義資料を読んでおく**ことを強く推奨。特に Part 4（仕様の意図的な余白）が今回の核心です。

---

## 渡される資料

- Sprint 2 の成果物
- [`templates/time-helpers.py`](../templates/time-helpers.py) — 時刻ヘルパー雛形

---

## 仕様の確認

`spec/underground-idol-cli.md` §3 の INVARIANT-5 を再度読んでください。

> - 土曜公演は **公演日の 8 日前の 24:00 JST**（= 9 日前の 00:00 JST）以降
> - 日曜公演は **公演日の 9 日前の 24:00 JST**（= 10 日前の 00:00 JST）以降

`spec` §3 補足にカレンダー表が載っています:
- 2026-06-13(土) → **2026-06-05(金) 00:00 JST 解禁**
- 2026-06-14(日) → **2026-06-05(金) 00:00 JST 解禁**
- 2026-06-20(土) → **2026-06-12(金) 00:00 JST 解禁**
- 2026-06-21(日) → **2026-06-12(金) 00:00 JST 解禁**

⚠️ **仕様文「8 日前の 24:00」と上のカレンダー表（reference 解釈）にはズレがあります**。
これは spec §3 補足「Sprint 3 で気づくこと」に書かれた **意図的な余白** です。

---

## 作業手順

### 1. time_helpers を拡張

`src/underidol/time_helpers.py` に追加:

```python
def release_datetime_for_show(show_datetime: datetime) -> datetime:
    """公演日時から解禁日時を計算する。"""
    # TODO: 「仕様文を素直に読む」か「reference 解釈で一般化する」か、
    # あなたの選択でテストを通せる実装を書く


def is_same_jst_date(a: datetime, b: datetime) -> bool:
    """JST で同じ日付か。"""
    # TODO: astimezone(JST).date() で比較
```

### 2. buy に解禁チェックを追加

```python
release = release_datetime_for_show(perf.show_datetime)
if now < release:
    raise ValueError(
        f"公演 {performance_id} はまだ販売開始前です。解禁: {release.isoformat()}"
    )
```

### 3. watch-ad に日次制限を追加

```python
DAILY_AD_LIMIT = 3  # INVARIANT-4

ad_views = storage.load_ad_views()
today_count = sum(
    1 for a in ad_views
    if a.user_id == user_id and is_same_jst_date(a.viewed_at, now)
)
if today_count >= DAILY_AD_LIMIT:
    raise ValueError(f"本日の広告視聴は上限（{DAILY_AD_LIMIT} 回）に達しました")
```

### 4. status に「今日の視聴回数」を追加

`get_status` に `now: datetime` を追加、`today_ad_count` と `daily_limit` を返す。

### 5. テストを書く（最低 15 個、境界値必須）

`tests/test_sprint3.py`:

- 解禁直前 / 解禁ぴったり / 解禁後（**境界の数値はあなたの解釈に依存**）
- 1 日に 3 回 / 4 回目はエラー
- 23:59 と 00:00 の境界（日付が変わる）
- UTC で渡しても JST に正規化される

---

## 完了条件

```bash
cd users/<自分>/
uv run pytest ../../tests/test_sprint3.py -v
uv run pytest tests/test_sprint3.py -v
uv run ruff check .
uv run mypy --strict src
```

すべて通れば Sprint 3 完了。

### ⚠️ 完了条件 pytest（`tests/test_sprint3.py`）が落ちた場合

完了条件 pytest は **reference 解釈（6/13 土公演 → 6/5 00:00 JST 解禁）** で書かれています。

あなたが別解釈を選んだ場合（例: 仕様文に忠実に 6/6 00:00 JST 解禁）、完了条件 pytest は
落ちます。その場合は:

1. `memo.md` に「自分は X 解釈を採用した。理由は Y。」を 3 行以上書く
2. 自分の `tests/test_sprint3.py` で **境界値を全 PASS** にする
3. 担当者に「私は別解釈で実装しました」と報告

これでも合格扱いになります（仕様の余白を自分で固定したことの証明）。
**「完了条件 pytest が通ること」より「テストで仕様を固定したこと」が本質**です。

---

## 担当者が見ること

- `now` を関数引数で受け取り、`datetime.now()` を関数内で呼んでいないか
- JST を明示しているか（`ZoneInfo("Asia/Tokyo")` 推奨）
- aware と naive datetime の混在がないか
- 日付境界（23:59 と 00:00）のテストを書いたか
- **仕様文と reference 解釈のズレに気づいたか**、気づいた場合 memo.md に記録したか

---

## 詰まったときの脱出口

- **「8 日前の 24:00 ってどう書けばいいの？」**
  → 担当者に確認、または AI に「`教えてください。Python datetime で『8 日前の 24:00』を表現する方法。'24:00' は厳密にどう書くべきか。教えてください。`」
- **「タイムゾーンが意味不明」**
  → AI に「`教えてください。Python datetime のタイムゾーン、aware と naive の違いと、なぜそれが大事か。教えてください。`」
- **「テストが時々落ちる」**
  → ほぼ確実に `now` を引数で受け取っていない。Sprint 1 の設計に戻る
- **「`(show_date.weekday() - 4) % 7` の意味がわからない」**
  → AI に「Python の date.weekday() の戻り値と、ある曜日まで何日戻すかの計算式を、表で説明してください」
- **「reference 解釈と自分の解釈、どっちが正しい？」**
  → どちらも正しい。**テストで固定したほうが正しい**。memo.md に判断を残せ

---

## 平日公演について（仕様の余白 2）

仕様本文は **土日公演しか定義していません**。
あなたの実装で、もし誰かが平日の `Performance` を作ったら何が起こりますか？

- `release_datetime_for_show(平日)` は何を返す？
- `model_validator` で平日を弾くべき？

これも自分で判断してください。`memo.md` に「自分はこう決めた」を残す。

---

## 次

Sprint 3 が終わったら Sprint 4: [sprint-4-ai-refactor.md](sprint-4-ai-refactor.md)
研修の集大成。AI に仕様変更を依頼する Sprint。
