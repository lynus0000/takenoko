# Day 3: Git と GitHub

> Bash の次は Git。**変更を保存しないコードは存在しないコード**です。
> 1 日 1 回は必ずコミット & push する習慣を、今日から始めます。

---

## 達成すべきこと

- [ ] `git init`, `add`, `commit`, `status`, `log` を使える
- [ ] `branch`, `switch`（または `checkout`）, `merge` を使える
- [ ] GitHub のアカウント（または社内 GitHub Enterprise）を持っている
- [ ] リポジトリを作り、`push` できる
- [ ] PR を作る練習を最低 1 回する

---

## なぜ Git なのか

- ファイルの「保存版」を残せる（壊しても戻せる）
- 複数人が同じファイルを触っても衝突を解決できる
- AI に「以前のコードに戻したい」と言える根拠を持てる（diff）
- レビュー・CI・履歴の起点になる

研修中もこのリポジトリ（`takenoko`）にコミットしていきます。

---

## 作業手順

### 1. Git の自分の名前とメールを設定

社内の方針に従って:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@example.com"
```

社内 GHE か github.com か、どちらを使うかは担当者に確認。

### 2. 練習用リポジトリを作る

```bash
mkdir -p ~/workspace/training-day3
cd ~/workspace/training-day3
git init
echo "# training-day3" > README.md
git add README.md
git commit -m "initial commit"
```

GitHub（または GHE）で `training-day3` という空リポジトリを作って:

```bash
git remote add origin <その URL>
git push -u origin main
```

### 3. ブランチを切って PR

```bash
git switch -c feature/add-greeting
echo "Hello" >> README.md
git add README.md
git commit -m "add greeting"
git push -u origin feature/add-greeting
```

GitHub の Web UI で **Pull Request** を作って、自分でマージしてください。

---

## 完了条件

- リモートに `training-day3` リポジトリがあり、コミットが 3 つ以上ある
- ブランチを切って PR を作り、マージできた

担当者に PR の URL を見せて完了。

---

## つまずきポイント

| 症状 | 対処 |
|---|---|
| 認証エラー | Personal Access Token（PAT）か SSH 鍵。社内方針を担当者に確認 |
| `main` と `master` どっち？ | 新規作成は **main**。歴史的経緯で master のレポジトリもある |
| `git push` が拒否される | 上流ブランチが違うことが多い。`git push -u origin <branch>` |
| 間違って commit してしまった | `git commit --amend` で書き直し可能（push 前なら） |
| `git status` がたくさん赤い | 焦らず `git diff` で 1 ファイルずつ確認 |

---

## AI への聞き方の例

```
教えてください。git switch と git checkout の違い。教えてください。
教えてください。git の rebase と merge の違い。教えてください。
```

エラーが出たら:

```
以下のエラーが出ました。原因として考えられるパターンを 3 つ、対処法とともに教えてください。
（エラー全文）
```

---

## takenoko リポジトリでのコミット運用

本研修期間中:

- 自分の `users/<自分>/` 配下しか触らない
- 他人の `users/` 配下は **絶対に触らない**
- コミットメッセージ: `Day N: 〇〇` `Sprint 1: User モデル実装` の形でわかりやすく

例:

```bash
cd ~/workspace/takenoko
git switch -c <自分の名前>/day3
# 作業
git add users/<自分>/
git commit -m "Day 3: Git 練習完了"
git push -u origin <自分の名前>/day3
```

PR は **作るのが大事**で、マージは最終週まで保留でも OK。

---

## 今日終わったら

- `memo.md` 更新
- 明日: [day-4-python-basics.md](day-4-python-basics.md)
