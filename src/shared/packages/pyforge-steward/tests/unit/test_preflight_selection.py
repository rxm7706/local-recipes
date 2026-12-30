"""Unit tests for pyforge.steward.preflight_ci (Story 71.2, STEWRD-CAP-159).

Every repository here is a real git repository carrying a copy of the REAL
``.github/workflows/`` files and ``pixi.toml``, with one commit on
``refs/remotes/origin/main`` and a branch commit on top. The selection is read from those
workflow files at run time; the expected sets below name lanes (that is the test's oracle)
but steward holds no such table.

The Story 71.2 spec's literal lane lists were minted against an older lane graph. Four lanes
joined the graph since and have no entry in them, and each has to run wherever CI's own rule
says it does:

* ``pyforge-doctor-aggregate-scripts-test`` -- ``detectors.yml``'s ``scripts-suite`` job runs it
  on every pull request, so it belongs with the always-on lanes;
* ``scripts-lib-test`` -- the same job's third step (steward Story 103.3), always-on for the same
  reason;
* ``pyforge-deps-test`` -- the same job's fourth step (steward Story 71.14), always-on for the same
  reason;
* ``pages-check`` -- herald Story 27.5 replaced ``pr-preflight``'s always-on ``site-check`` leg with
  ``pages-check``, selected when ``pages.yml``'s ``pull_request`` ``paths`` fire (Story 102.2).
  ``site-check`` retired with ``docsite/`` (herald Story 43.7); ``pages-check`` is the one build check.

Likewise ``docs/how-to/**`` is one of ``pages.yml``'s trigger paths, so a ``docs/how-to/``
diff also fires the three ``docs-site-validate-*`` lanes. The tests assert the spec's lanes
exactly and these additions explicitly.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import tomllib
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import pytest
import yaml

from pyforge.steward import preflight, preflight_ci

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
INVOKING_ENV = "pyforge-guild"

_NOOP_INSTALL = lambda _env: 0  # noqa: E731
_SERIAL = {"jobs": 1, "install_environment": _NOOP_INSTALL}


def _depends_on_closure(lanes: Sequence[preflight.Lane], tasks: frozenset[str]) -> set[str]:
    """The tasks of every lane that waits, directly or through other lanes, on a lane of one of ``tasks``."""
    by_key = {(lane.task, lane.environment): lane for lane in lanes}

    def waits(lane: preflight.Lane, seen: frozenset[tuple[str, str]]) -> bool:
        for dep in lane.depends_on:
            if dep[0] in tasks:
                return True
            if dep in by_key and dep not in seen and waits(by_key[dep], seen | {dep}):
                return True
        return False

    return {lane.task for lane in lanes if waits(lane, frozenset())}


def _run_journal_record(repo: Path) -> dict:
    lines = (repo / preflight.JOURNAL_RELATIVE).read_text(encoding="utf-8").strip().splitlines()
    records = [json.loads(line) for line in lines if line.strip()]
    return next(record for record in reversed(records) if "lanes" in record)


STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
# Story 136.9: lint-types.yml's job also runs the two named-test steps of Story 136.6, so they are its lanes too.
LINT = {
    "ruff",
    "ruff-format",
    "mypy",
    "target-version-check",
    "precommit-config-check",
    "steward-share-tree-test",
    "scribe-plane-and-portal-test",
}
SPEC_ALWAYS_ON = {"detectors-ci", "pyforge-doctor-scripts-test", "docs-map-render-test", "docs-gen-test"}
# Story 157.2: the full preflight's blocking prove-rows lane has no CI counterpart (it needs the station environments).
ALWAYS_ON_SINCE_SPEC = {
    "pyforge-doctor-aggregate-scripts-test",
    "scripts-lib-test",
    "pyforge-deps-test",
    "preflight-prove-rows",
}
DOCS_SITE_VALIDATE = {"docs-site-validate-links", "docs-site-validate-sidebar-order", "docs-site-validate-sidebar"}
PAGES_CHECK_LEAVES = {"pages-check", "pages-build", "docs-site-install"}
GATES = {f"pyforge-{s}-coverage-gate" for s in STATIONS}
# Story 117.2: a gate is selected exactly when its suite is -- the gate step lives in the station job and reads
# the suite's own coverage report (coverage-gates.yml retired).
MATRIX_WORKFLOW_FIXTURE = (
    REPO_ROOT
    / "src"
    / "shared"
    / "packages"
    / "pyforge-steward"
    / "tests"
    / "fixtures"
    / "workflows"
    / "coverage-gates-matrix.yml"
)


# Story 117.4: stations whose suite runs as a package half and a live-tree half; Story 124.2 split every one.
LIVE_SPLIT = STATIONS
# Story 124.2 (STEWRD-CAP-175): pyforge-core's and the kit's halves, each its own CI job. The lane is the
# half: the whole-suite tasks are cmd-less aggregates the preflight expands to these leaves (Story 124.1).
CORE_PACKAGE = "pyforge-core-package-test"
CORE_LIVE = "pyforge-core-live-test"
KIT_PACKAGE = "pyforge-testing-kit-package-test"
KIT_LIVE = "pyforge-testing-kit-live-test"
# The `changes` output that fires each of those halves' jobs; core's live-tree half keeps `core`
# (CORE-CAP-8: every station's change fires it).
KERNEL_HALVES = (
    ("core_package", CORE_PACKAGE),
    ("core", CORE_LIVE),
    ("testing_kit", KIT_PACKAGE),
    ("testing_kit_live", KIT_LIVE),
)


def live(station: str) -> str:
    return f"pyforge-{station}-live-test"


def gates_of(chosen: set[str]) -> set[str]:
    return {f"pyforge-{s}-coverage-gate" for s in STATIONS if f"pyforge-{s}-test" in chosen}


NO_CI_COUNTERPART = {"docs-map-render-test", "docs-gen-test", "preflight-prove-rows"}
# Herald Story 45.1, carried to the live half by Story 124.2: herald-live-test runs docs-site-install, then herald's
# live-tree half (its built-site tests build Astro), so a herald live job that fires runs the install too.
HERALD_JOB_INSTALL = {"docs-site-install"}
ALWAYS_ON = SPEC_ALWAYS_ON | ALWAYS_ON_SINCE_SPEC

STEWARD_PLACEHOLDER = "src/shared/packages/pyforge-steward/placeholder.txt"
REGISTRY_REL = "docs/governance/ci-surfaces.yaml"
LINT_RUNNER_REL = "scripts/lint_types.py"
# Steward Story 153.2: the lane docs/governance/ci-surfaces.yaml names as the local twin of Platform CI's `checks` and
# `test` jobs; it runs when those jobs would.
PLATFORM_TWIN = "platform-ci-local-test"


# ---------------------------------------------------------------------------
# Fixture repositories
# ---------------------------------------------------------------------------


def _git(repo: Path, *args: str) -> str:
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }
    for leaked in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        env.pop(leaked, None)
    result = subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
        cwd=repo,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def _write(repo: Path, relative: str, text: str = "x\n") -> None:
    path = repo / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


WorkflowEdit = tuple[str, str, str]  # (workflow file, old text, new text)


def make_repo(
    tmp_path: Path,
    branch_files: Mapping[str, str],
    *,
    with_base: bool = True,
    edits: Sequence[WorkflowEdit] = (),
    extra_workflows: Mapping[str, str] | None = None,
    registry: str | None = None,
) -> Path:
    """Real workflows + pixi.toml + the CI-surfaces registry, a base commit (``refs/remotes/origin/main``), a branch
    commit.

    ``edits`` rewrite the FIXTURE's copy of a workflow (never the real file) before the base
    commit, so the diff under test stays the branch's own. The selection reads
    ``docs/governance/ci-surfaces.yaml`` for the local twins it names (steward Story 153.2); ``registry`` replaces the
    fixture's copy of it."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    shutil.copytree(REPO_ROOT / ".github" / "workflows", repo / ".github" / "workflows")
    for name, text in (extra_workflows or {}).items():
        # A workflow the live tree no longer carries but whose shape a test still exercises (Story 117.2
        # retired coverage-gates.yml; its fromJSON matrix is the one matrix-expansion case these tests have).
        (repo / ".github" / "workflows" / name).write_text(text, encoding="utf-8")
    for name, old, new in edits:
        path = repo / ".github" / "workflows" / name
        text = path.read_text(encoding="utf-8")
        assert old in text, f"{old!r} not in {name}"
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
    shutil.copy(REPO_ROOT / "pixi.toml", repo / "pixi.toml")
    # Steward Story 153.2's review: a touched run reads the platform tree the lint runner checks from the runner.
    _write(repo, LINT_RUNNER_REL, (REPO_ROOT / LINT_RUNNER_REL).read_text(encoding="utf-8"))
    _write(
        repo,
        REGISTRY_REL,
        (REPO_ROOT / REGISTRY_REL).read_text(encoding="utf-8") if registry is None else registry,
    )
    _write(repo, STEWARD_PLACEHOLDER)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    if with_base:
        _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "-b", "feature")
    for relative, text in branch_files.items():
        _write(repo, relative, text)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "branch", "--allow-empty")
    return repo


def lanes_and_pixi(repo: Path) -> tuple[list[preflight.Lane], dict]:
    pixi = tomllib.loads((repo / "pixi.toml").read_text(encoding="utf-8"))
    return preflight.list_preflight_lanes(pixi, invoking_env=INVOKING_ENV), pixi


def select(repo: Path) -> preflight_ci.Selection:
    lanes, pixi = lanes_and_pixi(repo)
    return preflight_ci.select_lanes(repo, lanes, pixi)


def selected_tasks(selection: preflight_ci.Selection) -> set[str]:
    return {v.task for v in selection.verdicts if v.selected}


def selected_lanes(selection: preflight_ci.Selection) -> list[preflight.LaneKey]:
    """The selected lanes, each its ``(task, environment)``: one task may run in two environments
    (atlas Story 31.1's second ``mypy``), so a count of lanes never collapses to task names (Story 103.5)."""
    return [(v.task, v.environment) for v in selection.verdicts if v.selected]


