"""Unit tests for ``ledger.gather_direction`` (marshal Story 15.2 /
FR-137 / FR-138) — ledger-vs-git drift WITH DIRECTION, never the feed.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus, Source
from pyforge.doctor.sources import ledger

# Doctor Story 58.1 (spec-pyforge-doctor:CAP-97): every test here builds its own git repository and none reads
# this repository, so the module runs in the package half.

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
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _write_ledger(repo: Path, project: str, statuses: dict[str, str]) -> Path:
    ledger_path = repo / "_bmad-output" / "projects" / project / "planning-artifacts" / "sprint-status-ledger.yaml"
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    lines = ["development_status:"]
    lines.extend(f"  {key}: {value}" for key, value in statuses.items())
    ledger_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return ledger_path


def _commit(repo: Path, message: str, *, allow_empty: bool = False, date: str | None = None) -> None:
    """``date`` (ISO 8601) sets both the author and committer time -- Story
    27.6's rekey translation is dated against each map's arrival."""
    _git(repo, "add", "-A")
    args = ["commit", "-q", "-m", message]
    if allow_empty:
        args.insert(1, "--allow-empty")
    if date is None:
        _git(repo, *args)
        return
    subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
        env={**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date},
    )


def _write_rekey(repo: Path, project: str, text: str, name: str = "rekey-2026-09-17.md") -> Path:
    """A fold PR's re-key map -- same shape ``sources/ledger.py``'s
    ``gather()`` already reads (doctor Story 25.3)."""
    p = repo / "_bmad-output" / "projects" / project / "planning-artifacts" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def _write_policy(repo: Path, project: str, merge_subject_template: str) -> None:
    """A minimal ``marshal-policy.toml`` declaring only the one key this
    module reads -- Story 27.1's per-station template read."""
    policy_path = repo / "_bmad-output" / "projects" / project / "planning-artifacts" / "marshal-policy.toml"
    policy_path.parent.mkdir(parents=True, exist_ok=True)
    policy_path.write_text(f'merge_subject_template = "{merge_subject_template}"\n', encoding="utf-8")


def test_a_template_without_exactly_one_key_falls_back(tmp_path: Path) -> None:
    _write_policy(tmp_path, "pyforge-marshal", "Merge {slug}/{key}/{key} into main")
    assert ledger._project_merge_subject_template(tmp_path, "pyforge-marshal") == ledger._MERGE_SUBJECT_TEMPLATE


def test_landed_but_unpromoted_is_fail(tmp_path: Path) -> None:
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {"15-2-landing-promotes": "in-progress"},
    )
    _commit(repo, "seed ledger")
    _commit(
        repo,
        "Merge pull request #1 from rxm7706/marshal/15-2-landing-promotes",
        allow_empty=True,
    )

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].source == Source.LEDGER_DIRECTION
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert fails[0].evidence["story_id"] == "15-2"


def test_done_but_unmerged_is_warn(tmp_path: Path) -> None:
    """A done flip that exists only on this branch is the real defect.

    Not "no merge subject names it" — the flip must be absent from the
    ledger as committed at ``base_ref`` too. See
    ``test_batched_pr_promotion_is_not_unmerged`` for why.
    """
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {"15-2-landing-promotes": "in-progress"},
    )
    _commit(repo, "seed ledger on main")
    _git(repo, "checkout", "-q", "-b", "work")
    _write_ledger(
        repo,
        "pyforge-marshal",
        {"15-2-landing-promotes": "done"},
    )
    _commit(repo, "flip to done on the branch only")

    findings = ledger.gather_direction(repo)

    warns = [f for f in findings if f.status == DoctorStatus.WARN]
    assert len(warns) == 1
    assert warns[0].evidence["direction"] == ledger.DIRECTION_DONE_UNMERGED
    assert warns[0].evidence["base_evidence"] == "ledger-at-base"


