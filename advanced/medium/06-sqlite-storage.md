# Medium 06: 永続化を SQLite に置き換える

## 目的

「永続化層を差し替えても、ビジネスロジックは変えない」を体験する。

## やること

1. `src/underidol/storage_sqlite.py` を新規作成
2. JsonStorage と **同じ public API**（load_users / save_users / ...）を実装
3. 内部は `sqlite3` モジュール（`pip install sqlite3` は不要、標準ライブラリ）で実装
4. CLI に `--storage-backend {json|sqlite}` オプションを追加して切り替え可能に
5. 既存テストを SQLite backend でも走らせる

## 完了条件

- 既存テスト全てが JSON 版・SQLite 版の両方で PASS
- `memo.md` に「どの不変条件が SQLite だと自然に守られたか」を 3 行

## 学び

- ストレージ層の抽象化、Repository パターン
- DB トランザクション（commit / rollback）が「中途半端な状態」を防ぐ仕組み
- SQL vs ファイル、選び方の判断材料
