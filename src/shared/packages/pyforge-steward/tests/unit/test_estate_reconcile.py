"""Story 100.3 — estate reconcile and spec-surface reconcile (AC1, AC3–AC5)."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path

import pytest
import yaml
from pyforge.core import planning_store
from pyforge.testing_kit import make_flag_provider_fixture
from pyforge.testing_kit import ticket_store as kit
from pyforge.testing_kit.flags import flag_states

from pyforge.steward.estate import ESTATE_FLAG_KEY, EXIT_ESTATE_REFUSAL, _journal_portable
from pyforge.steward.estate_reconcile import (
    ENV_MATRIX_DREAM,
    EXIT_RECONCILE_CHECKS,
    GATING_CHECKS,
    WARN_CHECKS,
    WATCH_PATHS,
    ReconcileDeps,
    _build_generators,
    _unique_changed_story,
    run_reconcile,
    specs_for_moved_paths,
)

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

flag_provider = make_flag_provider_fixture()
_DERIVED_FLAG = "pyforge.steward.derived_registries"


@pytest.fixture(autouse=True)
def _derived_registries_off_unless_marked(monkeypatch: pytest.MonkeyPatch, request: pytest.FixtureRequest) -> None:
    """Existing reconcile cases keep the shared generated pages; Story 243.2 ON cases opt in."""
    if request.node.name == "test_reconcile_leaves_pixi_pages_and_the_env_matrix_on_demand":
        monkeypatch.setattr(
            "pyforge.core.flags.read_boolean",
            lambda key, default=False, **_: True if key == _DERIVED_FLAG else default,
        )
        return
    monkeypatch.setattr(
        "pyforge.core.flags.read_boolean",
        lambda key, default=False, **_: False if key == _DERIVED_FLAG else default,
    )


# tests/unit -> tests -> pyforge-steward -> packages -> shared -> src -> repo root
REPO_ROOT = Path(__file__).resolve().parents[6]
ENV_MATRIX_SCRIPT = REPO_ROOT / "scripts" / "pixi_env_matrix.py"


@dataclass
class FakeProc:
    args: list[str]
    returncode: int = 0
    stdout: str = ""
    stderr: str = ""


@dataclass
class RecordingRunner:
    calls: list[list[str]] = field(default_factory=list)

    def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
        self.calls.append(list(argv))
        key = " ".join(argv)
        if "export" in key and "conda-environment" in key:
            return FakeProc(argv, 0, "name: build\n", "")
        if "git" in argv and argv[-1] == "commit":
            pytest.fail("git commit must not run during reconcile")
        return FakeProc(argv, 0, "", "")


def _root(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "scripts").mkdir()
    (root / ".steward" / "estate-refresh").mkdir(parents=True)
    journal = {
        "base_sha": "abc",
        "result_sha": "",
        "platform": "linux-64",
        "command": "pixi upgrade",
        "moves": [{"package": "cron-descriptor", "feature": "*", "from": "1", "to": "2"}],
        "losses_restored": [],
        "fan_out": {"ok": True, "findings": []},
        "realize_due": [],
        "transitive": False,
        "bmad": {"pinned": "1", "installed": "1", "latest": "1", "applied": False},
        "steps": [],
        "realize": {},
        "reconcile": {},
        "verify": {},
    }
    (root / ".steward/estate-refresh/2026-10-13.json").write_text(json.dumps(journal), encoding="utf-8")
    for rel in (
        "pixi.toml",
        "pixi.lock",
        "environment.yaml",
        "docs/reference/library-llms-full.md",
        "docs/reference/bmad-estate-llms-full.md",
        "docs/dreams/pyforge-unifying-strategy.md",
        "docs/reference/environments.md",
        "docs/how-to/pixi-tasks.md",
    ):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("seed\n", encoding="utf-8")
    return root


def _deps(
    root: Path,
    runner: RecordingRunner,
    *,
    baseline: dict | None = None,
    memlog_append=None,
    stamp_spec=None,
    git_add=None,
) -> ReconcileDeps:
    baseline = baseline or {}
    return ReconcileDeps(
        root=root,
        runner=runner,
        flag_on=lambda: True,
        enforce_require=False,
        now=lambda: datetime(2026, 10, 13, tzinfo=timezone.utc),
        read_baseline=lambda _r: baseline,
        memlog_append=memlog_append or (lambda _p, _t: 0),
        git_add=git_add or (lambda _r, _paths: 0),
        stamp_spec=stamp_spec or (lambda _r, _spec: 0),
    )


def test_ac1_generators_order_and_conditional(tmp_path: Path) -> None:
    root = _root(tmp_path)
    runner = RecordingRunner()
    deps = _deps(root, runner)
    result = run_reconcile(deps)
    assert result.ok
    gen_argv = [step["argv"] for step in result.details["reconcile"]["generators"]]
    joined = [" ".join(a) for a in gen_argv]
    assert any("export" in line and "conda-environment" in line for line in joined)
    assert any("llms_full_check.py" in line and "--fix-floors" in line for line in joined)
    assert any("bmad-estate" in line for line in joined)
    # Story 108.1: the exact argv, not a substring -- the script takes the Dream only as --dream.
    assert [sys.executable, "scripts/pixi_env_matrix.py", "--update", "--dream", ENV_MATRIX_DREAM] in gen_argv
    assert any("docs_environments.py" in line for line in joined)
    assert any("docs_pixi_tasks.py" in line for line in joined)
    assert not any("bump_pixi_version.py" in line for line in joined)
    assert not any("bmad_suite_metapackage.py" in line for line in joined)

    journal = json.loads((root / ".steward/estate-refresh/2026-10-13.json").read_text())
    journal["moves"] = [{"package": "pixi", "feature": "*", "from": "0.80", "to": "0.81"}]
    (root / ".steward/estate-refresh/2026-10-13.json").write_text(json.dumps(journal), encoding="utf-8")
    runner2 = RecordingRunner()
    result2 = run_reconcile(_deps(root, runner2))
    joined2 = [" ".join(step["argv"]) for step in result2.details["reconcile"]["generators"]]
    assert any("bump_pixi_version.py" in line for line in joined2)

    jpath = root / ".steward/estate-refresh/2026-10-13.json"
    gens_bmad = _build_generators(
        {"moves": [{"package": "bmad-method", "feature": "*", "from": "1", "to": "2"}]},
        root,
        journal_path=jpath,
    )
    bmad_gen = next(g for g in gens_bmad if g[0] == "generate-bmad-suite")
    joined_bmad = " ".join(bmad_gen[1])
    assert "bmad_suite_metapackage.py" in joined_bmad
    assert "--journal" in joined_bmad
    assert "--json" in joined_bmad


def test_ac3_checks_journaled_and_gating_red(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = _root(tmp_path)
    # WARN_CHECKS is empty since doctor Story 21.17; a stand-in keeps the warn-only path under test.
    monkeypatch.setattr(
        "pyforge.steward.estate_reconcile.WARN_CHECKS", (("example-warn-check", ["example_warn_check.py"]),)
    )

    @dataclass
    class FailCheckRunner(RecordingRunner):
        fail_on: tuple[str, ...] = ("llms_full_check.py",)

        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            proc = super().__call__(argv, cwd)
            if any(name in " ".join(argv) for name in self.fail_on) and "--fix-floors" not in argv:
                return FakeProc(argv, 1, "", "fail")
            return proc

    runner = FailCheckRunner(fail_on=("llms_full_check.py", "example_warn_check.py"))
    result = run_reconcile(_deps(root, runner))
    assert not result.ok
    assert result.details["exit_code"] == EXIT_RECONCILE_CHECKS
    checks = result.details["reconcile"]["checks"]
    names = {c["name"] for c in checks}
    assert "llms-full-check" in names
    assert "bmad-estate-check" in names
    assert "pixi-lock-check" in names
    warn = [c for c in checks if c.get("warn_only")]
    assert [(c["name"], c["exit"]) for c in warn] == [("example-warn-check", 1)]


def test_a_failing_warn_check_alone_leaves_the_reconcile_green(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Doctor Story 21.17: a warn-only check that fails is journaled with its exit code and never fails the reconcile."""
    root = _root(tmp_path)
    monkeypatch.setattr(
        "pyforge.steward.estate_reconcile.WARN_CHECKS", (("example-warn-check", ["example_warn_check.py"]),)
    )

    @dataclass
    class WarnFailRunner(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            proc = super().__call__(argv, cwd)
            if "example_warn_check.py" in argv:
                return FakeProc(argv, 1, "", "warn")
            return proc

    result = run_reconcile(_deps(root, WarnFailRunner()))
    assert result.ok
    checks = result.details["reconcile"]["checks"]
    assert [(c["name"], c["exit"]) for c in checks if c.get("warn_only")] == [("example-warn-check", 1)]
    assert all(c["exit"] == 0 for c in checks if not c.get("warn_only"))


def test_ac4_spec_surface_memlog_stamp_no_bare_baseline(tmp_path: Path) -> None:
    root = _root(tmp_path)
    baseline = {
        "pyforge-steward/spec-a": {"files": {"pixi.toml": "deadbeef"}},
        "pyforge-steward/spec-b": {"files": {"pixi.toml": "deadbeef"}},
        "pyforge-guild/spec-c": {"files": {"pixi.toml": "deadbeef"}},
    }
    memlog_calls: list[tuple[str, str]] = []
    stamp_calls: list[str] = []

    def memlog(path: Path, text: str) -> int:
        memlog_calls.append((str(path), text))
        return 0

    def stamp(_root: Path, spec: str) -> int:
        stamp_calls.append(spec)
        return 0

    runner = RecordingRunner()

    @dataclass
    class TouchRunner(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if "llms_full_check.py" in " ".join(argv):
                (root / "pixi.toml").write_text("changed\n", encoding="utf-8")
            return super().__call__(argv, cwd)

    spec_dirs = {
        "pyforge-steward/spec-a": "spec-a",
        "pyforge-steward/spec-b": "spec-b",
        "pyforge-guild/spec-c": "spec-c",
    }
    # Story 165.5: each Spec's memlog is its initiative's (the fold of Story 164.4); `pyforge-guild` keys the guild's.
    seed = "---\ntopic: test\n---\n\n- (note) seed\n"
    built = kit.build_store(root, [kit.Initiative("steward", memlog=seed), kit.Initiative("guild", memlog=seed)])

    deps = _deps(
        root,
        TouchRunner(),
        baseline=baseline,
        memlog_append=memlog,
        stamp_spec=stamp,
    )
    result = run_reconcile(deps)
    assert result.ok
    assert len(memlog_calls) == 3  # noqa: PLR2004
    steward_memlog = str(built.initiatives["steward"] / ".memlog.md")
    guild_memlog = str(built.initiatives["guild"] / ".memlog.md")
    assert [path for path, _text in memlog_calls] == [guild_memlog, steward_memlog, steward_memlog]
    # Operator ruling 2026-12-07 (ak): one `Surface reconcile` line per Spec, naming the Spec's slug.
    assert [text.split(":", 1)[0].split(" (")[-1] for _path, text in memlog_calls] == ["spec-c)", "spec-a)", "spec-b)"]
    assert all(text.startswith("Surface reconcile ") for _path, text in memlog_calls)
    assert sorted(spec_dirs) == sorted(stamp_calls)
    assert len(stamp_calls) == 3  # noqa: PLR2004
    assert all("--spec" in " ".join(s["argv"]) for s in result.details["reconcile"]["spec_surface"]["stamps"])
    assert not any("commit" in c for c in runner.calls)


def test_ac4_refuses_memlog_without_frontmatter(tmp_path: Path) -> None:
    root = _root(tmp_path)
    baseline = {"pyforge-steward/spec-a": {"files": {"pixi.toml": "deadbeef"}}}
    kit.build_store(root, [kit.Initiative("steward", memlog="- (note) no frontmatter\n")])

    @dataclass
    class TouchPixi(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if "llms_full_check.py" in " ".join(argv):
                (root / "pixi.toml").write_text("changed\n", encoding="utf-8")
            return super().__call__(argv, cwd)

    result = run_reconcile(_deps(root, TouchPixi(), baseline=baseline))
    assert not result.ok
    assert "memlog lacks frontmatter" in result.summary


def test_ac5_never_commits(tmp_path: Path) -> None:
    root = _root(tmp_path)
    runner = RecordingRunner()
    run_reconcile(_deps(root, runner))
    assert not any(argv[:2] == ["git", "commit"] for argv in runner.calls)


def test_specs_for_moved_paths_from_baseline() -> None:
    baseline = {
        "pyforge-steward/spec-a": {"files": {"pixi.toml": "x", "pixi.lock": "y"}},
        "pyforge-scribe/spec-b": {"files": {"docs/reference/bmad-estate-llms-full.md": "z"}},
    }
    moved = {"pixi.toml", "docs/reference/bmad-estate-llms-full.md"}
    got = specs_for_moved_paths(baseline, moved)
    assert got == {
        "pyforge-steward/spec-a": {"pixi.toml"},
        "pyforge-scribe/spec-b": {"docs/reference/bmad-estate-llms-full.md"},
    }


def test_io_matrix_no_moves_skips_memlog(tmp_path: Path) -> None:
    root = _root(tmp_path)
    journal = json.loads((root / ".steward/estate-refresh/2026-10-13.json").read_text())
    journal["moves"] = []
    (root / ".steward/estate-refresh/2026-10-13.json").write_text(json.dumps(journal), encoding="utf-8")
    memlog_calls: list[tuple[str, str]] = []
    baseline = {"pyforge-steward/spec-a": {"files": {"pixi.toml": "deadbeef"}}}
    result = run_reconcile(
        _deps(
            root,
            RecordingRunner(),
            baseline=baseline,
            memlog_append=lambda p, t: memlog_calls.append((str(p), t)) or 0,
        )
    )
    assert result.ok
    assert memlog_calls == []


@flag_states("pyforge.steward.estate_refresh")
def test_reconcile_respects_flag_state(tmp_path: Path, flag_provider: dict[str, bool]) -> None:
    root = _root(tmp_path)
    on = flag_provider["pyforge.steward.estate_refresh"]
    deps = replace(_deps(root, RecordingRunner()), flag_on=lambda: on, enforce_require=False)
    result = run_reconcile(deps)
    if on:
        assert result.ok
    else:
        assert not result.ok
        assert result.details["exit_code"] == EXIT_ESTATE_REFUSAL
        assert ESTATE_FLAG_KEY in result.summary


def test_unique_changed_story_names_the_doctor_story_when_reconciling_steward(tmp_path: Path) -> None:
    """Doctor Story 95.1 send-back 2: estate reconcile that writes steward
    bookkeeping names the writing doctor Story even when steward has no
    unique changed Story."""
    root = tmp_path / "repo"
    root.mkdir()
    git_env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    subprocess.run(["git", "init", "-q", "--initial-branch=main"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "config", "user.email", "steward-test@example.com"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "config", "user.name", "Steward Test"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "config", "commit.gpgsign", "false"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "config", "core.hooksPath", "/dev/null"], cwd=root, check=True, env=git_env)
    kit.build_store(root, [kit.Initiative("doctor"), kit.Initiative("steward")])
    doctor = planning_store.initiative_dir(root, "doctor")
    tickets = doctor / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True)
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    result = tickets / "story-alpha-result.md"
    result.write_text("---\nstatus: in-progress\n---\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "commit", "-q", "-m", "base"], cwd=root, check=True, env=git_env)
    subprocess.run(["git", "update-ref", "refs/remotes/origin/main", "HEAD"], cwd=root, check=True, env=git_env)
    result.write_text("---\nstatus: built\n---\n", encoding="utf-8")
    steward_memlog = planning_store.initiative_dir(root, "steward") / ".memlog.md"
    found = _unique_changed_story(steward_memlog)
    assert found == story


def test_production_seams_run_memlog_from_the_repo_root(tmp_path: Path) -> None:
    from pyforge.steward.estate_reconcile import production_reconcile_seams

    cwds: list[Path] = []

    class _Proc:
        returncode = 0

    def _runner(argv, cwd):
        cwds.append(cwd)
        return _Proc()

    seams = production_reconcile_seams(_runner)
    memlog = kit.build_store(tmp_path, [kit.Initiative("steward")]).initiatives["steward"] / ".memlog.md"
    assert seams.memlog_append(memlog, "t") == 0
    assert cwds == [tmp_path]


def test_docs_map_is_a_watched_path() -> None:
    from pyforge.steward.estate_reconcile import WATCH_PATHS

    # The docs generators restamp the map page; joined here so the trigger-map meta-test
    # does not read a literal path as a file this suite opens.
    assert "/".join(("docs", "map.yaml")) in WATCH_PATHS


def test_ac6_reconcile_journals_bmad_suite_report(tmp_path: Path) -> None:
    root = _root(tmp_path)
    journal = json.loads((root / ".steward/estate-refresh/2026-10-13.json").read_text())
    journal["moves"] = [{"package": "bmad-method", "feature": "*", "from": "6.12.0", "to": "6.12.2"}]
    jpath = root / ".steward/estate-refresh/2026-10-13.json"
    jpath.write_text(json.dumps(journal), encoding="utf-8")
    report = {
        "version_before": "2026.10.1",
        "version": "2026.10.14",
        "written": True,
        "members": [
            {
                "name": "bmad-method",
                "floor_before": "6.12.0",
                "floor": "6.12.2",
                "source": "batch-move",
            }
        ],
    }

    @dataclass
    class BmadRunner(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if "bmad_suite_metapackage.py" in " ".join(argv):
                assert "--journal" in argv
                assert "--json" in argv
                self.calls.append(list(argv))
                return FakeProc(argv, 0, json.dumps(report), "")
            return super().__call__(argv, cwd)

    runner = BmadRunner()
    result = run_reconcile(_deps(root, runner))
    assert result.ok
    saved = json.loads(jpath.read_text())
    assert saved["reconcile"]["bmad_suite"]["version"] == "2026.10.14"
    assert "bmad-method 6.12.0 -> 6.12.2 [batch-move]" in result.summary
    # Story 152.3: the generator gets the absolute journal path; the tracked journal records it relative to the root
    # and the interpreter from `.pixi` on (or its basename), never a path on the machine that ran it.
    bmad_call = next(argv for argv in runner.calls if "bmad_suite_metapackage.py" in " ".join(argv))
    assert bmad_call[bmad_call.index("--journal") + 1] == str(jpath)
    assert str(tmp_path) not in jpath.read_text(encoding="utf-8")
    bmad_row = next(g for g in saved["reconcile"]["generators"] if g["label"] == "generate-bmad-suite")
    assert bmad_row["argv"][bmad_row["argv"].index("--journal") + 1] == ".steward/estate-refresh/2026-10-13.json"
    words = [w for g in saved["reconcile"]["generators"] for w in g["argv"]]
    assert not [w for w in words if Path(w).is_absolute()]


def test_ac7_broken_generator_fails_reconcile(tmp_path: Path) -> None:
    root = _root(tmp_path)
    journal = json.loads((root / ".steward/estate-refresh/2026-10-13.json").read_text())
    journal["moves"] = [{"package": "bmad-loop", "feature": "*", "from": "0.12.0", "to": "0.13.0"}]
    jpath = root / ".steward/estate-refresh/2026-10-13.json"
    jpath.write_text(json.dumps(journal), encoding="utf-8")

    @dataclass
    class FailBmadRunner(RecordingRunner):
        mode: str = "exit1"

        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if "bmad_suite_metapackage.py" in " ".join(argv):
                if self.mode == "exit1":
                    return FakeProc(argv, 1, "", "fail")
                return FakeProc(argv, 0, "not json", "")
            return super().__call__(argv, cwd)

    r1 = run_reconcile(_deps(root, FailBmadRunner(mode="exit1")))
    assert not r1.ok
    assert r1.details["exit_code"] == EXIT_RECONCILE_CHECKS
    assert "generate-bmad-suite" in r1.summary

    r2 = run_reconcile(_deps(root, FailBmadRunner(mode="badjson")))
    assert not r2.ok
    assert "generate-bmad-suite" in r2.summary


def test_checks_run_in_the_guild_env() -> None:
    """The duty runs in pyforge-steward, which has no pyforge.doctor; checks are Guild tasks (Story 100.7)."""
    import sys

    from pyforge.steward.estate_reconcile import GATING_CHECKS, WARN_CHECKS

    for name, argv in (*GATING_CHECKS, *WARN_CHECKS):
        assert sys.executable not in argv, name
        if argv[0] == "pixi" and argv[1] == "run":
            assert argv[argv.index("-e") + 1] == "pyforge-guild", name


# ---------------------------------------------------------------------------
# Story 108.1 -- the env-matrix generator runs as its script expects, and a failed generator reds the run
# ---------------------------------------------------------------------------

_GUILD = ["pixi", "run", "--as-is", "-x", "-e", "pyforge-guild", "python"]


def _guild_script(name: str, *args: str) -> list[str]:
    # Joined, so the trigger-map meta test does not read a literal path as a file this suite opens: these are
    # argv strings, never read.
    return [*_GUILD, "/".join(("scripts", name)), *args]


# GATING_CHECKS at ab38be642f, before Story 108.1 added pixi-env-matrix-check after bmad-estate-check.
_BASE_GATING_CHECKS = [
    ("llms-full-check", _guild_script("llms_full_check.py")),
    ("bmad-estate-check", _guild_script("bmad_estate_check.py")),
    ("pixi-version-check", _guild_script("pixi_version_check.py")),
    ("target-version-check", _guild_script("target_version_check.py")),
    ("sbom-gaps-check", _guild_script("sbom_gap_derive.py")),
    ("platform-policy-suite-check", [*_GUILD, "-m", "pyforge.doctor.sources", "platform-policy-suite"]),
    ("pin-policy-check", _guild_script("pin_policy_check.py", "--check")),
    ("pixi-lock-check", ["pixi", "lock", "--check"]),
]

_GREEN_SUMMARY = (
    "estate reconcile: generators and checks journaled\n"
    "moved paths: 1\n"
    "recommended commit:\n"
    "estate reconcile: regenerate derived surfaces and reconcile spec-surface\n"
    "\n"
    "Journal: .steward/estate-refresh/2026-10-13.json"
)


@dataclass
class FailRunner(RecordingRunner):
    """Exits ``code`` for every argv in ``fail``; every other call is RecordingRunner's."""

    fail: set[tuple[str, ...]] = field(default_factory=set)
    code: int = 2

    def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
        if tuple(argv) in self.fail:
            self.calls.append(list(argv))
            return FakeProc(argv, self.code, "", "boom")
        return super().__call__(argv, cwd)


def _journal_path(root: Path) -> Path:
    return root / ".steward/estate-refresh/2026-10-13.json"


def _generators(root: Path) -> list[tuple[str, list[str], str | None]]:
    journal = json.loads(_journal_path(root).read_text(encoding="utf-8"))
    return _build_generators(journal, root, journal_path=_journal_path(root))


def _argv_of(root: Path, label: str) -> list[str]:
    return next(argv for gen_label, argv, _ in _generators(root) if gen_label == label)


def _check_argv(name: str) -> list[str]:
    return next(argv for check_name, argv in GATING_CHECKS if check_name == name)


def _scratch_env_matrix_root(tmp_path: Path) -> tuple[Path, Path]:
    """A root holding a copy of the real script, a fixture lock and a Dream with the script's insertion anchor."""
    scratch = tmp_path / "scratch"
    (scratch / "scripts").mkdir(parents=True)
    shutil.copy2(ENV_MATRIX_SCRIPT, scratch / "scripts" / "pixi_env_matrix.py")
    lock = {
        "environments": {
            "demo": {
                "packages": {
                    "linux-64": [
                        {
                            "conda": "https://conda.anaconda.org/conda-forge/linux-64/python-3.14.7-hcd007b5_101_cp314.conda"
                        },
                    ]
                }
            }
        }
    }
    (scratch / "pixi.lock").write_text(yaml.safe_dump(lock), encoding="utf-8")
    dream = scratch / ENV_MATRIX_DREAM
    dream.parent.mkdir(parents=True)
    dream.write_text("# Dream\n\n## Fleet conventions (one vocabulary)\n\nEvidence table.\n", encoding="utf-8")
    return scratch, dream


def _run_from(root: Path, argv: list[str]) -> subprocess.CompletedProcess[str]:
    """Run an argv from ``root``, as the production runner runs a generator from the repository root."""
    return subprocess.run(argv, cwd=root, capture_output=True, text=True, check=False, timeout=120)  # noqa: S603


def test_108_1_ac1_the_env_matrix_dream_is_one_watched_constant(tmp_path: Path) -> None:
    root = _root(tmp_path)
    argv = _argv_of(root, "env-matrix")
    assert argv == [sys.executable, "scripts/pixi_env_matrix.py", "--update", "--dream", ENV_MATRIX_DREAM]
    assert ENV_MATRIX_DREAM == "docs/dreams/pyforge-unifying-strategy.md"
    assert ENV_MATRIX_DREAM in WATCH_PATHS


def test_108_1_ac2_the_generator_argv_runs_under_the_script_s_own_parser(tmp_path: Path) -> None:
    root = _root(tmp_path)
    scratch, dream = _scratch_env_matrix_root(tmp_path)
    generator = _argv_of(root, "env-matrix")
    check = _check_argv("pixi-env-matrix-check")
    check_here = [sys.executable, *check[check.index("python") + 1 :]]
    assert check_here[1:] == ["scripts/pixi_env_matrix.py", "--check", "--dream", ENV_MATRIX_DREAM]

    # The pre-108.1 argv: argparse refuses the positional Dream and writes nothing.
    before = dream.read_bytes()
    old = _run_from(scratch, [sys.executable, "scripts/pixi_env_matrix.py", "--update", ENV_MATRIX_DREAM])
    assert old.returncode == 2, old.stderr  # noqa: PLR2004
    assert "unrecognized arguments" in old.stderr
    assert dream.read_bytes() == before

    stale = _run_from(scratch, check_here)
    assert stale.returncode == 1, stale.stderr

    proc = _run_from(scratch, generator)
    assert proc.returncode == 0, proc.stderr
    text = dream.read_text(encoding="utf-8")
    assert "## Pixi environment matrix (measured)" in text
    assert "``demo``" in text
    # AC2's own words: the block's lock-sha256 is the fixture lock's digest (sha256, first 16 hex digits) ...
    digest = hashlib.sha256((scratch / "pixi.lock").read_bytes()).hexdigest()[:16]
    assert f"<!-- pixi-env-matrix:begin lock-sha256={digest} -->" in text
    # ... and the script's own --check, the oracle the gating check uses, agrees.
    current = _run_from(scratch, check_here)
    assert current.returncode == 0, current.stderr


def test_108_1_ac3_every_generator_row_carries_its_label_and_a_green_run_is_unchanged(tmp_path: Path) -> None:
    root = _root(tmp_path)
    result = run_reconcile(_deps(root, RecordingRunner()))
    assert result.ok
    rows = result.details["reconcile"]["generators"]
    assert [row["label"] for row in rows] == [label for label, _argv, _out in _generators(root)]
    assert [row["argv"] for row in rows] == [argv for _label, argv, _out in _generators(root)]
    assert all(row["exit"] == 0 and "error" not in row for row in rows)
    assert result.summary == _GREEN_SUMMARY


@pytest.mark.parametrize(
    "label",
    [
        "environment.yaml",
        "library-catalog-floors",
        "bmad-estate-catalog",
        "env-matrix",
        "docs-environments",
        "docs-pixi-tasks",
    ],
)
def test_108_1_ac4_a_failed_generator_reds_the_run_after_everything_else(tmp_path: Path, label: str) -> None:
    root = _root(tmp_path)
    failed_argv = _argv_of(root, label)
    runner = FailRunner(fail={tuple(failed_argv)})
    result = run_reconcile(_deps(root, runner))

    assert not result.ok
    assert result.details["exit_code"] == EXIT_RECONCILE_CHECKS
    # The failed generator's line, then the summary a green run prints (a failed environment.yaml export writes
    # nothing, so nothing moved).
    green = (
        _GREEN_SUMMARY.replace("moved paths: 1", "moved paths: 0") if label == "environment.yaml" else _GREEN_SUMMARY
    )
    assert result.summary == (
        f"estate reconcile: generator {label} failed (exit 2): {shlex.join(failed_argv)}\n" + green
    )

    block = result.details["reconcile"]
    labels = [row["label"] for row in block["generators"]]
    assert labels == [gen_label for gen_label, _argv, _out in _generators(root)]
    failed = [row for row in block["generators"] if "error" in row]
    assert [(row["label"], row["exit"], row["error"]) for row in failed] == [(label, 2, "non-zero exit")]
    assert [check["name"] for check in block["checks"]] == [
        *(name for name, _argv in GATING_CHECKS),
        *(name for name, _argv in WARN_CHECKS),
    ]
    saved = json.loads(_journal_path(root).read_text(encoding="utf-8"))
    # Story 152.3: the journal records each generator's argv with no machine path; nothing else differs.
    assert saved["reconcile"]["generators"] == _journal_portable(block, root)["generators"]


def test_108_1_ac4_two_failed_generators_and_a_failed_check_are_all_named(tmp_path: Path) -> None:
    root = _root(tmp_path)
    catalog = _argv_of(root, "bmad-estate-catalog")
    matrix = _argv_of(root, "env-matrix")
    lock_check = _check_argv("pixi-lock-check")
    runner = FailRunner(fail={tuple(matrix), tuple(catalog), tuple(lock_check)})
    result = run_reconcile(_deps(root, runner))

    assert not result.ok
    assert result.details["exit_code"] == EXIT_RECONCILE_CHECKS
    assert result.summary.splitlines()[:4] == [
        f"estate reconcile: generator bmad-estate-catalog failed (exit 2): {shlex.join(catalog)}",
        f"estate reconcile: generator env-matrix failed (exit 2): {shlex.join(matrix)}",
        "estate reconcile: check pixi-lock-check failed",
        "estate reconcile: generators and checks journaled",
    ]


def test_108_1_ac4_a_failed_check_alone_keeps_its_message(tmp_path: Path) -> None:
    root = _root(tmp_path)
    runner = FailRunner(fail={tuple(_check_argv("pixi-lock-check"))}, code=1)
    result = run_reconcile(_deps(root, runner))
    assert not result.ok
    assert result.summary == "estate reconcile: check pixi-lock-check failed\n" + _GREEN_SUMMARY


def test_108_1_ac5_generate_bmad_suite_still_stops_and_names_an_earlier_failure(tmp_path: Path) -> None:
    root = _root(tmp_path)
    journal = json.loads(_journal_path(root).read_text(encoding="utf-8"))
    journal["moves"] = [{"package": "bmad-method", "feature": "*", "from": "6.12.0", "to": "6.12.2"}]
    _journal_path(root).write_text(json.dumps(journal), encoding="utf-8")
    matrix = _argv_of(root, "env-matrix")
    suite = _argv_of(root, "generate-bmad-suite")
    runner = FailRunner(fail={tuple(matrix), tuple(suite)}, code=1)
    result = run_reconcile(_deps(root, runner))

    assert not result.ok
    assert result.details["exit_code"] == EXIT_RECONCILE_CHECKS
    assert result.summary.splitlines() == [
        "estate reconcile: generate-bmad-suite failed (non-zero exit): boom",
        f"estate reconcile: generator env-matrix failed (exit 1): {shlex.join(matrix)}",
    ]
    assert result.details["reconcile"]["checks"] == []
    check_argvs = {tuple(argv) for _name, argv in (*GATING_CHECKS, *WARN_CHECKS)}
    assert not any(tuple(call) in check_argvs for call in runner.calls)


def test_108_1_ac6_the_matrix_check_follows_bmad_estate_and_the_rest_are_unchanged() -> None:
    names = [name for name, _argv in GATING_CHECKS]
    assert names.index("pixi-env-matrix-check") == names.index("bmad-estate-check") + 1
    assert _check_argv("pixi-env-matrix-check") == [
        "pixi",
        "run",
        "--as-is",
        "-x",
        "-e",
        "pyforge-guild",
        "python",
        "scripts/pixi_env_matrix.py",
        "--check",
        "--dream",
        "docs/dreams/pyforge-unifying-strategy.md",
    ]
    others = [(name, argv) for name, argv in GATING_CHECKS if name != "pixi-env-matrix-check"]
    assert others == _BASE_GATING_CHECKS


def test_108_1_ac6_a_stale_matrix_reds_the_run_naming_the_check(tmp_path: Path) -> None:
    root = _root(tmp_path)
    runner = FailRunner(fail={tuple(_check_argv("pixi-env-matrix-check"))}, code=1)
    result = run_reconcile(_deps(root, runner))
    assert not result.ok
    assert result.details["exit_code"] == EXIT_RECONCILE_CHECKS
    assert result.summary.splitlines()[0] == "estate reconcile: check pixi-env-matrix-check failed"
    by_name = {check["name"]: check for check in result.details["reconcile"]["checks"]}
    assert by_name["pixi-env-matrix-check"]["exit"] == 1


# ---------------------------------------------------------------------------
# Story 108.1 review: every generator runs in an interpreter that carries what it imports
# ---------------------------------------------------------------------------


def _all_generators(root: Path) -> list[tuple[str, list[str], str | None]]:
    """Every generator, the two conditional ones included (the batch moves pixi and a bmad-* package)."""
    journal = {
        "moves": [
            {"package": "pixi", "feature": "*", "from": "0.80", "to": "0.81"},
            {"package": "bmad-method", "feature": "*", "from": "6.12.0", "to": "6.12.2"},
        ]
    }
    return _build_generators(journal, root, journal_path=_journal_path(root))


def _repo_path(*parts: str) -> str:
    # Joined, so the trigger-map meta test does not read a literal path as a file this suite opens: these are argv
    # strings, never read.
    return "/".join(parts)


def test_108_1_review_each_generator_runs_in_its_pinned_environment(tmp_path: Path) -> None:
    """The exact argv of every generator. Run by ``sys.executable`` means the duty's own env (``pixi run -e
    pyforge-steward``); the BMAD-estate catalog runs in pyforge-guild, the env that has ``pyforge.scribe``."""
    root = _root(tmp_path)
    py = sys.executable
    guild = ["pixi", "run", "--as-is", "-x", "-e", "pyforge-guild", "python"]
    assert _all_generators(root) == [
        ("environment.yaml", ["pixi", "project", "export", "conda-environment", "-e", "build"], "environment.yaml"),
        ("library-catalog-floors", [py, _repo_path("scripts", "llms_full_check.py"), "--fix-floors"], None),
        ("bmad-estate-catalog", [*guild, "-m", "pyforge.scribe.cli", "catalog", "bmad-estate", "--write"], None),
        (
            "env-matrix",
            [py, "scripts/pixi_env_matrix.py", "--update", "--dream", "docs/dreams/pyforge-unifying-strategy.md"],
            None,
        ),
        ("docs-environments", [py, _repo_path("scripts", "docs_environments.py")], None),
        ("docs-pixi-tasks", [py, _repo_path("scripts", "docs_pixi_tasks.py")], None),
        ("bump-pixi-version", [py, _repo_path("scripts", "bump_pixi_version.py")], None),
        (
            "generate-bmad-suite",
            [
                py,
                _repo_path(".agents", "scripts", "conda-forge-expert", "bmad_suite_metapackage.py"),
                "--journal",
                str(_journal_path(root)),
                "--json",
            ],
            None,
        ),
    ]


def test_108_1_review_a_module_generator_in_the_duty_s_interpreter_resolves_its_module(tmp_path: Path) -> None:
    """A ``-m`` generator run by ``sys.executable`` imports its module in the env this suite and the duty share
    (pyforge-steward). ``pyforge.scribe`` is not there, which is why the catalog generator runs in the Guild env."""
    root = _root(tmp_path)
    module_generators = [
        (label, argv[2]) for label, argv, _out in _all_generators(root) if argv[0] == sys.executable and argv[1] == "-m"
    ]
    for label, module in module_generators:
        assert importlib.util.find_spec(module.split(".")[0]) is not None, (label, module)
        assert importlib.util.find_spec(module) is not None, (label, module)


def _suite_fails_with(root: Path, stderr: str):
    journal = json.loads(_journal_path(root).read_text(encoding="utf-8"))
    journal["moves"] = [{"package": "bmad-method", "feature": "*", "from": "6.12.0", "to": "6.12.2"}]
    _journal_path(root).write_text(json.dumps(journal), encoding="utf-8")
    suite = _argv_of(root, "generate-bmad-suite")

    class Why(RecordingRunner):
        def __call__(self, argv: list[str], cwd: Path) -> FakeProc:
            if list(argv) == suite:
                self.calls.append(list(argv))
                return FakeProc(argv, 1, "", stderr)
            return super().__call__(argv, cwd)

    result = run_reconcile(_deps(root, Why()))
    step = next(s for s in result.details["reconcile"]["generators"] if s["label"] == "generate-bmad-suite")
    return result, step


def test_a_failed_suite_generator_says_why_in_the_summary_and_the_step(tmp_path: Path) -> None:
    """steward Story 100.13: the generator now exits when it cannot read the pin policy or the lock; the operator
    reads the generator's own message, not only "non-zero exit"."""
    root = _root(tmp_path)
    policy = root / "docs" / "governance" / "pin-policy.yaml"
    why = f"{policy}: holds is not a list"

    result, step = _suite_fails_with(root, why + "\n")

    assert not result.ok
    said = "docs/governance/pin-policy.yaml: holds is not a list"
    assert result.summary.splitlines()[0] == f"estate reconcile: generate-bmad-suite failed (non-zero exit): {said}"
    assert step["error"] == "non-zero exit"
    assert step["output_tail"] == said
    assert "stderr" not in step


def test_a_parser_error_keeps_the_line_that_names_the_file_and_no_machine_path_reaches_the_journal(
    tmp_path: Path,
) -> None:
    """A YAML syntax error is many lines and ends in a caret. The line worth keeping is the first, and the journal
    is tracked, so the root is cut from it as it is from every other row's tail."""
    import yaml

    root = _root(tmp_path)
    policy = root / "docs" / "governance" / "pin-policy.yaml"
    try:
        yaml.safe_load("holds: [a, b\nother: 1\n")
    except yaml.YAMLError as exc:
        stderr = f"Could not parse {policy}: {exc}\n"
    assert stderr.rstrip().splitlines()[-1].strip() == "^"

    result, step = _suite_fails_with(root, stderr)

    first = result.summary.splitlines()[0]
    assert first.startswith("estate reconcile: generate-bmad-suite failed (non-zero exit): Could not parse ")
    assert "docs/governance/pin-policy.yaml: while parsing a flow sequence" in first
    assert str(root) not in first
    assert step["output_tail"].startswith("Could not parse docs/governance/pin-policy.yaml")
    assert str(root) not in _journal_path(root).read_text(encoding="utf-8")


def test_a_usage_error_of_the_suite_generator_keeps_its_last_line(tmp_path: Path) -> None:
    """argparse prints the usage first, wrapped over several lines, and the error last."""
    root = _root(tmp_path)
    stderr = (
        "usage: bmad_suite_metapackage.py [-h] [--repo-root REPO_ROOT] [--dry-run]\n"
        "                                 [--offline] [--lock-diff REF]\n"
        "bmad_suite_metapackage.py: error: unrecognized arguments: --bogus\n"
    )

    result, step = _suite_fails_with(root, stderr)

    said = "bmad_suite_metapackage.py: error: unrecognized arguments: --bogus"
    assert step["output_tail"] == said
    assert result.summary.splitlines()[0].endswith(f"(non-zero exit): {said}")


def test_an_uncaught_error_in_the_suite_generator_keeps_its_last_line(tmp_path: Path) -> None:
    root = _root(tmp_path)
    stderr = "Traceback (most recent call last):\n  File \"x.py\", line 3, in <module>\n    boom()\nKeyError: 'holds'\n"

    result, step = _suite_fails_with(root, stderr)

    assert result.summary.splitlines()[0].endswith("(non-zero exit): KeyError: 'holds'")
    assert step["output_tail"] == "KeyError: 'holds'"


def test_reconcile_leaves_pixi_pages_and_the_env_matrix_on_demand(tmp_path: Path) -> None:
    root = _root(tmp_path)
    runner = RecordingRunner()
    result = run_reconcile(_deps(root, runner))
    assert result.ok
    joined = [" ".join(step["argv"]) for step in result.details["reconcile"]["generators"]]
    assert not any("docs_pixi_tasks.py" in line for line in joined)
    assert not any("docs_environments.py" in line for line in joined)
    assert not any("pixi_env_matrix.py" in line for line in joined)
    checks = [check["name"] for check in result.details["reconcile"]["checks"]]
    assert "pixi-env-matrix-check" not in checks
    gens = _build_generators({"moves": []}, root)
    labels = [label for label, _argv, _out in gens]
    assert "docs-pixi-tasks" not in labels
    assert "docs-environments" not in labels
    assert "env-matrix" not in labels
