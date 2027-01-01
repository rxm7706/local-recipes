"""Unit tests for ``pyforge.doctor.sources.chain.gather_spec_surface`` (Story
6.6) -- covers every row of the spec's I/O & Edge-Case Matrix that belongs to
coverage/drift/blindness against REAL tmp git repositories (this module's
own ``git ls-files`` call needs a real repo, mirroring
``test_sources_ledger.py``'s own real-fixture discipline).

Doctor Story 83.4 (DOCTOR-CAP-88, DOCTOR-CAP-59) restates every fixture on the
v7 ticket tree: a Spec's surface is its slug's value in its initiative ticket's
``surface`` mapping, written by the testing kit's builder
(``pyforge.testing_kit.ticket_store``), never by hand; a Spec is keyed
``<initiative>/<spec slug>``; and drift is reconciled by a ``Surface reconcile``
line on the initiative's ``.memlog.md`` that names the Spec slug and the
file's full path. Each fixture initiative stands for the project a v6 test
named (``doctor`` for ``pyforge-x``, ``marshal`` for ``pyforge-y``, ``warden``
for ``pyforge-dark``, ``atlas`` for ``pyforge-good``, ``herald`` for
``pyforge-bad``), each slug for its ``spec-<slug>``.

Every kind below was independently verified, during development, to actually
FIRE its own dedicated test: temporarily removing that finding's
``findings.append(...)``/``presumed.append(...)`` branch in
``sources/chain.py`` and re-running the single test made it fail. That
verification is not re-encoded as a permanent mutation here -- see the story
spec's own Tasks & Acceptance for the requirement.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import chain, store

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_chain_spec_surface.py.

# Same git-env scrub as test_sources_ledger_independence.py's sibling ledger
# test file -- a contributor's own git config must not decide whether this
# suite passes (see that file's own docstring for the full rationale).
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

#: Each fixture repository's Specs: initiative -> slug -> (surface, exclude, drift). ``_write_spec`` adds one and
#: rebuilds the store from all of them, so a test declares its Specs one call at a time, as it did on v6.
_SPECS: dict[Path, dict[str, dict[str, tuple[list[str], list[str] | None, str | None]]]] = {}


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


@pytest.fixture(autouse=True)
def _stamp_fallback_flag_off(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Story 94.1: existing drift tests exercise the flag-off fallback."""
    from pyforge.testing_kit.flags import flagd_tree

    tree = flagd_tree(tmp_path, {"pyforge.doctor.narrowed_docs_checks": "off"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def _init_repo(repo: Path) -> None:
    """A git repository holding an empty planning store: one initiative, the guild's, naming no Spec."""
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    _build_store(repo)


def _add_commit(repo: Path, message: str = "commit") -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


def _build_store(repo: Path) -> None:
    initiatives = []
    for name, specs in _SPECS.get(repo, {}).items():
        frontmatter: dict[str, object] = {"surface": {slug: surface for slug, (surface, _, _) in specs.items()}}
        excludes = {slug: exclude for slug, (_, exclude, _) in specs.items() if exclude}
        drifts = {slug: drift for slug, (_, _, drift) in specs.items() if drift}
        if excludes:
            frontmatter["surface-drift-exclude"] = excludes
        if drifts:
            frontmatter["surface-drift"] = drifts
        initiatives.append(kit.Initiative(name=name, frontmatter=frontmatter))
    if "guild" not in _SPECS.get(repo, {}):
        initiatives.append(kit.Initiative(name="guild"))
    kit.build_store(repo, initiatives)


def _write_spec(
    repo: Path,
    initiative: str,
    slug: str,
    *,
    surface: list[str],
    drift: str | None = None,
    exclude: list[str] | None = None,
) -> Path:
    """Declare Spec ``slug`` in ``initiative``'s ticket and rebuild the store; returns the initiative's folder, where
    its ``.memlog.md`` is."""
    _SPECS.setdefault(repo, {}).setdefault(initiative, {})[slug] = (list(surface), exclude, drift)
    _build_store(repo)
    return store.initiative_folder(repo, initiative)


def _reconcile(slug: str, *paths: str) -> str:
    """A ``Surface reconcile`` memlog line naming Spec ``slug`` and each path, as an agent or the stamp writes it."""
    return f"- (event) Surface reconcile 2026-12-16 ({slug}): {' '.join(paths) or 'no path'}\n"


def _write_allowlist(repo: Path, entries: list[tuple[str, str]]) -> None:
    path = repo / "scripts" / "spec_surface_allowlist.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join(f"{pattern}  # {reason}" for pattern, reason in entries) + "\n",
        encoding="utf-8",
    )


def _write_baseline(repo: Path, data: dict) -> None:
    path = repo / "scripts" / ".spec-surface-baseline.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def _stamp(repo: Path) -> None:
    """Write the baseline the source itself computes for the tree as it is now (what a stamp writes)."""
    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    _write_baseline(repo, state)


# --- Governed / ungoverned -----------------------------------------------------


def test_ungoverned_tracked_file_reports_fail(tmp_path: Path) -> None:
    """Doctor Story 83.4's Then: a tracked file no initiative governs and no
    allowlist line names is the ``ungoverned`` finding, beside a Spec that
    governs another file."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "loose.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    ungoverned = [f for f in findings if f.check == "ungoverned"]
    assert [f.evidence["path"] for f in ungoverned] == ["loose.py"], findings
    finding = ungoverned[0]
    assert finding.source is Source.SPEC_SURFACE
    assert finding.status is DoctorStatus.FAIL


def test_governed_file_is_not_reported_ungoverned(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    # This fixture's own store files/allowlist are themselves ungoverned by
    # `governed.py`'s narrow surface -- irrelevant to what this test pins,
    # which is only that the ONE file the surface DOES claim is never
    # reported ungoverned.
    ungoverned_paths = {f.evidence["path"] for f in findings if f.check == "ungoverned"}
    assert "governed.py" not in ungoverned_paths


def test_allowlisted_file_is_not_reported_ungoverned(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "vendored.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("vendored.py", "third-party, not ours")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    # The allowlist file itself is tracked and ungoverned in this minimal
    # fixture (irrelevant here) -- what this test pins is that the
    # EXPLICITLY allowlisted file is never reported ungoverned.
    ungoverned_paths = {f.evidence["path"] for f in findings if f.check == "ungoverned"}
    assert "vendored.py" not in ungoverned_paths


# --- Stale allowlist -------------------------------------------------------------


def test_stale_allowlist_entry_reports_fail(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_allowlist(repo, [("nowhere/**", "used to exist")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    assert "stale-allowlist" in kinds
    finding = next(f for f in findings if f.check == "stale-allowlist")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["path"] == "nowhere/**"


# --- Drift-blind (governed, no memlog at all) -----------------------------------


def test_governed_spec_with_no_memlog_reports_drift_blind(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)  # no .memlog.md ever created

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    assert "drift-blind" in kinds
    finding = next(f for f in findings if f.check == "drift-blind")
    assert finding.status is DoctorStatus.FAIL
    assert "doctor/foo" in finding.evidence["path"]


# --- Drift (content changed, memlog did not move) -------------------------------


def test_governed_file_changed_without_memlog_moving_reports_drift_fail(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (sd / ".memlog.md").write_text("initial entry\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)

    # Stamp a baseline reflecting THIS state (what --write-baseline would have
    # written -- this gather never mutates it, Boundaries).
    _stamp(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")  # drift, memlog untouched
    _add_commit(repo, "change governed.py without touching the memlog")

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    assert "drift" in kinds
    finding = next(f for f in findings if f.check == "drift")
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["path"] == "governed.py"


def test_governed_file_drift_does_not_fail_when_narrowed_docs_checks_is_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 94.1: WHILE the flag is on, unstamped drift does not FAIL the gather."""
    from pyforge.testing_kit.flags import flagd_tree

    tree = flagd_tree(tmp_path, {"pyforge.doctor.narrowed_docs_checks": "on"})
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (sd / ".memlog.md").write_text("initial entry\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    _stamp(repo)
    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "change governed.py without touching the memlog")

    findings = chain.gather_spec_surface(repo)

    assert not any(f.check == "drift" for f in findings), findings


def test_governed_file_changed_after_memlog_moves_and_names_it_is_clean(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (sd / ".memlog.md").write_text("initial entry\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    _stamp(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    (sd / ".memlog.md").write_text("initial entry\n" + _reconcile("foo", "governed.py"), encoding="utf-8")
    _add_commit(repo, "reconcile: a Surface reconcile line names the Spec slug and the changed file")

    findings = chain.gather_spec_surface(repo)

    assert not any(f.check in ("drift", "drift-presumed") for f in findings)


def test_a_drifted_file_fails_until_the_initiative_memlog_names_its_spec_slug_and_full_path(tmp_path: Path) -> None:
    """Doctor Story 83.4, the Then's first clause: a governed file changed with no reconciling line FAILs as today,
    and passes once the initiative's memlog names its Spec slug and its full path. A line that names only the slug,
    a line that names the path but no slug, and a line whose path is a longer path ending in this one each leave the
    finding standing; the slug written as ``spec-<slug>`` or ``<initiative>/<slug>`` names it as the bare slug does."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["pkg/**"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep this test on drift")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "mod.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift")

    def drift_rows() -> list[tuple[str, str]]:
        return [(f.check, f.evidence["path"]) for f in chain.gather_spec_surface(repo) if f.check.startswith("drift")]

    assert drift_rows() == [("drift", "pkg/mod.py")]
    for unreconciling in (
        "- (event) Surface reconcile 2026-12-16 (foo): another file, pkg/other.py\n",
        "- (event) Surface reconcile 2026-12-16 (doctor): pkg/mod.py\n",
        "- (event) Surface reconcile 2026-12-16 (foo): vendor/pkg/mod.py\n",
        "- (event) Surface reconcile 2026-12-16 (foo): pkg/mod.py.orig\n",
        "- (decision) foo keeps pkg/mod.py\n",
    ):
        memlog.write_text("initial entry\n" + unreconciling, encoding="utf-8")
        rows = drift_rows()
        assert rows and rows[0][1] == "pkg/mod.py", (unreconciling, rows)
    for reconciling in (
        "- (event) Surface reconcile 2026-12-16 (foo): pkg/mod.py\n",
        "- (event by claude) Surface reconcile 2026-12-16 (spec-foo): `pkg/mod.py`.\n",
        "- (event) Surface reconcile 2026-12-16 (spec-surface stamp, doctor/foo): moved. Paths: pkg/mod.py\n",
    ):
        memlog.write_text("initial entry\n" + reconciling, encoding="utf-8")
        assert drift_rows() == [], reconciling


def test_a_line_that_names_the_path_under_another_specs_slug_does_not_reconcile_it(tmp_path: Path) -> None:
    """Doctor Story 83.4: two Specs of one initiative share its memlog (marshal's ``pyforge-marshal`` and
    ``pyforge-core``). A line naming a core-governed path under the marshal Spec's slug neither reconciles it nor
    moves core's contract, so the change stays the gating ``drift`` FAIL, never a ``drift-presumed`` WARN; a slug
    that only appears inside a path (``pkg/pyforge-core/x.py``) names no Spec."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "marshal", "pyforge-marshal", surface=["pkg/pyforge-marshal/**"])
    _write_spec(repo, "marshal", "pyforge-core", surface=["pkg/pyforge-core/**"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    for folder in ("pyforge-marshal", "pyforge-core"):
        (repo / "pkg" / folder).mkdir(parents=True)
        (repo / "pkg" / folder / "x.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep this test on drift")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "pyforge-core" / "x.py").write_text("x = 2\n", encoding="utf-8")
    memlog.write_text(
        "initial entry\n" + _reconcile("pyforge-marshal", "pkg/pyforge-core/x.py"),
        encoding="utf-8",
    )
    _add_commit(repo, "a line under the other Spec's slug")

    findings = chain.gather_spec_surface(repo)

    drift = [f for f in findings if f.check.startswith("drift")]
    assert [(f.check, f.status, f.evidence["path"]) for f in drift] == [
        ("drift", DoctorStatus.FAIL, "pkg/pyforge-core/x.py")
    ], drift
    assert "marshal/pyforge-core" in drift[0].message

    memlog.write_text(
        memlog.read_text(encoding="utf-8") + _reconcile("pyforge-core", "pkg/pyforge-core/x.py"), encoding="utf-8"
    )
    assert not any(f.check.startswith("drift") for f in chain.gather_spec_surface(repo))


def test_governed_file_changed_after_memlog_moves_without_naming_it_reports_drift_presumed_warn(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    # `**` governs every tracked file (the store's own files and the allowlist
    # included -- see `test_fully_clean_surface_reports_ok`'s own comment) so
    # this fixture is genuinely otherwise-clean, isolating the
    # drift-presumed/OK coexistence this test pins. The memlog's OWN path is
    # excluded from the drift hash (`surface-drift-exclude:`) -- otherwise it
    # would ALSO drift-presume against itself every time it moves, muddying
    # which path this test means to pin.
    sd = _write_spec(repo, "doctor", "foo", surface=["**"])
    memlog_rel = (sd / ".memlog.md").relative_to(repo).as_posix()
    sd = _write_spec(repo, "doctor", "foo", surface=["**"], exclude=[memlog_rel])
    (sd / ".memlog.md").write_text("initial entry\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    _stamp(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    (sd / ".memlog.md").write_text(
        "initial entry\n" + _reconcile("foo", "an unrelated activity, never names the path"),
        encoding="utf-8",
    )
    _add_commit(repo, "unrelated memlog note")

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    assert "drift-presumed" in kinds
    presumed = next(f for f in findings if f.check == "drift-presumed")
    assert presumed.status is DoctorStatus.WARN
    assert presumed.evidence["path"] == "governed.py"
    # Non-gating: an otherwise-clean surface with ONLY a drift-presumed item
    # still reports the coverage/drift OK verdict alongside it (matches the
    # original script's own "OK" print regardless of a non-empty
    # DRIFT-PRESUMED section).
    assert any(f.status is DoctorStatus.OK for f in findings)


# --- No baseline ------------------------------------------------------------------


def test_no_baseline_at_all_reports_fail(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)  # no .spec-surface-baseline.json at all

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    assert "no-baseline" in kinds
    finding = next(f for f in findings if f.check == "no-baseline")
    assert finding.status is DoctorStatus.FAIL


def test_baseline_missing_this_specs_entry_reports_fail(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _write_baseline(repo, {})  # baseline exists but knows nothing of this spec
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    finding = next(f for f in findings if f.check == "no-baseline")
    assert finding.evidence["path"] == "doctor/foo"


# --- git ls-files unavailable --------------------------------------------------


def test_non_repository_target_reports_spec_surface_unevaluable_warn(
    tmp_path: Path,
) -> None:
    plain_dir = tmp_path / "not-a-repo"
    plain_dir.mkdir()

    findings = chain.gather_spec_surface(plain_dir)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.SPEC_SURFACE
    assert finding.check == "spec-surface-unevaluable"
    assert finding.status is DoctorStatus.WARN


def test_non_utf8_tracked_filename_reports_spec_surface_unevaluable_warn(
    tmp_path: Path,
    monkeypatch,
) -> None:
    """``run_git`` decodes ``git ls-files`` with ``text=True``, so a tracked
    path containing a non-UTF-8 byte raises ``UnicodeDecodeError`` --
    ``sources/ledger.py``'s own ``_git`` wrapper already guards this exact
    exception class for the same underlying cause; ``_tracked_files`` must
    degrade to the WARN rather than let it escape past the outer
    ``degrade_on_exception`` and mask every real coverage/drift finding."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "README.md").write_text("hello\n", encoding="utf-8")
    _add_commit(repo)

    def _raise(*_args, **_kwargs):
        raise UnicodeDecodeError("utf-8", b"\xe9", 0, 1, "invalid start byte")

    monkeypatch.setattr(chain, "run_git", _raise)

    findings = chain.gather_spec_surface(repo)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.SPEC_SURFACE
    assert finding.check == "spec-surface-unevaluable"
    assert finding.status is DoctorStatus.WARN


def test_tracked_files_is_fetched_once_and_reused(tmp_path: Path, monkeypatch) -> None:
    """``_gather_spec_surface`` must not re-fetch ``git ls-files`` inside
    ``_check_spec_surface`` -- a second, independent call could transiently
    fail after the first succeeded and get silently coalesced to an empty
    list, reporting a false-clean/spurious verdict instead of the correct
    unevaluable WARN. Regression: ``run_git`` is called exactly once per
    ``gather_spec_surface`` invocation."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "README.md").write_text("hello\n", encoding="utf-8")
    _add_commit(repo)

    calls = []
    real = chain.run_git

    def _counting(target, args, **kwargs):
        calls.append(args)
        return real(target, args, **kwargs)

    monkeypatch.setattr(chain, "run_git", _counting)

    chain.gather_spec_surface(repo)

    # DW-doctor-38-2/DW-FU-6-6-4 moved the invocation to
    # `-c core.quotePath=false ls-files -z`; match on the subcommand, not the
    # whole argv, so this stays a once-only assertion and not an arg-shape one.
    ls_files_calls = [c for c in calls if "ls-files" in c]
    assert len(ls_files_calls) == 1, f"git ls-files was called {len(ls_files_calls)} times, expected 1: {calls}"


# --- Clean chain: one OK Finding -------------------------------------------------


def test_fully_clean_surface_reports_ok(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    # `**` governs every tracked file in this fixture repo -- including the
    # store's own files, the allowlist, and the baseline -- so nothing here is
    # ungoverned (mirrors the real repo's own `_bmad-output/**` allowlist
    # entry achieving the same effect for its own planning store).
    _write_spec(repo, "doctor", "foo", surface=["**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _write_baseline(repo, {"doctor/foo": {"memlog": "", "files": {}}})
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.SPEC_SURFACE
    assert finding.check == "spec-surface"
    assert finding.status is DoctorStatus.OK


def test_empty_repo_reports_ok(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "README.md").write_text("hello\n", encoding="utf-8")
    _add_commit(repo)  # no allowlist file, no baseline, no specs at all

    findings = chain.gather_spec_surface(repo)

    kinds = {f.check for f in findings}
    # README.md is tracked but ungoverned (no specs, no allowlist), and no
    # baseline exists -- both gate. This pins the "nothing configured yet"
    # shape rather than asserting a vacuous OK it would be wrong to claim.
    assert "ungoverned" in kinds
    assert "no-baseline" in kinds


def test_a_tree_with_no_planning_store_is_unevaluable_and_still_fails_its_missing_baseline(tmp_path: Path) -> None:
    """Doctor Story 83.4: with no planning store every surface is unknown, so
    coverage is suppressed behind one ``spec-surface-unevaluable`` WARN naming
    the store, as for an unreadable Spec -- never an ``ungoverned`` storm over
    files the tree may well govern -- and the missing baseline stays the FAIL
    it is (the empty-tree partition of ``test_sources_unmeasured.py``)."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    (repo / "README.md").write_text("hello\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-q", "-m", "c")

    findings = chain.gather_spec_surface(repo)

    by_check = {f.check: f for f in findings}
    assert set(by_check) == {"spec-surface-unevaluable", "no-baseline"}, findings
    warns = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any("planning store" in f.message for f in warns), warns
    assert any("coverage suppressed" in f.message for f in warns), warns
    assert by_check["no-baseline"].status is DoctorStatus.FAIL


def test_the_guilds_four_specs_are_read_for_the_first_time(tmp_path: Path) -> None:
    """Doctor Story 83.4's And: no v6 reader took the four governance Specs'
    surfaces. On the ticket tree the guild's initiative holds them like any
    other, keyed ``guild/<slug>``: a file one of them names is governed, and an
    explicitly empty one governs nothing and raises nothing."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "guild", "coverage-gate-independence", surface=["gates/coverage_gate.py"])
    _write_spec(repo, "guild", "one-chain-per-station", surface=[])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "gates").mkdir()
    (repo / "gates" / "coverage_gate.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _write_baseline(repo, {})
    _add_commit(repo)

    specs, unsound = chain._collect_surfaces(repo)
    findings = chain.gather_spec_surface(repo)

    assert unsound == []
    assert set(specs) == {"guild/coverage-gate-independence", "guild/one-chain-per-station"}
    assert not any(f.check == "ungoverned" for f in findings), findings
    assert {f.evidence["path"] for f in findings if f.check == "no-baseline"} == set(specs)


# --- Unreadable inputs must not silently un-govern ------------------------------


def test_unreadable_spec_md_warns_instead_of_reporting_its_files_ungoverned(
    tmp_path: Path,
) -> None:
    """An unreadable initiative ticket degrading to an EMPTY surface is
    indistinguishable from "this spec governs nothing", so every file it
    really owns would be reported FAIL ``ungoverned`` ("no spec surface and no
    allowlist entry") -- confidently wrong rather than honestly unevaluable,
    and the exact silent-governance-loss defect the original script's own
    docstring records having fixed (it was an unreadable SPEC.md on v6; doctor
    Story 83.4 moves it to the ticket that keeps the surface). Coverage is a
    GLOBAL computation over every surface, so one unknown surface suppresses
    the coverage half while the WARN names which initiative went dark."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    # Non-UTF-8 bytes: the ticket cannot be decoded, the same class a
    # permissions failure would take through OSError.
    (sd / f"{sd.name}.md").write_bytes(b"---\ntype: initiative\nsurface:\n  foo: [governed.py]\n# caf\xe9\n---\n")

    findings = chain.gather_spec_surface(repo)

    warns = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any(f.evidence["path"] == "doctor" for f in warns), (
        f"an unreadable initiative ticket did not surface as unevaluable: {findings}"
    )
    assert all(f.status is DoctorStatus.WARN for f in warns)
    assert "ungoverned" not in {f.check for f in findings}, (
        f"coverage was reported despite an unknown surface: {findings}"
    )


def test_unreadable_allowlist_warns_instead_of_reporting_ungoverned(
    tmp_path: Path,
) -> None:
    """An allowlist that EXISTS but cannot be read must not degrade to "[]" --
    that would report every exempted file FAIL ``ungoverned``, a message that
    literally asserts "no allowlist entry", and turn every real entry into a
    ``stale-allowlist`` FAIL. An ABSENT allowlist is different and stays "[]"
    (genuinely nothing exempted) -- pinned by
    ``test_empty_repo_reports_ok`` above, which has no allowlist file."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "vendored.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("vendored.py", "third-party, not ours")])
    _add_commit(repo)
    (repo / "scripts" / "spec_surface_allowlist.txt").write_bytes(b"caf\xe9\n")

    findings = chain.gather_spec_surface(repo)

    warns = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any("spec_surface_allowlist.txt" in f.evidence["path"] for f in warns), (
        f"an unreadable allowlist did not surface as unevaluable: {findings}"
    )
    assert "ungoverned" not in {f.check for f in findings}
    assert "stale-allowlist" not in {f.check for f in findings}


def test_non_object_baseline_entry_does_not_hide_other_specs_findings(
    tmp_path: Path,
) -> None:
    """A baseline entry that is valid JSON but not an OBJECT (a stray string
    from a hand-edit) reaches ``b.get("memlog")``; unguarded, the
    ``AttributeError`` escapes to ``degrade_on_exception`` and discards every
    OTHER spec's already-computed finding behind one vacuous WARN."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_spec(repo, "marshal", "bar", surface=["other.py"])
    (repo / "other.py").write_text("y = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything, to keep this test on drift")])
    _write_baseline(repo, {"doctor/foo": "not-an-object"})
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    checks = {f.check for f in findings}
    assert "drift-blind" in checks, f"a malformed baseline entry collapsed every real finding: {findings}"
    # The malformed entry is treated as "no usable baseline for this spec".
    no_baseline = {f.evidence["path"] for f in findings if f.check == "no-baseline"}
    assert "doctor/foo" in no_baseline


# --- surface-drift modes ---------------------------------------------------------


def test_sentinel_drift_mode_moves_the_contract_hash_with_the_sentinel_file(
    tmp_path: Path,
) -> None:
    """``surface-drift: sentinel:<path>`` measures the contract against a
    named file instead of (only) the memlog. Changing the governed file after
    the sentinel moved is reconciled; changing it without the sentinel moving
    is ``drift``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(
        repo,
        "doctor",
        "foo",
        surface=["governed.py"],
        drift="sentinel:contract.json",
    )
    (repo / "contract.json").write_text('{"v": 1}\n', encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything, to keep this test on drift")])
    _add_commit(repo)

    before = chain._check_spec_surface(repo, chain._tracked_files(repo))
    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    _write_baseline(repo, state)
    _add_commit(repo)

    # Governed file changes, sentinel does not -> drift.
    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo)
    drifted = chain.gather_spec_surface(repo)
    assert "drift" in {f.check for f in drifted}, f"sentinel mode did not gate an unreconciled change: {drifted}"

    # Sentinel moves too -> the contract hash moves, so the change is not
    # `drift` any more (it becomes the non-gating `drift-presumed` unless the
    # sentinel names the path, which a JSON sentinel does not).
    (repo / "contract.json").write_text('{"v": 2}\n', encoding="utf-8")
    _add_commit(repo)
    reconciled = chain.gather_spec_surface(repo)
    assert "drift" not in {f.check for f in reconciled}, f"the sentinel moved but drift still gated: {reconciled}"
    assert before is not None  # the pre-baseline call ran without raising


def test_exempt_drift_mode_silences_drift_blind(tmp_path: Path) -> None:
    """``surface-drift: exempt`` opts a spec out of drift entirely, so a
    governed surface with no ``.memlog.md`` is NOT ``drift-blind``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything, to keep this test on drift")])
    _add_commit(repo)  # no .memlog.md anywhere

    findings = chain.gather_spec_surface(repo)

    blind = {f.evidence["path"] for f in findings if f.check == "drift-blind"}
    assert "doctor/foo" not in blind, f"an exempt spec was reported drift-blind: {findings}"


def test_spec_governing_no_files_is_not_drift_blind(tmp_path: Path) -> None:
    """``drift-blind`` is about a governed surface with no contract behind it.
    A spec whose surface matches ZERO tracked files has nothing to reconcile,
    so a missing memlog is not yet a finding."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["nothing/matches/this.py"])
    _write_allowlist(repo, [("**", "everything, to keep this test on drift")])
    _add_commit(repo)  # no .memlog.md, and the surface governs nothing

    findings = chain.gather_spec_surface(repo)

    # Asserted as an EXACT check set, not just "drift-blind is absent":
    # dropping the `governed.get(name)` condition makes the branch fire and
    # then raise `KeyError` on `governed[name]`, which `degrade_on_exception`
    # turns into a lone `spec-surface` WARN -- also a run with no drift-blind
    # in it, which the weaker assertion would have called a pass.
    # `stale-surface` (Story 38.2) is expected here and only here: this
    # fixture's one glob matches no tracked file, which is exactly what that
    # WARN reports -- it is not a drift row and never reaches `drift-blind`.
    assert {f.check for f in findings} == {"no-baseline", "stale-surface"}, (
        f"a spec governing zero files did not produce the clean shape: {findings}"
    )


def test_surface_drift_exclude_keeps_a_governed_file_out_of_the_drift_hash(
    tmp_path: Path,
) -> None:
    """``surface-drift-exclude:`` names governed-but-regenerate-at-will files.
    They stay governed (never ``ungoverned``) but changing one must not
    produce ``drift``. The exclusion is an EXACT-path match, verbatim from the
    original's own ``f not in s["exclude"]``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(
        repo,
        "doctor",
        "foo",
        surface=["governed.py", "generated.lock"],
        exclude=["generated.lock"],
    )
    (sd / ".memlog.md").write_text("# memlog\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "generated.lock").write_text("v1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything, to keep this test on drift")])
    _add_commit(repo)

    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    assert "generated.lock" not in state["doctor/foo"]["files"], "the excluded path was hashed into the drift state"
    _write_baseline(repo, state)
    _add_commit(repo)

    (repo / "generated.lock").write_text("v2\n", encoding="utf-8")
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    assert "drift" not in {f.check for f in findings}, f"an excluded path gated on drift: {findings}"
    assert "generated.lock" not in {f.evidence["path"] for f in findings if f.check == "ungoverned"}


def _specs_and_governed(repo: Path) -> tuple[dict, dict]:
    """(specs, governed) for ``_spec_current_state``, collected through the
    module's OWN ``_collect_surfaces`` -- lets a test write a REAL baseline
    from the module's own hashing rather than hand-rolling sha1s that would
    drift. It calls production's collector rather than re-deriving one from a
    glob: a parallel implementation here would silently disagree with
    ``_check_spec_surface`` the moment the real discovery rules change."""
    specs, unsound = chain._collect_surfaces(repo)
    assert not unsound, f"fixture surfaces did not parse: {unsound}"
    files = chain._tracked_files(repo) or []
    governed, _, _ = chain._governed_and_ungoverned(files, specs, [])
    return specs, governed


# --- Per-spec isolation ---------------------------------------------------------


def test_one_unevaluable_spec_does_not_hide_another_specs_real_finding(
    tmp_path: Path,
    monkeypatch,
) -> None:
    """One spec's unreadable memlog/governed file must not discard a
    DIFFERENT spec's already-computed real finding -- isolation structured in
    from the first draft (Design Notes), mirroring
    ``sources/board.py``'s own per-project isolation tests."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "atlas", "good", surface=["good.py"])
    (repo / "good.py").write_text("x = 1\n", encoding="utf-8")
    _write_spec(repo, "herald", "bad", surface=["bad.py"])
    (repo / "bad.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)  # neither spec has a .memlog.md -> both are drift-blind

    real = chain._sha1

    def _explode(path: Path):
        if path.name == "bad.py":
            raise RuntimeError("unanticipated shape")
        return real(path)

    monkeypatch.setattr(chain, "_sha1", _explode)

    findings = chain.gather_spec_surface(repo)

    by_check_path = {(f.check, f.evidence.get("path")) for f in findings}
    assert ("drift-blind", "atlas/good") in by_check_path, f"one spec's failure hid another's real finding: {findings}"
    warns = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any(f.evidence.get("path") == "herald/bad" for f in warns)


# --- Unreadable inputs must not silently un-govern or silently un-gate ----------


def test_unlistable_specs_dir_is_unevaluable_not_silently_ungoverned(
    tmp_path: Path,
) -> None:
    """``Path.is_file`` answers ``False`` under an unreadable folder, so an
    unreadable initiative folder used to read as "this initiative governs
    nothing" -- un-governing every file it really owns. It must name the
    initiative in a WARN instead (doctor Story 83.4: the initiative folder
    is where v6's ``planning-artifacts/specs/`` was)."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    dark = _write_spec(repo, "warden", "dark", surface=["owned.py"])
    (repo / "owned.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    dark.chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        dark.chmod(0o755)

    warns = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any("warden" in f.message for f in warns), f"an unlistable initiative went unreported: {findings}"
    assert not any(f.check == "ungoverned" and f.evidence.get("path") == "owned.py" for f in findings), (
        f"a governed file was silently un-governed: {findings}"
    )


def test_unreadable_spec_does_not_suppress_stale_allowlist(tmp_path: Path) -> None:
    """An unknown surface can only ever INFLATE an allowlist pattern's hit
    count (the dark spec claims nothing), so a pattern still at zero hits is
    genuinely stale and must keep gating. Suppressing coverage wholesale let
    one unreadable ticket discard it."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    dark = _write_spec(repo, "warden", "dark", surface=["owned.py"])
    (repo / "owned.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("gone/**", "matches nothing")])
    _add_commit(repo)
    (dark / f"{dark.name}.md").write_bytes(b"---\ntype: initiative\nsurface:\n  dark: [\xff\xfe]\n---\n")

    findings = chain.gather_spec_surface(repo)

    by_check = {f.check for f in findings}
    assert "spec-surface-unevaluable" in by_check
    assert any(f.check == "stale-allowlist" and f.evidence.get("path") == "gone/**" for f in findings), (
        f"an unrelated initiative's unreadable ticket discarded a real FAIL: {findings}"
    )


def test_suppressed_coverage_is_reported_not_silent(tmp_path: Path) -> None:
    """``ungoverned`` genuinely IS unsound under an unknown surface -- but
    dropping it without saying so turns "coverage could not be evaluated"
    into a report indistinguishable from "coverage is clean"."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    dark = _write_spec(repo, "warden", "dark", surface=["owned.py"])
    (repo / "owned.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "NOBODY_OWNS_THIS.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    (dark / f"{dark.name}.md").write_bytes(b"---\ntype: initiative\nsurface:\n  dark: [\xff\xfe]\n---\n")

    findings = chain.gather_spec_surface(repo)

    assert any(f.check == "spec-surface-unevaluable" and "coverage suppressed" in f.message for f in findings), (
        f"coverage was suppressed silently: {[f.message for f in findings]}"
    )


def test_present_but_unreadable_governed_file_is_unevaluable_not_removed(
    tmp_path: Path,
) -> None:
    """Dropping a PRESENT-but-unreadable governed file from the hash state is
    indistinguishable from the file being deleted, so the baseline diff
    reported it FAIL ``drift ... removed`` -- a confidently wrong finding
    about a file that is still right there."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "x", surface=["governed.py"])
    (sd / ".memlog.md").write_text("memlog\n", encoding="utf-8")
    governed = repo / "governed.py"
    governed.write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    specs, gov = _specs_and_governed(repo)
    _write_baseline(
        repo,
        {
            n: {
                "memlog": chain._contract_hash(repo, s),
                "files": {f: chain._sha1(repo / f) for f in gov.get(n, [])},
            }
            for n, s in specs.items()
        },
    )
    _add_commit(repo, "baseline")
    governed.chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        governed.chmod(0o644)

    assert not any("removed" in f.message for f in findings), (
        f"a present-but-unreadable file was reported removed: {findings}"
    )
    assert any(f.check == "spec-surface-unevaluable" and "doctor/x" in f.message for f in findings), (
        f"the unreadable governed file went unreported: {findings}"
    )


def test_unreadable_memlog_is_unevaluable_not_downgraded_drift(tmp_path: Path) -> None:
    """A PRESENT-but-unreadable memlog collapsed the contract hash to ``""``,
    which never equals the baseline -- so ``spec_moved`` was unconditionally
    True and every gating ``drift`` FAIL silently became a non-gating
    ``drift-presumed`` WARN."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "x", surface=["governed.py"])
    memlog = sd / ".memlog.md"
    memlog.write_text("memlog\n", encoding="utf-8")
    governed = repo / "governed.py"
    governed.write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _add_commit(repo)
    specs, gov = _specs_and_governed(repo)
    _write_baseline(
        repo,
        {
            n: {
                "memlog": chain._contract_hash(repo, s),
                "files": {f: chain._sha1(repo / f) for f in gov.get(n, [])},
            }
            for n, s in specs.items()
        },
    )
    _add_commit(repo, "baseline")
    governed.write_text("x = 2  # real, unreconciled drift\n", encoding="utf-8")
    _add_commit(repo, "drift")
    memlog.chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        memlog.chmod(0o644)

    checks = {f.check for f in findings}
    assert "drift-presumed" not in checks, f"a gating drift FAIL was silently downgraded: {findings}"
    assert not any(f.status is DoctorStatus.OK for f in findings)
    assert "spec-surface-unevaluable" in checks


def test_baseline_entry_with_wrong_shaped_memlog_falls_back_to_no_baseline(
    tmp_path: Path,
) -> None:
    """A hand-edited baseline entry missing ``memlog`` (or carrying a
    list/null) compares unequal to every real contract hash, so ``spec_moved``
    was unconditionally True and real ``drift`` FAILs degraded to
    ``drift-presumed`` WARNs. Treat the entry as unusable instead -- the same
    shape guard the sibling ``files`` key already had."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "x", surface=["governed.py"])
    (sd / ".memlog.md").write_text("memlog\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _write_baseline(repo, {"doctor/x": {"files": {"governed.py": "deadbeef"}}})
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    by_check = {f.check for f in findings}
    assert "no-baseline" in by_check, f"a wrong-shaped baseline entry was treated as usable: {findings}"
    assert "drift-presumed" not in by_check


# --- Ported branches that survived mutation (review pass 4) -----------------------
#
# Each test below pins a ported branch the suite did NOT previously kill under
# mutation, which the story's own Acceptance Criteria require. All were
# mutation-confirmed when written.


def test_a_comment_or_blank_line_inside_a_surface_block_does_not_end_it(
    tmp_path: Path,
) -> None:
    """The single most load-bearing rule of the v6 hand-rolled reader, kept on
    the ticket: a comment or blank line between two block items of a Spec's
    surface used to terminate the list, silently un-governing everything below
    it and reporting those files as *removed*. The ticket's frontmatter is
    YAML, read by the store adapter, and the source must see both items."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_raw_ticket(
        repo,
        "doctor",
        "surface:\n  foo:\n    - first.py\n\n    # a note about the second entry\n    - second.py\n",
    )
    (repo / "first.py").write_text("a\n", encoding="utf-8")
    (repo / "second.py").write_text("b\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    specs, unsound = chain._collect_surfaces(repo)
    assert unsound == [], unsound
    assert specs["doctor/foo"]["globs"] == ["first.py", "second.py"], specs

    ungoverned = {f.evidence["path"] for f in chain.gather_spec_surface(repo) if f.check == "ungoverned"}
    assert "second.py" not in ungoverned, f"an entry after a comment/blank line was silently un-governed: {ungoverned}"


def test_single_star_does_not_span_a_path_separator_but_double_star_does(
    tmp_path: Path,
) -> None:
    """``_glob_to_re``'s documented dialect: ``**`` spans ``/``, ``*`` and
    ``?`` do not. Every fixture pattern in this suite was a literal or a
    ``**``, so widening ``*`` to ``.*`` (silently over-governing every
    surface) killed no test."""
    single = chain._glob_to_re("src/*.py")
    assert single.match("src/a.py")
    assert not single.match("src/sub/a.py"), "'*' spanned a path separator"

    question = chain._glob_to_re("src/?.py")
    assert question.match("src/a.py")
    assert not question.match("src/ab.py"), "'?' matched more than one character"
    # `[^/]` vs `.` is only observable on a separator, so the input has to put
    # one exactly where the single wildcard sits.
    assert not question.match("src//.py"), "'?' matched a path separator"

    assert chain._glob_to_re("src/**").match("src/deep/nested/a.py")


def test_a_non_spec_prefixed_directory_is_not_treated_as_a_surface(
    tmp_path: Path,
) -> None:
    """Only an initiative ticket's ``surface`` mapping is a Spec's surface
    (doctor Story 83.4). A ``SPEC.md`` left at a v6 Spec's place governs
    nothing, and neither does a ticket's own ``surface`` in its story file's
    frontmatter: that is a build's declaration (ruling (ag)), not this
    source's subject."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    entry = kit.Entry(id=1, title="A story", story={"surface": ["governed.py"]})
    kit.build_store(repo, [kit.Initiative(name="doctor", epics=(kit.Epic(id=1, title="An epic", entries=(entry,)),))])
    leftover = repo / "_bmad-output" / "projects" / "pyforge-doctor" / "planning-artifacts" / "specs" / "spec-old"
    leftover.mkdir(parents=True)
    (leftover / "SPEC.md").write_text("---\nsurface:\n  - governed.py\n---\n", encoding="utf-8")
    (repo / "governed.py").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    specs, unsound = chain._collect_surfaces(repo)
    assert specs == {} and unsound == [], (specs, unsound)
    assert "governed.py" in {f.evidence["path"] for f in chain.gather_spec_surface(repo) if f.check == "ungoverned"}


def test_one_file_governed_by_two_specs_is_recorded_under_both(
    tmp_path: Path,
) -> None:
    """``_governed_and_ungoverned`` appends the file to EVERY matching
    spec, not just the first. Collapsing that to first-owner-only silently
    drops the second spec's drift coverage for the shared file."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    for spec in ("a", "b"):
        sd = _write_spec(repo, "doctor", spec, surface=["shared.py"])
        (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "shared.py").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    specs, governed = _specs_and_governed(repo)
    assert governed.get("doctor/a") == ["shared.py"]
    assert governed.get("doctor/b") == ["shared.py"], (
        f"a file matched by two surfaces was recorded under only one: {governed}"
    )


def test_drift_labels_distinguish_added_from_removed(tmp_path: Path) -> None:
    """The ``added``/``removed``/``changed`` labels in the drift message.
    Nothing asserted them, so swapping ``added`` and ``removed`` -- which
    inverts what a reader is told to do -- passed."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["g/**"])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "g").mkdir()
    (repo / "g" / "gone.py").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    _write_baseline(repo, state)
    _add_commit(repo)

    (repo / "g" / "gone.py").unlink()
    (repo / "g" / "fresh.py").write_text("b\n", encoding="utf-8")
    _add_commit(repo)

    messages = {f.evidence["path"]: f.message for f in chain.gather_spec_surface(repo) if f.check == "drift"}
    assert "removed" in messages["g/gone.py"], messages["g/gone.py"]
    assert "added" in messages["g/fresh.py"], messages["g/fresh.py"]


def test_a_missing_sentinel_still_yields_a_stable_contract_hash(
    tmp_path: Path,
) -> None:
    """``_contract_hash``'s ``+missing`` branch. A ``sentinel:`` naming a path
    that does not exist must still produce a STABLE hash, or every run
    disagrees with the baseline and each real ``drift`` FAIL silently becomes
    a non-gating ``drift-presumed`` WARN."""
    spec = {"memlog": tmp_path / "absent.memlog.md", "drift": "sentinel:nope.json"}
    first = chain._contract_hash(tmp_path, spec)
    assert first == "+missing", first
    assert chain._contract_hash(tmp_path, spec) == first


# --- Unreadable inputs: honest, and no wider than they have to be -----------------


def test_one_unhashable_governed_file_does_not_discard_the_specs_other_drift(
    tmp_path: Path,
) -> None:
    """Per-FILE isolation, not per-spec.

    Reproduced live during review: with three governed files all genuinely
    drifted, ``chmod 000`` on ONE of them collapsed all three gating ``drift``
    FAILs into a single non-gating WARN, so the run reported exit 0. The
    previous pass's fix for "present-but-unreadable is not removed" was
    correct about the one file and took the other two down with it."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["g/**"])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "g").mkdir()
    for name in ("a.py", "b.py", "c.py"):
        (repo / "g" / name).write_text("v1\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    _write_baseline(repo, state)
    _add_commit(repo)

    for name in ("a.py", "b.py", "c.py"):
        (repo / "g" / name).write_text("v2\n", encoding="utf-8")
    _add_commit(repo)

    (repo / "g" / "b.py").chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        (repo / "g" / "b.py").chmod(0o644)

    drifted = {f.evidence["path"] for f in findings if f.check == "drift"}
    assert drifted == {"g/a.py", "g/c.py"}, f"one unreadable file discarded its siblings' real drift FAILs: {findings}"
    warn = next(f for f in findings if f.check == "spec-surface-unevaluable")
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence["path"] == "g/b.py"
    assert not any("removed" in f.message for f in findings), (
        "the unhashable file was reported removed rather than skipped"
    )


def test_a_tracked_symlink_to_a_directory_is_skipped_not_fatal(
    tmp_path: Path,
) -> None:
    """A governed path that exists but is NOT a regular file.

    The original filtered these out with ``(REPO_ROOT / f).is_file()``; the
    port's ``exists()`` follows the symlink, so it hashed to ``None``, probed
    ``True``, and permanently took the whole spec dark -- every drift FAIL it
    owned replaced by one WARN, on every run, forever. This repo tracks
    exactly such a path today (``.claude/skills/pyforge-atlas/active``)."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["g/**"])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "g").mkdir()
    (repo / "g" / "real.py").write_text("v1\n", encoding="utf-8")
    (repo / "g" / "sub").mkdir()
    (repo / "g" / "sub" / "x.py").write_text("x\n", encoding="utf-8")
    (repo / "g" / "active").symlink_to("sub")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)
    assert "g/active" in (chain._tracked_files(repo) or []), "fixture did not track the symlink"

    state, _, _ = chain._spec_current_state(repo, *_specs_and_governed(repo))
    assert "g/active" not in state["doctor/foo"]["files"]
    _write_baseline(repo, state)
    _add_commit(repo)

    (repo / "g" / "real.py").write_text("v2\n", encoding="utf-8")
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)
    assert {f.evidence["path"] for f in findings if f.check == "drift"} == {"g/real.py"}, (
        f"a tracked symlink-to-a-directory made the spec unevaluable: {findings}"
    )
    # Per-file isolation now contains the blast radius, so the sibling's drift
    # FAIL survives either way -- what still has to be asserted is that the
    # symlink produces NO finding at all. `exists()` reports it "present but
    # could not be read", which is simply untrue: it is present and readable,
    # just not a regular file, and the original skipped exactly these.
    assert not any(f.check == "spec-surface-unevaluable" for f in findings), (
        f"a tracked symlink-to-a-directory was reported unreadable: {findings}"
    )


def test_unreadable_spec_directory_names_what_went_dark(tmp_path: Path) -> None:
    """``Path.is_file()`` answers ``False`` under an unreadable ANCESTOR, so an
    unreadable initiative folder used to drop its Specs with no WARN at all --
    every file they govern then reported FAIL ``ungoverned`` ("no spec
    surface"), the exact silent-governance-loss defect this source exists to
    prevent, one level up."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "governed.py").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    sd.chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        sd.chmod(0o755)

    assert not any(f.check == "ungoverned" for f in findings), (
        f"a dark spec's own files were reported ungoverned: {findings}"
    )
    warn = next(f for f in findings if f.check == "spec-surface-unevaluable")
    assert warn.status is DoctorStatus.WARN
    assert "doctor" in warn.message


def test_unreadable_planning_artifacts_names_the_project_that_went_dark(
    tmp_path: Path,
) -> None:
    """One level above the initiative folder: an unreadable program
    ``tickets/`` folder made every initiative's ``is_dir()`` answer ``False``,
    so the store listed no initiative and every file their Specs govern was
    reported FAIL ``ungoverned`` with nothing naming the cause. Distinct from
    the initiative-folder case above, which trips a different probe."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["governed.py"])
    (sd / ".memlog.md").write_text("m\n", encoding="utf-8")
    (repo / "governed.py").write_text("a\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)

    tickets = sd.parent
    tickets.chmod(0o000)
    try:
        findings = chain.gather_spec_surface(repo)
    finally:
        tickets.chmod(0o755)

    assert not any(f.check == "ungoverned" for f in findings), (
        f"a dark store's files were reported ungoverned: {findings}"
    )
    named = [f for f in findings if f.check == "spec-surface-unevaluable" and "doctor" in f.message]
    assert named, f"nothing named the initiative that went dark: {findings}"
    assert named[0].status is DoctorStatus.WARN


# --- Story 42.1 / 42.2: overlap tolerance ---------------------------------------


def _two_specs_same_file(repo: Path):
    """Two specs of one initiative both govern governed.py, and share its memlog. Returns the memlog."""
    sd = _write_spec(repo, "doctor", "narrow", surface=["governed.py"])
    _write_spec(repo, "doctor", "kernel", surface=["governed.py"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial\n", encoding="utf-8")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("_bmad-output/**", "planning"), ("scripts/**", "tooling")])
    _add_commit(repo)
    _stamp(repo)
    return memlog


def test_co_governed_file_is_clean_when_one_spec_reconciles_it(tmp_path: Path) -> None:
    """CAP-1: one co-governor names the path → zero drift against either spec."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    memlog = _two_specs_same_file(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    memlog.write_text("initial\n" + _reconcile("narrow", "governed.py"), encoding="utf-8")
    # no line names kernel, so its contract does not move
    _add_commit(repo, "narrow spec reconciles the shared file")

    findings = chain.gather_spec_surface(repo)
    drifted = [
        f for f in findings if f.check in ("drift", "drift-presumed") and f.evidence.get("path") == "governed.py"
    ]
    assert drifted == [], drifted


def test_co_governed_file_still_finds_when_neither_spec_names_it(tmp_path: Path) -> None:
    """CAP-2: neither names the path → a finding remains."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _two_specs_same_file(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "change file, no memlog")

    findings = chain.gather_spec_surface(repo)
    drifted = [
        f for f in findings if f.check in ("drift", "drift-presumed") and f.evidence.get("path") == "governed.py"
    ]
    assert drifted, "unreconciled shared file produced no finding"
    assert drifted[0].check == "drift"
    assert drifted[0].status is DoctorStatus.FAIL


def test_overlap_keeps_strongest_severity_when_one_spec_never_moved(tmp_path: Path) -> None:
    """CAP-2: moved-but-unnamed + never-moved → FAIL, not WARN."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    memlog = _two_specs_same_file(repo)

    (repo / "governed.py").write_text("x = 2\n", encoding="utf-8")
    memlog.write_text("initial\n" + _reconcile("narrow", "an unrelated note, never names the path"), encoding="utf-8")
    _add_commit(repo, "one Spec's contract moved without naming")

    findings = chain.gather_spec_surface(repo)
    drifted = [
        f for f in findings if f.check in ("drift", "drift-presumed") and f.evidence.get("path") == "governed.py"
    ]
    assert len(drifted) == 1, drifted
    assert drifted[0].check == "drift"
    assert drifted[0].status is DoctorStatus.FAIL


# --- Story 38.2 (CAP-88): a Spec `surface:` glob that matches nothing -------------


def _stale_surface(findings) -> list:
    return [f for f in findings if f.check == "stale-surface"]


def test_dead_glob_reports_exactly_one_stale_surface_warn_naming_spec_and_glob(
    tmp_path: Path,
) -> None:
    """A Spec with one matching and one dead glob: the live glob is silent and
    the dead one is exactly one WARN naming the Spec and the glob."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep this test on the surface rows")])
    _add_commit(repo)

    rows = _stale_surface(chain.gather_spec_surface(repo))

    assert len(rows) == 1, rows
    row = rows[0]
    assert row.source is Source.SPEC_SURFACE
    assert row.status is DoctorStatus.WARN
    assert row.evidence["path"] == "doctor/foo"
    assert "doctor/foo" in row.message
    assert "retired/**" in row.message
    assert "governed.py" not in row.message


def test_live_globs_report_no_stale_surface_row(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py", "pkg/**/*.py", "pkg/?.txt"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "pkg" / "sub").mkdir(parents=True)
    (repo / "pkg" / "sub" / "mod.py").write_text("y = 1\n", encoding="utf-8")
    (repo / "pkg" / "a.txt").write_text("z\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    assert _stale_surface(chain.gather_spec_surface(repo)) == []


def test_trailing_slash_and_brace_globs_are_judged_by_what_they_match(
    tmp_path: Path,
) -> None:
    """``_glob_to_re`` is the one governing matcher, and DW-FU-12-4 makes a
    trailing ``/`` govern that directory's whole subtree -- the shape every
    Spec author already writes and every reader already assumes. ``{a,b}`` is
    still NOT expanded, so a brace glob governs nothing and is dead, while a
    brace glob equal to a tracked file's literal name does match it and is
    live. ``empty/`` names a directory holding no tracked file, so the
    trailing slash is read and still finds nothing: dead, as it should be."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(
        repo,
        "doctor",
        "foo",
        surface=["src/", "src/{a,b}.py", "src/*.py", "lit/x{1,2}.txt", "empty/"],
        drift="exempt",
    )
    (repo / "src").mkdir()
    (repo / "src" / "a.py").write_text("a = 1\n", encoding="utf-8")
    (repo / "src" / "b.py").write_text("b = 1\n", encoding="utf-8")
    (repo / "src" / "deep").mkdir()
    (repo / "src" / "deep" / "c.py").write_text("c = 1\n", encoding="utf-8")
    (repo / "lit").mkdir()
    (repo / "lit" / "x{1,2}.txt").write_text("literal\n", encoding="utf-8")
    (repo / "empty").mkdir()
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    rows = _stale_surface(chain.gather_spec_surface(repo))

    messages = " | ".join(f.message for f in rows)
    assert len(rows) == 2, rows
    assert "'src/'" not in messages
    assert "'empty/'" in messages
    assert "'src/{a,b}.py'" in messages
    assert "'src/*.py'" not in messages
    assert "lit/x{1,2}.txt" not in messages
    # The subtree really is governed, not just the directory's own children:
    # `src/deep/c.py` is matched by `src/` alone.
    assert chain._glob_to_re("src/").match("src/deep/c.py")


def test_unreadable_spec_surface_is_not_judged_stale(tmp_path: Path) -> None:
    """A Spec whose ticket cannot be read has an UNKNOWN surface, not an empty
    or dead one: the existing unevaluable WARN names it and no
    ``stale-surface`` row is reported for it -- while a readable sibling's dead
    glob is still reported (a match is independent of every other Spec)."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    dark = _write_spec(repo, "doctor", "dark", surface=["governed.py"])
    _write_spec(repo, "marshal", "bar", surface=["other.py", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    (repo / "other.py").write_text("y = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    # Non-UTF-8 bytes: the ticket cannot be decoded, the same class a permissions
    # failure would take through OSError. The glob in the unreadable ticket is
    # dead (no such file), so a wrongly-judged surface would show up as a
    # stale-surface row for doctor/dark.
    (dark / f"{dark.name}.md").write_bytes(b"---\ntype: initiative\nsurface:\n  dark: [nowhere.py]\n# caf\xe9\n---\n")
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    unevaluable = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert any(f.evidence["path"] == "doctor" for f in unevaluable), findings
    rows = _stale_surface(findings)
    assert [f.evidence["path"] for f in rows] == ["marshal/bar"], rows
    assert not any("nowhere.py" in f.message for f in rows)


def test_a_glob_listed_twice_in_one_spec_is_one_row(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py", "retired/**", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    assert len(_stale_surface(chain.gather_spec_surface(repo))) == 1


def test_the_same_dead_glob_in_two_specs_is_one_row_per_spec(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py", "retired/**"], drift="exempt")
    _write_spec(repo, "marshal", "bar", surface=["governed.py", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    rows = _stale_surface(chain.gather_spec_surface(repo))

    assert sorted(f.evidence["path"] for f in rows) == ["doctor/foo", "marshal/bar"]


def test_dead_glob_keeps_the_ok_verdict_and_the_exit_code(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """A WARN beside an otherwise clean run: the OK row stays (the finding rides
    ``presumed``, never ``findings``), the CLI lists the dead glob and still
    exits 0."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["**", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [])
    _write_baseline(repo, {"doctor/foo": {"memlog": "", "files": {}}})
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    assert len(_stale_surface(findings)) == 1
    ok = [f for f in findings if f.check == "spec-surface"]
    assert len(ok) == 1 and ok[0].status is DoctorStatus.OK
    assert not any(f.status is DoctorStatus.FAIL for f in findings), findings

    monkeypatch.chdir(repo)
    assert dispatch.main(["spec-surface"]) == 0
    listing = capsys.readouterr().out
    assert "stale-surface" in listing and "retired/**" in listing, listing


def test_dead_glob_does_not_change_an_existing_gating_finding(tmp_path: Path) -> None:
    """The new row is additive: ``stale-allowlist`` stays a FAIL beside it."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["governed.py", "retired/**"], drift="exempt")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("nowhere/**", "used to exist"), ("**", "everything else")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    stale_allow = [f for f in findings if f.check == "stale-allowlist"]
    assert [f.evidence["path"] for f in stale_allow] == ["nowhere/**"]
    assert stale_allow[0].status is DoctorStatus.FAIL
    assert len(_stale_surface(findings)) == 1


# === Story 41.1: the surface contract measures what it claims =================


def _write_raw_spec(repo: Path, project: str, spec: str, frontmatter: str) -> Path:
    """An initiative ticket whose frontmatter is written VERBATIM -- the kit
    emits one canonical shape, and these tests are about the shapes a human
    actually writes (quoted, flow, block, oddly indented, empty).
    ``frontmatter`` is ``surface``'s value for Spec ``spec``, the text after
    ``surface:\\n  <spec>:``."""
    return _write_raw_ticket(repo, project, f"surface:\n  {spec}:{frontmatter}")


def _write_raw_ticket(repo: Path, initiative: str, frontmatter: str) -> Path:
    """``initiative``'s ticket with ``frontmatter`` written VERBATIM after its type and title; returns its folder."""
    _SPECS.setdefault(repo, {}).setdefault(initiative, {})
    _build_store(repo)
    folder = store.initiative_folder(repo, initiative)
    (folder / f"{folder.name}.md").write_text(
        f"---\ntype: initiative\ntitle: {initiative}\n{frontmatter}---\n\n# {initiative}\n", encoding="utf-8"
    )
    return folder


@pytest.mark.parametrize(
    ("frontmatter", "expected"),
    [
        # Quoted globs, both quote styles -- the quotes are YAML syntax, not
        # part of the path, so an unstripped quote governed nothing.
        ("\n    - \"a.py\"\n    - 'b.py'\n", ["a.py", "b.py"]),
        # A flow sequence on one line, the shape the fold writes.
        (" [a.py, b.py]\n", ["a.py", "b.py"]),
        (" ['a.py', \"b.py\"]\n", ["a.py", "b.py"]),
        # One bare scalar, no sequence at all.
        (" a.py\n", ["a.py"]),
        # Any indent YAML permits.
        ("\n      - a.py\n", ["a.py"]),
        ("\n  - a.py\n", ["a.py"]),
        # A trailing comment belongs to the reader, not to the path.
        ("\n    - a.py  # the one module\n", ["a.py"]),
    ],
)
def test_parse_surface_reads_every_shape_a_human_writes(tmp_path: Path, frontmatter: str, expected: list[str]) -> None:
    """DW-FU-6-6-9, on the ticket (doctor Story 83.4): every shape a Spec's
    surface is written in is read, through the store adapter's YAML reader --
    a shape mis-read would be a surface that governs nothing, a FAIL-storm of
    `ungoverned` for files whose Spec plainly claims them."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_raw_spec(repo, "doctor", "foo", frontmatter)

    specs, unsound = chain._collect_surfaces(repo)

    assert unsound == [], unsound
    assert specs["doctor/foo"]["globs"] == expected


def test_a_declared_but_valueless_surface_is_unevaluable_not_empty(tmp_path: Path) -> None:
    """DW-FU-6-6-9: a Spec slug under ``surface`` with no readable value at all
    is a surface nobody can know, and an unknown surface is not an EMPTY one.
    It used to read as empty, which made every tracked file in the repo
    `ungoverned` on that Spec's behalf -- a confident FAIL derived from a
    parse failure. One WARN naming the Spec is the honest answer; a value of
    another shape (a mapping, a number) is the same unknown."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_raw_ticket(repo, "doctor", "surface:\n  dark:\n  odd: {a: 1}\n  num: 3\n")
    (repo / "governed.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    dark = [f for f in findings if f.check == "spec-surface-unevaluable"]
    assert sorted(f.evidence["path"] for f in dark) == ["doctor/dark", "doctor/num", "doctor/odd"], dark
    assert all(f.status is DoctorStatus.WARN for f in dark)
    assert all("not evaluable" in f.message for f in dark)


def test_an_explicitly_empty_surface_stays_empty_not_unevaluable(tmp_path: Path) -> None:
    """The carve-out that keeps DW-FU-6-6-9 honest: the fold writes `[]` for a
    Spec with no live surface (the guild's `feature-flag-governance` and
    `one-chain-per-station`). An author who wrote the empty sequence SAID the
    surface is empty; that is a known answer, not a missing one, and must not
    become a WARN."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_raw_spec(repo, "doctor", "archived", " []\n")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo)

    assert [f for f in findings if f.check == "spec-surface-unevaluable"] == []


def test_a_subdirectory_target_is_one_warn_not_an_ungoverned_storm(tmp_path: Path) -> None:
    """DW-FU-6-6-7: `git ls-files` run from a SUBDIRECTORY lists only that
    subtree, while Spec discovery still looks for the planning store under
    the given target -- which does not exist there. So every file the
    subdirectory does contain came back `ungoverned`: a FAIL storm whose
    real cause was standing in the wrong place. Spec surface is a
    whole-repository verdict; say so once, and say where to re-run."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["pkg/**"])
    (repo / "pkg").mkdir()
    for name in ("a.py", "b.py", "c.py"):
        (repo / "pkg" / name).write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    findings = chain.gather_spec_surface(repo / "pkg")

    assert len(findings) == 1, [f.check for f in findings]
    assert findings[0].check == "spec-surface-unevaluable"
    assert findings[0].status is DoctorStatus.WARN
    assert str(repo.resolve()) in findings[0].message
    assert findings[0].evidence["top_level"] == str(repo.resolve())


def test_a_path_needing_quoting_is_read_literally(tmp_path: Path) -> None:
    """DW-doctor-38-2 / DW-FU-6-6-4: `git ls-files` C-quotes and
    octal-escapes any path with a non-ASCII or special character unless
    `core.quotePath=false`, so a Diátaxis spec's own filename came back as
    `"...di\\303\\241taxis..."` -- a string that matches no glob and no
    allowlist entry, and therefore read as a brand-new ungoverned file that
    could only be silenced by allowlisting the ESCAPED form. `-z` with a NUL
    split is the other half: a path containing a literal newline cannot be
    recovered from newline-separated output at all."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_spec(repo, "doctor", "foo", surface=["diátaxis.md"])
    (repo / "diátaxis.md").write_text("x\n", encoding="utf-8")
    # git C-quotes a `"` even with core.quotePath=false; only `-z` returns it literally.
    (repo / 'we"ird.md').write_text("x\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else")])
    _add_commit(repo)

    tracked = chain._tracked_files(repo)

    assert tracked is not None
    assert "diátaxis.md" in tracked
    assert 'we"ird.md' in tracked
    assert not any("\\303" in path or path.startswith('"') for path in tracked)
    # And the literal path really is governed by the literal glob.
    ungoverned = {f.evidence["path"] for f in chain.gather_spec_surface(repo) if f.check == "ungoverned"}
    assert "diátaxis.md" not in ungoverned


def test_chain_reader_merges_a_per_story_surface_reconcile(tmp_path: Path) -> None:
    """Story 95.1: ``chain._contract_hash`` and ``gather_spec_surface`` read a memlog
    through the merge, so a ``Surface reconcile`` that lives only in a per-Story
    bookkeeping file still names the drifted path."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    sd = _write_spec(repo, "doctor", "foo", surface=["pkg/**"])
    memlog = sd / ".memlog.md"
    memlog.write_text("initial entry\n", encoding="utf-8")
    (repo / "pkg").mkdir()
    (repo / "pkg" / "mod.py").write_text("x = 1\n", encoding="utf-8")
    _write_allowlist(repo, [("**", "everything else, to keep this test on drift")])
    _add_commit(repo)
    _stamp(repo)
    (repo / "pkg" / "mod.py").write_text("x = 2\n", encoding="utf-8")
    _add_commit(repo, "drift")

    tickets = sd / "tickets" / "epic-one" / "tickets"
    tickets.mkdir(parents=True)
    story = tickets / "story-alpha.md"
    story.write_text("---\nid: 1\ntype: story\n---\n# alpha\n", encoding="utf-8")
    bookkeeping = tickets / "story-alpha-bookkeeping.md"
    bookkeeping.write_text(_reconcile("foo", "pkg/mod.py"), encoding="utf-8")
    assert "Surface reconcile" not in memlog.read_text(encoding="utf-8")

    specs, _ = _specs_and_governed(repo)
    after = chain._contract_hash(repo, specs["doctor/foo"])
    assert after != ""
    findings = chain.gather_spec_surface(repo)
    assert not any(f.check in ("drift", "drift-presumed") for f in findings), [(f.check, f.message) for f in findings]
