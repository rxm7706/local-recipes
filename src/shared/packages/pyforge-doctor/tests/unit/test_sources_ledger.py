"""Unit tests for ``pyforge.doctor.sources.ledger.gather`` (Story 6.4) --
covers every row of the spec's I/O & Edge-Case Matrix against REAL tmp git
repositories (this test file is not restricted to ``cli_bridge.py`` -- only
the package source under ``pyforge/doctor/`` is; a test file driving real
``git`` directly to set up fixtures is fine).

``origin/main`` is made resolvable without a real git remote by writing the
remote-tracking ref itself (``git update-ref refs/remotes/origin/main <sha>``,
``_origin_main_at``). Story 31.1: this file used to create a LOCAL branch
literally named ``origin/main`` instead -- exactly the shadow that stands in for
the remote, and which the source's full-ref default now reads past.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import ledger

_ROWS = Path(__file__).resolve().parents[1] / "fixtures" / "plan_ledger" / "rows.py"


def _rows():
    """The fixture that writes Story keys and their statuses as plans (doctor Story 83.5)."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("doctor_plan_ledger_rows", _ROWS)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ROWS = _rows()

# A contributor's own git config must not decide whether this suite passes.
# `git init` inherits GIT_DIR/GIT_WORK_TREE from the environment, commit signing
# turns every fixture commit into a gpg prompt or failure, and a global
# core.hooksPath can reject the commit outright.
#
# The scrub is an AUTOUSE FIXTURE mutating os.environ, not a private env dict
# handed to the helper below, because the helper is not the only git caller
# here: `cli_bridge.run_git` -- which the module under test goes through -- does
# `env = dict(os.environ)` at call time, so a dict scrubbed at the fixture
# boundary never reaches it. Verified: with GIT_DIR exported, the previous
# fixture-local form left 13 of these tests failing, including
# `test_non_repository_target_warns_instead_of_accusing`, which returned FAIL
# instead of WARN -- exactly the regression that test exists to catch.
_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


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
    repo.mkdir(parents=True, exist_ok=True)
    # --initial-branch pins the default branch regardless of the contributor's
    # own init.defaultBranch; these tests name `origin/main` explicitly, but a
    # deterministic starting branch keeps failures readable.
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _write_ledger(repo: Path, project: str, statuses: dict[str, str]) -> Path:
    """``statuses`` (``<epic>-<seq>-<slug>`` keys and their statuses) written as ``project``'s plans."""
    return ROWS.write(repo, project, statuses)


def _delete_ledger(repo: Path, project: str) -> None:
    ROWS.delete(repo, project)


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


def _origin_main_at(repo: Path, sha: str) -> None:
    """The remote-tracking ref `refs/remotes/origin/main` at `sha` (Story 31.1: never a local
    branch named `origin/main`, the very shadow the sources now read past)."""
    _git(repo, "update-ref", "refs/remotes/origin/main", sha)


# --- Clean revision range --------------------------------------------------


