"""
templates/data-models-skeleton.py

Sprint 0 用: Pydantic モデルの「空の骨格」テンプレ。
新人はこれを users/<自分>/data_models_skeleton.py にコピーして編集する。

【ゴール】
  4 つのクラス（User, Performance, Ticket, AdView）の骨格を書く。
  動かなくてよい。Field の制約だけを真面目に書く。

【Sprint 0 の完了条件】
  tests/test_sprint0.py が通ること。
  ヒント: model_fields の数や User の必須フィールドがチェックされる。

【教育的コメント】
  - Pydantic は「型による不変条件表現」のためのツール
  - dataclass + 手書き validator でも同じことはできるが、規模が大きくなると壊れやすい
  - v1 構文（@validator など）は本研修では使わない。v2 の model_validator を使う
"""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, NonNegativeInt


class User(BaseModel):
    """
    ユーザー。

    【埋めるべきフィールド】
      - user_id: str。空文字禁止。例: "U1"
      - points: NonNegativeInt = 0  ← INVARIANT-1 を型で表現
      - 他、好きなものを 1 つ以上追加（例: purchased_performances）

    【ヒント】
      - Field(min_length=1) で空文字を弾ける
      - set[str] フィールドはデフォルトを default_factory=set にする
    """

    user_id: str = Field(..., min_length=1, description="ユーザー ID（一意）")
    points: NonNegativeInt = 0
    # TODO（Sprint 0 では空でよい。Sprint 2 で purchased_performances を足す）


class Performance(BaseModel):
    """
    公演。

    【埋めるべきフィールド】
      - performance_id: str。空文字禁止
      - name: str。空文字禁止
      - show_datetime: datetime  ← tz 必須（Sprint 3 で詰める）
      - capacity: int = 5
      - sold_seats: int = 0  ← INVARIANT-3 を model_validator で押し込める（Sprint 2）
    """

    performance_id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    show_datetime: datetime
    capacity: int = Field(default=5, ge=1)
    sold_seats: int = Field(default=0, ge=0)


class Ticket(BaseModel):
    """
    チケット。

    【埋めるべきフィールド】
      - user_id: str
      - performance_id: str
      - purchased_at: datetime  ← tz 必須
    """

    user_id: str = Field(..., min_length=1)
    performance_id: str = Field(..., min_length=1)
    purchased_at: datetime


class AdView(BaseModel):
    """
    広告視聴ログ。

    【埋めるべきフィールド】
      - user_id: str
      - viewed_at: datetime  ← tz 必須

    【Sprint 3 への布石】
      日次判定するときに viewed_at を JST date に直して比較する。
      naive datetime を入れないように、Sprint 1 の段階から tz 必須で書く。
    """

    user_id: str = Field(..., min_length=1)
    viewed_at: datetime
