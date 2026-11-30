"""Story 155.3 (spec-pyforge-steward CAP-154, amended 2026-11-29): every cloud bootstrap installs the git hooks.

The three bootstraps -- Claude Code on the web (``.claude/hooks/session-start.sh``), Cursor Cloud Agents
(``.cursor/environment.json``) and the GitHub Copilot cloud agent (``.github/workflows/copilot-setup-steps.yml``) --
ran ``steward session check`` only, so a cloud session's fresh clone had no commit-msg attribution refusal and no
pre-push preflight. Each now runs ``steward setup`` (which installs the hook set) before its session check, and keeps
its failure posture: neither step may end the session start.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

_ROOT = Path(__file__).resolve().parents[6]
_SETUP = "pyforge steward setup --env pyforge-guild"
_CHECK = "steward session check"


def _claude() -> str:
    return (_ROOT / ".claude" / "hooks" / "session-start.sh").read_text(encoding="utf-8")


def _cursor() -> str:
    return str(json.loads((_ROOT / ".cursor" / "environment.json").read_text(encoding="utf-8"))["install"])


def _copilot() -> str:
    workflow = yaml.safe_load((_ROOT / ".github" / "workflows" / "copilot-setup-steps.yml").read_text(encoding="utf-8"))
    (job,) = workflow["jobs"].values()
    return "\n".join(str(step.get("run", "")) for step in job["steps"])


@pytest.mark.parametrize("read", [_claude, _cursor, _copilot], ids=["claude", "cursor", "copilot"])
def test_bootstrap_installs_hooks_before_its_session_check(read) -> None:  # type: ignore[no-untyped-def]
    text = read()

    assert _SETUP in text, "the bootstrap names no install step for the git hooks"
    assert text.index(_SETUP) < text.index(_CHECK), "the hooks are installed after the session check"


def test_bootstrap_installs_hooks_without_failing_the_session_start() -> None:
    claude = _claude()
    line = next(line for line in claude.splitlines() if _SETUP in line)
    assert line.lstrip().startswith("if ! "), line  # under `set -e`, only a guarded command may fail
    assert f"{_SETUP} || true" in _cursor()
    assert f"{_SETUP} || true" in _copilot()
