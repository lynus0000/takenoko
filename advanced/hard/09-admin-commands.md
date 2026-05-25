# Hard 09: 公演の追加・削除コマンドを管理者用に作る

## 目的

CLI のサブコマンド階層を学ぶ。Typer の `add_typer()` を使う。

## やること

1. `underidol admin add-performance --performance-id ... --name ... --show-datetime ... --capacity ...`
2. `underidol admin delete-performance --performance-id ...`（売れたチケットがあったら拒否）
3. `underidol admin reset --are-you-sure`（data/ 内を全削除）
4. 権限分離は **しない**。「管理者専用」は名前空間としてだけ表現

## 完了条件

- 3 つのサブコマンドが動く
- 「削除すべきでないとき（売れたチケットがある）」のテストがある
- `--help` で `underidol admin --help` が階層的に出る

## 学び

- Typer の `add_typer` の使い方
- 「権限分離なし」で本当によいか考える機会
