"""Steward Story 165.9 (STEWRD-CAP-199): the cutover has an order, and the way back is one page.

``docs/how-to/cut-over-to-bmad-v7.md`` gives the order around the merge of the execution pull request and the way back
from it, as the Story's When says. This test fails when the page leaves out one of the parts the Story lists, each
looked for in its own section; when a section is missing or out of order; when an operator's step is not marked the
operator's; when a command the page names to run is neither a pixi task of the environment it names, a package's
entry point there, nor a script that exists; when the page has no row in ``docs/map.yaml``; and when the two pages
that point at it no longer do.

The command and section readers are the procedure page's own (``test_bmad_v7_execution_branch_page.py``, Story
164.8), loaded from beside this file, so the two pages are judged alike. Stdlib only.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
PAGE_REL = "docs/how-to/cut-over-to-bmad-v7.md"
PAGE = REPO_ROOT / PAGE_REL
POINTERS = (
    "docs/how-to/upgrade-bmad-core.md",
    "docs/how-to/build-a-story-on-the-bmad-v7-execution-branch.md",
)


def _procedure_page_test():
    name = "bmad_v7_execution_branch_page_readers"
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(
        name, Path(__file__).with_name("test_bmad_v7_execution_branch_page.py")
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


readers = _procedure_page_test()

# The page's sections, in order, by heading.
SECTIONS: tuple[str, ...] = (
    "Who does each step",
    "1. Check that every Dep reads done",
    "2. Tag the last v6 commit",
    "3. Copy each Tier-3 folder",
    "4. Check the branch's head",
    "5. The merge",
    "6. After the merge: the primary checkout, the worktrees and the loop homes",
    "7. What follows the merge, each as its own run",
    "The way back",
    "The trial record",
)

#: The way back's named procedures, one for each thing a revert does not restore (the Story's When), in order, each by
#: the words its heading starts with (the third goes on to name the skill tree's three folders).
PROCEDURES: tuple[str, ...] = (
    "Setup's personal answers file",
    "`_bmad/render/`",
    "What is left under `.agents/skills/`",
    "The Skills CLI's state outside the repository",
    "The eight loop homes",
    "B's re-pin",
)

#: Each step that is the operator's (the Story's And and the page's "Who does each step"): its section, the mark the page
#: puts on that step itself, and the step's own opening words with the mark in them. A section that holds two of the
#: operator's steps, § 2 and § 6, holds two lines of this table, so replacing one step's mark cannot hide behind the
#: mark of the other. The page marks a step in one of two ways: a bold lead (``**Operator, ...**``, ``**... (operator).**``)
#: or the words "the operator" in the step's own sentence.
OPERATOR_STEPS: dict[str, tuple[str, str, str]] = {
    "the tag": (
        "2. Tag the last v6 commit",
        "**Operator, in the primary checkout.**",
        "**Operator, in the primary checkout.** Hold `main` still",
    ),
    "the ruleset change on GitHub": (
        "2. Tag the last v6 commit",
        "**Operator, on GitHub.**",
        "**Operator, on GitHub.** The tag joins `protected_refs`",
    ),
    "the Tier-3 copy": (
        "3. Copy each Tier-3 folder",
        "**Operator.**",
        "**Operator.** Neither a clone nor a revert carries",
    ),
    "the merge": (
        "5. The merge",
        "**Operator.**",
        "**Operator.** Merge the execution pull request into `main`",
    ),
    "the primary checkout after the merge": (
        "6. After the merge: the primary checkout, the worktrees and the loop homes",
        "**Operator, in the primary checkout.**",
        "**Operator, in the primary checkout.** Bring `main` up to date",
    ),
    "the loop homes": (
        "6. After the merge: the primary checkout, the worktrees and the loop homes",
        "**Operator, the loop homes.**",
        "**Operator, the loop homes.** The eight loop homes",
    ),
    "B's re-pin after the merge": (
        "7. What follows the merge, each as its own run",
        "on the operator's word",
        "B re-pins to the merge on the operator's word (ruling (az), provisional)",
    ),
    "the way back's revert, merged": (
        "The way back",
        "the operator",
        "and the operator merges it with `gh pr merge --merge`",
    ),
    "the way back's Tier-3 restore": (
        "The way back",
        "(operator)",
        "**Restore the Tier-3 copy (operator).**",
    ),
    "the way back's install in the primary checkout": (
        "The way back",
        "(operator, in the primary checkout)",
        "**Install the environments again from the reverted lock (operator, in the primary checkout).**",
    ),
    "the way back's procedures": (
        "The way back",
        "(operator)",
        "**Run each procedure below once (operator).**",
    ),
    "B's re-pin on the way back": (
        "The way back",
        "the operator",
        "the operator sets B's pin of A back",
    ),
}

#: Each part of the Story's When and And, the section that must hold it, and the patterns that make it.
REQUIRED_PARTS: dict[str, tuple[str, tuple[str, ...]]] = {
    "every operator act named the operator's": (
        "Who does each step",
        (
            r"tag `pre-bmad-v7` on `main` at the last v6 commit",
            r"ruling 2026-12-07 \(at\): '`pre-bmad-v7`, protected \(Recommended\)'",
            r"ruleset on GitHub",
            r"copy of each Tier-3 folder",
            r"merge of the execution pull request",
            r"every step in the primary checkout",
            r"B's re-pin, after the merge and on the operator's word \(ruling \(az\), provisional\)",
            r"No agent creates a tag",
        ),
    ),
    "the Deps check first, under L1": (
        "1. Check that every Dep reads done",
        (
            r"scripts/bmad_v7_cutover\.py deps",
            r"reads `done`",
            r"lead decision L1",
            r"marshal Story 139\.24\*\* is gated .*bmad-loop .*ticket mode",
            r"herald Story 74\.6\*\* is its own run after the merge .*\(av\)",
        ),
    ),
    "the tag and its protection": (
        "2. Tag the last v6 commit",
        (
            r"git tag -a pre-bmad-v7",
            r"`protected_refs`",
            r"`protected-refs-tags`",
            r"first parent",
        ),
    ),
    "the Tier-3 copy outside the repository": (
        "3. Copy each Tier-3 folder",
        (
            r"bmad_v7_cutover\.py copy --root",
            r"outside every checkout",
            r"file count and digest",
            r"exits 1 naming each difference",
            r"writes nothing inside either checkout",
        ),
    ),
    "the checks on the branch's head": (
        "4. Check the branch's head",
        (
            r"ruling \(p\)",
            r"PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight",
            r"pixi run -e pyforge-guild detectors-ci",
            r"ticket-trace-check",
            r"spec-lint-check",
            r"advisory",
            r"Story 165\.12",
            r"skill-lock-check",
            r"Story 164\.1",
            r"Story 164\.9",
        ),
    ),
    "the merge removes the freeze line": (
        "5. The merge",
        (
            r"gh pr merge .*--merge",
            r"removes the dated freeze line",
            r"\(ruling \(r\)\)",
            r"first v7 write",
            r"the way forward is a fix",
        ),
    ),
    "each worktree and each parked loop home next": (
        "6. After the merge: the primary checkout, the worktrees and the loop homes",
        (
            r"Each open worktree",
            r"pixi install --frozen",
            r"merges `origin/main` \(never a rebase\)",
            r"marshal refresh",
            r"Story 139\.7",
            r"renders no policy",
        ),
    ),
    "what follows the merge, each its own run": (
        "7. What follows the merge, each as its own run",
        (
            r"Story 74\.6.*\(ruling \(av\)\)",
            r"seed reader on `main`",
            r"B's re-pin",
            r"\(ruling \(az\), provisional\)",
            r"rewrite Epic\*\* \(rulings \(am\), \(an\) and \(au\)\)",
            r"no step before the merge waits",
        ),
    ),
    "the way back": (
        "The way back",
        (
            r"holds only until the first v7 write",
            r"the first plan, ticket or memlog line",
            r"the way forward is a fix",
            r"git revert -m 1",
            r"by pull request",
            r"bmad_v7_cutover\.py restore --copy",
            r"pixi install --frozen",
            r"reverted lock",
            *(rf"(?m)^### {re.escape(name)}" for name in PROCEDURES),
        ),
    ),
    "the trial record, left for the lead's trial": (
        "The trial record",
        (
            r"<!-- trial-record:begin",
            r"<!-- trial-record:end -->",
            r"tag's stand-in",
            r"merge commit",
            r"revert commit",
            r"`git diff --stat`",
            r"`pixi install --frozen` of the reverted lock",
            r"a v7 skill .* a v6 skill",
            *(rf"(?m)^\| {re.escape(name)}" for name in PROCEDURES),
        ),
    ),
}


def _text() -> str:
    return PAGE.read_text(encoding="utf-8")


def missing_parts(text: str) -> list[str]:
    body = readers.sections(text)
    return [
        part
        for part, (section, patterns) in REQUIRED_PARTS.items()
        if not all(re.search(p, body.get(section, "")) for p in patterns)
    ]


def unmarked_operator_steps(text: str) -> list[str]:
    """Each operator's step whose own opening words, mark included, the page no longer holds."""
    body = readers.sections(text)
    return [
        step
        for step, (section, _mark, opening) in OPERATOR_STEPS.items()
        if opening not in body.get(section, "")
    ]


