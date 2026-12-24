"""Marshal's verification reads the proof table a BMAD v7.3.0 build writes (marshal Story 142.4, MARSHL-REQ-270).

``bmad-agent-dev`` asks a build for no ``**Commands:**`` list. Its result file carries
``## Verification & AC Proof`` and a table whose third column holds what it ran
(``.agents/skills/bmad-agent-dev/references/finalize.md``), and it marks an item it did not run ``NOT VERIFIED``.

Each case is the verification of a dispatched ticket: a kit-built store in a checkout and its dispatch worktree, a fake
process that records each command, and no session. ``test_spec_binding.py`` and ``test_gate.py`` hold the reading of an
earlier plan; ``test_dispatch_binds_to_the_proof_table_live_tree.py`` holds result files of the store.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from pyforge.core.process import ProcessResult
from test_dispatch_verification import FakeVcs, _fake_git_log_empty
from test_ticket_dispatch_readers import _STEWARD, _checkout_and_worktree, _worktree_plan, _worktree_result

from pyforge.marshal.core import policy
from pyforge.marshal.core.identity import StoryKey
from pyforge.marshal.core.model import Envelope, Severity
from pyforge.marshal.dispatch_verification_journal import build_dispatch_verification_journal_entries_from_envelope
from pyforge.marshal.dispatch_verify import evaluate_dispatch_verification, resolve_spec_text_for_story

#: The two codes the binding refuses with, and the one it reports an unverified item with.
_BINDING_CODES = ("MRS-GATE-010", "MRS-GATE-011", "MRS-GATE-023")
_SECTION = "## Verification & AC Proof"
_HEADER = "| ID | Implementation (file:line) | Executed Test / Command | Observed Result |\n| --- | --- | --- | --- |\n"
_ROW = "| REQ-1 | `src/x.py:1` | `pytest tests/test_x.py` | 3 passed |\n"
_RESULT_KEYS = 'title: "One"\nticket: 1\nstatus: built\ninteractive: false\nreview: "medium"\n'
_PLAN_KEYS = "title: 'One'\ntype: chore\nticket: 1\nstatus: built\n"
_COMMANDS = "## Verification\n\n**Commands:**\n- `true` -- expected: exit 0\n"
#: A command the policy of ``_verify`` does not run.
_UNRUN = _COMMANDS.replace("`true`", "`make check`") + "\n"


class _Process:
    """Runs nothing: each command answers ``ok`` and is recorded."""

    def __init__(self) -> None:
        self.commands: list[str] = []

    def run(self, tokens: list[str], *, cwd: Path) -> ProcessResult:
        self.commands.append(" ".join(tokens))
        return _fake_git_log_empty(list(tokens)) or ProcessResult(returncode=0, stdout="ok", stderr="")


def _proof(*rows: str, header: str = _HEADER) -> str:
    return f"{_SECTION}\n\n{header}{''.join(rows)}"


def _verify(tmp_path: Path, body: str, *, plan: bool = False) -> tuple[Envelope, _Process]:
    """The envelope of the verification of steward 7.1, whose build left ``body`` in its result file or its plan."""
    checkout, worktree, built = _checkout_and_worktree(tmp_path)
    path = (_worktree_plan if plan else _worktree_result)(checkout, worktree, built)
    path.write_text(f"---\n{_PLAN_KEYS if plan else _RESULT_KEYS}---\n\n{body}", encoding="utf-8")
    effective, _ = policy.compose(project_slug=_STEWARD, project={"verify_commands": ["true"]}, flags={})
    process = _Process()
    envelope = evaluate_dispatch_verification(
        project_slug=_STEWARD,
        story_key=StoryKey(7, 1),
        worktree=worktree,
        repo_root=checkout,
        effective=effective,
        spec_text=resolve_spec_text_for_story(checkout, _STEWARD, StoryKey(7, 1), worktree=worktree),
        process=process,  # type: ignore[arg-type]
        vcs=FakeVcs(changed=()),  # type: ignore[arg-type]
    )
    return envelope, process


def _binding(envelope: Envelope) -> list[tuple[str, Severity, str]]:
    return [(f.code, f.severity, f.message) for f in envelope.findings if f.code in _BINDING_CODES]


# -- a table that binds --------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "body",
    [
        _proof(_ROW),
        _proof("| REQ-1 | the same | the grep run from the shell three times | 0 |\n"),
        _proof("| REQ-1 | | see Checks | |\n"),
        _proof('| REQ-1 | `src/x.py:1` | `grep -E "a\\|b"` on the page | `0` |\n'),
        _proof(_ROW) + "\n### Checks\n\n| Command | Exit |\n| --- | --- |\n| | |\n",
        _proof(_ROW) + "\n### A later round\n\n" + _HEADER + _ROW,
        _proof(_ROW) + "- A list item ends the table.\n",
        _proof(_ROW) + "### Checks\n\nText.\n",
        _proof(_ROW) + "</details>\n",
        _proof(_ROW) + "<p>Note.</p>\n",
        "## What was built\n\nText.\n\n" + _proof(_ROW) + "\n## Checks\n\n| a | b | c |\n| - | - | - |\n| 1 | 2 | |\n",
        _proof(_ROW, header="ID | Implementation | executed test/command | Observed\n--- | --- | :-: | ---\n"),
    ],
    ids=[
        "a-command",
        "prose",
        "no-implementation",
        "an-escaped-pipe",
        "another-table",
        "a-second-proof-table",
        "a-list-below",
        "a-heading-below",
        "a-closing-tag-below",
        "a-paragraph-tag-below",
        "between-other-sections",
        "a-header-in-another-spelling",
    ],
)
def test_a_build_that_filled_its_proof_table_binds(tmp_path: Path, body: str) -> None:
    envelope, _process = _verify(tmp_path, body)
    assert _binding(envelope) == []


def test_marshal_runs_no_command_of_the_table_and_reports_none_the_policy_lacks(tmp_path: Path) -> None:
    envelope, process = _verify(tmp_path, _proof("| REQ-1 | `src/x.py:1` | `rm -rf build` | gone |\n"))
    assert _binding(envelope) == []
    assert "true" in process.commands
    assert not [command for command in process.commands if "rm -rf build" in command]


def test_a_text_with_windows_line_ends_reads_the_same() -> None:
    from pyforge.marshal.core.spec_binding import parse_proof_table

    read = parse_proof_table(_proof(_ROW))
    assert read is not None and [name for name, _command, _state in read] == ["REQ-1"]
    assert parse_proof_table(_proof(_ROW).replace("\n", "\r\n")) == read


# -- a table that does not -----------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("body", "said"),
    [
        ("## Review\n\n- Verdict: PASS\n", "has no `## Verification & AC Proof` section"),
        (_COMMANDS, "has no `## Verification & AC Proof` section"),
        (f"```markdown\n{_proof(_ROW)}```\n", "has no `## Verification & AC Proof` section"),
        (f"{_SECTION}\n\nThe suites pass.\n", "holds no proof table"),
        (f"{_SECTION}\n\n~~~\n{_HEADER}{_ROW}~~~\n", "holds no proof table"),
        (_proof(_ROW).replace("\n|", "\n    |"), "holds no proof table"),
        (f"{_SECTION}\n\n## Review\n\n{_HEADER}{_ROW}", "holds no proof table"),
        (_proof(_ROW, header="| Command | Exit |\n| --- | --- |\n"), "holds no proof table"),
        (_proof(_ROW, header=_HEADER.splitlines(keepends=True)[0]), "holds no proof table"),
        (_proof(), "holds a proof table with no row"),
        (_proof() + "\n" + _ROW, "holds a proof table with no row"),
    ],
    ids=[
        "neither-section",
        "a-plan-s-section",
        "section-in-a-fence",
        "prose",
        "table-in-a-fence",
        "table-in-indented-code",
        "table-in-a-later-section",
        "another-table",
        "no-delimiter-row",
        "no-row",
        "a-row-after-a-blank-line",
    ],
)
def test_a_result_file_with_no_proof_refuses_and_says_what_is_missing(tmp_path: Path, body: str, said: str) -> None:
    ((code, severity, message),) = _binding(_verify(tmp_path, body)[0])
    assert (code, severity) == ("MRS-GATE-010", Severity.ERROR)
    assert said in message


@pytest.mark.parametrize(
    "cell", ["", "   ", "-", "--", "\N{EN DASH}", "\N{EM DASH}", "\N{MINUS SIGN}", "`-`", "**\N{EM DASH}**"]
)
def test_a_row_with_no_command_refuses_and_names_the_row(tmp_path: Path, cell: str) -> None:
    body = _proof(_ROW, f"| REQ-2, the second | `src/x.py:9` | {cell} | passed |\n", _ROW)
    ((code, severity, message),) = _binding(_verify(tmp_path, body)[0])
    assert (code, severity) == ("MRS-GATE-010", Severity.ERROR)
    assert "'REQ-2, the second'" in message and "Executed Test / Command" in message


@pytest.mark.parametrize(
    ("body", "names"),
    [
        (_proof("| REQ-2 | `src/x.py:9` |\n"), ["'REQ-2'"]),
        (_proof("| REQ-2 | `a \\| b` | | passed |\n"), ["'REQ-2'"]),
        (_proof(_ROW, "| | `src/x.py:9` | | passed |\n"), ["row 2"]),
        (_proof("| REQ-2 | a | | b |\n", "| REQ-3 | a | - | b |\n"), ["'REQ-2'", "'REQ-3'"]),
        (_proof(_ROW) + "\n### A later round\n\n" + _HEADER + "| REQ-4 | a | | b |\n", ["'REQ-4'"]),
        (_proof("| REQ-7 | a | | b |\n") + "\n### A later round\n\n" + _HEADER + _ROW, ["'REQ-7'"]),
        (_proof(_ROW, "a line with no pipe\n", "| REQ-6 | a | | b |\n"), ["'a line with no pipe'", "'REQ-6'"]),
        (_proof(_ROW, "<code>REQ-8</code> | a | | b\n"), ["'<code>REQ-8</code>'"]),
        (_proof(_ROW) + f"\n## Review\n\nText.\n\n{_proof('| REQ-5 | a | | b |' + chr(10))}", ["'REQ-5'"]),
    ],
    ids=[
        "a-short-row",
        "an-escaped-pipe-before-it",
        "no-id",
        "two-rows",
        "a-second-table",
        "a-first-table",
        "a-line-with-no-pipe",
        "a-row-that-begins-with-an-inline-tag",
        "a-second-section",
    ],
)
def test_each_row_with_no_command_has_a_finding(tmp_path: Path, body: str, names: list[str]) -> None:
    found = _binding(_verify(tmp_path, body)[0])
    assert [code for code, _severity, _message in found] == ["MRS-GATE-010"] * len(names)
    assert all(name in message for name, (_code, _severity, message) in zip(names, found, strict=True))


# -- an item the build did not run ---------------------------------------------------------------------------------


@pytest.mark.parametrize(
    "row",
    [
        "| REQ-2 | `src/x.py:9` | `pytest -m live` | NOT VERIFIED |\n",
        "| REQ-2 | `src/x.py:9` | `NOT VERIFIED`: no browser here | |\n",
        "| REQ-2 | `src/x.py:9` | \N{EM DASH} | **NOT VERIFIED** |\n",
        "| REQ-2 | `src/x.py:9` | | NOT VERIFIED |\n",
        "| REQ-2 | `src/x.py:9` | `grep a | wc -l` | NOT VERIFIED |\n",
    ],
    ids=["fourth", "third", "a-dash-and-fourth", "empty-and-fourth", "past-a-bare-pipe"],
)
def test_an_item_marked_not_verified_is_reported_and_does_not_refuse(tmp_path: Path, row: str) -> None:
    envelope, _process = _verify(tmp_path, _proof(_ROW, row))
    ((code, severity, message),) = _binding(envelope)
    assert (code, severity) == ("MRS-GATE-023", Severity.WARN)
    assert "'REQ-2'" in message
    assert envelope.data["spec_binding"]["violations"] == 0  # type: ignore[index]


def test_other_words_are_not_the_mark(tmp_path: Path) -> None:
    body = _proof("| REQ-2 | `src/x.py:9` | | not verified by a second run |\n")
    assert [code for code, _severity, _message in _binding(_verify(tmp_path, body)[0])] == ["MRS-GATE-010"]


# -- which file is read this way -----------------------------------------------------------------------------------


def test_a_plan_with_no_proof_section_binds_to_its_commands(tmp_path: Path) -> None:
    envelope, _process = _verify(tmp_path, _COMMANDS.replace("`true`", "`make check`"), plan=True)
    ((code, _severity, message),) = _binding(envelope)
    assert code == "MRS-GATE-011" and "'make check'" in message
    ((code, _severity, message),) = _binding(_verify(tmp_path / "none", "## Intent\n", plan=True)[0])
    assert code == "MRS-GATE-010" and "## Verification -> **Commands:** section" in message


@pytest.mark.parametrize(
    ("body", "codes"),
    [
        (_UNRUN, ["MRS-GATE-011"]),
        (_UNRUN + _proof(_ROW), ["MRS-GATE-011"]),
        (_UNRUN + _proof("| REQ-1 | `src/x.py:1` | I read the diff | fine |\n"), ["MRS-GATE-011"]),
        (_UNRUN + _proof("| REQ-1 | `src/x.py:1` | - | NOT VERIFIED |\n"), ["MRS-GATE-011", "MRS-GATE-023"]),
        (_UNRUN + _proof(), ["MRS-GATE-011", "MRS-GATE-010"]),
        (_COMMANDS + "\n" + _proof(_ROW), []),
        (_COMMANDS + "\n" + _proof(), ["MRS-GATE-010"]),
        ("## Verification\n\nBy hand.\n\n" + _proof(_ROW), []),
        (_proof(_ROW), []),
        (_proof(), ["MRS-GATE-010"]),
    ],
    ids=[
        "an-unrun-command",
        "and-a-filled-table",
        "and-a-table-of-prose",
        "and-a-row-not-verified",
        "and-a-table-with-no-row",
        "a-run-command-and-a-filled-table",
        "a-run-command-and-a-table-with-no-row",
        "no-list-and-a-filled-table",
        "a-filled-table-alone",
        "a-table-with-no-row-alone",
    ],
)
def test_a_plan_binds_to_its_commands_and_to_its_proof_table(tmp_path: Path, body: str, codes: list[str]) -> None:
    """v7.3.0 updates the ``-plan.md`` a Story already has (``references/finalize.md``, "Path")."""
    assert [code for code, _severity, _message in _binding(_verify(tmp_path, body, plan=True)[0])] == codes


def test_a_result_file_binds_to_its_proof_table_alone(tmp_path: Path) -> None:
    assert _binding(_verify(tmp_path, _UNRUN + _proof(_ROW))[0]) == []


# -- what the verification records ---------------------------------------------------------------------------------


def _journalled(tmp_path: Path, envelope: Envelope) -> dict[str, object]:
    built = build_dispatch_verification_journal_entries_from_envelope(
        envelope=envelope,
        repo_root=tmp_path,
        effective=policy.compose(project_slug=_STEWARD, project={}, flags={})[0],
        run_id="run-1",
        writer_id="dispatch-supervisor-1",
        counter=0,
        ts="2026-12-24T00:00:00.000Z",
    )
    assert "spec_binding" in built.offload_fields
    return json.loads(json.dumps(built.outcome_entry.payload["spec_binding"]))  # type: ignore[attr-defined]


def test_the_journal_says_which_section_was_read_and_what_the_table_recorded(tmp_path: Path) -> None:
    rows = _ROW, "| REQ-2 | `src/x.py:9` | - | NOT VERIFIED |\n"
    assert _journalled(tmp_path, _verify(tmp_path / "a", _proof(*rows))[0]) == {
        "story": "7.1",
        "sections": ["## Verification & AC Proof"],
        "has_binding": True,
        "declared_commands": None,
        "proof_rows": [
            {"id": "REQ-1", "command": "`pytest tests/test_x.py`", "verified": True},
            {"id": "REQ-2", "command": "-", "verified": False},
        ],
        "violations": 0,
    }
    assert _journalled(tmp_path, _verify(tmp_path / "b", "## Review\n")[0]) == {
        "story": "7.1",
        "sections": [],
        "has_binding": False,
        "declared_commands": None,
        "proof_rows": None,
        "violations": 1,
    }
    assert _journalled(tmp_path, _verify(tmp_path / "c", _COMMANDS, plan=True)[0]) == {
        "story": "7.1",
        "sections": ["## Verification"],
        "has_binding": True,
        "declared_commands": ["true"],
        "proof_rows": None,
        "violations": 0,
    }
    assert _journalled(tmp_path, _verify(tmp_path / "d", _UNRUN + _proof(_ROW), plan=True)[0]) == {
        "story": "7.1",
        "sections": ["## Verification", "## Verification & AC Proof"],
        "has_binding": True,
        "declared_commands": ["make check"],
        "proof_rows": [{"id": "REQ-1", "command": "`pytest tests/test_x.py`", "verified": True}],
        "violations": 1,
    }