def verdict(selection: preflight_ci.Selection, task: str) -> preflight_ci.LaneVerdict:
    return next(v for v in selection.verdicts if v.task == task)


def suite(station: str) -> str:
    return f"pyforge-{station}-test"


def gate(station: str) -> str:
    return f"pyforge-{station}-coverage-gate"


@pytest.fixture(scope="module")
def all_tasks() -> set[str]:
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    return {lane.task for lane in preflight.list_preflight_lanes(pixi, invoking_env=INVOKING_ENV)}


# ---------------------------------------------------------------------------
# GitHub's filter-pattern rules
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("patterns", "path", "expected"),
    [
        (["src/*.py"], "src/a.py", True),
        (["src/*.py"], "src/pkg/a.py", False),  # `*` stops at `/` (fnmatch would match)
        (["src/**"], "src/pkg/deep/a.py", True),  # `**` crosses it
        (["src/**"], "other/a.py", False),
        (["**/*.md"], "docs/dreams/a.md", True),
        (["**.md"], "a/b.md", True),
        (["src/shared/packages/pyforge-*/**"], "src/shared/packages/pyforge-marshal/x/y.py", True),
        (["src/shared/packages/pyforge-*/**"], "src/shared/packages/django-pyforge/x.py", False),
        (
            ["scripts/conda-forge-packaging-inventory-operations_*.py"],
            "scripts/conda-forge-packaging-inventory-operations_a.py",
            True,
        ),
        (["scripts/*"], "scripts/container-gates/x", False),
        (["pixi.toml"], "pixi.toml", True),
        (["pixi.toml"], "sub/pixi.toml", False),
        (["docs/**", "!docs/dreams/**"], "docs/dreams/a.md", False),  # a later `!` excludes
        (["docs/**", "!docs/dreams/**"], "docs/how-to/a.md", True),
        (["a?c"], "ac", True),  # `?` is zero or one of the preceding character
        (["a?c"], "abc", False),
        (["ab+c"], "abbbc", True),
        (["file[0-9].txt"], "file7.txt", True),
        (["file[!0-9].txt"], "file7.txt", False),
    ],
)
def test_filter_matches_follows_github_rules(patterns: list[str], path: str, expected: bool) -> None:
    assert preflight_ci.filter_matches(patterns, path) is expected


# ---------------------------------------------------------------------------
# Reading a lane's CI counterpart out of a run: text
# ---------------------------------------------------------------------------


class _L:
    def __init__(self, task: str, environment: str = INVOKING_ENV) -> None:
        self.task, self.environment = task, environment


PIXI_FIXTURE = tomllib.loads(
    """
[feature.guild-tasks.tasks.parent]
depends-on = ["child"]

[feature.guild-tasks.tasks.child]
cmd = "python scripts/tool.py --scope repo"

[feature.guild-tasks.tasks.gate]
cmd = "python scripts/gate.py --base origin/main --suites unit"

[feature.guild-tasks.tasks.two-step]
cmd = "pytest a/tests -q && pytest b/tests -q"
"""
)


@pytest.mark.parametrize(
    ("task", "lane_env", "text", "expected"),
    [
        ("child", INVOKING_ENV, "pixi run --frozen -e pyforge-guild parent", True),  # depends-on closure
        ("child", INVOKING_ENV, "pixi run --frozen -e pyforge-guild child", True),  # its own task
        ("parent", INVOKING_ENV, "pixi run --frozen -e pyforge-guild child", False),  # not the other direction
        ("child", INVOKING_ENV, "# pixi run parent\necho hi", False),  # a comment is not a step
        ("child", INVOKING_ENV, "${{ steps.py.outputs.cmd }} scripts/tool.py --scope repo 2>&1 | tee out", True),
        ("child", INVOKING_ENV, "python scripts/tool.py --list", False),  # same script, other flags
        ("child", INVOKING_ENV, "python scripts/tool.py --scope other", False),  # same flag, other value
        ("gate", "s", 'pixi run -e s python scripts/gate.py \\\n --base "$BASE" --suites unit', True),  # dynamic value
        (
            "gate",
            "s",
            "pixi run -e other python scripts/gate.py --base x --suites unit",
            False,
        ),  # env must equal the lane's
        ("two-step", INVOKING_ENV, "pytest a/tests -q", False),  # every `&&` segment must be there
        ("two-step", INVOKING_ENV, "pytest a/tests -q\npytest b/tests -q", True),
    ],
)
def test_step_matches_task_closure_or_own_command_line(task: str, lane_env: str, text: str, expected: bool) -> None:
    assert preflight_ci._step_matches(_L(task, lane_env), text, PIXI_FIXTURE) is expected


# ---------------------------------------------------------------------------
# I/O matrix: one station, shared surface, CFE only, Dream only, docs-site
# ---------------------------------------------------------------------------


@pytest.mark.usefixtures("workflow_changes_bash")
def test_marshal_only_branch_selects_marshal_core_and_always_on_lanes(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"src/shared/packages/pyforge-marshal/src/x.py": "x = 1\n"})
    selection = select(repo)
    chosen = selected_tasks(selection)
    # Core's live-tree half: every station's change fires it (CORE-CAP-8).
    assert chosen >= LINT | SPEC_ALWAYS_ON | ALWAYS_ON_SINCE_SPEC | {
        CORE_LIVE,
        suite("marshal"),
        live("marshal"),
        gate("marshal"),
        live("atlas"),  # Story 124.2: the `src/shared/packages` readers are each station's live-tree half
        live("doctor"),  # Story 117.4: doctor's `src` readers are its live-tree half
        live("scribe"),
    }
    # Story 124.2: no other package half runs on a marshal-only diff.
    assert not chosen & ({suite(s) for s in STATIONS if s != "marshal"} | {CORE_PACKAGE, KIT_PACKAGE})
    assert selection.all_reason is None


@pytest.mark.usefixtures("workflow_changes_bash")
def test_marshal_selection_journals_the_workflow_and_rule_that_skipped_each_lane(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"src/shared/packages/pyforge-marshal/src/x.py": "x = 1\n"})
    journal = select(repo).to_journal()
    skipped = {entry["lane"]: entry for entry in journal["skipped"]}
    # Count lanes, each its (task, environment), never task names (Story 103.5).
    journaled = [(e["lane"], e["environment"]) for e in [*journal["selected"], *journal["skipped"]]]
    assert len(set(journaled)) == len(journaled) == len(lanes_and_pixi(repo)[0])
    assert all(entry["workflow"] and entry["rule"] for entry in skipped.values())
    assert skipped[suite("warden")]["workflow"] == "pyforge-station-tests.yml"
    assert "needs.changes.outputs.warden" in skipped[suite("warden")]["rule"]
    assert (
        skipped[gate("warden")]["workflow"] == "pyforge-station-tests.yml"
    )  # Story 117.2: the gate rides its suite's job
    assert skipped["test-ci-meta"]["workflow"] == "cfe-regression-net.yml"
    assert "needs.changes.outputs.run" in skipped["test-ci-meta"]["rule"]
    assert skipped[KIT_PACKAGE]["workflow"] == "pyforge-station-tests.yml"
    assert {e["lane"] for e in journal["selected"]} >= {"docs-map-render-test", "docs-gen-test"}
    assert "no CI counterpart" in next(e for e in journal["selected"] if e["lane"] == "docs-gen-test")["reason"]


def test_pixi_toml_triggers_lint_and_station_lanes_not_pages(tmp_path: Path) -> None:
    """``pixi.toml`` is not a ``pages.yml`` path (Story 102.2); it no longer selects pages-check. It fires herald's job,
    whose step runs docs-site-install before herald's suite (herald Story 45.1), so the install is selected and the
    build is not."""
    repo = make_repo(tmp_path, {"pixi.toml": (REPO_ROOT / "pixi.toml").read_text(encoding="utf-8") + "\n# touched\n"})
    chosen = selected_tasks(select(repo))
    assert ALWAYS_ON <= chosen
    assert LINT <= chosen
    assert not (chosen & (PAGES_CHECK_LEAVES - HERALD_JOB_INSTALL))
    assert {suite("herald")} | HERALD_JOB_INSTALL <= chosen
    assert not (chosen & DOCS_SITE_VALIDATE)
    assert chosen & GATES == gates_of(chosen)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_cfe_only_branch_selects_the_lanes_station_tests_reads(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {".agents/skills/conda-forge-expert/scripts/x.py": "x = 1\n"})
    chosen = selected_tasks(select(repo))
    assert ALWAYS_ON <= chosen
    assert chosen & GATES == gates_of(chosen)
    assert {
        live("atlas"),  # Story 117.4 / 124.2: the skill readers are the live-tree halves
        live("doctor"),
        live("herald"),
        live("marshal"),
        live("mason"),
        live("steward"),
        live("warden"),
    } <= chosen
    assert not chosen & {suite(s) for s in STATIONS}  # no package half reads .claude/
    assert "test-ci-meta" in chosen  # Story 164.11: the conda-forge-expert net fires on the skill's real folder


@pytest.mark.usefixtures("workflow_changes_bash")
def test_dream_only_branch_selects_the_always_on_lanes(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"docs/dreams/a-dream.md": "# dream\n"})
    chosen = selected_tasks(select(repo))
    assert SPEC_ALWAYS_ON <= chosen
    # ``docs/dreams/**`` is outside ``pages.yml``'s twelve published-input paths (Story 102.2).
    assert chosen == (
        ALWAYS_ON
        | {live("doctor"), live("herald"), live("marshal"), live("steward")}  # Story 117.4 / 124.2: docs/dreams readers
        | HERALD_JOB_INSTALL
        | _spurious_lint_tasks_from_station_tests_changes(repo)
    )
    assert not (chosen & LINT - _spurious_lint_tasks_from_station_tests_changes(repo))
    assert "test-ci-meta" not in chosen and chosen & GATES == gates_of(chosen)