def test_batched_pr_promotion_is_not_unmerged(tmp_path: Path) -> None:
    """Regression: a key promoted by a PR whose subject names no story.

    The fleet lands most work in batched ``chore/``/``docs/``/``dispatch/``
    PRs. Judged on merge subjects alone this shape produced 383 false
    ``done-but-unmerged`` findings across the eight tracked ledgers — 53% of
    all done stories — while ``main``'s own ledger said ``done`` for every
    one of them.
    """
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"32-1-consistency": "done"})
    _commit(repo, "seed")
    _commit(
        repo,
        "Merge pull request #1082 from rxm7706/chore/fleet-consistency-2026-09-07",
        allow_empty=True,
    )
    _git(repo, "checkout", "-q", "-b", "work")

    findings = ledger.gather_direction(repo)

    assert [f for f in findings if f.status == DoctorStatus.WARN] == []
    assert findings[0].status == DoctorStatus.OK


def test_ledger_new_on_branch_falls_back_to_subjects(tmp_path: Path) -> None:
    """No base evidence either way must not silence the check.

    A ledger that does not exist at ``base_ref`` yields ``None``, not an
    empty set — otherwise a brand-new file would read as "nothing was done
    at base", which is indistinguishable from real absence.
    """
    repo = tmp_path / "r"
    _init_repo(repo)
    (repo / "README.md").write_text("seed\n", encoding="utf-8")
    _commit(repo, "seed without any ledger")
    _git(repo, "checkout", "-q", "-b", "work")
    _write_ledger(repo, "pyforge-marshal", {"1-1-first": "done"})
    _commit(repo, "add the ledger on this branch")

    findings = ledger.gather_direction(repo)

    warns = [f for f in findings if f.status == DoctorStatus.WARN]
    assert len(warns) == 1
    assert warns[0].evidence["base_evidence"] == "absent-at-base"


def test_agreement_is_ok(tmp_path: Path) -> None:
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {"15-2-landing-promotes": "done"},
    )
    _commit(repo, "seed")
    _commit(
        repo,
        "Merge pull request #2 from rxm7706/marshal/15-2-landing-promotes",
        allow_empty=True,
    )

    findings = ledger.gather_direction(repo)

    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK
    assert findings[0].source == Source.LEDGER_DIRECTION


