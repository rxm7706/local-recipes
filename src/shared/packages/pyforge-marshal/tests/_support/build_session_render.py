"""Marshal Story 139.9 (MARSHL-CAP-310): marshal's tests read the build session v7's ``render_skill.py``
prints, never a file of the installed build skill.

Marshal Story 141.1 (MARSHL-CAP-313): the build session is ``bmad-agent-dev`` in auto mode, the skill BMAD v7.3.0
builds with and the one a dispatch launches. It is installed from a pinned source, so marshal edits none of its files.
Each rule marshal adds to a build session is an entry of the tracked override ``_bmad/custom/bmad-agent-dev.toml``
(``RULES`` below: output compression runs first, the structure graph is the first place to look for code,
planning-graph retrieval runs before the session routes its request, the five facts, the line a review ends with, and
the form of a problem the build leaves) or a gate in marshal's own code: the one follow-up review of a ``built`` or ``done`` plan is the relaunch gate's alone
(``core/dispatch_harness_done.py``), and the review weight reads the plan's ``risk`` (``core/spec_low_risk.py``).
Until Story 141.1 this file rendered the v7.2.1 build skill, which v7.3.0 keeps as a deprecated alias.

``render_session`` runs the root's ``_bmad/scripts/render_skill.py`` on the root's ``.agents/skills/bmad-agent-dev``
with the root's overrides and ``workflow.interactive=false``, the command the skill's ``SKILL.md`` gives an unattended
session (run with this interpreter: ``uv run`` would fetch ``jinja2``), and returns the session's text in reading
order: the printed workflow, then the rendered file its ``BUILD`` entry sends the session to. ``findings`` names each
rule the text lacks by its override file and key.

As a script, ``python build_session_render.py --project-root <root>`` prints one ``FINDING`` line per finding and
exits 1, exits 0 when the session holds every rule, and exits 2 (``COULD-NOT-RUN``) when the render halts or the
printed workflow has lost the shape read here.

``tests/_support`` is not a package on ``sys.path``; a test loads this file by path under ``MODULE_NAME``. It reads the
repository's ``_bmad/`` and ``.agents/skills/``, so it carries the ``live_tree`` marker itself: a test loads it by path,
never by import, and steward's trigger-map meta-test places a helper nothing imports by its own marker.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

MODULE_NAME = "pyforge_marshal_tests_support_build_session_render"

SKILL = "bmad-agent-dev"
OVERRIDE = f"_bmad/custom/{SKILL}.toml"
#: The setting the skill's ``SKILL.md`` gives for an unattended run, which is how a dispatch launches it.
AUTO_MODE = "workflow.interactive=false"
PREPEND = "agent.activation_steps_prepend"
FACTS = "agent.persistent_facts"
APPEND = "agent.activation_steps_append"
#: The words that open the part of the printed workflow showing each override key's entries.
SECTION_LEADS = {
    PREPEND: "Run first in order:",
    FACTS: "Session facts (",
    APPEND: "Then run in order:",
}
#: The heading under which the printed workflow routes the session's request; every activation entry runs before it.
DISPATCH = "Dispatch"
FOLLOWUP_FLAG = "followup_review_recommended"
RENDER_TIMEOUT_S = 300


@dataclass(frozen=True)
class Rule:
    """One rule marshal adds to a build session: its name, the override key that carries it, and the words its
    rendered entry starts with."""

    name: str
    key: str
    marker: str


COMPRESSION = Rule("output compression", PREPEND, "Output compression (marshal Story 28.30)")
STRUCTURE_GRAPH = Rule("structure-graph navigation", FACTS, "Structure-graph navigation (marshal Story 28.33)")
RETRIEVAL = Rule("planning-graph retrieval", APPEND, "Planning-graph retrieval (marshal Story 28.9)")
#: The five facts the override carried before v7, each kept under its key. Two are reworded for this skill (steward
#: Story 170.3): it has no ``intent_gap`` or ``bad_plan`` revert, so the preserve fact covers any revert or discard of
#: the run; and it writes a result file for a ticket with no plan, so the frontmatter fact names both files.
FIVE_FACTS = (
    Rule("the front door", FACTS, "Default execution path: `marshal factory dispatch`"),
    Rule("the session close", FACTS, "Session-close ritual, every harness: `scribe capture`"),
    Rule("flag governance", FACTS, "Feature-flag governance (Builder)"),
    Rule("the preserve before a revert", FACTS, "Before you revert or discard a change of this run"),
    Rule("frontmatter keys once", FACTS, "Result-file and plan frontmatter (Story 96.1)"),
)
#: Marshal Story 142.1 (MARSHL-CAP-314): v7.3.0 gives a review's verdict no words, so the override gives the one line
#: marshal's land gate reads (``core/dispatch_harness_done.py``, ``last_review_verdict``).
REVIEW_VERDICT = Rule("the review verdict line", FACTS, "Review verdict line (marshal Story 142.1, MARSHL-CAP-314)")
#: Marshal Story 142.2 (MARSHL-REQ-269): v7.3.0 tells a build to put a problem it leaves in the result and gives it no
#: form, so the override gives the one the deferred-work intake reads.
FOLLOW_UPS = Rule("the follow-up items", FACTS, "Follow-up items (marshal Story 142.2, MARSHL-REQ-269)")
RULES = (COMPRESSION, STRUCTURE_GRAPH, RETRIEVAL, *FIVE_FACTS, REVIEW_VERDICT, FOLLOW_UPS)

#: A part of the printed workflow ends at the next heading or at the words that open another part.
_PART_END = re.compile(
    "|".join(["^#{1,3} ", *(f"^{re.escape(lead)}" for lead in SECTION_LEADS.values())]), re.MULTILINE
)
_FIRST_STEP = re.compile(r"^- `BUILD`: .*Read `([^`]+/references/build\.md)` fully and follow it\.$", re.MULTILINE)


class CouldNotRun(Exception):
    """The render halted, or its output has lost the shape this check reads."""


@dataclass(frozen=True)
class Session:
    """A rendered build session: the printed workflow, the rendered file its ``BUILD`` entry sends the session to, and
    the snapshot folder the session's rendered files sit in (every file the session may be sent to)."""

    workflow: str
    first_step: str
    snapshot: Path

    @property
    def text(self) -> str:
        """The session's text in reading order."""
        return f"{self.workflow}\n{self.first_step}"

    def section(self, key: str) -> str:
        """The part of the printed workflow that shows ``key``'s entries; empty when the key has none, since the
        workflow then prints no such part."""
        lead = re.search(rf"^{re.escape(SECTION_LEADS[key])}.*$", self.workflow, re.MULTILINE)
        if lead is None:
            return ""
        rest = self.workflow[lead.end() :]
        following = _PART_END.search(rest)
        return rest[: following.start()] if following else rest

    def rendered_markdown(self) -> dict[str, str]:
        """Every Markdown file of the rendered snapshot, by its path inside the snapshot."""
        return {
            path.relative_to(self.snapshot).as_posix(): path.read_text(encoding="utf-8")
            for path in sorted(self.snapshot.rglob("*.md"))
        }


