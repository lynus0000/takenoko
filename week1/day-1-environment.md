# Day 1: 環境構築

> このページは新人が研修初日に手を動かす作業手順書です。
> 全部終わったら、最下部の「完了条件」が満たされていることを確認してください。

---

## 達成すべきこと

- [ ] Git for Windows（Git Bash 付き）がインストールされている
- [ ] `uv` がインストールされ、`uv --version` が動く
- [ ] `uv` で Python 3.12 が引ける（`uv python install 3.12` 完了）
- [ ] VS Code がインストールされ、Python 拡張が入っている
- [ ] `users/<自分の名前>/` ディレクトリを作って、その中に空の uv プロジェクトを 1 つ立てた
- [ ] そのプロジェクトで `uv add pydantic` `uv add pytest` が成功する
- [ ] Hello World を書いて `uv run python hello.py` で動かせた

---

## 作業手順

### 1. Git Bash を確認

すでに入っていれば OK:

```bash
git --version
```

入っていなければ https://git-scm.com/download/win から DL。
**何でも `next` で進めて OK**（既存設定を上書きしない範囲で）。

### 2. uv をインストール

PowerShell ではなく **Git Bash** で:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
# シェルを再起動するか、案内に従って PATH を通す
uv --version
```

会社プロキシで失敗する場合は担当者に確認。
（プロキシ設定はちゅんに上げる事項。AI に聞いても会社固有の答えは出ない）

### 3. Python 3.12 を uv 経由で導入

```bash
uv python install 3.12
uv python list
```

`3.12.x` が表示されれば OK。

### 4. 自分の作業ディレクトリを作る

```bash
cd ~/workspace/takenoko        # クローンしたリポジトリの中
mkdir -p users/<自分の名前>/
cd users/<自分の名前>/
```

### 5. uv プロジェクトを立てる

`templates/pyproject.toml` をコピーします:

```bash
cp ../../templates/pyproject.toml ./pyproject.toml
mkdir -p src/underidol tests
touch src/underidol/__init__.py
```

`pyproject.toml` を一度開いて、`[project.scripts]` の行は今は **コメントアウト** しておいてください（Sprint 1 で外します）:

```toml
# [project.scripts]
# underidol = "underidol.cli:app"
```

依存をインストール:

```bash
uv sync --extra dev
```

これで pydantic, pytest, ruff, mypy が一気に入ります。**`pip install` は使いません**。

### 6. Hello World

`src/underidol/hello.py` を作って:

```python
def hello(name: str) -> str:
    return f"Hello, {name}"


if __name__ == "__main__":
    print(hello("takenoko"))
```

実行:

```bash
uv run python -m underidol.hello
```

`Hello, takenoko` と出れば OK。

### 7. VS Code

VS Code は社内配布版で OK。Python 拡張をインストール。
**Python インタプリタ選択** で、`uv` が作った `.venv/bin/python` を指定。

---

## 完了条件（このコマンドが全部通る）

```bash
$ git --version
git version x.x.x

$ uv --version
uv 0.x.x

$ cd ~/workspace/takenoko/users/<自分>/

$ uv run python --version
Python 3.12.x

$ uv run python -c "import pydantic; print(pydantic.VERSION)"
2.x.x

$ uv run python -c "import pytest; print(pytest.__version__)"
x.x.x

$ uv run python -m underidol.hello
Hello, takenoko
```

これが全部通れば Day 1 完了。

---

## つまずきポイントと脱出口

| 症状 | 対処 |
|---|---|
| `uv` コマンドが見つからない | シェルを再起動。それでも駄目なら `~/.local/bin` を PATH に追加 |
| 会社プロキシで `curl` が落ちる | 担当者に確認。`HTTPS_PROXY` の設定が必要かもしれない |
| `uv sync` が「権限がない」と言ってくる | 作業ディレクトリを **英字パス** に置き直す（日本語パス禁止） |
| VS Code が Python を認識しない | `Ctrl+Shift+P` → `Python: Select Interpreter` → `.venv/bin/python` |
| Windows native の python が混ざる | `which python` で確認。常に `uv run python` 経由で使う |

それでもダメなら担当者に報告 → ちゅんに上げる。

---

## なぜ pip / venv / poetry を使わないか

会社方針として **uv 一本化** です。実利的な理由:

- `pip + venv + requirements.txt` の組み合わせは管理ファイルが分散して壊れやすい
- `poetry` は遅い、`pyenv` は Windows でハマる
- `uv` は Rust 製で速く、Python バージョン管理 + 依存管理 + 仮想環境を 1 つでやる
- kaguya 本番系もすでに `uv` に統一済み

研修終了後 `pip` を触る機会はあります。今は **uv だけ覚える**ことが最短距離。

### より深い理由（必読）

「なぜ統一する必要があるのか」「なぜ **uv** という具体的なツールが選ばれたのか」を
ツール選定の妥当性 + 組織としての統一の意義の両面から説明したものが、
[`docs/basic-attitude.md` §4「なぜ『触らないだけ』なのか」](../docs/basic-attitude.md#なぜ触らないだけなのか)
にあります。Day 1 を終える前に必ず読んでください。

要点だけ先に書くと:
- ツール選定はえいやではない（現代的なベストプラクティスから選んでいる、学習投資が報われる）
- 統一の意義は「未来の他人と協調するため」（3 年後の自分、中途入社者、別チーム）

両方が満たされて初めて「テンプレに従う」が意味を持ちます。

---

## 今日終わったら

- `memo.md` を `templates/memo.md` からコピーして 1 行書く
- `git add . && git commit -m "Day 1 完了"` で記録
- 明日: [day-2-bash.md](day-2-bash.md)