def test_never_reads_tier3_feed(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """FR-138: the oracle is merge history + tracked twin, never the feed."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"1-1-demo": "done"})
    feed = repo / "_bmad-output" / "projects" / "pyforge-marshal" / "implementation-artifacts" / "sprint-status.yaml"
    feed.parent.mkdir(parents=True, exist_ok=True)
    feed.write_text("development_status:\n  1-1-demo: done\n", encoding="utf-8")
    _commit(repo, "seed")
    _commit(
        repo,
        "Merge pull request #3 from rxm7706/marshal/1-1-demo",
        allow_empty=True,
    )

    reads: list[Path] = []
    real_read_text = Path.read_text

    def _tracking_read(self: Path, *args, **kwargs):
        reads.append(self)
        return real_read_text(self, *args, **kwargs)

    monkeypatch.setattr(Path, "read_text", _tracking_read)
    ledger.gather_direction(repo)

    assert not any(p.name == "sprint-status.yaml" for p in reads)


def test_bmadloop_merge_subject_scoped_to_project(tmp_path: Path) -> None:
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-marshal",
        {"2-1-scaffold": "backlog"},
    )
    _commit(repo, "seed")
    # Wrong-project loop target must NOT accuse marshal.
    _commit(
        repo,
        "Merge bmad-loop/run-1/2-1-scaffold into loop/pyforge-warden (bmad-loop)",
        allow_empty=True,
    )

    findings = ledger.gather_direction(repo)
    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


# --- Story 27.1: a templated merge subject names its station's OWN template


def test_sibling_default_template_merge_is_not_attributed_when_station_has_its_own(
    tmp_path: Path,
) -> None:
    """The live incident this fixes: atlas has no custom template of its own
    historically (bare legacy default, ambiguous), but ONCE it declares its
    own scoped ``merge_subject_template``, a sibling's plain ``Merge <key>
    into main`` (rendered from THAT sibling's own bare default) must not be
    read as atlas's landing."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_policy(repo, "pyforge-atlas", "Merge pyforge-atlas/{key} into main")
    _write_ledger(repo, "pyforge-atlas", {"13-5-trending-ingest": "backlog"})
    _commit(repo, "seed")
    # A sibling station's own (unscoped) legacy-default merge -- coincidentally
    # the same numeric key, belongs to another station entirely.
    _commit(repo, "Merge 13-5 into main", allow_empty=True)

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


def test_own_scoped_template_merge_counts_as_landed(tmp_path: Path) -> None:
    """The other half: atlas's OWN scoped template still counts, so a truly
    landed-but-unpromoted row is still caught."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_policy(repo, "pyforge-atlas", "Merge pyforge-atlas/{key} into main")
    _write_ledger(repo, "pyforge-atlas", {"13-5-trending-ingest": "backlog"})
    _commit(repo, "seed")
    _commit(repo, "Merge pyforge-atlas/13-5 into main", allow_empty=True)

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert fails[0].evidence["story_id"] == "13-5"
    assert fails[0].evidence["project"] == "pyforge-atlas"


def test_no_policy_file_legacy_bare_subject_does_not_match_scoped_default(
    tmp_path: Path,
) -> None:
    """A project with no ``marshal-policy.toml`` (or none declaring the key)
    resolves to the repo default, which is ``{slug}``-scoped fleet-wide
    (Story 50.4) — so a pre-scoping-era bare subject with no station token
    at all (``Merge 7-2 into main``) still does not match it, and still
    raises no attribution.

    Before Story 50.4 this function skipped the templated check entirely
    whenever a project had no override, specifically to dodge the live
    2026-09-18 incident where wiring the (then station-blind) bare default
    in unconditionally turned 3 real findings into 306 fleet-wide. Story
    50.4 removed that guard because the default template itself is no
    longer station-blind: it is attempted unconditionally now, but a
    genuinely unscoped legacy subject like this one still can't satisfy a
    ``{slug}``-carrying template, so the false-positive risk the old guard
    existed for is gone at the source. See
    ``test_no_policy_file_scoped_default_template_merge_counts_as_landed``
    for the positive case this enables."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-mason", {"7-2-something": "backlog"})
    _commit(repo, "seed")
    _commit(repo, "Merge 7-2 into main", allow_empty=True)

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


def test_no_policy_file_scoped_default_template_merge_counts_as_landed(
    tmp_path: Path,
) -> None:
    """Story 50.4: a project with no override still gets credit for a
    landing rendered from the (now ``{slug}``-scoped) repo default -- the
    residual ``test_no_policy_file_legacy_bare_subject_does_not_match_scoped_default``
    itself named as still open before this story closed it."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-mason", {"7-2-something": "backlog"})
    _commit(repo, "seed")
    _commit(repo, "Merge pyforge-mason/7-2 into main", allow_empty=True)

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert fails[0].evidence["story_id"] == "7-2"
    assert fails[0].evidence["project"] == "pyforge-mason"


# --- Story 27.5 (CAP-80 amended): a bare-form merge is attributed by the
# paths its diff touches, never by ledger membership alone -----------------


def test_bare_form_merge_touching_own_station_paths_surfaces_landed_but_unpromoted(
    tmp_path: Path,
) -> None:
    """The real regression this story fixes (marshal's own `34-3`,
    `dcda31b8cb Merge 34-3 into main`, 2026-09-12): no scoped template
    override, but the merge's first-parent diff touches ONLY marshal's own
    paths, and marshal's own tracked ledger already knows the key -- so it
    correctly attributes and surfaces the genuine landed-but-unpromoted
    drift (proving attribution actually happened, not merely "nothing
    contradicted")."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "backlog"})
    _commit(repo, "seed ledger")
    marshal_dir = repo / "src" / "shared" / "packages" / "pyforge-marshal" / "core"
    marshal_dir.mkdir(parents=True)
    (marshal_dir / "dispatch_fleet.py").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert fails[0].evidence["story_id"] == "34-3"
    assert fails[0].evidence["project"] == "pyforge-marshal"


