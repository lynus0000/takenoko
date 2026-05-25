"""Sprint 0 完了条件 pytest。

新人が `users/<自分>/invariants.md` と `users/<自分>/data_models_skeleton.py` を
書いた状態で、自分のディレクトリで実行する想定:

    cd users/<自分>/
    uv run pytest ../../tests/test_sprint0.py
"""

from __future__ import annotations

import pathlib
import sys


def test_invariants_md_exists():
    p = pathlib.Path("invariants.md")
    assert p.exists(), "invariants.md が見つかりません。templates/invariants.md をコピーして埋めてください。"


def test_invariants_count():
    """不変条件が 9 個以上書かれている（仕様の 9 個 + 暗黙 0 個でも OK だが推奨は 12 個以上）。"""
    content = pathlib.Path("invariants.md").read_text(encoding="utf-8")
    bullets = [
        line for line in content.splitlines()
        if line.strip().startswith(("-", "*", "・", "- [ ]", "- [x]"))
    ]
    assert len(bullets) >= 9, f"不変条件が足りません。現在 {len(bullets)} 個"


def test_skeleton_importable():
    """data_models_skeleton.py が import エラーなしで読める。"""
    sys.path.insert(0, str(pathlib.Path.cwd()))
    try:
        import data_models_skeleton  # noqa: F401
    finally:
        sys.path.pop(0)


def test_skeleton_has_four_classes():
    sys.path.insert(0, str(pathlib.Path.cwd()))
    try:
        from data_models_skeleton import AdView, Performance, Ticket, User
    finally:
        sys.path.pop(0)
    assert all([User, Performance, Ticket, AdView])


def test_user_has_required_fields():
    sys.path.insert(0, str(pathlib.Path.cwd()))
    try:
        from data_models_skeleton import User
    finally:
        sys.path.pop(0)
    fields = User.model_fields
    assert "user_id" in fields, "User に user_id フィールドが必要"
    assert "points" in fields, "User に points フィールドが必要"


def test_performance_has_required_fields():
    sys.path.insert(0, str(pathlib.Path.cwd()))
    try:
        from data_models_skeleton import Performance
    finally:
        sys.path.pop(0)
    fields = Performance.model_fields
    for needed in ("performance_id", "name", "show_datetime", "capacity"):
        assert needed in fields, f"Performance に {needed} フィールドが必要"