def test_the_page_exists_with_its_frontmatter() -> None:
    text = _text()
    assert text.startswith("---\nsources:\n"), f"{PAGE_REL} has no sources: frontmatter"
    assert re.search(r"^verified: \d{4}-\d{2}-\d{2}$", text, re.MULTILINE), (
        f"{PAGE_REL} has no verified: date"
    )
    assert "scripts/bmad_v7_cutover.py" in text.split("\n---\n", 1)[0]


def test_the_page_has_its_sections_in_order() -> None:
    assert list(readers.sections(_text())) == list(SECTIONS)


def test_the_way_back_names_a_procedure_for_each_thing_a_revert_does_not_restore() -> (
    None
):
    way_back = readers.sections(_text())["The way back"]
    headings = re.findall(r"^### (.+)$", way_back, re.MULTILINE)
    assert len(headings) == len(PROCEDURES)
    assert all(
        heading.startswith(name)
        for heading, name in zip(headings, PROCEDURES, strict=True)
    ), headings


def test_the_page_states_every_part() -> None:
    assert missing_parts(_text()) == []


def test_every_operator_step_is_marked_the_operator_s() -> None:
    assert unmarked_operator_steps(_text()) == []


@pytest.mark.parametrize("part", list(REQUIRED_PARTS))
def test_a_part_cut_from_its_section_fails(part: str) -> None:
    text = _text()
    section, patterns = REQUIRED_PARTS[part]
    body = readers.sections(text)[section]
    cut = re.sub(patterns[0], "", body, count=1)
    assert cut != body
    assert part in missing_parts(text.replace(body, cut, 1))


