"""Story 100.5 — estate realize (AC2–AC4, faked subprocess only)."""

from __future__ import annotations

import json
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import pytest
import yaml
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

from pyforge.steward import estate_realize
from pyforge.steward.estate import ESTATE_FLAG_KEY
from pyforge.steward.estate_realize import (
    RealizeDeps,
    compute_realize_due_for_refresh,
    linked_worktree,
    packages_moved_in_journal,
    production_realize_deps,
    realize_due_packages,
    run_probe,
    run_realize,
    shlex_split,
)

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]

flag_provider = make_flag_provider_fixture()


def _deps(runner: RecordingRunner) -> RealizeDeps:
    return RealizeDeps(
        root=REPO_ROOT,
        runner=runner,
        flag_on=lambda: True,
        enforce_require=False,
        loop_homes=list,
    )


@dataclass
class FakeProc:
    args: list[str]
    returncode: int = 0
    stdout: str = ""
    stderr: str = ""


@dataclass
class RecordingRunner:
    calls: list[list[str]] = field(default_factory=list)
    responses: dict[str, FakeProc] = field(default_factory=dict)

    def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
        self.calls.append(list(argv))
        key = " ".join(argv)
        for prefix, proc in self.responses.items():
            if prefix in key:
                return FakeProc(argv, proc.returncode, proc.stdout, proc.stderr)
        return FakeProc(argv, 0, "", "")


def _journal_with_moves() -> dict:
    return {
        "moves": [
            {"package": "bmad-method", "from": "6.12.0", "to": "6.12.2", "feature": "*"},
            {"package": "bmad-loop", "from": "0.11.0", "to": "0.12.0", "feature": "*"},
            {"package": "caveman-installer", "from": "1", "to": "2", "feature": "*"},
            {"package": "pre-commit", "from": "1", "to": "2", "feature": "*"},
            {"package": "pixi", "from": "0.80", "to": "0.81", "feature": "*"},
        ]
    }


@flag_states("pyforge.steward.estate_refresh")
def test_realize_refuses_when_estate_refresh_off(tmp_path: Path, flag_provider: dict[str, bool]) -> None:
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    on = flag_provider["pyforge.steward.estate_refresh"]
    deps = RealizeDeps(
        root=REPO_ROOT,
        runner=runner,
        flag_on=lambda: on,
        enforce_require=False,
        loop_homes=list,
    )
    result = run_realize(deps, plan=True, yes=False, all_rows=False, journal_path=journal_path)
    if on:
        assert result.ok
    else:
        assert not result.ok
        assert ESTATE_FLAG_KEY in result.summary
        assert not runner.calls


def test_plan_writes_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, flag_provider) -> None:  # noqa: ARG001
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    result = run_realize(_deps(runner), plan=True, yes=False, all_rows=False, journal_path=journal_path)
    assert result.ok
    assert "bmad-method" in result.summary
    assert not any("upgrade" in " ".join(c) for c in runner.calls)


def test_operator_gate_skipped_without_yes(tmp_path: Path, flag_provider) -> None:  # noqa: ARG001
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    run_realize(_deps(runner), plan=False, yes=False, all_rows=False, journal_path=journal_path)
    assert not any("bmad-core" in " ".join(c) and "--apply" in c for c in runner.calls)
    doc = json.loads(journal_path.read_text())
    assert doc["realize"]["bmad-method"]["realize"] == "skipped-operator-gate"


def test_a_bare_realize_never_refreshes_a_real_loop_home(tmp_path: Path, flag_provider) -> None:  # noqa: ARG001
    # `marshal refresh --project <home>` fast-forwards, pushes loop/<slug> and syncs the Tier-3 feed in that home, so
    # bmad-loop's row sits behind the operator gate like the other rows that write outside the checkout.
    journal_path = tmp_path / "journal.json"
    moved = {"package": "bmad-loop", "from": "0.11.0", "to": "0.12.0", "feature": "*"}
    journal_path.write_text(json.dumps({"moves": [moved]}), encoding="utf-8")
    homes = [tmp_path / "loop-home-a", tmp_path / "loop-home-b"]
    for home in homes:
        home.mkdir()
    runner = RecordingRunner()
    deps = _deps(runner)
    deps.loop_homes = lambda: homes
    run_realize(deps, plan=False, yes=False, all_rows=False, journal_path=journal_path)
    assert [c for c in runner.calls if "marshal" in c and "refresh" in c] == []
    doc = json.loads(journal_path.read_text())
    assert doc["realize"]["bmad-loop"]["realize"] == "skipped-operator-gate"