def test_clean_revision_range_reports_ok(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    _commit_all(repo, "unrelated change")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    assert findings[0].source is Source.LEDGER_REGRESSION
    assert findings[0].check == "ledger-regression"
    assert findings[0].status is DoctorStatus.OK


def test_new_ledger_at_head_is_not_a_regression(tmp_path: Path) -> None:
    """A ledger that doesn't exist at ``base`` yet has nothing to regress
    against -- ``_check``'s own ``before_text is None: continue`` branch."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    base_sha = _commit_all(repo, "seed, no ledger yet")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _commit_all(repo, "add the ledger for the first time")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.OK


# --- Regression --------------------------------------------------------


def test_done_key_regressed_reports_fail(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    _commit_all(repo, "regress the story")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.LEDGER_REGRESSION
    assert finding.check == "done-key-regressed"
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["project"] == "pyforge-doctor"
    assert any("1-1-foo" in key for key in finding.evidence["keys"])


# --- Renamed-but-still-done ----------------------------------------------


def test_renamed_but_still_done_key_is_not_a_regression(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-scaffold-the-kedro": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"a1-scaffold-the-kedro": "done"})
    _commit_all(repo, "normalize id to alias form")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].check == "ledger-regression"


# --- Ledger deleted while holding a done key -------------------------------


def test_ledger_deleted_while_holding_done_key_reports_fail(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    _delete_ledger(repo, "doctor")
    _commit_all(repo, "delete the ledger")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.LEDGER_REGRESSION
    assert finding.check == "ledger-deleted"
    assert finding.status is DoctorStatus.FAIL
    assert finding.evidence["project"] == "pyforge-doctor"
    assert "1-1-foo" in finding.evidence["keys"]


# --- Base ref unresolvable --------------------------------------------------


def test_unresolvable_base_ref_reports_warn(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _commit_all(repo, "seed ledger")
    # deliberately never create an "origin/main" branch/ref

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.LEDGER_REGRESSION
    assert finding.check == "ledger-regression"
    assert finding.status is DoctorStatus.WARN
    assert "origin/main" in finding.message


# --- Head ref unresolvable --------------------------------------------------


def test_unresolvable_head_ref_reports_one_warn_naming_it_and_no_fail(tmp_path: Path) -> None:
    """DW-FU-6-4-3: with `base` resolvable and `head` not, `head_sha` was empty, neither
    comparison branch ran, `_check` listed no ledgers at `head`, and every `done` key the
    base ledger held read as a `ledger-deleted` FAIL -- for a ref that never resolved."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done", "1-2-bar": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    findings = ledger.gather(repo, base="origin/main", head="no-such-ref")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.LEDGER_REGRESSION
    assert finding.check == "ledger-regression"
    assert finding.status is DoctorStatus.WARN
    assert "no-such-ref" in finding.message
    assert finding.evidence == {"base": "origin/main", "head": "no-such-ref", "target": str(repo), "unevaluable": True}
    assert not [f for f in findings if f.status is DoctorStatus.FAIL]


def test_resolvable_head_is_still_judged_after_the_head_probe(tmp_path: Path) -> None:
    """The probe is a gate, not a verdict: a `head` that resolves reaches the same comparison
    it always did, and a genuinely deleted ledger is still a `ledger-deleted` FAIL."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)
    _delete_ledger(repo, "doctor")
    _commit_all(repo, "delete the ledger")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [f.check for f in findings] == ["ledger-deleted"]
    assert findings[0].status is DoctorStatus.FAIL


# --- base == head, no parent ------------------------------------------------


def test_base_equals_head_with_no_parent_reports_warn(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    only_sha = _commit_all(repo, "the only commit, no parent")
    _origin_main_at(repo, only_sha)

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.source is Source.LEDGER_REGRESSION
    assert finding.check == "ledger-regression"
    assert finding.status is DoctorStatus.WARN
    assert "same commit" in finding.message


def test_base_equals_head_falls_back_to_parent_when_one_exists(tmp_path: Path) -> None:
    """Same-commit push-event shape (Design Notes): a real parent exists, so
    the fallback silently compares against it rather than warning."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _commit_all(repo, "seed ledger")

    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    head_sha = _commit_all(repo, "regress the story")
    _origin_main_at(repo, head_sha)

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.check == "done-key-regressed"
    assert finding.status is DoctorStatus.FAIL


# --- Multi-project aggregation ----------------------------------------------


def test_regressions_across_multiple_projects_are_all_reported_independently(
    tmp_path: Path,
) -> None:
    """The base/head ledger-path union spans every project's ledger, not
    just one -- a regression in "doctor" must not suppress or merge with a
    regression in "warden", and a clean third project must not produce a
    spurious finding of its own."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _write_ledger(repo, "warden", {"2-1-bar": "done"})
    _write_ledger(repo, "mason", {"3-1-baz": "done"})
    base_sha = _commit_all(repo, "seed three ledgers")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    _write_ledger(repo, "warden", {"2-1-bar": "backlog"})
    # "mason" is left untouched -- must not appear as a false positive.
    _commit_all(repo, "regress doctor and warden, leave mason clean")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 2
    assert {f.evidence["project"] for f in findings} == {"pyforge-doctor", "pyforge-warden"}
    assert all(f.check == "done-key-regressed" for f in findings)
    assert all(f.status is DoctorStatus.FAIL for f in findings)


# --- Cannot-evaluate names its real cause ----------------------------------


def test_non_repository_target_names_the_repository_not_the_ref(
    tmp_path: Path,
) -> None:
    """Both cases WARN, but the message must not send an operator hunting for
    a ref problem when the real state is "this isn't a git repository."."""
    plain_dir = tmp_path / "not-a-repo"
    plain_dir.mkdir()

    findings = ledger.gather(plain_dir, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.WARN
    assert "not a repository" in finding.message
    assert "not resolvable" not in finding.message


# --- The same-commit fallback announces itself ------------------------------


def test_base_substitution_is_recorded_in_evidence(tmp_path: Path) -> None:
    """When base==head the comparison silently moves to ``head^``. A --json
    consumer that asked for ``origin/main`` must be able to tell that it got a
    substituted base back, not the one it requested."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _commit_all(repo, "seed ledger")

    _write_ledger(repo, "doctor", {"1-1-foo": "done", "1-2-bar": "done"})
    head_sha = _commit_all(repo, "add another done story")
    _origin_main_at(repo, head_sha)

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["base_substituted"] is True
    assert finding.evidence["base_requested"] == "origin/main"
    assert finding.evidence["base"] != "origin/main"


def test_no_substitution_flag_when_base_is_used_as_requested(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    _commit_all(repo, "unrelated change")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    assert "base_substituted" not in findings[0].evidence
    assert "merge_base" not in findings[0].evidence
    assert "base_requested" not in findings[0].evidence
    assert findings[0].evidence["base"] == "origin/main"


# --- Story 27.1: a PR is judged at its merge-base, not base's own tip ------


def test_pr1465_shape_stale_head_after_unattended_main_promotion_is_ok(
    tmp_path: Path,
) -> None:
    """Herald PR #1465's exact shape: a story branch forks from ``main``,
    then ``main`` advances on its own (an unattended dispatch promoting a
    SIBLING story to `done`) before the PR's own detectors lane runs. Judged
    against ``base``'s tip, the promoted row reads as something this branch
    "un-finished," even though the branch never touched it. Judged against
    ``merge-base(base, head)`` -- the fork point -- there is nothing to see.
    """
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "herald", {"23-6-landing-fallout": "in-progress"})
    fork_sha = _commit_all(repo, "fork point")

    # The PR branch: an unrelated change, never touching 23-6.
    (repo / "pr-change.txt").write_text("noop\n", encoding="utf-8")
    head_sha = _commit_all(repo, "PR: unrelated change")

    # `main` advances independently from the SAME fork point, promoting the
    # sibling story to done -- this is the commit the stale PR head never saw.
    _git(repo, "checkout", "-q", fork_sha)
    _write_ledger(repo, "herald", {"23-6-landing-fallout": "done"})
    _commit_all(repo, "marshal: promote 23-6 to done")
    _origin_main_at(repo, "HEAD")
    _git(repo, "checkout", "-q", head_sha)

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.OK
    assert finding.check == "ledger-regression"
    assert finding.evidence["merge_base"] == fork_sha
    assert finding.evidence["base_requested"] == "origin/main"
    assert finding.evidence["base"] == fork_sha


def test_genuine_regression_survives_merge_base_substitution(tmp_path: Path) -> None:
    """The merge-base fix must not mask a regression the PR branch itself
    introduces -- only the false one caused by `main` moving independently."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    fork_sha = _commit_all(repo, "fork point")

    # The PR branch itself regresses the story.
    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    head_sha = _commit_all(repo, "PR: regress the story")

    # `main` independently advances with an unrelated change.
    _git(repo, "checkout", "-q", fork_sha)
    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    _commit_all(repo, "unrelated change on main")
    _origin_main_at(repo, "HEAD")
    _git(repo, "checkout", "-q", head_sha)

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.FAIL
    assert finding.check == "done-key-regressed"
    assert finding.evidence["merge_base"] == fork_sha


def test_merge_base_equal_to_base_tip_is_not_a_substitution(tmp_path: Path) -> None:
    """An ordinary linear PR (``base`` is already an ancestor of ``head``,
    the common case) must not be reported as substituted -- the merge-base
    IS ``base``'s own tip here, so ``effective_base`` stays the literal ref."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    _commit_all(repo, "PR: unrelated change")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    assert "merge_base" not in findings[0].evidence
    assert "base_substituted" not in findings[0].evidence
    assert findings[0].evidence["base"] == "origin/main"


def test_no_common_ancestor_reports_warn(tmp_path: Path) -> None:
    """Unrelated histories: ``git merge-base`` itself cannot resolve. This
    must degrade to a cannot-evaluate WARN, never silently fall back to
    comparing against ``base``'s tip (the bug this story fixes)."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _commit_all(repo, "main history")
    _origin_main_at(repo, "HEAD")

    _git(repo, "checkout", "-q", "--orphan", "unrelated")
    _git(repo, "rm", "-rf", "-q", ".")
    (repo / "other.txt").write_text("x\n", encoding="utf-8")
    _commit_all(repo, "an entirely unrelated root commit")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert len(findings) == 1
    finding = findings[0]
    assert finding.status is DoctorStatus.WARN
    assert finding.check == "ledger-regression"
    assert "no common ancestor" in finding.message
    assert set(finding.evidence) == {"base", "head", "target", "unevaluable"}


# --- Never raises, even on a non-UTF-8 committed blob -----------------------


def test_non_utf8_ledger_blob_at_head_warns_and_never_accuses(
    tmp_path: Path,
) -> None:
    """The spec's Always boundary is "degrade to a WARN/OK Finding on any
    unreadable/missing input, never raise". ``cli_bridge.run_git`` decodes with
    ``text=True`` and catches only TimeoutExpired/OSError, so a tracked ledger
    holding a non-UTF-8 byte used to raise UnicodeDecodeError straight out of
    ``gather``.

    Not raising is only half of it: ``_git`` maps the decode failure to None,
    which reads identically to "absent at head" -- so a purely COSMETIC edit
    that happened to introduce a non-UTF-8 byte was reported as a
    ``ledger-deleted`` FAIL, carrying a ``git checkout <base> -- <path>``
    remedy that would discard the head ledger. Nothing un-finished here, so a
    FAIL is not an acceptable verdict; a cannot-evaluate WARN is."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    bad = ROWS.plan(repo, "doctor", "1-1-foo")
    bad.write_bytes(bad.read_bytes().replace(b'story: "1-1-foo"', b'story: "1-1-f\xe9o"'))
    _commit_all(repo, "ledger with a non-utf8 byte")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert findings  # it RETURNED rather than raised
    assert all(f.source is Source.LEDGER_REGRESSION for f in findings)
    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert findings[0].check == "ledger-unreadable"
    # A cannot-evaluate must never hand out a destructive remedy.
    assert "remedy" not in findings[0].evidence


def test_an_unreadable_base_blob_is_not_mistaken_for_a_new_ledger(
    tmp_path: Path,
) -> None:
    """The mirror-image of the case above, and the more dangerous direction.
    An unreadable blob at BASE looks exactly like "this ledger did not exist at
    base" -- which ``_check`` skips as "nothing to regress" -- so a ledger that
    un-finished two stories between the two revisions was reported as a clean
    OK, with ``ledgers_compared`` positively asserting the ledger HAD been
    compared. The listings distinguish the two cases; nothing else does."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done", "1-2-bar": "done"})
    plans = [ROWS.plan(repo, "doctor", key) for key in ("1-1-foo", "1-2-bar")]
    for path in plans:
        # The byte sits on a line the one grep reads (a line it does not read is never decoded).
        path.write_bytes(path.read_bytes().replace(b'story: "', b'story: "caf\xe9-'))
    base_sha = _commit_all(repo, "seed plans with a non-utf8 line")
    _origin_main_at(repo, base_sha)

    for path in plans:
        path.write_bytes(path.read_bytes().replace(b'status: "done"', b'status: "backlog"'))
    _commit_all(repo, "un-finish both stories")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [f.status for f in findings] == [DoctorStatus.WARN]
    assert findings[0].check == "ledger-unreadable"
    # The green that used to be reported here claimed a comparison that never
    # happened; a ledger whose blob was never read is not a ledger compared.
    assert findings[0].evidence["ledgers_compared"] == 0


def test_gather_uses_origin_main_and_head_when_no_range_is_given(
    tmp_path: Path,
) -> None:
    """The spec's Design Notes make the defaults a contract ("exactly match
    each original script's own hardcoded behavior"), and every other test in
    this file passes ``base``/``head`` explicitly -- so ``"main"`` for
    ``"origin/main"`` would have shipped green. Called with neither argument,
    against a repo whose only resolvable base ref is ``origin/main``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    _commit_all(repo, "un-finish the story")

    findings = ledger.gather(repo)

    assert [f.status for f in findings] == [DoctorStatus.FAIL]
    assert findings[0].check == "done-key-regressed"
    assert findings[0].evidence["base"] == "origin/main"
    assert findings[0].evidence["head"] == "HEAD"


# --- Evidence shape is uniform across both cannot-evaluate WARNs -----------


def test_both_warn_paths_carry_the_same_evidence_keys(tmp_path: Path) -> None:
    """Same source, same check, same status -- a consumer reading
    evidence["target"] must not KeyError depending on which WARN fired."""
    unresolvable = tmp_path / "unresolvable"
    _init_repo(unresolvable)
    _write_ledger(unresolvable, "doctor", {"1-1-foo": "done"})
    _commit_all(unresolvable, "seed ledger")  # no origin/main branch created

    no_parent = tmp_path / "no-parent"
    _init_repo(no_parent)
    _write_ledger(no_parent, "doctor", {"1-1-foo": "done"})
    only_sha = _commit_all(no_parent, "the only commit")
    _origin_main_at(no_parent, only_sha)

    a = ledger.gather(unresolvable, base="origin/main", head="HEAD")[0]
    b = ledger.gather(no_parent, base="origin/main", head="HEAD")[0]

    assert a.status is DoctorStatus.WARN
    assert b.status is DoctorStatus.WARN
    assert set(a.evidence) == set(b.evidence) == {"base", "head", "target", "unevaluable"}


# --- Evidence is machine-shaped, not print-shaped --------------------------


def test_regression_evidence_carries_structured_transitions(tmp_path: Path) -> None:
    """``keys`` is bare story keys under BOTH check kinds; the old->new
    transition travels beside it already parsed, so a --json consumer never has
    to re-parse a display string."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    base_sha = _commit_all(repo, "seed ledger")
    _origin_main_at(repo, base_sha)

    _write_ledger(repo, "doctor", {"1-1-foo": "in-progress"})
    _commit_all(repo, "regress the story")

    finding = ledger.gather(repo, base="origin/main", head="HEAD")[0]

    assert finding.evidence["keys"] == ["1-1-foo"]
    assert finding.evidence["transitions"] == [{"key": "1-1-foo", "from": "done", "to": "in-progress"}]


# --- A green verdict says how much it measured ------------------------------


def test_ok_finding_reports_how_many_ledgers_were_compared(tmp_path: Path) -> None:
    """ "Clean" and "found nothing to look at" are the same empty finding list.
    Both still report OK (that verdict question is deferred), but the count
    makes them distinguishable in the report."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", {"1-1-foo": "done"})
    _write_ledger(repo, "warden", {"2-1-bar": "done"})
    base_sha = _commit_all(repo, "seed two ledgers")
    _origin_main_at(repo, base_sha)

    (repo / "unrelated.txt").write_text("noop\n", encoding="utf-8")
    _commit_all(repo, "unrelated change")

    finding = ledger.gather(repo, base="origin/main", head="HEAD")[0]
    assert finding.status is DoctorStatus.OK
    assert finding.evidence["ledgers_compared"] == 2

    empty = tmp_path / "empty"
    _init_repo(empty)
    (empty / "x.txt").write_text("x\n", encoding="utf-8")
    empty_base = _commit_all(empty, "no ledgers at all")
    _origin_main_at(empty, empty_base)
    (empty / "y.txt").write_text("y\n", encoding="utf-8")
    _commit_all(empty, "still no ledgers")

    vacuous = ledger.gather(empty, base="origin/main", head="HEAD")[0]
    assert vacuous.status is DoctorStatus.WARN
    assert vacuous.check == "ledger-inventory"
    assert vacuous.evidence["ledgers"] == 0