def test_bare_form_merge_is_attributed_when_ledger_already_says_done(
    tmp_path: Path,
) -> None:
    """The exact real-case shape: marshal's own tracked ledger already
    marks `34-3` `done`, so once the diff-path gate corroborates the merge
    as marshal's own, the story reads as landed -- no finding at all."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "done"})
    _commit(repo, "seed ledger")
    marshal_dir = repo / "src" / "shared" / "packages" / "pyforge-marshal" / "core"
    marshal_dir.mkdir(parents=True)
    (marshal_dir / "dispatch_fleet.py").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK


def test_bare_form_merge_touching_only_a_sibling_station_does_not_attribute(
    tmp_path: Path,
) -> None:
    """27.3's own reopened gap: marshal's ledger ALSO knows the key (the
    common case under one shared numbering grammar), but the merge's diff
    never touches marshal's own paths -- ledger membership alone must not
    be enough to attribute."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "backlog"})
    _commit(repo, "seed ledger")
    steward_dir = repo / "_bmad-output" / "projects" / "pyforge-steward" / "planning-artifacts"
    steward_dir.mkdir(parents=True)
    (steward_dir / "note.md").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


def test_bare_form_merge_touching_no_station_path_does_not_attribute(
    tmp_path: Path,
) -> None:
    """A merge touching no ``_bmad-output/projects/*`` or ``src/shared/
    packages/*`` path at all (docs, root config) attributes to nothing --
    not even a fleet-wide mop commit gets laundered into landing evidence."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "backlog"})
    _commit(repo, "seed ledger")
    (repo / "docs").mkdir(parents=True)
    (repo / "docs" / "note.md").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


def test_bare_form_merge_diff_query_failure_warns_naming_the_sha(
    tmp_path: Path,
) -> None:
    """A ``git diff`` call that cannot run (here: the merge sha is the
    repository's ROOT commit, so ``<sha>^1`` does not resolve) degrades to
    a WARN naming the sha rather than crashing or silently attributing."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "backlog"})
    # The ledger write above lands in this SAME commit (git add -A), so this
    # is genuinely the repository's root commit -- no parent to diff against.
    _commit(repo, "Merge 34-3 into main")
    root_sha = _git(repo, "rev-parse", "HEAD").strip()

    findings = ledger.gather_direction(repo)

    warns = [f for f in findings if f.check == "bare-merge-diff-unreadable"]
    assert len(warns) == 1
    assert warns[0].status == DoctorStatus.WARN
    assert warns[0].evidence == {"project": "pyforge-marshal", "sha": root_sha}


def test_bare_form_merge_still_attributes_once_the_station_has_its_own_override(
    tmp_path: Path,
) -> None:
    """The literal real-world scenario this story exists to fix: marshal has
    carried its own scoped ``merge_subject_template`` since PR #1467, but
    ``34-3`` (``dcda31b8cb``) landed under the bare default BEFORE that
    override existed. A real (non-empty) historical bare-form commit whose
    diff touches only marshal's own paths, naming a key marshal's own
    ledger already knows, must still attribute even though this project HAS
    an override -- the existing override fixtures elsewhere in this file
    all use EMPTY commits, and the existing bare-fallback-positive fixtures
    all use a project with NO override, so neither alone proves this
    combination works."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_policy(repo, "pyforge-marshal", "Merge pyforge-marshal/{key} into main")
    _write_ledger(repo, "pyforge-marshal", {"34-3-factory-drain": "done"})
    _commit(repo, "seed ledger + policy")
    marshal_dir = repo / "src" / "shared" / "packages" / "pyforge-marshal" / "core"
    marshal_dir.mkdir(parents=True)
    (marshal_dir / "dispatch_fleet.py").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK


def test_bare_form_merge_touching_own_paths_but_key_absent_from_ledger_does_not_attribute(
    tmp_path: Path,
) -> None:
    """The mirror of the already-covered "ledger knows it, path doesn't
    match" case: the diff touches ONLY marshal's own paths, but the
    extracted key is absent from marshal's own tracked ledger entirely --
    the ledger gate is checked BEFORE the diff is even queried
    (``bare_merge.attribute_bare_merge``), so this must not attribute
    either."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-marshal", {"9-9-unrelated": "done"})  # no 34-3 row
    _commit(repo, "seed ledger")
    marshal_dir = repo / "src" / "shared" / "packages" / "pyforge-marshal" / "core"
    marshal_dir.mkdir(parents=True)
    (marshal_dir / "dispatch_fleet.py").write_text("x\n", encoding="utf-8")
    _commit(repo, "Merge 34-3 into main")

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert fails == []


