"""Marshal's verification of the result files BMAD v7.3.0 builds wrote (marshal Story 142.4, MARSHL-REQ-270).

Each case takes a tracked result file, sets its status back to the ``built`` its build ended at, numbers it for the ticket
of a kit-built store, and has the supervisor verify it as that ticket's file. The process is a fake that records each command, and no session starts.
At ``52a64752``, before the Story, each was refused with ``MRS-GATE-010``.

The module reads the ticket store of this checkout, so it carries the ``live_tree`` marker.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.core.process import ProcessResult
from test_dispatch_verification import FakeVcs, _fake_git_log_empty
from test_ticket_dispatch_readers import _STEWARD, _checkout_and_worktree, _worktree_result

from pyforge.marshal.adapters.fs_local import LocalFs
from pyforge.marshal.dispatch_supervisor import __main__ as supervisor_main

pytestmark = pytest.mark.live_tree

_REPO = Path(__file__).resolve().parents[6]
_EPICS = _REPO / "_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets"
#: The second file also holds other tables, and a later section with a heading of the same words under it.
_RESULTS = {
    "172.2": (
        "epic-build-1-of-bmad-method-and-three-install-ids/tickets/"
        "story-the-skills-cli-is-given-the-module-set-s-install-ids-result.md"
    ),
    "173.1": (
        "epic-the-estate-s-bmad-packages-come-from-conda-forge/tickets/"
        "story-skill-forge-14-is-locked-and-its-skills-are-laid-again-result.md"
    ),
}


class _Process:
    """Runs nothing: each command answers ``ok`` and is recorded."""

    def __init__(self) -> None:
        self.commands: list[str] = []

    def run(self, tokens: list[str], *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        self.commands.append(" ".join(tokens))
        return _fake_git_log_empty(list(tokens)) or ProcessResult(returncode=0, stdout="ok", stderr="")


@pytest.mark.parametrize("name", _RESULTS.values(), ids=_RESULTS)
def test_a_result_file_a_v7_3_0_build_wrote_verifies(tmp_path: Path, name: str) -> None:
    text = (_EPICS / name).read_text(encoding="utf-8")
    assert "\n**Commands:**\n" not in text
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    for root in (checkout, worktree):
        (root / "scripts").mkdir(exist_ok=True)
        hook = (_REPO / "scripts/commit_msg_hook.py").read_text(encoding="utf-8")
        (root / "scripts/commit_msg_hook.py").write_text(hook, encoding="utf-8")
    as_built = re.sub(r"\nticket: \d+\nstatus: done\n", "\nticket: 1\nstatus: built\n", text, count=1)
    _worktree_result(checkout, worktree, built).write_text(as_built, encoding="utf-8")
    process = _Process()
    run_dir = tmp_path / "run"
    run_dir.mkdir()

    supervisor_main._run_and_journal_verification(
        fs=LocalFs(),
        vcs=FakeVcs(changed=()),  # type: ignore[arg-type] -- no commit port: the pre-verify fixers do not run
        process=process,  # type: ignore[arg-type]
        run_dir=run_dir,
        run_id="run-1",
        writer_id="dispatch-supervisor-1",
        counter=0,
        repo_root=checkout,
        slug=_STEWARD,
        story_key="7.1",
        worktree=worktree,
    )

    journal = (run_dir / "journal.jsonl").read_text(encoding="utf-8")
    payload = json.loads(journal.splitlines()[-1])["payload"]
    assert (payload["verdict"], payload["failed_gate"], payload["failed_message"]) == ("verified", None, None)
    blobs = [json.loads(blob.read_text(encoding="utf-8")) for blob in run_dir.glob("blobs/*.json")]
    (binding,) = [part["spec_binding"] for part in (payload, *blobs) if "spec_binding" in part]
    assert binding["sections"] == ["## Verification & AC Proof"]
    assert binding["proof_rows"] and all(row["verified"] for row in binding["proof_rows"])
    recorded = {command for row in binding["proof_rows"] for command in re.findall(r"`([^`]+)`", row["command"])}
    assert recorded and process.commands
    assert not recorded.intersection(process.commands)