def test_operator_gate_runs_with_yes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, flag_provider) -> None:  # noqa: ARG001
    monkeypatch.setattr(
        "pyforge.steward.estate_realize._locked_version", lambda *a, **k: "1.0"
    )  # no pin_policy_lib here
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    deps = _deps(runner)
    deps.root = _tree_with_the_lock_behind(tmp_path)  # a ref to move to: the real tree's lock is at the module set's
    run_realize(deps, plan=False, yes=True, all_rows=False, journal_path=journal_path)
    joined = [" ".join(c) for c in runner.calls]
    assert any("upgrade bmad-core --target" in s and "--apply" in s for s in joined)


def test_realize_argv_per_moved_class(tmp_path: Path, flag_provider) -> None:  # noqa: ARG001
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    deps = _deps(runner)
    deps.loop_homes = lambda: [Path("/tmp/loop-home-a")]
    run_realize(deps, plan=False, yes=True, all_rows=False, journal_path=journal_path)
    joined = " | ".join(" ".join(c) for c in runner.calls)
    assert "bump_pixi_version.py" in joined
    assert "pre-commit install" in joined
    assert "caveman-install --only claude --with-hooks" in joined
    assert "marshal refresh --project loop-home-a" in joined
    precommit = next(c for c in runner.calls if "pre-commit" in c and "install" in c)
    assert precommit[:6] == ["pixi", "run", "--frozen", "-x", "-e", "pyforge-guild"]


def test_probe_never_writes_on_realize_path(tmp_path: Path, flag_provider) -> None:  # noqa: ARG001
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    runner = RecordingRunner()
    run_realize(_deps(runner), plan=False, yes=False, all_rows=False, journal_path=journal_path)
    for argv in runner.calls:
        text = " ".join(argv).lower()
        if "pipeline-truth" in text or "seed check" in text:
            assert "install" not in text
            assert "apply" not in text


def test_manifest_stale_probe(tmp_path: Path) -> None:
    manifest_dir = tmp_path / "_bmad" / "_config"
    manifest_dir.mkdir(parents=True)
    manifest_dir.joinpath("manifest.yaml").write_text("installation:\n  version: 6.12.0\n", encoding="utf-8")
    row = {
        "env": "pyforge-guild",
        "probe": {
            "expect": "locked-version",
            "path": "_bmad/_config/manifest.yaml",
            "key": "installation.version",
        },
    }

    def fake_locked(root: Path, env: str, package: str, platform: str) -> str | None:
        return "6.12.2"

    monkeypatch = pytest.MonkeyPatch()
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", fake_locked)
    deps = RealizeDeps(root=tmp_path, runner=RecordingRunner(), flag_on=lambda: True)
    assert run_probe(deps, row, package="bmad-method") == "stale"
    monkeypatch.undo()


def test_kit_missing_probe() -> None:
    kit_json = json.dumps(
        {
            "verb": "check",
            "ok": False,
            "result": {
                "kit": [
                    {"item": "caveman-skill", "status": "ok"},
                    {"item": "ccr-store", "status": "ok"},
                    {"item": "codegraph-index", "status": "missing"},
                ]
            },
        }
    )
    runner = RecordingRunner(responses={"seed check": FakeProc([], 1, kit_json)})
    row = {"env": "pyforge-guild", "probe": {"expect": "kit-ok", "item": "codegraph-index"}}
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="codegraph") == "missing"


def test_pipeline_truth_stale_for_tea() -> None:
    payload = {
        "packages": [
            {
                "name": "bmad-method-test-architecture-enterprise",
                "installed": {"value": "ok"},
                "wired": {"value": "fail"},
            }
        ]
    }
    runner = RecordingRunner(responses={"pipeline-truth": FakeProc([], 0, json.dumps(payload))})
    row = {
        "env": "pyforge-guild",
        "probe": {
            "expect": "stage-ok",
            "stages": ["installed", "wired"],
            "member": "bmad-method-test-architecture-enterprise",
        },
    }
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="bmad-method-test-architecture-enterprise") == "stale"


