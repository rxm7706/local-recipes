"""Meta-test: the repo-wide spec-surface detector stays green, and its
surviving mutation-only residual script still stamps baselines correctly.

spec-regenerable-factory CAP-3: every tracked file is governed by a spec
surface manifest or explicitly allowlisted, and no governed file drifted
without its spec's contract (memlog / sentinel) moving. This mirrors how
test_bmad_artifacts_in_sync.py enforces bmad-drift-check integrity.

Story 6.9: `scripts/spec_surface_check.py`'s read-only VERDICT retired into
`pyforge.doctor.sources.chain::gather_spec_surface` (ported verbatim in
behavior, Story 6.6) — `test_spec_surface_check_green` now exercises
`gather_spec_surface` directly (in-process) instead of running the origin
script's own coverage/drift report.

Review pass 1 (2026-08-10) corrected this file's own premise: the script
itself is NOT deleted. `--write-baseline`/`--spec NAME` is mutation
capability Doctor's read-only port deliberately never got (Charter §6),
and it is live-depended-on today (SYNC-RUNBOOK.md Step 3, CLAUDE.md's
Sync-loop section, and `spec-surface-drift-reconciliation`'s own, active
CAP-1 success criterion) — so `scripts/spec_surface_check.py` survives as
a reduced, mutation-only residual (no `DETECTOR` marker; the coverage/
drift computation is gone). The S-13.1 scoped-baseline-stamping tests
below exercise THAT surviving mechanism directly, restored from this
file's own history (they were removed in the first review pass on the
now-false premise that the script -- and therefore `--write-baseline`
entirely -- was gone for good).

S-13.2 (per-file reconciliation: drift / drift-presumed) and S-13.5
(drift-blind) stay NOT re-created here: those are READ-time verdict
semantics that moved to `gather_spec_surface` for good (the residual
script computes no findings at all any more), and their behavioral
coverage already lives at
`src/shared/packages/pyforge-doctor/tests/unit/test_sources_chain_spec_surface.py`
-- duplicating it here would be redundant, not migrated.

Doctor Story 83.4 (DOCTOR-CAP-59) moved each Spec's surface into its
initiative's ticket, and this file's stamp tests onto it: a key is
`<initiative>/<spec slug>`, and a Spec is reconciled by a `Surface reconcile`
line naming its slug and the file's full path on the initiative's
`.memlog.md`. Each fixture is a store built with the testing kit
(`pyforge.testing_kit.ticket_store`), never written by hand, in a git
repository; the script is a patched copy whose `REPO_ROOT` is the fixture,
run as a child process that finds the reader it imports (`pyforge.doctor`)
through `PYTHONPATH`. The stamp's own v7 behaviour (the line a scoped stamp
appends, `--prune`, `--reason`) is held by doctor's
`tests/unit/test_live_sources_chain_spec_surface.py` and
`tests/scripts/test_spec_surface_prune.py`. One v6 case is retired, not
restated, because doctor's test holds it in full: an unknown spec key exits 2
and names the known ones (`test_a_ledger_key_is_unknown_to_a_scoped_stamp`).
"""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

import pytest

# NOTE: `fcntl` is imported function-locally by the S-12.5 lock tests below --
# a module-level import would turn every test in this file (including the
# POSIX-clean S-13.1 set) into a collection error off POSIX.
#
# Function-local importing keeps COLLECTION clean, but the lock tests
# themselves still need POSIX (`fcntl`) and, for the two that observe a
# blocked child, a Linux `/proc` fd table. Without the markers below they
# ERROR rather than skip off Linux, which reads as a broken suite instead of
# an unsupported platform (Story 41.1).
_needs_posix = pytest.mark.skipif(
    not hasattr(os, "fork"), reason="POSIX fcntl.flock required")
_needs_procfs = pytest.mark.skipif(
    not Path("/proc").is_dir(), reason="Linux /proc fd table required")

REPO_ROOT = Path(__file__).resolve().parents[5]
CHECKER = REPO_ROOT / "scripts" / "spec_surface_check.py"

try:
    from pyforge.doctor.models import DoctorStatus
    from pyforge.doctor.sources import chain as spec_surface_chain
