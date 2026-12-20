"""Story 100.4 — estate verify (AC1–AC6; faked git/pixi only)."""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path

import jsonschema
import pytest
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit.flags import flag_states

flag_provider = make_flag_provider_fixture()

from pyforge.steward.estate import (
    ESTATE_FLAG_KEY,
    SCHEMA_RESOURCE,
    _journal_portable,
    _journal_text,
    _journal_word,
)
from pyforge.steward.estate_verify import (
    DEFAULT_TIER,
    GUILD_SIZE_BOUND_MIB,
    VerifyDeps,
    run_verify,
)
from pyforge.steward.preflight import SCRATCH_DIR_PREFIX
from pyforge.steward.preflight_ci import LaneVerdict, Selection

FIXTURE_PIXI = """
[project]
name = "estate-verify-fixture"

[environments]
pyforge-guild = ["guild"]
pyforge-core = ["core"]
pyforge-testing-kit = ["kit"]
pyforge-atlas = ["atlas"]
pyforge-doctor = ["doctor"]
pyforge-herald = ["herald"]
pyforge-marshal = ["marshal"]
pyforge-mason = ["mason"]
pyforge-scribe = ["scribe"]
pyforge-steward = ["steward"]
pyforge-warden = ["warden"]
platform-ci-test = ["platform"]
pyforge-foundry-full = ["full", "cfe-tasks"]
dbgpt-sidecar = { features = ["sidecar"], platforms = ["linux-64"] }
osx = { features = ["osx"], platforms = ["osx-arm64-min"] }
cfe = ["cfe", "cfe-tasks"]
local-recipes = ["recipes"]

[feature.cfe-tasks.tasks.verify-env]
cmd = "echo verify-env"

[feature.guild-tasks.tasks.pr-preflight-lanes]
depends-on = ["lint-types", "guild-container"]

[feature.guild-tasks.tasks.lint-types]
cmd = "echo lint-types"

[feature.guild-tasks.tasks.guild-container]
cmd = "echo guild-container"
"""


@dataclass
class FakeProc:
    args: list[str]
    returncode: int = 0
    stdout: str = ""
    stderr: str = ""


@dataclass
class RecordingRunner:
    root: Path | None = None
    calls: list[tuple[list[str], Path]] = field(default_factory=list)
    responses: dict[str, FakeProc] = field(default_factory=dict)
    du_mb: int = 512

    def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
        self.calls.append((list(argv), cwd))
        key = " ".join(argv)
        if argv[:2] == ["du", "-sm"]:
            return FakeProc(argv, 0, f"{self.du_mb}\t.\n", "")
        for prefix, proc in self.responses.items():
            if prefix in key:
                return FakeProc(argv, proc.returncode, proc.stdout, proc.stderr)
        if argv[:4] == ["git", "worktree", "add", "--detach"]:
            wt = Path(argv[4])
            wt.mkdir(parents=True, exist_ok=True)
            if self.root is not None:
                for rel in ("pixi.toml", "pixi.lock"):
                    shutil.copy2(self.root / rel, wt / rel)
                for sub in ("_bmad", "scripts", "docs"):
                    src = self.root / sub
                    if src.is_dir():
                        shutil.copytree(src, wt / sub, dirs_exist_ok=True)
            return FakeProc(argv, 0, "", "")
        if argv[:3] == ["git", "worktree", "remove"]:
            return FakeProc(argv, 0, "", "")
        if argv[:3] == ["pixi", "lock", "--check"]:
            return FakeProc(argv, 0, "", "")
        if argv[:3] == ["pixi", "install", "--frozen"]:
            meta = cwd / ".pixi" / "envs" / argv[4] / "conda-meta"
            meta.mkdir(parents=True, exist_ok=True)
            (meta / "history").write_text("", encoding="utf-8")
            return FakeProc(argv, 0, "", "")
        if argv[:3] == ["pixi", "run", "--frozen"]:
            return FakeProc(argv, 0, "", "")
        if "pin_policy_check.py" in key and "--fan-out" in key:
            return FakeProc(argv, 0, "[]", "")
        return FakeProc(argv, 0, "", "")


