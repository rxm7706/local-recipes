"""Story 165.2 (STEWRD-CAP-196): ``steward upgrade prove-landed`` judges a v7 tree with the real checks.

The fixture is a committed repository laid as the estate is on v7 (``upgrade_testkit.v7_repo``, plus a ``bmad`` skill
whose two scripts stand in for v7's validator and renderer), with this repository's own lock check, override check
and ticket-tree script copied in, an override disposition table, and a ticket store of the nine initiatives built by
``pyforge.testing_kit.ticket_store``. Each test plants one thing (a lock entry that disagrees, an override whose render
halts, a plan for no ticket) and runs the command as the operator does.

No real loop home is touched: the loop-home root is overridden to a folder under ``tmp_path``
(``BMAD_LOOP_HOME_ROOT``), and marshal is a fake that lists eight parked homes there and fails the test if it is asked
anything else. ``tickets.py`` runs under this interpreter instead of ``uv``, so no test resolves a package.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from collections.abc import Sequence
from pathlib import Path

import pytest
from pyforge.core import planning_store, ticket_tree
from pyforge.core.process import ProcessResult
from pyforge.testing_kit.ticket_store import Entry, Epic, Initiative, Plan, build_store, install_tickets_script
from upgrade_testkit import (
    BMAD_METHOD,
    CURRENT_REF,
    CURRENT_SHA,
    REPO_ROOT,
    ROWS,
    _link,
    _module_set_text,
    git,
    isolate_git,
    layout_check,
    lock_entry,
    read_lock,
    v7_repo,
    write,
    write_lock,
)

from pyforge.steward import upgrade as upgrade_gate
from pyforge.steward.cli import EXIT_FAILED, EXIT_OK, main

# This module reads the live tree outside its package (the override check and the ticket-tree script it copies), so
# it runs in the station's live-tree half (Story 117.4, STEWRD-CAP-175).
pytestmark = pytest.mark.live_tree

OVERRIDE_CHECK = REPO_ROOT / "scripts" / "bmad_override_check.py"
PARKED_REASON = "the loop homes are parked: the fixture's reason"
HOMES = 8

# v7's validator and renderer, as the ``bmad`` skill carries them: the validator finds no error; the renderer halts on
# an override that says ``HALT-ME``, as v7's does on an override that names a step its workflow does not have.
RESOLVE_STUB = 'import json\nprint(json.dumps({"ok": True, "errors": []}))\n'
RENDER_STUB = """import sys
from pathlib import Path

args = sys.argv[1:]
root = Path(args[args.index("--project-root") + 1])
skill = Path(args[args.index("--skill") + 1])
override = root / "_bmad" / "custom" / f"{skill.name}.toml"
if override.is_file() and "HALT-ME" in override.read_text(encoding="utf-8"):
    print(f"HALT: {skill / 'workflow.md'}: the override names a step the workflow does not have")
    sys.exit(1)
