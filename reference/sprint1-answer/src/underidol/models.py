"""ドメインモデル（Sprint 1 版）。

User と AdView だけ。Performance/Ticket は Sprint 2 で追加する。
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, NonNegativeInt, model_validator

from underidol.time_helpers import ensure_aware

# Sprint 1 時点では 50pt（INVARIANT-6）。Sprint 4 で 30pt に下げる。
POINTS_PER_AD_VIEW = 50


class User(BaseModel):
    """ユーザー集約のルート。"""

    user_id: str = Field(..., min_length=1)
    points: NonNegativeInt = 0  # INVARIANT-1


class AdView(BaseModel):
    """広告視聴ログ。"""

    user_id: str = Field(..., min_length=1)
    viewed_at: datetime

    @model_validator(mode="after")
    def _check_aware(self) -> AdView:
        ensure_aware(self.viewed_at, "viewed_at")
        return self