# --- Story 25.3: the fold PR's re-key map ------------------------------------
#
# CHNSTN-CAP-3(g): a station fold renumbers every key and
# ships rekey-<date>.md beside its ticket. A `done` row whose key moves per
# the map -- INCLUDING a slug change, which `_tail` continuity cannot see --
# is the same row; a status flip through the map is still a regression; a map
# line naming a key that exists on neither side is dangling.


def _write_rekey(repo: Path, project: str, text: str, name: str = "rekey-2026-09-20.md") -> Path:
    return ROWS.write_file(repo, project, name, text)


def _rebased_repo(tmp_path: Path) -> Path:
    """Base: a 3-epic ledger with legacy numbering and one divergent slug.
    Head: renumbered sequentially, slug fixed, map shipped."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "46-1-old-slug": "done",
            "46-2-keep": "done",
            "47-1-thing": "backlog",
            "epic-46": "done",
        },
    )
    base_sha = _commit_all(repo, "seed legacy numbering")
    _origin_main_at(repo, base_sha)
    return repo


def test_rekey_pure_renumber_with_slug_change_is_continuity(tmp_path: Path) -> None:
    repo = _rebased_repo(tmp_path)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "1-1-new-slug": "done",  # number AND slug changed -- only the map can see it
            "1-2-keep": "done",
            "2-1-thing": "backlog",
            "epic-1": "done",
        },
    )
    _write_rekey(
        repo,
        "pyforge-marshal",
        "# fold\n46-1-old-slug -> 1-1-new-slug\n46-2-keep -> 1-2-keep\n47-1-thing -> 2-1-thing\nepic-46 -> epic-1\n",
    )
    _commit_all(repo, "rebase marshal chain")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")
    assert [f.check for f in findings] == ["ledger-regression"]
    assert findings[0].status is DoctorStatus.OK


def test_rekey_without_a_map_a_slug_change_still_regresses(tmp_path: Path) -> None:
    """Pins that the map is load-bearing: `_tail` continuity covers a numeric
    prefix change on a story key, not a slug change -- and never an epic
    row (`epic-46` -> `epic-1` has no tail), so both regress without it."""
    repo = _rebased_repo(tmp_path)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "1-1-new-slug": "done",
            "1-2-keep": "done",
            "2-1-thing": "backlog",
            "epic-1": "done",
        },
    )
    _commit_all(repo, "rebase without shipping the map")
    findings = ledger.gather(repo, base="origin/main", head="HEAD")
    (f,) = findings
    assert f.check == "done-key-regressed" and f.status is DoctorStatus.FAIL
    # A plan carries no epic's status (doctor Story 83.5): only the story regresses.
    assert f.evidence["keys"] == ["46-1-old-slug"]


def test_rekey_status_flip_through_the_map_is_still_a_regression(tmp_path: Path) -> None:
    repo = _rebased_repo(tmp_path)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "1-1-new-slug": "backlog",  # moved AND un-finished
            "1-2-keep": "done",
            "2-1-thing": "backlog",
            "epic-1": "done",
        },
    )
    _write_rekey(
        repo,
        "pyforge-marshal",
        "46-1-old-slug -> 1-1-new-slug\n46-2-keep -> 1-2-keep\n47-1-thing -> 2-1-thing\nepic-46 -> epic-1\n",
    )
    _commit_all(repo, "rebase and regress one row")
    findings = ledger.gather(repo, base="origin/main", head="HEAD")
    (f,) = findings
    assert f.check == "done-key-regressed" and f.status is DoctorStatus.FAIL
    assert f.evidence["transitions"] == [{"key": "1-1-new-slug", "from": "done", "to": "backlog"}]


def test_rekey_dangling_line_is_its_own_fail(tmp_path: Path) -> None:
    repo = _rebased_repo(tmp_path)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "1-1-new-slug": "done",
            "1-2-keep": "done",
            "2-1-thing": "backlog",
            "epic-1": "done",
        },
    )
    _write_rekey(
        repo,
        "pyforge-marshal",
        "46-1-old-slug -> 1-1-new-slug\n46-2-keep -> 1-2-keep\n"
        "47-1-thing -> 2-1-thing\nepic-46 -> epic-1\n"
        "99-9-never-existed -> 1-9-nope\n"  # old key not on base
        "46-2-keep -> 1-2-keep\n",
    )  # duplicate old key -> malformed map
    _commit_all(repo, "rebase with a bad map")
    checks = sorted(f.check for f in ledger.gather(repo, base="origin/main", head="HEAD"))
    assert checks == ["rekey-map-dangling", "rekey-map-malformed"]


def test_rekey_map_already_on_base_is_inert(tmp_path: Path) -> None:
    """Once merged, the map is in both revisions; its old keys no longer
    exist anywhere, and that must NOT read as dangling forever."""
    repo = _rebased_repo(tmp_path)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {
            "1-1-new-slug": "done",
            "1-2-keep": "done",
            "2-1-thing": "backlog",
            "epic-1": "done",
        },
    )
    _write_rekey(
        repo,
        "pyforge-marshal",
        "46-1-old-slug -> 1-1-new-slug\n46-2-keep -> 1-2-keep\n47-1-thing -> 2-1-thing\nepic-46 -> epic-1\n",
    )
    merged = _commit_all(repo, "fold merged")
    _origin_main_at(repo, merged)
    (repo / "later.txt").write_text("x\n", encoding="utf-8")
    _commit_all(repo, "a later, unrelated PR")
    findings = ledger.gather(repo, base="origin/main", head="HEAD")
    assert [f.check for f in findings] == ["ledger-regression"]
    assert findings[0].status is DoctorStatus.OK


# --- Story 41.5: a new story reopens its done epic ------------------------
#
# The sync rolled `epic-N` from its stories (`promote_sprint_status.apply_epic_rollups`),
# so adding a story to a done epic wrote `epic-N: in-progress`. Doctor Story 83.5: a plan
# carries a story's status and never an epic's, so the checks compare story keys only; the
# cases that judged an `epic-N` row alone left with the sprint ledger, and every story key
# is still judged. `epic_reopened_by_new_story`, the rule that excused a roll-up's reopen,
# left with them: no plan key is an `epic-N` row, so nothing called it.

_DONE_EPIC = {"epic-9": "done", "9-1-first": "done", "9-2-second": "done"}


def _regression_after(tmp_path: Path, head: dict[str, str]) -> tuple:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _DONE_EPIC)
    _origin_main_at(repo, _commit_all(repo, "seed a done epic"))
    _write_ledger(repo, "doctor", head)
    _commit_all(repo, "head")
    return ledger.gather(repo, base="origin/main", head="HEAD")


def test_a_new_story_never_excuses_another_story_leaving_done(tmp_path: Path) -> None:
    head = {**_DONE_EPIC, "epic-9": "in-progress", "9-2-second": "in-progress", "9-3-new": "backlog"}

    findings = _regression_after(tmp_path, head)

    assert len(findings) == 1
    assert findings[0].check == "done-key-regressed"
    assert findings[0].evidence["keys"] == ["9-2-second"]


def test_an_epic_reopened_by_its_own_story_regressing_reports_both_keys(tmp_path: Path) -> None:
    findings = _regression_after(tmp_path, {**_DONE_EPIC, "epic-9": "in-progress", "9-2-second": "in-progress"})

    assert findings[0].check == "done-key-regressed"
    assert findings[0].evidence["keys"] == ["9-2-second"]


def test_a_re_key_line_whose_old_key_survives_neither_hides_the_story_nor_reopens_the_epic(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _DONE_EPIC)
    _origin_main_at(repo, _commit_all(repo, "seed a done epic"))
    _write_ledger(
        repo,
        "doctor",
        {**_DONE_EPIC, "epic-9": "in-progress", "9-1-first": "backlog", "12-1-first": "done", "epic-12": "done"},
    )
    _write_rekey(repo, "doctor", "9-1-first -> 12-1-first\n")
    _commit_all(repo, "a re-key that copies a key")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    by_check = {f.check: f for f in findings}
    assert by_check["rekey-map-dangling"].evidence["transitions"] == [
        {"line": "9-1-first -> 12-1-first", "why": "9-1-first still in HEAD"}
    ]
    # The story's tail survives in `12-1-first` (continuity); no epic row is compared.
    assert "done-key-regressed" not in by_check


def test_a_renumbering_chain_in_a_fold_map_is_not_dangling(tmp_path: Path) -> None:
    # A compaction folds epics 1, 3, 4 into 1, 2, 3: `epic-3` survives at head as the new
    # name of `epic-4`. The atlas fold (rekey-2026-09-17.md) has 20 such lines.
    repo = tmp_path / "repo"
    _init_repo(repo)
    seed = {"epic-1": "done", "1-1-a": "done", "epic-3": "done", "3-1-b": "done", "epic-4": "done", "4-1-c": "done"}
    _write_ledger(repo, "doctor", seed)
    _origin_main_at(repo, _commit_all(repo, "seed epics 1, 3 and 4"))
    _write_ledger(
        repo,
        "doctor",
        {"epic-1": "done", "1-1-a": "done", "epic-2": "done", "2-1-b": "done", "epic-3": "done", "3-1-c": "done"},
    )
    _write_rekey(repo, "doctor", "epic-3 -> epic-2\n3-1-b -> 2-1-b\nepic-4 -> epic-3\n4-1-c -> 3-1-c\n")
    _commit_all(repo, "fold: compact the numbering")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]


def test_an_identity_line_in_a_fold_map_is_not_dangling(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _DONE_EPIC)
    _origin_main_at(repo, _commit_all(repo, "seed a done epic"))
    _write_rekey(repo, "doctor", "9-1-first -> 9-1-first\n")
    _commit_all(repo, "a map that names a key unchanged")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]


# --- The retirement map -------------------------------------------------------
#
# A pull request that removes a `done` Story whose result is gone from the tree ships
# retired-<date>.md beside the initiative's ticket and lists the Story's key in it. A key a
# map new in the range lists is a retirement, reported as a warning. A line that retires
# nothing is dangling and fails: the rule excuses a removal, never a Story that is still there.

_STORIES = {"9-1-first": "done", "9-2-second": "done", "9-3-third": "backlog"}


def _write_retired(repo: Path, project: str, text: str, name: str = "retired-2026-12-26.md") -> str:
    """Write a retirement map beside ``project``'s ticket and return its path as git names it."""
    return ROWS.write_file(repo, project, name, text).relative_to(repo).as_posix()