def _fixture_root(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "pixi.toml").write_text(FIXTURE_PIXI, encoding="utf-8")
    (root / "pixi.lock").write_text("version: 6\n", encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "docs/governance").mkdir(parents=True)
    (root / "docs/governance/realization-register.yaml").write_text(
        "version: 1\nrows:\n"
        "  - package: bmad-method\n    env: pyforge-guild\n    class: installer-tree\n"
        "    probe:\n      expect: locked-version\n      path: _bmad/_config/manifest.yaml\n"
        "      key: installation.version\n    test: [bmad-drift-check]\n",
        encoding="utf-8",
    )
    (root / "_bmad/_config").mkdir(parents=True)
    (root / "_bmad/_config/manifest.yaml").write_text("installation:\n  version: 6.12.0\n", encoding="utf-8")
    (root / ".steward/estate-refresh").mkdir(parents=True)
    (root / ".github/workflows").mkdir(parents=True)
    (root / ".github/workflows/lint-types.yml").write_text(
        "on:\n  pull_request:\n    paths:\n      - 'pixi.toml'\n"
        "jobs:\n  lint:\n    steps:\n      - run: pixi run -e pyforge-guild lint-types\n",
        encoding="utf-8",
    )
    (root / ".github/workflows/station-tests.yml").write_text(
        "on:\n  pull_request:\n    paths:\n      - 'pixi.toml'\n"
        "jobs:\n  guild-container:\n    steps:\n      - run: pixi run -e pyforge-guild guild-container\n",
        encoding="utf-8",
    )
    return root


def _deps(root: Path, runner: RecordingRunner, **kwargs: object) -> VerifyDeps:
    fields = {
        "root": root,
        "runner": runner,
        "head_sha": lambda: "abc123",
        "platform": lambda: "linux-64",
        "flag_on": lambda: True,
        "enforce_require": False,
        # Story 161.1: the children's TMPDIR stays inside the test's tmp_path, never the user's cache.
        "scratch_parent": lambda: root.parent / "verify-scratch",
    }
    fields.update(kwargs)
    return VerifyDeps(**fields)  # type: ignore[arg-type]


def _worktree(root: Path) -> Path:
    return root / ".steward/estate-verify/worktree"


def _install_envs(runner: RecordingRunner, root: Path) -> list[str]:
    wt = _worktree(root)
    return [argv[4] for argv, cwd in runner.calls if argv[:3] == ["pixi", "install", "--frozen"] and cwd == wt]