def test_bmad_loop_version_live(monkeypatch: pytest.MonkeyPatch) -> None:
    runner = RecordingRunner(responses={"bmad-loop --version": FakeProc([], 0, "0.12.0\n")})
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "0.12.0")
    row = {
        "env": "pyforge-marshal",
        "probe": {"expect": "locked-version", "command": ["bmad-loop", "--version"]},
    }
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="bmad-loop") == "live"


def test_realize_refuses_when_flag_off(tmp_path: Path) -> None:
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    deps = RealizeDeps(root=REPO_ROOT, runner=RecordingRunner(), flag_on=lambda: False, enforce_require=False)
    result = run_realize(deps, plan=False, yes=False, all_rows=False, journal_path=journal_path)
    assert not result.ok
    assert ESTATE_FLAG_KEY in result.summary


def test_all_rows_plan_lists_register_packages() -> None:
    import yaml

    register = yaml.safe_load((REPO_ROOT / "docs/governance/realization-register.yaml").read_text(encoding="utf-8"))
    due = realize_due_packages({"moves": []}, register, all_rows=True)
    assert "bmad-method" in due


def test_packages_moved_ignores_unchanged_versions() -> None:
    assert packages_moved_in_journal({"moves": [{"package": "x", "from": "1", "to": "1"}]}) == set()


def test_realize_failed_step_marks_failed(tmp_path: Path) -> None:
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "pre-commit", "from": "1", "to": "2", "feature": "*"}]}),
        encoding="utf-8",
    )
    runner = RecordingRunner(responses={"pre-commit install": FakeProc([], 1, "", "fail")})
    run_realize(_deps(runner), plan=False, yes=True, all_rows=False, journal_path=journal_path)
    doc = json.loads(journal_path.read_text())
    assert doc["realize"]["pre-commit"]["realize"] == "failed"


def test_probe_locked_version_file_live(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    manifest_dir = tmp_path / "_bmad" / "_config"
    manifest_dir.mkdir(parents=True)
    manifest_dir.joinpath("manifest.yaml").write_text("installation:\n  version: 6.12.2\n", encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.2")
    row = {
        "env": "pyforge-guild",
        "probe": {
            "expect": "locked-version",
            "path": "_bmad/_config/manifest.yaml",
            "key": "installation.version",
        },
    }
    deps = RealizeDeps(root=tmp_path, runner=RecordingRunner(), flag_on=lambda: True)
    assert run_probe(deps, row, package="bmad-method") == "live"


def test_probe_exit_0_and_import() -> None:
    runner = RecordingRunner(responses={"echo ok": FakeProc([], 0, "", "")})
    exit_row = {"env": "pyforge-guild", "probe": {"expect": "exit-0", "command": ["echo", "ok"]}}
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, exit_row, package="pre-commit") == "live"
    import_row = {"env": "pyforge-guild", "probe": {"expect": "import-probe", "command": "import json"}}
    assert run_probe(deps, import_row, package="x") == "live"


def test_kit_ok_layer_off_counts_live() -> None:
    kit_json = json.dumps(
        {
            "verb": "check",
            "ok": True,
            "result": {"kit": [{"item": "caveman-skill", "status": "layer-off"}]},
        }
    )
    runner = RecordingRunner(responses={"seed check": FakeProc([], 0, kit_json)})
    row = {"env": "pyforge-guild", "probe": {"expect": "kit-ok", "item": "caveman-skill"}}
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="caveman-installer") == "live"


def test_stage_ok_all_green() -> None:
    payload = {
        "packages": [
            {
                "name": "bmad-method-test-architecture-enterprise",
                "installed": {"value": "ok"},
                "wired": {"value": "installed"},
            }
        ]
    }
    runner = RecordingRunner(responses={"pipeline-truth": FakeProc([], 0, json.dumps(payload))})
    row = {
        "env": "pyforge-guild",
        "probe": {
            "expect": "stage-ok",
            "stages": ["installed", "wired"],
            "member": "bmad-method-test-architecture-enterprise",
        },
    }
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="bmad-method-test-architecture-enterprise") == "live"