def _loose_plan(repo: Path, project: str, stem: str, frontmatter: str, epic: str = "epic-loose") -> str:
    """A plan in an epic folder no breakdown lists, so it is judged under its path. ``ROWS`` rebuilds the store on
    every write: call this after the last of them. Returns the plan's path as git names it."""
    path = ROWS.folder(repo, project) / "tickets" / epic / "tickets" / f"{stem}-plan.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{frontmatter}---\n\n# {stem}\n\n" + "A line of the build record.\n" * 12, encoding="utf-8")
    return path.relative_to(repo).as_posix()


def _seeded(tmp_path: Path, rows: dict[str, str] = _STORIES) -> Path:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", rows)
    _origin_main_at(repo, _commit_all(repo, "seed the Stories"))
    return repo


def _without(rows: dict[str, str], *keys: str) -> dict[str, str]:
    return {key: status for key, status in rows.items() if key not in keys}


def test_a_retired_done_key_passes_with_a_warning_that_names_it_and_its_map(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    retired = _write_retired(repo, "doctor", "# the guard this Story built is gone\n9-2-second\n")
    _commit_all(repo, "remove a done Story and retire its key")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-retired", DoctorStatus.WARN)]
    assert findings[0].source is Source.LEDGER_REGRESSION
    assert findings[0].evidence["project"] == "pyforge-doctor"
    assert findings[0].evidence["count"] == 1
    assert findings[0].evidence["keys"] == ["9-2-second"]
    assert findings[0].evidence["maps"] == [retired]
    assert "9-2-second" in findings[0].message and retired in findings[0].message
    assert "remedy" not in findings[0].evidence


def test_only_a_listed_key_is_retired_and_the_other_removed_key_still_regresses(tmp_path: Path) -> None:
    repo = _seeded(tmp_path, {**_STORIES, "9-4-fourth": "done"})
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    _write_retired(repo, "doctor", "9-2-second\n")
    _commit_all(repo, "remove two done Stories, retire one")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "done-key-retired"]
    assert by_check["done-key-retired"].evidence["keys"] == ["9-2-second"]
    assert by_check["done-key-regressed"].status is DoctorStatus.FAIL
    assert by_check["done-key-regressed"].evidence["transitions"] == [
        {"key": "9-4-fourth", "from": "done", "to": "<absent>"}
    ]


