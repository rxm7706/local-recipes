"""Story 96.2 (DOCTOR-CAP-124 mandate): the rendered Product Owner skill asks for a gate flag."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

pytest.importorskip("jinja2")

ROOT = Path(__file__).resolve().parents[2]


def test_the_rendered_product_owner_skill_asks_for_a_gate_flag() -> None:
    command = [
        sys.executable,
        str(ROOT / "_bmad" / "scripts" / "render_skill.py"),
        "--project-root",
        str(ROOT),
        "--skill",
        str(ROOT / ".agents" / "skills" / "bmad-agent-po"),
        "--require-version",
        "2",
    ]
    environment = {name: value for name, value in os.environ.items() if name != "PYTHONSAFEPATH"}
    done = subprocess.run(
        command, cwd=ROOT, env=environment, capture_output=True, text=True, check=False, timeout=300
    )
    assert done.returncode == 0, done.stdout[-2000:] + done.stderr[-2000:]
    text = done.stdout.lower()
    assert "gate flag" in text
