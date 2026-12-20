"""The fleet-hygiene gather filter -- production evidence for Story 9.1's
five ``hygiene_definitions`` predicates (Story 9.2, CAP-8).

**Why this module exists.** Story 9.1 landed five pure classification
predicates (``is_dead_test_scaffolding``, ``is_hollow_sprint_status``,
``is_orphan_file``, ``is_readme_placeholder``, ``is_stale_dream_status``) with
zero production callers -- nothing gathered evidence for them across the
fleet, so CAP-8's own promise (reproduce warden's five finding classes,
zero false positives against the already-clean ``pyforge-warden``, surface
at least one true positive on a never-audited station) was unproven. This
module is that caller: it walks every initiative of the planning store, the
eight stations' and the guild's, as the store adapter lists them (doctor Story
83.8; never hand-listed), with each station's project folder beside its Tier-3
folder, gathers each class's evidence
via plain filesystem/YAML reads plus one ``git grep`` call for the orphan-file
class's inbound-reference check, and hands the evidence to
``hygiene_definitions``'s own predicates -- classification is EXCLUSIVELY
theirs, never reimplemented here.

**Why ``subject_station="fleet"``, not one station.** This sweep's real
subject is every station's own planning artifacts at once (doctor included,
self-judging alongside the rest), so naming any single station in
``sources/__init__.py``'s ``REGISTRY`` would misrepresent what it judges --
see that module's own row comment and the story spec's Design Notes for the
full rationale (``CHAIN_COMPLETENESS``'s ``subject_station="marshal"``
precedent, which also walks all 8 projects, does not apply: what THAT source
judges really is Marshal-owned, but no single station owns "every station's
own hygiene"). Every ``Finding.evidence["station"]`` still carries the real
specific station a given instance was found in.

**Degrades, never crashes** -- the house rule for every Doctor source.
Isolation runs at two granularities, matching the two failure shapes the
story spec's own I/O matrix names:

* PER-STATION (mirrors ``sources/board.py``'s own per-project isolation): one
  station's unreadable/undecodable file (a bad README, a malformed ledger, an
  unparseable Dream) degrades the WHOLE station to one WARN ``Finding``,
  never discarding the other 7 stations' already-computed findings. Findings
  already appended for THAT station before the failure are kept too, because
  each per-station check appends directly into the caller's shared list
  rather than building a local one and returning it at the end -- the same
  reason ``board.py``'s own per-project helper does the same.
* PER-CANDIDATE, orphan-file only: a ``git grep`` call that raises
  ``CliBridgeError`` (exit >=2, or git itself unavailable) degrades only THAT
  candidate to one WARN, leaving every other candidate in the same station,
  and every other station, unaffected -- the story spec's own I/O matrix
  names this as a narrower isolation than the per-station default.

**Wiring.** Story 9.2 shipped this with no dispatch; Story 38.3
(DW-OPS-2026-10-01-1) wired it into ``sources/__main__.py``'s ``DISPATCH``,
``scripts/detectors.py`` and the ``bmad-output-hygiene-check`` pixi task.
Findings stay advisory (CAP-43): WARN or OK, never an exit code. The
``doctor check``/``monitor`` verbs remain unwired.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from functools import partial
from pathlib import Path, PurePosixPath

from ..cli_bridge import CliBridgeError, run_git
from ..hygiene_definitions import (
    HygieneFindingKind,
    is_dead_test_scaffolding,
    is_hollow_plan_status,
    is_orphan_file,
    is_readme_placeholder,
    is_stale_dream_status,
)
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from . import store

__all__ = ("gather",)

#: The three marker shapes that flag a station's ``tests/`` tree as a
#: dead-test-scaffolding CANDIDATE (Boundaries + I/O matrix: "no marker dir ->
#: no candidate considered, not even a clean pass"). ``pytest.ini``/
#: ``playwright.config.ts`` are checked at the station root even without a
#: ``tests/`` directory existing alongside them -- a test-runner config with
#: no real test tree at all is itself the shape this class names.
_TEST_MARKER_FILES = ("pytest.ini", "playwright.config.ts")

#: What no hygiene class reads: the v6 records the conversion archived beside an initiative ticket (doctor Story
#: 83.8).
_ARCHIVE = "archive-v6"


def _evidence_path(project_dir: Path, target: Path, *suffix: str) -> str:
    return (project_dir.relative_to(target).joinpath(*suffix)).as_posix()


def _unevaluable_sweep(reason: str, stations: int = 0) -> Finding:
    return Finding(
        source=Source.BMAD_OUTPUT_HYGIENE,
        check="bmad-output-hygiene-unevaluable",
        status=DoctorStatus.WARN,
        message=f"fleet hygiene cannot be evaluated here — {reason}",
        evidence={"path": store.store_rel(), "stations": stations, UNEVALUABLE_EVIDENCE_KEY: True},
    )


def _homes(target: Path, initiative: str) -> list[Path]:
    """The folders one initiative's README and test classes are judged in: its initiative folder and, for a station,
    the project folder beside its Tier-3 folder when it is there (doctor Story 83.8)."""
    homes = [store.initiative_folder(target, initiative)]
    if initiative != "guild":
        project = store.tier3_folder(target, initiative).parent
        if project.is_dir():
            homes.append(project)
    return homes


def gather(target: Path) -> tuple[Finding, ...]:
    """Walk every initiative of the planning store (doctor Story 83.8) and judge
    each of Story 9.1's five hygiene classes -- the library form CAP-8's
    acceptance criteria exercise directly.

    Aggregation mirrors ``sources/ledger.py::gather``: zero findings across
    the whole sweep returns exactly one ``Finding(status=OK)``; any positives
    return one ``Finding`` per instance only, no baseline-OK noise for a
    clean initiative x class pair. A store that cannot be read, or that holds
    no initiative, is one cannot-evaluate WARN
    (``bmad-output-hygiene-unevaluable``, ``evidence["unevaluable"] is
    True``), never an OK over nothing (DOCTOR-CAP-93).
    """
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        return (_unevaluable_sweep(str(exc)),)
    if not names:
        return (_unevaluable_sweep(f"no initiative under {store.store_rel()}"),)
    findings: list[Finding] = []
    for name in names:
        try:
            _evaluate_station(target, name, findings)
        except Exception as exc:  # noqa: BLE001 -- one initiative's
            # unreadable/undecodable file must not discard the other
            # initiatives' already-computed findings (mirrors
            # board.py's own per-project isolation).
            findings.append(
                Finding(
                    source=Source.BMAD_OUTPUT_HYGIENE,
                    check="station-unevaluable",
                    status=DoctorStatus.WARN,
                    message=(f"{name}: could not be evaluated here — {exc.__class__.__name__}: {exc}"),
                    evidence={"station": name, "path": store.initiative_rel(name)},
                )
            )
    if not findings:
        return (
            Finding(
                source=Source.BMAD_OUTPUT_HYGIENE,
                check="bmad-output-hygiene",
                status=DoctorStatus.OK,
                message=(
                    "no dead test scaffolding, hollow plan status, orphan "
                    "file, README placeholder, or stale Dream status found "
                    "across the fleet's own planning artifacts"
                ),
                evidence={"stations": len(names)},
            ),
        )
    return tuple(findings)


def _evaluate_station(target: Path, initiative: str, findings: list[Finding]) -> None:
    """Append one initiative's hygiene findings to the CALLER's ``findings``
    list -- appended directly, not built locally and returned, so a raise
    part-way through does not discard the findings this initiative has already
    produced (mirrors ``board.py``'s own per-project helper)."""
    homes = _homes(target, initiative)
    checks: list[Callable[[], None]] = [
        *(partial(_check_dead_test_scaffolding, target, home, initiative, findings) for home in homes),
        partial(_check_hollow_plan_status, target, initiative, findings),
        *(partial(_check_readme_placeholder, target, home, initiative, findings) for home in homes),
        partial(_check_stale_dream_status, target, initiative, findings),
        partial(_check_orphan_files, target, homes, initiative, findings),
    ]
    for check_fn in checks:
        try:
            check_fn()
        except Exception as exc:  # noqa: BLE001 -- one hygiene class per initiative
            findings.append(
                Finding(
                    source=Source.BMAD_OUTPUT_HYGIENE,
                    check="hygiene-check-unevaluable",
                    status=DoctorStatus.WARN,
                    message=(f"{initiative}: one hygiene check could not run — {exc.__class__.__name__}: {exc}"),
                    evidence={"station": initiative, "path": store.initiative_rel(initiative)},
                )
            )


def _check_dead_test_scaffolding(target: Path, project_dir: Path, station: str, findings: list[Finding]) -> None:
    tests_dir = project_dir / "tests"
    # Computed once and reused for both the has-a-candidate check and the
    # marker-only evidence path below -- avoids re-scanning the filesystem a
    # second time and the `next()`-on-a-possibly-empty-iterator risk that
    # re-deriving it later would carry.
    matched_markers = [name for name in _TEST_MARKER_FILES if (project_dir / name).is_file()]
    if not tests_dir.is_dir() and not matched_markers:
        return
    if tests_dir.is_dir():
        relpaths = [str(path.relative_to(tests_dir)) for path in sorted(tests_dir.rglob("*")) if path.is_file()]
        evidence_path = _evidence_path(project_dir, target, "tests")
        reason = "tests/ scaffolding holds no real test_*.py file"
    else:
        relpaths = []
        evidence_path = _evidence_path(project_dir, target, matched_markers[0])
        reason = f"{matched_markers[0]} exists with no real tests/ tree behind it"
    if not is_dead_test_scaffolding(relpaths):
        return
    findings.append(
        Finding(
            source=Source.BMAD_OUTPUT_HYGIENE,
            check=HygieneFindingKind.DEAD_TEST_SCAFFOLDING.value,
            status=DoctorStatus.WARN,
            message=f"{station}: {reason}",
            evidence={
                "station": station,
                "file_count": len(relpaths),
                "path": evidence_path,
            },
        )
    )


def _check_hollow_plan_status(target: Path, initiative: str, findings: list[Finding]) -> None:
    """Doctor Story 83.8: the ticket tree's form of the hollow-status class. Each entry whose plan carries no
    readable ``status`` (``is_hollow_plan_status``) is one WARN naming the plan; an entry with no plan is not
    judged. The check code is the v6 class's, which other readers parse."""
    for entry in store.entries(target, initiative):
        if entry.plan is None or not is_hollow_plan_status(entry.plan_frontmatter):
            continue
        findings.append(
            Finding(
                source=Source.BMAD_OUTPUT_HYGIENE,
                check=HygieneFindingKind.HOLLOW_SPRINT_STATUS.value,
                status=DoctorStatus.WARN,
                message=f"{initiative}: the plan of entry {entry.ref} carries no readable status",
                evidence={
                    "station": initiative,
                    "path": entry.plan.relative_to(target).as_posix(),
                    "ticket": entry.ref,
                },
            )
        )


def _check_readme_placeholder(target: Path, project_dir: Path, station: str, findings: list[Finding]) -> None:
    readme = project_dir / "README.md"
    if not readme.is_file():
        return
    content = readme.read_text(encoding="utf-8")
    if not is_readme_placeholder(content):
        return
    findings.append(
        Finding(
            source=Source.BMAD_OUTPUT_HYGIENE,
            check=HygieneFindingKind.README_PLACEHOLDER.value,
            status=DoctorStatus.WARN,
            message=f"{station}: README.md still carries the unfilled template stub",
            evidence={"station": station, "path": _evidence_path(project_dir, target, "README.md")},
        )
    )


def _dream_frontmatter_status(dream_path: Path) -> str | None:
    """The ``status:`` value from a Dream's frontmatter (CAP-81 shared reader)."""
    from pyforge.doctor.sources.chain import _frontmatter_parse_text

    text = dream_path.read_text(encoding="utf-8")
    data, unparseable = _frontmatter_parse_text(text)
    if unparseable:
        return None
    status = data.get("status")
    return status if isinstance(status, str) else None


def _all_entries_done(target: Path, initiative: str) -> bool:
    """``True`` iff the initiative's ticket tree holds at least one entry and
    every entry reads ``done`` (doctor Story 83.8: the statuses the store
    adapter reads, a plan's before a story file's, in place of the retired v6
    ledger).

    No entry returns ``False``, not a vacuous ``True`` -- an initiative with no
    recorded stories yet has not demonstrated "all done," so it must never read
    as stale alongside a Dream still at ``status: specified``.
    """
    entries = store.entries(target, initiative, joins=False)
    return bool(entries) and all(entry.status == "done" for entry in entries)


def _check_stale_dream_status(target: Path, initiative: str, findings: list[Finding]) -> None:
    project = store.project_slug(initiative)
    dream_path = target / "docs" / "dreams" / f"{project}.md"
    if not dream_path.is_file():
        return
    dream_status = _dream_frontmatter_status(dream_path)
    if dream_status is None:
        return
    all_done = _all_entries_done(target, initiative)
    if not is_stale_dream_status(dream_status, all_done):
        return
    findings.append(
        Finding(
            source=Source.BMAD_OUTPUT_HYGIENE,
            check=HygieneFindingKind.STALE_DREAM_STATUS.value,
            status=DoctorStatus.WARN,
            message=(f"{initiative}: Dream status is still 'specified' while every tracked story is done"),
            evidence={
                "station": initiative,
                "path": f"docs/dreams/{project}.md",
            },
        )
    )


def _orphan_file_candidates(home: Path, *, recurse: bool) -> list[Path]:
    """Every candidate file of one home (doctor Story 83.8): every file under an
    initiative folder except its ``archive-v6/`` records, which no source reads,
    and a ``tests/`` tree, which the dead-test class judges (``recurse``), or the
    direct files of a station's project folder -- never
    its gitignored Tier-3 folder."""
    if not recurse:
        return [path for path in sorted(home.iterdir()) if path.is_file()]
    skipped = (home / _ARCHIVE, home / "tests")
    return [
        path
        for path in sorted(home.rglob("*"))
        if path.is_file() and not any(path.is_relative_to(folder) for folder in skipped)
    ]


def _grep_other_paths(
    target: Path,
    args: list[str],
) -> list[str]:
    """Run ``git grep`` and return match paths excluding the candidate itself."""
    scopes: tuple[tuple[str, ...], ...] = ((), ("--untracked", "--no-exclude-standard"))
    last_error: CliBridgeError | None = None
    for scope in scopes:
        try:
            output = run_git(
                target,
                ["grep", "-l", *args, *scope],
                ok_exit_codes=frozenset({0, 1}),
            )
        except CliBridgeError as exc:
            last_error = exc
            continue
        return [line for line in output.splitlines() if line.strip()]
    if last_error is not None:
        raise last_error
    return []


def _grep_lines(target: Path, args: list[str]) -> list[tuple[str, str]]:
    """Run ``git grep -a -z`` and return ``(path, line)`` pairs -- the same two
    scopes ``_grep_other_paths`` tries, in the same order (doctor Story 55.1)."""
    scopes: tuple[tuple[str, ...], ...] = ((), ("--untracked", "--no-exclude-standard"))
    last_error: CliBridgeError | None = None
    for scope in scopes:
        try:
            output = run_git(
                target,
                ["grep", "-a", "-z", *args, *scope],
                ok_exit_codes=frozenset({0, 1}),
            )
        except CliBridgeError as exc:
            last_error = exc
            continue
        pairs: list[tuple[str, str]] = []
        for raw in output.split("\n"):
            path, sep, line = raw.partition("\0")
            if sep:
                pairs.append((path, line))
        return pairs
    if last_error is not None:
        raise last_error
    return []


def _inbound_reference_index(target: Path, repo_relpaths: list[str]) -> dict[str, bool]:
    """For every candidate, ``True`` iff some OTHER file in the repo references it
    by path or whole-token basename (tracked and untracked, non-ignored).

    One ``git grep`` per scope for the whole batch (doctor Story 55.1): the
    fixed-string patterns are every candidate path and every candidate basename,
    the matching lines come back with their file, and the per-candidate verdict
    is decided here on the line text with the same two tests the per-candidate
    greps made -- the path as a substring, the basename at a word boundary --
    so the findings are the ones ``_has_inbound_references`` gave, two
    processes instead of two per candidate.
    """
    rels = list(dict.fromkeys(repo_relpaths))
    if not rels:
        return {}
    names = sorted({PurePosixPath(rel).name for rel in rels})
    # Every pattern on the command line (`-e` repeated): Doctor writes no file, not
    # even a patterns file for `-f` (tests/meta/test_read_only_guard.py).
    patterns: list[str] = []
    for pattern in [*rels, *names]:
        patterns.extend(["-e", pattern])
    lines = _grep_lines(target, ["--fixed-strings", *patterns])
    index: dict[str, bool] = {}
    for rel in rels:
        boundary = re.compile(rf"\b{re.escape(PurePosixPath(rel).name)}\b")
        index[rel] = any(path != rel and (rel in line or boundary.search(line)) for path, line in lines)
    return index


def _has_inbound_references(target: Path, repo_relpath: str) -> bool:
    """``True`` iff some OTHER file in the repo references this candidate by
    path or whole-token basename (tracked and untracked, non-ignored) -- the
    one-candidate reading of ``_inbound_reference_index``."""
    return _inbound_reference_index(target, [repo_relpath])[repo_relpath]


def _check_orphan_files(target: Path, homes: list[Path], station: str, findings: list[Finding]) -> None:
    # Cheap pre-filter (Never clause): a conventional name/directory is never
    # orphaned regardless of references, so `has_inbound_references=False`'s
    # `if has_inbound_references: return False` branch never fires here -- this
    # correctly asks "is this candidate non-conventional at all," without
    # re-deriving hygiene_definitions' own private constant sets, and without a
    # `git grep` call for the common case (a file under `specs/`, `prds/`, etc.).
    pending: list[tuple[str, str]] = []
    for position, home in enumerate(homes):
        for candidate in _orphan_file_candidates(home, recurse=position == 0):
            relpath = candidate.relative_to(home).as_posix()
            if not is_orphan_file(relpath, has_inbound_references=False):
                continue
            pending.append((relpath, candidate.relative_to(target).as_posix()))
    if not pending:
        return
    # One batched inbound-reference index for every surviving candidate (doctor
    # Story 55.1): two `git grep` processes per scope, not two per candidate.
    try:
        index = _inbound_reference_index(target, [repo_relpath for _relpath, repo_relpath in pending])
    except CliBridgeError as exc:
        for relpath, _repo_relpath in pending:
            findings.append(
                Finding(
                    source=Source.BMAD_OUTPUT_HYGIENE,
                    check="orphan-file-unevaluable",
                    status=DoctorStatus.WARN,
                    message=(f"{station}: {relpath} — inbound-reference check could not be evaluated here — {exc}"),
                    evidence={"station": station, "path": _repo_relpath},
                )
            )
        return
    for relpath, repo_relpath in pending:
        if not is_orphan_file(relpath, has_inbound_references=index[repo_relpath]):
            continue
        findings.append(
            Finding(
                source=Source.BMAD_OUTPUT_HYGIENE,
                check=HygieneFindingKind.ORPHAN_FILE.value,
                status=DoctorStatus.WARN,
                message=(f"{station}: {relpath} is unreferenced and its name/location is non-conventional"),
                evidence={"station": station, "path": repo_relpath},
            )
        )