def test_a_retired_plan_keyed_by_its_path_passes_with_the_warning(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _STORIES)
    loose = _loose_plan(repo, "doctor", "story-with-no-key", "status: done\n")
    _origin_main_at(repo, _commit_all(repo, "seed the Stories and a plan keyed by its path"))
    _write_ledger(repo, "doctor", _STORIES)  # the rebuild takes the loose plan out
    retired = _write_retired(repo, "doctor", f"{loose}\n")
    _commit_all(repo, "remove the plan and retire its path")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-retired", DoctorStatus.WARN)]
    assert findings[0].evidence["keys"] == [loose]
    assert findings[0].evidence["maps"] == [retired]


def test_a_retirement_line_whose_key_is_still_present_at_head_is_dangling(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    retired = _write_retired(repo, "doctor", "9-2-second\n")
    _commit_all(repo, "a map that lists a Story that is still there")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["keys"] == ["9-2-second"]
    assert findings[0].evidence["transitions"] == [
        {"line": "9-2-second", "why": "9-2-second still in HEAD", "map": retired}
    ]
    assert "remedy" not in findings[0].evidence


def test_a_retirement_line_never_excuses_a_key_that_left_done_and_is_still_there(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", {**_STORIES, "9-2-second": "in-progress"})
    _write_retired(repo, "doctor", "9-2-second\n")
    _commit_all(repo, "reopen a done Story behind a retirement line")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "retire-map-dangling"]
    assert by_check["done-key-regressed"].evidence["transitions"] == [
        {"key": "9-2-second", "from": "done", "to": "in-progress"}
    ]


def test_a_retirement_line_never_excuses_a_key_that_left_done_in_a_file_at_another_path(tmp_path: Path) -> None:
    """The plan's file at the base is gone, and its key is still at the head, in another file and not ``done``."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _STORIES)
    _loose_plan(repo, "doctor", "story-that-moves", 'status: done\nstory: "9-9-moves"\n')
    _origin_main_at(repo, _commit_all(repo, "seed the Stories"))
    _write_ledger(repo, "doctor", _STORIES)
    retired = _write_retired(repo, "doctor", "9-9-moves\n")
    _loose_plan(repo, "doctor", "story-that-moves", 'status: in-progress\nstory: "9-9-moves"\n', epic="epic-other")
    _commit_all(repo, "reopen a done Story in another folder behind a retirement line")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "retire-map-dangling"]
    assert by_check["retire-map-dangling"].evidence["transitions"] == [
        {"line": "9-9-moves", "why": "9-9-moves still in HEAD", "map": retired}
    ]
    assert by_check["done-key-regressed"].evidence["transitions"] == [
        {"key": "9-9-moves", "from": "done", "to": "in-progress"}
    ]


def test_a_retirement_line_whose_key_was_not_done_at_base_is_dangling(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-3-third"))
    retired = _write_retired(repo, "doctor", "9-3-third\n99-9-never-there\n")
    _commit_all(repo, "retire a Story that was never done, and one that never was")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["count"] == 2
    assert findings[0].evidence["transitions"] == [
        {"line": "9-3-third", "why": "9-3-third reads `backlog` in origin/main, not `done`", "map": retired},
        {"line": "99-9-never-there", "why": "99-9-never-there not in origin/main", "map": retired},
    ]


def test_a_retirement_line_whose_plan_file_is_still_at_head_is_dangling(tmp_path: Path) -> None:
    """A plan whose ``status`` line is deleted has no key at the head, and its file is still there: nothing was
    removed, so the line retires nothing and the Story still reads as one that left ``done``."""
    repo = _seeded(tmp_path)
    retired = _write_retired(repo, "doctor", "9-2-second\n")
    plan = ROWS.plan(repo, "doctor", "9-2-second")
    plan.write_text(
        "".join(line for line in plan.read_text(encoding="utf-8").splitlines(keepends=True) if "status:" not in line),
        encoding="utf-8",
    )
    _commit_all(repo, "strip a done plan's status behind a retirement line")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "retire-map-dangling"]
    assert by_check["retire-map-dangling"].evidence["transitions"] == [
        {"line": "9-2-second", "why": f"plan {plan.relative_to(repo).as_posix()} still in HEAD", "map": retired}
    ]
    assert by_check["done-key-regressed"].evidence["keys"] == ["9-2-second"]


def test_a_retirement_map_that_lists_no_key_is_dangling(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    retired = _write_retired(repo, "doctor", "# nothing retired yet\n")
    _commit_all(repo, "a map with no key")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["keys"] == []
    assert findings[0].evidence["transitions"] == [{"line": "", "why": "the map lists no key", "map": retired}]


def test_a_malformed_retirement_map_fails_and_its_clean_lines_still_retire(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    retired = _write_retired(repo, "doctor", "9-2-second\n9-1-first -> 10-1-first\n- 9-3-third\n9-2-second\n")
    _commit_all(repo, "a map with two lines that are no key and one key twice")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-retired", "retire-map-malformed"]
    malformed = by_check["retire-map-malformed"]
    assert malformed.status is DoctorStatus.FAIL
    assert malformed.evidence["path"] == retired
    assert malformed.evidence["count"] == 3
    assert malformed.evidence["keys"] == [
        "line 2: '9-1-first -> 10-1-first'",
        "line 3: '- 9-3-third'",
        "line 4: duplicate key '9-2-second'",
    ]
    assert "remedy" not in malformed.evidence
    assert by_check["done-key-retired"].evidence["keys"] == ["9-2-second"]


def test_a_key_listed_by_two_new_maps_of_one_initiative_is_reported(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    first = _write_retired(repo, "doctor", "9-2-second\n")
    second = _write_retired(repo, "doctor", "9-2-second\n", name="retired-2026-12-27.md")
    _commit_all(repo, "two maps list one key")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-retired", "retire-map-malformed"]
    assert by_check["retire-map-malformed"].evidence["path"] == second
    assert by_check["retire-map-malformed"].evidence["keys"] == [f"duplicate key '9-2-second', also in {first}"]
    assert by_check["done-key-retired"].evidence["maps"] == [first]


def test_a_retirement_map_git_cannot_read_warns_and_retires_nothing(tmp_path: Path) -> None:
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    retired = _write_retired(repo, "doctor", "")
    (repo / retired).write_bytes(b"9-2-second\n# caf\xe9\n")
    _commit_all(repo, "a map that is not UTF-8")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "retire-map-unreadable"]
    assert by_check["retire-map-unreadable"].status is DoctorStatus.WARN
    assert by_check["retire-map-unreadable"].evidence["path"] == retired
    assert by_check["done-key-regressed"].evidence["keys"] == ["9-2-second"]


def test_a_retirement_map_already_tracked_at_base_retires_nothing(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _STORIES)
    _write_retired(repo, "doctor", "9-2-second\n")
    _origin_main_at(repo, _commit_all(repo, "the map is on the base"))
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    _commit_all(repo, "remove a done Story the base's map lists")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-regressed", DoctorStatus.FAIL)]
    assert findings[0].evidence["keys"] == ["9-2-second"]


def test_a_merged_retirement_map_is_inert(tmp_path: Path) -> None:
    """Once merged, the map is in both revisions; the keys it lists are in neither, and that never reads as dangling."""
    repo = _seeded(tmp_path)
    _write_ledger(repo, "doctor", _without(_STORIES, "9-2-second"))
    _write_retired(repo, "doctor", "9-2-second\n")
    _origin_main_at(repo, _commit_all(repo, "the retirement merged"))
    (repo / "later.txt").write_text("x\n", encoding="utf-8")
    _commit_all(repo, "a later pull request")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("ledger-regression", DoctorStatus.OK)]


def test_a_key_a_re_key_map_moves_is_never_retired_in_the_same_range(tmp_path: Path) -> None:
    """A Story cannot be both moved and gone. The retirement line is the one that holds nothing, so it is the
    failure, as ``retire-map-dangling``; the re-key line is judged by its own rule and stands."""
    repo = _seeded(tmp_path, {"46-1-old-slug": "done", "46-2-keep": "done"})
    _write_ledger(repo, "doctor", {"1-1-new-slug": "done", "46-2-keep": "done"})
    _write_rekey(repo, "doctor", "46-1-old-slug -> 1-1-new-slug\n")
    retired = _write_retired(repo, "doctor", "46-1-old-slug\n1-1-new-slug\n")
    _commit_all(repo, "move a Story and list both its keys as retired")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["transitions"] == [
        {"line": "46-1-old-slug", "why": "a re-key map of this range moves 46-1-old-slug", "map": retired},
        {"line": "1-1-new-slug", "why": "a re-key map of this range moves 1-1-new-slug", "map": retired},
    ]


def test_the_new_key_of_a_re_key_line_that_moved_nothing_is_not_retired(tmp_path: Path) -> None:
    """The re-key line names a new key the head does not hold, so it is dangling. Listing that new key as retired
    excuses nothing: the Story still reads as one that left ``done``."""
    repo = _seeded(tmp_path, {"46-1-old-slug": "done", "46-2-keep": "done"})
    _write_ledger(repo, "doctor", {"46-2-keep": "done"})
    _write_rekey(repo, "doctor", "46-1-old-slug -> 1-1-new-slug\n")
    retired = _write_retired(repo, "doctor", "1-1-new-slug\n")
    _commit_all(repo, "remove a Story behind a re-key line and a retirement line")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "rekey-map-dangling", "retire-map-dangling"]
    assert by_check["retire-map-dangling"].evidence["transitions"] == [
        {"line": "1-1-new-slug", "why": "a re-key map of this range moves 1-1-new-slug", "map": retired}
    ]
    assert by_check["done-key-regressed"].evidence["transitions"] == [
        {"key": "1-1-new-slug", "from": "done", "to": "<absent>"}
    ]


def test_one_range_moves_a_story_by_a_re_key_map_and_retires_another(tmp_path: Path) -> None:
    repo = _seeded(tmp_path, {"46-1-old-slug": "done", "46-2-gone": "done"})
    _write_ledger(repo, "doctor", {"1-1-new-slug": "done"})
    _write_rekey(repo, "doctor", "46-1-old-slug -> 1-1-new-slug\n")
    _write_retired(repo, "doctor", "46-2-gone\n")
    _commit_all(repo, "move one Story and retire another")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-retired", DoctorStatus.WARN)]
    assert findings[0].evidence["keys"] == ["46-2-gone"]


def test_a_retirement_line_for_a_story_that_lives_on_under_another_key_is_dangling(tmp_path: Path) -> None:
    """``1-1-scaffold`` at the base is ``a1-scaffold`` at the head, still ``done``: the Story lives, so the line
    retires nothing."""
    repo = _seeded(tmp_path, {"1-1-scaffold-the-kedro": "done"})
    _write_ledger(repo, "doctor", {"a1-scaffold-the-kedro": "done"})
    retired = _write_retired(repo, "doctor", "1-1-scaffold-the-kedro\n")
    _commit_all(repo, "a Story takes another id and its first key is listed as retired")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["transitions"] == [
        {
            "line": "1-1-scaffold-the-kedro",
            "why": "1-1-scaffold-the-kedro is still `done` in HEAD under another key or path",
            "map": retired,
        }
    ]


def test_a_retirement_map_of_an_initiative_with_no_plan_at_either_revision_is_dangling(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"1-1-foo": "done"})
    _origin_main_at(repo, _commit_all(repo, "seed marshal's Stories"))
    retired = _write_retired(repo, "doctor", "9-1-first\n")
    _commit_all(repo, "a map in an initiative that holds no plan")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("retire-map-dangling", DoctorStatus.FAIL)]
    assert findings[0].evidence["project"] == "pyforge-doctor"
    assert findings[0].evidence["transitions"] == [
        {"line": "9-1-first", "why": "9-1-first not in origin/main", "map": retired}
    ]


def test_an_initiative_whose_every_plan_is_retired_is_not_read_as_deleted(tmp_path: Path) -> None:
    repo = _seeded(tmp_path, {"9-1-first": "done", "9-2-second": "done"})
    _write_ledger(repo, "doctor", {})
    retired = _write_retired(repo, "doctor", "9-1-first\n9-2-second\n")
    _commit_all(repo, "retire every Story of an initiative")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-retired", DoctorStatus.WARN)]
    assert findings[0].evidence["keys"] == ["9-1-first", "9-2-second"]
    assert findings[0].evidence["maps"] == [retired]


def test_an_initiative_with_every_plan_deleted_and_one_key_not_retired_is_still_deleted(tmp_path: Path) -> None:
    repo = _seeded(tmp_path, {"9-1-first": "done", "9-2-second": "done"})
    _write_ledger(repo, "doctor", {})
    _write_retired(repo, "doctor", "9-1-first\n")
    _commit_all(repo, "delete every plan and retire one key")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-retired", "ledger-deleted"]
    assert by_check["ledger-deleted"].status is DoctorStatus.FAIL
    assert by_check["ledger-deleted"].evidence["keys"] == ["9-2-second"]
    assert by_check["done-key-retired"].evidence["keys"] == ["9-1-first"]


# --- A plan keyed by its path that git records under a new path ----------------
#
# A plan with no `story` key, in an epic folder the working tree's breakdown does not list, is
# judged under its path. When its epic's folder takes a new name the path changes and the
# plan is the same one: git records the file under its new path, and that record is the
# continuity. Its status is then read at the new path, so a plan that left `done` on the way
# is still a regression.

_RECORD = "A line of the build record, kept as the Story left it.\n" * 12


def _one_epic(repo: Path, slug: str, titles: tuple[str, ...], status: str = "done", record: str = _RECORD) -> list[str]:
    """Doctor's initiative rebuilt with one epic, in the folder ``slug``, holding one Story for each title; no plan
    carries a ``story`` key. Returns each plan's path as git names it, in the titles' order."""
    shutil.rmtree(planning_store.store_root(repo), ignore_errors=True)
    entries = tuple(
        kit.Entry(id=number, title=title, plan=kit.Plan(status=status, body=record))
        for number, title in enumerate(titles, start=1)
    )
    epic = kit.Epic(id=7, title="An epic", slug=slug, entries=entries)
    built = kit.build_store(repo, (kit.Initiative(name="doctor", epics=(epic,)),))
    return [built.plans[f"doctor:7.{number}"].relative_to(repo).as_posix() for number in range(1, len(titles) + 1)]


def test_a_done_plan_keyed_by_its_path_that_git_records_under_a_new_path_is_the_same_plan(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (old,) = _one_epic(repo, "epic-says-the-first-name", ("Says the first name",))
    _origin_main_at(repo, _commit_all(repo, "seed a done Story"))
    (new,) = _one_epic(repo, "epic-says-the-second-name", ("Says the second name",))
    _commit_all(repo, "the epic and its Story take new names")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("ledger-key-moved", DoctorStatus.OK)]
    assert findings[0].evidence["project"] == "pyforge-doctor"
    assert findings[0].evidence["keys"] == [old]
    assert new in findings[0].message


def test_the_record_of_a_new_path_is_read_whatever_the_repository_s_diff_settings_say(tmp_path: Path) -> None:
    """Two plans move at once in a repository that turns rename detection off and caps it at one file: the verdict
    is the one every machine gives."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    _git(repo, "config", "diff.renames", "false")
    _git(repo, "config", "diff.renameLimit", "1")
    old = _one_epic(repo, "epic-says-the-first-name", ("Says the first name", "Keeps the first name"))
    _origin_main_at(repo, _commit_all(repo, "seed two done Stories"))
    _one_epic(repo, "epic-says-the-second-name", ("Says the second name", "Keeps the second name"))
    _commit_all(repo, "the epic and its Stories take new names")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("ledger-key-moved", DoctorStatus.OK)] * 2
    assert sorted(key for f in findings for key in f.evidence["keys"]) == sorted(old)