def test_pages_check_leaves_carry_dependency_edges_from_pixi() -> None:
    pixi = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    by_task = {lane.task: lane for lane in preflight.list_preflight_lanes(pixi, invoking_env=INVOKING_ENV)}
    for name in PAGES_CHECK_LEAVES:
        assert name in by_task
    assert by_task["pages-check"].depends_on == (("pages-build", "site"),)
    assert set(by_task["pages-build"].depends_on) == {("docs-site-install", "site")}


@pytest.mark.usefixtures("workflow_changes_bash")
def test_docs_site_branch_selects_the_docs_site_validators_and_the_always_on_lanes(tmp_path: Path) -> None:
    """herald Story 43.7: ``docs-site/`` is the one generator (``docsite/`` retired), so a change there is the one that
    fires the Pages lanes and the herald suite."""
    repo = make_repo(tmp_path, {"docs-site/page.html": "<p>x</p>\n"})
    assert selected_tasks(select(repo)) == (
        ALWAYS_ON
        | DOCS_SITE_VALIDATE
        | PAGES_CHECK_LEAVES
        | {live("herald")}  # Story 124.2: the docs-site readers are herald's live-tree half; no gate rides it
        | {live("doctor")}  # doctor Story 89.5: its roster-copy scan reads the code and configuration under docs-site/
        | _spurious_lint_tasks_from_station_tests_changes(repo)
    )


@pytest.mark.usefixtures("workflow_changes_bash")
def test_django_pyforge_branch_selects_kit_steward_doctor_marshal_and_core(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"src/shared/packages/django-pyforge/src/x.py": "x = 1\n"})
    selection = select(repo)
    chosen = selected_tasks(selection)
    assert {
        KIT_PACKAGE,  # the kit's lane guard pins its rule, django-pyforge included, on both halves
        KIT_LIVE,
        live("steward"),  # Story 117.4 / 124.2: the django-pyforge readers are the live-tree halves
        live("doctor"),
        live("marshal"),
        CORE_LIVE,
    } <= chosen
    assert chosen - NO_CI_COUNTERPART == oracle_selection(repo, tmp_path)


def test_django_herald_branch_selects_steward_and_herald(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"src/shared/packages/django-herald/src/x.py": "x = 1\n"})
    chosen = selected_tasks(select(repo))
    assert {live("steward"), live("herald")} <= chosen  # Story 117.4 / 124.2


def test_lint_types_only_branch_selects_steward(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"scripts/lint_types.py": "# touched\n"})
    chosen = selected_tasks(select(repo))
    assert live("steward") in chosen  # Story 117.4: test_lint_types_django_tables.py is a live-tree module


# ---------------------------------------------------------------------------
# Parity oracle: the workflows' own rules, evaluated independently of preflight_ci
# ---------------------------------------------------------------------------


def _oracle_segment(segment: str) -> re.Pattern[str]:
    return re.compile("".join("[^/]*" if char == "*" else re.escape(char) for char in segment))


def _oracle_match(pattern: list[str], segments: list[str]) -> bool:
    if not pattern:
        return not segments
    if pattern[0] == "**":
        if len(pattern) == 1:
            return bool(segments)
        return any(_oracle_match(pattern[1:], segments[i:]) for i in range(len(segments) + 1))
    return (
        bool(segments)
        and bool(_oracle_segment(pattern[0]).fullmatch(segments[0]))
        and _oracle_match(pattern[1:], segments[1:])
    )


def _oracle_fires(repo: Path, workflow: str, changed: list[str], tmp_path: Path | None = None) -> bool:
    data = yaml.safe_load((repo / ".github" / "workflows" / workflow).read_text(encoding="utf-8"))
    paths = data[True]["pull_request"]
    jobs = data.get("jobs") or {}
    if (not paths or "paths" not in paths) and "changes" in jobs and tmp_path is not None:
        outputs = _oracle_outputs(repo, workflow, tmp_path)
        if "run" in outputs:
            return outputs.get("run") == "true"
        return True
    if not paths or "paths" not in paths:
        return True
    return any(_oracle_match(p.split("/"), c.split("/")) for p in paths["paths"] for c in changed)


def _oracle_main_push_fires(repo: Path, workflow: str, changed: list[str]) -> bool:
    """Story 117.48: whether the push to main that merges ``changed`` starts the workflow (its ``on.push`` paths)."""
    data = yaml.safe_load((repo / ".github" / "workflows" / workflow).read_text(encoding="utf-8"))
    push = data[True]["push"]
    assert "main" in push["branches"]
    return any(_oracle_match(p.split("/"), c.split("/")) for p in push["paths"] for c in changed)


def _oracle_push_fires(repo: Path, workflow: str, changed: list[str]) -> bool:
    data = yaml.safe_load((repo / ".github" / "workflows" / workflow).read_text(encoding="utf-8"))
    triggers = data.get("on", data.get(True))
    if not isinstance(triggers, dict):
        return False
    push = triggers.get("push")
    if not isinstance(push, dict) or "paths" not in push:
        return False
    return any(preflight_ci.filter_matches(push["paths"], path) for path in changed)


# Story 98.1: the station-tests `changes` step's shell lists script paths (e.g.
# `scripts/target_version_check.py`) that also appear in lint-types pixi task
# commands. preflight_ci treats that filter script as a lane host, so those
# lint subtasks run whenever station-tests fires even though lint-types.yml does
# not. The oracle below mirrors that seam so parity tests stay honest.
_LINT_TASK_SCRIPT_PATHS: dict[str, str] = {
    "target-version-check": "scripts/target_version_check.py",
    "precommit-config-check": "scripts/precommit_config_check.py",
}


def _station_tests_changes_script(repo: Path) -> str:
    data = yaml.safe_load((repo / ".github" / "workflows" / "pyforge-station-tests.yml").read_text(encoding="utf-8"))
    step = next(s for s in data["jobs"]["changes"]["steps"] if "run" in s)
    return step["run"]


def _spurious_lint_tasks_from_station_tests_changes(repo: Path) -> set[str]:
    script = _station_tests_changes_script(repo)
    return {task for task, path in _LINT_TASK_SCRIPT_PATHS.items() if path in script}


def _oracle_outputs(repo: Path, workflow: str, tmp_path: Path) -> dict[str, str]:
    """Run the workflow's own `changes` shell against the fixture repository."""
    data = yaml.safe_load((repo / ".github" / "workflows" / workflow).read_text(encoding="utf-8"))
    step = next(s for s in data["jobs"]["changes"]["steps"] if "run" in s)
    output = tmp_path / f"oracle-{workflow}.out"
    output.write_text("", encoding="utf-8")
    script = step["run"].replace("${{ github.event_name }}", "pull_request")
    subprocess.run(
        ["bash", "-e", "-c", script],
        cwd=repo,
        env={**os.environ, "GITHUB_BASE_REF": "main", "GITHUB_OUTPUT": str(output)},
        check=True,
        capture_output=True,
    )
    return dict(line.split("=", 1) for line in output.read_text(encoding="utf-8").splitlines() if "=" in line)


