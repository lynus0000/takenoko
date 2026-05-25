"""
Sprint 0 reference: Pydantic skeleton 完成版。

【目的】
  仕様書（spec/underground-idol-cli.md）から不変条件を「型」として表現する練習。
  実装ロジックは Sprint 1 以降。ここでは「型での意思表示」までを到達点とする。

【教育的コメント】
  - フィールドに付ける Field 制約 (min_length, ge, etc) は「将来テストを書く前」に
    Pydantic が静的に弾いてくれるラインを高く設定する道具
  - 型で表現できる不変条件は、コードで（model_validator で）チェックするより堅い
  - ただし「ビジネスルール違反」と「型違反」は分けて考える:
      型違反: ValidationError（Pydantic）
      ビジネスルール違反: ValueError（自分で raise）
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, NonNegativeInt, model_validator


class User(BaseModel):
    """ユーザー集約のルート。"""

    user_id: str = Field(..., min_length=1, description="ユーザー ID（一意）")
    points: NonNegativeInt = 0  # INVARIANT-1
    purchased_performances: set[str] = Field(default_factory=set)  # INVARIANT-2

    model_config = {"frozen": False}  # 可変。コマンド実行で書き換えるため


class Performance(BaseModel):
    """公演。"""

    performance_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    show_datetime: datetime  # Sprint 3 で tz 必須を model_validator で固める
    capacity: int = Field(default=5, ge=1)
    sold_seats: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _check_sold_seats(self) -> "Performance":
        # INVARIANT-3 + IMPLICIT-5
        if self.sold_seats > self.capacity:
            raise ValueError(
                f"sold_seats ({self.sold_seats}) が capacity ({self.capacity}) を超えています"
            )
        return self

    @model_validator(mode="after")
    def _check_aware_show_datetime(self) -> "Performance":
        # IMPLICIT-3: naive datetime を拒否
        if self.show_datetime.tzinfo is None:
            raise ValueError("show_datetime はタイムゾーン付き datetime である必要があります")
        return self


class Ticket(BaseModel):
    """販売済みチケット 1 枚分。"""

    user_id: str = Field(..., min_length=1)
    performance_id: str = Field(..., min_length=1)
    purchased_at: datetime

    @model_validator(mode="after")
    def _check_aware_purchased_at(self) -> "Ticket":
        if self.purchased_at.tzinfo is None:
            raise ValueError("purchased_at はタイムゾーン付き datetime である必要があります")
        return self


class AdView(BaseModel):
    """広告視聴ログ 1 件。"""

    user_id: str = Field(..., min_length=1)
    viewed_at: datetime

    @model_validator(mode="after")
    def _check_aware_viewed_at(self) -> "AdView":
        if self.viewed_at.tzinfo is None:
            raise ValueError("viewed_at はタイムゾーン付き datetime である必要があります")
        return self