@flag_states("pyforge.steward.estate_refresh")
def test_verify_refuses_when_estate_refresh_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, flag_provider: dict[str, bool]
) -> None:
    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    on = flag_provider["pyforge.steward.estate_refresh"]
    runner = RecordingRunner(root=root)
    result = run_verify(
        _deps(root, runner, flag_on=lambda: on),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    if on:
        assert "refused" not in result.summary
        assert runner.calls[0][0][:4] == ["git", "worktree", "add", "--detach"]
    else:
        assert not result.ok
        assert ESTATE_FLAG_KEY in result.summary
        assert not runner.calls


def test_format_status_platforms_and_load_latest(tmp_path: Path) -> None:
    from pyforge.steward.estate_verify import format_status_platforms, load_latest_verify_platforms

    root = _fixture_root(tmp_path)
    journal_dir = root / ".steward/estate-refresh"
    journal_dir.mkdir(parents=True, exist_ok=True)
    doc = {
        "verify": {
            "platforms": {
                "linux-64": {"lock_sha": "abc", "verdict": "ok"},
                "osx-arm64": {"lock_sha": "def", "verdict": "lock-solved"},
            }
        }
    }
    (journal_dir / "2026-10-13.json").write_text(json.dumps(doc), encoding="utf-8")
    loaded = load_latest_verify_platforms(root)
    assert loaded["linux-64"]["verdict"] == "ok"
    lines = format_status_platforms(doc)
    assert any("linux-64" in line and "abc" in line for line in lines)


def test_worktree_first_then_default_tier_installs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    runner = RecordingRunner(root=root)
    result = run_verify(
        _deps(root, runner),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert result.ok
    assert runner.calls[0][0][:4] == ["git", "worktree", "add", "--detach"]
    installed = _install_envs(runner, root)
    for env in DEFAULT_TIER:
        assert env in installed


def test_no_install_argv_targets_working_tree(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root)
    run_verify(
        _deps(root, runner),
        env_filter="pyforge-guild",
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    wt = _worktree(root)
    for argv, cwd in runner.calls:
        if argv[:3] == ["pixi", "install", "--frozen"]:
            assert cwd == wt
            assert cwd != root


def test_platform_excluded_env_is_lock_solved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    runner = RecordingRunner(root=root)
    result = run_verify(
        _deps(root, runner),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=True,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    rows = result.details["verify"]["rows"]
    osx_row = next(r for r in rows if r.get("name") == "osx" and r.get("kind") == "environment")
    assert osx_row["verdict"] == "lock-solved"
    assert "osx" not in _install_envs(runner, root)


def test_paused_lane_skipped_and_ignore_runs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    pauses = {"guild-container": ("PAUSE_CONTAINER_BUILDS", "2026-10-04")}

    def _selection(*_a, **_k):
        return Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("guild-container", "pyforge-guild", True, "fixture"),),
        )

    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "select_lanes_for_paths", _selection)

    runner = RecordingRunner(root=root)
    result = run_verify(
        _deps(root, runner, pause_overrides=pauses),
        env_filter=None,
        lane_filter="guild-container",
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    row = next(r for r in result.details["verify"]["rows"] if r.get("name") == "guild-container")
    assert "PAUSE_CONTAINER_BUILDS" in row["verdict"]
    assert not any("guild-container" in " ".join(a) and a[:3] == ["pixi", "run", "--frozen"] for a, _ in runner.calls)

    runner2 = RecordingRunner(root=root)
    run_verify(
        _deps(root, runner2, pause_overrides=pauses),
        env_filter=None,
        lane_filter="guild-container",
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=True,
        budget_minutes=None,
    )
    assert any("guild-container" in " ".join(a) for a, _ in runner2.calls)


def test_manual_rows_and_stale_probe_red_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root)
    monkeypatch.setattr(
        "pyforge.steward.estate_realize._locked_version",
        lambda *a, **k: "6.12.2",
    )
    result = run_verify(
        _deps(root, runner),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    manual = [r for r in result.details["verify"]["rows"] if r.get("verdict") == "manual"]
    assert len(manual) == 3
    assert not result.ok
    probe = next(
        r for r in result.details["verify"]["rows"] if r.get("kind") == "probe" and r.get("name") == "bmad-method"
    )
    assert probe["verdict"] == "stale"


def test_probe_filter_runs_one_probe(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    runner = RecordingRunner(root=root)
    result = run_verify(
        _deps(root, runner),
        env_filter=None,
        lane_filter=None,
        probe_filter="bmad-method",
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    probes = [r for r in result.details["verify"]["rows"] if r.get("kind") == "probe"]
    assert len(probes) == 1
    assert probes[0]["name"] == "bmad-method"


def test_red_lane_reds_run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(
        root=root,
        responses={
            "pixi run --frozen --skip-deps -e pyforge-guild lint-types": FakeProc([], 1, "", "fail"),
        },
    )

    def _selection(*_a, **_k):
        return Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        )

    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "select_lanes_for_paths", _selection)
    result = run_verify(
        _deps(root, runner),
        env_filter=None,
        lane_filter="lint-types",
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert not result.ok


def test_journal_validates_and_keep_message(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root)

    def _selection(*_a, **_k):
        return Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        )

    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "select_lanes_for_paths", _selection)
    result = run_verify(
        _deps(root, runner),
        env_filter="pyforge-guild",
        lane_filter="lint-types",
        probe_filter=None,
        all_envs=False,
        keep=True,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert "worktree kept at" in result.summary
    journal_path = next(root.glob(".steward/estate-refresh/*.json"))
    doc = json.loads(journal_path.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA_RESOURCE.read_text(encoding="utf-8"))
    jsonschema.validate(doc, schema)
    plats = doc["verify"]["platforms"]
    assert plats["osx-arm64"]["verdict"] == "lock-solved"


def test_guild_bound_row(tmp_path: Path) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root, du_mb=GUILD_SIZE_BOUND_MIB + 1)
    result = run_verify(
        _deps(root, runner),
        env_filter="pyforge-guild",
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    bound = next(r for r in result.details["verify"]["rows"] if r.get("kind") == "guild-bound")
    assert bound["verdict"] == "red"
    assert not result.ok
    du = next(argv for argv, _cwd in runner.calls if argv[:2] == ["du", "-sm"])
    # the env itself, not .pixi (whose bld/ cache is about 1 GB of path-dependency builds)
    assert du[-1].endswith(".pixi/envs/pyforge-guild")


def test_the_guild_bound_is_cap_5s_3_gib_in_mib() -> None:
    """STEWRD-CAP-5 (operator ruling 2026-12-04, Story 163.1): 3 GiB, which ``du -sm`` reports as
    3,072 MiB. The 2.5 GiB bound (2,560) it replaced was passed by the 2026-12-04 refresh: 2,750 MiB, and 240 MiB of the
    337 MiB it grew by is litellm, which headroom-ai pulls in from 0.40.0 on."""
    assert GUILD_SIZE_BOUND_MIB == 3072  # noqa: PLR2004


@pytest.mark.parametrize(
    "du_mib", [2414, 2750, GUILD_SIZE_BOUND_MIB], ids=["measured-2026-11-28", "measured-2026-12-04", "at-the-bound"]
)
def test_a_guild_at_or_under_the_bound_is_ok(tmp_path: Path, du_mib: int) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root, du_mb=du_mib)
    result = run_verify(
        _deps(root, runner),
        env_filter="pyforge-guild",
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    bound = next(r for r in result.details["verify"]["rows"] if r.get("kind") == "guild-bound")
    assert (bound["verdict"], bound["exit"], bound["size_mb"], bound["bound_mb"]) == ("ok", 0, du_mib, 3072)


def test_scoped_env_and_lane_skips_probes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(root=root)

    def _selection(*_a, **_k):
        return Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        )

    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "select_lanes_for_paths", _selection)
    result = run_verify(
        _deps(root, runner),
        env_filter="pyforge-guild",
        lane_filter="lint-types",
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert not any(r.get("kind") == "probe" for r in result.details["verify"]["rows"])


def _verify(root: Path, runner: RecordingRunner, **kwargs: object):
    args = {
        "env_filter": None,
        "lane_filter": None,
        "probe_filter": None,
        "all_envs": False,
        "keep": False,
        "ignore_ci_pauses": False,
        "budget_minutes": None,
    }
    args.update(kwargs)
    return run_verify(_deps(root, runner), **args)  # type: ignore[arg-type]


def test_register_test_given_as_a_string_is_one_test(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A `test:` string is one lane, not one lane per character (Story 100.7 live run)."""
    root = _fixture_root(tmp_path)
    reg = root / "docs/governance/realization-register.yaml"
    reg.write_text(reg.read_text(encoding="utf-8").replace("test: [bmad-drift-check]", "test: marshal seed check"))
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    runner = RecordingRunner(root=root)
    result = _verify(root, runner, probe_filter="bmad-method")
    tests = [r for r in result.details["verify"]["rows"] if r.get("kind") == "register-test"]
    assert [r["name"] for r in tests] == ["marshal seed check"]
    assert tests[0]["argv"][-3:] == ["marshal", "seed", "check"]


def test_lanes_resolve_from_the_pr_preflight_env(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A lane with no explicit env runs where pr-preflight runs (pyforge-guild), not in the verify env."""
    root = _fixture_root(tmp_path)
    import pyforge.steward.estate_verify as ev

    seen: dict[str, object] = {}

    def _lanes(pixi_data, **kwargs):
        seen.update(kwargs)
        return []

    monkeypatch.setattr(ev, "list_preflight_lanes", _lanes)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    _verify(root, RecordingRunner(root=root))
    assert seen.get("invoking_env") == "pyforge-guild"


def test_verify_writes_into_the_latest_refresh_journal(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The verify block lands in the refresh it verifies; a same-day second journal is the latest."""
    root = _fixture_root(tmp_path)
    jdir = root / ".steward/estate-refresh"
    for name in ("2026-10-14.json", "2026-10-14-2.json"):
        (jdir / name).write_text(json.dumps({"base_sha": name, "verify": {}}), encoding="utf-8")
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    result = _verify(root, RecordingRunner(root=root), probe_filter="bmad-method")
    assert sorted(p.name for p in jdir.glob("*.json")) == ["2026-10-14-2.json", "2026-10-14.json"]
    assert json.loads((jdir / "2026-10-14-2.json").read_text())["verify"]["rows"]
    assert json.loads((jdir / "2026-10-14.json").read_text())["verify"] == {}
    assert result.details["journal_path"].endswith("2026-10-14-2.json")


def test_red_lane_keeps_its_output_tail(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _fixture_root(tmp_path)
    runner = RecordingRunner(
        root=root,
        responses={
            "pixi run --frozen --skip-deps -e pyforge-guild lint-types": FakeProc([], 1, "", "boom: lint failed")
        },
    )
    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(
        ev,
        "select_lanes_for_paths",
        lambda *_a, **_k: Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        ),
    )
    result = _verify(root, runner, lane_filter="lint-types")
    lane = next(r for r in result.details["verify"]["rows"] if r.get("name") == "lint-types")
    assert lane["output_tail"] == "boom: lint failed"


# --- Story 152.3: a tracked journal names no path on the machine that wrote it (the repository is public) ---------


def test_a_journal_argv_word_names_no_machine_path(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    other = tmp_path / "another-checkout"
    assert _journal_word(str(root / ".pixi/envs/pyforge-steward/bin/python3.14"), root) == (
        ".pixi/envs/pyforge-steward/bin/python3.14"
    )
    assert _journal_word(str(other / ".pixi/envs/pyforge-guild/bin/python3.14"), root) == (
        ".pixi/envs/pyforge-guild/bin/python3.14"
    )
    assert _journal_word(str(root / ".steward/estate-refresh/2026-01-01.json"), root) == (
        ".steward/estate-refresh/2026-01-01.json"
    )
    assert _journal_word(str(root / ".steward/estate-verify/worktree"), root) == ".steward/estate-verify/worktree"
    assert _journal_word(str(other / "bin" / "git"), root) == "git"
    for word in ("pixi", "scripts/a_check.py", "--json", "-e", "pyforge-guild", "abc123"):
        assert _journal_word(word, root) == word


def test_only_argv_and_output_tail_are_made_portable(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    doc = {
        "steps": [{"argv": [str(root / "scripts/x.py"), "--from", "abc"], "exit": 0}],
        "verify": {"rows": [{"output_tail": f"failed in {root}/pixi.toml and {Path.home()}/cache", "argv": ["pixi"]}]},
        "note": str(root / "kept-as-is"),
    }
    portable = _journal_portable(doc, root)
    assert portable["steps"][0]["argv"] == ["scripts/x.py", "--from", "abc"]
    assert portable["verify"]["rows"][0]["output_tail"] == "failed in pixi.toml and ~/cache"
    assert portable["note"] == str(root / "kept-as-is")
    assert doc["steps"][0]["argv"][0] == str(root / "scripts/x.py"), "the in-memory record is not mutated"


def test_a_journal_tail_names_neither_the_bare_root_nor_the_bare_home(tmp_path: Path) -> None:
    """A message can name the root or the home with no separator after it ("not a git repository: <root>"); the
    tail is tracked, so each is cut there too. A sibling checkout whose name only begins like the root is not the
    root."""
    root = tmp_path / "repo"
    home = Path.home()
    assert _journal_text(f"not a git repository: {root}", root) == "not a git repository: ."
    assert _journal_text(f"'{root}' is not a checkout", root) == "'.' is not a checkout"
    assert _journal_text(f"{root}: no lock", root) == ".: no lock"
    assert _journal_text(f"read {root}/pixi.toml", root) == "read pixi.toml"
    if len(home.parts) > 1:
        assert _journal_text(f"cannot write {home}", root) == "cannot write ~"
        assert _journal_text(f"cannot write {home}. Stop.", root) == "cannot write ~. Stop."
        assert _journal_text(f"cannot write {home}.", root) == "cannot write ~."
        assert _journal_text(f"cannot write {home}.cache-x", root) == f"cannot write {home}.cache-x"
        assert _journal_text(f"cannot write {home}/cache", root) == "cannot write ~/cache"
    sibling = _journal_text(f"read {root}-wt-other/pixi.toml", root)
    assert sibling.endswith("repo-wt-other/pixi.toml")
    assert ".-wt-other" not in sibling


def test_the_verify_journal_records_relative_argv_and_output_tails(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _fixture_root(tmp_path)
    wt = _worktree(root)
    runner = RecordingRunner(
        root=root,
        responses={
            # Story 161.1 drops pixi's own WARN line from a tail, so the sample is a line the command printed.
            "pixi run --frozen --skip-deps -e pyforge-guild lint-types": FakeProc(
                [], 1, f"error: {wt}/pixi.toml shadows {root}/pixi.toml", ""
            )
        },
    )
    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(
        ev,
        "select_lanes_for_paths",
        lambda *_a, **_k: Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        ),
    )
    result = _verify(root, runner, lane_filter="lint-types")
    add = next(argv for argv, _cwd in runner.calls if argv[:3] == ["git", "worktree", "add"])
    assert add[4] == str(wt), "the runner still gets the absolute worktree path"
    text = Path(result.details["journal_path"]).read_text(encoding="utf-8")
    assert str(tmp_path) not in text
    rows = json.loads(text)["verify"]["rows"]
    assert next(r for r in rows if r["kind"] == "worktree")["argv"] == [
        "git",
        "worktree",
        "add",
        "--detach",
        ".steward/estate-verify/worktree",
        "abc123",
    ]
    lane = next(r for r in rows if r.get("name") == "lint-types")
    assert lane["output_tail"] == "error: .steward/estate-verify/worktree/pixi.toml shadows pixi.toml"


def test_probe_for_an_env_this_verify_did_not_install_is_skipped(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A probe never installs its env, so an env outside the tier reads skipped, never red."""
    root = _fixture_root(tmp_path)
    reg = root / "docs/governance/realization-register.yaml"
    reg.write_text(reg.read_text(encoding="utf-8").replace("env: pyforge-guild", "env: platform-dev"))
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.2")
    result = _verify(root, RecordingRunner(root=root))
    probe = next(r for r in result.details["verify"]["rows"] if r.get("kind") == "probe")
    assert probe["verdict"].startswith("skipped: platform-dev not installed")
    assert probe["exit"] == 0


def test_register_test_runs_in_the_env_that_defines_its_task(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """pyforge-steward-test lives in pyforge-steward, not the row's pyforge-guild (Story 100.7)."""
    root = _fixture_root(tmp_path)
    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    monkeypatch.setattr(
        ev,
        "_environment_holding_task",
        lambda _d, task, root, prefer=(): "pyforge-steward" if task == "bmad-drift-check" else None,
    )
    result = _verify(root, RecordingRunner(root=root), probe_filter="bmad-method")
    test_row = next(r for r in result.details["verify"]["rows"] if r.get("kind") == "register-test")
    assert test_row["argv"][:5] == ["pixi", "run", "--frozen", "-e", "pyforge-steward"]


def test_kit_probe_runs_against_the_real_checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The caveman skill and the codegraph index belong to the checkout, not the fresh worktree."""
    root = _fixture_root(tmp_path)
    reg = root / "docs/governance/realization-register.yaml"
    reg.write_text(
        "version: 1\nrows:\n"
        "  - package: codegraph\n    env: pyforge-guild\n    class: kit\n"
        "    probe:\n      expect: kit-ok\n      item: codegraph-index\n    test: []\n",
        encoding="utf-8",
    )
    meta = root / ".pixi/envs/pyforge-guild/conda-meta"
    meta.mkdir(parents=True)
    (meta / "history").write_text("", encoding="utf-8")
    import pyforge.steward.estate_verify as ev

    seen: list[Path] = []

    def _probe(deps, row, *, package):
        seen.append(deps.root)
        return "live"

    monkeypatch.setattr(ev, "run_probe", _probe)
    _verify(root, RecordingRunner(root=root))
    assert seen == [root]


def test_verify_env_runs_in_cfe_though_foundry_full_composes_it_first(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Steward Story 159.4: verify-env checks that it runs in `cfe`, the recipe factory's environment. The
    `cfe-tasks` feature is composed into pyforge-foundry-full too, which the manifest lists first, so the lane names
    `cfe` instead of taking the first environment that holds the task."""
    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    runner = RecordingRunner(root=root)
    result = _verify(root, runner)
    lane = next(row for row in result.details["verify"]["rows"] if row.get("name") == "verify-env")
    assert lane["environment"] == "cfe"
    assert lane["argv"] == ["pixi", "run", "--frozen", "-e", "cfe", "verify-env"]


def test_a_task_in_several_envs_runs_in_the_preferred_one(tmp_path: Path) -> None:
    """bmad-estate-check reaches local-recipes too, which has no pyforge.scribe (Story 100.7)."""
    import tomllib

    from pyforge.steward.estate_verify import _environment_holding_task

    manifest = (
        '[environments]\nlocal-recipes = ["recipes", "guild-tasks"]\n'
        'pyforge-guild = ["guild", "guild-tasks"]\n\n'
        '[feature.guild-tasks.tasks.bmad-estate-check]\ncmd = "echo"\n'
    )
    (tmp_path / "pixi.toml").write_text(manifest, encoding="utf-8")
    data = tomllib.loads(manifest)
    assert _environment_holding_task(data, "bmad-estate-check", root=tmp_path) == "local-recipes"
    held = _environment_holding_task(data, "bmad-estate-check", root=tmp_path, prefer=("pyforge-guild",))
    assert held == "pyforge-guild"
    assert _environment_holding_task(data, "bmad-estate-check", root=tmp_path, prefer=("pyforge-warden",)) == (
        "local-recipes"
    )


def test_kit_register_test_runs_in_the_real_checkout(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """marshal seed check reads the checkout's kit items, which a fresh worktree lacks (Story 100.7)."""
    root = _fixture_root(tmp_path)
    (root / "docs/governance/realization-register.yaml").write_text(
        "version: 1\nrows:\n"
        "  - package: codegraph\n    env: pyforge-guild\n    class: kit\n"
        "    probe:\n      expect: kit-ok\n      item: codegraph-index\n    test: [marshal seed check]\n",
        encoding="utf-8",
    )
    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "run_probe", lambda deps, row, *, package: "live")
    runner = RecordingRunner(root=root)
    _verify(root, runner)
    seed = [cwd for argv, cwd in runner.calls if argv[-3:] == ["marshal", "seed", "check"]]
    assert seed == [root]


def test_a_filtered_lane_runs_the_lanes_it_depends_on_first(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Herald Story 45.1's review: `--lane X` ran X alone with `--skip-deps`, so a lane whose dependency prepares the
    tree (`pages-build` on `docs-site-install`) ran without it. The lane's dependencies run first, as rows of their own,
    even when the selection did not select them."""
    root = _fixture_root(tmp_path)
    pixi = (root / "pixi.toml").read_text(encoding="utf-8")
    pixi = pixi.replace(
        '[feature.guild-tasks.tasks.guild-container]\ncmd = "echo guild-container"\n',
        '[feature.guild-tasks.tasks.guild-container]\ncmd = "echo guild-container"\ndepends-on = ["prep"]\n'
        '[feature.guild-tasks.tasks.prep]\ncmd = "echo prep"\n',
    )
    (root / "pixi.toml").write_text(pixi, encoding="utf-8")

    def _selection(*_a, **_k):
        return Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(
                LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),
                LaneVerdict("prep", "pyforge-guild", False),
                LaneVerdict("guild-container", "pyforge-guild", True, "fixture"),
            ),
        )

    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(ev, "select_lanes_for_paths", _selection)
    runner = RecordingRunner(root=root)
    result = _verify(root, runner, lane_filter="guild-container")
    ran = [argv[-1] for argv, _ in runner.calls if argv[:4] == ["pixi", "run", "--frozen", "--skip-deps"]]
    assert ran == ["prep", "guild-container"]
    lane_rows = [row["name"] for row in result.details["verify"]["rows"] if row.get("kind") == "lane"]
    assert lane_rows[:2] == ["prep", "guild-container"]


# --- Story 161.1: the verify runs its children with TMPDIR on disk, one run at a time, and a red row shows its cause ----


def test_a_second_verify_is_refused_while_one_holds_the_lock(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Two runs share one worktree path; the second must not `git worktree remove --force` the first one's."""
    import fcntl

    from pyforge.steward.estate import EXIT_ESTATE_REFUSAL

    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    lock = root / ".steward/estate-verify/lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with lock.open("a+") as held:
        fcntl.flock(held.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        runner = RecordingRunner(root=root)
        result = _verify(root, runner)
    assert not result.ok
    assert result.details["exit_code"] == EXIT_ESTATE_REFUSAL
    assert ".steward/estate-verify/lock" in result.summary
    assert not runner.calls, "a refused verify runs nothing, so it removes no worktree"
    # Released, the next run takes the lock.
    assert _verify(root, RecordingRunner(root=root)).ok


def test_every_child_sees_a_tmpdir_on_disk(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """herald's built-site tests fail with their scratch on tmpfs; the verify's children get the preflight's rule."""
    import os

    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    monkeypatch.setenv("TMPDIR", "/memory/tmp")
    seen: list[str | None] = []

    class TmpdirRunner(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            seen.append(os.environ.get("TMPDIR"))
            return super().__call__(argv, cwd)

    scratch_parent = tmp_path / "on-disk"
    result = run_verify(
        _deps(root, TmpdirRunner(root=root), scratch_parent=lambda: scratch_parent),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert result.ok, result.summary
    assert seen
    assert all(t is not None and Path(t).parent == scratch_parent for t in seen), seen
    # The preflight's scratch name, which platform-ci-local reclaims a left-over Postgres from.
    assert all(Path(t).name.startswith(SCRATCH_DIR_PREFIX) for t in seen if t), seen
    assert os.environ["TMPDIR"] == "/memory/tmp", "the caller's TMPDIR comes back after the run"
    assert not any(scratch_parent.iterdir()), "a green run's scratch is removed"


def _one_lane_selection(task: str) -> object:
    return lambda *_a, **_k: Selection(
        base_ref="refs/remotes/origin/main",
        all_reason=None,
        changed_paths=("pixi.toml",),
        dirty_paths=(),
        verdicts=(LaneVerdict(task, "pyforge-guild", True, "fixture"),),
    )


def test_a_red_run_keeps_its_scratch_and_names_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """platform-ci-local writes its logs under $TMPDIR; a red row's log must survive the run, as the preflight's does."""
    import pyforge.steward.estate_verify as ev

    root = _fixture_root(tmp_path)
    runner = RecordingRunner(
        root=root, responses={"pixi run --frozen --skip-deps -e pyforge-guild lint-types": FakeProc([], 1, "red", "")}
    )
    monkeypatch.setattr(ev, "select_lanes_for_paths", _one_lane_selection("lint-types"))
    scratch_parent = tmp_path / "on-disk"
    result = run_verify(
        _deps(root, runner, scratch_parent=lambda: scratch_parent),
        env_filter=None,
        lane_filter="lint-types",
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert not result.ok
    kept = list(scratch_parent.iterdir())
    assert len(kept) == 1, kept
    assert f"scratch kept at {kept[0]}" in result.summary


def test_a_run_that_raises_restores_tmpdir_releases_the_lock_and_keeps_its_scratch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import os

    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    monkeypatch.setenv("TMPDIR", "/memory/tmp")

    class Boom(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if argv[:3] == ["pixi", "lock", "--check"]:
                raise RuntimeError("runner crashed")
            return super().__call__(argv, cwd)

    scratch_parent = tmp_path / "on-disk"
    with pytest.raises(RuntimeError, match="runner crashed"):
        run_verify(
            _deps(root, Boom(root=root), scratch_parent=lambda: scratch_parent),
            env_filter=None,
            lane_filter=None,
            probe_filter=None,
            all_envs=False,
            keep=False,
            ignore_ci_pauses=False,
            budget_minutes=None,
        )
    assert os.environ["TMPDIR"] == "/memory/tmp"
    assert len(list(scratch_parent.iterdir())) == 1, "a crashed run keeps its scratch"
    assert _verify(root, RecordingRunner(root=root)).ok, "the lock was released"


def test_without_a_scratch_parent_the_preflight_rule_chooses_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import os

    import pyforge.steward.estate_verify as ev

    root = _fixture_root(tmp_path)
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    chosen = tmp_path / "preflight-rule"
    asked: list[object] = []

    def _rule(environ: object, home: Path, mounts: object) -> Path:
        asked.append((environ is os.environ, home, mounts))
        return chosen

    monkeypatch.setattr(ev, "_scratch_parent", _rule)
    result = run_verify(
        _deps(root, RecordingRunner(root=root), scratch_parent=None),
        env_filter=None,
        lane_filter=None,
        probe_filter=None,
        all_envs=False,
        keep=False,
        ignore_ci_pauses=False,
        budget_minutes=None,
    )
    assert result.ok, result.summary
    assert asked == [(True, Path.home(), None)]
    assert chosen.is_dir()


def test_a_register_test_that_ran_as_a_lane_reuses_its_verdict(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """platform-ci-local-test is a preflight lane and the platform rows' register test: it runs once."""
    import pyforge.steward.estate_verify as ev

    root = _fixture_root(tmp_path)
    reg = root / "docs/governance/realization-register.yaml"
    reg.write_text(reg.read_text(encoding="utf-8").replace("test: [bmad-drift-check]", "test: lint-types"))
    monkeypatch.setattr("pyforge.steward.estate_realize._locked_version", lambda *a, **k: "6.12.0")
    monkeypatch.setattr(ev, "select_lanes_for_paths", _one_lane_selection("lint-types"))
    runner = RecordingRunner(root=root)
    result = _verify(root, runner)
    assert result.ok, result.summary
    runs = [argv for argv, _cwd in runner.calls if argv[:2] == ["pixi", "run"] and argv[-1] == "lint-types"]
    assert runs == [["pixi", "run", "--frozen", "--skip-deps", "-e", "pyforge-guild", "lint-types"]], runs
    row = next(r for r in result.details["verify"]["rows"] if r["kind"] == "register-test")
    assert row["verdict"] == "ok"
    assert row["reused"] == "lane lint-types in pyforge-guild"


def test_a_red_row_tail_drops_pixi_task_banners(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """sbom-laptop-gate's tail held only pixi's stderr banners; the row must end with the command's own output."""
    root = _fixture_root(tmp_path)
    banners = "\n".join(
        [
            "✨ Pixi task (pyforge-herald-test in pyforge-herald): pytest src -q: (a long description)",
            "",
            " WARN Using local manifest .steward/estate-verify/worktree/pixi.toml rather than pixi.toml",
            "✨ Pixi task (pyforge-herald-live-test in pyforge-herald): pytest src -q: (another long description)",
        ]
        * 5
    )
    runner = RecordingRunner(
        root=root,
        responses={
            "pixi run --frozen --skip-deps -e pyforge-guild lint-types": FakeProc(
                [], 1, "FAILED tests/test_site_shell.py::test_one\n1 failed, 9 passed\n", banners
            )
        },
    )
    import pyforge.steward.estate_verify as ev

    monkeypatch.setattr(
        ev,
        "select_lanes_for_paths",
        lambda *_a, **_k: Selection(
            base_ref="refs/remotes/origin/main",
            all_reason=None,
            changed_paths=("pixi.toml",),
            dirty_paths=(),
            verdicts=(LaneVerdict("lint-types", "pyforge-guild", True, "fixture"),),
        ),
    )
    result = _verify(root, runner, lane_filter="lint-types")
    lane = next(r for r in result.details["verify"]["rows"] if r.get("name") == "lint-types")
    assert lane["output_tail"] == "FAILED tests/test_site_shell.py::test_one\n1 failed, 9 passed"