def test_a_plan_keyed_by_its_path_that_is_not_done_under_its_new_path_is_a_regression(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (old,) = _one_epic(repo, "epic-says-the-first-name", ("Says the first name",))
    _origin_main_at(repo, _commit_all(repo, "seed a done Story"))
    _one_epic(repo, "epic-says-the-second-name", ("Says the second name",), status="in-review")
    _commit_all(repo, "the Story takes a new name and leaves done")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-regressed", DoctorStatus.FAIL)]
    assert findings[0].evidence["transitions"] == [{"key": old, "from": "done", "to": "in-review"}]
    assert findings[0].evidence["plans"] == [old]


def test_a_plan_keyed_by_its_path_that_git_pairs_with_no_file_is_still_a_regression(tmp_path: Path) -> None:
    """The plan is deleted and another, of other text, is added: git records no new path for it."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (old,) = _one_epic(repo, "epic-says-the-first-name", ("Says the first name",))
    _origin_main_at(repo, _commit_all(repo, "seed a done Story"))
    other = "".join(f"Step {number} of another Story's build, unlike any line before it.\n" for number in range(40))
    _one_epic(repo, "epic-holds-another-story", ("Another Story altogether",), record=other)
    _commit_all(repo, "one Story is deleted and another is written")

    findings = ledger.gather(repo, base="origin/main", head="HEAD")

    assert [(f.check, f.status) for f in findings] == [("done-key-regressed", DoctorStatus.FAIL)]
    assert findings[0].evidence["transitions"] == [{"key": old, "from": "done", "to": "<absent>"}]


def test_a_retirement_line_for_a_plan_git_records_under_a_new_path_is_dangling(tmp_path: Path) -> None:
    """The plan lives on under its new path, so the line retires nothing and the plan is reported as moved."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    (old,) = _one_epic(repo, "epic-says-the-first-name", ("Says the first name",))
    _origin_main_at(repo, _commit_all(repo, "seed a done Story"))
    (new,) = _one_epic(repo, "epic-says-the-second-name", ("Says the second name",))
    retired = ROWS.folder(repo, "doctor") / "retired-2026-12-26.md"
    retired.write_text(f"{old}\n", encoding="utf-8")
    _commit_all(repo, "the Story takes a new name and its first path is listed as retired")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["ledger-key-moved", "retire-map-dangling"]
    assert by_check["retire-map-dangling"].evidence["transitions"] == [
        {"line": old, "why": f"plan {old} is {new} in HEAD", "map": retired.relative_to(repo).as_posix()}
    ]


def test_a_retirement_line_never_excuses_a_plan_that_left_done_under_its_new_path(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    (old,) = _one_epic(repo, "epic-says-the-first-name", ("Says the first name",))
    _origin_main_at(repo, _commit_all(repo, "seed a done Story"))
    (new,) = _one_epic(repo, "epic-says-the-second-name", ("Says the second name",), status="in-review")
    retired = ROWS.folder(repo, "doctor") / "retired-2026-12-26.md"
    retired.write_text(f"{old}\n", encoding="utf-8")
    _commit_all(repo, "the Story takes a new name, leaves done, and its first path is listed as retired")

    by_check = {f.check: f for f in ledger.gather(repo, base="origin/main", head="HEAD")}

    assert sorted(by_check) == ["done-key-regressed", "retire-map-dangling"]
    assert by_check["done-key-regressed"].evidence["transitions"] == [{"key": old, "from": "done", "to": "in-review"}]
    assert by_check["retire-map-dangling"].evidence["transitions"] == [
        {"line": old, "why": f"plan {old} is {new} in HEAD", "map": retired.relative_to(repo).as_posix()}
    ]


def _durability_after(tmp_path: Path, working: dict[str, str]) -> tuple:
    from pyforge.doctor.sources import marshal

    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_ledger(repo, "doctor", _DONE_EPIC)
    _commit_all(repo, "seed a done epic")
    _write_ledger(repo, "doctor", working)  # the working tree, uncommitted
    return marshal.gather(repo)
