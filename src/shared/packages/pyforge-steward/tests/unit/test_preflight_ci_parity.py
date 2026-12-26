"""steward Story 169.1 (STEWRD-CAP-208): the preflight tests what CI tests, and fixes what a machine can fix.

Four rules, each against a fixture checkout under ``tmp_path``:

* the ``lint-types`` closure's lanes are never skipped by path: a full run selects them whatever the workflow's own
  rule says, and a touched run keeps them whatever the diff touches (CI runs ``lint-types.yml`` on every pull
  request);
* ``--fix`` runs the commit hook's script (``scripts/precommit_ruff_fix.py``, copied into the fixture with the lint
  runner it reads) on the branch's changed Python files, stages nothing, and exits 1 naming each file it changed;
* a green full run on a head that does not contain ``origin/main`` posts no receipt and names the merge to make, and
  the run says so when it starts; the tip it compares against is the one ``origin`` serves now (``git ls-remote``),
  never a local ``refs/remotes/origin/main`` that a fetch has not moved, and a run that cannot reach ``origin`` says
  it judged against the local ref;
* a lane takes what its CI job installs and sets before it (:data:`preflight.CI_LANE_SETUP`), and a run warns, with a
  count, when the checkout holds branches or tags ``origin`` lacks.

The fixtures' ruff is a stand-in that writes ``x=1`` as ``x = 1``, so no case needs the ``pyforge-guild``
environment; no case runs pixi.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

from pyforge.steward import preflight, preflight_ci, preflight_receipt

# The --fix cases copy this repository's scripts/precommit_ruff_fix.py and scripts/lint_types.py: outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
INV = "pyforge-guild"
_NOOP_INSTALL = lambda _env: 0  # noqa: E731

PIXI = """
[feature.guild-tasks.tasks.pr-preflight-lanes]
depends-on = [
  "lint-types",
  { task = "mypy", environment = "pyforge-foundry-full" },
  { task = "docs-site-install", environment = "site" },
  { task = "pyforge-herald-live-test", environment = "pyforge-herald" },
  { task = "pyforge-b-test", environment = "pyforge-b" },
]
[feature.guild-tasks.tasks.lint-types]
depends-on = ["ruff", "mypy"]
[feature.guild-tasks.tasks.ruff]
cmd = "python tools/lint.py ruff"
[feature.guild-tasks.tasks.mypy]
cmd = "python tools/lint.py mypy"
[feature.site.tasks.docs-site-install]
cmd = "npm ci"
cwd = "docs-site"
[feature.herald.tasks.pyforge-herald-live-test]
cmd = "pytest src/shared/packages/pyforge-herald/tests -q -m live_tree"
[feature.b.tasks.pyforge-b-test]
cmd = "pytest src/shared/packages/pyforge-b/tests -q"
""" + "".join(f'[feature.guild-tasks.tasks.{task}]\ncmd = "true"\n' for task in preflight.FAST_CORE_TASKS)

LINT_LANES = [("ruff", INV), ("mypy", INV), ("mypy", "pyforge-foundry-full")]
INSTALL = ("docs-site-install", "site")
HERALD_LIVE = ("pyforge-herald-live-test", "pyforge-herald")
B_TEST = ("pyforge-b-test", "pyforge-b")

FAKE_RUFF = """#!{python}
import sys
argv = sys.argv[1:]
files = argv[argv.index("--") + 1:] if "--" in argv else []
if argv[0] == "format":
    for name in files:
        text = open(name, encoding="utf-8").read()
        open(name, "w", encoding="utf-8").write(text.replace("x=1", "x = 1"))
if argv[0] == "check" and "--output-format" in argv:
    print("[]")
