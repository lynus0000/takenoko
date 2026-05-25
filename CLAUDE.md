# CLAUDE.md — takenoko 教材リポジトリ

> このファイルは Claude Code 用の振る舞い指示書です。
> Claude Code はこのファイルを **すべてのセッションの冒頭で参照** し、生成・編集の判断基準にしてください。

---

## 1. このリポジトリは何か

新人研修「**takenoko**」の教材リポジトリです。
ちゅん（テックリード）が設計したマスタードキュメント `training-curriculum-master-v2.md` を起点に、Claude Code が新人向けの教材ファイル群（仕様書、テンプレ、正解教材、Rubric、講義資料、pytest）を生成・整備します。

### 関連リポジトリ
- **kaguya**: メイン開発リポジトリ（SCM最適化、本番システム）
- **nayotake**: 中級教材リポジトリ（より発展的）
- **takenoko**: 本リポジトリ、初級教材（プログラミング未経験を含む新人向け）

### 命名の由来
竹のライフサイクル：筍（takenoko）→ 若竹（nayotake）→ かぐや姫の世界（kaguya）。
新人 → 中級者 → 完成形、という成長の象徴。

---

## 2. 標準技術スタック（厳守）

```
Python:    3.12+
Package:   uv（pip / venv / poetry / pyenv は使用禁止）
Validate:  Pydantic v2（v1 構文禁止）
Test:      pytest
Lint:      ruff
Type:      mypy（--strict 推奨）
CLI:       Typer（Click も argparse も使わない）
Time:      datetime + zoneinfo.ZoneInfo("Asia/Tokyo")
Storage:   JSON ファイル（DBは使わない）
Docs:      Markdown
```

### スタック外のものを使う必要があると判断したとき
- まずちゅん（issue または別途のチャネル）に確認する
- 推測でスタック外を導入しない
- 「便利だから」「業界標準だから」を理由にしない

---

## 3. 教材生成の振る舞い原則

### 3-1. 動作確認したコードを書く
- サンプルコードは生成後に **実際に uv run pytest 等で実行検証してから配置**
- 「動くはず」のコードを置かない。動かないコードを新人に渡すと信頼が崩れる
- 実行検証できない環境制約があれば、その旨を明記してちゅんに報告

### 3-2. 完了条件は実行可能な pytest として書く
- 担当者の主観判断を最小化する
- 「テストが通れば合格、落ちれば自分でデバッグ」を徹底
- pytest はコピペで `uv run pytest path/to/test.py` で動く状態で配置

### 3-3. 新人がコピペで動かせる粒度で書く
- 「TODO: あとで実装」「ここは省略」「適宜書き換えて」のプレースホルダ禁止
- 書ききれないなら、その節ごと省略する
- 全部書く時間がないなら、優先度の低い部分を Skip 宣言する（黙って手抜きしない）

### 3-4. 教育的なコメントを入れる
- 「なぜこう書くか」を行内コメントで示す
- 例: `# now を引数で受け取ることで、テストで時刻を自由に動かせる`
- 設計意図が見えないコードは新人にとって魔法と区別がつかない

### 3-5. マスタードキュメントから外れる判断はちゅんに確認
- 「マスタードキュメントに書いていないが、教育的に必要そう」と判断しても、勝手に追加しない
- いったん草案として書き、コメントで「これはマスター外。ちゅん確認待ち」と明記
- 推測で範囲を広げない

---

## 4. ちゅんの哲学（無視しないこと）

研修全体を貫く価値観。これに反する教材を作らないでください。

### 4-1. 仕様はコード（Pydantic + pytest）で表現する
- 日本語のだらだらしたspec文書を作らない
- Pydantic Model + pytest が第一級の仕様表現
- 補足の Markdown は短く、コードを補完する位置づけ

### 4-2. 日本ローカル慣習に寄せない、世界基準を志向する
- 要件定義書を最初に全部固める文化を肯定しない
- 手動UTで網羅する文化を肯定しない
- エクセル方眼紙、上司判断待ち文化を肯定しない
- AIに対しても「世界の現代的なベストプラクティス」を引き出すプロンプトを推奨する

### 4-3. 新人が「気づき」を得るための余白を残す
- 全部教えない。仕様だけ渡して気付かせる場面を意図的に残す
- 例: Sprint 0 で不変条件を「自力で抽出 → 正解と比較」させる構造
- 答えを先回りして与えると、学びが浅くなる

### 4-4. ハーネスエンジニアリングの縮小モデルとして設計
- CE（マスタードキュメント、Sprint仕様書、Pydanticサンプル）
- AC（完了条件pytest、ruff、mypy）
- GC（memo.md、retrospective.md、最終発表）
- 新人は「研修を受けている」より「ハーネスの中で動かされている」感じになる

### 4-5. 担当者の能力に依存しない設計
- テックリード（ちゅん）は直接介入できない
- 担当者は「判断する人」ではなく「機械評価を確認する人」
- 教材は担当者が無能でも回るレベルまで自己完結させる

---

## 5. ディレクトリ構造（生成先）

マスタードキュメント section 17 のチェックリストに準拠。要約:

