# 新人研修マスタードキュメント — 地下アイドルCLI（仮）

> このドキュメントはClaude Codeに対する指示書を兼ねた、新人研修のマスター仕様です。
> Claude Codeはこれを起点に、各Sprintのマテリアル（仕様書、テストコード、Rubric、新人向け指示書）を生成してください。
>
> 想定読者:
> 1. Claude Code（マテリアル生成エージェント）
> 2. 研修担当者（マテリアルを新人に渡す人）
> 3. テックリード（ちゅん、間接介入）

---

## 0. メタ情報

### 0-1. このドキュメントの位置づけ

研修自体を**ハーネスエンジニアリング**の縮小実例として設計する。

| ハーネス要素 | 研修における実体 |
|---|---|
| CE (Context Engineering) | このマスタードキュメント、各Sprintの仕様書、Pydanticサンプル |
| AC (Architectural Constraints) | 各Sprintの完了条件pytest、ruff、mypy |
| GC (Garbage Collection) | 各Sprint末のretrospective、最終週の発表 |

新人は「研修を受けている」感じよりも「ハーネスの中で動かされている」感じになる。これは意図的設計です。

### 0-2. 制約条件

- **期間**: 月〜金の3週間（営業日15日）。実質4〜5週間に膨らむ前提で設計。
- **対象**: プログラミングほぼ未経験を想定（できる子には発展課題で対応）
- **環境**: Windows、WSL2 OFF状態（研修終盤で解禁見込み）
- **AI**: Copilot CLIのみ使用可、トークン制約あり
- **担当者**: テックリードが直接介入できない。担当者は機械的判定に依存
- **設計者**: ちゅん（直接タッチせず、ドキュメントとClaude Code経由で間接介入）

### 0-3. Claude Codeへの最重要指示

1. 各Sprintのマテリアルを生成する際、**完了条件は必ず実行可能なpytestとして書く**
2. **担当者が判断する余地を最小化**する。テストが通ればOK、落ちれば自分でデバッグ、というルールを徹底
3. Pydantic v2 を使う（v1ではない）
4. サンプルコードは**動作確認したコード**を提供すること（疑似コード禁止）
5. 新人が詰まったときの脱出口を**各Sprintごとに具体的に**書くこと
6. 「研修開始曜日」は決まっていないので、日付ではなく **Day番号** で書くこと

---

## 1. 全体カリキュラム

### 1-1. 3週間構成

```
Week 1 (Day 1-5): 環境とPython基礎
  Day 1: 環境構築（Python、Git Bash、エディタ）
  Day 2: Bashコマンドの最低限、PowerShellの存在認識
  Day 3: Git基礎、GitHub
  Day 4: Python基礎構文
  Day 5: テストとPydantic入門（FizzBuzzをテストファーストで）

Week 2 (Day 6-10): 地下アイドルCLI 前半
  Day 6:  Sprint 0  仕様分析（実装なし、不変条件抽出）
  Day 7:  Sprint 1  User と AdView（広告視聴・ポイント加算）
  Day 8:  Sprint 1  続き、テスト充実
  Day 9:  Sprint 2  Performance と Ticket（購入ロジック）
  Day 10: Sprint 2  続き、不変条件の型表現

Week 3 (Day 11-15): 地下アイドルCLI 後半 + 振り返り
  Day 11: Sprint 3  時刻ロジック（解禁日時、日次制限の境界）
  Day 12: Sprint 3  続き、タイムゾーンの罠
  Day 13: Sprint 4  AI連携（仕様変更をAIに実装させ、テストで検証）
  Day 14: retrospective.md 執筆、コードレビュー
  Day 15: 発表（5-10分）、予備日
```

### 1-2. できる子向け発展課題（並走）

各Sprintをすでに終えた新人は以下から選択：

- dataclass + 手書きvalidator版を書いて、Pydantic版と比較する
- TypeScript / Rust で同じCLIを書く
- テストカバレッジを95%以上にする
- GitHub Actions で CI を組む
- ハーネスエンジニアリングのドキュメント（社内）を読み、自分の言葉で要約する

---

## 2. 新人に教える基本姿勢

> このセクションは新人が研修初日に読む最重要ドキュメント。Claude Codeはこのまま `basic-attitude.md` として複製して使ってください。

### 2-1. AIとの付き合い方の3原則

#### 原則1: わからない単語・概念をその場で消化する

研修中、知らない言葉が次々と出てきます。その場で消化してください。**「あとで調べる」は禁止**です。あとで調べる時間は存在しません。

**使うフレーズ**:
```
教えてください。○○。教えてください。
```

このフレーズの意味は「○○を教えてもらうまで、私は判断を保留にします」という宣言です。AIは説明してくれます。説明を読んで、わかったらそこで判断を再開します。

例:
```
教えてください。Pydanticのmodel_validator。教えてください。
教えてください。集約境界。教えてください。
教えてください。タイムゾーンとaware/naive datetime。教えてください。
```

理解できない説明が返ってきたら、もう一度同じフレーズで聞き直す。理解できたと思ったら、自分の言葉で再説明させて確認する。

#### 原則2: 時間切れで判断できないときはAIに採点させる

迷ったまま時間を浪費するくらいなら、AIに採点で決めてもらう。**ただしこれは最後の手段**です。

**使うフレーズ**:
```
私に迎合することなく、テックリードとして高強度で思考を行い、
世間のベストプラクティスも加味した上で、
選択肢に10点満点採点を付与すべく再度検討してください。
```

