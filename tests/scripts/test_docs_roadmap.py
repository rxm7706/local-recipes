"""Unit tests for ``scripts/docs_roadmap.py``'s own ``main`` (doctor Story 30.6): a regeneration of the roadmap page
writes the page and nothing into ``docs/map.yaml``.

The roadmap's data and render are tested where herald holds them (``pyforge-herald``'s ``tests/meta/test_roadmap.py``);
this file only drives ``main`` with the render stubbed, as the other generators' roundtrip tests do.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import _docs_gen_common as common
import docs_roadmap as m

_STAMP = {"derived_at": "2026-01-01T00:00:00", "tree": "deadbeef"}


def test_main_leaves_docs_map_yaml_byte_identical(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, docs_map_row
):
    map_yaml, before = docs_map_row(m.PAGE_REL)
    monkeypatch.setattr(
        m,
        "render",
        lambda root, stamp: (
            common.render_header(m.GENERATOR_REL, m.TASK_NAME, stamp) + "\n# Roadmap\n"
        ),
    )
    monkeypatch.setattr(common, "head_stamp", lambda root, *scope: dict(_STAMP))

    assert m.main(["--root", str(tmp_path)]) == 0

    page = (tmp_path / "docs" / m.PAGE_REL).read_text(encoding="utf-8")
    assert f"derived_at: {_STAMP['derived_at']}\n" in page
    assert f"tree: {_STAMP['tree']} -->" in page
    assert map_yaml.read_bytes() == before


def test_this_checkout_render_does_not_stamp_nogit() -> None:
    """A worktree ``.git`` is a file; ``--render`` here must stamp from HEAD, never the no-git stand-in."""
    git_meta = REPO_ROOT / ".git"
    assert git_meta.is_file() or git_meta.is_dir()
    done = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "docs_roadmap.py"), "--render", "-"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    assert "tree: nogit" not in done.stdout
    assert "derived_at: 1970-01-01T00:00:00+00:00" not in done.stdout


def test_has_git_is_true_when_dot_git_is_a_file(tmp_path: Path) -> None:
    """Worktrees keep ``.git`` as a file; detection must treat that as a checkout."""
    (tmp_path / ".git").write_text("gitdir: /tmp/example.git\n", encoding="utf-8")
    assert m._has_git(tmp_path) is True
    assert m._has_git(tmp_path / "missing") is False
