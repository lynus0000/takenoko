# self-review.md — takenoko 教材リリース可否セルフレビュー

> Claude Code がリリース直前に「これは本当に新人研修として使ってよいか」を
> セルフレビューしたメモ。担当者・ちゅんが最終 GO/NO-GO を判断する材料。
>
> レビュー日時: 2026-05-26
> レビュー対象: コミット `8d2cb3d` (main)
> レビュー観点: 「7 名の新人が月曜 9:30 から走り始めて、3 週間後に完走できるか」

---

## TL;DR

**条件付き GO**。研修開始の **1 週間前** に担当者が下記「事前準備チェックリスト」を
こなせれば、教材自体は研修運用に耐える品質に達している。

ただし以下 3 つの **未解決リスク** があり、放置するとどこかで詰まる:

1. 🚨 **Windows 環境での uv 動作未検証**（Claude の作業環境は Linux WSL2）
2. ⚠️ **新人ディレクトリ運用ルールが暗黙的**（`users/<自分>/` の作り方ガイドが薄い）
3. ⚠️ **担当者 1 名で新人 7 名を捌けるか**は教材ではなく運用の問題（rubrics に注記済み）

詳細は §3 以降。

---

## 1. 機械評価サマリー（コードレベル）

| 項目 | 状態 |
|---|---|
| reference/sprint1-answer | pytest 13 passed / ruff 0 / mypy --strict 0 |
| reference/sprint2-answer | pytest 19 passed / ruff 0 / mypy --strict 0 |
| reference/sprint3-answer | pytest 18 passed / ruff 0 / mypy --strict 0 |
| reference/sprint4-answer | pytest 49 passed / ruff 0 / mypy --strict 0 |
| reference/sprint0-answer | 4 モデル import + 異常系検証 OK |
| tests/test_sprint0.py | sprint0-answer 上で 6 passed |
| tests/test_sprint1.py | sprint1-answer 上で 10 passed |
| tests/test_sprint2.py | sprint2-answer 上で 14 passed |
| tests/test_sprint3.py | sprint3-answer 上で 13 passed |
| tests/test_sprint4.py | sprint4-answer 上で 9 passed |
| CLI smoke test | register / watch-ad / status / list-performances / buy で日本語エラーメッセージ動作確認 |
| ファイル総数 | 113 ファイル（実装 + ドキュメント）+ 4 uv.lock |

**コードレベルの完成度は高い**。reference は研修開始当日にすぐ動く状態。

---

## 2. ドキュメントカバレッジ