このフレーズを使うと、AIは「あなたが好きそうな答え」ではなく「客観的な評価」を返すように振る舞います。点数が出たら高い方を選ぶ。判断に使った時間が無駄にならない。

#### 原則3: AIに頼り切らない

**自己成長がもっとも重要**です。AIを使ってモノができるのは当たり前。**AIを使いこなせる人間ができることに価値**があります。

- モノができることに縛られない、囚われない
- 「動いた」「テストが通った」で満足しない
- なぜ動くか、なぜテストが通るかを自分の言葉で説明できるようにする
- 1日の終わりに「今日何を理解したか」を1行で書く

AIが書いたコードを読まずにコピペするのは、研修の目的から完全に外れます。検出されたら担当者が止めます。

### 2-2. 詰まったときの行動順序

1. エラーメッセージを読む（読まずにAIに投げない）
2. エラーメッセージをAIに見せて、何が起きているか説明させる
3. AIに修正案を出させる前に、**自分で原因を予測する**
4. 修正案とAIの説明を見比べて、自分の予測が正しかったか確認する
5. それでも詰まったら、同期に聞いてもよい（「先生役」と固定された人ではなく、近くの人に）
6. 30分詰まったら担当者に報告

### 2-3. 1日のリズム

```
朝   : 昨日の retrospective を1行で振り返る
午前 : Sprint のタスクに取り組む
昼   : 同期と「今やっていること」を口頭で説明し合う（言語化練習）
午後 : 続き
夕方 : テスト全体を走らせる、コミット、push
最後 : 今日のメモを memo.md に追記
```

---

## 3. Week 1: 環境とPython基礎

> Claude Codeへ: このセクションを元に、各Dayの新人向け作業手順書（`day-N.md`）を生成してください。
> 各Day:
> - 達成すべきこと（チェックリスト）
> - 作業手順（コマンド単位）
> - つまずきポイントと脱出口
> - 完了条件
> を含む形にしてください。

### Day 1: 環境構築

**達成すべきこと**:
- [ ] Python 3.12 以上がインストールされている
- [ ] Git Bash がインストールされている
- [ ] VS Code がインストールされ、Python拡張が入っている
- [ ] `python --version` で 3.12 以上が表示される
- [ ] `git --version` で何か表示される
- [ ] Hello World が動く
- [ ] Pythonの仮想環境 (venv) を作成し、activate できる
- [ ] pip install pydantic pytest できる

**完了条件**:
```bash
$ python --version
Python 3.12.x or above

$ python -c "import pydantic; print(pydantic.VERSION)"
2.x.x

$ python -c "import pytest; print(pytest.__version__)"
x.x.x

$ git --version
git version x.x.x
```

これらが全部通れば完了。

**つまずきポイント**:
- Windowsのパスに日本語が含まれている → 英字のフォルダに作業ディレクトリを作る
- pythonコマンドが見つからない → PATHの設定。AIに「Windowsで python コマンドがPATHにない。どう直す？」と聞く
- 会社のプロキシでpipが落ちる → 担当者に確認

### Day 2: コマンドラインとBash

**達成すべきこと**:
- [ ] cd, ls, pwd, mkdir, cat, grep, パイプ `|`, リダイレクト `>` `>>` を使える
- [ ] 自分のホームディレクトリと作業ディレクトリの違いを理解する
- [ ] PowerShellがWindowsに最初から入っていることを認識する（使わなくてOK）
- [ ] Git Bashで `~/training/` ディレクトリを作って、その中で作業する

**完了条件**: 以下のシェル課題が全部解ける
```bash
# 課題1: ~/training/ の下に day2/ を作り、day2/notes.txt に "hello" と書き込め
# 課題2: notes.txt の中身を表示せよ
# 課題3: ~/training/ の下のファイル一覧を表示し、その中で .txt で終わるものだけ抽出せよ
# 課題4: ls の結果を ~/training/file-list.txt に書き出せ
# 課題5: file-list.txt から "day2" を含む行を抽出せよ
```

各課題のコマンドを `day2-answers.txt` に書いて提出。

### Day 3: Git と GitHub

**達成すべきこと**:
- [ ] git init, add, commit, status, log を使える
- [ ] branch, checkout（git switch）, merge を使える
- [ ] GitHubのアカウントを持っている（既に持っていればOK）
- [ ] リポジトリを作り、push できる
- [ ] PRを作る練習を最低1回する

**完了条件**:
- GitHubに `training-day3` リポジトリが存在し、コミットが3つ以上ある
- ブランチを切ってPRを作り、自分でマージできた経験がある

**つまずきポイント**:
- GitHubの認証 → Personal Access Token か SSH 鍵。会社の方針を担当者に確認
- main vs master → どっちも同じようなもの。新しく作るときは main を使う

### Day 4: Python基礎構文

**達成すべきこと**:
- [ ] 変数、型、if/else、for、while を書ける
- [ ] 関数を定義し、呼び出せる
- [ ] クラスを定義し、インスタンス化できる
- [ ] list, dict, set, tuple を使える
- [ ] try/except でエラー処理を書ける
- [ ] ファイルを開いて読み書きできる
- [ ] **型ヒントを書く習慣をつける**（`def f(x: int) -> str:`）

**完了条件**: 以下のpytestが全部通る
```python
# tests/test_day4.py（Claude Codeが具体的に生成）

from day4_exercises import add, greet, Counter, read_lines

def test_add():
    assert add(2, 3) == 5

def test_greet():
    assert greet("ちゅん") == "Hello, ちゅん"

def test_counter():
    c = Counter()
    c.increment()
    c.increment()
    assert c.value == 2

def test_read_lines(tmp_path):
    f = tmp_path / "test.txt"
    f.write_text("a\nb\nc\n", encoding="utf-8")
    assert read_lines(f) == ["a", "b", "c"]
```

