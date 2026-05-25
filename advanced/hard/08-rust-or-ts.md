# Hard 08: TypeScript または Rust で同じ CLI を書く

## 目的

「仕様（INVARIANT-1〜9）が言語非依存である」ことを体感する。
**研修後の自宅練習に最適**。

## やること

1. TypeScript の場合: `commander` + `zod`、Node 22+
2. Rust の場合: `clap` + `serde`、`thiserror`
3. INVARIANT-1〜9 を 1 つでも実装してテストを走らせる
4. **同じテスト名**で書く（Python 版と対比できる）

## 完了条件

- 同じ仕様の `buy` コマンドが動く
- 1 つ以上の不変条件を「型」で表現できている
- `memo.md` に「Python vs その言語の違い」を 5 行

## 学び

- 「仕様 = テスト + 型」が言語を超えるとはどういうことか
- 型システムの強さ比較（Pydantic vs zod vs Rust enum）
