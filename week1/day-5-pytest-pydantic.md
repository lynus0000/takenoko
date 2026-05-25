# Day 5: テストと Pydantic 入門

> Week 1 の最重要日。ここで挫折すると Week 2 以降が全部崩れます。
> 1 日で終わらない場合は **遠慮なく 2 日に延ばしてください**（マスター 16 章の方針）。

---

## 達成すべきこと

- [ ] pytest の基本的な使い方を理解する（`pytest`, `pytest -v`, `pytest -k <name>`, `pytest path::test_func`）
- [ ] `assert`, `parametrize`, `fixture` を使える
- [ ] **テストを先に書いて、後から実装する**経験を最低 1 回する（テストファースト）
- [ ] Pydantic v2 の `BaseModel` を定義できる
- [ ] Pydantic の `Field`（制約付き型）を使える
- [ ] Pydantic の `model_validator` を使える
- [ ] `ruff` と `mypy` が何をするものか説明できる

---

## なぜテストファーストなのか

- 「動いた」が曖昧になりがちなのを、**機械が判定**できる形にする
- AI に「テストを通すコードを書いて」と言える根拠ができる
- 後から仕様変更しても、テストが落ちなければ壊れていないと確信できる

研修以降の業務でも、**仕様 = テスト + 型** が哲学です（CLAUDE.md §4-1）。

---

## 課題 A: FizzBuzz をテストファーストで実装

### A-1. テストから書く

`users/<自分>/tests/test_fizzbuzz.py` を作って、まず **テストだけ** 書く:

```python
"""FizzBuzz のテスト（実装より先に書く）。"""

import pytest

from underidol.fizzbuzz import fizzbuzz


@pytest.mark.parametrize("n,expected", [
    (1, "1"),
    (2, "2"),
    (3, "Fizz"),
    (4, "4"),
    (5, "Buzz"),
    (6, "Fizz"),
    (15, "FizzBuzz"),
    (30, "FizzBuzz"),
])
def test_fizzbuzz(n, expected):
    assert fizzbuzz(n) == expected


def test_fizzbuzz_zero_or_negative_raises():
    with pytest.raises(ValueError):
        fizzbuzz(0)
    with pytest.raises(ValueError):
        fizzbuzz(-1)
```

### A-2. RED を確認

```bash
uv run pytest tests/test_fizzbuzz.py
```

import エラーで落ちるはず（`fizzbuzz` がまだない）。**これが「RED」**です。

### A-3. 実装

`users/<自分>/src/underidol/fizzbuzz.py`:

```python
"""FizzBuzz の最小実装。"""

from __future__ import annotations


def fizzbuzz(n: int) -> str:
    if n <= 0:
        raise ValueError("n は 1 以上の整数")
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)
```

### A-4. GREEN を確認

```bash
uv run pytest tests/test_fizzbuzz.py -v
```

全部 PASS したら **GREEN**。これが TDD の Red→Green の体験です。

### A-5. Refactor（任意）

「気に入らない」と思った部分を書き換える。テストが GREEN のままなら OK。

---

## 課題 B: Pydantic で `PositiveInteger` 型と `User` クラス

### B-1. Pydantic の基本構文を覚える

```python
from pydantic import BaseModel, Field, ValidationError


class Point(BaseModel):
    x: int = Field(..., ge=0)  # 0 以上の int
    y: int = Field(..., ge=0)


p = Point(x=1, y=2)  # OK
# Point(x=-1, y=2)  # ValidationError
```

### B-2. PositiveInteger 型と User を作る

`users/<自分>/src/underidol/day5_user.py`:

```python
"""Day 5 課題 B: Pydantic で型による不変条件表現。"""

from __future__ import annotations

from pydantic import BaseModel, Field, PositiveInt


# Pydantic は PositiveInt を既に提供している。
# 「正の整数しか受け付けない」は型一発で表現できる。
PositiveInteger = PositiveInt


class User(BaseModel):
    user_id: str = Field(..., min_length=1)
    age: PositiveInteger
```

### B-3. テストを書く

`users/<自分>/tests/test_day5_user.py`:

```python
"""User の不変条件テスト。"""

import pytest
from pydantic import ValidationError

from underidol.day5_user import User


def test_user_normal():
    u = User(user_id="U1", age=20)
    assert u.age == 20


def test_user_age_zero_raises():
    with pytest.raises(ValidationError):
        User(user_id="U1", age=0)


def test_user_age_negative_raises():
    with pytest.raises(ValidationError):
        User(user_id="U1", age=-1)


def test_user_empty_id_raises():
    with pytest.raises(ValidationError):
        User(user_id="", age=20)
```

実行:

```bash
uv run pytest tests/test_day5_user.py -v
```

---

## 課題 C: model_validator を体験

`User` に「`age` が 150 を超えたらエラー」を追加。`Field` 単独では書けないので `model_validator` を使う。

```python
from pydantic import BaseModel, Field, PositiveInt, model_validator


class User(BaseModel):
    user_id: str = Field(..., min_length=1)
    age: PositiveInt

    @model_validator(mode="after")
    def _check_age_realistic(self) -> "User":
        if self.age > 150:
            raise ValueError("age は 150 以下にしてください")
        return self
```

テスト 1 件追加:

```python
def test_user_age_too_old_raises():
    with pytest.raises(ValidationError):
        User(user_id="U1", age=200)
```

---

## ruff と mypy

```bash
uv run ruff check users/<自分>/
uv run mypy --strict users/<自分>/src/
```

- `ruff` は **スタイルとよくあるバグパターン**を検出するツール
- `mypy` は **型の整合性**を検出するツール
- どちらもエラーメッセージを読めばわかる（最初は怖いが慣れる）

### ruff / mypy エラーの典型 3 パターン

| エラー | 意味 | 対処 |
|---|---|---|
| `I001 Import block is un-sorted` | import の順番が悪い | `uv run ruff check --fix` で自動修正 |
| `F841 Local variable 'x' is assigned to but never used` | 未使用変数 | 消すか `_x` にリネーム |
| `error: Argument 1 to "f" has incompatible type ...` | 型不一致 | mypy。型注釈と実引数を見直す |

---

## 完了条件

- 課題 A の `test_fizzbuzz.py` が全部 PASS
- 課題 B/C の `test_day5_user.py` が全部 PASS
- `uv run ruff check users/<自分>/` でエラーなし
- `uv run mypy --strict users/<自分>/src/` で重大エラーなし

---

## つまずきポイント

| 症状 | 対処 |
|---|---|
| `from underidol.fizzbuzz import` が import error | `src/underidol/__init__.py` が空でも存在しているか確認 |
| `pytest` が collect しない | `pyproject.toml` の `testpaths = ["tests"]` を確認 |
| `pydantic.ValidationError` を `from pydantic import` できない | バージョン確認 (`uv run python -c "import pydantic; print(pydantic.VERSION)"`)。v2 系であること |
| `model_validator(mode="after")` を v1 構文と勘違い | `@validator` は v1。本研修では使わない |

---

## 今日終わったら（Week 1 完了）

- `git commit` & `git push`
- `memo.md` に Week 1 の感想を 5 行
- 明日から Week 2: [sprints/sprint-0-analysis.md](../sprints/sprint-0-analysis.md)
- まずは `docs/ai-templates.md` を再読してから Sprint 0 に入る
