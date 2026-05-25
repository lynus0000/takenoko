# Hard 11: Pydantic の discriminated union で Ticket 種別を表現

## 目的

Pydantic の高度な機能を 1 つ深掘る。型による不変条件表現の応用。

## やること

1. `Ticket` を 3 種類に分ける:
   - `NormalTicket`（通常: 200pt 払って買った）
   - `VipTicket`（VIP: 150pt 払って買った）
   - `InvitationTicket`（招待枠: 0pt、上限 capacity 外で発行）
2. `Ticket = Annotated[Union[NormalTicket, VipTicket, InvitationTicket], Field(discriminator="kind")]`
3. JSON 保存・復元が型を保ったまま動くこと
4. `cancel` で「招待枠は返金なし」のルールを `match` 文で書く

## 完了条件

- 3 種類のチケットが Pydantic で区別される
- JSON 復元時に正しい型として読み込まれる
- `match` で kind による分岐ができる
- テストで境界（VIP がキャンセル / 招待がキャンセル）を網羅

## 学び

- discriminated union と `match` の組み合わせ
- 「if-else の連鎖」を型で消す技法
- Pydantic の `model_json_schema()` で生成される schema が分岐構造を持つこと