**Claude Codeへ**: 上記の他に、型ヒントの理解度を測るテスト、try/except の理解度を測るテストを追加してください。

### Day 5: テストとPydantic入門

**達成すべきこと**:
- [ ] pytest の基本的な使い方を理解する（`pytest`、`pytest -v`、`pytest path/to/test.py::test_func`）
- [ ] assert、parametrize、fixture を使える
- [ ] **テストを先に書いて、後から実装する**経験を最低1回する（テストファースト）
- [ ] Pydantic v2 の BaseModel を定義できる
- [ ] Pydantic の Field（制約付き型）を使える
- [ ] Pydantic の `model_validator` を使える
- [ ] ruff と mypy が何をするものか説明できる

**完了条件**: 以下の課題が完了
```python
# 課題A: FizzBuzz をテストファーストで実装
# 1. tests/test_fizzbuzz.py に5つ以上のテストを書く
# 2. テストが全部 RED であることを確認
# 3. fizzbuzz.py に実装を書く
# 4. テストが全部 GREEN になることを確認

# 課題B: Pydantic で「正の整数しか受け付けない PositiveInteger 型」を作り、
#        Userクラス（user_id: str、age: PositiveInteger）を定義
# 3. age = 0 や age = -1 を渡すと ValidationError になることをテストで確認
```

**Claude Codeへ**: この日は特に丁寧にマテリアルを作ること。新人がここで挫折すると、Week 2以降が全部崩れる。
- Pydantic v2 の構文をサンプルで複数パターン見せる
- TDDの「Red→Green→Refactor」サイクルを図解する
- mypy と ruff は「あること」だけ示し、使い方は深掘りしない

---

## 4. 地下アイドルCLI仕様書

> Claude Codeへ: このセクションを `spec/underground-idol-cli.md` として独立ファイルに展開してください。
> 新人がSprint 0で読むメインドキュメントになります。

### 4-1. ストーリー

地下アイドルの単独公演のチケットを買えるCLIアプリです。
ファンは広告を見てポイントを貯め、ポイントでチケットを購入します。
認証も決済もありません。DBも使いません。すべてJSONファイルで永続化します。

### 4-2. コマンド一覧

```
underidol register --user-id <ID>
  ユーザーを新規登録する

underidol watch-ad --user-id <ID>
  広告を視聴する。50ポイントが付与される。

underidol list-performances
  購入可能な公演の一覧を表示する

underidol buy --user-id <ID> --performance-id <PID>
  公演のチケットを購入する

underidol my-tickets --user-id <ID>
  自分の購入済みチケット一覧を表示する

underidol status --user-id <ID>
  自分の状態（ポイント、本日の広告視聴回数、購入済みチケット）を表示する
```

### 4-3. 仕様（不変条件タグ付き）

```
[INVARIANT-1] ポイント残高は常に0以上の整数である
[INVARIANT-2] 同一ユーザーが同一公演のチケットを2枚以上持つことはない
[INVARIANT-3] 各公演の販売済み席数は capacity（=5）を超えない
[INVARIANT-4] 広告視聴は1ユーザーにつき1日3回まで（日付はJST基準）
[INVARIANT-5] チケット販売は「公演日の前々週金曜0時（JST）」以降のみ可能
                例: 6月7日(土)公演 → 5月23日(金) 00:00 JST 以降に解禁
[INVARIANT-6] 広告視聴で得られるポイントは1回50ポイント
[INVARIANT-7] チケット価格は1枚200ポイント
[INVARIANT-8] ユーザーIDは一意である
[INVARIANT-9] 公演IDは一意である

[BEHAVIOR-1] watch-ad は4回目以降、エラーを返す（日次リセット）
[BEHAVIOR-2] buy はポイント不足、解禁前、重複購入、満席、いずれかでエラー
[BEHAVIOR-3] エラーメッセージは「何が原因か」が新人にもわかる日本語にする
```

### 4-4. 公演データのシード

```
公演ID: PERF-001、公演名: 第1回単独公演、公演日時: 2026-06-07 18:00 JST、capacity: 5
公演ID: PERF-002、公演名: 第2回単独公演、公演日時: 2026-06-08 18:00 JST、capacity: 5
公演ID: PERF-003、公演名: 第3回単独公演、公演日時: 2026-06-14 18:00 JST、capacity: 5
公演ID: PERF-004、公演名: 第4回単独公演、公演日時: 2026-06-15 18:00 JST、capacity: 5
```

研修開始日が動いても困らないように、**「現在時刻」は実時刻ではなく、設定ファイルまたはコマンドオプションで上書き可能**にする。これがINVARIANT-5の検証に必須。

```
underidol --now "2026-05-23T00:00:00+09:00" buy --user-id U1 --performance-id PERF-001
```

### 4-5. 永続化

```
data/
  users.json         # ユーザー一覧と保有ポイント、購入履歴
  ad-views.json      # 広告視聴ログ（ユーザーID、視聴日時）
  performances.json  # 公演マスター（書き換えない）
  tickets.json       # 販売済みチケット
```

JSON Schema は Pydantic Model のスキーマから自動生成すること（手書きしない）。

---

## 5. Sprint 0: 仕様分析（実装なし）

**Day 6**

### 5-1. 目的

