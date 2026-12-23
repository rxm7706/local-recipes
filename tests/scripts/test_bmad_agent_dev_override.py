"""steward Story 170.3 (STEWRD-CAP-210): the team's build settings reach ``bmad-agent-dev``.

BMAD v7.3.0 builds through ``bmad-agent-dev`` (Amelia); ``bmad-build`` and ``bmad-build-auto`` are deprecated aliases
that read their own overrides, and the estate carries neither since steward Story 170.5. Amelia reads none of those
overrides, so each setting the team wrote for the two Build skills is restated in ``_bmad/custom/bmad-agent-dev.toml`` under the key v7.3.0 declares for it: the activation steps
and the session facts under ``[agent]``, the commit behaviour and the two review lenses under ``[workflow]``.

Each case renders the installed skill with this checkout's ``_bmad/scripts/render_skill.py`` and the tracked
overrides, the command the skill's ``SKILL.md`` gives a session, with ``workflow.interactive=false`` (auto mode, the
form ``marshal factory dispatch`` launches), and reads the printed workflow and the files of its render snapshot. It
never reads a file of the installed skill. The snapshot lands under ``_bmad/render/``, which git ignores.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

# render_skill.py needs jinja2, which pyforge-ci (stdlib-only) does not carry: this file runs in scripts-lib-test.
pytest.importorskip("jinja2")

ROOT = Path(__file__).resolve().parents[2]
OVERRIDE = ROOT / "_bmad" / "custom" / "bmad-agent-dev.toml"
TABLE = ROOT / "docs" / "governance" / "bmad-override-dispositions.toml"

#: The words each session fact starts with, in the order the override lists them.
FACTS = (
    "Default execution path: `marshal factory dispatch`",
    "Session-close ritual, every harness: `scribe capture`",
    "Feature-flag governance (Builder)",
    "Before you revert or discard a change of this run",
    "Result-file and plan frontmatter (Story 96.1)",
    "Structure-graph navigation (marshal Story 28.33)",
)
COMPRESSION = "Output compression (marshal Story 28.30)"
RETRIEVAL = "Planning-graph retrieval (marshal Story 28.9)"
LENSES = ("Requirement arrow trace:", "Feature-flag mandate:")
_SNAPSHOT = re.compile(r"`([^`]+/_bmad/render/bmad-agent-dev/[^`]+)/references/build\.md`")


def _render(*sets: str) -> tuple[str, Path]:
    """The workflow ``render_skill.py`` prints for ``bmad-agent-dev`` in auto mode, and its snapshot folder."""
    command = [
        sys.executable,
        str(ROOT / "_bmad" / "scripts" / "render_skill.py"),
        "--project-root",
        str(ROOT),
        "--skill",
        str(ROOT / ".agents" / "skills" / "bmad-agent-dev"),
        "--require-version",
        "2",
        "--set",
        "workflow.interactive=false",
    ]
    for item in sets:
        command += ["--set", item]
    environment = {name: value for name, value in os.environ.items() if name != "PYTHONSAFEPATH"}
    done = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, text=True, check=False, timeout=300)
    assert done.returncode == 0, done.stdout[-2000:] + done.stderr[-2000:]
    found = _SNAPSHOT.search(done.stdout)
    assert found is not None, "the printed workflow names no rendered references/build.md"
    return done.stdout, Path(found.group(1))


@pytest.fixture(scope="module")
def session() -> tuple[str, Path]:
    return _render()


def _bullets(workflow: str) -> list[str]:
    return [line[2:] for line in workflow.splitlines() if line.startswith("- ")]


def test_the_auto_session_carries_each_of_the_six_facts(session: tuple[str, Path]) -> None:
    workflow, _snapshot = session
    bullets = _bullets(workflow)
    missing = [fact for fact in FACTS if not any(bullet.startswith(fact) for bullet in bullets)]
    assert missing == [], missing


def test_compression_runs_first_and_retrieval_runs_before_the_dispatch(session: tuple[str, Path]) -> None:
    workflow, _snapshot = session
    compression, facts = workflow.find(f"- {COMPRESSION}"), workflow.find(f"- {FACTS[0]}")
    retrieval, dispatch = workflow.find(f"- {RETRIEVAL}"), workflow.find("\n## Dispatch")
    assert -1 not in (compression, facts, retrieval, dispatch), (compression, facts, retrieval, dispatch)
    assert workflow.find("Run first in order:") < compression < facts < retrieval < dispatch


def test_the_recipe_principles_name_recipe_work(session: tuple[str, Path]) -> None:
    """Amelia builds every Story now, so a principle written for conda-forge recipes must say so: an unscoped one
    tells a PyForge code build that it is done when ``submit_pr(dry_run=True)`` passes."""
    workflow, _snapshot = session
    start, end = workflow.find("**Principles:**"), workflow.find("Run first in order:")
    assert -1 < start < end
    principles = _bullets(workflow[start:end])
    assert len(principles) == 3, principles
    assert all(line.startswith("For conda-forge recipe work") for line in principles), principles


def test_the_team_states_its_commit_value_and_the_session_commits_without_a_push(session: tuple[str, Path]) -> None:
    _workflow, snapshot = session
    assert tomllib.loads(OVERRIDE.read_text(encoding="utf-8"))["workflow"]["commit"] == "local"
    finalize = (snapshot / "references" / "finalize.md").read_text(encoding="utf-8")
    assert "commit locally without pushing" in finalize


@pytest.mark.parametrize("reference", ["review-two-pass.md", "review-high-protocol.md"])
def test_each_review_reference_carries_the_two_team_lenses(session: tuple[str, Path], reference: str) -> None:
    _workflow, snapshot = session
    text = (snapshot / "references" / reference).read_text(encoding="utf-8")
    assert "## Project checks" in text, reference
    missing = [lens for lens in LENSES if f"- {lens}" not in text]
    assert missing == [], (reference, missing)


def test_the_factory_contract_is_rendered_for_an_auto_session(session: tuple[str, Path]) -> None:
    """What marshal reads back: the status written to the result file or the existing plan, and the machine summary."""
    _workflow, snapshot = session
    contract = (snapshot / "references" / "factory-contract.md").read_text(encoding="utf-8")
    assert "`<stem>-result.md` or the existing `*-plan.md`" in contract
    assert '"status": "ready-for-dev | built | blocked"' in contract


def test_every_key_of_the_override_has_a_disposition_row() -> None:
    data = tomllib.loads(OVERRIDE.read_text(encoding="utf-8"))
    keys = {f"{table}.{key}" for table in ("agent", "workflow") for key in data.get(table, {})}
    rows = tomllib.loads(TABLE.read_text(encoding="utf-8"))["row"]
    named = {row["key"] for row in rows if row.get("override") == "_bmad/custom/bmad-agent-dev.toml"}
    assert keys == named, sorted(keys ^ named)
    assert keys == {
        "agent.principles",
        "agent.activation_steps_prepend",
        "agent.activation_steps_append",
        "agent.persistent_facts",
        "workflow.commit",
        "workflow.extra_review_lenses",
    }