# --- Story 27.2: gather_direction reads the station's rekey map -----------

# The live dates (Story 27.6): atlas's 13-5 bmad-loop merge (7156c2b66f) and the
# fold that added rekey-2026-09-17.md to main's first-parent line (93bcba96dc).
_BEFORE_MAP = "2026-08-10T07:40:00+00:00"
_MAP_LANDED = "2026-09-17T11:32:53+00:00"


def test_rekey_map_translates_old_key_before_comparison(tmp_path: Path) -> None:
    """The live incident: atlas's own ``rekey-2026-09-17.md`` renumbered
    ``13-5`` to ``12-5``, and its own bmad-loop merge still names the OLD
    key -- reading that merge as ``landed-but-unpromoted`` forever was the
    bug this story fixes."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-atlas",
        {"12-5-downstream-handoff-to-mason-fr-68": "done"},
    )
    _write_rekey(
        repo,
        "pyforge-atlas",
        "13-5-downstream-handoff-to-mason -> 12-5-downstream-handoff-to-mason-fr-68\n",
    )
    _commit(repo, "seed ledger with rekey map", date=_MAP_LANDED)
    _commit(
        repo,
        "Merge bmad-loop/run-1/13-5-downstream-handoff-to-mason into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date=_BEFORE_MAP,
    )

    findings = ledger.gather_direction(repo)

    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK


def test_chained_rekey_maps_resolve_to_current_key(tmp_path: Path) -> None:
    """A station can ship a SECOND fold that renumbers an already-renumbered
    sid (``13-5 -> 12-5`` in one map, ``12-5 -> 11-5`` in a later one). A
    merge naming the OLDEST spelling must resolve all the way to the
    CURRENT one, not stop at the intermediate hop -- otherwise this exact
    bug class recurs one fold later."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-atlas",
        {"11-5-downstream-handoff-to-mason-final": "done"},
    )
    _write_rekey(
        repo,
        "pyforge-atlas",
        "13-5-downstream-handoff-to-mason -> 12-5-downstream-handoff-to-mason-fr-68\n",
        name="rekey-2026-09-17.md",
    )
    _write_rekey(
        repo,
        "pyforge-atlas",
        "12-5-downstream-handoff-to-mason-fr-68 -> 11-5-downstream-handoff-to-mason-final\n",
        name="rekey-2026-09-20.md",
    )
    _commit(repo, "seed ledger with two chained rekey maps", date=_MAP_LANDED)
    _commit(
        repo,
        "Merge bmad-loop/run-1/13-5-downstream-handoff-to-mason into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date=_BEFORE_MAP,
    )

    findings = ledger.gather_direction(repo)

    assert len(findings) == 1
    assert findings[0].status == DoctorStatus.OK


def test_without_rekey_map_old_key_reads_as_unpromoted(tmp_path: Path) -> None:
    """Mutation-test companion to the above: same fixture, minus the map --
    the ``landed-but-unpromoted`` row returns."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-atlas",
        {"12-5-downstream-handoff-to-mason-fr-68": "done"},
    )
    _commit(repo, "seed ledger without rekey map")
    _commit(
        repo,
        "Merge bmad-loop/run-1/13-5-downstream-handoff-to-mason into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
    )

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED
    assert fails[0].evidence["story_id"] == "13-5"
    assert fails[0].evidence["project"] == "pyforge-atlas"


def test_malformed_rekey_map_is_warn_naming_the_file(tmp_path: Path) -> None:
    """An unparseable rekey map degrades to a WARN naming the file -- never
    a silent pass, never a crash."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-atlas", {"1-1-something": "backlog"})
    _write_rekey(repo, "pyforge-atlas", "not a valid rekey line at all\n")
    _commit(repo, "seed with a broken rekey map")

    findings = ledger.gather_direction(repo)

    warns = [f for f in findings if f.check == "rekey-map-unreadable"]
    assert len(warns) == 1
    assert warns[0].status == DoctorStatus.WARN
    assert "rekey-2026-09-17.md" in warns[0].message


