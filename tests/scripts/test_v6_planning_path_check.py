"""Steward Story 165.4 (STEWRD-CAP-197): the guard that names every reference to a v6 planning path.

Every fixture is a scratch git repository under ``tmp_path``; the one live test runs the guard on this checkout with
its baseline. The planted texts name v6 planning paths and harness-folder skill paths on purpose, so this file is a
baseline entry with its reason.
"""

from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import v6_planning_path_check as m

STATIONS = (
    "atlas",
    "doctor",
    "herald",
    "marshal",
    "mason",
    "scribe",
    "steward",
    "warden",
)
V6_STORE = "_bmad-output/" + "projects/pyforge-warden/" + "planning-artifacts"


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return done.stdout


def _repo(tmp_path: Path, files: dict[str, str], baseline: str = "") -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q")
    for rel, text in {**files, m.BASELINE_REL: baseline}.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    return root


def _run(
    root: Path, capsys: pytest.CaptureFixture[str], *extra: str
) -> tuple[int, list[str]]:
    code = m.main(["--root", str(root), *extra])
    return code, capsys.readouterr().out.splitlines()


PLANTED = {
    "literal path": (
        "scripts/reader.py",
        f'LEDGER = "{V6_STORE}/sprint-status-ledger.yaml"\n',
        1,
        "v6 store path",
    ),
    "f-string": (
        "scripts/reader.py",
        (
            'import sys\nslug = sys.argv[1]\nP = f"_bmad-output/projects/{slug}/'
            'planning-artifacts/epics.md"\n'
        ),
        3,
        "v6 store path",
    ),
    "format pattern": (
        "scripts/reader.py",
        'P = "_bmad-output/projects/{}/planning-artifacts".format("x")\n',
        1,
        "v6 store path",
    ),
    "python glob": (
        "scripts/reader.py",
        (
            'from pathlib import Path\n\nfor p in Path(".").glob('
            '"_bmad-output/projects/*/planning-artifacts/*.md"):\n    print(p)\n'
        ),
        3,
        "v6 store path",
    ),
    "workflow glob": (
        ".github/workflows/x.yml",
        (
            'on:\n  push:\n    paths:\n      - "_bmad-output/projects/*/'
            'planning-artifacts/**"\n'
        ),
        4,
        "v6 store path",
    ),
    "epics.md read": (
        "scripts/reader.py",
        (
            'from pathlib import Path\n\nroot = Path(".")\n'
            'text = (root / "epics.md").read_text()\n'
        ),
        4,
        "epics.md",
    ),
    "sprint-status task": (
        "pixi.toml",
        '[tasks.x]\ncmd = "python s.py sprint-status.yaml"\n',
        2,
        "sprint-status file",
    ),
    "store SPEC.md": (
        "tests/test_x.py",
        'P = "docs/governance/spec-pyforge-testing-charter/SPEC.md"\n',
        1,
        "store SPEC.md",
    ),
    "removed _bmad file": (
        ".agents/skills/bmad-agent-x/SKILL.md",
        "---\nname: x\n---\nRead `{project-root}/_bmad/bmm/config.yaml` first.\n",
        4,
        "removed _bmad/ file",
    ),
    "skill path written out": (
        "scripts/reader.py",
        'SKILL = ".claude/skills/pyforge-steward/SKILL.md"\n',
        1,
        "skill path under a harness folder",
    ),
    "skill path in a filter": (
        ".github/workflows/x.yml",
        "on:\n  pull_request:\n    paths:\n      - '.devin/skills/**'\n",
        4,
        "skill path under a harness folder",
    ),
    "harness parts joined by /": (
        "scripts/reader.py",
        (
            'from pathlib import Path\n\nROOT = Path(".")\n'
            'SKILLS = ROOT / ".claude" / "skills" / "pyforge-steward"\n'
        ),
        4,
        "skill path under a harness folder",
    ),
    "harness parts joined by a call": (
        "scripts/reader.py",
        'import os\n\nP = os.path.join(".devin", "skills")\n',
        3,
        "skill path under a harness folder",
    ),
    "harness parts in a list": (
        "scripts/reader.py",
        'PARTS = [".claude", "skills", "x"]\n',
        1,
        "skill path under a harness folder",
    ),
    "harness head built by Path, then joined by /": (
        "scripts/reader.py",
        'from pathlib import Path\n\nSKILLS = Path(".claude") / "skills"\n',
        3,
        "skill path under a harness folder",
    ),
    "harness head built by Path, then joinpath": (
        "scripts/reader.py",
        'from pathlib import Path\n\nSKILLS = Path(".claude").joinpath("skills", "x")\n',
        3,
        "skill path under a harness folder",
    ),
    "joinpath chained one part at a time": (
        "scripts/reader.py",
        (
            'from pathlib import Path\n\nSKILLS = Path(".devin").joinpath("skills")'
            '.joinpath("x")\n'
        ),
        3,
        "skill path under a harness folder",
    ),
    "joinpath on a name": (
        "scripts/reader.py",
        'def f(root):\n    return root.joinpath(".claude").joinpath("skills")\n',
        2,
        "skill path under a harness folder",
    ),
    "harness parts joined by +": (
        "scripts/reader.py",
        'P = ".claude" + "/skills/x"\n',
        1,
        "skill path under a harness folder",
    ),
    "harness parts joined by + in three pieces": (
        "scripts/reader.py",
        'P = ".devin" + "/" + "skills"\n',
        1,
        "skill path under a harness folder",
    ),
    "removed _bmad file built with Path": (
        "scripts/reader.py",
        'from pathlib import Path\n\nP = Path("_bmad") / "bmm"\n',
        3,
        "removed _bmad/ file",
    ),
    "epics.md spelled by +": (
        "scripts/reader.py",
        'NAME = "epics" + ".md"\n',
        1,
        "epics.md",
    ),
    "epics.md spelled by + in three pieces": (
        "scripts/reader.py",
        'NAME = "epic" + "s" + ".md"\n',
        1,
        "epics.md",
    ),
    "epics.md spelled by + inside a path": (
        "scripts/reader.py",
        (
            'from pathlib import Path\n\nroot = Path(".")\n'
            'text = (root / ("epics" + ".md")).read_text()\n'
        ),
        4,
        "epics.md",
    ),
    "store SPEC.md joined from parts": (
        "scripts/reader.py",
        'from pathlib import Path\n\nF = Path("fixtures")\nP = F / "spec-pyforge-x" / "SPEC.md"\n',
        4,
        "store SPEC.md",
    ),
    "store SPEC.md spelled by +": (
        "scripts/reader.py",
        'NAME = "spec-pyforge-x/" + "SPEC.md"\n',
        1,
        "store SPEC.md",
    ),
    "v6 store spelled by +": (
        "scripts/reader.py",
        'STORE = "planning" + "-artifacts"\n',
        1,
        "v6 store path",
    ),
    "v6 store spelled by + after a folder": (
        "scripts/reader.py",
        'STORE = "_bmad-output/projects/x/planning" + "-artifacts/epics-list"\n',
        1,
        "v6 store path",
    ),
    "sprint-status spelled by +": (
        "scripts/reader.py",
        'LEDGER = "sprint" + "-status.yaml"\n',
        1,
        "sprint-status file",
    ),
}