「実装に入る前に、仕様から不変条件を抽出する」を経験する。
**実装しないSprint**であることを強調する。コードを書きたい衝動を抑える練習でもある。

### 5-2. 学習目標

- 仕様書を読んで、暗黙のルールを発見できる
- 不変条件を箇条書きで列挙できる
- Pydanticモデルの骨格を「動かなくていいから」書ける

### 5-3. 渡す資料

- `spec/underground-idol-cli.md`（仕様書）
- `templates/data-models-skeleton.py`（Pydanticモデルの空テンプレ）
- `templates/invariants.md`（不変条件抽出シートのテンプレ）

### 5-4. 作業内容

1. 仕様書を3回読む（最低）
2. `invariants.md` に不変条件を箇条書きで列挙する
   - 仕様書のINVARIANTタグはそのまま転記してよい
   - **タグになっていない暗黙の不変条件を最低3つ追加する**（例: ユーザーIDの形式、JSONファイルが破損しているときの挙動、etc）
3. `data-models-skeleton.py` を編集して、`User`、`Performance`、`Ticket`、`AdView` のPydanticモデル骨格を書く
   - Field の制約（`ge=0`、`min_length=1` など）を入れる
   - **動かなくていい**（このSprintではテストを走らせない）

### 5-5. 成果物

- `invariants.md` に9個以上の不変条件
- `data-models-skeleton.py` に4つのクラス、それぞれ最低3フィールド

### 5-6. 完了条件（Claude Codeへ: 以下を pytest として実装）

```python
# tests/test_sprint0.py
import pathlib

def test_invariants_md_exists():
    p = pathlib.Path("invariants.md")
    assert p.exists()

def test_invariants_count():
    """不変条件が9個以上書かれている（仕様の7個 + 暗黙の2個以上）"""
    content = pathlib.Path("invariants.md").read_text(encoding="utf-8")
    # 箇条書きの行を数える
    bullets = [line for line in content.splitlines() if line.strip().startswith(("-", "*", "・"))]
    assert len(bullets) >= 9, f"不変条件が足りない。現在 {len(bullets)} 個"

def test_skeleton_has_four_classes():
    from data_models_skeleton import User, Performance, Ticket, AdView
    assert all([User, Performance, Ticket, AdView])

def test_user_has_required_fields():
    from data_models_skeleton import User
    fields = User.model_fields
    assert "user_id" in fields
    assert "points" in fields
    # 他にも何かがあること
    assert len(fields) >= 3
```

### 5-7. 担当者チェックポイント

機械チェックでは見えない「不変条件の質」を担当者が見る：
- 「ポイントは0以上」だけでなく「整数」も含まれているか
- ユーザーIDの形式について何か考えたか
- ファイルが存在しないときの挙動について何か触れているか

ただし**ここで不合格にしない**。気づいてないことは Sprint 1 で実装中に気づく。担当者は「気づき」をメモして、後で本人に振り返らせる材料にする。

### 5-8. 詰まったときの脱出口

- 「不変条件って何ですか？」 → AIに「Pydanticにおける不変条件と、なぜ大事かを例で説明してください」と聞く
- 「9個も思いつかない」 → AIに「underground-idol-cli の仕様書を渡しました。暗黙の不変条件を5つヒントだけください（答えは出さないで）」と聞く
- 仕様書の解釈で迷う → 担当者に質問する。担当者がわからなければちゅんに問い合わせ

---

## 6. Sprint 1: User と AdView

**Day 7-8（2日）**

### 6-1. 目的

最初の動くコードを書く。広告視聴とポイント加算を実装。
「型による不変条件表現」と「テスト駆動」を体験する。

### 6-2. 学習目標

- Pydantic Model を完成させる
- pytest で正常系・異常系のテストを書ける
- ポイントの加算ロジックを副作用なしの関数として書ける（イミュータブル指向）
- ファイル永続化を簡単な形で実装できる
- CLIフレームワーク（推奨: Typer または Click）の基本を理解する

### 6-3. 渡す資料

- Sprint 0 の成果物
- `templates/cli-skeleton.py`（CLIの空テンプレ）
- `templates/storage-skeleton.py`（JSON読み書きの空テンプレ）

### 6-4. 作業内容

1. `User` モデルを完成させる
   - `user_id: str`、`points: NonNegativeInt = 0`
2. `AdView` モデルを完成させる
   - `user_id: str`、`viewed_at: datetime`
3. `register` コマンドを実装
4. `watch-ad` コマンドを実装
   - 1日3回制限はSprint 3で実装するので、ここでは**無制限でよい**（INVARIANT-4はSprint 3）
   - 1回50ポイント加算は実装する
5. `status` コマンドを実装（ポイントだけ表示）
6. tests/ に最低10個のテストを書く

### 6-5. 成果物

- `models.py` に User, AdView の完全実装
- `commands/register.py`, `commands/watch_ad.py`, `commands/status.py`
- `storage.py` にJSON読み書き
- `tests/test_sprint1.py` に10個以上のテスト

### 6-6. 完了条件（Claude Codeへ: 以下を実装）

