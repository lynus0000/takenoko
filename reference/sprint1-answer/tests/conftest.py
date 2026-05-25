from __future__ import annotations

from pathlib import Path

import pytest

from underidol.storage import JsonStorage


@pytest.fixture
def storage(tmp_path: Path) -> JsonStorage:
    return JsonStorage(tmp_path)
