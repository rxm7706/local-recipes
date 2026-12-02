"""Doctor Story 78.3 (spec-pyforge-doctor CAP-103; row DW-doctor-cursor-pilot-2026-11-30-4): a burn-down story cannot
read ``done`` with an empty audit.

``burn-down-audit`` reads every tracked story spec. A spec whose frontmatter ``context:`` lists
``docs/how-to/run-a-deferral-burn-down.md`` is a burn-down story; when its ``status:`` reads ``done``, its ``## Audit``
section must hold a Markdown table with at least one data row whose every cell is filled (a cell holding only ``-``,
``—``, ``TBD`` or ``TODO`` is empty), or it is one FAIL ``burn-down-audit`` naming the spec, its status and what is
missing. A spec whose frontmatter cannot be read but whose text names the page is a FAIL too. No tracked story spec is
one ``burn-down-audit-unevaluable`` WARN. The OK finding counts the specs read, the burn-down stories and those judged.

Two kinds of case. The row nodes (``test_row_*``) run the source as a subprocess through
``doctor_source_child.run_source_child``, which asserts first that the child did not crash (rulings D45, D49 and D54),
on a ``git init`` tree built under ``tmp_path``. The in-process cases call the module's helpers. This module reads
nothing of the repository it lives in, so it runs in the package half of the doctor suite.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from doctor_source_child import run_source_child

from pyforge.doctor.sources import burn_down_audit

_CHECK = "burn-down-audit"
_UNEVALUABLE = "burn-down-audit-unevaluable"
_PAGE = "/".join(("docs", "how-to", "run-a-deferral-burn-down.md"))

# `cli_bridge.run_git` reads os.environ at call time, so an inherited GIT_DIR must not decide what a gather sees.
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


# Tracked paths are spelled as joins (steward's trigger-map scan reads a bare tracked-path literal as a read of the
# live tree, and this module reads none).
_SPECS = "/".join(("_bmad-output", "projects", "proj", "planning-artifacts", "specs"))

_COMPLETE = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n| Same-session review | none | Missed | a fresh session audited the diff |\n"
_HEADER_ONLY = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n"
_PLACEHOLDERS = "| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n| Same-session review | — | TBD | - |\n| Scope creep | TODO |  | — |\n"


def _spec(status: str, *, context: bool = True, surface: bool = False, audit: str | None = None) -> str:
    """A story spec: its frontmatter, an Intent section, an optional ``## Audit`` section, a Spec Change Log."""
    front = ["---", "title: 'n.m: a story'", f"status: '{status}'"]
    if surface:
        front += ["surface:", f"  - '{_PAGE}'"]
    front += ["context:", "  - docs/dreams/pyforge-doctor.md"]
    if context:
        front.append(f"  - {_PAGE}")
    body = ["---", "", "## Intent", "", "The story closes rows.", ""]
    if audit is not None:
        body += ["## Audit", "", "*Written by the independent audit session.*", "", audit.rstrip("\n"), ""]
    body += ["## Spec Change Log", "", "- 2026-12-02: built.", ""]
    return "\n".join(front + body)


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _tree(tmp_path: Path, specs: dict[str, str]) -> Path:
    """A ``git init`` tree whose tracked files are ``specs`` (``spec-<name>.md`` under one project's specs folder)."""
    root = tmp_path / "tree"
    root.mkdir()
    for args in (
        ("init", "-q", "--initial-branch=main"),
        ("config", "user.email", "doctor-test@example.com"),
        ("config", "user.name", "Doctor Test"),
        ("config", "commit.gpgsign", "false"),
        ("config", "core.hooksPath", "/dev/null"),
    ):
        _git(root, *args)
    (root / "README.md").write_text("tree\n", encoding="utf-8")
    for name, text in specs.items():
        path = root.joinpath(*_SPECS.split("/"), f"spec-{name}.md")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "seed")
    return root


def _run(root: Path) -> tuple[int, list[dict]]:
    """Run ``burn-down-audit`` as a subprocess, through the crash guard; its exit code and JSON findings."""
    result = run_source_child(["-m", "pyforge.doctor.sources", "burn-down-audit", "--json"], root)
    assert result.returncode in (0, 2), result.stdout[-2000:] + result.stderr[-2000:]
    return result.returncode, json.loads(result.stdout)


def _failed(findings: list[dict]) -> dict[str, dict]:
    return {f["evidence"]["path"]: f for f in findings if f["check"] == _CHECK and f["status"] == "fail"}


def _rel(name: str) -> str:
    return f"{_SPECS}/spec-{name}.md"


# ---------------------------------------------------------------------------------------------------------------
# The in-process cases: the module's helpers.
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("context", "expected"),
    [
        ([_PAGE], True),
        (["docs/dreams/pyforge-doctor.md", f"  {_PAGE}  "], True),
        (_PAGE, True),
        (["docs/how-to/run-and-understand-detectors.md"], False),
        (None, False),
        ([], False),
    ],
)
def test_a_spec_is_a_burn_down_story_when_its_context_lists_the_page(context: object, expected: bool) -> None:
    assert burn_down_audit._is_burn_down({"context": context}) is expected


def test_the_audit_section_runs_from_its_heading_to_the_next_level_two_heading() -> None:
    text = (
        "## Intent\n\nx\n\n## Audit\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n### Notes\n\ny\n\n## Spec Change Log\n\nz\n"
    )

    section = burn_down_audit._audit_section(text)

    assert section is not None
    assert "| 1 | 2 |" in section and "### Notes" in section and "Spec Change Log" not in section
    assert burn_down_audit._audit_section("## Intent\n\n## Auditing notes\n") is None


@pytest.mark.parametrize(
    ("section", "missing"),
    [
        (_COMPLETE, None),
        (_HEADER_ONLY, "no complete row"),
        (_PLACEHOLDERS, "no complete row"),
        ("prose only\n", "no table"),
        ("| a \\| b | c |\n|:---|---:|\n| x \\| y | z |\n", None),
        ("| a | b |\n| x | y |\n", "no table"),
    ],
)
def test_an_audit_section_needs_a_table_with_one_complete_row(section: str, missing: str | None) -> None:
    assert burn_down_audit._audit_missing(f"## Audit\n\n{section}\n## Next\n") == missing


def test_an_absent_audit_section_reads_as_no_section() -> None:
    assert burn_down_audit._audit_missing("## Intent\n\nx\n") == "no section"


@pytest.mark.parametrize("cell", ["", "  ", "-", "—", "TBD", "TODO", "tbd"])
def test_a_placeholder_cell_is_empty(cell: str) -> None:
    assert burn_down_audit._cell_empty(cell)


def test_a_filled_cell_is_not_empty() -> None:
    assert not burn_down_audit._cell_empty("Missed (no gate)")


def test_the_subject_is_every_tracked_story_spec(tmp_path: Path) -> None:
    root = _tree(tmp_path, {"1-a": _spec("done"), "2-b": _spec("draft")})
    folder = root.joinpath(*_SPECS.split("/"))
    (folder / "spec-3-untracked.md").write_text(_spec("done"), encoding="utf-8")
    (folder / "spec-pyforge-x").mkdir()
    (folder / "spec-pyforge-x" / "SPEC.md").write_text("# x\n", encoding="utf-8")
    _git(root, "add", str(folder / "spec-pyforge-x" / "SPEC.md"))

    assert burn_down_audit._story_specs(root) == (_rel("1-a"), _rel("2-b"))


def test_no_git_is_no_subject(tmp_path: Path) -> None:
    assert burn_down_audit._story_specs(tmp_path) == ()
