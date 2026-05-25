# Sprint 0: 仕様分析（実装なし）

**Day 6（1 日）**

> **このSprintはコードを書きません。仕様を読んで、不変条件を抽出するだけです。**
> 「コードを書きたい」衝動を抑える練習でもあります。

---

## 目的

「実装に入る前に、仕様から不変条件を抽出する」を経験する。
**実装しない Sprint** であることを強調します。

---

## 学習目標

- 仕様書を読んで、暗黙のルールを発見できる
- 不変条件を箇条書きで列挙できる
- Pydantic モデルの骨格を「動かなくていいから」書ける

---

## 渡される資料

- [`spec/underground-idol-cli.md`](../spec/underground-idol-cli.md) — 仕様書
- [`templates/data-models-skeleton.py`](../templates/data-models-skeleton.py) — Pydantic モデル骨格テンプレ
- [`templates/invariants.md`](../templates/invariants.md) — 不変条件抽出シートテンプレ

---

## 作業手順

### 1. 仕様書を 3 回読む（最低）

`spec/underground-idol-cli.md` を 3 回読んでください。
1 回目はざっと、2 回目で疑問を書き出し、3 回目で「これは不変条件かな？」を考えながら。

### 2. テンプレを自分のディレクトリにコピー

```bash
cd users/<自分>/
cp ../../templates/invariants.md ./invariants.md
cp ../../templates/data-models-skeleton.py ./data_models_skeleton.py
```

### 3. invariants.md を埋める

- 仕様書の `[INVARIANT-N]` タグは **そのまま転記**
- **タグになっていない暗黙の不変条件を最低 3 つ追加**
  - ヒント: ユーザー ID の形式、datetime のタイムゾーン、JSON 破損時の挙動、など

仕様書には書かれていないが、実装するなら必ず守るべきルール、を考えてください。

### 4. data_models_skeleton.py を編集

`User`, `Performance`, `Ticket`, `AdView` の 4 クラスの骨格を書く:

- `Field` の制約（`ge=0`、`min_length=1` など）をしっかり入れる
- **動かなくていい**（このSprint では実装テストを走らせない）
- **コメントを書く**: なぜその制約を入れたか

---

## 成果物

- `users/<自分>/invariants.md`: 9 個以上の不変条件
- `users/<自分>/data_models_skeleton.py`: 4 つのクラス、それぞれ最低 3 フィールド

---

## 完了条件

```bash
cd users/<自分>/
uv run pytest ../../tests/test_sprint0.py -v
```

これが全部 PASS すれば Sprint 0 完了。

---

## 担当者が見ること（評価ではない、観察）

機械チェックでは見えない「不変条件の質」を担当者が見ます:

- 「ポイントは 0 以上」だけでなく「整数」も含まれているか
- ユーザー ID の形式について何か考えたか
- ファイルが存在しないときの挙動について何か触れているか

ここで不合格にはしません。**気づいてないことは Sprint 1 で実装中に気づきます**。

---

## reference との差分を見る

Sprint 0 完了後、担当者が `reference/sprint0-answer/` を開放します。
`templates/diff-with-answer.md` をコピーして、自分との差分を言語化してください:

```bash
cp ../../templates/diff-with-answer.md ./diff-with-answer.md
# reference/sprint0-answer/ の invariants.md と data_models_skeleton.py を見て埋める
```

---

## 詰まったときの脱出口

- **「不変条件って何ですか？」**
  → AI に「`教えてください。Pydantic における不変条件と、なぜ大事かを例で説明してください。教えてください。`」
- **「9 個も思いつかない」**
  → AI に「underground-idol-cli の仕様書を渡しました。暗黙の不変条件を 5 つヒントだけください（答えは出さないで）」
- **仕様書の解釈で迷う**
  → 担当者に質問。担当者がわからなければちゅんに問い合わせ
- **「データクラスでよくない？」と思う**
  → 後で気づきます。今は Pydantic で書いてください。Day 5 で習った構文がそのまま使えます

---

## 次

Sprint 0 が終わったら、明日 Day 7 から Sprint 1: [sprint-1-user-ad.md](sprint-1-user-ad.md)。
ここからが本番です。
