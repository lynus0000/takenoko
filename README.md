# takenoko — 新人研修教材リポジトリ

> 竹のライフサイクル: 筍（takenoko）→ 若竹（nayotake）→ かぐや姫の世界（kaguya）。
> 本リポジトリは **初級新人研修** の教材です。

---

## このリポジトリは誰のためのもの？

| 読者 | 何を読むか |
|---|---|
| 新人（受講者） | [docs/basic-attitude.md](docs/basic-attitude.md) から読み始めてください |
| 担当者（研修進行役） | [rubrics/](rubrics/) と本 README の「担当者向け運用」を読んでください |
| ちゅん（設計者） | [training-curriculum-master.md](training-curriculum-master.md) と [notice.md](notice.md) |
| Claude Code | [CLAUDE.md](CLAUDE.md) を必ず先に読むこと |

---

## 研修の全体像（3週間 × 15 営業日）

```
Week 1 (Day 1-5):   環境と Python 基礎
Week 2 (Day 6-10):  地下アイドル CLI 前半 (Sprint 0-2)
Week 3 (Day 11-15): 地下アイドル CLI 後半 + 振り返り (Sprint 3-4)
```

期間は実質 4〜5 週間に膨らむ前提で設計されています。詳細は
[training-curriculum-master.md](training-curriculum-master.md) を参照。

---

## ディレクトリ構造

```
takenoko/
├── README.md                            ← 今読んでいるファイル
├── CLAUDE.md                            ← Claude Code 向け振る舞い指示
├── notice.md                            ← 教材生成中の懸念・問題点メモ
├── training-curriculum-master.md        ← マスタードキュメント（ちゅんが書く）
│
├── docs/                                ← 新人共通ドキュメント
│   ├── basic-attitude.md                  研修初日に必読
│   └── ai-templates.md                    AI への質問テンプレ集
│
├── lectures/                            ← 朝の講義資料（担当者が読む）
│   ├── ddd-and-boundary-value-testing.md  Day 9 朝
│   └── time-traps.md                      Day 11 朝
│
├── spec/                                ← 仕様書
│   └── underground-idol-cli.md            地下アイドル CLI 仕様
│
├── week1/                               ← Week 1 各日マテリアル
│   ├── day-1-environment.md
│   ├── day-2-bash.md
│   ├── day-3-git-ghe.md
│   ├── day-4-python-basics.md
│   └── day-5-pytest-pydantic.md
│
├── sprints/                             ← Sprint 0-4 新人向け指示書
│   ├── sprint-0-analysis.md
│   ├── sprint-1-user-ad.md
│   ├── sprint-2-ticket.md
│   ├── sprint-3-time.md
│   └── sprint-4-ai-refactor.md
│
├── rubrics/                             ← 各 Sprint 担当者向け
│   └── sprint-{0..4}.md
│
├── tests/                               ← 各 Sprint 完了条件 pytest
│   └── test_sprint{0..4}.py
│
├── templates/                           ← 新人に渡す空テンプレ
│   ├── pyproject.toml
│   ├── data-models-skeleton.py
│   ├── cli-skeleton.py
│   ├── storage-skeleton.py
│   ├── time-helpers.py
│   ├── invariants.md
│   ├── memo.md
│   ├── retrospective.md
│   └── diff-with-answer.md
│
├── reference/                           ← 各 Sprint の正解教材（適時開放）
│   └── sprint{0..4}-answer/
│
├── advanced/                            ← 発展課題
│   ├── easy/ medium/ hard/
│
└── users/                               ← 新人各自の作業ディレクトリ
```

---

## 標準技術スタック（厳守）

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

詳細は [CLAUDE.md](CLAUDE.md) を参照。

---

## 担当者向け運用（要約）

詳細は各 `rubrics/sprint-N.md` を参照。

- 担当者は **教える人ではなく伴走する人**
- 教えるのは AI（Copilot CLI）
- 担当者は「全体進捗管理」「機械評価の確認」「機械評価で見えない懸念点の記録」
- 判断に迷ったら、**新人に AI へ聞かせる**のが正解

### 1 日のリズム（標準）

```
9:30   朝会（10 分）: 各自「今日やること」を 1 行で言う
午前    各自作業
12:00  昼休み
13:00  各自作業
15:00  ペアトーク（30 分）: 隣の同期と「今やってること」を交換
17:00  夕会（15 分）: 「今日できたこと、詰まったこと」を 1 行で言う
17:30  各自 memo.md に追記、push
```

---

## 新人の作業開始手順

担当者が新人に伝える:

1. `git clone` してこのリポジトリを取得
2. `users/<自分の名前>/` を作る
3. `docs/basic-attitude.md` を読む
4. `week1/day-1-environment.md` から始める
5. その日の memo を `users/<自分>/memo.md` に書く

---

## このリポジトリと姉妹リポジトリ

| リポジトリ | 役割 |
|---|---|
| takenoko（本リポジトリ） | 初級新人研修教材 |
| nayotake | 中級教材 |
| kaguya | メイン開発リポジトリ、本番システム |

---

## 困ったとき

- 新人が詰まる: 各 Sprint の「詰まったときの脱出口」セクションを参照
- 担当者が判断に迷う: AI に聞かせる → それでもダメならちゅんに上げる
- カリキュラム自体の疑義: ちゅんに相談（GitHub Issue または別途のチャネル）

---

## ライセンス / 公開範囲

社内専用。外部公開しないこと。