except ImportError:
    spec_surface_chain = None  # type: ignore[assignment]

try:
    from pyforge.testing_kit import ticket_store as kit
except ImportError:
    kit = None  # type: ignore[assignment]

#: A contributor's own git config must not decide whether the stamp tests pass (the doctor tests' scrub).
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

_INITIATIVE = "doctor"
_ALPHA = f"{_INITIATIVE}/alpha"
_BETA = f"{_INITIATIVE}/beta"
_GAMMA = f"{_INITIATIVE}/gamma"


@pytest.fixture(autouse=True)
def _stamp_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """No leaked git variable, and this checkout's `pyforge-core` and `pyforge-doctor` sources on the `PYTHONPATH` of
    every child process: a patched copy of the stamp script repoints `REPO_ROOT` at its fixture, so the sources it
    inserts on `sys.path` for itself are the fixture's, which hold none."""
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)
    sources = [str(REPO_ROOT / "src" / "shared" / "packages" / p / "src") for p in ("pyforge-core", "pyforge-doctor")]
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join([*sources, *filter(None, [os.environ.get("PYTHONPATH")])]))


@pytest.mark.skipif(
    spec_surface_chain is None,
    reason="pyforge.doctor not present (skill used standalone)",
)
def test_spec_surface_check_green():
    findings = spec_surface_chain.gather_spec_surface(REPO_ROOT)
    gating = [f for f in findings if f.status is DoctorStatus.FAIL]
    assert not gating, (
        "spec-surface reports findings — a tracked file is ungoverned "
        "or governed code drifted without its spec moving. Reconcile per "
        "the finding (update the spec / bmad-spec re-derive, then "
        "--write-baseline; or add a reason-tagged allowlist entry):\n"
        + "\n".join(f"[{f.check}] {f.message}" for f in gating)
    )


# --- S-13.1: scoped baseline stamping (the residual script's own mechanism) --


def _build_store(root: Path, surfaces: dict[str, object], *, memlog: str | None = "- (note) initial\n") -> Path:
    """The initiative's folder, built with the kit: its ticket names each Spec slug's surface, `memlog` is the text of
    its `.memlog.md` (`None` leaves what is there)."""
    built = kit.build_store(
        root, [kit.Initiative(name=_INITIATIVE, frontmatter={"surface": surfaces}, memlog=memlog)]
    )
    return built.initiatives[_INITIATIVE]


def _fixture_repo(tmp_path: Path, memlog_body: str = "- (note) initial\n"):
    """A miniature governed repo: two specs of one initiative, one governed file each."""
    import json as _json

    if kit is None or spec_surface_chain is None:
        pytest.skip("pyforge.doctor and pyforge.testing_kit not present (skill used standalone)")
    _build_store(tmp_path, {"alpha": ["a.py"], "beta": ["b.py"]}, memlog=memlog_body)
    for governed in ("a.py", "b.py"):
        (tmp_path / governed).write_text("x = 1\n", encoding="utf-8")

    scripts = tmp_path / "scripts"
    scripts.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    return tmp_path, _json


def _patched_checker(repo: Path) -> Path:
    """A copy of the residual script rooted at the fixture repo, not this one."""
    src = CHECKER.read_text(encoding="utf-8")
    src = src.replace('REPO_ROOT = Path(__file__).resolve().parent.parent',
                      f'REPO_ROOT = Path({str(repo)!r})')
    dst = repo / "scripts" / "checker.py"
    dst.write_text(src, encoding="utf-8")
    return dst


def _narrate(repo: Path, slug: str, path: str) -> None:
    """Name `path` on the initiative's memlog under Spec `slug`, as a real reconcile does. A scoped
    stamp (Story 82.3, DW-9-1-1) refuses a drifted path its spec's `Surface reconcile` lines do not
    name, so a test that drifts a governed file and then scoped-stamps its spec must narrate the
    drift first -- the spec's lines must move AND name the path, the rule `gather_spec_surface`
    reads as reconciled."""
    from pyforge.core import planning_store

    memlog = planning_store.initiative_dir(repo, _INITIATIVE) / ".memlog.md"
    memlog.write_text(memlog.read_text(encoding="utf-8")
                      + f"- (event) Surface reconcile 2026-12-16 ({slug}): {path}\n", encoding="utf-8")