"""
DISPOSITIONS = "".join(
    f'[[row]]\nid = "{name}-persona"\nsubject = "{name}"\nrule = "the estate\'s persona"\n'
    f'override = "_bmad/custom/{name}.toml"\nkey = "agent.persona"\n\n'
    for name in ("bmad-alpha", "bmad-beta")
)


class _ThisPython:
    """``pyforge.core.process.PosixProcess`` with the script run by this interpreter, which carries PyYAML: the default
    runner's argv as given, and the ``uv`` runner's ``uv run <script>`` with ``uv run`` replaced by it."""

    def run(self, argv: Sequence[str], *, cwd: Path, timeout_s: float | None = None) -> ProcessResult:
        command = [sys.executable, *argv[2:]] if list(argv[:2]) == ["uv", "run"] else list(argv)
        done = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False, timeout=timeout_s)
        return ProcessResult(returncode=done.returncode, stdout=done.stdout, stderr=done.stderr)


def _estate(root: Path) -> Path:
    """A committed v7 estate on which each row of the gate passes."""
    repo = v7_repo(root)
    rows = tuple(
        (name, repo_slug, path, ref, commit, (*skills, "bmad") if name == "core-tools" else skills)
        for name, repo_slug, path, ref, commit, skills in ROWS
    )
    write(
        repo,
        {
            ".agents/skills/bmad/SKILL.md": "# bmad\n",
            ".agents/skills/bmad/scripts/resolve_customization.py": RESOLVE_STUB,
            ".agents/skills/bmad/scripts/render_skill.py": RENDER_STUB,
            ".agents/skills/bmad-alpha/workflow.md": "# the alpha workflow\n",
            "docs/governance/bmad-module-set.toml": _module_set_text(rows),
            "docs/governance/bmad-override-dispositions.toml": DISPOSITIONS,
            "_bmad/render/.gitignore": "*\n",
        },
    )
    _link(repo, "bmad")
    check = layout_check(repo)
    write_lock(
        repo,
        {
            skill: lock_entry(check, repo, name=skill, repo=repo_slug, path=path, ref=ref, commit=commit)
            for _name, repo_slug, path, ref, commit, skills in rows
            for skill in skills
        },
    )
    shutil.copyfile(OVERRIDE_CHECK, repo / "scripts" / "bmad_override_check.py")
    build_store(
        repo,
        [
            Initiative(
                name,
                epics=(
                    Epic(1, "What moves BMAD", entries=(Entry(1, "Prove the move landed", plan=Plan("in-progress")),)),
                )
                if name == "steward"
                else (),
            )
            for name in planning_store.initiatives()
        ],
    )
    install_tickets_script(repo, REPO_ROOT)
    upgrade_gate.record_scripts_digests(repo)  # as the apply does once setup has laid them
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "a v7 estate the gate passes")
    return repo


def _tree(root: Path) -> dict[str, bytes]:
    out: dict[str, bytes] = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            out[rel] = b"-> " + os.readlink(path).encode()
        elif path.is_file():
            out[rel] = path.read_bytes()
        else:
            out[rel] = b"<folder>"
    return out


@pytest.fixture
def estate(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path]:
    """The estate and its eight parked loop homes, every one under ``tmp_path``."""
    isolate_git(monkeypatch)
    repo = _estate(tmp_path / "repo")
    loops = tmp_path / "loops"
    homes = []
    for n in range(HOMES):
        home = loops / f"pyforge-{n}"
        write(home, {".bmad-loop/policy.toml": "[limits]\n", "_bmad/_config/manifest.yaml": "installation: {}\n"})
        homes.append(home)
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loops))
    listing = {
        "command": "homes",
        "status": "ok",
        "verdict": "warn",
        "findings": [],
        "data": {
            "homes": [
                {
                    "slug": home.name,
                    "path": str(home),
                    "branch": f"loop/{home.name}",
                    "active_project": home.name,
                    "desynced": False,
                    "home_state": "parked",
                    "home_state_reason": PARKED_REASON,
                }
                for home in homes
            ]
        },
    }

    def marshal(argv, cwd):
        if list(argv) == ["marshal", "homes", "--format", "json"]:
            return subprocess.CompletedProcess(list(argv), 0, stdout=json.dumps(listing), stderr="")
        return pytest.fail(f"the gate ran {list(argv)!r}; nothing runs in a parked home")

    monkeypatch.setattr(upgrade_gate, "_run_marshal_command", marshal)
    monkeypatch.setattr(ticket_tree, "PosixProcess", _ThisPython)
    return repo, loops


def _prove_landed(repo: Path, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
    code = main(["upgrade", "prove-landed", "--repo-root", str(repo), "--no-init", "--skip-native-spot-checks"])
    captured = capsys.readouterr()
    return code, captured.out + captured.err


def _rows(text: str) -> dict[str, str]:
    """Each gate line's mark by its name: ``- [ok] skill-lock-check: …`` gives ``{"skill-lock-check": "ok"}``."""
    marks = {}
    for line in text.splitlines():
        if line.startswith("- [") and "] " in line:
            mark, rest = line[3:].split("] ", 1)
            marks[rest.split(": ", 1)[0]] = mark
    return marks


def test_the_gate_exits_0_on_a_v7_tree_with_every_home_parked_and_says_how_many(estate, capsys) -> None:
    repo, loops = estate
    before = _tree(loops)

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_OK, text
    marks = _rows(text)
    assert [marks[row] for row in (upgrade_gate.LOCK_ROW, upgrade_gate.OVERRIDE_ROW, upgrade_gate.STORE_ROW)] == [
        "ok",
        "ok",
        "ok",
    ], text
    assert [marks[f"loop-home:pyforge-{n}"] for n in range(HOMES)] == ["parked"] * HOMES
    assert "homes:    0/0 clean, 8 parked" in text
    assert "loop homes parked: 8 of 8" in text
    assert _tree(loops) == before


