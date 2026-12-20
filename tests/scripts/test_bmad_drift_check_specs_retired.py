"""The retired ``--specs`` mode of scripts/bmad_drift_check.py (marshal Story 76.1).

``CHNSTN-CAP-11`` retires the legacy ``docs/specs/`` intake
tier, so the drift script's ``--specs`` report (each intake spec's status and
whether ``CLAUDE.md`` indexes it) goes with it. The flag must now be rejected
as an unrecognised argument, and the modes that stay must keep working.

Harness style matches test_bmad_loop_baseline_drift_check.py: importlib-load
the script by path. Only the read-only modes are exercised in-process; ``--fix``
and ``--write-baseline`` mutate the project tree and are not run here, except
``--write-baseline`` on a store the testing kit builds.

Marshal Story 139.15: the modes run on a kit-built store (``REPO_ROOT`` pointed at
it); the script finds marshal's initiative and the baseline through
``pyforge.core.planning_store``, reads the conda-forge-expert skill under
``.agents/skills/`` (operator ruling 2026-12-07 (bd)), and keeps its exit codes.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.core import planning_store  # tests/scripts/conftest.py puts pyforge-core on sys.path
from pyforge.testing_kit import ticket_store as kit

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = REPO_ROOT / "scripts" / "bmad_drift_check.py"
# The keys `--json` / `--groundtruth` printed before Story 76.1, pinned as a literal so a
# dropped or renamed fact reds here (the values are live and are deliberately not pinned; a
# new fact added later does not red it).
GROUND_TRUTH_KEYS = [
    "skill_version",
    "schema_version",
    "mcp_tools",
    "atlas_phases",
    "gotcha_max",
    "pixi_envs",
    "recipes_churny",
]


def _load_script():
    spec = importlib.util.spec_from_file_location(
        "bmad_drift_check_under_test", SCRIPT_PATH
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules["bmad_drift_check_under_test"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture
def kit_root(tmp_path):
    """A store the testing kit builds, holding marshal's initiative, with the script pointed at it."""
    kit.build_store(tmp_path, [kit.Initiative("marshal")])
    mod = _load_script()
    mod.REPO_ROOT = tmp_path
    return tmp_path, mod


def test_specs_flag_is_rejected_as_unrecognised(capsys):
    mod = _load_script()
    with pytest.raises(SystemExit) as exc:
        mod.main(["--specs"])
    assert exc.value.code == 2
    err = capsys.readouterr().err
    assert "unrecognized arguments" in err
    assert "--specs" in err


def test_specs_flag_exits_2_from_the_command_line():
    proc = subprocess.run(
        [sys.executable, str(SCRIPT_PATH), "--specs"],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        check=False,
    )
    assert proc.returncode == 2
    assert "unrecognized arguments: --specs" in proc.stderr
    assert proc.stdout == ""


def test_specs_mode_leaves_no_code_behind():
    mod = _load_script()
    assert not hasattr(mod, "cmd_specs")
    assert not hasattr(mod, "DOCS_SPECS")
    assert not hasattr(mod, "frontmatter_status")


@pytest.mark.parametrize("flag", ["--json", "--groundtruth"])
def test_ground_truth_modes_still_print_the_pinned_json_shape(flag, capsys, kit_root):
    _root, mod = kit_root
    assert mod.main([flag]) == 0
    out = capsys.readouterr().out
    printed = json.loads(out)
    assert set(GROUND_TRUTH_KEYS) <= set(printed)
    assert set(printed["recipes_churny"]) == {"dirs", "recipe_yaml", "meta_yaml"}
    assert out == json.dumps(printed, indent=2) + "\n"


def test_bare_run_still_points_at_doctor_and_lists_only_live_modes(capsys, kit_root):
    _root, mod = kit_root
    assert mod.main([]) == 2
    err = capsys.readouterr().err
    assert "python -m pyforge.doctor.sources bmad-drift" in err
    assert "--specs" not in err
    for live in ("--json", "--groundtruth", "--fix", "--write-baseline"):
        assert live in err


def test_ground_truth_reads_the_skill_under_agents_skills(capsys, kit_root):
    """Ruling (bd): every skill is a real folder under ``.agents/skills/``; a copy under
    ``.claude/skills/`` is a decoy the check never reads."""
    root, mod = kit_root
    real = root / ".agents" / "skills" / "conda-forge-expert"
    decoy = root / ".claude" / "skills" / "conda-forge-expert"
    for folder, version, gotcha, schema, phases in ((real, "9.8.7", 42, 31, 3), (decoy, "1.2.3", 7, 2, 1)):
        folder.mkdir(parents=True)
        (folder / "CHANGELOG.md").write_text(f"## **v{version}**\n", encoding="utf-8")
        (folder / "SKILL.md").write_text(f"### G{gotcha} a gotcha\n", encoding="utf-8")
        # DW-marshal-139-15-4: the skill's atlas script is read from the real folder too, never the decoy's.
        rows = "".join(f'    ("{chr(65 + n)}", "phase"),\n' for n in range(phases))
        (folder / "scripts").mkdir()
        (folder / "scripts" / "conda_forge_atlas.py").write_text(
            f"SCHEMA_VERSION = {schema}\nPHASES = [\n{rows}]\n", encoding="utf-8"
        )
    assert mod.main(["--json"]) == 0
    printed = json.loads(capsys.readouterr().out)
    assert (printed["skill_version"], printed["gotcha_max"]) == ("9.8.7", 42)
    assert (printed["schema_version"], printed["atlas_phases"]) == (31, 3)


@pytest.mark.parametrize("flags", [["--json"], ["--write-baseline"], []])
def test_a_tree_with_no_store_has_nothing_to_do(flags, tmp_path, capsys):
    """No initiative for marshal (a tree the conversion has not reached): every mode says so,
    naming the folder the resolver gives, writes nothing and exits 0, as it did for a missing
    project folder."""
    mod = _load_script()
    mod.REPO_ROOT = tmp_path
    assert mod.main(flags) == 0
    out, err = capsys.readouterr()
    assert out == ""
    assert f"BMAD project not found at {planning_store.initiative_dir(tmp_path, 'marshal')}" in err
    assert list(tmp_path.iterdir()) == []


def test_write_baseline_stamps_the_baseline_beside_the_tier3_folder(capsys, kit_root):
    """``--write-baseline`` writes the fingerprint where Doctor's ``check_baseline`` reads it: the
    station's project folder, which holds the Tier-3 folder ``execution_dir`` names. It writes
    nothing into the initiative folder."""
    root, mod = kit_root
    initiative = planning_store.initiative_dir(root, "marshal")
    before = sorted(p.relative_to(root) for p in initiative.rglob("*"))
    assert mod.main(["--write-baseline"]) == 0
    baseline = planning_store.execution_dir(root, "marshal").parent / ".sync-baseline.json"
    stamped = json.loads(baseline.read_text(encoding="utf-8"))
    assert set(mod.FINGERPRINT_KEYS) | {"git_head"} == set(stamped)
    assert sorted(p.relative_to(root) for p in initiative.rglob("*")) == before
    assert capsys.readouterr().out.startswith("baseline written: .sync-baseline.json @ git ")
