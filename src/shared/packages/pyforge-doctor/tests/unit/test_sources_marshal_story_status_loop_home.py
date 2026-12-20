"""``gather_story_status`` reads the loop-home root from ``pyforge.core.loop_home`` (marshal Story 136.1, AC5).

With ``BMAD_LOOP_HOME_ROOT`` set, the default ``loop_root`` is the override; unset, it is ``HOME/.bmad-loops``. Each
case builds the false-green shape of ``test_sources_marshal_story_status.py``: a ``done`` story whose harness record
says ``deferred``, found only when the gather reads the root the record sits under.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import test_sources_marshal_story_status as story_status
from test_sources_marshal_story_status import _isolate_git_env  # noqa: F401 -- its autouse git isolation

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import marshal

_DEFERRED = {"1-1-foo": {"phase": "deferred", "commit_sha": None, "defer_reason": "review did not converge"}}


def _target(tmp_path: Path) -> Path:
    target = tmp_path / "target"
    target.mkdir()
    story_status._init_repo(target)
    story_status._write_feed(target, "warden", ["1-1-foo"])
    return target


def test_story_status_loop_home_follows_the_override(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target = _target(tmp_path)
    override = tmp_path / "homes"
    story_status._write_state(override, "warden", "run1", _DEFERRED)
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(override))
    findings = marshal.gather_story_status(target)
    assert [finding.status for finding in findings] == [DoctorStatus.FAIL]
    assert findings[0].evidence["key"] == "1-1-foo"


def test_story_status_loop_home_reads_home_when_unset(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target = _target(tmp_path)
    home = tmp_path / "home"
    story_status._write_state(home / ".bmad-loops", "warden", "run1", _DEFERRED)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("BMAD_LOOP_HOME_ROOT", raising=False)
    findings = marshal.gather_story_status(target)
    assert [finding.status for finding in findings] == [DoctorStatus.FAIL]
