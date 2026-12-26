"""Steward Story 165.9 (STEWRD-CAP-199): the move's merge removes the dated planning-freeze line of ruling (r).

From 2026-12-11 until the move to BMAD v7 merged, ``AGENTS.md`` § Policy carried a dated line freezing planning on
``main`` (operator ruling 2026-12-07 (r): 'Notice PR at branch open (Recommended)'), and its full wording stood on the
on-trigger page, ``docs/reference/agents-md-on-trigger.md`` § Policy detail. The line said the move's merge removes it.
This test holds that no instruction file a harness loads states the freeze any more, and fails on a planted one. Text
fenced by ``governance-currency:ignore-start`` and ``-end`` is kept because it is historical, the estate's one marker
for such text, and is not read.

Stdlib only, so it runs in ``pyforge-ci`` with the rest of ``tests/scripts``.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

#: The instruction files a harness loads (every one governance-currency governs, a test below holds), the invariants card,
#: and the on-trigger page that carries the root's rules in full.
INSTRUCTION_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".github/copilot-instructions.md",
    ".agents/rules/invariants-card.md",
    "docs/reference/agents-md-on-trigger.md",
)
CURSOR_RULES = ".cursor/rules"

#: The documents ``scripts/governance_currency_check.py`` governs that no harness loads as an instruction file.
GOVERNED_BUT_NOT_INSTRUCTIONS = (
    "_bmad-output/EXEMPLAR-STANDARD.md",
    "docs/reference/test-charter.md",
)

#: A line that states planning is frozen on main: the rule's own words, a paraphrase, or its dated form.
FREEZE = re.compile(
    r"planning\s+(?:is|stays|remains|was)\s+frozen\s+on\s+`?main`?"
    r"|planning\s+on\s+`?main`?\s+(?:is|stays|remains)\s+frozen"
    r"|frozen\s+on\s+`?main`?\s+from\s+\d{4}-\d{2}-\d{2}",
    re.IGNORECASE,
)
_IGNORE_START = re.compile(r"<!--\s*governance-currency:ignore-start")
_IGNORE_END = re.compile(r"<!--\s*governance-currency:ignore-end")

#: The line ruling (r)'s notice added to AGENTS.md § Policy on 2026-12-11, as it stood until the move's merge.
RULING_R_LINE = (
    "- Planning is frozen on `main` from 2026-12-11 until the BMAD v7 move merges from "
    "`refs/heads/bmad-v7-execution-2026-12-11`: no new Epic or Story, Spec change or ledger change for the eight "
    "stations or the four governance Specs under `docs/governance/` lands on `main`, except a Story's landing moving "
    "an existing ledger key's status, never into or out of `blocked`, and deferred-work rows a fix adds or closes; "
    "code fixes still land, and one that adds a file no Spec's surface covers lists it in "
    "`scripts/spec_surface_allowlist.txt`; planning work queues as deferrals and is minted on that branch. The move's "
    "merge removes this line."
)


def freeze_lines(rel: str, text: str) -> list[str]:
    """Each line of ``text`` outside an ignore fence that states the planning freeze, as ``rel:line``."""
    found: list[str] = []
    historical = False
    for number, line in enumerate(text.splitlines(), start=1):
        if _IGNORE_START.search(line):
            historical = True
        elif _IGNORE_END.search(line):
            historical = False
        elif not historical and FREEZE.search(line):
            found.append(f"{rel}:{number}")
    return found


def _instruction_files() -> list[str]:
    rules = sorted(
        p.relative_to(REPO_ROOT).as_posix()
        for p in (REPO_ROOT / CURSOR_RULES).glob("*.mdc")
    )
    return [*INSTRUCTION_FILES, *rules]


def _governed_documents() -> tuple[str, ...]:
    """``_DOCUMENTS_STATIC`` of the governance-currency detector, read from its source (stdlib only, no import)."""
    tree = ast.parse(
        (REPO_ROOT / "scripts" / "governance_currency_check.py").read_text(
            encoding="utf-8"
        )
    )
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "_DOCUMENTS_STATIC"
            for t in node.targets
        ):
            value = ast.literal_eval(node.value)
            assert isinstance(value, tuple)
            return tuple(str(item) for item in value)
    raise AssertionError("governance_currency_check.py holds no _DOCUMENTS_STATIC")


def test_every_instruction_file_governance_currency_governs_is_read() -> None:
    """GEMINI.md and the Copilot file are loaded by a harness and governed there: a freeze line stated in either counts."""
    governed = _governed_documents()
    assert set(GOVERNED_BUT_NOT_INSTRUCTIONS) <= set(governed)
    unread = [
        rel
        for rel in governed
        if rel not in GOVERNED_BUT_NOT_INSTRUCTIONS and rel not in INSTRUCTION_FILES
    ]
    assert unread == [], (
        "governance-currency governs these, and the freeze check does not read them: "
        + ", ".join(unread)
    )


def test_no_instruction_file_states_the_planning_freeze() -> None:
    found = [
        hit
        for rel in _instruction_files()
        for hit in freeze_lines(rel, (REPO_ROOT / rel).read_text(encoding="utf-8"))
    ]
    assert found == [], (
        "the move's merge removes ruling (r)'s freeze line; still stated at: "
        + ", ".join(found)
    )


_POLICY = "## Policy\n\n- Commit messages carry no `Co-Authored-By` line.\n{planted}\n\n## Where things are\n"


@pytest.mark.parametrize(
    "planted",
    [
        RULING_R_LINE,
        "- Planning stays frozen on main until the move merges.",
        "- Planning on `main` is frozen while the execution branch is open.",
        "- The eight stations' planning is frozen on `main` from 2026-12-11.",
    ],
    ids=["ruling-r-line", "paraphrase", "word-order", "dated"],
)
def test_a_planted_freeze_line_fails(planted: str) -> None:
    assert freeze_lines("AGENTS.md", _POLICY.format(planted=planted)) == ["AGENTS.md:4"]


def test_a_freeze_line_kept_as_history_inside_an_ignore_fence_is_not_read() -> None:
    fenced = (
        "<!-- governance-currency:ignore-start (the planning freeze, as it stood until the move's merge) -->\n"
        f"{RULING_R_LINE}\n"
        "<!-- governance-currency:ignore-end -->\n"
    )
    assert freeze_lines("docs/reference/agent-instruction-notes.md", fenced) == []
    assert freeze_lines("AGENTS.md", fenced + RULING_R_LINE + "\n") == ["AGENTS.md:4"]