def test_bmad_preflight_and_suite_advance_hint(tmp_path: Path) -> None:
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "bmad-method", "from": "1", "to": "2", "feature": "*"}]}),
        encoding="utf-8",
    )
    module_payload = {
        "packages": [
            {
                "name": "bmad-method-test-architecture-enterprise",
                "installed": {"value": "fail"},
                "wired": {"value": "ok"},
            }
        ]
    }
    runner = RecordingRunner(
        responses={
            "upgrade bmad-core": FakeProc([], 0, "", ""),
            "pipeline-truth": FakeProc([], 0, json.dumps(module_payload)),
            "--fan-out": FakeProc([], 0, "[]", ""),
        }
    )
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True, enforce_require=False)
    run_realize(deps, plan=False, yes=True, all_rows=True, journal_path=journal_path)
    doc = json.loads(journal_path.read_text())
    assert "realize_preflight" in doc.get("bmad", {})
    assert "suite_advance" in doc["realize"].get("bmad-method-test-architecture-enterprise", {})


def test_compute_realize_due_for_refresh_empty_when_no_register(tmp_path: Path) -> None:
    assert compute_realize_due_for_refresh(tmp_path, [{"package": "bmad-method", "from": "1", "to": "2"}]) == []


def test_production_realize_deps_and_shlex() -> None:
    deps = production_realize_deps(REPO_ROOT)
    assert deps.root == REPO_ROOT
    assert shlex_split("pyforge steward estate realize") == ["pyforge", "steward", "estate", "realize"]


def test_command_probe_runs_inside_the_row_env(monkeypatch: pytest.MonkeyPatch) -> None:
    """The probe argv carries ``pixi run --frozen -e <env>`` (Story 100.7: osv-scanner crashed)."""
    runner = RecordingRunner(responses={"osv-scanner --version": FakeProc([], 0, "osv-scanner version: 2.3.8\n")})
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "2.3.8")
    row = {"env": "pyforge-warden", "probe": {"expect": "locked-version", "command": ["osv-scanner", "--version"]}}
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="osv-scanner") == "live"
    assert runner.calls[-1] == ["pixi", "run", "--as-is", "-x", "-e", "pyforge-warden", "osv-scanner", "--version"]


def test_command_probe_missing_binary_is_missing_not_a_crash() -> None:
    def runner(argv: list[str], cwd: Path) -> FakeProc:
        raise FileNotFoundError(argv[0])

    row = {"env": "pyforge-warden", "probe": {"expect": "locked-version", "command": ["osv-scanner", "--version"]}}
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    assert run_probe(deps, row, package="osv-scanner") == "missing"


def test_import_and_kit_probes_run_inside_the_row_env() -> None:
    runner = RecordingRunner()
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    row = {"env": "pyforge-foundry-full", "probe": {"expect": "import-probe", "command": "import httpx"}}
    assert run_probe(deps, row, package="httpx") == "live"
    assert runner.calls[-1] == [
        "pixi",
        "run",
        "--as-is",
        "-x",
        "-e",
        "pyforge-foundry-full",
        "python",
        "-c",
        "import httpx",
    ]
    kit_row = {"env": "pyforge-guild", "probe": {"expect": "kit-ok", "item": "ccr-store"}}
    run_probe(deps, kit_row, package="headroom-ai")
    assert runner.calls[-1][:6] == ["pixi", "run", "--as-is", "-x", "-e", "pyforge-guild"]
    assert runner.calls[-1][6:] == ["pyforge", "marshal", "seed", "check", "--json"]


def test_pre_commit_hooks_are_not_installed_from_a_linked_worktree(tmp_path: Path) -> None:
    """Hooks are shared by every checkout (Story 100.7 review: realize repointed them)."""
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "pre-commit", "from": "1", "to": "2", "feature": "*"}]}),
        encoding="utf-8",
    )
    runner = RecordingRunner()
    deps = _deps(runner)
    deps.in_linked_worktree = lambda: True
    run_realize(deps, plan=False, yes=True, all_rows=False, journal_path=journal_path)
    assert not any("pre-commit" in c and "install" in c for c in runner.calls)
    doc = json.loads(journal_path.read_text())
    assert doc["realize"]["pre-commit"]["realize"] == "skipped-worktree"