def test_scoped_stamp_leaves_every_other_spec_byte_identical(tmp_path: Path):
    """S-13.1's whole point. Stamping all specs in one write made the sanctioned
    fix for one `[no-baseline]` accept every OTHER spec's pending drift — so the
    honest move was to leave the red standing, and it stood for weeks."""
    repo, _json = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)

    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    before = _json.loads(baseline.read_text())

    # Both governed files drift.
    (repo / "a.py").write_text("x = 2\n", encoding="utf-8")
    (repo / "b.py").write_text("y = 2\n", encoding="utf-8")
    _narrate(repo, "alpha", "a.py")

    r = subprocess.run([sys.executable, str(checker), "--write-baseline",
                        "--spec", _ALPHA],
                       capture_output=True, text=True, cwd=repo)
    assert r.returncode == 0, r.stderr
    after = _json.loads(baseline.read_text())

    assert after[_ALPHA] != before[_ALPHA], "alpha not stamped"
    assert after[_BETA] == before[_BETA], (
        "scoped stamp leaked into another spec — the all-or-nothing defect")


def test_scoped_stamp_merges_rather_than_rewrites(tmp_path: Path):
    """Building from the in-memory `current` alone would silently DROP every spec
    the invocation did not name."""
    repo, _json = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)

    subprocess.run([sys.executable, str(checker), "--write-baseline",
                    "--spec", _ALPHA],
                   capture_output=True, text=True, cwd=repo, check=True)

    after = _json.loads((repo / "scripts" / ".spec-surface-baseline.json").read_text())
    assert set(after) == {_ALPHA, _BETA}


def test_spec_given_without_write_baseline_is_a_usage_error(tmp_path: Path):
    """`--spec` only means anything alongside `--write-baseline` -- silently
    ignoring it (the origin script's own behavior) would be a footgun now
    that this script does nothing else with a bare invocation."""
    repo, _ = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    r = subprocess.run([sys.executable, str(checker), "--spec", _ALPHA],
                       capture_output=True, text=True, cwd=repo)
    assert r.returncode == 2
    # The usage error itself, not the bare invocation's redirect (which also names `--write-baseline`).
    assert "--spec only makes sense with --write-baseline" in r.stderr
    assert "pyforge.doctor.sources spec-surface" not in r.stderr


def test_bare_invocation_redirects_to_the_doctor_source(tmp_path: Path):
    """No flags at all must not silently do nothing -- it must say where the
    verdict actually lives now."""
    repo, _ = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    r = subprocess.run([sys.executable, str(checker)],
                       capture_output=True, text=True, cwd=repo)
    assert r.returncode == 2
    assert "pyforge.doctor.sources spec-surface" in r.stderr


# --- S-12.5: the --write-baseline read-modify-write race is closed (DW-13-5-2/-3) ---


def _load_checker_module(checker: Path):
    """Import the patched checker copy in-process. `exec_module` alone never
    registers the module in `sys.modules`, so each call returns an isolated
    module object regardless of name; the per-fixture name below is only for
    readable tracebacks."""
    name = f"spec_surface_checker_{checker.parent.parent.name}"
    spec = importlib.util.spec_from_file_location(name, checker)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _wait_until_blocked_on_lock(proc: subprocess.Popen, lock_path: Path,
                                baseline: Path, stale: bytes) -> None:
    """Deterministically observe that `proc` reached `_baseline_lock` and is
    genuinely blocked there, rather than inferring it from elapsed time (a
    loaded machine could still be inside `_live_state` at any fixed sleep).
    First poll /proc/<pid>/fd until the child holds an fd on the sidecar
    (bounded, safe direction: the fixed CLI always gets there); if the child
    exits instead while the caller still holds the flock, that IS the
    regression -- fail immediately. Then hold a short confirmation window in
    which the child must stay alive and the baseline must stay byte-stale:
    an unlocked CLI stamps within microseconds of opening the sidecar fd, so
    a broken lock cannot survive the window."""
    fd_dir = Path("/proc") / str(proc.pid) / "fd"
    deadline = time.monotonic() + 30
    while True:
        assert proc.poll() is None, (
            "CLI completed despite the held flock -- the lock is not taken")
        try:
            links = [os.readlink(fd_dir / entry) for entry in os.listdir(fd_dir)]
        except OSError:  # fd table mid-teardown -- loop re-checks poll()
            links = []
        if str(lock_path) in links:
            break
        assert time.monotonic() < deadline, "CLI never reached the lock"
        time.sleep(0.05)
    confirm = time.monotonic() + 0.5
    while time.monotonic() < confirm:
        assert proc.poll() is None, "CLI completed despite the held flock"
        assert baseline.read_bytes() == stale, "baseline mutated under the lock"
        time.sleep(0.05)