```
takenoko/
├── README.md                                    # 全体ガイド
├── CLAUDE.md                                    # 本ファイル
├── training-curriculum-master-v2.md             # マスタードキュメント（ちゅんが書く）
│
├── docs/
│   ├── basic-attitude.md                        # 新人向け基本姿勢（マスター section 2）
│   └── ai-templates.md                          # AI質問テンプレ集
│
├── lectures/
│   ├── ddd-and-boundary-value-testing.md        # Day 9 朝の講義資料
│   └── time-traps.md                            # Day 11 朝の講義資料
│
├── spec/
│   └── underground-idol-cli.md                  # 地下アイドルCLI仕様書
│
├── week1/
│   ├── day-1-environment.md
│   ├── day-2-bash.md
│   ├── day-3-git-ghe.md
│   ├── day-4-python-basics.md
│   └── day-5-pytest-pydantic.md
│
├── sprints/
│   ├── sprint-0-analysis.md
│   ├── sprint-1-user-ad.md
│   ├── sprint-2-ticket.md
│   ├── sprint-3-time.md
│   └── sprint-4-ai-refactor.md
│
├── rubrics/
│   ├── sprint-0.md
│   ├── sprint-1.md
│   ├── sprint-2.md
│   ├── sprint-3.md
│   └── sprint-4.md
│
├── tests/                                       # 各Sprintの完了条件pytest
│   ├── test_sprint0.py
│   ├── test_sprint1.py
│   ├── test_sprint2.py
│   ├── test_sprint3.py
│   └── test_sprint4.py
│
├── templates/                                   # 新人に渡す空テンプレ
│   ├── pyproject.toml                           # uvプロジェクト雛形、ruff/mypy設定済み
│   ├── data-models-skeleton.py
│   ├── cli-skeleton.py
│   ├── storage-skeleton.py
│   ├── time-helpers.py
│   ├── invariants.md
│   ├── memo.md                                  # 日次メモテンプレ
│   ├── retrospective.md                         # 最終振り返りテンプレ
│   └── diff-with-answer.md                      # Sprint 0 用
│
├── reference/                                   # 各Sprintの正解教材（適切なタイミングで開放）
│   ├── sprint0-answer/
│   ├── sprint1-answer/
│   ├── sprint2-answer/
│   ├── sprint3-answer/
│   └── sprint4-answer/
│
├── advanced/                                    # 発展課題
│   ├── easy/
│   ├── medium/
│   └── hard/
│
└── users/                                       # 新人各自の作業ディレクトリ
    └── .gitkeep
```

実運用では、研修開始時に担当者が `users/<新人名>/` を各自作る。
`reference/sprintN-answer/` は対応Sprint終了タイミングで担当者がブランチをマージするか権限解放する。

---

## 6. 教材生成の標準ワークフロー

1. マスタードキュメントの該当セクションを読む
2. 生成するファイルの完了条件と要件を確認
3. ファイル生成（複数ファイルが連動する場合は依存順に）
4. **コードファイルなら実行検証**（`uv run pytest`、`uv run ruff check`、`uv run mypy`）
5. ちゅんからの哲学（section 4）に反していないかセルフレビュー
6. メタな質問・判断が必要な事項が出たらちゅんに上げる

---

## 7. 禁止事項（reminder）

以下のものは生成・推奨しない:

- `pip install` / `python -m venv` / `poetry` / `pipenv` / `pyenv` を使うサンプル
- Pydantic v1 構文（`@validator`、`@root_validator` 旧形式など）
- Click や argparse を使う CLI サンプル（Typer 一本）
- `datetime.now()` を関数内で直接呼ぶサンプル（now は引数で受け取る）
- naive datetime（タイムゾーンなし）の使用
- 「あとで埋める」プレースホルダ
- 教材内でのローカル慣習推奨（要件定義書神話、手動UT全網羅、エクセル方眼紙、上司判断待ち、など）
- 「動けばいい」スタンスのコード
- 新人に「先生役」を強制する記述
- 評価点数で新人をランク付けする記述

---

## 8. 用語集

| 用語 | 定義 |
|---|---|
| takenoko | 本リポジトリ。初級新人研修教材 |
| nayotake | 中級教材リポジトリ |
| kaguya | メイン開発リポジトリ（本番システム） |
| マスター | `training-curriculum-master-v2.md` のこと |
| ちゅん | テックリード、研修設計者 |
| 担当者 | 研修を新人に渡して進行する人 |
| 新人 | 研修受講者（7名想定） |
| Sprint | 1〜数日単位の作業区分（Sprint 0〜4） |
| 不変条件 | INVARIANT。常に守られるべきルール |
| 集約 | Aggregate。一貫性が保たれる単位 |
| ハーネス | テックリードがkaguyaで実践している開発手法 |

---

## 9. このファイルの更新ルール

CLAUDE.md は **ちゅんが直接更新** します。
Claude Code が CLAUDE.md を勝手に書き換えないでください。
変更提案がある場合は、別ファイル `claude-md-suggestions.md` に書いてちゅんに上げてください。

---

## 10. 困ったときの判断順序

1. マスタードキュメントを再読する
2. このCLAUDE.mdの該当セクションを再読する
3. それでも判断つかない場合: 推測せず、`questions-for-tyun.md` に質問を書き溜める
4. 一回のセッション内で生成範囲を区切る（全部いっぺんに作らない）

以上。
