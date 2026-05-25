# Sprint 1: User と AdView

**Day 7-8（2 日）**

> 最初の「動くコード」を書きます。広告視聴とポイント加算の実装。
> 「型による不変条件表現」と「テスト駆動」を体験する Sprint。

---

## 目的

`User` と `AdView` モデルを完成させ、`register` / `watch-ad` / `status` の 3 コマンドを動かす。

---

## 学習目標

- Pydantic Model を完成させる
- pytest で正常系・異常系のテストを書ける
- ポイントの加算ロジックを副作用なしの関数として書ける（イミュータブル指向）
- ファイル永続化を簡単な形で実装できる
- Typer CLI の基本を理解する

---

## 渡される資料

- Sprint 0 の成果物（`invariants.md`、`data_models_skeleton.py`）
- [`templates/cli-skeleton.py`](../templates/cli-skeleton.py) — CLI 雛形
- [`templates/storage-skeleton.py`](../templates/storage-skeleton.py) — JSON 読み書き雛形

---

## 作業手順

### 1. プロジェクト構造を整える

```bash
cd users/<自分>/
mkdir -p src/underidol/commands tests
touch src/underidol/__init__.py src/underidol/commands/__init__.py
```

`pyproject.toml` の `[project.scripts]` のコメントを外す:

```toml
[project.scripts]
underidol = "underidol.cli:app"
```

依存を再同期:

```bash
uv sync --extra dev
```

### 2. モデルを作る

`src/underidol/models.py` を作って、`User` と `AdView` を実装。
（Sprint 0 で書いた `data_models_skeleton.py` を流用してよい）

最低限:

```python
from pydantic import BaseModel, Field, NonNegativeInt, model_validator

POINTS_PER_AD_VIEW = 50


class User(BaseModel):
    user_id: str = Field(..., min_length=1)
    points: NonNegativeInt = 0


class AdView(BaseModel):
    user_id: str = Field(..., min_length=1)
    viewed_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> "AdView":
        if self.viewed_at.tzinfo is None:
            raise ValueError("viewed_at は aware datetime である必要があります")
        return self
```

### 3. time_helpers を作る（最小）

`src/underidol/time_helpers.py`:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

JST = ZoneInfo("Asia/Tokyo")


def ensure_aware(dt: datetime, field_name: str) -> datetime:
    if dt.tzinfo is None:
        raise ValueError(f"{field_name} は aware datetime である必要があります")
    return dt
```

### 4. storage を作る

`src/underidol/storage.py` を `templates/storage-skeleton.py` をベースに完成させる。
`load_users` / `save_users` / `load_ad_views` / `save_ad_views` を実装。

ヒント:
- `model_dump(mode="json")` で datetime が ISO8601 文字列になる
- `os.replace` でアトミック保存（中途半端な書き込み防止）

### 5. コマンドを実装

- `src/underidol/commands/register.py`: `register_user(storage, user_id)`
- `src/underidol/commands/watch_ad.py`: `watch_ad(storage, user_id, now)` → +50pt
  - **1 日 3 回制限は実装しない**（INVARIANT-4 は Sprint 3）
- `src/underidol/commands/queries.py`: `get_status(storage, user_id)` → ポイント表示

### 6. CLI を作る

`src/underidol/cli.py` を `templates/cli-skeleton.py` をベースに作って、上記 3 コマンドを wire する。

```bash
uv run underidol register --user-id U1
uv run underidol watch-ad --user-id U1
uv run underidol status --user-id U1
```

が動けば OK。

### 7. テストを書く（最低 10 個）

`tests/test_sprint1.py` を作って、最低 10 個のテストを書く。
**正常系だけでなく異常系（ValidationError、ValueError）も含めること**。

---

## 完了条件

```bash
cd users/<自分>/
uv run pytest ../../tests/test_sprint1.py -v       # 完了条件 pytest
uv run pytest tests/test_sprint1.py -v             # 自分で書いたテスト
uv run ruff check .
uv run mypy --strict src
```

すべて通れば Sprint 1 完了。

---

## 担当者が見ること

- 関数が **副作用 vs 戻り値**、どちらでロジックを表現しているか観察する（どちらでも可だが、好みを意識させる）
- ファイルの書き込みタイミング（毎回書く vs まとめて書く）を意識しているか
- `now` を**引数で受け取る設計**になっているか（**ここが重要**。Sprint 3 への布石）

---

## 詰まったときの脱出口

- **Typer の使い方がわからない**
  → AI に「Typer で `watch-ad --user-id ID` というサブコマンドを作る最小例を出してください。Click や argparse は使わないでください。」
- **JSON 読み書きの方法**
  → AI に「Python 3.12 + Pydantic v2 で、BaseModel を JSON で保存・復元する標準的なやり方を示してください。最小例で。」
- **datetime のタイムゾーンが意味不明**
  → AI に「`教えてください。Python の aware datetime と naive datetime。教えてください。`」
- **テストが import error**
  → `pyproject.toml` の `pythonpath = ["src"]` を確認

---

## reference

Sprint 1 終了後、`reference/sprint1-answer/` が開放されます。
自分の実装と見比べて、`memo.md` に「自分の設計と reference の違い」を 5 行書いてください。

---

## 次

Sprint 1 が終わったら Sprint 2: [sprint-2-ticket.md](sprint-2-ticket.md)
