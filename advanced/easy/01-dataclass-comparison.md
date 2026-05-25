# Easy 01: dataclass + 手書き validator 版を書いて Pydantic と比較

## 目的

「Pydantic がなぜ便利か」を、不便な方を体験することで実感する。

## やること

1. `users/<自分>/advanced/dataclass_version/` を作る
2. Sprint 0-1 の `User` モデルを `@dataclass` で書き直す
3. `__post_init__` で手書きバリデーション:
   - `user_id` 空文字チェック
   - `points` が int であること、0 以上であること
4. 同じテストを `tests/test_dataclass_user.py` で走らせて、Pydantic 版と差分を見る
5. `memo.md` に「Pydantic 版に比べて、dataclass 版の何行が増えたか」を記録

## 完了条件

- 同じテストが両方の実装で通る
- `memo.md` に比較メモがある

## 学び

- 型による不変条件表現を **手で書くとどれくらい行数が増えるか**を体感
- 「便利さの裏側に何があるか」を見る