```python
# tests/test_sprint1.py（骨子。Claude Codeが完全版を生成）
from underidol.models import User
from underidol.commands.register import register_user
from underidol.commands.watch_ad import watch_ad
from underidol.storage import JsonStorage

def test_user_with_negative_points_raises():
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        User(user_id="U1", points=-1)

def test_register_creates_user(tmp_path):
    storage = JsonStorage(tmp_path)
    register_user(storage, user_id="U1")
    users = storage.load_users()
    assert "U1" in users
    assert users["U1"].points == 0

def test_register_duplicate_user_raises(tmp_path):
    storage = JsonStorage(tmp_path)
    register_user(storage, user_id="U1")
    with pytest.raises(ValueError):
        register_user(storage, user_id="U1")

def test_watch_ad_adds_50_points(tmp_path):
    storage = JsonStorage(tmp_path)
    register_user(storage, user_id="U1")
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 23, 10, 0, tzinfo=JST))
    assert storage.load_users()["U1"].points == 50

def test_watch_ad_for_nonexistent_user_raises(tmp_path):
    storage = JsonStorage(tmp_path)
    with pytest.raises(ValueError):
        watch_ad(storage, user_id="UNKNOWN", now=datetime(2026, 5, 23, 10, 0, tzinfo=JST))

# 他5個以上のテスト（Claude Codeが追加）
```

### 6-7. 担当者チェックポイント

- 関数が副作用 vs 戻り値、どちらでロジックを表現しているか観察する（どちらでも可だが、好みを意識させる）
- ファイルの書き込みタイミング（毎回書く vs まとめて書く）を意識しているか
- `now` を引数で受け取る設計になっているか（**ここが重要**。Sprint 3 への布石）

### 6-8. 詰まったときの脱出口

- Typer の使い方がわからない → AIに「Typerで `watch-ad --user-id ID` というサブコマンドを作る最小例を出してください」
- JSON読み書きの方法 → AIに「PydanticのモデルをJSONで保存・復元する標準的なやり方をPython 3.12で示してください」
- datetime のタイムゾーンが意味不明 → AIに「教えてください。Pythonのaware datetimeとnaive datetime。教えてください。」

---

## 7. Sprint 2: Performance と Ticket

**Day 9-10（2日）**

### 7-1. 目的

集約と不変条件をフル活用する中核Sprint。
「同一公演1人1枚」「ポイント不足」「キャパシティ超え」の3つの不変条件を型と関数で表現する。

### 7-2. 学習目標

- 集約境界（誰が誰を所有するか）を考える
- 複数の不変条件を組み合わせて実装できる
- ValueError を意味のあるメッセージで投げられる
- パラメタライズドテストで網羅性を上げる

### 7-3. 渡す資料

- Sprint 1 の成果物
- `data/performances.json`（公演マスター、4-4のシード）

### 7-4. 作業内容

1. `Performance` モデルを完成させる
   - `performance_id: str`、`name: str`、`show_datetime: datetime`、`capacity: int = 5`、`sold_seats: int = 0`
   - `sold_seats > capacity` を `model_validator` で禁止
2. `Ticket` モデルを完成させる
   - `user_id: str`、`performance_id: str`、`purchased_at: datetime`
3. `User` を拡張: `purchased_performances: set[str]` を追加（集約として）
4. `list-performances` コマンド実装
5. `buy` コマンド実装
   - 不変条件チェック: ポイント不足、重複購入、満席
   - **解禁日時チェックはSprint 3で実装**（このSprintでは現在時刻に関係なく買える）
6. `my-tickets` コマンド実装
7. tests/ にパラメタライズドテストを含む15個以上のテスト

### 7-5. 完了条件（Claude Codeへ: 以下を実装）

```python
# tests/test_sprint2.py（骨子）

import pytest
from underidol.models import User, Performance
from underidol.commands.buy import buy_ticket

def test_buy_success(tmp_path):
    """通常購入"""
    # setup: ユーザーが200pt持っている、公演はまだ売れていない
    # exercise: buy_ticket を呼ぶ
    # verify: ユーザーのポイントが0、公演の sold_seats が 1
    ...

@pytest.mark.parametrize("user_points,expected_error", [
    (0, "ポイント不足"),
    (199, "ポイント不足"),
    (200, None),  # ぎりぎり買える
])
def test_buy_point_boundary(tmp_path, user_points, expected_error):
    """ポイント境界値"""
    ...

def test_buy_duplicate_raises(tmp_path):
    """同一公演2回目はエラー"""
    ...

def test_buy_when_sold_out_raises(tmp_path):
    """満席のときはエラー"""
    ...

def test_performance_oversold_validation():
    """sold_seats > capacity で ValidationError"""
    from pydantic import ValidationError
    with pytest.raises(ValidationError):
        Performance(
            performance_id="P1",
            name="test",
            show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST),
            capacity=5,
            sold_seats=6
        )

# 10個以上追加
```

### 7-6. 担当者チェックポイント

- 「同一公演1人1枚」をどう実装したか（User側？Ticket側？両方？）
- ポイント不足を if で書いたか、型に押し込めようとしたか
- エラーメッセージが日本語で意味あるものになっているか

### 7-7. 詰まったときの脱出口

- 「集約境界がわからない」 → AIに「教えてください。DDDの集約境界。地下アイドルチケットの例で。教えてください。」
- 「ValidationError と ValueError どっち使う？」 → AIに「Pydanticの世界で型違反は ValidationError、ビジネスルール違反は ValueError、という慣習はあっていますか？例で確認したい」
- パラメタライズドテストの書き方 → AIに「pytest.mark.parametrize の最小例を3パターン示して」

---

## 8. Sprint 3: 時刻ロジック

**Day 11-12（2日）**

### 8-1. 目的

時刻依存ロジックの設計とテストを身につける。
**ここがDDD的に一番難しいSprint**。Claude Code は特に丁寧にマテリアルを作ること。

### 8-2. 学習目標

