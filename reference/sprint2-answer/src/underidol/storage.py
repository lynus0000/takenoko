"""JSON ストレージ（Sprint 2 版: Performance/Ticket 追加）。"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from underidol.models import AdView, Performance, Ticket, User


class JsonStorage:
    def __init__(self, data_dir: Path) -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def _path(self, name: str) -> Path:
        return self.data_dir / f"{name}.json"

    def _load_raw(self, name: str, default: Any) -> Any:
        p = self._path(name)
        if not p.exists():
            return default
        with p.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _dump_raw(self, name: str, data: Any) -> None:
        p = self._path(name)
        fd, tmp_path = tempfile.mkstemp(prefix=f".{name}-", suffix=".json", dir=self.data_dir)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            os.replace(tmp_path, p)
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    def load_users(self) -> dict[str, User]:
        raw = self._load_raw("users", {})
        return {k: User.model_validate(v) for k, v in raw.items()}

    def save_users(self, users: dict[str, User]) -> None:
        self._dump_raw("users", {k: u.model_dump(mode="json") for k, u in users.items()})

    def load_ad_views(self) -> list[AdView]:
        raw = self._load_raw("ad-views", [])
        return [AdView.model_validate(item) for item in raw]

    def save_ad_views(self, ad_views: list[AdView]) -> None:
        self._dump_raw("ad-views", [a.model_dump(mode="json") for a in ad_views])

    def load_performances(self) -> dict[str, Performance]:
        raw = self._load_raw("performances", {})
        return {k: Performance.model_validate(v) for k, v in raw.items()}

    def save_performances(self, performances: dict[str, Performance]) -> None:
        self._dump_raw(
            "performances",
            {k: p.model_dump(mode="json") for k, p in performances.items()},
        )

    def load_tickets(self) -> list[Ticket]:
        raw = self._load_raw("tickets", [])
        return [Ticket.model_validate(t) for t in raw]

    def save_tickets(self, tickets: list[Ticket]) -> None:
        self._dump_raw("tickets", [t.model_dump(mode="json") for t in tickets])