@pytest.mark.parametrize("case", sorted(PLANTED))
def test_a_planted_reference_exits_1_naming_file_and_line(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], case: str
) -> None:
    rel, text, line, kind = PLANTED[case]
    code, out = _run(_repo(tmp_path, {rel: text}), capsys)
    assert code == 1, out
    assert any(o.startswith(f"{rel}:{line}: {kind}:") for o in out), out


@pytest.mark.parametrize(
    "rel",
    [
        "archive/scripts/reader.py",
        "src/old/archive-v6/workflow.yml",
        "docs/dreams/pyforge-warden.md",
        "_bmad-output/x/.memlog.md",
        "docs/retros/story-12-retro-2026-11-01.md",
        "src/pkg/retros/epic-12.md",
        "src/pkg/CHANGELOG.md",
        ".steward/estate-refresh/2026-10-14.json",
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/initiative-pyforge-x.md",
    ],
)
def test_the_same_text_in_a_dated_record_exits_0(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str
) -> None:
    text = "".join(
        PLANTED[case][1]
        for case in ("literal path", "skill path written out", "removed _bmad file")
    )
    code, out = _run(_repo(tmp_path, {rel: text}), capsys)
    assert code == 0, out


@pytest.mark.parametrize(
    "text",
    [
        'from pathlib import Path\n\nA = Path(".claude") / "hooks"\nB = Path(".agents") / "skills" / "x"\n',
        'from pathlib import Path\n\nA = Path(".claude").joinpath("settings.json")\nB = Path(".agents").joinpath("skills")\n',
        'A = ".claude" + "/hooks/x"\nB = ".agents" + "/skills/x"\n',
        'A = ".claude"\nB = ", ".join(["a", "skills"])\nC = "skills"\n',
        'A = "epics" + ".txt"\nB = "planning" + "-notes"\nC = "sprint" + "-review"\n',
        'A = "epics" + "-md"\nB = "the epics" + "list.md"\nC = "sprint" + "-" + "review"\n',
    ],
)
def test_joined_parts_that_name_no_v6_path_exit_0(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], text: str
) -> None:
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 0, out