def test_unreadable_rekey_map_never_crashes(tmp_path: Path) -> None:
    """A rekey map whose blob cannot be decoded degrades to the same WARN,
    rather than raising out of ``gather_direction``."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-atlas", {"1-1-something": "backlog"})
    rekey_path = _write_rekey(repo, "pyforge-atlas", "placeholder\n")
    rekey_path.write_bytes(b"1-1-x -> 1-1-\xe9\n")
    _commit(repo, "seed with an undecodable rekey map")

    findings = ledger.gather_direction(repo)

    warns = [f for f in findings if f.check == "rekey-map-unreadable"]
    assert len(warns) == 1
    assert warns[0].status == DoctorStatus.WARN
    assert "rekey-2026-09-17.md" in warns[0].message


# --- Story 27.6: a rekey map translates only the merges that came before it -


def _seed_atlas_25_2(repo: Path) -> None:
    """Atlas's live shape: the fold renamed the old 25-2 to 24-2 (now blocked),
    and a later, new Story 25.2 is done."""
    _init_repo(repo)
    _write_ledger(
        repo,
        "pyforge-atlas",
        {
            "24-2-materialize-cap-8-s-canonical-parquets-one-recorded-run": "blocked",
            "25-2-a-poll-cursor-sensor-refreshes-the-history": "done",
        },
    )
    _write_rekey(
        repo,
        "pyforge-atlas",
        "25-2-materialize-cap-8-s-canonical-parquets-one-recorded-run -> "
        "24-2-materialize-cap-8-s-canonical-parquets-one-recorded-run\n",
    )
    _commit(repo, "fold: atlas rekey", date=_MAP_LANDED)


def test_a_merge_after_the_map_keeps_the_new_story_it_names(tmp_path: Path) -> None:
    """The live failure: `3f2744da9e Merge pyforge-atlas/25-2 into main`
    (2026-10-05) names atlas's NEW 25.2; renaming it to the old fold's 24-2
    read a blocked story as landed-but-unpromoted."""
    repo = tmp_path / "r"
    _seed_atlas_25_2(repo)
    _commit(repo, "Merge pyforge-atlas/25-2 into main", allow_empty=True, date="2026-10-05T19:25:00+00:00")

    findings = ledger.gather_direction(repo)

    assert [f for f in findings if f.status == DoctorStatus.FAIL] == []


def test_a_merge_before_the_map_is_still_renamed_by_it(tmp_path: Path) -> None:
    """Mutation companion: the same subject, committed before the fold, names
    the OLD 25-2 -- it still resolves to 24-2, which is not done."""
    repo = tmp_path / "r"
    _seed_atlas_25_2(repo)
    _commit(repo, "Merge pyforge-atlas/25-2 into main", allow_empty=True, date=_BEFORE_MAP)

    findings = ledger.gather_direction(repo)

    fails = [f for f in findings if f.status == DoctorStatus.FAIL]
    assert len(fails) == 1
    assert fails[0].evidence["story_id"] == "24-2"
    assert fails[0].evidence["direction"] == ledger.DIRECTION_LANDED_UNPROMOTED


def test_a_shift_map_renames_a_pre_map_merge_one_hop(tmp_path: Path) -> None:
    """A one-epic shift map holds both `13-1 -> 12-1` and `12-1 -> 11-1`; an
    old merge naming 13-1 is today's 12-1, not 11-1."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-atlas", {"12-1-trending-ingest": "done", "11-1-kedro-audit": "backlog"})
    _write_rekey(
        repo,
        "pyforge-atlas",
        "13-1-trending-ingest -> 12-1-trending-ingest\n12-1-kedro-audit -> 11-1-kedro-audit\n",
    )
    _commit(repo, "fold: atlas rekey", date=_MAP_LANDED)
    _commit(
        repo,
        "Merge bmad-loop/run-1/13-1-trending-ingest into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date=_BEFORE_MAP,
    )

    findings = ledger.gather_direction(repo)

    assert [f for f in findings if f.status == DoctorStatus.FAIL] == []