- 「現在時刻」を引数として受け取る設計の意味を理解する
- タイムゾーン（JST）を明示する習慣をつける
- 解禁日時を関数で計算できる
- 日付境界（23:59 と 00:01）のテストを書ける

### 8-3. 渡す資料

- Sprint 2 の成果物
- `templates/time-helpers.py`（時刻ヘルパー関数の空テンプレ）

### 8-4. 作業内容

1. `release_datetime_for(performance) -> datetime` 関数を実装
   - 公演日の前々週金曜0時（JST）を返す
   - 例: 6/7(土) → 5/22(金) ではなく **5/23(金)** （2週間前の金曜）※研修担当はこの解釈を新人に確認させる
2. `buy` コマンドに解禁チェックを追加
3. `watch-ad` コマンドに1日3回制限を追加
   - 「同日」の判定はJSTでの date 比較
4. tests/ に時刻関連のテストを15個以上追加

### 8-5. 完了条件（Claude Codeへ: 以下を実装）

```python
# tests/test_sprint3.py
from datetime import datetime, timezone, timedelta
JST = timezone(timedelta(hours=9))

def test_release_datetime_for_saturday_show():
    """6/7(土) 公演 → 5/23(金) 00:00 JST 解禁"""
    perf = make_performance(show_datetime=datetime(2026, 6, 7, 18, 0, tzinfo=JST))
    assert release_datetime_for(perf) == datetime(2026, 5, 23, 0, 0, tzinfo=JST)

def test_release_datetime_for_sunday_show():
    """6/8(日) 公演 → 5/23(金) 00:00 JST 解禁(金曜起算なので土日同週)"""
    perf = make_performance(show_datetime=datetime(2026, 6, 8, 18, 0, tzinfo=JST))
    assert release_datetime_for(perf) == datetime(2026, 5, 23, 0, 0, tzinfo=JST)

def test_buy_before_release_raises(tmp_path):
    """解禁の1秒前は買えない"""
    now = datetime(2026, 5, 22, 23, 59, 59, tzinfo=JST)
    with pytest.raises(ValueError, match="解禁前"):
        buy_ticket(storage, user_id="U1", performance_id="PERF-001", now=now)

def test_buy_at_release_succeeds(tmp_path):
    """解禁の瞬間は買える"""
    now = datetime(2026, 5, 23, 0, 0, 0, tzinfo=JST)
    buy_ticket(storage, user_id="U1", performance_id="PERF-001", now=now)
    # 成功

def test_watch_ad_3_times_in_one_day(tmp_path):
    """同一日に3回は成功"""
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for hour_offset in [0, 1, 2]:
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=hour_offset))
    assert storage.load_users()["U1"].points == 150

def test_watch_ad_4th_time_in_one_day_raises(tmp_path):
    """同一日に4回目はエラー"""
    base = datetime(2026, 5, 20, 10, 0, tzinfo=JST)
    for hour_offset in [0, 1, 2]:
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=hour_offset))
    with pytest.raises(ValueError, match="1日3回"):
        watch_ad(storage, user_id="U1", now=base + timedelta(hours=3))

def test_watch_ad_across_midnight_resets(tmp_path):
    """23:59 と 00:01 をまたぐと日次リセット"""
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, tzinfo=JST))
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, 30, tzinfo=JST))
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 20, 23, 59, 50, tzinfo=JST))
    # 翌日 0:00 過ぎ → 4回目だが日が変わったので OK
    watch_ad(storage, user_id="U1", now=datetime(2026, 5, 21, 0, 0, 30, tzinfo=JST))
    assert storage.load_users()["U1"].points == 200

# 8個以上追加（タイムゾーン無指定で渡されたらエラー、など）
```

### 8-6. 担当者チェックポイント

- `now` を関数引数で受け取っているか、`datetime.now()` を関数内で呼んでいないか
- JSTを明示しているか（`timezone(timedelta(hours=9))` か `ZoneInfo("Asia/Tokyo")`）
- aware datetime と naive datetime の混在がないか

### 8-7. 詰まったときの脱出口

- 「前々週の金曜って？」 → 担当者に確認するか、AIに「2026-06-07の前々週金曜（金曜起算）の日付を計算するPythonコードを示して」
- 「タイムゾーンが意味不明」 → AIに「教えてください。Python datetime のタイムゾーン、aware と naive の違いと、なぜそれが大事か。教えてください。」
- 「テストが時々落ちる」 → ほぼ確実に `now` を引数で受け取っていない。Sprint 1 の設計に戻る

---

## 9. Sprint 4: AI連携・仕様変更耐性

**Day 13（1日）**

### 9-1. 目的

「仕様変更をAIに実装させ、テストで検証する」を体験する。
このSprintが研修全体の集大成。**仕様のコード化がAI連携を可能にする**を体感させる。

### 9-2. 学習目標

- AIに仕様変更を依頼する伝え方を体得する
- AIの出力をテストで検証する
- テストが落ちる→AIに再依頼する、のサイクルを回す
- トークン制約下で効率的に依頼する

### 9-3. 渡す資料

- Sprint 3 までの成果物
- 仕様変更チケット3枚（Claude Codeが具体化）

### 9-4. 作業内容

以下の仕様変更を **AIに依頼して実装させる**。新人は依頼文を書き、AIの出力をレビューし、テストを実行して、必要なら再依頼する。

**チケット1: 広告ポイントの変更**
- 1回50pt → 1回30pt に変更
- 関連するテストも更新する