def test_linked_worktree_detection(tmp_path: Path) -> None:
    import subprocess

    main = tmp_path / "main"
    main.mkdir()
    subprocess.run(["git", "init", "-q", str(main)], check=True)
    subprocess.run(
        ["git", "-C", str(main), "commit", "-q", "--allow-empty", "-m", "x"],
        check=True,
        env={
            **__import__("os").environ,
            "GIT_AUTHOR_NAME": "t",
            "GIT_AUTHOR_EMAIL": "t@x",
            "GIT_COMMITTER_NAME": "t",
            "GIT_COMMITTER_EMAIL": "t@x",
        },
    )
    wt = tmp_path / "wt"
    subprocess.run(["git", "-C", str(main), "worktree", "add", "-q", str(wt)], check=True)
    assert linked_worktree(main) is False
    assert linked_worktree(wt) is True


def _module_set_ref(root: Path) -> str:
    """The module set's one ref for BMAD-METHOD, read here as Story 164.1's record gives it."""
    data = tomllib.loads((root / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    refs = {row["ref"] for row in data["source"] if row["repo"] == "bmad-code-org/BMAD-METHOD"}
    assert len(refs) == 1, refs
    return refs.pop()


def _tree_with_the_lock_behind(tmp_path: Path, *, lock_ref: str | None = "v7.0.0") -> Path:
    """A tree holding the real register and module set, whose lock holds BMAD-METHOD's skills at ``lock_ref`` (the
    module set's own ref when ``None``): the lock is behind the module set, so an apply has a ref to move to."""
    root = tmp_path / "behind"
    (root / "docs/governance").mkdir(parents=True)
    for name in ("realization-register.yaml", "bmad-module-set.toml"):
        (root / "docs/governance" / name).write_text(
            (REPO_ROOT / "docs/governance" / name).read_text(encoding="utf-8"), encoding="utf-8"
        )
    lock = json.loads((REPO_ROOT / "skills-lock.json").read_text(encoding="utf-8"))
    for entry in lock["skills"].values():
        if entry["source"] == "bmad-code-org/BMAD-METHOD" and lock_ref is not None:
            entry["ref"] = lock_ref
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    return root


def test_bmad_core_step_targets_the_module_sets_ref_never_the_conda_version(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.2 (restating Story 100.7): the register's bmad-method step and the pre-flight target the module set's
    ref for BMAD-METHOD, an upstream tag; the conda version the refresh locked names no upstream tag. The apply takes
    the v7 form: no ``--package-root``."""
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "bmad-method", "from": "7.2.0", "to": "7.2.1", "feature": "*"}]}),
        encoding="utf-8",
    )
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "7.2.1")
    runner = RecordingRunner()
    behind = RealizeDeps(
        root=_tree_with_the_lock_behind(tmp_path),
        runner=runner,
        flag_on=lambda: True,
        enforce_require=False,
        loop_homes=list,
    )
    run_realize(behind, plan=False, yes=True, all_rows=False, journal_path=journal_path)
    ref = _module_set_ref(REPO_ROOT)
    apply = next(c for c in runner.calls if "bmad-core" in c and "--apply" in c)
    assert apply[apply.index("pyforge") :] == ["pyforge", "steward", "upgrade", "bmad-core", "--target", ref, "--apply"]
    preflight = next(c for c in runner.calls if "bmad-core" in c and "--apply" not in c)
    assert preflight[-2:] == ["--target", ref]
    assert ref != "7.2.1"


def test_realize_reports_the_bmad_row_unchanged_and_runs_no_apply_when_the_ref_is_already_locked(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """DW-steward-165-2-2, operator ruling 2026-12-18 (dp): the register's step is the add form at the module set's ref,
    which the apply refuses as a zero diff when the lock already holds that ref; realize reports the row unchanged and
    runs neither the apply nor the prove-landed that judges one."""
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "bmad-method", "from": "7.2.0", "to": "7.2.1", "feature": "*"}]}),
        encoding="utf-8",
    )
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "7.2.1")
    for lock_ref in (None, "v7.0.0"):
        runner = RecordingRunner()
        deps = RealizeDeps(
            root=_tree_with_the_lock_behind(tmp_path / str(lock_ref), lock_ref=lock_ref),
            runner=runner,
            flag_on=lambda: True,
            enforce_require=False,
            loop_homes=list,
        )
        run_realize(deps, plan=False, yes=True, all_rows=False, journal_path=journal_path)
        applied = [c for c in runner.calls if "bmad-core" in c and "--apply" in c]
        landed = [c for c in runner.calls if "prove-landed" in c]
        state = json.loads(journal_path.read_text(encoding="utf-8"))["realize"]["bmad-method"]["realize"]
        if lock_ref is None:  # the lock holds the module set's ref: nothing to move
            assert (state, applied, landed) == ("unchanged", [], [])
        else:
            assert state == "ran" and len(applied) == 1 and len(landed) == 1


def test_a_module_set_with_no_one_bmad_ref_fails_the_step_and_names_why_in_the_preflight(tmp_path: Path) -> None:
    """A tree whose module set cannot be read (here: none) runs no apply: the step is ``failed``, never targeted at a
    conda version."""
    root = tmp_path / "repo"
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/realization-register.yaml").write_text(
        (REPO_ROOT / "docs/governance/realization-register.yaml").read_text(encoding="utf-8"), encoding="utf-8"
    )
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(
        json.dumps({"moves": [{"package": "bmad-method", "from": "7.2.0", "to": "7.2.1", "feature": "*"}]}),
        encoding="utf-8",
    )
    runner = RecordingRunner()
    deps = RealizeDeps(root=root, runner=runner, flag_on=lambda: True, enforce_require=False, loop_homes=list)
    run_realize(deps, plan=False, yes=True, all_rows=False, journal_path=journal_path)
    assert not [c for c in runner.calls if "bmad-core" in c]
    doc = json.loads(journal_path.read_text(encoding="utf-8"))
    assert doc["realize"]["bmad-method"]["realize"] == "failed"
    assert doc["bmad"]["realize_preflight"]["preflight_error"] == (
        "the module set pins no one ref for bmad-code-org/BMAD-METHOD"
    )


def test_realize_without_yes_prints_the_bmad_row_from_the_lock_and_the_module_set(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 165.2: ``estate realize`` without ``--yes`` prints the BMAD row, read from the lock and the module set, and
    exits as it does today: the operator-gated apply is skipped and the result is ok."""
    journal_path = tmp_path / "journal.json"
    journal_path.write_text(json.dumps(_journal_with_moves()), encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "7.2.1")
    runner = RecordingRunner()
    result = run_realize(_deps(runner), plan=False, yes=False, all_rows=False, journal_path=journal_path)

    assert result.ok
    ref = _module_set_ref(REPO_ROOT)
    lock = json.loads((REPO_ROOT / "skills-lock.json").read_text(encoding="utf-8"))["skills"]
    locked = {entry["ref"] for entry in lock.values() if entry["source"] == "bmad-code-org/BMAD-METHOD"}
    assert len(locked) == 1
    row = result.details["bmad"]
    assert (row["conda_locked"], row["module_set_ref"], row["skills_locked"]) == ("7.2.1", ref, locked.pop())
    line = result.summary.splitlines()[1]
    assert line.startswith(f"bmad-method: conda locked 7.2.1 (pyforge-guild); module set {ref} at ")
    assert line.endswith(f"; skills-lock {row['skills_locked']}")
    assert json.loads(journal_path.read_text())["realize"]["bmad-method"]["realize"] == "skipped-operator-gate"
    assert not any("--apply" in c for c in runner.calls)


def test_the_bmad_probe_reads_the_core_tools_record(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 165.2: v7 writes no ``_bmad/_config/manifest.yaml``; the register's bmad-method probe reads ``[bmod]
    version`` of the core-tools skill's ``bmod.toml`` and compares it with the locked conda version."""
    row = yaml.safe_load((REPO_ROOT / "docs/governance/realization-register.yaml").read_text(encoding="utf-8"))
    bmad = next(r for r in row["rows"] if r["package"] == "bmad-method")
    assert bmad["probe"] == {
        "expect": "locked-version",
        "path": ".agents/skills/bmod-core-tools/bmod.toml",
        "key": "bmod.version",
    }
    record = tmp_path / ".agents/skills/bmod-core-tools/bmod.toml"
    deps = RealizeDeps(root=tmp_path, runner=RecordingRunner(), flag_on=lambda: True)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "7.2.1")
    assert run_probe(deps, bmad, package="bmad-method") == "missing"
    record.parent.mkdir(parents=True)
    record.write_text('[bmod]\ncode = "core-tools"\nversion = "7.2.1"\n', encoding="utf-8")
    assert run_probe(deps, bmad, package="bmad-method") == "live"
    record.write_text('[bmod]\ncode = "core-tools"\nversion = "7.2.0"\n', encoding="utf-8")
    assert run_probe(deps, bmad, package="bmad-method") == "stale"


@pytest.mark.parametrize(
    ("name", "content"),
    [
        (".agents/skills/bmod-core-tools/bmod.toml", b'[bmod\nversion = "7.2.1"\n'),
        (".agents/skills/bmod-core-tools/bmod.toml", b'[bmod]\nversion = "caf\xe9"\n'),
        ("_bmad/_config/manifest.yaml", b"installation: [not a mapping\n"),
    ],
    ids=["toml-that-does-not-parse", "toml-that-is-not-utf-8", "yaml-that-does-not-parse"],
)
def test_a_record_that_does_not_parse_is_a_missing_probe_not_a_crash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, name: str, content: bytes
) -> None:
    """DW-steward-165-2-5: the version file the probe reads can be unreadable text; the probe reports it `missing`."""
    record = tmp_path / name
    record.parent.mkdir(parents=True)
    record.write_bytes(content)
    deps = RealizeDeps(root=tmp_path, runner=RecordingRunner(), flag_on=lambda: True)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "7.2.1")
    row = {"env": "pyforge-guild", "probe": {"expect": "locked-version", "path": name, "key": "bmod.version"}}

    assert run_probe(deps, row, package="bmad-method") == "missing"


def test_stage_probe_reads_each_cell_ok_not_its_value() -> None:
    """pipeline-truth's installed cell holds a version and its wired cell present/runnable/n/a;
    the verdict is the cell's `ok` (Story 100.7: every suite member read stale)."""
    payload = {
        "packages": [
            {
                "name": "bmad-method-test-architecture-enterprise",
                "installed": {"value": "1.27.2", "ok": True, "detail": None},
                "wired": {"value": "runnable", "ok": True, "detail": None},
            },
            {
                "name": "mybmad-dashboard",
                "installed": {"value": None, "ok": False, "detail": "not installed"},
                "wired": {"value": "runnable", "ok": True, "detail": None},
            },
        ]
    }
    runner = RecordingRunner(responses={"pipeline-truth": FakeProc([], 0, json.dumps(payload))})
    deps = RealizeDeps(root=REPO_ROOT, runner=runner, flag_on=lambda: True)
    live = {
        "env": "pyforge-guild",
        "probe": {"expect": "stage-ok", "member": "bmad-method-test-architecture-enterprise"},
    }
    stale = {"env": "pyforge-guild", "probe": {"expect": "stage-ok", "member": "mybmad-dashboard"}}
    assert run_probe(deps, live, package="bmad-method-test-architecture-enterprise") == "live"
    assert run_probe(deps, stale, package="mybmad-dashboard") == "stale"


def test_the_c_loader_reads_the_lockfile_to_the_document_the_python_loader_reads() -> None:
    """Story 117.14: the lockfile is parsed by PyYAML's C safe loader where libyaml is built in; it must read the
    live ``pixi.lock`` to the very document ``yaml.safe_load`` reads, so no probe sees another locked version."""
    text = (REPO_ROOT / "pixi.lock").read_text(encoding="utf-8")
    assert yaml.load(text, Loader=estate_realize._SAFE_LOADER) == yaml.safe_load(text)  # noqa: S506 -- a safe loader


def test_the_lockfile_is_parsed_once_per_file_state_and_read_again_when_it_changes(tmp_path: Path) -> None:
    """Story 117.14: one parse serves every row of a realize run; an edited lockfile is never served from the cache."""
    lock = tmp_path / "pixi.lock"
    lock.write_text("version: 6\n", encoding="utf-8")
    first = estate_realize._lock_document(lock)
    assert first == {"version": 6}
    assert estate_realize._lock_document(lock) is first
    lock.write_text("version: 7\nenvironments: {}\n", encoding="utf-8")
    assert estate_realize._lock_document(lock) == {"version": 7, "environments": {}}
