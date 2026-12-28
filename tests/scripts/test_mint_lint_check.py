"""``scripts/mint_lint_check.py``: the Product Owner facts require the specification linter before a requirement line."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "mint_lint_check.py"
REPO = Path(__file__).resolve().parents[2]
FACTS = "_bmad/custom/bmad-agent-po.toml"

REQUIRED = (
    "Mint-time specification lint: before a memlog decision writes a requirement line, "
    "the Product Owner runs Doctor's specification linter on the initiative ticket and writes the line only when that run reports no finding."
)


def run(root: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def test_facts_that_require_the_linter_pass(tmp_path: Path) -> None:
    path = tmp_path / FACTS
    path.parent.mkdir(parents=True)
    path.write_text(f'persistent_facts = [\n  "{REQUIRED}",\n]\n', encoding="utf-8")
    code, out = run(tmp_path)
    assert code == 0, out
    assert "mint-lint-check: ok" in out


def test_facts_without_the_linter_run_fail(tmp_path: Path) -> None:
    path = tmp_path / FACTS
    path.parent.mkdir(parents=True)
    path.write_text(
        'persistent_facts = [\n  "Feature-flag governance.",\n]\n', encoding="utf-8"
    )
    code, out = run(tmp_path)
    assert code == 1, out
    assert "mint-lint-check: 1 finding" in out


def test_missing_facts_cannot_be_judged(tmp_path: Path) -> None:
    code, out = run(tmp_path)
    assert code == 2, out
    assert "cannot judge" in out


def test_this_tree_passes() -> None:
    code, out = run(REPO)
    assert code == 0, out
