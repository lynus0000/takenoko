# Sprint 2: Performance と Ticket

**Day 9-10（2 日）**

> 集約と不変条件をフル活用する **中核 Sprint**。
> 「同一公演 1 人 1 枚」「ポイント不足」「キャパシティ超え」の 3 つの不変条件を実装する。

---

## 目的

`Performance` と `Ticket` モデルを追加し、`buy` / `list-performances` / `my-tickets` を動かす。
**集約境界**と **複数不変条件の組み合わせ実装**を体験する。

---

## 学習目標

- 集約境界（誰が誰を所有するか）を考える
- 複数の不変条件を組み合わせて実装できる
- `ValueError` を意味のあるメッセージで投げられる
- `pytest.mark.parametrize` で網羅性を上げられる

---

## 渡される資料

- Sprint 1 の成果物
- `reference/sprint4-answer/data/performances.json` をコピーして使う（公演シードデータ）

---

## 朝の講義

Day 9 朝、担当者が [lectures/ddd-and-boundary-value-testing.md](../lectures/ddd-and-boundary-value-testing.md) を読みながら 30 分の朝講義をします。
**先にこの講義資料を読んでおく**と理解が早いです。

---

## 作業手順

### 1. データを置く

```bash
cd users/<自分>/
mkdir -p data
cp ../../reference/sprint4-answer/data/performances.json data/
```

### 2. モデル拡張

`src/underidol/models.py` に追加:

```python
TICKET_PRICE = 200


class User(BaseModel):  # 既存に追加
    ...
    purchased_performances: set[str] = Field(default_factory=set)


class Performance(BaseModel):
    performance_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    show_datetime: datetime
    capacity: int = Field(default=5, ge=1)
    sold_seats: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _check_sold_seats(self) -> "Performance":
        if self.sold_seats > self.capacity:
            raise ValueError(...)
        return self


class Ticket(BaseModel):
    user_id: str
    performance_id: str
    purchased_at: datetime
    # aware チェックも忘れずに
```

### 3. storage 拡張

`load_performances` / `save_performances` / `load_tickets` / `save_tickets` を追加。

### 4. コマンド実装

- `commands/buy.py`: `buy_ticket(storage, user_id, performance_id, now)`
  - 不変条件チェック: ポイント不足、重複購入、満席
  - **解禁日時チェックは Sprint 3 で実装**（このSprintでは現在時刻に関係なく買える）
- `commands/queries.py` に追加:
  - `list_performances(storage)`
  - `my_tickets(storage, user_id)`
- `cli.py` に 3 コマンドを wire

### 5. テストを書く（最低 15 個、parametrize 必須）

`tests/test_sprint2.py`:

```python
@pytest.mark.parametrize("user_points,expected_error", [
    (0, "ポイント不足"),
    (199, "ポイント不足"),
    (200, None),  # ぎりぎり買える
])
def test_buy_point_boundary(storage, user_points, expected_error):
    ...
```

境界値テストを意識して、ポイント・座席数・重複の各境界を狙う。

---

## 完了条件

```bash
cd users/<自分>/
uv run pytest ../../tests/test_sprint2.py -v
uv run pytest tests/test_sprint2.py -v
uv run ruff check .
uv run mypy --strict src
```

すべて通れば Sprint 2 完了。

---

## 担当者が見ること

- 「同一公演 1 人 1 枚」をどう実装したか（User 側？Ticket 側？両方？）
- ポイント不足を `if` で書いたか、型に押し込めようとしたか
- エラーメッセージが日本語で意味あるものになっているか
- **複数集約の更新順序**を意識しているか（buy の最後で User と Performance と Ticket を全部保存）

---

## 詰まったときの脱出口

- **「集約境界がわからない」**
  → AI に「`教えてください。DDD の集約境界。地下アイドルチケットの例で。教えてください。`」
- **「ValidationError と ValueError どっち使う？」**
  → AI に「Pydantic の世界で **型違反は ValidationError、ビジネスルール違反は ValueError**、という慣習はあっていますか？例で確認したい」
- **parametrize の書き方**
  → AI に「pytest.mark.parametrize の最小例を 3 パターン示して」
- **複数ファイル保存の途中で失敗したらどうする？**
  → reference 実装は「全部 in-memory で更新 → 全部成功したら順に save」順。本物のトランザクションは研修範囲外

---

## 次

Sprint 2 が終わったら Sprint 3: [sprint-3-time.md](sprint-3-time.md)
時刻ロジックの Sprint。**Week 全体で一番難しい**ので、Day 11 朝の講義（`lectures/time-traps.md`）を先に読むこと。