@_needs_posix
def test_concurrent_scoped_stamps_neither_write_lost(tmp_path: Path):
    """The race itself, forced deterministically. A 2-party barrier gates
    `_read_baseline` inside `_stamp_baseline`'s critical section: on the
    UNLOCKED pre-fix shape both threads read the stale baseline concurrently,
    the barrier releases instantly, each merges into its own stale copy, and
    the last write clobbers the first -- the final both-entries-updated
    assertion catches exactly that lost write. Under the lock the second
    reader can never reach the barrier while the first thread holds the
    flock, so the barrier BREAKS after its bounded wait (safe direction:
    waiting longer only proves serialization harder), the BrokenBarrierError
    is swallowed, and the fully serialized threads land BOTH writes. A third,
    never-stamped bystander spec pins the merge-preservation half of the
    defect class: its entry must ride through both concurrent merges
    untouched."""
    repo, _ = _fixture_repo(tmp_path)
    # Bystander spec neither thread names -- its baseline entry must survive
    # the concurrent merges byte-identical (the DW-13-5 defect class is
    # exactly "an entry this invocation did not name got dropped/reverted").
    _build_store(repo, {"alpha": ["a.py"], "beta": ["b.py"], "gamma": ["c.py"]}, memlog=None)
    (repo / "c.py").write_text("z = 1\n", encoding="utf-8")
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)

    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    initial = json.loads(baseline.read_text())

    # Both stamped files drift, so both scoped stamps must change an entry;
    # c.py stays put, so gamma's entry must not.
    (repo / "a.py").write_text("x = 2\n", encoding="utf-8")
    (repo / "b.py").write_text("y = 2\n", encoding="utf-8")
    _narrate(repo, "alpha", "a.py")
    _narrate(repo, "beta", "b.py")

    mod = _load_checker_module(checker)
    current = mod._live_state()  # computed once -- identical input for both

    gate = threading.Barrier(2)
    real_read = mod._read_baseline

    def gated_read():
        data = real_read()
        try:
            # Bounded, safe direction: under the lock the second reader can
            # NEVER arrive (mutual exclusion, not timing), so any timeout
            # works; it only needs to be long enough that on BROKEN code the
            # two already-running threads meet at it -- milliseconds.
            gate.wait(timeout=2)
        except threading.BrokenBarrierError:
            pass
        return data

    mod._read_baseline = gated_read
    errors: list[BaseException] = []

    def stamp(spec_name: str) -> None:
        # threading.Thread swallows target exceptions; collect them so an
        # environmental failure reports as itself, not as a phantom clobber.
        try:
            mod._stamp_baseline([spec_name], current)
        except BaseException as exc:  # noqa: BLE001 -- surfaced via `errors`
            errors.append(exc)

    threads = [threading.Thread(target=stamp, args=(name,))
               for name in (_ALPHA, _BETA)]
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=30)
    assert not any(t.is_alive() for t in threads), "stamp threads never finished"
    assert not errors, f"stamp raised instead of stamping: {errors!r}"

    after = json.loads(baseline.read_text())
    assert after[_ALPHA] == current[_ALPHA], (
        "alpha's stamp was silently lost -- the DW-13-5-2/-3 clobber")
    assert after[_BETA] == current[_BETA], (
        "beta's stamp was silently lost -- the DW-13-5-2/-3 clobber")
    assert after[_GAMMA] == initial[_GAMMA], (
        "bystander entry did not survive the concurrent merges")
    assert set(after) == {_ALPHA, _BETA,
                          _GAMMA}


