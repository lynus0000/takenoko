# invariants.md（Sprint 0 reference）

> Sprint 0 の正解教材。担当者は Sprint 0 終了後に開放する。

---

## 仕様書からそのまま転記する不変条件（9 個）

- [x] [INVARIANT-1] ポイント残高は常に 0 以上の整数である
- [x] [INVARIANT-2] 同一ユーザーが同一公演のチケットを 2 枚以上持つことはない
- [x] [INVARIANT-3] 各公演の販売済み席数は capacity（= 5）を超えない
- [x] [INVARIANT-4] 広告視聴は 1 ユーザーにつき 1 日 3 回まで（JST 基準）
- [x] [INVARIANT-5] チケット販売は公演日の前々週金曜 0 時（JST）以降のみ可能
- [x] [INVARIANT-6] 広告視聴で得られるポイントは 1 回 50 ポイント
- [x] [INVARIANT-7] チケット価格は 1 枚 200 ポイント
- [x] [INVARIANT-8] ユーザー ID は一意である
- [x] [INVARIANT-9] 公演 ID は一意である

---

## 暗黙の不変条件（reference 提示版）

- [x] [IMPLICIT-1] ユーザー ID は空文字を許さない（min_length >= 1）
- [x] [IMPLICIT-2] 公演 ID は空文字を許さない（min_length >= 1）
- [x] [IMPLICIT-3] datetime はすべて aware（タイムゾーン付き）でなければならない。
       naive datetime を受け入れない
- [x] [IMPLICIT-4] capacity は 1 以上の整数（0 席や負数は不可）
- [x] [IMPLICIT-5] sold_seats は 0 以上の整数で、capacity 以下
       （INVARIANT-3 を強化したもの: 「以下」だけでなく「0 以上」も明示）
- [x] [IMPLICIT-6] JSON ファイルが破損していたら起動時にエラーで止める
       （部分壊れを許して上書き保存すると破損が広がる）
- [x] [IMPLICIT-7] `--now` で過去・未来の時刻を指定できるが、その時刻は aware datetime のみ
- [x] [IMPLICIT-8] 集約をまたぐ更新（buy: User.points 減 + Performance.sold_seats 増 +
       Ticket 追加）は in-memory で全部更新→全部成功したら順次保存。途中失敗時の
       中途半端な保存を避ける
- [x] [IMPLICIT-9] ad-views.json は append-only と扱う（過去ログを書き換えない）

---

## 「これは不変条件ではないが気になった」メモ（reference 版）

- エラーメッセージは全部日本語（BEHAVIOR-3）
- ログ出力は研修中は不要、必要なら print でよい
- CLI のヘルプは Typer のデフォルトで十分
- 同時実行（並行アクセス）の保証は研修範囲外（DB 化で初めて議論する）

---

## 担当者向けメモ

新人が以下に気づけていれば加点（評価ではなく観察項目）:

| 気づけたか | 観察ポイント |
|---|---|
| ☐ | ユーザー ID の形式について何か書いた |
| ☐ | datetime のタイムゾーン必須性に触れた |
| ☐ | JSON 破損時の挙動に触れた |
| ☐ | `sold_seats >= 0` も書いた（capacity の上限だけでなく下限） |
| ☐ | 集約をまたぐ更新の順序について触れた |

ただし**ここで不合格にしない**。気づいてないことは Sprint 1〜2 で実装中に気づく。
担当者は「気づき」をメモして、Sprint 1 終了時に本人に振り返らせる材料にする。
