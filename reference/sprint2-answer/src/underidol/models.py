"""ドメインモデル（Sprint 2 版）。

Sprint 1 の User/AdView に加え、Performance/Ticket と
User.purchased_performances を追加。INVARIANT-2/3/7/9 を表現する。
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, NonNegativeInt, model_validator

from underidol.time_helpers import ensure_aware

POINTS_PER_AD_VIEW = 50
TICKET_PRICE = 200


class User(BaseModel):
    user_id: str = Field(..., min_length=1)
    points: NonNegativeInt = 0
    purchased_performances: set[str] = Field(default_factory=set)


class Performance(BaseModel):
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
    user_id: str = Field(..., min_length=1)
    performance_id: str = Field(..., min_length=1)
    purchased_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> Ticket:
        ensure_aware(self.purchased_at, "purchased_at")
        return self


class AdView(BaseModel):
    user_id: str = Field(..., min_length=1)
    viewed_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> AdView:
        ensure_aware(self.viewed_at, "viewed_at")
        return self