def _oracle_lint_types_runs(repo: Path, tmp_path: Path, changed: list[str]) -> bool:
    """Story 155.5: lint-types.yml reports on every pull request and decides in its own `changes` job whether the
    lint job runs (its old `on.pull_request.paths` list moved there, so a required check never waits). A workflow
    copy that still filters by path keeps the old reading."""
    data = yaml.safe_load((repo / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    if "changes" not in data.get("jobs", {}):
        return _oracle_fires(repo, "lint-types.yml", changed)
    return _oracle_outputs(repo, "lint-types.yml", tmp_path).get("run") == "true"


def oracle_selection(repo: Path, tmp_path: Path) -> set[str]:
    """The lanes the workflows' own rules run for the committed diff. The job -> lane pairs
    below are the TEST's reading of the workflows; steward holds none of them."""
    changed = [p for p in _git(repo, "diff", "--name-only", "refs/remotes/origin/main...HEAD").splitlines() if p]
    chosen: set[str] = set()
    if _oracle_lint_types_runs(repo, tmp_path, changed):
        chosen |= LINT
    chosen |= {
        "detectors-ci",
        "pyforge-doctor-scripts-test",
        "pyforge-doctor-aggregate-scripts-test",
        "scripts-lib-test",
        "pyforge-deps-test",
    }  # no paths filter
    if _oracle_fires(repo, "cfe-regression-net.yml", changed, tmp_path):
        chosen.add("test-ci-meta")  # Story 117.8 (ruling D1): the PR runs the CFE meta lane; the full net runs on main
    if _oracle_main_push_fires(repo, "cfe-regression-net.yml", changed):
        chosen.add("test-ci")  # Story 117.48: the full net's twin runs when the push to main that merges the diff would
    if _oracle_fires(repo, "platform-ci.yml", changed, tmp_path):
        # Story 153.2: the registry names this lane the twin of the `checks` and `test` jobs, which run on every pull
        # request the workflow fires for while no pause is set.
        chosen.add(PLATFORM_TWIN)
    if _oracle_fires(repo, "pages.yml", changed, tmp_path):
        chosen |= DOCS_SITE_VALIDATE | PAGES_CHECK_LEAVES
    if _oracle_fires(repo, "pyforge-station-tests.yml", changed, tmp_path):
        out = _oracle_outputs(repo, "pyforge-station-tests.yml", tmp_path)
        for key, lane in [*KERNEL_HALVES, *((s, suite(s)) for s in STATIONS)]:
            if out.get(key) == "true":
                chosen.add(lane)
        if out.get("herald_live") == "true":
            chosen |= HERALD_JOB_INSTALL  # herald-live-test runs the install, then the live half (45.1, 124.2)
        for s in LIVE_SPLIT:  # Story 117.4: the live-tree half fires on what its modules read
            if out.get(f"{s}_live") == "true":
                chosen.add(live(s))
    chosen |= gates_of(chosen)  # Story 117.2: the gate step is in the station job; it fires with the suite
    if _oracle_fires(repo, "pyforge-station-tests.yml", changed, tmp_path):
        chosen |= _spurious_lint_tasks_from_station_tests_changes(repo)
    return chosen


@pytest.mark.parametrize(
    "files",
    [
        {"src/shared/packages/pyforge-marshal/src/x.py": "x\n"},
        {"pixi.toml": (REPO_ROOT / "pixi.toml").read_text(encoding="utf-8") + "\n# touched\n"},
        {".agents/skills/conda-forge-expert/scripts/x.py": "x\n"},
        {"docs/dreams/a-dream.md": "# dream\n"},
        {"docs-site/page.html": "<p>x</p>\n"},
        {"src/shared/packages/pyforge-core/src/x.py": "x\n", "src/shared/packages/pyforge-herald/src/y.py": "y\n"},
        {"presentations/deck/a.md": "x\n"},
        {"scripts/tests/test_x.py": "x\n"},
        {"README.md": "x\n"},
        {"src/shared/packages/django-pyforge/src/x.py": "x\n"},
        {"src/shared/packages/django-herald/src/x.py": "x\n"},
        {"scripts/lint_types.py": "# touched\n"},
        # Story 164.11: one commit changes a file of an estate skill and one of a locked skill.
        {".agents/skills/conda-forge-expert/SKILL.md": "x\n", ".agents/skills/bmad-build/SKILL.md": "x\n"},
    ],
    ids=[
        "marshal",
        "pixi",
        "cfe",
        "dream",
        "docs-site",
        "core+herald",
        "presentations",
        "atlas-extra",
        "readme-only",
        "django-pyforge",
        "django-herald",
        "lint-types",
        "estate+locked-skill",
    ],
)
@pytest.mark.usefixtures("workflow_changes_bash")
def test_selection_equals_the_lanes_the_workflows_own_rules_select(tmp_path: Path, files: dict[str, str]) -> None:
    repo = make_repo(tmp_path, files)
    selection = select(repo)
    assert selection.all_reason is None
    assert selected_tasks(selection) - NO_CI_COUNTERPART == oracle_selection(repo, tmp_path)
    assert NO_CI_COUNTERPART <= selected_tasks(selection)


# ---------------------------------------------------------------------------
# Anything the reader cannot evaluate runs the lane, and the journal says why
# ---------------------------------------------------------------------------


def test_no_base_ref_selects_every_lane_and_journals_why(tmp_path: Path, all_tasks: set[str]) -> None:
    repo = make_repo(tmp_path, {"docs/dreams/a-dream.md": "# dream\n"}, with_base=False)
    selection = select(repo)
    assert selected_tasks(selection) == all_tasks
    journal = selection.to_journal()
    assert journal["mode"] == "all"
    assert "refs/remotes/origin/main" in journal["all_reason"]
    assert journal["skipped"] == []


def test_a_short_origin_main_is_not_the_base(tmp_path: Path, all_tasks: set[str]) -> None:
    """Only the full ref counts: a local branch named `origin/main` must not stand in for it."""
    repo = make_repo(tmp_path, {"docs/dreams/a-dream.md": "# dream\n"}, with_base=False)
    _git(repo, "branch", "origin/main", "main")
    assert selected_tasks(select(repo)) == all_tasks


def test_unrecognised_paths_ignore_runs_that_workflows_lane_and_names_the_rule(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"docs/dreams/a-dream.md": "# dream\n"},
        edits=[("cfe-regression-net.yml", "  pull_request:\n", "  pull_request:\n    paths-ignore:\n      - '**'\n")],
    )
    selection = select(repo)
    assert "test-ci-meta" in selected_tasks(selection)
    assert "paths-ignore" in verdict(selection, "test-ci-meta").reason
    assert "cfe-regression-net.yml" in verdict(selection, "test-ci-meta").reason


@pytest.mark.usefixtures("workflow_changes_bash")
def test_unrecognised_job_if_runs_that_job_s_lane_and_names_the_rule(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"src/shared/packages/pyforge-marshal/src/x.py": "x\n"},
        edits=[
            (
                "pyforge-station-tests.yml",
                "&& (needs.changes.outputs.marshal == 'true')) }}",
                "&& (needs.changes.outputs.marshal == 'true' && github.actor != 'nobody')) }}",
            )
        ],
    )
    selection = select(repo)
    chosen = selected_tasks(selection)
    assert suite("marshal") in chosen
    assert suite("warden") not in chosen  # warden did not change; its own `if:` is still read
    assert "github.actor" in verdict(selection, suite("marshal")).reason


def test_unexpandable_matrix_selects_every_gate_and_names_the_rule(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"src/shared/packages/pyforge-warden/src/x.py": "x\n"},
        extra_workflows={"coverage-gates.yml": MATRIX_WORKFLOW_FIXTURE.read_text(encoding="utf-8")},
        edits=[
            (
                "coverage-gates.yml",
                "${{ fromJSON(needs.changes.outputs.stations) }}",
                "${{ fromJSON(github.event.inputs.stations) }}",
            )
        ],
    )
    selection = select(repo)
    assert GATES <= selected_tasks(selection)
    assert "strategy.matrix.station" in verdict(selection, gate("marshal")).reason


def test_a_failing_changes_step_runs_its_workflow_s_lanes(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"src/shared/packages/pyforge-warden/src/x.py": "x\n"},
        edits=[("pyforge-station-tests.yml", "set -euo pipefail", "exit 3")],
    )
    selection = select(repo)
    station_lanes = {lane for _, lane in KERNEL_HALVES} | {suite(s) for s in STATIONS} | {live(s) for s in STATIONS}
    assert station_lanes <= selected_tasks(selection)
    assert "exited 3" in verdict(selection, suite("atlas")).reason
    # Another workflow's lanes are still decided by their own rules.
    assert "test-ci-meta" not in selected_tasks(selection)
    # Story 117.2: every gate rides its suite's job, so a failing `changes` step runs every gate with every suite.
    assert GATES <= selected_tasks(selection)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_unreadable_changes_output_runs_its_workflow_s_lanes(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"src/shared/packages/pyforge-warden/src/x.py": "x\n"},
        edits=[
            (
                "pyforge-station-tests.yml",
                'echo "core=$CORE_CHANGED" >> "$GITHUB_OUTPUT"',
                'echo "not an output line" >> "$GITHUB_OUTPUT"',
            )
        ],
    )
    selection = select(repo)
    assert suite("atlas") in selected_tasks(selection)
    assert "unreadable GITHUB_OUTPUT" in verdict(selection, suite("atlas")).reason


def test_a_job_output_that_is_not_a_run_step_output_is_unevaluable(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        {"src/shared/packages/pyforge-warden/src/x.py": "x\n"},
        extra_workflows={"coverage-gates.yml": MATRIX_WORKFLOW_FIXTURE.read_text(encoding="utf-8")},
        edits=[
            (
                "coverage-gates.yml",
                "stations: ${{ steps.filter.outputs.stations }}",
                "stations: ${{ steps.nope.outputs.stations }}",
            )
        ],
    )
    selection = select(repo)
    assert GATES <= selected_tasks(selection)
    # marshal's suite does not fire on a warden src diff, so its gate's verdict is the fixture matrix's own.
    assert "not a run step's output" in verdict(selection, gate("marshal")).reason


# ---------------------------------------------------------------------------
# A dirty tree can only add lanes
# ---------------------------------------------------------------------------

MARSHAL_ONLY = {"src/shared/packages/pyforge-marshal/src/x.py": "x = 1\n"}
STEWARD_LANES = {suite("steward"), gate("steward")}


def _dirty_untracked(repo: Path) -> None:
    _write(repo, "src/shared/packages/pyforge-steward/src/new.py")


def _dirty_staged(repo: Path) -> None:
    _write(repo, "src/shared/packages/pyforge-steward/src/new.py")
    _git(repo, "add", "src/shared/packages/pyforge-steward/src/new.py")


def _dirty_unstaged(repo: Path) -> None:
    _write(repo, STEWARD_PLACEHOLDER, "changed\n")


@pytest.mark.parametrize(
    "dirty", [_dirty_untracked, _dirty_staged, _dirty_unstaged], ids=["untracked", "staged", "unstaged"]
)
@pytest.mark.usefixtures("workflow_changes_bash")
def test_dirty_steward_file_adds_the_steward_lanes(tmp_path: Path, dirty: Callable[[Path], None]) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    clean = selected_tasks(select(repo))
    assert not clean & STEWARD_LANES
    dirty(repo)
    selection = select(repo)
    chosen = selected_tasks(selection)
    assert clean <= chosen
    assert STEWARD_LANES <= chosen
    if dirty is not _dirty_unstaged:
        assert live("herald") in chosen  # Story 124.2: herald's steward/src readers are its live-tree half
    assert selection.dirty_paths and "src/shared/packages/pyforge-steward" in selection.dirty_paths[0]