def test_a_merge_named_on_both_sides_of_the_map_yields_both_readings(tmp_path: Path) -> None:
    """An id named once before the fold (the old 25-2) and once after it (the
    new 25-2) is two stories: the old one reads 24-2, the new one stays."""
    repo = tmp_path / "r"
    _seed_atlas_25_2(repo)
    _commit(repo, "Merge pyforge-atlas/25-2 into main", allow_empty=True, date=_BEFORE_MAP)
    _commit(repo, "Merge pyforge-atlas/25-2 into main", allow_empty=True, date="2026-10-05T19:25:00+00:00")

    fails = [f for f in ledger.gather_direction(repo) if f.status == DoctorStatus.FAIL]

    assert len(fails) == 1
    assert fails[0].evidence["story_id"] == "24-2"


def test_a_renamed_map_keeps_the_date_it_first_arrived(tmp_path: Path) -> None:
    """Moving a map later must not re-date it: a merge made between its
    arrival and the rename names the new 25-2, not the fold's old one."""
    repo = tmp_path / "r"
    _seed_atlas_25_2(repo)
    _commit(repo, "Merge pyforge-atlas/25-2 into main", allow_empty=True, date="2026-09-18T10:00:00+00:00")
    # a join: a bare literal naming a tracked directory would read as a live read (steward's scan_strings)
    planning = "/".join(("_bmad-output", "projects", "pyforge-atlas", "planning-artifacts"))
    _git(repo, "mv", f"{planning}/rekey-2026-09-17.md", f"{planning}/rekey-2026-09-17-fold.md")
    _commit(repo, "rename the fold map", date="2026-09-20T10:00:00+00:00")

    findings = ledger.gather_direction(repo)

    assert [f for f in findings if f.status == DoctorStatus.FAIL] == []


def test_two_maps_rename_only_the_merges_older_than_each(tmp_path: Path) -> None:
    """Maps apply in arrival order: a merge older than both takes both, a
    merge between them takes only the second, and a merge after both keeps
    its own number."""
    repo = tmp_path / "r"
    _init_repo(repo)
    _write_ledger(repo, "pyforge-atlas", {"11-5-handoff-final": "done"})
    _commit(repo, "seed ledger", date=_BEFORE_MAP)
    _commit(
        repo,
        "Merge bmad-loop/run-1/13-5-handoff into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date="2026-08-11T10:00:00+00:00",
    )
    _write_rekey(repo, "pyforge-atlas", "13-5-handoff -> 12-5-handoff\n", name="rekey-2026-09-17.md")
    _commit(repo, "first fold", date=_MAP_LANDED)
    _commit(
        repo,
        "Merge bmad-loop/run-2/12-5-handoff into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date="2026-09-18T10:00:00+00:00",
    )
    _write_rekey(repo, "pyforge-atlas", "12-5-handoff -> 11-5-handoff-final\n", name="rekey-2026-09-20.md")
    _commit(repo, "second fold", date="2026-09-20T10:00:00+00:00")

    between = ledger.gather_direction(repo)
    assert [f for f in between if f.status == DoctorStatus.FAIL] == []

    _commit(
        repo,
        "Merge bmad-loop/run-3/12-5-handoff into loop/pyforge-atlas (bmad-loop)",
        allow_empty=True,
        date="2026-09-21T10:00:00+00:00",
    )
    after = [f for f in ledger.gather_direction(repo) if f.status == DoctorStatus.FAIL]
    assert len(after) == 1
    assert after[0].evidence["story_id"] == "12-5"


def test_an_unknown_time_keeps_the_map() -> None:
    """When git cannot date the map or the merge, the map still applies --
    Story 27.2's translation, never a new false row."""
    undated = ledger._DatedSidMap("rekey.md", None, {"13-5": "12-5"})
    dated = ledger._DatedSidMap("rekey.md", 1_000, {"13-5": "12-5"})

    assert ledger._translate_sid("13-5", 2_000, [undated]) == "12-5"
    assert ledger._translate_sid("13-5", None, [dated]) == "12-5"
    assert ledger._translate_sid("13-5", 2_000, [dated]) == "13-5"