def test_a_reference_one_piece_holds_whole_is_named_on_that_piece_only(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = (
        "from pathlib import Path\n\nP = Path(\n"
        '    "_bmad-output/projects/x/planning-artifacts"\n)\nQ = (\n'
        '    "read "\n    + "planning-artifacts"\n)\n'
    )
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 1, out
    lines = sorted(
        int(o.split(":")[1]) for o in out if o.startswith("scripts/reader.py:")
    )
    assert lines == [4, 8], out


@pytest.mark.parametrize(
    "rel",
    [
        ".agents/memory/feedback/bmad-runs-cfe-retro.md",
        ".agents/skills/bmad-retrospective/references/retro-document.md",
        "docs/notes/a-station-retro.md",
        "docs/notes/retro.md",
    ],
)
def test_a_file_named_retro_outside_a_retros_folder_is_read(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], rel: str
) -> None:
    code, out = _run(
        _repo(tmp_path, {rel: f"Read {V6_STORE}/epics.md first.\n"}), capsys
    )
    assert code == 1, out
    assert any(o.startswith(f"{rel}:1: v6 store path:") for o in out), out


def test_a_python_comment_or_docstring_is_not_a_reference(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = (
        f'"""Read {V6_STORE}/epics.md and .claude/skills/x."""\n\n# {V6_STORE}\n\n\ndef f():\n'
        '    """.claude/skills/x and sprint-status.yaml."""\n    return 1\n'
    )
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 0, out


def test_tier_3_and_the_real_tree_are_not_references(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = (
        'T3 = "_bmad-output/projects/pyforge-steward/implementation-artifacts"\n'
        'SKILLS = ".agents/skills/pyforge-steward/SKILL.md"\nCFG = "_bmad/config.toml"\n'
        'SCRIPT = "_bmad/scripts/resolve_customization.py"\n'
    )
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 0, out


def test_a_baselined_file_exits_0_and_a_stale_entry_exits_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    rel, text, _, _ = PLANTED["literal path"]
    baseline = f'[lane.steward]\n"{rel}" = ""\n"scripts/clean.py" = ""\n"scripts/gone.py" = ""\n'
    root = _repo(tmp_path, {rel: text, "scripts/clean.py": "X = 1\n"}, baseline)
    code, out = _run(root, capsys)
    assert code == 1, out
    assert not any(o.startswith(f"{rel}:") for o in out), out
    assert any(
        o.startswith("baseline: scripts/clean.py: no longer names") for o in out
    ), out
    assert any(
        o.startswith("baseline: scripts/gone.py: no longer names") for o in out
    ), out
    (root / "scripts" / "clean.py").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "rm", "-q", "--cached", "--", "scripts/clean.py")
    assert _run(root, capsys)[0] == 1  # an untracked file is no entry's file


def test_prune_removes_only_stale_entries_and_keeps_reasons(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    rel, text, _, _ = PLANTED["literal path"]
    baseline = (
        "# header kept\n\n[lane.steward]\n"
        f'"{rel}" = "a reason"\n"scripts/clean.py" = ""\n\n[lane.scribe]\n"scripts/gone.py" = ""\n'
    )
    root = _repo(tmp_path, {rel: text, "scripts/clean.py": "X = 1\n"}, baseline)
    code, out = _run(root, capsys, "--prune")
    assert code == 0, out
    written = (root / m.BASELINE_REL).read_text(encoding="utf-8")
    assert written.startswith("# header kept\n")
    assert tomllib.loads(written) == {"lane": {"steward": {rel: "a reason"}}}
    assert _run(root, capsys)[0] == 0
    (root / "scripts" / "new.py").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    code, out = _run(root, capsys, "--prune")
    assert code == 1 and any(o.startswith("scripts/new.py:1: ") for o in out), out
    assert "scripts/new.py" not in (root / m.BASELINE_REL).read_text(encoding="utf-8")


def test_a_file_named_in_two_lanes_cannot_be_judged(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    baseline = '[lane.steward]\n"a.py" = ""\n[lane.scribe]\n"a.py" = ""\n'
    assert m.main(["--root", str(_repo(tmp_path, {"a.py": "X = 1\n"}, baseline))]) == 2


def test_each_removed_bmad_path_is_untracked() -> None:
    tracked = _git(REPO_ROOT, "ls-files", "_bmad").splitlines()
    back = [
        p
        for p in m.REMOVED_BMAD
        if any(t == p or t.startswith(p + "/") for t in tracked)
    ]
    assert not back, f"tracked again, so no longer a removed _bmad/ file: {back}"


#: The `_bmad/skf/` files the two Skill Forge applies deleted or moved out of their folder (`git log --no-renames
#: --diff-filter=D -- _bmad/skf`: 14 deleted on 2026-10-13 (3.0.0) and 2026-12-06 (12.0.0); the last three of the list
#: are the 12.0.0 apply's flattening of `references/sub/`, which git reports as a rename).
SKF_REMOVED = (
    "_bmad/skf/skf-audit-skill/references/step-doc-drift.md",
    "_bmad/skf/skf-brief-skill/references/headless-source-authority-detection.md",
    "_bmad/skf/skf-campaign/manifest.yaml",
    "_bmad/skf/skf-create-skill/assets/tessl-dismissal-rules.md",
    "_bmad/skf/skf-create-skill/references/ecosystem-check.md",
    "_bmad/skf/skf-drop-skill/references/headless-contract.md",
    "_bmad/skf/skf-export-skill/references/multi-skill-mode.md",
    "_bmad/skf/skf-export-skill/references/package.md",
    "_bmad/skf/skf-quick-skill/references/registry-resolution.md",
    "_bmad/skf/skf-update-skill/references/manual-section-rules.md",
    "_bmad/skf/skf-update-skill/references/merge-conflict-rules.md",
    "_bmad/skf/skf-update-skill/references/remote-source-resolution.md",
    "_bmad/skf/skf-update-skill/references/validate.md",
    "_bmad/skf/skf-verify-stack/references/coverage-patterns.md",
    "_bmad/skf/skf-create-skill/references/sub/ccc-discover.md",
    "_bmad/skf/skf-create-skill/references/sub/fetch-docs.md",
    "_bmad/skf/skf-create-skill/references/sub/fetch-temporal.md",
)


@pytest.mark.parametrize("path", SKF_REMOVED)
def test_a_reference_to_a_deleted_skf_file_is_named(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], path: str
) -> None:
    rel = ".agents/skills/bmad-agent-x/SKILL.md"
    text = f"---\nname: x\n---\nRead `{{project-root}}/{path}` first.\n"
    code, out = _run(_repo(tmp_path, {rel: text}), capsys)
    assert code == 1, out
    assert any(o.startswith(f"{rel}:4: removed _bmad/ file:") for o in out), out


def test_a_deleted_skf_file_built_with_path_is_named(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    text = (
        "from pathlib import Path\n\n"
        'P = Path("_bmad") / "skf" / "skf-update-skill" / "references" / "validate.md"\n'
    )
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 1, out
    assert any(
        o.startswith("scripts/reader.py:3: removed _bmad/ file:") for o in out
    ), out


def test_a_file_that_stays_in_the_skf_tree_is_not_a_removed_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The names above end at a file's end: a tracked sibling, or a name that only starts the same, stays unread."""
    text = (
        "Read `_bmad/skf/skf-update-skill/references/validate.md.bak`, "
        "`_bmad/skf/skf-update-skill/SKILL.md` and `_bmad/skf/module.yaml`.\n"
    )
    code, out = _run(_repo(tmp_path, {"docs/skf.md": text}), capsys)
    assert code == 0, out


def test_the_render_folders_ignore_file_is_not_a_removed_file(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """Untracked since 2026-08-21, but v7's setup writes `_bmad/render/.gitignore` into the ignored folder and
    `scripts/bmad_override_check.py` (RENDER_IGNORE) requires it: a reference to it is live, not stale."""
    text = 'RENDER_IGNORE = "_bmad/render/.gitignore"\n'
    code, out = _run(_repo(tmp_path, {"scripts/reader.py": text}), capsys)
    assert code == 0, out
    assert not any(p.startswith("_bmad/render") for p in m.REMOVED_BMAD)


def test_the_baseline_is_grouped_by_the_lane_that_owns_each_file() -> None:
    data = tomllib.loads((REPO_ROOT / m.BASELINE_REL).read_text(encoding="utf-8"))
    lanes = data["lane"]
    assert set(lanes) <= set(STATIONS), sorted(lanes)
    misplaced = []
    for lane, entries in lanes.items():
        for rel in entries:
            parts = rel.split("/")
            owner = None
            if (
                rel.startswith("src/shared/packages/pyforge-")
                and parts[3][len("pyforge-") :] in STATIONS
            ):
                owner = parts[3][len("pyforge-") :]
            elif parts[:2] == [".agents", "skills"] and len(parts) > 2:
                name = parts[2]
                for station in STATIONS:
                    if name in (f"pyforge-{station}", f"bmad-agent-{station}"):
                        owner = station
            if owner is not None and owner != lane:
                misplaced.append(f"{rel} sits in [lane.{lane}], owned by {owner}")
    assert not misplaced, misplaced


def test_the_detector_is_registered_with_a_task() -> None:
    assert m.DETECTOR == {"scope": "repo"}
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi["feature"]["guild-tasks"]["tasks"]
    assert (
        tasks["v6-planning-path-check"]["cmd"]
        == "python scripts/v6_planning_path_check.py"
    )


def test_the_guard_exits_0_with_its_baseline_on_this_checkout(
    capsys: pytest.CaptureFixture[str],
) -> None:
    code, out = _run(REPO_ROOT, capsys)
    assert code == 0, "\n".join(out[:40])


def empty_reasons(baseline: dict[str, object]) -> list[tuple[str, str]]:
    """Each ``(lane, path)`` whose baseline value is no written reason (empty or blank)."""
    lanes = baseline.get("lane", {})
    assert isinstance(lanes, dict)
    return [
        (lane, path)
        for lane, table in lanes.items()
        for path, reason in table.items()
        if not reason.strip()
    ]


def test_every_baseline_entry_carries_a_written_reason() -> None:
    """Steward Story 165.9 (STEWRD-CAP-199): the guard exits 0 with a baseline empty except entries with a written
    reason, each on one of the header's grounds, each reviewed in that Story."""
    data = tomllib.loads((REPO_ROOT / m.BASELINE_REL).read_text(encoding="utf-8"))
    missing = empty_reasons(data)
    assert missing == [], (
        f"{len(missing)} baseline entries carry no reason: {missing[:10]}"
    )


def test_an_entry_without_a_reason_is_named() -> None:
    baseline = {
        "lane": {
            "steward": {"a.md": "", "b.md": "  ", "c.md": "a statement about history"},
            "marshal": {"d.py": "\n"},
        }
    }
    assert empty_reasons(baseline) == [
        ("steward", "a.md"),
        ("steward", "b.md"),
        ("marshal", "d.py"),
    ]