| カテゴリ | ファイル | 状態 |
|---|---|---|
| 全体ガイド | README.md, CLAUDE.md | ✅ |
| 新人共通 | docs/basic-attitude.md, docs/ai-templates.md | ✅ |
| 仕様 | spec/underground-idol-cli.md | ✅（案 C 確定版） |
| Week 1 マテリアル | week1/day-{1..5}.md | ✅ |
| Sprint 指示書 | sprints/sprint-{0..4}.md | ✅ |
| Rubric | rubrics/sprint-{0..4}.md | ✅ |
| 講義資料 | lectures/{ddd, time-traps}.md | ✅ |
| テンプレ | templates/*（8 種） | ✅ |
| 発展課題 | advanced/{easy,medium,hard}（10 種） | ✅ 題目+完了条件まで |
| 設計者向け | notice.md（懸念事項リスト） | ✅ |

**ドキュメント観点でも穴は少ない**。

---

## 3. 🚨 リリース前に必須な対応

### 3-1. Windows 環境で uv が動くか実機検証

- Claude が作業した環境は Linux (WSL2)、本研修対象は **Windows + Git Bash + WSL2 OFF**
- `uv` 自体は Windows ネイティブで動くはずだが、**実機で `uv sync` が通るかは未検証**
- 特に社内プロキシ環境下での `uv python install 3.12` の挙動が不明

**担当者の TODO**:
- 研修開始 1 週間前に、新人用 PC で `uv --version`, `uv python install 3.12`, `uv sync` を一通り実行
- プロキシ設定が必要なら `~/.config/uv/uv.toml` か環境変数 `HTTPS_PROXY` の設定手順を Day 1 マテリアルに追記
- それでも詰まる場合、社内ネットワーク管理者に相談（教材レベルでは解決不可）

### 3-2. 新人ディレクトリ運用の明文化

現状 `users/<自分>/` の作り方は week1/day-1 と各 Sprint 指示書に断片的に書かれているが、
**一気通貫のチュートリアル**になっていない。新人が最初に「自分の作業場をどう作るか」を
迷わない動線が必要。

**対応案**（次セッションで実施するか、担当者の口頭フォローで補うか判断要）:
- `docs/getting-started.md` を新規作成して `users/<自分>/` セットアップ手順を 1 ページに集約
- または week1/day-1 末尾を「自分のディレクトリ作成完了の Definition of Done」風に強化

### 3-3. 完了条件 pytest の実行方法をもう一押し

`tests/README.md` に走らせ方は書いてあるが、新人がコピペで実行できる
コマンドを **各 Sprint 指示書の完了条件セクションにそのまま埋め込む**ほうが摩擦が少ない。
現状の sprint-1〜4 指示書には書かれているが、`tests/conftest.py` が `cwd/src` を
sys.path に挿入するトリックを使っているので、**新人がカレントディレクトリを間違える**
と import error で詰まる。

**対応案**: 各 Sprint 指示書の完了条件セクションに「**必ず `cd users/<自分>/` した上で実行**」を
赤字で強調する。または `Makefile` か `justfile` を `templates/` に置いて
`just check-sprint1` のような薄いラッパーを提供する。

---

## 4. ⚠️ 注意したい未解決リスク

### 4-1. 担当者 1 名 × 新人 7 名の容量問題

- rubrics/ で「ペアトーク優先度最高」「同期に聞く文化を作る」とは書いてあるが、
  **同時に 7 名が Sprint 3 で詰まる**シナリオは現実に起こりうる
- マスタードキュメント 0-2 で「担当者が直接介入できない」前提だが、
  実際は Sprint 3 / Sprint 4 で介入頻度が跳ね上がる可能性

**緩和策**: 担当者は Day 11（Sprint 3 開始）と Day 13（Sprint 4 開始）の朝、
**全員集合の Q&A 時間を 30 分余分に確保**する運用を推奨。教材修正ではなく運用判断。

### 4-2. 案 C の「仕様の余白」が伝わるか

- spec §3 補足、lectures/time-traps Part 4、sprints/sprint-3-time、rubrics/sprint-3 の
  4 箇所に「仕様文と reference 実装にズレあり、自分で固定せよ」を書いてある
- ただし新人がこのメタ教育を受け止められるかは未知数。**ちゅんが想定したより
  「単に仕様書が雑」と受け取られる**リスクが残る

**緩和策**: 担当者が Day 11 朝の講義で **lectures/time-traps Part 4 を必ず読み合わせる**。
ここを抜くと案 C のメタ教育は機能しない。

### 4-3. Copilot トークン制約の具体値が教材にない

- basic-attitude §5 で「Copilot CLI はトークン課金、コードを賢くすることが本筋」は伝えた
- しかし **1 日あたりのトークン上限の目安**は教材に書いていない（会社固有の運用なので妥当な省略）
- 新人が「今日いくら使ったか」を確認する手段が不明

**対応案**: 担当者が研修開始時に「**Copilot 利用状況の確認方法**」を口頭で
共有する。教材には書かない（陳腐化が早い情報のため）。

### 4-4. WSL2 OFF 環境での `zoneinfo`

- Sprint 3 で `from zoneinfo import ZoneInfo` を使う
- Windows native Python では **tzdata パッケージが別途必要** な場合がある
  (`ImportError: No module named 'tzdata'` や `ZoneInfoNotFoundError`)
- `pyproject.toml` の dependencies に `tzdata>=2024.1; sys_platform == "win32"` を
  追加しておくと事故を防げる

**対応案**: `templates/pyproject.toml` と `reference/sprint{3,4}-answer/pyproject.toml` の
依存に上記を追加。次セッションで実施推奨。

---

## 5. 教材として優れている点（自画自賛・参考）

これは自分で書いた教材なので客観性に欠けるが、設計上の強みを記録:

1. **段階的 reference**: sprint0 → sprint1 → sprint2 → sprint3 → sprint4 が
   それぞれ動く完成プロジェクトで配置されている。新人が「自分が今 Sprint N までしか
   到達していない」状態と reference を 1:1 比較できる
2. **完了条件 pytest が機械的に決着**: 担当者の主観評価を排除する設計が徹底されている
3. **メタ教育の余白**: 案 C の「仕様を疑え」「自分で固定せよ」は、業界で言う
   "specification by example" の縮小版として教育的価値が高い
4. **notice.md による設計判断の透明性**: ちゅんが「なぜこうなったか」を全部追える。
   研修 v2 改訂時の判断材料として残る
5. **basic-attitude §4「なぜ触らないだけなのか」**: ツール選定 + 統一の意義の
   両面を哲学レベルで言語化。研修終了後も価値が残る

---

## 6. 教材として弱い点（自己批判）

1. **Windows 実機検証が未完**（§3-1 で記述）
2. **発展課題の「実装例」が題目止まり**（ちゅんが §6 で「題目だけで OK」と確定したので
   問題ないが、できる新人が早く進みすぎたら題目以上のサポートが必要）
3. **Day 14-15 の振り返り日マテリアルが薄い**（retrospective テンプレと発表手順だけで、
   担当者向けファシリテーション台本がない）
4. **ai-templates §11「コードを賢くする」が抽象論寄り**（具体的な before/after コード例で
   トークン消費量の差を見せられればさらに強い。次回改訂候補）
5. **`tests/conftest.py` の sys.path ハック**（§3-3）が新人視点では魔法に見える。
   解説が不足

---

## 7. リリース判断の最終的なレコメンド

### 7-1. このまま新人研修に使ってよいか？

**条件付き YES**。

条件:
- 担当者が研修開始 1 週間前に §3 のチェックリストを実行
- 特に §3-1（Windows + uv 実機検証）と §4-4（tzdata 依存追加）を済ませる
- 朝の講義（Day 9 / Day 11 / Day 13）を担当者が省略せず実施
- §4-1（容量問題）を見越して Day 11 / Day 13 に余裕を持たせた時間割を組む

### 7-2. このまま外部公開してよいか？

**まだ NO**。

理由:
- 社内固有情報（kaguya, nayotake, ちゅん, 社内 GHE 等）が随所にハードコードされている
- notice.md は **設計過程の生々しい議論**を含むので、組織内事情を出す可能性
- マスタードキュメント本文に「会社」「担当者」「ちゅん」など固有要素あり

外部公開するなら別途、**社内固有名詞の伏字化** と **公開用 README の作り直し** が必要。
ただし本研修の目的は社内利用なので、外部公開は対象外と判断。

### 7-3. ちゅんに上げる承認事項

1. 本コミット `8d2cb3d` を「新人研修 v1.0 候補」として承認
2. §3 の事前準備を担当者に依頼
3. §4-4（tzdata 追加）を次セッションで実施する判断
4. §6-3（Day 14-15 マテリアル強化）を実施するか判断

---

## 8. 次セッションの推奨 TODO

優先度高:
- [ ] `templates/pyproject.toml` と reference 各 pyproject.toml に `tzdata` を追加（§4-4）
- [ ] `docs/getting-started.md` を新規作成（§3-2）
- [ ] 各 Sprint 指示書の完了条件セクションに `cd users/<自分>/` を強調（§3-3）

優先度中:
- [ ] Day 14-15 ファシリテーション台本の追加（§6-3）
- [ ] ai-templates §11 に before/after コード例追加（§6-4）

優先度低:
- [ ] 発展課題の実装例（ちゅん判断: 不要）
- [ ] 外部公開用バリエーション（対象外）

---

## おわりに

技術的な完成度はリリース水準に達している。
**残るリスクは「環境（Windows）」「運用（担当者 1 名 7 新人）」「メタ教育の伝達」** の 3 つで、
これらはコードや教材で完全には解決できない領域。担当者の運用力に依存する。

逆に言えば、**担当者がこのリポジトリの設計意図を理解し、§3 / §4 のリスクを
事前に潰せば**、本研修は新人にとって意味のある 3 週間になるはず。

ちゅん、最終判断をお願いします。
