# Medium 07: 本番運用を見越したエラー処理

## 目的

「ValueError をそのまま traceback で見せる」状態から、運用に耐えるエラー処理に上げる。

## やること

1. CLI 層に `try/except ValueError` を入れて、ユーザーに優しい形で表示
2. `typer.echo(..., err=True)` で stderr に出す
3. exit code を **0/1/2** で意味づけ（0=成功、1=ビジネスルール違反、2=システムエラー）
4. JSON 破損時のエラーを別途処理（バックアップを取って明示的に詰む）
5. テストで `typer.testing.CliRunner` を使って exit code を assert

## 完了条件

- 異常系を CLI から叩いて、traceback ではなく日本語 1 行で表示される
- exit code が正しい

## 学び

- ライブラリ層 vs CLI 層 のエラー処理の分離
- exit code は単なる成否ではない
