"""The spent BMAD 6 move scripts leave; ``scripts/bmad_v7_fold.py`` stays for ``--append-row`` and ``--ship``.

Operator ruling of 2026-12-27: remove the five spent ``bmad_v7`` scripts and keep ``fold.py``.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("yaml")

REPO = Path(__file__).resolve().parents[2]
SPENT = (
    "scripts/bmad_v7_convert.py",
    "scripts/bmad_v7_verify.py",
    "scripts/bmad_v7_fold_check.py",
    "scripts/bmad_v7_fold_guild.py",
    "scripts/bmad_v7_cutover.py",
)
FOLD = REPO / "scripts" / "bmad_v7_fold.py"


def test_the_five_spent_bmad_v7_scripts_are_gone() -> None:
    missing = [rel for rel in SPENT if (REPO / rel).exists()]
    assert missing == [], missing


def test_the_fold_script_still_offers_append_row_and_ship() -> None:
    proc = subprocess.run(
        [sys.executable, str(FOLD), "--help"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "--append-row" in proc.stdout
    assert "--ship" in proc.stdout


def test_the_fold_check_refuses_now_that_its_script_has_left() -> None:
    proc = subprocess.run(
        [sys.executable, str(FOLD), "--root", str(REPO), "--check", "--before", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 1, proc.stderr
    assert "fold check left" in proc.stderr