def render_session(root: Path) -> Session:
    """Render ``bmad-agent-dev`` at ``root`` as an unattended session does, and read the file its ``BUILD`` entry
    names."""
    script = root / "_bmad" / "scripts" / "render_skill.py"
    skill = root / ".agents" / "skills" / SKILL
    environment = {name: value for name, value in os.environ.items() if name != "PYTHONSAFEPATH"}
    command = [
        sys.executable,
        str(script),
        "--project-root",
        str(root),
        "--skill",
        str(skill),
        "--require-version",
        "2",
        "--set",
        AUTO_MODE,
    ]
    try:
        result = subprocess.run(
            command, cwd=root, env=environment, capture_output=True, text=True, check=False, timeout=RENDER_TIMEOUT_S
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CouldNotRun(f"render_skill.py did not run: {exc}") from exc
    if result.returncode != 0:
        said = (result.stdout or result.stderr).strip().splitlines()
        raise CouldNotRun(f"render_skill.py exited {result.returncode}: {said[-1] if said else '(no output)'}")
    found = _FIRST_STEP.search(result.stdout)
    if found is None:
        raise CouldNotRun("the printed workflow's `BUILD` entry names no rendered `references/build.md`")
    first_step_file = Path(found.group(1))
    try:
        first_step = first_step_file.read_text(encoding="utf-8")
    except OSError as exc:
        raise CouldNotRun(f"the file the workflow's `BUILD` entry names cannot be read: {exc}") from exc
    # The render's snapshot folder holds the skill's `references/`, where the named file sits.
    return Session(result.stdout, first_step, first_step_file.parent.parent)


def _names(section: str, rule: Rule) -> bool:
    return any(line.startswith(f"- {rule.marker}") for line in section.splitlines())


def findings(session: Session) -> list[str]:
    """One line per rule the session lacks, each naming the override file and key that carries the rule."""
    found: list[str] = []
    for rule in RULES:
        if not _names(session.section(rule.key), rule):
            found.append(f"{OVERRIDE}: {rule.key}: {rule.name} is missing from the rendered workflow")
    text = session.text
    dispatch = re.search(rf"^## {re.escape(DISPATCH)}\s*$", text, re.MULTILINE)
    if dispatch is None:
        raise CouldNotRun(f"the rendered session has no `## {DISPATCH}` heading")
    compression = text.find(f"- {COMPRESSION.marker}")
    if compression != -1 and compression > dispatch.start():
        found.append(f"{OVERRIDE}: {COMPRESSION.key}: {COMPRESSION.name} does not run before `## {DISPATCH}`")
    for key in SECTION_LEADS:
        if FOLLOWUP_FLAG in session.section(key):
            found.append(
                f"{OVERRIDE}: {key}: an entry carries the one-follow-up rule ({FOLLOWUP_FLAG}), which is marshal's "
                "relaunch gate's alone"
            )
    return found


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a rendered bmad-agent-dev session for marshal's rules.")
    parser.add_argument("--project-root", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        lines = findings(render_session(args.project_root.resolve()))
    except CouldNotRun as exc:
        print(f"COULD-NOT-RUN {exc}")
        return 2
    for line in lines:
        print(f"FINDING {line}")
    return 1 if lines else 0


if __name__ == "__main__":
    raise SystemExit(main())
