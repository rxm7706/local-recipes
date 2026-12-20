"""Marshal Story 139.9 (MARSHL-CAP-310): marshal's tests read the build session v7's ``render_skill.py``
prints, never a file of the installed build skill.

Under v7 ``bmad-build-auto`` is installed from a pinned source, so marshal edits none of its files. Each rule marshal
adds to a build session is an entry of the tracked override ``_bmad/custom/bmad-build-auto.toml`` (``RULES`` below:
output compression runs before the intent check, the structure graph is the first place to look for code,
planning-graph retrieval runs before step 1, and the five facts) or a gate in marshal's own code: the one follow-up
review of a ``built`` or ``done`` plan is the relaunch gate's alone (``core/dispatch_harness_done.py``), and the review
weight reads the plan's ``risk`` (``core/spec_low_risk.py``).

``render_session`` runs the root's ``_bmad/scripts/render_skill.py`` on the root's ``.agents/skills/bmad-build-auto``
with the root's overrides, the command the skill's ``SKILL.md`` gives a session (run with this interpreter: ``uv run``
would fetch ``jinja2``), and returns the session's text in reading order: the printed workflow, then the rendered step
file it sends the session to first. ``findings`` names each rule the text lacks by its override file and key.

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

OVERRIDE = "_bmad/custom/bmad-build-auto.toml"
PREPEND = "workflow.activation_steps_prepend"
FACTS = "workflow.persistent_facts"
APPEND = "workflow.activation_steps_append"
#: The printed workflow's activation section that shows each override key's entries, by its heading.
SECTION_HEADINGS = {
    PREPEND: "Execute Prepend Steps",
    FACTS: "Load Persistent Facts",
    APPEND: "Execute Append Steps",
}
INTENT_CHECK = "Intent check"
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
#: The five facts the override carried before v7, each kept under its key: ``bad_spec`` is written ``bad_plan``, the
#: frontmatter rule names the plan and the front door is ``marshal factory dispatch``.
FIVE_FACTS = (
    Rule("the front door", FACTS, "Default execution path: `marshal factory dispatch`"),
    Rule("the session close", FACTS, "Session-close ritual, every harness: `scribe capture`"),
    Rule("flag governance", FACTS, "Feature-flag governance (Builder)"),
    Rule("the preserve before a revert", FACTS, "Before any `intent_gap` or `bad_plan` revert"),
    Rule("frontmatter keys once", FACTS, "Plan frontmatter (Story 96.1)"),
)
RULES = (COMPRESSION, STRUCTURE_GRAPH, RETRIEVAL, *FIVE_FACTS)

_HEADING = re.compile(r"^#{1,3} ", re.MULTILINE)
_FIRST_STEP = re.compile(r"^## First Workflow Step\s*$.*?Read fully and follow: `([^`]+)`", re.MULTILINE | re.DOTALL)


class CouldNotRun(Exception):
    """The render halted, or its output has lost the shape this check reads."""


@dataclass(frozen=True)
class Session:
    """A rendered build session: the printed workflow, the rendered step file it sends the session to first, and the
    snapshot folder that file sits in (every file the session may be sent to)."""

    workflow: str
    first_step: str
    snapshot: Path

    @property
    def text(self) -> str:
        """The session's text in reading order."""
        return f"{self.workflow}\n{self.first_step}"

    def section(self, key: str) -> str:
        """The printed workflow's activation section that shows ``key``'s entries."""
        heading = re.search(rf"^### Step \d+: {re.escape(SECTION_HEADINGS[key])}\s*$", self.workflow, re.MULTILINE)
        if heading is None:
            raise CouldNotRun(f"the printed workflow has no `### Step n: {SECTION_HEADINGS[key]}` section")
        rest = self.workflow[heading.end() :]
        following = _HEADING.search(rest)
        return rest[: following.start()] if following else rest

    def rendered_markdown(self) -> dict[str, str]:
        """Every Markdown file of the rendered snapshot, by its path inside the snapshot."""
        return {
            path.relative_to(self.snapshot).as_posix(): path.read_text(encoding="utf-8")
            for path in sorted(self.snapshot.rglob("*.md"))
        }


def render_session(root: Path) -> Session:
    """Render ``bmad-build-auto`` at ``root`` as a session does, and read the first step file the workflow names."""
    script = root / "_bmad" / "scripts" / "render_skill.py"
    skill = root / ".agents" / "skills" / "bmad-build-auto"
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
        raise CouldNotRun("the printed workflow names no first step file under `## First Workflow Step`")
    first_step_file = Path(found.group(1))
    try:
        first_step = first_step_file.read_text(encoding="utf-8")
    except OSError as exc:
        raise CouldNotRun(f"the first step file the workflow names cannot be read: {exc}") from exc
    return Session(result.stdout, first_step, first_step_file.parent)


def _names(section: str, rule: Rule) -> bool:
    return any(line.startswith(f"- {rule.marker}") for line in section.splitlines())


def findings(session: Session) -> list[str]:
    """One line per rule the session lacks, each naming the override file and key that carries the rule."""
    found: list[str] = []
    for rule in RULES:
        if not _names(session.section(rule.key), rule):
            found.append(f"{OVERRIDE}: {rule.key}: {rule.name} is missing from the rendered workflow")
    text = session.text
    intent = re.search(rf"^#+ {re.escape(INTENT_CHECK)}\b", text, re.MULTILINE)
    if intent is None:
        raise CouldNotRun(f"the rendered session has no `{INTENT_CHECK}` heading")
    compression = text.find(f"- {COMPRESSION.marker}")
    if compression != -1 and compression > intent.start():
        found.append(f"{OVERRIDE}: {COMPRESSION.key}: {COMPRESSION.name} does not run before `{INTENT_CHECK}`")
    for key in SECTION_HEADINGS:
        if FOLLOWUP_FLAG in session.section(key):
            found.append(
                f"{OVERRIDE}: {key}: an entry carries the one-follow-up rule ({FOLLOWUP_FLAG}), which is marshal's "
                "relaunch gate's alone"
            )
    return found


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check a rendered bmad-build-auto session for marshal's rules.")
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
