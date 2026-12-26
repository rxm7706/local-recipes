"""Marshal Story 139.9 (MARSHL-CAP-310): marshal's build-session rules are overrides and gates.

Under v7 the build skill is installed from a pinned source, at its real folder under ``.agents/skills/`` (operator
rulings 2026-12-07 (aa): 'All seven' and (bd): 'One real tree for everything'), so each rule marshal adds to a build
session is an entry of a tracked override. Marshal Story 141.1 (MARSHL-CAP-313): the build skill is
``bmad-agent-dev`` in auto mode, the one BMAD v7.3.0 builds with and a dispatch launches, and its override is
``_bmad/custom/bmad-agent-dev.toml``. These tests render the skill with the root's own
``_bmad/scripts/render_skill.py`` and the tracked overrides, as an unattended session's ``SKILL.md`` command does, and
hold the printed session to every rule: output compression runs before the session routes its request, the
structure-graph fact, the retrieval step, each of the five facts, the line a review ends with and the form of a
problem the build leaves. On a fixture copy
with one override removed the same check exits 1 naming that override. The check is
``tests/_support/build_session_render.py``; it reads the rendered workflow and never a file of the installed skill.

The module reads the repository's ``_bmad/`` and ``.agents/skills/``, so it is ``live_tree``. The live tree's render
snapshot lands under ``_bmad/render/``, which git ignores.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from types import ModuleType

import pytest

from pyforge.marshal.core.dispatch_harness_done import last_review_verdict, malformed_verdict_line

pytestmark = pytest.mark.live_tree

_SUPPORT_FILE = Path(__file__).resolve().parents[1] / "_support" / "build_session_render.py"


def _support() -> ModuleType:
    """``tests/_support`` is not a package on ``sys.path``; load the check by path, once per process."""
    name = "pyforge_marshal_tests_support_build_session_render"
    loaded = sys.modules.get(name)
    if loaded is not None:
        return loaded
    spec = importlib.util.spec_from_file_location(name, _SUPPORT_FILE)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {_SUPPORT_FILE}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    assert module.MODULE_NAME == name
    return module


def _repo_root() -> Path:
    # the repository root is found when a test reads it, never at import (Story 116.2)
    return Path(__file__).resolve().parents[6]


def _fixture_copy(root: Path, into: Path) -> Path:
    """The root's ``_bmad/`` (without its render snapshots) and the build skill's real folder, copied."""
    copy = into / "repo"
    shutil.copytree(root / "_bmad", copy / "_bmad", ignore=shutil.ignore_patterns("render"))
    skill = _support().SKILL
    shutil.copytree(root / ".agents" / "skills" / skill, copy / ".agents" / "skills" / skill)
    return copy


def _remove_entry(copy: Path, key: str, marker: str) -> str:
    """Remove the one override entry of ``key`` that starts with ``marker`` from the copy; return the removed line."""
    override = copy / _support().OVERRIDE
    lines = override.read_text(encoding="utf-8").splitlines(keepends=True)
    hits = [line for line in lines if line.lstrip().startswith(f'"{marker}')]
    assert len(hits) == 1, f"the override holds {len(hits)} entries starting {marker!r}"
    override.write_text("".join(line for line in lines if line is not hits[0]), encoding="utf-8")
    table, _, name = key.partition(".")
    entries = tomllib.loads(override.read_text(encoding="utf-8"))[table][name]
    assert not any(entry.startswith(marker) for entry in entries)
    return hits[0]


def _run_check(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(_SUPPORT_FILE), "--project-root", str(root)],
        capture_output=True,
        text=True,
        check=False,
        timeout=600,
    )


def test_the_rendered_session_holds_every_rule_marshal_adds() -> None:
    """The live tree: ``.agents/skills/bmad-agent-dev`` rendered in auto mode with the tracked overrides holds each
    rule, each in the part of the workflow that shows its key's entries, and the compression step before the session
    routes its request under ``## Dispatch``; the ``BUILD`` entry sends it to the rendered ``build.md``."""
    check = _support()
    session = check.render_session(_repo_root())
    assert check.findings(session) == []
    for rule in check.RULES:
        section = session.section(rule.key)
        assert any(line.startswith(f"- {rule.marker}") for line in section.splitlines()), rule.name
    text = session.text
    assert text.index(f"- {check.COMPRESSION.marker}") < text.index(f"## {check.DISPATCH}\n")
    assert session.first_step.startswith("# Build\n")
    assert check.SKILL == "bmad-agent-dev" and check.AUTO_MODE == "workflow.interactive=false"
    assert "Autonomous mode: skip greetings and interactive prompts." in session.workflow
    assert [rule.name for rule in check.FIVE_FACTS] == [
        "the front door",
        "the session close",
        "flag governance",
        "the preserve before a revert",
        "frontmatter keys once",
    ]