def test_a_planted_lock_mismatch_fails_the_lock_row(estate, capsys) -> None:
    repo, _loops = estate
    skills = read_lock(repo)
    skills["bmad-help"]["ref"] = "v7.2.0"
    write_lock(repo, skills)
    git(repo, "commit", "-q", "-am", "the lock disagrees with the module set")

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_FAILED, text
    marks = _rows(text)
    assert marks[upgrade_gate.LOCK_ROW] == "FAIL"
    assert marks[upgrade_gate.OVERRIDE_ROW] == marks[upgrade_gate.STORE_ROW] == "ok"
    assert "bmad-help" in next(line for line in text.splitlines() if f"] {upgrade_gate.LOCK_ROW}:" in line)


def test_a_planted_halting_render_fails_the_override_row(estate, capsys) -> None:
    repo, _loops = estate
    write(repo, {"_bmad/custom/bmad-alpha.toml": '[agent]\npersona = "HALT-ME"\n'})

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_FAILED, text
    marks = _rows(text)
    assert marks[upgrade_gate.OVERRIDE_ROW] == "FAIL"
    assert marks[upgrade_gate.LOCK_ROW] == marks[upgrade_gate.STORE_ROW] == "ok"
    line = next(line for line in text.splitlines() if f"] {upgrade_gate.OVERRIDE_ROW}:" in line)
    assert "render HALT" in line and "bmad-alpha/workflow.md" in line


def test_an_override_check_that_cannot_judge_fails_its_row(estate, capsys) -> None:
    """Exit 2 (here: no ``_bmad/render/.gitignore``, as on a tree setup has not run on) is no verdict, so no pass."""
    repo, _loops = estate
    (repo / "_bmad/render/.gitignore").unlink()

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_FAILED, text
    line = next(line for line in text.splitlines() if f"] {upgrade_gate.OVERRIDE_ROW}:" in line)
    assert line.startswith("- [FAIL]") and "could not run (exit 2)" in line and "_bmad/render/.gitignore" in line


def test_a_planted_store_problem_in_one_initiative_fails_the_store_row(estate, capsys) -> None:
    """A plan for no ticket: the steward initiative's status lists it as a problem, and the program's does not carry
    it, so the row asks each initiative."""
    repo, _loops = estate
    plans = sorted(planning_store.initiative_dir(repo, "steward").rglob("*-plan.md"))
    assert plans, "the fixture store has a plan"
    (plans[0].parent / "story-a-stray-plan.md").write_text(
        "---\ntitle: a stray plan\nticket: 99\nstatus: in-progress\n---\n\n# a stray plan\n", encoding="utf-8"
    )

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_FAILED, text
    marks = _rows(text)
    assert marks[upgrade_gate.STORE_ROW] == "FAIL"
    assert marks[upgrade_gate.LOCK_ROW] == marks[upgrade_gate.OVERRIDE_ROW] == "ok"
    line = next(line for line in text.splitlines() if f"] {upgrade_gate.STORE_ROW}:" in line)
    assert planning_store.initiative_dir(repo, "steward").name in line and "99" in line


def test_a_store_tickets_py_cannot_read_fails_the_store_row_naming_the_folder(estate, capsys) -> None:
    repo, _loops = estate
    breakdown = planning_store.initiative_dir(repo, "steward") / "tickets" / "tickets.toml"
    breakdown.write_text("[[epic]\nid = \n", encoding="utf-8")

    code, text = _prove_landed(repo, capsys)

    assert code == EXIT_FAILED, text
    line = next(line for line in text.splitlines() if f"] {upgrade_gate.STORE_ROW}:" in line)
    assert line.startswith("- [FAIL]") and "steward" in line


def test_the_fixture_lock_and_module_set_name_bmad_method_at_the_current_ref(estate) -> None:
    """The estate the gate passes is the v7 shape: BMAD-METHOD's rows at one pinned ref, and the lock at it."""
    repo, _loops = estate
    _install_ids, rows = upgrade_gate.read_module_set(repo)
    assert {(row.ref, row.commit) for row in rows if row.repo == BMAD_METHOD} == {(CURRENT_REF, CURRENT_SHA)}
    assert read_lock(repo)["bmad"]["ref"] == CURRENT_REF