def _run_cli_against_held_lock(tmp_path: Path, extra_args: list[str]):
    """Shared body for the two cross-process serialization tests (scoped and
    full stamp): while the TEST holds the sidecar flock, the CLI must block
    (no timeout machinery, by design) and land a correct stamp only after
    release. Returns (stale_bytes, after_dict). Blocking is OBSERVED via the
    child's /proc fd table (`_wait_until_blocked_on_lock`), never inferred
    from a fixed sleep."""
    import fcntl  # POSIX-only, function-local -- see module import note

    repo, _ = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    lock_path = repo / "scripts" / ".spec-surface-baseline.json.lock"
    (repo / "a.py").write_text("x = 2\n", encoding="utf-8")
    _narrate(repo, "alpha", "a.py")
    stale = baseline.read_bytes()

    # The test itself plays the concurrent holder. Everything that can raise
    # runs inside the try so a partial setup never leaks the fd or a child.
    fd, proc = -1, None
    try:
        fd = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o644)
        fcntl.flock(fd, fcntl.LOCK_EX)
        proc = subprocess.Popen(
            [sys.executable, str(checker), "--write-baseline", *extra_args],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
            cwd=repo)
        _wait_until_blocked_on_lock(proc, lock_path, baseline, stale)
        os.close(fd)  # release -- the blocked CLI may now proceed
        fd = -1
        assert proc.wait(timeout=30) == 0, proc.stderr.read()
    finally:
        if fd != -1:
            os.close(fd)
        if proc is not None and proc.poll() is None:
            proc.kill()  # never leak a blocked subprocess on a failed assert
            proc.wait(timeout=10)

    return stale, json.loads(baseline.read_text())


@_needs_posix
@_needs_procfs
def test_write_baseline_blocks_while_lock_held(tmp_path: Path):
    """Scoped stamp: blocks while the sidecar flock is held elsewhere, then
    lands the merge."""
    stale, after = _run_cli_against_held_lock(
        tmp_path, ["--spec", _ALPHA])
    assert after[_ALPHA] != json.loads(stale)[_ALPHA], (
        "post-release stamp did not land")
    assert after[_BETA] == json.loads(stale)[_BETA], (
        "scoped stamp leaked into another spec")


@_needs_posix
@_needs_procfs
def test_full_stamp_blocks_while_lock_held(tmp_path: Path):
    """Full (--spec-less) stamp: the lock must bracket BOTH paths -- a future
    refactor that moves the lock inside the scoped branch (reopening the
    full-vs-scoped clobber) fails here, since the full path would then stamp
    straight through the held flock."""
    stale, after = _run_cli_against_held_lock(tmp_path, [])
    assert after[_ALPHA] != json.loads(stale)[_ALPHA], (
        "post-release full stamp did not land")


def test_stamp_is_atomic_and_leaves_no_residue(tmp_path: Path):
    """After a scoped stamp: no `.tmp` left behind (os.replace consumed it),
    the baseline parses as JSON (never torn), and the sidecar lockfile is
    still there -- deliberately never unlinked (unlink-while-others-wait
    recreates the race); it is gitignored instead."""
    repo, _ = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    (repo / "a.py").write_text("x = 2\n", encoding="utf-8")
    _narrate(repo, "alpha", "a.py")
    subprocess.run([sys.executable, str(checker), "--write-baseline",
                    "--spec", _ALPHA],
                   capture_output=True, text=True, cwd=repo, check=True)

    scripts = repo / "scripts"
    assert not (scripts / ".spec-surface-baseline.json.tmp").exists()
    json.loads((scripts / ".spec-surface-baseline.json").read_text())
    assert (scripts / ".spec-surface-baseline.json.lock").exists()


# --- Story 41.1: the stamper refuses rather than launders --------------------