**チケット2: VIPユーザーの導入**
- `User` に `is_vip: bool = False` を追加
- VIPユーザーは1日5回まで広告視聴できる（通常は3回）
- VIPユーザーはチケット価格が150pt（通常は200pt）

**チケット3: キャンセル機能**
- `underidol cancel --user-id <ID> --performance-id <PID>` コマンドを追加
- 公演日の3日前までキャンセル可能
- キャンセル時、ポイントは50%返金（100pt）

### 9-5. AI依頼のテンプレート例

```
あなたはPythonの熟練エンジニアです。

以下のリポジトリで動いている地下アイドルチケットCLIに仕様変更を入れたいです。

【現在の仕様】
（このセクションに該当する仕様を貼る）

【変更後の仕様】
（このセクションに変更内容を貼る）

【制約】
- 既存のテストを壊さないこと（壊す場合は明示してください）
- 新規テストを最低3つ追加すること
- Pydantic v2 の慣用に従うこと
- 変更ファイルを最小限にすること

実装してください。変更箇所を diff 形式で提示してください。
```

### 9-6. 完了条件

3チケット全てで以下が満たされていること:
- AIの出力をベースに新人が動かしたコードがテスト全通過
- 仕様変更ごとのテストが最低3個ずつ追加されている
- 新人が「AIに依頼するときに気をつけたこと」をメモに残している（最低3項目）

### 9-7. 担当者チェックポイント

- AIの出力をそのまま使ったか、新人がレビューして修正したか
- 「ここはおかしい」とAIに指摘を返したことがあるか（あれば加点）
- トークン使用量の感覚を持っているか（「だらだら聞かない」を実践しているか）

### 9-8. 詰まったときの脱出口

- AIの出力がテストを通さない → エラーメッセージごとAIに返す
- AIが大きすぎる変更を提案してくる → 「変更箇所を3ファイル以内に収めて」と再依頼
- どうにもならない → 担当者を呼ぶ。それでもダメならちゅん経由でテックリードに

---

## 10. Day 14-15: 振り返りと発表

### 10-1. Day 14: retrospective.md 執筆

**作業内容**:
- `retrospective.md` テンプレートを埋める（下記）
- コードの最終整理、テスト全通過確認
- 同期間で簡単にコードレビュー（30分×2人）

### 10-2. retrospective.md テンプレート

```markdown
# 研修ふりかえり

## 1. 学んだこと（最重要を3つ）
- 
- 
- 

## 2. つまずいたこと
- 何で詰まったか:
- どう解決したか:
- 次に同じ詰まりに遭ったらどうするか:

## 3. AI（Copilot）との付き合い方の発見
- 効いた依頼の仕方:
- 効かなかった依頼の仕方:
- トークンを節約する自分なりの工夫:

## 4. 「仕様のコード化」について体得したこと
- 

## 5. 次に試したいこと
- 

## 6. 担当者・テックリードへの感謝、不満、要望
- 何でも書いてOK（評価には影響しない）
```

### 10-3. Day 15: 発表

**形式**:
- 1人あたり5-10分
- スライドは作らなくてよい（retrospective.mdを画面共有で読むだけでOK）
- 発展課題に取り組んだ人は、その紹介を1分追加

**評価しないこと**:
- 上手な発表かどうか
- 完成度の高さ

**評価すること**:
- 自分の言葉で語っているか
- 失敗を隠していないか
- 学びの解像度

---

## 11. 各Sprintで共通するRubric

> Claude Codeへ: 各Sprintにこれを「コピー＋当該Sprint用にカスタマイズ」して付けてください。

### 11-1. 機械評価（合否判定）

- [ ] 当該Sprintのtestsが全通過する
- [ ] ruff チェックでエラーがない（warningはOK）
- [ ] mypy --strict で重大エラーがない（参考表示でOK）

これが満たされれば**Sprint完了**。担当者の主観は入れない。

### 11-2. 担当者観察項目（評価ではなく記録）

担当者は新人ごとに以下を1〜5でメモ。**評価に使わない**。次のSprintのサポート量を決めるのに使う。

- 設計判断を自分で説明できる度合い
- AIへの依頼が具体的か（曖昧プロンプトを投げていないか）
- エラーメッセージを読んでから動いているか
- 同期との対話量

### 11-3. 新人自己評価項目

各Sprint末に新人が自己採点（10点満点）：
- 今回のSprintの理解度
- AIをどれだけ使いこなせた感覚があるか
- 次のSprintに進む準備ができている自信

これも評価ではなく、本人のメタ認知訓練。

---

## 12. AIへの質問テンプレ集

> 基本姿勢（セクション2）で示した2つのフレーズが最重要。以下は補助的なテンプレ。

### 12-1. 概念を理解したいとき

```
教えてください。○○。教えてください。
```

理解できなかったら、

```
今の説明を、プログラミング初心者向けに、別の例で言い換えてください。
```

### 12-2. コード例が欲しいとき

```
Python 3.12 + Pydantic v2 で、○○を実装する最小例を示してください。
不要な抽象化はしないでください。
```

### 12-3. 判断に迷ったとき（最後の手段）

```
私に迎合することなく、テックリードとして高強度で思考を行い、
世間のベストプラクティスも加味した上で、
選択肢に10点満点採点を付与すべく再度検討してください。
```

### 12-4. AIの出力を疑うとき

```
今の回答について、反論があるとしたらどんな反論ですか？
弱点を3つ挙げてください。
```

### 12-5. 仕様変更を依頼するとき

Sprint 4 のテンプレ（セクション9-5）を使う。

---

## 13. 発展課題リスト（できる子向け）

