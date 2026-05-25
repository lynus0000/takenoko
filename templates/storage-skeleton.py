"""
templates/storage-skeleton.py

Sprint 1 以降で使う JSON 永続化の「空の骨格」。
新人は users/<自分>/src/underidol/storage.py にコピーして埋める。

【ゴール】
  - data/users.json、data/tickets.json、data/ad-views.json、data/performances.json を
    読み書きするクラス JsonStorage を完成させる。

【教育的コメント】
  - 「中途半端な書き込みで JSON を壊さない」ために os.replace を使う
  - Pydantic の model_dump(mode="json") は datetime を ISO8601 文字列にしてくれる
  - JSON Schema は model_json_schema() で自動生成できる（手書きしない）
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any


class JsonStorage:
    """JSON ファイル単位の単純ストレージ。スレッドセーフではない。"""

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = data_dir
        self.data_dir.mkdir(parents=True, exist_ok=True)

    # ---- 基本 IO ----
    def _path(self, name: str) -> Path:
        return self.data_dir / f"{name}.json"

    def _load_raw(self, name: str, default: Any) -> Any:
        p = self._path(name)
        if not p.exists():
            return default
        with p.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _dump_raw(self, name: str, data: Any) -> None:
        """tempfile に書いて os.replace でアトミックに置換する。"""
        p = self._path(name)
        # NamedTemporaryFile はクロスデバイス replace で失敗するので
        # 同一ディレクトリ内で mktemp する
        fd, tmp_path = tempfile.mkstemp(prefix=f".{name}-", suffix=".json", dir=self.data_dir)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            os.replace(tmp_path, p)
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    # ---- ドメイン別 API ----
    # TODO: Sprint 1 で User, AdView の load/save を実装
    # TODO: Sprint 2 で Performance, Ticket の load/save を実装
    #
    # 例（実装イメージ）:
    #
    # def load_users(self) -> dict[str, User]:
    #     raw = self._load_raw("users", {})
    #     return {k: User.model_validate(v) for k, v in raw.items()}
    #
    # def save_users(self, users: dict[str, User]) -> None:
    #     self._dump_raw(
    #         "users",
    #         {k: u.model_dump(mode="json") for k, u in users.items()},
    #     )