sys.exit(0)
"""


def _keys(lanes: object) -> list[tuple[str, str]]:
    return [(lane.task, lane.environment) for lane in lanes]  # type: ignore[attr-defined]


def _pixi() -> dict:
    return tomllib.loads(PIXI)


def _lanes() -> list[preflight.Lane]:
    return preflight.list_preflight_lanes(_pixi(), invoking_env=INV)


def _repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    for relative in ("tools/lint.py", "src/shared/packages/pyforge-b/tests/test_b.py", "docs/note.md"):
        path = repo / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("", encoding="utf-8")
    (repo / "pixi.toml").write_text(PIXI, encoding="utf-8")
    return repo


def _selection(selected: set[tuple[str, str]], *changed: str) -> preflight_ci.Selection:
    verdicts = tuple(
        preflight_ci.LaneVerdict(task, env, True, reason="fires")
        if (task, env) in selected
        else preflight_ci.LaneVerdict(task, env, False, workflow="lint-types.yml", rule="needs.changes.outputs.run")
        for task, env in _keys(_lanes())
    )
    return preflight_ci.Selection(preflight_ci.BASE_REF, None, tuple(changed), (), verdicts)


def _quiet_ci(monkeypatch: pytest.MonkeyPatch, selection: preflight_ci.Selection) -> None:
    monkeypatch.setattr(preflight_ci, "_flag_on", lambda _root: False)
    monkeypatch.setattr(preflight_ci, "select_lanes", lambda *a, **k: selection)


def _git(root: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(
        GIT_AUTHOR_NAME="t",
        GIT_AUTHOR_EMAIL="t@example.com",
        GIT_COMMITTER_NAME="t",
        GIT_COMMITTER_EMAIL="t@example.com",
    )
    done = subprocess.run(
        ["git", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", *args],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return done.stdout.strip()


# ---- (b) the lint-types lanes are never skipped by path -------------------------------------------------------


def test_never_skipped_by_path_selects_each_lint_lane_its_workflow_skipped() -> None:
    selection = preflight.never_skipped_by_path(_selection({B_TEST}, "docs/note.md"), _pixi())
    verdicts = {(v.task, v.environment): v for v in selection.verdicts}
    for key in LINT_LANES:
        assert verdicts[key].selected, key
        assert verdicts[key].reason == preflight.LINT_ALWAYS_REASON
        assert (verdicts[key].workflow, verdicts[key].rule) == ("", "")
    assert not verdicts[INSTALL].selected and not verdicts[HERALD_LIVE].selected  # only the lint lanes move
    assert verdicts[B_TEST].reason == "fires"


def test_a_full_run_runs_the_lint_lanes_on_a_diff_no_lint_path_touches(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({B_TEST}, "docs/note.md"))
    ran: list[tuple[str, str]] = []
    code = preflight.run_preflight(
        repo,
        invoking_env=INV,
        jobs=1,
        install_environment=_NOOP_INSTALL,
        run_lane=lambda lane: ran.append((lane.task, lane.environment)) or 0,
    )
    assert code == preflight.EXIT_OK
    assert ran == [*LINT_LANES, B_TEST]
    assert "running 4 of 6 lanes, 2 skipped by their workflow's own rules" in capsys.readouterr().err


def test_a_touched_run_keeps_the_lint_lanes_whatever_the_diff_touches(tmp_path: Path) -> None:
    repo = _repo(tmp_path)
    lanes = _lanes()
    cut = preflight.touched_cut(repo, lanes, _pixi(), _selection(set(_keys(lanes)), "docs/note.md"))
    assert _keys(cut.lanes)[: len(LINT_LANES)] == LINT_LANES
    reasons = dict(cut.reasons)
    assert all(reasons[key] == preflight.LINT_ALWAYS_REASON for key in LINT_LANES)
    assert not set(LINT_LANES) & set(_keys(cut.deferred))


# ---- (d) a lane takes what its CI job installs and sets before it ---------------------------------------------


def test_herald_s_live_lane_takes_the_install_as_a_dependency_when_the_run_lacks_it() -> None:
    lanes = [lane for lane in _lanes() if (lane.task, lane.environment) in {HERALD_LIVE, B_TEST}]
    out = preflight.with_ci_lane_setup(lanes, _lanes())
    assert _keys(out) == [INSTALL, HERALD_LIVE, B_TEST]
    herald = next(lane for lane in out if (lane.task, lane.environment) == HERALD_LIVE)
    assert INSTALL in herald.depends_on


def test_a_run_that_has_the_install_keeps_one_and_orders_the_lane_after_it() -> None:
    lanes = [lane for lane in _lanes() if (lane.task, lane.environment) in {INSTALL, HERALD_LIVE}]
    out = preflight.with_ci_lane_setup(lanes, _lanes())
    assert _keys(out) == [INSTALL, HERALD_LIVE]
    assert out[1].depends_on == (INSTALL,)


def test_a_setup_lane_pr_preflight_lanes_does_not_declare_refuses_the_run() -> None:
    lanes = [lane for lane in _lanes() if (lane.task, lane.environment) == HERALD_LIVE]
    with pytest.raises(preflight.PreflightConfigError, match="docs-site-install@site"):
        preflight.with_ci_lane_setup(lanes, lanes)


def test_herald_s_live_lane_runs_after_the_install_with_ci_s_variable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({HERALD_LIVE, B_TEST}))
    monkeypatch.delenv("HERALD_DOCS_SITE_REQUIRED", raising=False)
    seen: list[tuple[tuple[str, str], str | None]] = []

    def runner(ctx: preflight.LaneRunContext) -> int:
        seen.append(((ctx.lane.task, ctx.lane.environment), ctx.env.get("HERALD_DOCS_SITE_REQUIRED")))
        return 0

    code = preflight.run_preflight(
        repo, invoking_env=INV, jobs=1, install_environment=_NOOP_INSTALL, run_lane_ctx=runner
    )
    assert code == preflight.EXIT_OK
    order = [key for key, _ in seen]
    assert order.index(INSTALL) < order.index(HERALD_LIVE)
    assert dict(seen) == {**{key: None for key in LINT_LANES}, INSTALL: None, HERALD_LIVE: "1", B_TEST: None}


# ---- (d) refs origin lacks ------------------------------------------------------------------------------------


def _clone_with_origin(tmp_path: Path) -> Path:
    origin = tmp_path / "origin.git"
    seed = tmp_path / "seed"
    seed.mkdir(parents=True)
    _git(seed, "init", "-q", "-b", "main")
    (seed / "a.txt").write_text("a\n", encoding="utf-8")
    _git(seed, "add", "-A")
    _git(seed, "commit", "-q", "-m", "seed")
    _git(tmp_path, "clone", "-q", "--bare", str(seed), str(origin))
    _git(tmp_path, "clone", "-q", str(origin), "clone")
    return tmp_path / "clone"


def test_local_only_refs_names_branches_and_tags_origin_lacks_but_not_the_checked_out_branch(tmp_path: Path) -> None:
    clone = _clone_with_origin(tmp_path)
    _git(clone, "tag", "old-history")
    _git(clone, "branch", "stale-side")
    _git(clone, "checkout", "-q", "-b", "work")
    assert preflight_ci.local_only_refs(clone) == ("refs/heads/stale-side", "refs/tags/old-history")


def test_a_run_warns_once_with_the_count_of_refs_origin_lacks(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({B_TEST}))
    monkeypatch.setattr(preflight_ci, "local_only_refs", lambda _root: ("refs/heads/x", "refs/tags/y"))
    preflight.run_preflight(repo, invoking_env=INV, jobs=1, install_environment=_NOOP_INSTALL, run_lane=lambda _l: 0)
    warns = [line for line in capsys.readouterr().err.splitlines() if "not on origin" in line]
    assert len(warns) == 1
    assert warns[0].startswith("preflight: WARN 2 local branches or tags are not on origin")


def test_no_ref_is_named_when_origin_has_every_ref_or_cannot_be_read(tmp_path: Path) -> None:
    clone = _clone_with_origin(tmp_path)
    assert preflight_ci.local_only_refs(clone) == ()
    assert preflight_ci.local_only_refs(tmp_path / "seed") is None  # no origin remote: nothing to compare with


# ---- (c) a head that does not contain origin/main earns no receipt -------------------------------------------


def _advance_origin(tmp_path: Path, clone: Path) -> str:
    """Push a commit to ``clone``'s ``origin`` from another clone: ``origin/main`` moves, and the clone's own
    ``refs/remotes/origin/main`` is stale (no fetch has run), as it is on a machine that has not fetched in a while."""
    _git(tmp_path, "clone", "-q", _git(clone, "remote", "get-url", "origin").strip(), "pusher")
    pusher = tmp_path / "pusher"
    (pusher / "main-moved.txt").write_text("moved\n", encoding="utf-8")
    _git(pusher, "add", "-A")
    _git(pusher, "commit", "-q", "-m", "main moved")
    _git(pusher, "push", "-q", "origin", "main")
    return _git(pusher, "rev-parse", "HEAD").strip()


def _diverged(tmp_path: Path) -> tuple[Path, str]:
    """A branch whose ``origin/main`` moved past the commit it was cut from, with a local ``refs/remotes/origin/main``
    that is stale: it still names the old tip, which the branch contains."""
    clone = _clone_with_origin(tmp_path)
    _git(clone, "checkout", "-q", "-b", "work")
    (clone / "b.txt").write_text("b\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "work")
    _advance_origin(tmp_path, clone)
    return clone, _git(clone, "rev-parse", "HEAD").strip()


def _local_ref_contained(clone: Path) -> bool:
    probe = subprocess.run(
        ["git", "merge-base", "--is-ancestor", "refs/remotes/origin/main", "HEAD"], cwd=clone, check=False
    )
    return probe.returncode == 0


def test_head_contains_base_reads_the_tip_origin_serves_not_the_local_ref(tmp_path: Path) -> None:
    clone = _clone_with_origin(tmp_path)
    now = preflight_ci.head_contains_base(clone, "main")
    assert (now.contained, now.source) == (True, preflight_ci.SOURCE_ORIGIN)
    assert now.note("main") is None

    diverged, _ = _diverged(tmp_path / "second")
    assert _local_ref_contained(diverged)  # the local ref is stale: it still says HEAD holds main
    stale = preflight_ci.head_contains_base(diverged, "main")
    assert (stale.contained, stale.source) == (False, preflight_ci.SOURCE_ORIGIN)  # the tip origin serves is not here
    assert stale.tip and stale.note("main") is None

    _git(diverged, "fetch", "-q", "origin")
    assert preflight_ci.head_contains_base(diverged, "main").contained is False  # fetched, still not merged
    _git(diverged, "merge", "-q", "--no-edit", "origin/main")
    assert preflight_ci.head_contains_base(diverged, "main").contained is True

    unknown = preflight_ci.head_contains_base(diverged, "no-such-branch")
    assert (unknown.contained, unknown.source) == (None, preflight_ci.SOURCE_ORIGIN)  # origin has no such branch


def test_head_contains_base_falls_back_to_the_local_ref_only_when_origin_cannot_be_read(tmp_path: Path) -> None:
    clone = _clone_with_origin(tmp_path)
    _git(clone, "remote", "set-url", "origin", str(tmp_path / "gone.git"))  # offline: nothing to read
    offline = preflight_ci.head_contains_base(clone, "main")
    assert (offline.contained, offline.source) == (True, preflight_ci.SOURCE_LOCAL)
    note = offline.note("main")
    assert note is not None and "origin could not be read" in note and "refs/remotes/origin/main" in note
    assert "may be stale" in note

    no_ref = preflight_ci.head_contains_base(clone, "no-such-branch")
    assert (no_ref.contained, no_ref.source) == (None, preflight_ci.SOURCE_LOCAL)
    assert no_ref.note("no-such-branch") is None and "does not resolve" in no_ref.why  # nothing was judged: no warning


def test_a_full_run_that_cannot_read_origin_says_it_judged_against_the_local_ref(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({B_TEST}))
    monkeypatch.setattr(
        preflight_ci,
        "head_contains_base",
        lambda _root, _base: preflight_ci.Containment(True, preflight_ci.SOURCE_LOCAL),
    )
    preflight.run_preflight(repo, invoking_env=INV, jobs=1, install_environment=_NOOP_INSTALL, run_lane=lambda _l: 0)
    err = capsys.readouterr().err
    assert "preflight: WARN origin could not be read" in err and "may be stale" in err
    assert "does not contain origin/main" not in err


class _Gh:
    def __init__(self) -> None:
        self.calls: list[list[str]] = []

    def __call__(self, argv: list[str]) -> tuple[int, str]:
        self.calls.append(argv)
        return 0, ""


def test_a_green_full_run_on_a_head_without_origin_main_posts_no_receipt(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.delenv("PYFORGE_PREFLIGHT_SKIP", raising=False)
    monkeypatch.delenv("PYFORGE_PREFLIGHT_BASE", raising=False)
    repo, head = _diverged(tmp_path)
    journal = repo / preflight.JOURNAL_RELATIVE
    journal.parent.mkdir(parents=True, exist_ok=True)
    lanes = [{"task": "preflight-prove-rows", "environment": "pyforge-guild", "status": "ok"}]
    record = {"head_sha": head, "verdict": "ok", "mode": "full", "tree": {"head": head}, "run_id": "r1", "lanes": lanes}
    journal.write_text(json.dumps(record) + "\n", encoding="utf-8")
    (repo / ".git" / "info" / "exclude").write_text(".steward/\n", encoding="utf-8")
    gh = _Gh()
    deps = preflight_receipt.ReceiptDeps(receipts=tmp_path / "receipts", gh=gh, spawn=lambda _argv: None)

    assert preflight_receipt.after_run(repo, preflight.SCOPE_FULL, 0, deps) is None

    assert gh.calls == []
    assert not (tmp_path / "receipts").exists()
    err = capsys.readouterr().err
    assert f"pyforge/preflight-full receipt for {head[:12]}: not posted, HEAD does not contain origin/main" in err
    assert "git merge origin/main" in err


def test_a_full_run_on_a_head_without_origin_main_says_so_when_it_starts(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({B_TEST}))
    monkeypatch.setattr(
        preflight_ci,
        "head_contains_base",
        lambda _root, _base: preflight_ci.Containment(False, preflight_ci.SOURCE_ORIGIN),
    )
    preflight.run_preflight(repo, invoking_env=INV, jobs=1, install_environment=_NOOP_INSTALL, run_lane=lambda _l: 0)
    err = capsys.readouterr().err
    assert "preflight: WARN HEAD does not contain origin/main" in err and "git merge origin/main" in err


def test_a_touched_run_does_not_warn_of_the_merge(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = _repo(tmp_path)
    _quiet_ci(monkeypatch, _selection({B_TEST}))
    monkeypatch.setattr(
        preflight_ci,
        "head_contains_base",
        lambda _root, _base: preflight_ci.Containment(False, preflight_ci.SOURCE_ORIGIN),
    )
    preflight.run_preflight(
        repo,
        invoking_env=INV,
        jobs=1,
        install_environment=_NOOP_INSTALL,
        run_lane=lambda _l: 0,
        scope=preflight.SCOPE_TOUCHED,
    )
    assert "does not contain origin/main" not in capsys.readouterr().err


# ---- (b) --fix ------------------------------------------------------------------------------------------------

PKG_FILE = "src/shared/packages/pyforge-a/src/pyforge/a/mod.py"


def _fix_checkout(tmp_path: Path, *, ruff: bool = True) -> Path:
    clone = _clone_with_origin(tmp_path)
    for name in ("precommit_ruff_fix.py", "lint_types.py"):
        target = clone / "scripts" / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO / "scripts" / name, target)
    pkg = clone / "src/shared/packages/pyforge-a"
    pkg.mkdir(parents=True)
    (pkg / "pyproject.toml").write_text("[project]\nname = 'a'\n[tool.ruff]\nline-length = 120\n", encoding="utf-8")
    (clone / ".gitignore").write_text(".pixi/\n.steward/\n", encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", "scripts")
    _git(clone, "push", "-q", "origin", "main")
    _git(clone, "checkout", "-q", "-b", "work")
    if ruff:
        bin_dir = clone / ".pixi" / "envs" / "pyforge-guild" / "bin"
        bin_dir.mkdir(parents=True)
        (bin_dir / "ruff").write_text(FAKE_RUFF.format(python=sys.executable), encoding="utf-8")
        (bin_dir / "ruff").chmod(0o755)
    return clone


def _commit(clone: Path, rel: str, text: str) -> None:
    path = clone / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    _git(clone, "add", "-A")
    _git(clone, "commit", "-q", "-m", f"change {rel}")


def _fix(clone: Path, monkeypatch: pytest.MonkeyPatch) -> int:
    monkeypatch.setenv("PIXI_WORKSPACE_ROOT", str(clone))
    monkeypatch.delenv("PYFORGE_PREFLIGHT_BASE", raising=False)
    monkeypatch.setenv("PATH", str(Path(shutil.which("git") or "/usr/bin/git").parent))
    monkeypatch.setattr(preflight, "run_preflight", lambda *a, **k: pytest.fail("--fix runs no lane"))
    return preflight.main(["--fix"])


def test_fix_changes_the_branch_s_python_files_and_exits_one_naming_them(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    clone = _fix_checkout(tmp_path)
    _commit(clone, PKG_FILE, "x=1\n")
    _commit(clone, "scripts/other.py", "x=1\n")  # lint-types does not lint scripts/, so --fix leaves it
    assert _fix(clone, monkeypatch) == preflight.EXIT_LANE_RED
    out, err = capsys.readouterr()
    assert f"fixed {PKG_FILE}" in out
    assert "scripts/other.py" not in out
    assert "preflight --fix: changed 1 file" in err
    assert (clone / PKG_FILE).read_text(encoding="utf-8") == "x = 1\n"
    assert (clone / "scripts/other.py").read_text(encoding="utf-8") == "x=1\n"
    assert _git(clone, "diff", "--cached", "--name-only") == ""  # nothing staged: the commit is the author's


def test_fix_on_a_clean_branch_exits_zero(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    clone = _fix_checkout(tmp_path)
    _commit(clone, PKG_FILE, "x = 1\n")
    assert _fix(clone, monkeypatch) == preflight.EXIT_OK
    assert "nothing to fix" in capsys.readouterr().err


def test_fix_reads_the_working_tree_too_and_skips_deleted_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    clone = _fix_checkout(tmp_path)
    _commit(clone, PKG_FILE, "x = 1\n")
    gone = "src/shared/packages/pyforge-a/src/pyforge/a/gone.py"
    _commit(clone, gone, "x = 1\n")
    (clone / gone).unlink()
    untracked = "src/shared/packages/pyforge-a/tests/test_new.py"
    (clone / untracked).parent.mkdir(parents=True)
    (clone / untracked).write_text("x=1\n", encoding="utf-8")
    assert _fix(clone, monkeypatch) == preflight.EXIT_LANE_RED
    out = capsys.readouterr().out
    assert f"fixed {untracked}" in out and "gone.py" not in out


def test_fix_without_ruff_cannot_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    clone = _fix_checkout(tmp_path, ruff=False)
    _commit(clone, PKG_FILE, "x=1\n")
    assert _fix(clone, monkeypatch) == preflight.EXIT_CONFIG
    out, err = capsys.readouterr()
    assert "pixi install -e pyforge-guild" in out and "preflight --fix: could not run" in err