Sprintを早く終えた人が選ぶ。完了は自己申告でOK。

### 易

1. dataclass + 手書きvalidator版を書いて、Pydantic版と差分をまとめる
2. CLIのヘルプメッセージを充実させる
3. ログ出力を入れる（logging モジュール）

### 中

4. テストカバレッジを95%以上にする（coverage.py）
5. GitHub Actions で CI を組む（push のたびにテスト実行）
6. JSONではなく SQLite に永続化を変える
7. パフォーマンスの本番運用を見越したエラー処理の充実

### 難

8. TypeScript または Rust で同じCLIを書く
9. 公演の追加・削除コマンドを管理者用に作る（権限分離なし、データ追加だけ）
10. ハーネスエンジニアリングのドキュメント（社内: docs/ハーネス系のmd）を読み、自分の言葉で要約する
11. Pydanticの discriminated union を使って Ticket の種別（一般、VIP、招待）を表現する

---

## 14. 担当者向け運用ガイド

### 14-1. 担当者の役割

担当者は **教える人ではなく、伴走する人** です。
- 教えるのはAI（Copilot CLI）
- 困ったら同期に聞く文化を作る
- 担当者は「全体の進捗管理」「機械評価の確認」「機械評価で見えない懸念点の記録」

### 14-2. 1日の進行（標準）

```
9:30  朝会（10分）: 各自が「今日やること」を1行で言う
午前   各自作業、担当者は質問対応
12:00  昼休み
13:00  各自作業
15:00  ペアトーク（30分）: 隣の同期と「今やってること」を交換
17:00  夕会（15分）: 「今日できたこと、詰まったこと」を1行で言う
17:30  各自で memo.md に追記、push
```

### 14-3. 担当者が判断に迷ったとき

判断に迷ったら、**新人にAIに聞かせる**のが正解。担当者がその場で答えなくてよい。

例: 新人「タイムゾーンって aware と naive どっち使えばいいですか？」
担当者: 「自分の手で、AIに『教えてください。aware datetime と naive datetime。教えてください。』と聞いて、戻ってきたら教えて」

### 14-4. テックリード（ちゅん）への引き上げ条件

以下のときだけテックリードに上げる:
- 環境構築で1日詰まっている新人がいる（プロキシ等の社内事情）
- 仕様書の解釈で複数の新人が同じ質問をする（仕様書の不備）
- メンタル・体調面の懸念
- カリキュラム自体への根本的な疑義

それ以外は担当者が捌く。

---

## 15. Claude Codeへの最終チェックリスト

このマスタードキュメントを元に、Claude Code は以下を生成してください:

- [ ] `docs/training/README.md` — 全体ガイド（このドキュメントのダイジェスト版）
- [ ] `docs/training/basic-attitude.md` — セクション2をそのまま
- [ ] `docs/training/week1/day-{1..5}.md` — Week 1 の各日詳細
- [ ] `docs/training/spec/underground-idol-cli.md` — セクション4を独立化
- [ ] `docs/training/sprints/sprint-{0..4}.md` — 各Sprintの完全ガイド
- [ ] `docs/training/tests/test_sprint{0..4}.py` — 各Sprintの完了条件pytest（**実行可能なもの**）
- [ ] `docs/training/templates/` — 新人に渡すテンプレファイル
  - `data-models-skeleton.py`
  - `cli-skeleton.py`
  - `storage-skeleton.py`
  - `time-helpers.py`
  - `invariants.md`
  - `retrospective.md`
- [ ] `docs/training/rubrics/sprint-{0..4}.md` — 各Sprintの担当者向けRubric
- [ ] `docs/training/ai-templates.md` — AIへの質問テンプレ集
- [ ] `docs/training/advanced/` — 発展課題ファイル群

**生成時の原則**:
1. サンプルコードは実際に動かして検証する
2. Pydantic v2 を使う（v1ではない）
3. Python 3.12 以上を前提
4. 新人がコピペで動かせる粒度で書く
5. 「あとで埋める」セクションを作らない。書ききれないなら省略する
6. **このマスターから外れる判断は、ちゅんに確認する**（推測で広げない）

---

## 16. 期間が伸びた場合の対処

3週間想定だが、実質4-5週間かかる可能性をちゅんが認識している。
伸びた場合の優先順位:

| 状況 | 対処 |
|---|---|
| Week 1 で詰まる | Day 5（Pydantic入門）を2日に延ばす。Week 2 を1日ずらす |
| Sprint 0-2 で詰まる | Sprint 3 を簡略化（タイムゾーンの境界テストを減らす） |
| Sprint 3 で詰まる | Sprint 4 をスキップ可。retrospective だけ書く |
| Sprint 4 まで余裕 | 発展課題を全員にやらせる |

「全Sprint完了」より「**自分で詰まりを乗り越えた経験**」のほうが学びとして大きい。
Sprintを駆け抜けることを目的化しない。

---

## おわりに

このカリキュラムは、ちゅんが kaguya でやっているハーネスエンジニアリングを **新人研修サイズに圧縮した縮小モデル** です。
新人は研修を通じて、配属後に出会うであろう実運用の構造を、安全な範囲で体験することになります。

担当者が無能でも、テックリードが直接介入できなくても、**機械評価とドキュメントだけで研修が回る** ことを目指しています。

研修終了時、新人がこう言えれば成功です:

> 「仕様をコードで表現すれば、AIが正しく動く。
>  仕様が曖昧だと、AIも自分も間違える。
>  AIは魔法じゃない、仕様の写像装置だ。」

以上。
