"""ドメインモデル。

Sprint 0 で骨格を書き、Sprint 1-4 を通じて拡張してきた最終形。
Sprint 4 で is_vip を追加した。
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, NonNegativeInt, model_validator

from underidol.time_helpers import ensure_aware

# ---- ビジネス定数 ----
# Sprint 4 で 50 → 30 に変更。
POINTS_PER_AD_VIEW = 30
# Sprint 4 で通常 200、VIP 150。
TICKET_PRICE_NORMAL = 200
TICKET_PRICE_VIP = 150
# Sprint 3 で導入。
DAILY_AD_LIMIT_NORMAL = 3
DAILY_AD_LIMIT_VIP = 5  # Sprint 4 で追加
# Sprint 4 キャンセル時返金率。
CANCEL_REFUND_RATIO = 0.5


class User(BaseModel):
    """ユーザー集約のルート。"""

    user_id: str = Field(..., min_length=1)
    points: NonNegativeInt = 0
    purchased_performances: set[str] = Field(default_factory=set)
    is_vip: bool = False  # Sprint 4 で追加

    def daily_ad_limit(self) -> int:
        """このユーザーの 1 日あたり広告視聴上限。"""
        return DAILY_AD_LIMIT_VIP if self.is_vip else DAILY_AD_LIMIT_NORMAL

    def ticket_price(self) -> int:
        """このユーザーが支払うチケット価格。"""
        return TICKET_PRICE_VIP if self.is_vip else TICKET_PRICE_NORMAL


class Performance(BaseModel):
    """公演。"""

    performance_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    show_datetime: datetime
    capacity: int = Field(default=5, ge=1)
    sold_seats: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _check_sold_seats(self) -> Performance:
        if self.sold_seats > self.capacity:
            raise ValueError(
                f"sold_seats ({self.sold_seats}) が capacity ({self.capacity}) を超えています"
            )
        return self

    @model_validator(mode="after")
    def _check_aware(self) -> Performance:
        ensure_aware(self.show_datetime, "show_datetime")
        return self


class Ticket(BaseModel):
    """販売済みチケット。"""

    user_id: str = Field(..., min_length=1)
    performance_id: str = Field(..., min_length=1)
    purchased_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> Ticket:
        ensure_aware(self.purchased_at, "purchased_at")
        return self


class AdView(BaseModel):
    """広告視聴ログ。"""

    user_id: str = Field(..., min_length=1)
    viewed_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> AdView:
        ensure_aware(self.viewed_at, "viewed_at")
        return self
