# Day 4: Python 基礎構文

> 環境と Git ができたら、いよいよ Python です。
> プログラミング経験ゼロでも、今日 1 日で **「読めて、ちょっと書ける」** 状態を目指します。

---

## 達成すべきこと

- [ ] 変数、型、`if/else`、`for`、`while` を書ける
- [ ] 関数を定義し、呼び出せる
- [ ] クラスを定義し、インスタンス化できる
- [ ] `list`, `dict`, `set`, `tuple` を使える
- [ ] `try/except` でエラー処理を書ける
- [ ] ファイルを開いて読み書きできる
- [ ] **型ヒントを書く習慣をつける**（`def f(x: int) -> str:`）

---

## なぜ型ヒントを最初から書くか

Python は「型を書かなくても動く」言語ですが、本研修では **最初から型を書く**習慣をつけます。理由:

- 後で `mypy` で機械的にバグを潰せる
- AI が「この関数は何を受け取るのか」を理解しやすくなる
- kaguya や nayotake の本物コードは全部型ヒントが入っている

「型は後で書く」は、いつまでも書きません。**最初から書く**のが楽。

---

## 課題

`users/<自分>/src/underidol/day4_exercises.py` を作って、以下の関数 / クラスを実装してください:

```python
"""Day 4 課題: 各関数 / クラスに型ヒント必須。"""

from __future__ import annotations

from pathlib import Path


def add(a: int, b: int) -> int:
    """2 つの整数を足して返す。"""
    ...  # TODO


def greet(name: str) -> str:
    """`Hello, <name>` を返す。"""
    ...


class Counter:
    """`increment()` を呼ぶたびに value が 1 増えるカウンタ。"""

    def __init__(self) -> None:
        self.value = 0

    def increment(self) -> None:
        ...


def read_lines(path: Path) -> list[str]:
    """ファイルを UTF-8 で読み、改行を除いた行のリストを返す。"""
    ...


def safe_divide(a: int, b: int) -> float | None:
    """a / b。b が 0 のときは None を返す（例外を投げない）。
    `try/except` の練習。"""
    ...
```

そして `tests/test_day4.py` を作って、以下のテストを書いてください:

```python
"""Day 4 課題のテスト。"""

from pathlib import Path

from underidol.day4_exercises import Counter, add, greet, read_lines, safe_divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_greet():
    assert greet("ちゅん") == "Hello, ちゅん"


def test_counter():
    c = Counter()
    c.increment()
    c.increment()
    assert c.value == 2


def test_read_lines(tmp_path: Path):
    f = tmp_path / "test.txt"
    f.write_text("a\nb\nc\n", encoding="utf-8")
    assert read_lines(f) == ["a", "b", "c"]


def test_safe_divide_ok():
    assert safe_divide(10, 2) == 5.0


def test_safe_divide_by_zero():
    assert safe_divide(10, 0) is None
```

---

## 完了条件

```bash
cd users/<自分>/
uv run pytest tests/test_day4.py -v
```

全部 PASS すれば Day 4 完了。

---

## つまずきポイント

| 症状 | 対処 |
|---|---|
| `from underidol.day4_exercises import ...` が import エラー | `pyproject.toml` の `pythonpath = ["src"]` を確認 |
| `tmp_path` って何？ | pytest の fixture。明日 Day 5 で詳しくやる |
| `list[str]` がエラー | Python 3.9 以前。`from __future__ import annotations` を 1 行目に書く |
| 型ヒントが書けない | AI に「教えてください。Python の型ヒント、初心者向け。教えてください。」 |

---

## AI への聞き方の例

```
Python 3.12 で、リストの中の偶数だけを抽出する関数の最小例を示してください。
型ヒント必須でお願いします。
```

```
教えてください。Python の dict, list, set, tuple の違いと使い分け。教えてください。
```

```
今書いた関数を mypy --strict に通すには、どこを直す必要がありますか？
```

---

## 今日終わったら

- `uv run ruff check users/<自分>/` を走らせて、warning も全部見ておく
- `memo.md` 更新
- 明日: [day-5-pytest-pydantic.md](day-5-pytest-pydantic.md)（Week 1 最難関）