def test_a_corrupt_baseline_is_a_diagnostic_refusal_not_an_empty_dict(tmp_path: Path):
    """DW-FU-12-5: on main `_read_baseline` was a bare `json.loads`, so a
    truncated or half-written baseline (the one file every tracked spec's
    drift protection shares) died as a raw `JSONDecodeError` traceback. The
    tempting fix -- `except -> {}` -- is the dangerous one: the next scoped
    stamp would MERGE into that empty dict and silently discard every other
    spec's committed contract hash. It must stop and say how to recover."""
    repo, _json = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    before = baseline.read_bytes()
    baseline.write_text('{_ALPHA: "abc', encoding="utf-8")
    corrupt = baseline.read_bytes()

    r = subprocess.run([sys.executable, str(checker), "--write-baseline",
                        "--spec", _ALPHA],
                       capture_output=True, text=True, cwd=repo)

    assert r.returncode != 0
    assert ".spec-surface-baseline.json" in r.stdout + r.stderr
    assert "git checkout --" in r.stdout + r.stderr
    # Refused means byte-identical: the corrupt file is left exactly as it
    # was, for `git checkout` to restore, never half-overwritten.
    assert baseline.read_bytes() == corrupt != before


def test_a_full_stamp_that_discovers_nothing_refuses(tmp_path: Path):
    """A full `--write-baseline` with zero discovered Specs used to write
    `{}` over a non-empty committed baseline -- every spec's drift
    protection erased in one command, and nothing to say it happened. Zero
    discovered Specs against a non-empty baseline is a sign of standing in
    the wrong tree, not of a repo that governs nothing. On the ticket tree the
    reachable form is a store whose initiative tickets name no Spec."""
    repo, _json = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    before = baseline.read_bytes()
    # Discovery finds nothing: the initiative's ticket names no Spec, the baseline still holds both.
    _build_store(repo, {}, memlog=None)

    r = subprocess.run([sys.executable, str(checker), "--write-baseline"],
                       capture_output=True, text=True, cwd=repo)

    assert r.returncode == 1, r.stdout + r.stderr
    assert "zero Specs" in r.stdout + r.stderr
    assert baseline.read_bytes() == before


def test_a_full_stamp_in_a_tree_with_no_planning_store_refuses(tmp_path: Path):
    """The old form of the case above: the planning tree is gone, the baseline is
    not (a run from the wrong directory). On the ticket tree a store that cannot
    be read is reported before discovery counts Specs, so the stamp refuses
    naming the store, and writes nothing."""
    repo, _json = _fixture_repo(tmp_path)
    checker = _patched_checker(repo)
    subprocess.run([sys.executable, str(checker), "--write-baseline"],
                   capture_output=True, text=True, cwd=repo, check=True)
    baseline = repo / "scripts" / ".spec-surface-baseline.json"
    before = baseline.read_bytes()
    import shutil

    shutil.rmtree(repo / "_bmad-output")

    r = subprocess.run([sys.executable, str(checker), "--write-baseline"],
                       capture_output=True, text=True, cwd=repo)

    assert r.returncode == 2, r.stdout + r.stderr
    assert "no planning store could be read here" in r.stdout + r.stderr
    assert baseline.read_bytes() == before


def test_a_spec_whose_surface_is_unreadable_cannot_be_stamped(tmp_path: Path):
    """DW-FU-6-6-9 at the WRITE end: a Spec whose `surface:` cannot be read
    has an UNKNOWN surface, and a contract hash stamped over an unknown
    surface accepts whatever that surface turns out to be. The stamp refuses
    and names the Spec; `gather_spec_surface` reports the same Spec as
    `spec-surface-unevaluable` at read time."""
    repo, _json = _fixture_repo(tmp_path)
    _build_store(repo, {"alpha": {"not": "a glob list"}, "beta": ["b.py"]}, memlog=None)
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    checker = _patched_checker(repo)

    scoped = subprocess.run([sys.executable, str(checker), "--write-baseline",
                             "--spec", _ALPHA],
                            capture_output=True, text=True, cwd=repo)
    full = subprocess.run([sys.executable, str(checker), "--write-baseline"],
                          capture_output=True, text=True, cwd=repo)

    for r in (scoped, full):
        assert r.returncode == 2, r.stdout + r.stderr
        # The refusal for an unreadable surface, not the unknown-spec exit 2 a Spec left out of the live state also gets.
        assert "declare a surface nothing could be read from" in r.stdout + r.stderr
        assert _ALPHA in r.stdout + r.stderr
    assert not (repo / "scripts" / ".spec-surface-baseline.json").exists()