def test_dirty_tree_leaves_the_real_repository_untouched(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    _dirty_untracked(repo)
    before = (_git(repo, "status", "--porcelain"), _git(repo, "rev-parse", "HEAD"), _git(repo, "for-each-ref"))
    select(repo)
    after = (_git(repo, "status", "--porcelain"), _git(repo, "rev-parse", "HEAD"), _git(repo, "for-each-ref"))
    assert before == after


def test_a_dirty_revert_never_removes_a_committed_lane(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    committed = selected_tasks(select(repo))
    (repo / "src/shared/packages/pyforge-marshal/src/x.py").unlink()  # the working tree undoes the branch's change
    assert committed <= selected_tasks(select(repo))


def test_gitignored_files_do_not_count_as_dirty(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    _write(repo, ".gitignore", ".steward/\n")
    _git(repo, "add", ".gitignore")
    _git(repo, "commit", "-q", "-m", "ignore")
    clean = selected_tasks(select(repo))
    _write(repo, ".steward/preflight-runs.jsonl", "{}\n")
    assert selected_tasks(select(repo)) == clean


# ---------------------------------------------------------------------------
# run_preflight runs only the selected lanes and journals the selection
# ---------------------------------------------------------------------------


def test_run_preflight_runs_selected_lanes_in_order_and_journals_the_selection(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    lanes, _ = lanes_and_pixi(repo)
    ran: list[preflight.LaneKey] = []

    def fake_run(lane: preflight.Lane) -> int:
        ran.append((lane.task, lane.environment))
        return 0

    code = preflight.run_preflight(repo, invoking_env=INVOKING_ENV, run_lane=fake_run, **_SERIAL)
    assert code == preflight.EXIT_OK
    expected = selected_lanes(select(repo))
    assert len(set(expected)) == len(expected)  # each lane once, a task in two environments twice
    assert set(ran) == set(expected)
    # declaration order kept
    assert ran == [(lane.task, lane.environment) for lane in lanes if (lane.task, lane.environment) in expected]

    record = _run_journal_record(repo)
    assert [(entry["task"], entry["environment"]) for entry in record["lanes"]] == ran
    selection = record["selection"]
    assert selection["mode"] == "diff"
    assert [(e["lane"], e["environment"]) for e in selection["selected"]] == expected
    assert len(selection["skipped"]) == len(lanes) - len(expected)
    assert all(e["workflow"] and e["rule"] for e in selection["skipped"])


def test_run_preflight_with_no_base_ref_runs_every_lane(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, MARSHAL_ONLY, with_base=False)
    lanes, _ = lanes_and_pixi(repo)
    ran: list[str] = []
    code = preflight.run_preflight(
        repo, invoking_env=INVOKING_ENV, run_lane=lambda lane: ran.append(lane.task) or 0, **_SERIAL
    )
    assert code == preflight.EXIT_OK
    declared = [lane.task for lane in lanes]
    assert sorted(ran) == sorted(declared)
    # Story 117.30: a lane that waits on an alone-tail lane runs after that lane's tail, which runs once nothing else
    # can start, so those lanes run last.
    after_tail = _depends_on_closure(lanes, preflight.ALONE_TAIL_TASKS)
    assert after_tail, "the declared lane list has a lane that waits on an alone tail (doctor's coverage gate)"
    assert set(ran[-len(after_tail) :]) == after_tail, (after_tail, ran)
    # Story 105.1's review and re-review: every other lane outside the docs-site set runs at its declared position
    # among them, and the docs-site lanes trade turns among themselves, docs-site-install first.
    kept = [task for task in declared if task not in after_tail]
    ran_kept = [task for task in ran if task not in after_tail]
    for position, task in enumerate(kept):
        if task not in preflight.DOCS_SITE_TASKS:
            assert ran_kept[position] == task, (position, task, ran)
    docs_site = [task for task in ran if task in preflight.DOCS_SITE_TASKS]
    assert docs_site[0] == "docs-site-install", docs_site
    record = _run_journal_record(repo)
    assert record["selection"]["mode"] == "all"
    assert "refs/remotes/origin/main" in record["selection"]["all_reason"]


def test_static_service_mutex_keys_reads_workflow_services(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write(
        repo,
        ".github/workflows/w.yml",
        "on:\n  pull_request:\n    paths: ['**']\n"
        "jobs:\n  j:\n    services:\n      postgres:\n        image: pgvector/pgvector:pg17\n"
        "    steps:\n      - run: pixi run --frozen -e pyforge-guild lane-a\n",
    )
    _write(
        repo,
        "pixi.toml",
        '[feature.guild-tasks.tasks.lane-a]\ncmd = "true"\n',
    )
    lane = preflight.Lane(task="lane-a", environment="pyforge-guild")
    pixi = tomllib.loads((repo / "pixi.toml").read_text(encoding="utf-8"))
    keys = preflight_ci.static_service_mutex_keys(repo, [lane], pixi)
    assert keys[("lane-a", "pyforge-guild")] == "services:postgres"


def test_service_mutex_keys_follows_ci_firing_site(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _write(
        repo,
        ".github/workflows/w.yml",
        "on:\n  pull_request:\n    paths: ['**']\n"
        "jobs:\n  j:\n    services:\n      redis:\n        image: redis:7\n"
        "    steps:\n      - run: pixi run --frozen -e pyforge-guild lane-b\n",
    )
    _write(
        repo,
        "pixi.toml",
        '[feature.guild-tasks.tasks.lane-b]\ncmd = "true"\n',
    )
    _write(repo, "touch.txt", "x\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "base")
    _git(repo, "update-ref", "refs/remotes/origin/main", "HEAD")
    _git(repo, "checkout", "-q", "-b", "feature")
    _write(repo, "touch.txt", "y\n")
    _git(repo, "add", "touch.txt")
    _git(repo, "commit", "-q", "-m", "branch")

    lane = preflight.Lane(task="lane-b", environment="pyforge-guild")
    pixi = tomllib.loads((repo / "pixi.toml").read_text(encoding="utf-8"))
    assert preflight_ci.lane_service_mutex_key(repo, lane, pixi) == "services:redis"
    keys = preflight_ci.service_mutex_keys(repo, [lane], pixi)
    assert keys[("lane-b", "pyforge-guild")] == "services:redis"


def test_pages_yml_push_fires_pages_check_for_tutorials(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"docs/tutorials/a.md": "# a\n"})
    lanes, pixi = lanes_and_pixi(repo)
    lane = next(item for item in lanes if item.task == "pages-check")
    assert "pages-check" in selected_tasks(select(repo))
    assert "pages.yml" in preflight_ci.firing_workflows_for_lane(repo, lane, pixi)


def test_pages_yml_push_does_not_fire_for_dream_only(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"docs/dreams/a-dream.md": "# dream\n"})
    lanes, pixi = lanes_and_pixi(repo)
    lane = next(item for item in lanes if item.task == "pages-check")
    assert "pages.yml" not in preflight_ci.firing_workflows_for_lane(repo, lane, pixi)


def test_a_repository_without_workflows_still_selects_every_lane(tmp_path: Path) -> None:
    """Not a git repository at all: nothing can be read, so nothing is skipped."""
    pixi_path = tmp_path / "pixi.toml"
    pixi_path.write_text(
        "[feature.guild-tasks.tasks.pr-preflight-lanes]\ndepends-on = ['a', 'b']\n"
        "[feature.guild-tasks.tasks.a]\ncmd = 'true'\n[feature.guild-tasks.tasks.b]\ncmd = 'true'\n",
        encoding="utf-8",
    )
    ran: list[str] = []
    assert (
        preflight.run_preflight(
            tmp_path, pixi_path=pixi_path, run_lane=lambda lane: ran.append(lane.task) or 0, **_SERIAL
        )
        == 0
    )
    assert ran == ["a", "b"]


# --- the pause-only gate shape (steward 102.3's re-review) ----------------------------------------


class _GateState:
    """The two readers ``_eval_ci_if_expression`` reaches: the CI variables and a ``needs`` output."""

    def __init__(self, ci_vars: Mapping[str, str], outputs: Mapping[str, str]) -> None:
        self._vars = ci_vars
        self._outputs = outputs

    def ci_var_lookup(self, name: str) -> str:
        return self._vars.get(name, "")

    def _needs_output(self, workflow, job, dep: str, name: str) -> str:
        return self._outputs[f"{dep}.{name}"]


def _pages_deploy_if() -> str:
    """The live ``pages.deploy`` gate, as the renderer writes it (``dispatch: pause-only``)."""
    workflow = yaml.safe_load((REPO_ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8"))
    return preflight_ci._normalize_condition(workflow["jobs"]["deploy"]["if"])


def _gate(text: str, *, event: str = "pull_request", ci_vars: Mapping[str, str] | None = None, changed: str = "true"):
    return preflight_ci._eval_ci_if_expression(
        text,
        registry={},
        context={"github.event_name": event},
        state=_GateState(ci_vars or {}, {"build.changed": changed}),
        workflow=preflight_ci.Workflow(file="pages.yml", data={}),
        job_id="deploy",
        job={"needs": "build"},
    )


def test_the_pause_only_gate_is_read_not_unevaluable() -> None:
    """The lane evaluator reads ``(dispatch || (pauses)) && (inner)``: a ``||`` nested under ``&&``
    recurses and ``github.ref`` is an atom. A pull request is never on ``refs/heads/main``, so the
    deploy gate is false under the simulated event, paused or not."""
    text = _pages_deploy_if()
    assert "github.ref == 'refs/heads/main'" in text and text.startswith("(github.event_name == 'workflow_dispatch'")
    assert _gate(text) is False
    assert _gate(text, ci_vars={"PAUSE_PAGES": "true"}) is False


@pytest.mark.parametrize(
    ("text", "ci_vars", "expected"),
    [
        ("(github.event_name == 'pull_request' || (vars.P != 'true')) && (github.ref != 'refs/heads/main')", {}, True),
        ("(github.event_name == 'push' || (vars.P != 'true')) && (needs.build.outputs.changed == 'true')", {}, True),
        (
            "(github.event_name == 'push' || (vars.P != 'true')) && (needs.build.outputs.changed == 'true')",
            {"P": "true"},
            False,
        ),
        (
            "github.event_name == 'push' || (vars.P != 'true' && (github.ref == 'refs/heads/main' || vars.Q == 'x'))",
            {"Q": "x"},
            True,
        ),
        (
            "github.event_name == 'push' || (vars.P != 'true' && (github.ref == 'refs/heads/main' || vars.Q == 'x'))",
            {},
            False,
        ),
    ],
    ids=["ref-ne", "needs-under-or-group", "paused", "deeper-nesting-true", "deeper-nesting-false"],
)
def test_nested_groups_evaluate_as_github_does(text: str, ci_vars: dict, expected: bool) -> None:
    assert _gate(text, ci_vars=ci_vars) is expected


@pytest.mark.parametrize(
    ("text", "event"),
    [
        ("github.ref == 'refs/pull/12/merge'", "pull_request"),  # a pull request's ref carries its number
        ("vars.P != 'true' && github.ref == 'refs/heads/main'", "push"),  # only the simulated event is known
        ("vars.P != 'true' && github.ref_name == 'main'", "pull_request"),  # outside the grammar still says so
    ],
    ids=["pr-ref-literal", "not-a-pull-request", "unknown-atom"],
)
def test_a_ref_the_simulation_cannot_know_stays_unevaluable(text: str, event: str) -> None:
    with pytest.raises(preflight_ci._Unevaluable):
        _gate(text, event=event)


def test_a_ref_atom_on_a_push_only_site_is_unevaluable() -> None:
    """102.3's lane-B re-review: a push-only workflow is judged through ``on.push``, where the ref after the
    merge is the branch's own, so ``github.ref == 'refs/heads/main'`` must not read False there (its lane
    would never be selected): it is unevaluable, and the lane runs and says why."""
    text = "vars.P != 'true' && github.ref == 'refs/heads/main'"
    with pytest.raises(preflight_ci._Unevaluable, match="needs the run's own ref"):
        preflight_ci._eval_ci_if_expression(
            text,
            registry={},
            context={"github.event_name": "pull_request", preflight_ci._TRIGGER_KEY: "push"},
            state=_GateState({}, {}),
            workflow=preflight_ci.Workflow(file="push-only.yml", data={}),
            job_id="publish",
            job={},
        )

    class _Holder:
        ci_registry: dict = {}

        def _context(self) -> dict[str, str]:
            return {"github.event_name": "pull_request"}

        def ci_var_lookup(self, name: str) -> str:
            return ""

    job = {"if": "${{ " + text + " }}", "steps": [{"run": "true"}]}
    push_only = preflight_ci.Workflow(
        file="push-only.yml", data={"on": {"push": {"branches": ["main"]}}, "jobs": {"publish": job}}
    )
    with pytest.raises(preflight_ci._Unevaluable):
        preflight_ci._State._job_holds(_Holder(), push_only, "publish", job)  # type: ignore[arg-type]
    pull_request = preflight_ci.Workflow(file="pr.yml", data={"on": {"pull_request": {}}, "jobs": {"publish": job}})
    holds, _ = preflight_ci._State._job_holds(_Holder(), pull_request, "publish", job)  # type: ignore[arg-type]
    assert holds is False  # a pull request's ref is never refs/heads/main


# ---------------------------------------------------------------------------
# Steward Story 153.2 (CAP-159 amended 2026-11-29): a CI job's registered local twin is a lane
# ---------------------------------------------------------------------------

PLATFORM_TEST_FILE = "src/platform/tests/test_openfeature_file_flags.py"
PLATFORM_FLAGS = "src/platform/config/flags.json"
# Story 153.1: the lint-types job's ruff legs cover src/platform, so a platform-only diff runs them.
LINT_LEAVES = {"ruff", "ruff-format", "mypy"}


def _registry_without_twin(twin: str) -> str:
    """The real registry with every row's ``local_twin`` naming ``twin`` removed."""
    data = yaml.safe_load((REPO_ROOT / REGISTRY_REL).read_text(encoding="utf-8"))
    for row in data["surfaces"]:
        if str(row.get("local_twin") or "").split()[:1] == [twin]:
            del row["local_twin"]
    return yaml.safe_dump(data, sort_keys=False)


@pytest.mark.parametrize("path", [PLATFORM_TEST_FILE, PLATFORM_FLAGS], ids=["platform-test-file", "flags-json"])
def test_a_platform_diff_selects_the_platform_ci_twin_and_the_lint_legs(tmp_path: Path, path: str) -> None:
    """AC1 (153.2) and AC4 (153.1). Mutation: drop the registry read from the selection -- the twin's reason stops
    naming Platform CI's job."""
    repo = make_repo(tmp_path, {path: "{}\n" if path.endswith(".json") else "x = 1\n"})
    selection = select(repo)
    assert selection.all_reason is None
    twin = verdict(selection, PLATFORM_TWIN)
    assert twin.selected
    assert "platform-ci.yml" in twin.reason and "local twin" in twin.reason
    assert LINT_LEAVES <= selected_tasks(selection)  # lint-types.yml fires on src/platform/** (153.1)


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_single_station_diff_does_not_select_the_platform_ci_twin(tmp_path: Path) -> None:
    """AC1: a diff inside one station tree that Platform CI's paths do not name leaves the twin to no one -- CI would
    not run Platform CI, so neither does the preflight."""
    repo = make_repo(tmp_path, MARSHAL_ONLY)
    twin = verdict(select(repo), PLATFORM_TWIN)
    assert not twin.selected
    assert twin.workflow == "platform-ci.yml"
    assert "needs.changes.outputs.run" in twin.rule


def test_a_registry_whose_platform_rows_name_no_twin_selects_no_twin_lane(tmp_path: Path) -> None:
    """AC2: the match reads the registry. With no row naming ``platform-ci-local-test``, no Platform CI job is its
    counterpart: the lane is judged as one no CI step runs (CAP-159's rule), never as Platform CI's twin."""
    repo = make_repo(tmp_path, {PLATFORM_TEST_FILE: "x = 1\n"}, registry=_registry_without_twin(PLATFORM_TWIN))
    selection = select(repo)
    assert not [v.task for v in selection.verdicts if "local twin" in v.reason]
    twin = verdict(selection, PLATFORM_TWIN)
    assert preflight.NO_CI_COUNTERPART in twin.reason
    assert "platform-ci.yml" not in twin.reason + twin.workflow + twin.rule


def test_the_selection_code_names_no_platform_ci_path_or_job() -> None:
    """AC2: the selection holds no Platform CI path or job name of its own; the registry and the workflow do."""
    import inspect

    sources = [
        inspect.getsource(obj)
        for obj in (
            preflight_ci._State,
            preflight_ci._select,
            preflight_ci.select_lanes,
            preflight_ci.select_lanes_for_paths,
            preflight_ci._outcome,
            preflight_ci.twin_jobs,
        )
    ]
    for source in sources:
        assert "platform" not in source.lower()
        assert "'checks'" not in source and '"checks"' not in source


def test_twin_jobs_reads_each_ci_job_row_s_first_twin_word() -> None:
    registry = {
        "surfaces": [
            {
                "id": "w.a",
                "workflow": ".github/workflows/w.yml",
                "job": "a",
                "kind": "ci-job",
                "local_twin": "lane --x",
            },
            {"id": "w.b", "workflow": ".github/workflows/w.yml", "job": "b", "kind": "ci-job", "local_twin": "lane"},
            {"id": "w.c", "workflow": ".github/workflows/w.yml", "job": "c", "kind": "ci-job", "local_twin": "other"},
            {"id": "w", "workflow": ".github/workflows/w.yml", "kind": "workflow", "local_twin": "lane"},
            {"id": "w.d", "workflow": ".github/workflows/w.yml", "job": "d", "kind": "ci-job", "local_twin": "  "},
            {"id": "w.e", "workflow": ".github/workflows/w.yml", "job": "e", "kind": "ci-job"},
            "not a row",
        ]
    }
    assert preflight_ci.twin_jobs(registry, "lane") == {("w.yml", "a"): "w.a", ("w.yml", "b"): "w.b"}
    assert preflight_ci.twin_jobs(registry, "nothing") == {}
    assert preflight_ci.twin_jobs({}, "lane") == {}


def _registry_without_trigger(*row_ids: str) -> str:
    """The real registry with the ``trigger`` key removed from the rows ``row_ids`` name."""
    data = yaml.safe_load((REPO_ROOT / REGISTRY_REL).read_text(encoding="utf-8"))
    for row in data["surfaces"]:
        if isinstance(row, dict) and row.get("id") in row_ids:
            row.pop("trigger", None)
    return yaml.safe_dump(data, sort_keys=False)


def test_a_twin_runs_only_when_its_job_s_own_if_holds(tmp_path: Path) -> None:
    """CI's own rules decide, the job's ``if:`` among them: Platform CI's ``container`` job runs on a push to main,
    never on a pull request, so its twin (``platform-ci-local``, as the registry names it) is not selected for a
    platform diff even though the workflow fires. Its row waives a lane (Story 117.48), so the bare task is never
    judged as that push."""
    repo = make_repo(tmp_path, {PLATFORM_TEST_FILE: "x = 1\n"})
    _, pixi = lanes_and_pixi(repo)
    lane = _L("platform-ci-local")
    selection = preflight_ci.select_lanes(repo, [lane], pixi)
    (only,) = selection.verdicts
    assert not only.selected
    assert only.workflow == "platform-ci.yml"
    assert "'container'" in only.rule and "evaluates to False" in only.rule


# ---------------------------------------------------------------------------
# Steward Story 117.48 (CAP-159 amended 2026-12-04): a twin of a job that runs only on main is judged as the push
# ---------------------------------------------------------------------------

CFE_NET_TWIN = "test-ci"
CFE_NET_ROW = "cfe-regression-net.cfe-regression-net"
CFE_SCRIPT = ".agents/skills/conda-forge-expert/scripts/x.py"


def _cfe_lanes(repo: Path) -> tuple[list[preflight.Lane], dict]:
    lanes, pixi = lanes_and_pixi(repo)
    return [lane for lane in lanes if lane.task in (CFE_NET_TWIN, "test-ci-meta")], pixi


def test_the_full_cfe_net_is_a_lane_of_pr_preflight_in_cfe() -> None:
    """AC1: ``pr-preflight-lanes`` runs ``test-ci`` in the ``cfe`` environment, beside ``test-ci-meta`` in the Guild."""
    lanes, _ = lanes_and_pixi(REPO_ROOT)
    keys = {(lane.task, lane.environment) for lane in lanes}
    assert {(CFE_NET_TWIN, "cfe"), ("test-ci-meta", INVOKING_ENV)} <= keys


@pytest.mark.parametrize("path", [CFE_SCRIPT, "pixi.lock"], ids=["cfe-script", "pixi-lock"])
def test_a_diff_the_push_to_main_runs_the_net_for_selects_its_twin(tmp_path: Path, path: str) -> None:
    """AC2: the full net's job never runs on a pull request, so its twin is judged as the push to main: a path its
    ``on.push`` names selects it, and a touched run keeps it. Mutation: judge the twin through ``on.pull_request``
    (drop the main-only branch of ``sites_for``) -- the job's ``if:`` is false there and the lane is never selected."""
    repo = make_repo(tmp_path, {path: "x = 1\n"})
    lanes, pixi = _cfe_lanes(repo)
    selection = preflight_ci.select_lanes(repo, lanes, pixi)
    net = verdict(selection, CFE_NET_TWIN)
    assert net.selected
    assert "on the push to main" in net.reason and CFE_NET_ROW in net.reason
    cut = preflight.touched_cut(repo, [lane for lane in lanes if selection.is_selected(lane)], pixi, selection)
    kept = {key[0]: why for key, why in cut.reasons}
    assert CFE_NET_TWIN in kept
    assert "runs only on main" in kept[CFE_NET_TWIN]


def test_a_diff_the_push_to_main_does_not_run_the_net_for_leaves_its_twin_out(tmp_path: Path) -> None:
    """AC2: a path the workflow's ``on.push`` does not name selects no full net, as main would run none."""
    repo = make_repo(tmp_path, {"docs/how-to/x.md": "x\n"})
    lanes, pixi = _cfe_lanes(repo)
    net = verdict(preflight_ci.select_lanes(repo, lanes, pixi), CFE_NET_TWIN)
    assert not net.selected
    assert net.workflow == "cfe-regression-net.yml"
    assert "on.push.paths" in net.rule


def test_a_twin_row_without_trigger_main_is_judged_as_a_pull_request(tmp_path: Path) -> None:
    """AC2, the trap: read as a pull request's job, the full net's ``if:`` (``github.event_name != 'pull_request'``)
    is false, so without the row's ``trigger: main`` the twin is never selected, whatever the diff."""
    repo = make_repo(tmp_path, {CFE_SCRIPT: "x = 1\n"}, registry=_registry_without_trigger(CFE_NET_ROW))
    lanes, pixi = _cfe_lanes(repo)
    net = verdict(preflight_ci.select_lanes(repo, lanes, pixi), CFE_NET_TWIN)
    assert not net.selected
    assert "evaluates to False" in net.rule


def test_main_only_twin_jobs_reads_the_rows_that_say_trigger_main() -> None:
    registry = {
        "surfaces": [
            {"id": "w.a", "workflow": ".github/workflows/w.yml", "job": "a", "kind": "ci-job", "local_twin": "lane"},
            {
                "id": "w.b",
                "workflow": ".github/workflows/w.yml",
                "job": "b",
                "kind": "ci-job",
                "local_twin": "lane --x",
                "trigger": "main",
            },
            {"id": "w.c", "workflow": ".github/workflows/w.yml", "job": "c", "kind": "ci-job", "trigger": "main"},
        ]
    }
    assert preflight_ci.main_only_twin_jobs(registry, "lane") == frozenset({("w.yml", "b")})
    assert preflight_ci.main_only_twin_jobs(registry, "other") == frozenset()
    registry["surfaces"][1]["local_twin_waived"] = "needs a container engine"
    assert preflight_ci.main_only_twin_jobs(registry, "lane") == frozenset()  # a waived row stands for no lane


def test_a_waived_image_build_makes_no_lane_a_main_only_twin() -> None:
    """Story 117.48's review: the image rows' twins share the first word ``platform-ci-local``, and their rows waive a
    lane, so the bare task is judged as no push; only the full net's ``test-ci`` is a main-only twin."""
    registry = yaml.safe_load((REPO_ROOT / REGISTRY_REL).read_text(encoding="utf-8"))
    assert preflight_ci.main_only_twin_jobs(registry, "platform-ci-local") == frozenset()
    assert preflight_ci.main_only_twin_jobs(registry, "pyforge-steward-guild-image-build") == frozenset()
    assert preflight_ci.main_only_twin_jobs(registry, CFE_NET_TWIN) == frozenset(
        {("cfe-regression-net.yml", "cfe-regression-net")}
    )


def test_a_twin_lane_holds_no_service_mutex(tmp_path: Path) -> None:
    """The twin brings up its own PostgreSQL and Redis on its own ports under its own lock, so Platform CI's
    ``services:`` give it no service key (static or from the firing site)."""
    repo = make_repo(tmp_path, {PLATFORM_TEST_FILE: "x = 1\n"})
    _, pixi = lanes_and_pixi(repo)
    lane = _L(PLATFORM_TWIN)
    assert preflight_ci.static_service_mutex_keys(repo, [lane], pixi) == {(PLATFORM_TWIN, INVOKING_ENV): None}
    assert preflight_ci.lane_service_mutex_key(repo, lane, pixi) is None


# ---------------------------------------------------------------------------
# Steward Story 153.2 review fixes: the shared-package diffs, the touched scope, the twin's environments
# ---------------------------------------------------------------------------

STEWARD_SOURCE = "src/shared/packages/pyforge-steward/src/pyforge/steward/x.py"
CORE_SOURCE = "src/shared/packages/pyforge-core/src/pyforge/core/x.py"
DJANGO_SOURCE = "src/shared/packages/django-marshal/src/x.py"


def _touched_reasons(repo: Path) -> tuple[bool, dict[str, str]]:
    """The twin's full-scope verdict, and each lane a touched run keeps (by task) with why."""
    lanes, pixi = lanes_and_pixi(repo)
    selection = preflight_ci.select_lanes(repo, lanes, pixi)
    cut = preflight.touched_cut(repo, [lane for lane in lanes if selection.is_selected(lane)], pixi, selection)
    return verdict(selection, PLATFORM_TWIN).selected, {key[0]: why for key, why in cut.reasons}


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_steward_only_diff_selects_the_platform_ci_twin_in_a_full_run(tmp_path: Path) -> None:
    """Platform CI's own paths name ``src/shared/packages/pyforge-steward/**``, so CI runs its jobs for a steward-only
    diff, and so does a full preflight."""
    repo = make_repo(tmp_path, {STEWARD_SOURCE: "x = 1\n"})
    twin = verdict(select(repo), PLATFORM_TWIN)
    assert twin.selected
    assert "platform-ci.yml" in twin.reason


@pytest.mark.usefixtures("workflow_changes_bash")
@pytest.mark.parametrize("path", [PLATFORM_TEST_FILE, PLATFORM_FLAGS], ids=["platform-test-file", "flags-json"])
def test_a_touched_run_keeps_the_twin_and_the_ruff_legs_for_a_platform_diff(tmp_path: Path, path: str) -> None:
    """The twin's CI jobs run in ``src/platform`` (their ``defaults.run.working-directory``), and ``lint-types`` checks
    ``src/platform``, so a diff there keeps both in a touched run -- ``flags.json`` included, which is no Python."""
    repo = make_repo(tmp_path, {path: "{}\n" if path.endswith(".json") else "x = 1\n"})
    selected, kept = _touched_reasons(repo)
    assert selected
    assert PLATFORM_TWIN in kept
    assert "src/platform" in kept[PLATFORM_TWIN] and "working-directory" in kept[PLATFORM_TWIN]
    assert {"ruff", "ruff-format"} <= kept.keys()
    assert "src/platform" in kept["ruff"]


@pytest.mark.usefixtures("workflow_changes_bash")
@pytest.mark.parametrize("path", [STEWARD_SOURCE, CORE_SOURCE, DJANGO_SOURCE], ids=["steward", "core", "django"])
def test_a_touched_run_leaves_the_twin_to_ci_for_a_shared_package_diff(tmp_path: Path, path: str) -> None:
    """Platform CI fires on these shared packages, so a full run selects the twin; they are not the platform's own
    files, so a touched run defers it to CI."""
    repo = make_repo(tmp_path, {path: "x = 1\n"})
    selected, kept = _touched_reasons(repo)
    assert selected
    assert PLATFORM_TWIN not in kept


def test_twin_working_directories_reads_the_job_s_then_the_workflow_s_defaults() -> None:
    registry = {
        "surfaces": [
            {"id": "w.a", "workflow": ".github/workflows/w.yml", "job": "a", "kind": "ci-job", "local_twin": "lane"},
            {"id": "w.b", "workflow": ".github/workflows/w.yml", "job": "b", "kind": "ci-job", "local_twin": "lane"},
            {"id": "v.c", "workflow": ".github/workflows/v.yml", "job": "c", "kind": "ci-job", "local_twin": "lane"},
            {"id": "w.d", "workflow": ".github/workflows/w.yml", "job": "d", "kind": "ci-job", "local_twin": "other"},
        ]
    }
    workflows = [
        preflight_ci.Workflow(
            file="w.yml",
            data={
                "defaults": {"run": {"working-directory": "pkg"}},
                "jobs": {
                    "a": {"defaults": {"run": {"working-directory": "./src/app/"}}, "steps": []},
                    "b": {"steps": []},
                    "d": {"defaults": {"run": {"working-directory": "elsewhere"}}, "steps": []},
                },
            },
        ),
        preflight_ci.Workflow(file="v.yml", data={"jobs": {"c": {"steps": []}}}),
    ]
    assert preflight_ci.twin_working_directories(registry, workflows, "lane") == ("src/app", "pkg")
    assert preflight_ci.twin_working_directories(registry, workflows, "nothing") == ()


def test_the_lint_runner_s_platform_root_is_read_from_lint_types(tmp_path: Path) -> None:
    """The fixture carries the real ``scripts/lint_types.py``; its ``PLATFORM_DIR`` is the one declaration."""
    repo = make_repo(tmp_path, {})
    _, pixi = lanes_and_pixi(repo)
    assert preflight_ci.lint_types_platform_roots(repo, pixi) == ("src/platform",)
    (repo / LINT_RUNNER_REL).write_text("ROOT = None\n", encoding="utf-8")
    assert preflight_ci.lint_types_platform_roots(repo, pixi) == ()


def _install_order(repo: Path) -> list[str]:
    events: list[str] = []
    code = preflight.run_preflight(
        repo,
        invoking_env=INVOKING_ENV,
        jobs=1,
        critical_path=False,  # declaration order, and no flag read from the fixture's tree
        install_environment=lambda environment: events.append(f"install {environment}") or 0,
        run_lane=lambda lane: events.append(f"run {lane.task}") or 0,
    )
    assert code == preflight.EXIT_OK
    return events


def test_the_twin_s_environments_install_in_the_serial_phase_before_any_lane(tmp_path: Path) -> None:
    """CAP-159: every environment installs, one at a time, before any lane starts -- the twin's own platform
    environments included, read from its registry rows, so its script's install finds them current."""
    events = _install_order(make_repo(tmp_path, {PLATFORM_TEST_FILE: "x = 1\n"}))
    first_run = next(i for i, event in enumerate(events) if event.startswith("run "))
    installed = [event.removeprefix("install ") for event in events[:first_run]]
    assert {"platform-ci-test", "platform-dev"} <= set(installed)
    assert not [event for event in events[first_run:] if event.startswith("install ")]
    assert f"run {PLATFORM_TWIN}" in events


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_run_without_the_twin_installs_none_of_its_environments(tmp_path: Path) -> None:
    events = _install_order(make_repo(tmp_path, MARSHAL_ONLY))
    assert f"run {PLATFORM_TWIN}" not in events
    assert not {"install platform-ci-test", "install platform-dev"} & set(events)


# ---------------------------------------------------------------------------
# Story 155.5 (STEWRD-CAP-165, amended 2026-11-29; ruling D20): lint-types reports on every pull request
# ---------------------------------------------------------------------------


@pytest.mark.usefixtures("workflow_changes_bash")
def test_preflight_ci_selects_lint_types_through_its_changes_job_for_a_package_change(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"src/shared/packages/pyforge-marshal/src/x.py": "x\n"})

    selection = select(repo)

    assert LINT <= selected_tasks(selection)
    data = yaml.safe_load((repo / ".github" / "workflows" / "lint-types.yml").read_text(encoding="utf-8"))
    assert "paths" not in (data[True].get("pull_request") or {}), "lint-types.yml still filters pull_request by path"


@pytest.mark.usefixtures("workflow_changes_bash")
def test_preflight_ci_skips_lint_types_through_its_changes_job_for_a_recipes_only_change(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, {"recipes/example/recipe.yaml": "package: {name: x}\n"})

    selection = select(repo)

    assert not (LINT - {"target-version-check", "precommit-config-check"}) & selected_tasks(selection)
    assert oracle_selection(repo, tmp_path) == selected_tasks(selection) - NO_CI_COUNTERPART


@pytest.mark.usefixtures("workflow_changes_bash")
def test_a_skill_edit_selects_the_cfe_net_and_a_planted_harness_filter_does_not(tmp_path: Path) -> None:
    """Steward Story 164.11: an edit of the skill's real folder selects the net's pull-request lane; the same edit
    under a filter planted below the harness link (the old `.claude/skills/<skill>/**`) selects none."""
    files = {".agents/skills/conda-forge-expert/SKILL.md": "x\n", ".agents/skills/bmad-build/SKILL.md": "x\n"}
    (tmp_path / "real").mkdir()
    (tmp_path / "planted").mkdir()
    assert "test-ci-meta" in selected_tasks(select(make_repo(tmp_path / "real", files)))
    text = (REPO_ROOT / ".github" / "workflows" / "cfe-regression-net.yml").read_text(encoding="utf-8")
    edit = ("cfe-regression-net.yml", ".agents/skills/conda-forge-expert/**", ".claude/skills/conda-forge-expert/**")
    assert text.count(edit[1]) == 1  # on.push; pull_request always starts (Story 241.1)
    planted = make_repo(
        tmp_path / "planted",
        files,
        edits=[
            edit,
            ("cfe-regression-net.yml", ".agents/skills/conda-forge-expert \\", ".claude/skills/conda-forge-expert \\"),
        ],
    )
    assert "test-ci-meta" not in selected_tasks(select(planted))


def _select_for_a_link(tmp_path: Path, folder: str, skill: str) -> list[preflight.LaneKey]:
    """The lanes selected for a branch whose one change is the link ``<folder>/<skill>``."""
    tmp_path.mkdir()
    repo = make_repo(tmp_path, {})
    link = repo / folder / skill
    link.parent.mkdir(parents=True)
    link.symlink_to(f"../../.agents/skills/{skill}")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "link")
    selection = select(repo)
    assert selection.all_reason is None
    assert list(selection.changed_paths) == [f"{folder}/{skill}"]
    return selected_lanes(selection)


@pytest.mark.usefixtures("workflow_changes_bash")
@pytest.mark.parametrize("skill", ["bmad-build", "bmad-agent-po", "conda-forge-expert", "pyforge-scribe"])
def test_a_devin_link_selects_the_lanes_its_claude_twin_selects(tmp_path: Path, skill: str) -> None:
    """Steward Story 173.4: a name outside the tree (``bmad-build``), a persona, the recipe skill, a station skill."""
    claude = _select_for_a_link(tmp_path / "claude", ".claude/skills", skill)
    devin = _select_for_a_link(tmp_path / "devin", ".devin/skills", skill)

    assert live("scribe") in {task for task, _env in claude}, "the .claude link selects no station's live half"
    assert devin == claude


# ---------------------------------------------------------------------------
# Story 71.15 (CAP-159, operator ruling (co)): a branch bound for the execution branch is judged against that branch
# ---------------------------------------------------------------------------

EXECUTION = "bmad-v7-execution-2026-12-11"
#: What the execution branch carries past main: station code in two stations, so a diff read against main fires wide.
EXECUTION_STACK = {
    "src/shared/packages/pyforge-marshal/src/x.py": "x = 1\n",
    "src/shared/packages/pyforge-doctor/src/x.py": "x = 1\n",
}
#: The planted branch's own change: planning records only.
PLANNING_ONLY = {"_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/story-x-plan.md": "# a plan\n"}


def _bound_for_execution(tmp_path: Path) -> Path:
    """``origin/main`` -> the execution branch's stack (``origin/<EXECUTION>``) -> a planning-only commit on top."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    repo = make_repo(tmp_path, EXECUTION_STACK)
    _git(repo, "update-ref", f"refs/remotes/origin/{EXECUTION}", "HEAD")
    for relative, text in PLANNING_ONLY.items():
        _write(repo, relative, text)
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "planning")
    return repo


def _ci_into_execution(tmp_path: Path) -> list[preflight.LaneKey]:
    """The oracle: what CI selects for the planted branch's pull request into the execution branch. CI's ``changes``
    jobs diff against the pull request's base, so this reads the same commits with the execution tip standing as the
    only base the variable-free reader knows (``origin/main``)."""
    repo = _bound_for_execution(tmp_path)
    _git(repo, "update-ref", "refs/remotes/origin/main", f"refs/remotes/origin/{EXECUTION}")
    return selected_lanes(select(repo))


def test_71_15_a_planning_only_branch_bound_for_the_execution_branch_selects_ci_s_lanes_against_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, all_tasks: set[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_BASE", raising=False)
    oracle = _ci_into_execution(tmp_path / "oracle")
    repo = _bound_for_execution(tmp_path / "bound")
    against_main = select(repo)

    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", EXECUTION)
    selection = select(repo)

    assert selection.base_ref == f"refs/remotes/origin/{EXECUTION}"
    assert selection.all_reason is None
    assert list(selection.changed_paths) == list(PLANNING_ONLY)
    assert selected_lanes(selection) == oracle
    assert selected_tasks(selection) != all_tasks, "not every lane"
    assert set(selected_lanes(selection)) < set(selected_lanes(against_main))
    # The stack's own code is judged on the pull request that carries it, not on every branch stacked on it.
    assert {suite("marshal"), suite("doctor")} <= selected_tasks(against_main)
    assert not {suite("marshal"), suite("doctor")} & selected_tasks(selection)


def test_71_15_run_preflight_runs_the_base_s_lanes_and_journals_the_base(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _bound_for_execution(tmp_path)
    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", EXECUTION)
    ran: list[preflight.LaneKey] = []

    code = preflight.run_preflight(
        repo, invoking_env=INVOKING_ENV, run_lane=lambda lane: ran.append((lane.task, lane.environment)) or 0, **_SERIAL
    )

    assert code == preflight.EXIT_OK
    # Story 169.1 (STEWRD-CAP-208): the run is CI's selection with the lint-types lanes, which it never skips by path.
    _lanes, pixi = lanes_and_pixi(repo)
    assert set(ran) == set(selected_lanes(preflight.never_skipped_by_path(select(repo), pixi)))
    assert suite("marshal") not in {task for task, _environment in ran}
    record = _run_journal_record(repo)
    assert record.get("base") == EXECUTION
    assert record["selection"]["base_ref"] == f"refs/remotes/origin/{EXECUTION}"


@pytest.mark.parametrize(
    ("value", "says"),
    [
        ("no-such-branch", "names refs/remotes/origin/no-such-branch, which does not resolve here"),
        ("../main", "is not a branch name"),
    ],
)
def test_71_15_a_base_that_cannot_be_read_refuses_the_run_never_falls_back_to_main(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], value: str, says: str
) -> None:
    repo = make_repo(tmp_path, PLANNING_ONLY)
    monkeypatch.setenv("PYFORGE_PREFLIGHT_BASE", value)
    ran: list[str] = []

    code = preflight.run_preflight(
        repo, invoking_env=INVOKING_ENV, run_lane=lambda lane: ran.append(lane.task) or 0, **_SERIAL
    )

    assert (code, ran) == (preflight.EXIT_CONFIG, [])
    refusal = [line for line in capsys.readouterr().err.splitlines() if line.startswith("preflight: ")]
    assert refusal and refusal[0].startswith("preflight: PYFORGE_PREFLIGHT_BASE=") and says in refusal[0], refusal
    assert not (repo / preflight.JOURNAL_RELATIVE).exists()