@pytest.mark.parametrize("step", list(OPERATOR_STEPS))
def test_an_operator_step_left_unmarked_fails(step: str) -> None:
    """Replacing one step's own mark names that step, even where another step in its section keeps its mark."""
    text = _text()
    section, mark, opening = OPERATOR_STEPS[step]
    assert mark in opening
    body = readers.sections(text)[section]
    assert body.count(opening) == 1, (
        f"{step}: its opening is not one place in {section}"
    )
    planted = text.replace(
        body, body.replace(opening, opening.replace(mark, "someone else", 1), 1), 1
    )
    assert unmarked_operator_steps(planted) == [step]


def test_every_command_the_page_names_exists() -> None:
    assert readers.unknown_commands(_text()) == []


@pytest.mark.parametrize(
    "bad",
    [
        "pixi run -e pyforge-guild python scripts/bmad_v7_cutover_missing.py deps",
        "pixi run -e pyforge-guild no-such-task",
    ],
)
def test_a_page_naming_a_command_that_does_not_exist_fails(bad: str) -> None:
    assert readers.unknown_commands(_text() + f"\n```bash\n{bad}\n```\n") != []


def test_the_page_has_its_row_in_the_docs_map() -> None:
    rows = (REPO_ROOT / "docs" / "map.yaml").read_text(encoding="utf-8")
    row = "  - path: how-to/cut-over-to-bmad-v7.md\n    quadrant: how-to\n    owner: steward\n    kind: authored\n"
    assert row in rows


@pytest.mark.parametrize("rel", POINTERS)
def test_the_upgrade_and_procedure_pages_point_at_the_runbook(rel: str) -> None:
    assert "(cut-over-to-bmad-v7.md)" in (REPO_ROOT / rel).read_text(encoding="utf-8")