def test_the_five_facts_keep_their_key_in_the_words_this_skill_needs() -> None:
    """The five facts are ``persistent_facts`` entries of the tracked override. This skill has no ``intent_gap``,
    ``bad_plan`` or ``bad_spec`` revert, so the preserve fact covers any revert or discard of the run; the frontmatter
    rule names the result file and the plan; and the front door is ``marshal factory dispatch``."""
    check = _support()
    facts = check.render_session(_repo_root()).section(check.FACTS)
    for retired in ("bad_spec", "bad_plan", "intent_gap"):
        assert retired not in facts, retired
    assert "Before you revert or discard a change of this run" in facts
    assert "marshal preserve tag --producer build" in facts
    assert "each frontmatter key of the result file, or of the existing plan this run updates, appears once" in facts
    assert "`marshal factory dispatch`" in facts


def test_the_verdict_lines_a_session_is_told_to_write_are_the_ones_the_land_gate_reads() -> None:
    """Marshal Story 142.1 (MARSHL-CAP-314): the fact quotes two lines, and marshal's gate reads each as a verdict and
    neither as a malformed one. It says the line ends the section, which headings open one, and how the malformed line
    that refuses the file begins."""
    check = _support()
    facts = check.render_session(_repo_root()).section(check.FACTS)
    (fact,) = [line for line in facts.splitlines() if line.startswith(f"- {check.REVIEW_VERDICT.marker}")]
    told = re.findall(r"`(- Verdict: [^`]+)`", fact)
    assert [last_review_verdict(f"## Review\n\n{line}\n") for line in told] == [
        ("## Review: Verdict: PASS", False),
        ("## Review: Verdict: FAIL", True),
    ]
    assert [malformed_verdict_line(f"## Review\n\n{line}\n") for line in told] == [None, None]
    assert "end the file's `## Review` section with one line that is exactly" in fact
    assert "Write nothing below it in that section" in fact
    assert [last_review_verdict(f"## Review\n\n{line}\n- Two findings.\n") for line in told] == [None, None]
    assert "level-2 heading holds the word `review`, `re-review` or `rereview`, or the plural of one" in fact
    for word in ("review", "re-review", "rereview", "reviews", "re-reviews", "rereviews"):
        assert last_review_verdict(f"## {word}\n\n{told[0]}\n") == (f"## {word}: Verdict: PASS", False)
    assert "Begin no other line of a review section with the word `verdict` and a colon, in any letter case" in fact
    assert malformed_verdict_line("## Review\n\n- **verdict**: a third wording\n") == "- **verdict**: a third wording"


def test_the_one_follow_up_rule_is_no_override_entry() -> None:
    """The rule that a ``built`` or ``done`` plan goes back for at most one follow-up review is marshal's relaunch gate's
    alone (``core/dispatch_harness_done.py``): no activation entry of the rendered session carries it."""
    check = _support()
    session = check.render_session(_repo_root())
    for key in check.SECTION_LEADS:
        assert check.FOLLOWUP_FLAG not in session.section(key), key


def test_an_unchanged_fixture_copy_exits_0(tmp_path: Path) -> None:
    """The fixture copy as copied holds every rule: the check exits 0 and prints no finding."""
    result = _run_check(_fixture_copy(_repo_root(), tmp_path))
    assert (result.returncode, result.stdout) == (0, ""), result.stdout + result.stderr


@pytest.mark.parametrize(
    "rule_name",
    [
        "output compression",
        "structure-graph navigation",
        "planning-graph retrieval",
        "the front door",
        "the session close",
        "flag governance",
        "the preserve before a revert",
        "frontmatter keys once",
        "the review verdict line",
        "the follow-up items",
    ],
)
def test_a_fixture_copy_with_one_override_removed_exits_1_naming_it(rule_name: str, tmp_path: Path) -> None:
    """On a fixture copy with one override entry removed the check exits 1, and its one finding names the override
    file, the key and the rule."""
    check = _support()
    rule = next(rule for rule in check.RULES if rule.name == rule_name)
    copy = _fixture_copy(_repo_root(), tmp_path)
    _remove_entry(copy, rule.key, rule.marker)
    result = _run_check(copy)
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        f"FINDING {check.OVERRIDE}: {rule.key}: {rule.name} is missing from the rendered workflow"
    ]


def test_a_fixture_copy_whose_render_halts_could_not_run(tmp_path: Path) -> None:
    """A render that halts is a could-not-run (exit 2), never a clean pass or a finding."""
    copy = _fixture_copy(_repo_root(), tmp_path)
    (copy / _support().OVERRIDE).write_text('[workflow]\ncommit = "sideways"\n', encoding="utf-8")
    result = _run_check(copy)
    assert result.returncode == 2, result.stdout + result.stderr
    assert result.stdout.startswith("COULD-NOT-RUN render_skill.py exited 1: HALT:")


def test_marshal_s_code_names_no_file_or_key_the_build_skill_lacks() -> None:
    """The Story's And: ``git grep -n -e compile-epic-context -e declared_low_risk -e spec-template`` over marshal's
    ``src`` prints nothing; this reads the package's own source, every ``.py`` file of it."""
    source = Path(__file__).resolve().parents[2] / "src"
    words = ("compile-epic-context", "declared_low_risk", "spec-template")
    hits = [
        f"{path.relative_to(source).as_posix()}:{number}: {word}"
        for path in sorted(source.rglob("*"))
        if path.is_file() and path.suffix in (".py", ".json", ".toml", ".md")
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
        for word in words
        if word in line
    ]
    assert hits == []
