#!/usr/bin/env python3
"""The flag gate (doctor Story 34.2, FTFLAG-CAP-2).

From the rule date every story of ``type: feature``, and every Story of ``type: story`` minted under BMAD v7 from
2026-12-24 (doctor Story 89.2), carries a ``flag:`` block or a
``flag-exempt:`` value from the closed list in ``docs/governance/guild-roster.json``
(``scripts/flag_rule.py`` is the pure reader of that rule, Story 34.1). This check judges the
stories and keeps the one flag tree (``src/platform/config/flags.json``, canopy:AD-11) honest.

**The subjects** (doctor Story 83.6, after the move to BMAD v7). Each entry of the planning store's ticket tree is
read from its build plan, or from its story file while it has no plan (operator ruling (ag): an unstarted ticket
declares its surface, its difficulty and its flag block there); an entry with neither is not yet a story to judge.
The store is listed through Doctor's store adapter (``pyforge.doctor.sources.store``, DOCTOR-CAP-104:
every script Doctor's chain holds reaches the store through it), which reads the tree and judges nothing; a store
the adapter cannot read, or whose adapter cannot be loaded, is exit 2 (unknown), never a pass over nothing. A
subject's station is its initiative's; its order is its epic and entry ids. Below, "spec" means a subject, and a
story at ``built`` (finished by its build, not yet landed: ruling (aw)) is judged as a ``done`` one is.

**A result file is no plan** (doctor Story 89.2). A build of BMAD v7.3.0 writes ``story-<slug>-result.md``, which has
neither a type nor a key, so the story is judged from its Story file, and its status and its ``## Verification & AC
Proof`` (the section that names a two-state test) are read from the result file.

**A Story minted under BMAD v7** (doctor Story 89.2) is in the rule's scope when it is an entry of ``type: story`` that
the baseline's ``v7_stories`` does not list (``flag_rule.in_v7_scope``); a spike and a bug are not. It is judged from
its Story file whatever stands beside it, or from its build plan while it has no Story file. One with neither is a
finding and not passed over, since nothing can carry its key.

**A Story file whose ``type`` BMAD v7 does not write** (``Story``, ``task``, or none; doctor Story 89.2) is a finding
too, whatever key it holds: ``tickets.py`` reads the file as no ticket's, so its entry seems to have no Story file.

Tree mode (no arguments) walks every subject and the tree:

    FAIL  flag-missing          a post-rule ``type: feature`` spec, or a v7 Story in scope, that carries neither
    FAIL  flag-story-file-missing
                                a v7 Story in scope with no Story file, and no build plan, to carry its key
    FAIL  flag-story-type-unknown
                                a Story file (it names no ``ticket``) whose ``type`` is not ``story``, ``spike`` or ``bug``
    FAIL  flag-exempt-unknown   a ``flag-exempt:`` value that is not on the roster's list
    FAIL  flag-key-not-in-tree  a ``done`` spec whose ``flag.key`` the tree does not hold, unless the key's
                                owning station retired it (``retires-flag:``, Story 34.7)
    FAIL  flag-retirement-not-owner
                                a ``retires-flag:`` key declared by a story spec (any status) of a station
                                other than the key's known owner; it never counts as a retirement (Story 34.7)
    FAIL  flag-retired-still-read
                                a declared-retired key, gone from the tree, that a tracked reader file still
                                names -- named per file, whoever declared the retirement (Story 34.7)
    FAIL  flag-key-orphan       a tree key that no tracked file under ``src/`` or ``scripts/`` reads
    FAIL  flag-verification-names-no-test
                                a ``done`` post-rule flagged spec whose ``## Verification`` names no test file
    FAIL  flag-test-file-missing
                                the same, when a test file it names does not exist
    FAIL  flag-test-not-two-state
                                the same, when no test file it names runs the spec's key in both states
    FAIL  flag-metadata-missing a tree flag whose ``metadata.owner`` or ``metadata.story`` is missing or empty
    FAIL  flag-owner-mismatch   a ``pyforge.<station>.<name>`` tree flag whose ``metadata.owner`` names another
                                station (Story 34.7: the prefix and the clock's addressee must agree)
    FAIL  flag-clock-overdue    a tree flag whose ``on_everywhere`` date is more than 90 days before the run date
    FAIL  flag-default-env-mismatch
                                a ``done`` flagged spec whose declared ``default`` for an environment disagrees
                                with the tree's rendered value for that environment (Story 34.3)
    WARN  flag-pre-rule         a live pre-rule ``type: feature`` spec that carries neither -- its status is not
                                ``done`` or ``superseded`` (``ENDED_STORY_STATUSES``) -- grouped by station (the
                                list Story 34.4's inventory counts); never a FAIL. A done pre-rule story's
                                capability is retrofitted at the CAP (CAP-7, one flag per CAP), never through a
                                block on its historical spec (doctor Story 51.1; operator ruling 2026-10-26)

``--spec <path>`` judges one story spec and prints one JSON object (``verdict`` ``pass``, ``warn``
or ``red``, ``findings``, ``rule_date``) -- the interface marshal Story 74.2's dispatch preflight
consults. The metadata checks (per-environment defaults, the 90-day clock) are Story 34.3's; ``--run-date``
injects the clock's run date.

The two-state-test check (Story 34.5, FTFLAG-CAP-4's gate clause) judges only a
``done``, post-rule spec that carries a complete ``flag:`` block: it reads the spec's ``## Verification``
section, collects the test files it names (backticked paths and ``pytest`` targets), and reads each one
statically -- never imported, never run. A file runs both states when it names the spec's ``flag.key`` together
with the testing kit's helper (``pyforge.testing_kit.flags.flag_states``, marshal Story 74.1) or with two flagd
trees written for it (the pre-kit shape, one ``*flagd_tree*`` call for ``"on"`` and another for ``"off"``). It is
presence-based: it cannot prove a tree is written for the key, only that the file names the key and carries the
shape. A spec still in backlog, and an exempt one, is never judged on it (its test does not exist yet, or it
carries no flag).

A flag leaves the tree through a retirement (doctor Story 34.7, FTFLAG-CAP-2's
retirement path, memlog 2026-10-15): a story spec declares ``retires-flag: <key>`` (one key or a list).

- **The owner.** The key's owning station is its ``pyforge.<station>.`` prefix, else the tree's
  ``metadata.owner`` (normalised: ``pyforge-steward`` reads ``steward``) while the tree holds the key; a story's
  station is its initiative. Only the owner's declaration retires the key: once the tree no longer
  holds it, a ``done`` spec naming the key is the flag's history (no ``flag-key-not-in-tree``, no two-state test
  asked for). A declaration from another station, when the owner is known, is ``flag-retirement-not-owner`` and
  retires nothing; when no owner is known (a key with no station segment, gone from the tree) it retires nothing
  and is not judged.
- **No reader may stay.** Every declared key the tree no longer holds, whoever declared it, is looked for in
  every tracked file that can act on a flag: code, configuration, workflows, templates and site content
  (``reader_files``). Every mention counts, comments and docstrings included. Not readers: prose (``*.md``),
  tests (``tests``/``test`` folders, ``test_*.py``, ``*_test.py``, ``conftest.py``, and JS/TS test code
  ``*.test.<js|ts…>`` / ``*.spec.<js|ts…>``), binary files, the planning and history record (``_bmad-output/``,
  ``archive/``, ``docs/dreams/``, ``presentations/``, ``.agents/memory/``), the recipe factory (``recipes/``),
  the spec-surface baseline, and the tree and its overlays. One exception inside ``_bmad-output/``: each
  initiative's ``marshal-policy.toml`` (its folder named by the store adapter) is runtime config (dispatch runs
  its ``verify_commands``), so its values are read; its comments are the planning record and are not. A retiring story's own absence test
  is therefore never a reader. The key counts as a whole token (one boundary, ``_KEY_BEFORE`` / ``_KEY_AFTER``,
  shared with the two-state reader), and a module path named like the key on an import line or in
  ``import_module("...")`` is not a read. Each file that still names the key is ``flag-retired-still-read``:
  ``read_boolean`` on a missing key returns its default with a warning, never an error, so a reader left behind
  would silently read off.
- **What the walk cannot see.** A key built from parts (an f-string, ``+``) or read through an environment
  stand-in (``PYFORGE_*``, exported by a script that reads the flag), and a reader hidden in a class the walk
  never reads (build code under ``presentations/``, config in ``*.md`` frontmatter, a runtime module in a
  ``test``-named folder, UTF-16 text): the block page makes removing those the retiring story's own duty. A key
  no ``done`` spec's block names can leave the tree with no declaration at all.

A retirement declared while the key is still in the tree changes nothing.

Lives outside every ``pyforge.<station>`` package (Charter section 6): this check can red any
station's pull request, so no station it judges may host it. It imports one station module, read-only: Doctor's
store adapter, which reads the ticket tree and judges nothing (doctor Story 83.6; ``flag_inventory.py`` imports
Doctor's capability join the same way). A meta-test in ``pyforge-doctor`` (and its companion in ``pyforge-core``)
pins that no station defines or imports the gate. Gates are
themselves exempt from the rule (the roster's gate value): a gated gate reports a silent green.

EXIT  0 clean (warnings allowed) / ``pass`` or ``warn`` · 1 findings / ``red`` · 2 could-not-run
      (the roster, the baseline, the tree, the planning store or the list of tracked files cannot be
      read: unknown, never green)
"""

from __future__ import annotations

# Registry declaration -- see scripts/detectors.py. Tracked files only.
DETECTOR = {"scope": "repo"}

import argparse
import importlib
import json
import os
import re
import subprocess
import sys
import tomllib
from collections.abc import Collection, Iterable, Iterator, Mapping, Sequence
from dataclasses import asdict, dataclass
from dataclasses import field as dataclass_field
from datetime import date
from pathlib import Path
from typing import Any

_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import flag_rule  # noqa: E402

TREE_REL = Path("src/platform/config/flags.json")
# Story 76.1: the value-only overlay document names every tree key per environment, so it is a
# non-reader exactly as the tree is (else it would hide every orphan).
OVERLAYS_REL = Path("src/platform/config/flag-overlays.json")
READER_ROOTS = ("src", "scripts")
# Doctor's source tree in this checkout: the store adapter's fallback home when Doctor is not installed (the way
# ``flag_inventory.py`` loads Doctor's join).
DOCTOR_SRC_REL = Path("src/shared/packages/pyforge-doctor/src")
STORE_ADAPTER = "pyforge.doctor.sources.store"
POLICY_NAME = "marshal-policy.toml"

# A file that reads a flag is code. These parts and names mark files that only *mention* a key.
_NON_READER_PARTS = frozenset({"tests", "test", "docs", "fixtures"})

# Story 34.7: the retired-read walk reads every tracked file except these (see the module docstring). Wider than
# the orphan check's roots on purpose: there a root it skips can only cause a false red, here a silent green.
SURFACE_BASELINE_REL = "scripts/.spec-surface-baseline.json"
_RETIRED_READ_SKIPPED_ROOTS = (
    "_bmad-output/",
    "archive/",
    "docs/dreams/",
    "presentations/",
    ".agents/memory/",
    "recipes/",
)
_TEST_FOLDERS = frozenset({"tests", "test"})
# A test file by its name: the Python conventions, and the JS/TS ones only for code (``*.test.ts``, ``*.spec.jsx``):
# a ``board.spec.json`` is data, so the walk reads it. Narrower than ``_TEST_NAME``, which the two-state reader uses.
_WALK_TEST_NAME = re.compile(r"^(?:test_.*\.py|.*_test\.py|.*\.(?:test|spec)\.[cm]?[jt]sx?)$")
_BINARY_PROBE = 8192

# One definition of "names the key" for the whole gate (Story 34.5's two-state reader, Story 34.7's retired-read
# walk): not after a word character, a dot or a dash, and not before one, nor before a dotted extension
# (``<key>.head`` is another name, not the key).
_KEY_BEFORE = r"(?<![\w.-])"
_KEY_AFTER = r"(?![\w-]|\.\w)"
# A module path named like a key is not a read of it: blanked on import lines and in ``import_module("...")``.
_MODULE_PATH_SITES = re.compile(
    r"""(?P<lead>^[ \t]*from[ \t]+|^[ \t]*import[ \t]+|import_module\([ \t]*['"])[\w.]+""",
    re.MULTILINE,
)

FAIL = "fail"
WARN = "warn"

K_MISSING = "flag-missing"
K_NO_STORY_FILE = "flag-story-file-missing"
K_STORY_TYPE = "flag-story-type-unknown"
K_EXEMPT_UNKNOWN = "flag-exempt-unknown"
K_EXEMPT_RETIRED = "flag-exempt-retired"
K_SEVERAL_KEYS = "flag-several-keys"
K_NOT_IN_TREE = "flag-key-not-in-tree"
K_ORPHAN = "flag-key-orphan"
K_PRE_RULE = "flag-pre-rule"
# Story 51.1: the rule's third scope ruling (2026-09-28) names the warned population as *stories already in
# backlog*. A story at one of these statuses is history: its capability is retrofitted at the CAP, and its
# spec is never rewritten. Doctor Story 83.6: v7's ``built`` (finished, not yet landed) is judged as ``done`` is,
# and ``dropped`` is v7's ``superseded`` (operator ruling (af)).
LANDED_STORY_STATUSES = frozenset({"done", "built"})
ENDED_STORY_STATUSES = frozenset({"done", "built", "superseded", "dropped"})
K_NO_TEST = "flag-verification-names-no-test"
K_TEST_MISSING = "flag-test-file-missing"
K_NOT_TWO_STATE = "flag-test-not-two-state"
K_METADATA_MISSING = "flag-metadata-missing"
K_CLOCK_OVERDUE = "flag-clock-overdue"
K_DEFAULT_ENV = "flag-default-env-mismatch"
K_RETIRE_NOT_OWNER = "flag-retirement-not-owner"
K_RETIRED_STILL_READ = "flag-retired-still-read"
K_OWNER_MISMATCH = "flag-owner-mismatch"

# A flag's retirement (spec-feature-flag-governance Q4: the owning station files the removal story; FTFLAG-CAP-2's
# retirement path, doctor Story 34.7) is declared by that story: ``retires-flag: <key>`` (one key or a list) in
# its frontmatter. It retires the key only from a story spec of the key's owning station. Once the tree no longer
# holds the key, a `done` spec that declared the key is the flag's history: the key is not judged missing from
# the tree and its two-state test is not asked for. Any reader left behind is a finding whoever declared the
# retirement. herald Story 42.3 was the first retirement; nothing changes for a key still in the tree.
RETIRES_FIELD = "retires-flag"


# How many pre-rule specs a station lists by default before `-v` is needed.
_WARN_LIST_LIMIT = 3


TreeUnreadable = flag_rule.TreeUnreadable  # Story 34.4 imports this symbol from the gate module


class ListingFailed(flag_rule.FlagRuleError):
    """``git ls-files`` failed, so the set of tracked files is unknown."""


class StoreUnreadable(flag_rule.FlagRuleError):
    """The planning store cannot be listed through Doctor's store adapter, or the adapter cannot be loaded: the
    stories to judge are unknown (doctor Story 83.6)."""


@dataclass(frozen=True)
class Subject:
    """One story the gate judges: its plan, or its story file while it has no plan (doctor Story 83.6)."""

    rel: str  # repo-relative posix path of the file read
    station: str  # ``pyforge-<initiative>``
    order: tuple[int, int]  # (epic id, entry id), for ordering declarations (Story 34.6)
    v6_key: str  # the entry's ``v6_key`` (``""`` for a story minted after the move)
    v7: bool = False  # a Story minted under BMAD v7 that is in the rule's scope (doctor Story 89.2)
    ref: str = ""  # ``<initiative>:<epic id>.<entry id>``; ``""`` for a file that joins no entry
    record: str = ""  # the result file or plan that stands beside the Story file judged, or ``""``
    status: str = ""  # with a ``record``, the entry's status, which the store reads from it
    carries_key: bool = True  # False for a ``v7`` Story with neither a Story file nor a build plan
    odd_type: str = ""  # what a Story file says for its ``type`` when BMAD v7 does not write it, as a finding words it


#: Every subject the last listing found, by its path: ``station_of`` and the declaration order read it. Each run
#: lists the store before it judges a subject (``load_inputs`` lists it first).
_SUBJECTS: dict[str, Subject] = {}


@dataclass(frozen=True)
class Finding:
    kind: str
    severity: str  # FAIL | WARN
    message: str
    path: str = ""
    station: str = ""
    key: str = ""

    def as_dict(self) -> dict[str, str]:
        return {k: v for k, v in asdict(self).items() if v != ""}


def _verdict(findings: Iterable[Finding]) -> str:
    severities = {f.severity for f in findings}
    if FAIL in severities:
        return "red"
    return "warn" if WARN in severities else "pass"


# --- reading the inputs ---------------------------------------------------------------------


def load_tree(root: Path) -> dict[str, Any]:
    """The ``flags`` mapping of the one tree (Story 34.3: through ``flag_rule.load_flags``)."""
    return flag_rule.load_flags(root)


def tracked_names(root: Path, prefixes: Sequence[str]) -> list[str] | None:
    """What git tracks under ``prefixes``, repo-relative, a link under its own name; None when ``root`` is no git
    checkout. Raises ``ListingFailed`` when git cannot say."""
    if not (root / ".git").exists():
        return None
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--", *prefixes],
            capture_output=True,
            check=False,
        )
    except OSError as exc:
        raise ListingFailed(f"cannot run `git ls-files` in {root}: {exc}") from exc
    if proc.returncode != 0:
        detail = proc.stderr.decode("utf-8", "replace").strip() or f"exit {proc.returncode}"
        raise ListingFailed(f"`git ls-files` failed in {root}: {detail}")
    return [r for r in proc.stdout.decode("utf-8", "surrogateescape").split("\0") if r]


def _list_files(root: Path, prefixes: Sequence[str]) -> list[str]:
    """Repo-relative posix paths under ``prefixes``: tracked files when ``root`` is a git checkout,
    else a filesystem walk (a fixture tree). A tracked file deleted from the working tree is skipped."""
    rels = tracked_names(root, prefixes)
    if rels is None:
        rels = [
            Path(dirpath, name).relative_to(root).as_posix()
            for prefix in prefixes
            for dirpath, _dirs, names in os.walk(root / prefix)
            for name in names
        ]
    return sorted(r for r in rels if (root / r).is_file())


def _store_adapter() -> Any:
    """Doctor's store adapter. Doctor is not installed in every environment that runs the scripts suite, so a failed
    import retries once with Doctor's source tree of this checkout on ``sys.path``; a second failure is
    ``StoreUnreadable`` (exit 2), never a pass."""
    try:
        return importlib.import_module(STORE_ADAPTER)
    except ImportError as first:
        cause: Exception = first
        fallback = _SCRIPTS_DIR.parent / DOCTOR_SRC_REL
        if fallback.is_dir() and str(fallback) not in sys.path:
            sys.path.append(str(fallback))
            try:
                return importlib.import_module(STORE_ADAPTER)
            except ImportError as second:
                cause = second
        raise StoreUnreadable(f"cannot load Doctor's store adapter ({STORE_ADAPTER}): {cause}") from cause


def _ordinal(value: object) -> int:
    try:
        return int(str(value))
    except ValueError:
        return 0


def _kind(entry: Any) -> str:
    """The ticket's kind as BMAD's own script reads it: its Story file's ``type`` once it has one, else its entry's."""
    source = entry.story_frontmatter if entry.story_frontmatter is not None else entry.table
    return str(source.get("type") or "")


def _entry_subject(
    root: Path, store: Any, name: str, entry: Any, *, v7: bool, tracked: Collection[str] | None
) -> Subject | None:
    """The subject of one entry, or None for an entry with no file that the v7 scope leaves out.

    Its build plan, else its Story file; for a Story in the v7 scope (``v7``, doctor Story 89.2) its Story file, else its
    build plan. A result file holds no key, so it stands for neither: an entry in the v7 scope with nothing else is
    named by its result file, else by its place in the epic's breakdown (``tickets.toml#<id>``), and is judged, not
    passed over. With ``tracked``, a file git does not track is no file."""

    def held(path: Path | None) -> str:
        rel = flag_rule.repo_relative(path, root) if path is not None else ""
        return rel if tracked is None or rel in tracked else ""

    story, record = held(entry.story_file), held(entry.plan)
    plan = "" if record.endswith(store.RESULT_SUFFIX) else record
    carrier = (story or plan) if v7 else (plan or story)
    rel = carrier or record or (f"{store.epic_breakdown_rel(name, entry.epic.slug)}#{entry.id}" if v7 else "")
    if not rel:
        return None
    beside = record if record != rel else ""
    return Subject(
        rel,
        f"pyforge-{name}",
        (_ordinal(entry.epic.id), _ordinal(entry.id)),
        entry.v6_key or "",
        v7=v7,
        ref=f"{name}:{entry.ref}",
        status=entry.status if beside else "",
        record=beside,
        carries_key=bool(carrier) or not v7,
    )


def _loose_subject(rel: str, station: str, frontmatter: Mapping[str, Any] | None) -> Subject:
    """The subject of a file of an epic's ``tickets/`` folder that joins no entry.

    A plan and a result file name their ``ticket``; a file that names none is a Story file, which the ticket tree joins
    by its ``type``. One whose type BMAD v7 does not write is kept with what it says (doctor Story 89.2). Otherwise it
    is a v7 Story in scope when it is of ``type: story`` and came from no v6 spec: it has no reference the baseline
    could list it by."""
    if frontmatter is None:
        return Subject(rel, station, (0, 0), "")
    kind = frontmatter.get("type")
    if "ticket" not in frontmatter and kind not in flag_rule.V7_KINDS:
        return Subject(rel, station, (0, 0), "", odd_type="no `type`" if kind is None else f"`type: {kind}`")
    v7 = kind == "story" and flag_rule.V6_TYPE_FIELD not in frontmatter
    return Subject(rel, station, (0, 0), "", v7=v7)


def subjects(root: Path) -> list[Subject]:
    """Every story of the planning store under ``root``: each entry as ``_entry_subject`` reads it, and every plan or
    story file of an epic that joins no entry (``_loose_subject``; one whose frontmatter cannot be read names no
    ticket, and is judged so, never left out). An entry whose Story file has a type BMAD v7 does not write is named by
    that file. In a git checkout only tracked files count, as everywhere in this gate (doctor Story 83.6).

    Raises ``StoreUnreadable`` when the adapter cannot list the store (no ``tickets/`` folder, an unreadable ticket):
    the gate cannot say which stories exist, so it never judges an empty list as clean. Raises
    ``flag_rule.BaselineUnreadable`` when the baseline cannot say which v7 Stories the rule leaves out."""
    store = _store_adapter()
    listed = flag_rule.load_v7_baseline(root)
    tracked = set(_list_files(root, ("_bmad-output",))) if (root / ".git").exists() else None
    found: dict[str, Subject] = {}
    try:
        for name in store.initiatives(root):
            station = f"pyforge-{name}"
            entries = store.entries(root, name)
            joined = {flag_rule.repo_relative(p, root) for e in entries for p in (e.plan, e.story_file) if p}
            misread: set[tuple[Path, str]] = set()  # (epic folder, entry id) of each Story file of an unknown type
            for path in store.ticket_files(root, name):
                rel = flag_rule.repo_relative(path, root)
                if rel in joined or (tracked is not None and rel not in tracked):
                    continue
                frontmatter, _why = flag_rule.read_frontmatter(rel, repo_root=root)
                found[rel] = _loose_subject(rel, station, frontmatter)
                if frontmatter is not None and found[rel].odd_type:
                    misread.add((path.parent.parent, str(frontmatter.get("id"))))
            for entry in entries:
                ref = f"{name}:{entry.ref}"
                v7 = flag_rule.in_v7_scope(_kind(entry), ref=ref, from_v6=entry.v6_key is not None, listed=listed)
                subject = _entry_subject(root, store, name, entry, v7=v7, tracked=tracked)
                if subject is None or (not subject.carries_key and (entry.epic.folder, entry.id) in misread):
                    continue
                found[subject.rel] = subject
    except store.StoreUnavailable as exc:
        raise StoreUnreadable(f"the planning store cannot be read: {exc}") from exc
    if tracked is not None:
        found = {rel: subject for rel, subject in found.items() if rel.partition("#")[0] in tracked}
    _SUBJECTS.update(found)
    return [found[rel] for rel in sorted(found)]


def v7_stories(root: Path) -> list[str]:
    """The reference of every v7 Story of the planning store under ``root``, sorted, whatever the baseline lists: what
    ``flag_rule_baseline.py`` stamps and prunes its v7 list from (doctor Story 89.2). Raises as ``subjects`` does."""
    store = _store_adapter()
    try:
        return sorted(
            f"{name}:{entry.ref}"
            for name in store.initiatives(root)
            for entry in store.entries(root, name)
            if flag_rule.in_v7_scope(_kind(entry), ref="", from_v6=entry.v6_key is not None, listed=())
        )
    except store.StoreUnavailable as exc:
        raise StoreUnreadable(f"the planning store cannot be read: {exc}") from exc


def story_specs(root: Path) -> list[str]:
    """The path of every subject (``subjects``), sorted."""
    return [subject.rel for subject in subjects(root)]


def policy_files(root: Path) -> frozenset[str]:
    """Each initiative's ``marshal-policy.toml``, repo-relative, whether or not it exists (doctor Story 83.6)."""
    store = _store_adapter()
    try:
        return frozenset(
            flag_rule.repo_relative(store.initiative_folder(root, name) / POLICY_NAME, root)
            for name in store.initiatives(root)
        )
    except store.StoreUnavailable as exc:
        raise StoreUnreadable(f"the planning store cannot be read: {exc}") from exc


def _is_reader_candidate(rel: str) -> bool:
    if rel in (TREE_REL.as_posix(), OVERLAYS_REL.as_posix()):
        return False
    parts = rel.split("/")
    name = parts[-1]
    if any(part in _NON_READER_PARTS for part in parts):
        return False
    return not (name.startswith("test_") and name.endswith(".py") or name == "conftest.py" or name.endswith(".md"))


def orphan_keys(root: Path, keys: Iterable[str]) -> list[str]:
    """The keys whose text appears in no tracked reader file under ``src/`` or ``scripts/``.

    Skipped as non-readers: the tree itself and its overlay document (``flag-overlays.json``, Story 76.1),
    any path part ``tests``/``test``/``docs``/``fixtures``, ``test_*.py``, ``conftest.py`` and ``*.md``.
    This module names no live key, so it never reads one.
    """
    remaining = {key: key.encode("utf-8") for key in keys}
    if not remaining:
        return []
    for rel in _list_files(root, READER_ROOTS):
        if not _is_reader_candidate(rel):
            continue
        try:
            data = (root / rel).read_bytes()
        except OSError:
            continue
        for key in [k for k, encoded in remaining.items() if encoded in data]:
            del remaining[key]
        if not remaining:
            break
    return sorted(remaining)


def key_pattern(key: str) -> re.Pattern[str]:
    """``key`` as a whole name (``_KEY_BEFORE`` / ``_KEY_AFTER``): ``pyforge.a.b`` never matches ``pyforge.a.b_c``,
    ``pyforge.a.b-c`` or ``pyforge.a.b.head``, and does match ``"pyforge.a.b"`` or ``pyforge.a.b.`` at a sentence end."""
    return re.compile(_KEY_BEFORE + re.escape(key) + _KEY_AFTER)


def _is_retired_reader_candidate(rel: str, policies: Collection[str] = frozenset()) -> bool:
    """True for a tracked path the retired-read walk reads (Story 34.7; the module docstring names the rule).
    ``policies`` holds each initiative's marshal policy (``policy_files``)."""
    if rel in (TREE_REL.as_posix(), OVERLAYS_REL.as_posix(), SURFACE_BASELINE_REL):
        return False
    if rel in policies:
        return True
    if rel.startswith(_RETIRED_READ_SKIPPED_ROOTS):
        return False
    parts = rel.split("/")
    name = parts[-1]
    if any(part in _TEST_FOLDERS for part in parts[:-1]):
        return False
    return not (name.endswith(".md") or name == "conftest.py" or _WALK_TEST_NAME.match(name))


def _toml_strings(value: Any) -> Iterator[str]:
    """Every string a parsed TOML document holds, table keys included."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield key
            yield from _toml_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _toml_strings(item)


def _policy_values(text: str) -> str:
    """A marshal policy's values, one per line; the whole text when it does not parse (never a silent skip)."""
    try:
        return "\n".join(_toml_strings(tomllib.loads(text)))
    except tomllib.TOMLDecodeError:
        return text


def reader_files(root: Path, keys: Iterable[str]) -> dict[str, list[str]]:
    """Each key -> the tracked files that still name it, a read site for each (Story 34.7).

    Walks every tracked file ``_is_retired_reader_candidate`` admits, skipping binary files. Before matching, a
    module path on an import line or in ``import_module("...")`` is blanked, so a module named like a key is not a
    read. A key no reader names is absent from the result.
    """
    patterns = {key: key_pattern(key) for key in keys}
    if not patterns:
        return {}
    policies = policy_files(root)
    hits: dict[str, list[str]] = {}
    for rel in _list_files(root, (".",)):
        if not _is_retired_reader_candidate(rel, policies):
            continue
        try:
            data = (root / rel).read_bytes()
        except OSError:
            continue
        if b"\0" in data[:_BINARY_PROBE]:
            continue
        text = data.decode("utf-8", "replace")
        named = [key for key in patterns if key in text]  # a plain substring first: most files name no key
        if named and rel in policies:
            text = _policy_values(text)
            named = [key for key in named if key in text]
        if not named:
            continue
        text = _MODULE_PATH_SITES.sub(lambda match: match.group("lead"), text)
        for key in named:
            if patterns[key].search(text):
                hits.setdefault(key, []).append(rel)
    return hits


# --- judging one spec -----------------------------------------------------------------------


def subject_of(rel: str) -> Subject | None:
    """The subject at ``rel`` as the last listing found it, or ``None`` for a path that is no subject (doctor
    Story 83.6)."""
    return _SUBJECTS.get(rel)


def station_of(rel: str) -> str:
    """The station of the subject at ``rel`` (``pyforge-<initiative>``), as the last listing found it; ``""`` for a
    path that is no subject (doctor Story 83.6)."""
    subject = subject_of(rel)
    return subject.station if subject is not None else ""


def read_story(root: Path, rel: str) -> tuple[dict[str, Any] | None, str]:
    """``flag_rule.read_frontmatter`` of the subject at ``rel``, with the status a Story file does not carry: the store
    reads it from the result file or plan beside it (doctor Story 89.2)."""
    frontmatter, why = flag_rule.read_frontmatter(rel, repo_root=root)
    subject = subject_of(rel)
    if frontmatter is not None and subject is not None and subject.status:
        frontmatter["status"] = subject.status
    return frontmatter, why


def _unknown_exemption(frontmatter: Mapping[str, Any], exemptions: Sequence[str]) -> Any:
    """The ``flag-exempt:`` value when it is non-blank and off the roster's list, else None.

    A blank value, or a spec that declares both a block and an exemption, stays ``neither``
    (`classify_frontmatter` reasons on it), so an unknown value never reports twice.
    """
    if "flag" in frontmatter or "flag-exempt" not in frontmatter:
        return None
    value = frontmatter["flag-exempt"]
    blank = (
        value is None
        or (isinstance(value, str) and not value.strip())
        or (isinstance(value, (list, dict)) and not value)
    )
    return None if blank or value in exemptions else value


def _story_status(frontmatter: Mapping[str, Any] | None) -> str:
    """The spec's ``status:`` value, lower-cased; ``""`` when unreadable (never read as ended)."""
    if frontmatter is None:
        return ""
    return str(frontmatter.get("status", "")).strip().lower()


def _landed(frontmatter: Mapping[str, Any]) -> bool:
    """True for a story at ``done`` or ``built`` (``LANDED_STORY_STATUSES``; doctor Story 83.6)."""
    return _story_status(frontmatter) in LANDED_STORY_STATUSES


def _flag_keys(frontmatter: Mapping[str, Any]) -> tuple[str, ...]:
    block = frontmatter.get("flag")
    return flag_rule.flag_keys(block) if isinstance(block, Mapping) else ()


def _story_key_tuple(rel: str) -> tuple[int, int] | None:
    """The subject's epic and entry ids, for ordering declarations (Story 34.6; doctor Story 83.6)."""
    subject = _SUBJECTS.get(rel)
    return subject.order if subject is not None else None


def env_default_judge_targets(
    root: Path,
    exemptions: Sequence[str],
    spec_rels: Sequence[str],
) -> frozenset[str]:
    """Story specs whose per-environment ``flag.default`` the gate compares to the tree (Story 34.6).

    Within one station, several ``done`` specs may declare the same key; only the highest story key
    is judged. Cross-station keys are grouped per station, so each station's latest is judged.
    """
    groups: dict[tuple[str, str], list[tuple[tuple[int, int], str]]] = {}
    for rel in spec_rels:
        frontmatter, _ = read_story(root, rel)
        if frontmatter is None:
            continue
        if not _landed(frontmatter):
            continue
        if flag_rule.classify_frontmatter(frontmatter, exemptions).verdict != flag_rule.FLAG:
            continue
        keys = _flag_keys(frontmatter)
        if not keys:
            continue
        story_key = _story_key_tuple(rel)
        if story_key is None:
            continue
        station = station_of(rel)
        for key in keys:
            groups.setdefault((station, key), []).append((story_key, rel))
    winners: set[str] = set()
    for entries in groups.values():
        _story_key, latest_rel = max(entries, key=lambda item: item[0])
        winners.add(latest_rel)
    return frozenset(winners)


def retired_by(frontmatter: Mapping[str, Any] | None) -> list[str]:
    """The flag keys one story spec declares it retires (``retires-flag:``, a string or a list)."""
    raw = frontmatter.get(RETIRES_FIELD) if frontmatter else None
    values = [raw] if isinstance(raw, str) else raw if isinstance(raw, list) else []
    return [value.strip() for value in values if isinstance(value, str) and value.strip()]


def normalise_owner(value: Any) -> str:
    """A ``metadata.owner`` value as a station token: trimmed, lower case, ``pyforge-`` dropped (Story 34.7)."""
    if not isinstance(value, str):
        return ""
    owner = value.strip().lower()
    return owner[len("pyforge-") :] if owner.startswith("pyforge-") else owner


def prefix_station(key: str) -> str:
    """The ``<station>`` of a ``pyforge.<station>.<name>`` key, else ``""`` (a key with no station segment)."""
    parts = key.split(".")
    return parts[1] if len(parts) >= 3 and parts[0] == "pyforge" and parts[1] else ""


def owning_station(key: str, tree: Mapping[str, Any]) -> str:
    """The station that owns a flag key (Story 34.7), or ``""`` when nothing says.

    The key's ``pyforge.<station>.<name>`` prefix first: the name outlives the key's tree entry, so the
    answer does not change when the key leaves the tree (``flag-owner-mismatch`` keeps the tree's
    ``metadata.owner`` in agreement with it). Else, for a key with no station segment (the estate-wide cutover
    string flag is one), the tree's normalised ``metadata.owner`` while the tree holds the key. This module
    names no live key, so it never reads one.
    """
    station = prefix_station(key)
    if station:
        return station
    entry = tree.get(key)
    metadata = entry.get("metadata") if isinstance(entry, Mapping) else None
    return normalise_owner(metadata.get("owner")) if isinstance(metadata, Mapping) else ""


def declared_by_owner(rel: str, key: str, tree: Mapping[str, Any]) -> bool:
    """True when the story spec at ``rel`` belongs to the station that owns ``key`` (its project folder)."""
    owner = owning_station(key, tree)
    return bool(owner) and station_of(rel) == f"pyforge-{owner}"


def retirement_declarations(
    root: Path, tree: Mapping[str, Any], spec_rels: Sequence[str] | None = None
) -> tuple[dict[str, str], dict[str, str]]:
    """(retired, declared), each key -> a story spec, the first in path order (Story 34.7).

    ``retired`` holds the keys a story spec of the owning station declares; only these lift
    ``flag-key-not-in-tree`` and the two-state test. ``declared`` holds every declared key, whoever declared
    it: the retired-read walk judges each one the tree no longer holds, since that check only ever adds a FAIL.
    """
    retired: dict[str, str] = {}
    declared: dict[str, str] = {}
    for rel in spec_rels if spec_rels is not None else story_specs(root):
        frontmatter, _why = flag_rule.read_frontmatter(rel, repo_root=root)
        for key in retired_by(frontmatter):
            declared.setdefault(key, rel)
            if declared_by_owner(rel, key, tree):
                retired.setdefault(key, rel)
    return retired, declared


def judge_retirements(rel: str, frontmatter: Mapping[str, Any], tree: Mapping[str, Any]) -> list[Finding]:
    """One FAIL per ``retires-flag:`` key whose known owner is not the spec's station, at any status (Story 34.7).

    A key with no known owner (no station segment, and the tree no longer holds it) is not judged here: its
    declaration retires nothing, and the retired-read walk still judges its readers.
    """
    findings: list[Finding] = []
    station = station_of(rel)
    for key in retired_by(frontmatter):
        owner = owning_station(key, tree)
        if not owner or station == f"pyforge-{owner}":
            continue
        findings.append(
            Finding(
                K_RETIRE_NOT_OWNER,
                FAIL,
                f"`{RETIRES_FIELD}: {key}` is declared by a story spec of `{station or '(no project)'}`, but the "
                f"key's owning station is `pyforge-{owner}`: only a story of the owning station retires its flag, "
                "so this declaration retires nothing",
                path=rel,
                station=station,
                key=key,
            )
        )
    return findings


def judge_spec(
    rel: str,
    frontmatter: Mapping[str, Any] | None,
    why: str,
    *,
    exemptions: Sequence[str],
    post_rule: bool,
    tree_keys: Collection[str],
    retired_gone: Collection[str] = (),
) -> list[Finding]:
    """The findings for one story spec. ``frontmatter`` None (with ``why``) reads as ``neither``,
    in scope: a spec whose frontmatter cannot be read is never silently out of the rule."""
    station = station_of(rel)
    subject = subject_of(rel)
    v7 = subject is not None and subject.v7
    if subject is not None and subject.odd_type:
        takes = ", ".join(f"`{kind}`" for kind in flag_rule.V7_KINDS)
        return [
            Finding(
                K_STORY_TYPE,
                FAIL,
                f"this file names no `ticket` and has {subject.odd_type}: a Story file takes one of the types {takes}, "
                "and `tickets.py` reads a file of another type as no ticket's, so an entry it was written for seems to have "
                "no Story file; a note that is no Story's goes outside `tickets/`",
                path=rel,
                station=station,
            )
        ]
    if subject is not None and not subject.carries_key:
        return [
            Finding(
                K_NO_STORY_FILE,
                FAIL,
                f"{subject.ref}, a Story minted under BMAD v7, must carry a `flag:` block or a `flag-exempt:` value and "
                "has no tracked Story file to carry it: write the file with `tickets.py pull` and give it the key "
                "(a result file does not carry one)",
                path=rel,
                station=station,
            )
        ]
    if frontmatter is None:
        in_scope = True
        verdict, reasons = flag_rule.NEITHER, (why,)
        unknown = None
    else:
        in_scope = v7 or flag_rule.in_scope(frontmatter)
        verdict, reasons = flag_rule.classify_frontmatter(frontmatter, exemptions)
        unknown = _unknown_exemption(frontmatter, exemptions)

    findings: list[Finding] = []
    if unknown is not None:
        findings.append(
            Finding(
                K_EXEMPT_UNKNOWN,
                FAIL,
                f"`flag-exempt: {unknown}` is not on the roster's closed list ({', '.join(exemptions)})",
                path=rel,
                station=station,
            )
        )
    elif in_scope and verdict == flag_rule.NEITHER:
        detail = "; ".join(reasons)
        if post_rule:
            what = "a Story of `type: story` minted under BMAD v7" if v7 else "a post-rule `type: feature` spec"
            findings.append(
                Finding(
                    K_MISSING,
                    FAIL,
                    f"{what} must carry a `flag:` block or a `flag-exempt:` value: {detail}",
                    path=rel,
                    station=station,
                )
            )
        elif _story_status(frontmatter) not in ENDED_STORY_STATUSES:
            findings.append(
                Finding(
                    K_PRE_RULE,
                    WARN,
                    f"a pre-rule `type: feature` spec carries no flag block or exemption yet (retrofit): {detail}",
                    path=rel,
                    station=station,
                )
            )

    if frontmatter is not None:
        # Only a landed story is judged: a story still in backlog has not added its key to the tree yet.
        # A retired key (``retired_gone``: retired by its owning station and gone from the tree) is the flag's
        # history; its readers are judged in ``judge_retired_reads``.
        if _landed(frontmatter):
            for key in _flag_keys(frontmatter):
                if key and key not in tree_keys and key not in retired_gone:
                    findings.append(
                        Finding(
                            K_NOT_IN_TREE,
                            FAIL,
                            f"a `done` spec names flag key `{key}`, which {TREE_REL.as_posix()} does not hold",
                            path=rel,
                            station=station,
                            key=key,
                        )
                    )
    return findings


# --- metadata, per-environment defaults, the 90-day clock (Story 34.3) -------------------------


def _metadata_strings(entry: Mapping[str, Any]) -> tuple[dict[str, str] | None, str]:
    """(field values, why unreadable) for a flag entry's ``metadata`` block."""
    metadata = entry.get("metadata")
    if not isinstance(metadata, dict):
        return None, "metadata"
    values: dict[str, str] = {}
    for field in ("owner", "story"):
        raw = metadata.get(field)
        if not isinstance(raw, str):
            return None, field
        values[field] = raw
    on_raw = metadata.get("on_everywhere")
    if not isinstance(on_raw, str):
        return None, "on_everywhere"
    values["on_everywhere"] = on_raw
    return values, ""


def judge_tree_metadata(flags: Mapping[str, Any], overlays: Mapping[str, Any], *, run_date: date) -> list[Finding]:
    """Clock and required metadata findings for every flag in the one tree."""
    findings: list[Finding] = []
    permanent_on = flag_rule.permanent_class_enabled(flags, overlays)
    for key, entry in flags.items():
        if not isinstance(entry, dict):
            continue
        values, missing = _metadata_strings(entry)
        if values is None:
            findings.append(
                Finding(
                    K_METADATA_MISSING,
                    FAIL,
                    f"tree flag `{key}` metadata.{missing} is missing",
                    path=TREE_REL.as_posix(),
                    key=key,
                )
            )
            continue
        for field in ("owner", "story"):
            if not values[field].strip():
                findings.append(
                    Finding(
                        K_METADATA_MISSING,
                        FAIL,
                        f"tree flag `{key}` metadata.{field} is missing",
                        path=TREE_REL.as_posix(),
                        key=key,
                    )
                )
        # Story 34.7: the clock names metadata.owner as the station that removes the flag, and only the prefix
        # station's story retires it, so the two must agree.
        station = prefix_station(key)
        owner = normalise_owner(values["owner"])
        if station and owner and owner != station:
            findings.append(
                Finding(
                    K_OWNER_MISMATCH,
                    FAIL,
                    f"tree flag `{key}` metadata.owner is {values['owner']!r}, but its `pyforge.<station>.` prefix "
                    f"names `{station}`: the station the 90-day clock asks to remove the flag must be the one whose "
                    "story can retire it",
                    path=TREE_REL.as_posix(),
                    key=key,
                    station=f"pyforge-{station}",
                )
            )
        if permanent_on and flag_rule.is_permanent_tree_flag(entry):
            continue
        on_date = flag_rule.parse_metadata_date(values["on_everywhere"])
        if on_date is None:
            continue
        if any(not flag_rule.renders_on(key, entry, overlays, env) for env in flag_rule.ENVIRONMENTS):
            continue
        if (run_date - on_date).days > flag_rule.CLEANUP_DAYS:
            findings.append(
                Finding(
                    K_CLOCK_OVERDUE,
                    FAIL,
                    f"tree flag `{key}` is past its {flag_rule.CLEANUP_DAYS}-day clock "
                    f"(owner {values['owner']!r}, story {values['story']!r}, on_everywhere {values['on_everywhere']!r})",
                    path=TREE_REL.as_posix(),
                    key=key,
                    station=values["owner"],
                )
            )
    return findings


def judge_spec_env_defaults(
    rel: str,
    frontmatter: Mapping[str, Any],
    flags: Mapping[str, Any],
    overlays: Mapping[str, Any],
    exemptions: Sequence[str],
    *,
    env_default_targets: frozenset[str],
) -> list[Finding]:
    """Per-environment default mismatch for a ``done`` flagged story spec (Story 34.3)."""
    if rel not in env_default_targets:
        return []
    if not _landed(frontmatter):
        return []
    if flag_rule.classify_frontmatter(frontmatter, exemptions).verdict != flag_rule.FLAG:
        return []
    block = frontmatter.get("flag")
    if not isinstance(block, Mapping):
        return []
    station = station_of(rel)
    findings: list[Finding] = []
    for key in _flag_keys(frontmatter):
        if not key or key not in flags:
            continue
        entry = flags[key]
        if not isinstance(entry, dict):
            continue
        if flag_rule.permanent_class_enabled(flags, overlays) and flag_rule.is_permanent_tree_flag(
            entry
        ):
            continue
        for environment in flag_rule.ENVIRONMENTS:
            declared = flag_rule.declared_default_for_env(block, environment)
            if declared is None:
                continue
            rendered = flag_rule.tree_default_for_env(key, entry, overlays, environment)
            if declared != rendered:
                findings.append(
                    Finding(
                        K_DEFAULT_ENV,
                        FAIL,
                        f"`done` spec declares `{environment}: {declared}` for flag `{key}` but the tree renders `{rendered}`",
                        path=rel,
                        station=station,
                        key=key,
                    )
                )
    return findings


# --- the two-state test (Story 34.5) ----------------------------------------------------------


# The testing kit's ON/OFF helper, as marshal Story 74.1 landed it: `flag_states(key)` in
# `pyforge.testing_kit.flags`, re-exported by `pyforge.testing_kit`. Read from that module, never guessed.
_KIT_HELPER = "flag_states"
_KIT_MODULE = r"pyforge\.testing_kit(?:\.flags)?"
_KIT_IMPORT = re.compile(rf"^[ \t]*(?:from[ \t]+{_KIT_MODULE}[ \t]+import\b|import[ \t]+{_KIT_MODULE}\b)", re.MULTILINE)
_KIT_CALL = re.compile(rf"\b{_KIT_HELPER}\(")
# The pre-kit shape: a `*flagd_tree*` writer called once with "on" and once with "off".
_TREE_CALL = re.compile(r"\b\w*flagd_tree\w*[ \t]*\(")
_VARIANT = re.compile(r"""["'](on|off)["']""")
_DEF_KEYWORD = re.compile(r"\bdef$")  # the keyword itself, never an identifier that merely ends in "def"
_TEST_NAME = re.compile(r"^(?:test_.*\.py|.*_test\.py|.*\.(?:test|spec)\.\w+)$")
# A result file of BMAD v7.3.0 heads the section `## Verification & AC Proof` (doctor Story 89.2).
_VERIFICATION_HEADING = re.compile(r"^##[ \t]+Verification(?:[ \t]+&[ \t]+AC Proof)?[ \t]*$", re.MULTILINE)
_LEVEL_TWO_HEADING = re.compile(r"^##[ \t]", re.MULTILINE)
_FENCED = re.compile(r"^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL)
_INLINE = re.compile(r"`([^`\n]+)`")


def _verification_text(text: str) -> str:
    """The body of every ``## Verification`` section of a story spec (each ends at the next ``## `` heading)."""
    sections = []
    for heading in _VERIFICATION_HEADING.finditer(text):
        end = _LEVEL_TWO_HEADING.search(text, heading.end())
        sections.append(text[heading.end() : end.start() if end else len(text)])
    return "\n".join(sections)


def _named_test_files(verification: str) -> list[str]:
    """The test files a Verification section names, in order, once each.

    Candidates are the words of its code spans (inline and fenced), so a backticked path and a ``pytest``
    target both count. A pytest node id loses its ``::test`` suffix; an option (``--ignore=...``) and a URL are
    not a file the run executes. A word counts by its file name (``test_*.py``, ``*_test.py``, ``*.test.*``,
    ``*.spec.*``): a directory target names no file.
    """
    spans = [m.group(2) for m in _FENCED.finditer(verification)]
    spans += _INLINE.findall(_FENCED.sub("", verification))
    named: list[str] = []
    for span in spans:
        for word in span.split():
            candidate = word.split("::", 1)[0].strip("\"'`,;()<>")
            if candidate.startswith("-") or "://" in candidate:
                continue
            candidate = candidate.removeprefix("./")
            if candidate and _TEST_NAME.match(candidate.rsplit("/", 1)[-1]) and candidate not in named:
                named.append(candidate)
    return named


def _read_test(root: Path, named: str) -> str | None:
    """The text of a named test file, or None when it is not a readable file inside ``root``."""
    path = Path(named)
    try:
        resolved = (path if path.is_absolute() else root / path).resolve()
        resolved.relative_to(root.resolve())
        return resolved.read_text(encoding="utf-8", errors="replace") if resolved.is_file() else None
    except (OSError, ValueError):  # ValueError: outside the repo root
        return None


def _names_key(text: str, key: str) -> bool:
    return key_pattern(key).search(text) is not None


def _call_arguments(text: str, opening: int) -> str:
    """The text between the parenthesis at ``opening`` and its match (to the end of ``text`` if unbalanced)."""
    depth = 0
    for index in range(opening, len(text)):
        if text[index] == "(":
            depth += 1
        elif text[index] == ")":
            depth -= 1
            if depth == 0:
                return text[opening + 1 : index]
    return text[opening + 1 :]


def _writes_both_trees(text: str) -> bool:
    """Two distinct ``*flagd_tree*`` calls, one naming ``"on"`` and another ``"off"`` (a ``def`` is no call)."""
    variants = [
        set(_VARIANT.findall(_call_arguments(text, call.end() - 1)))
        for call in _TREE_CALL.finditer(text)
        if not _DEF_KEYWORD.search(text[: call.start()].rstrip())
    ]
    on = {i for i, seen in enumerate(variants) if "on" in seen}
    off = {i for i, seen in enumerate(variants) if "off" in seen}
    return any(i != j for i in on for j in off)


def runs_both_states(text: str, key: str) -> bool:
    """True when the test text names ``key`` with the kit's helper or with two flagd trees (either shape)."""
    if not _names_key(text, key):
        return False
    return bool(_KIT_IMPORT.search(text) and _KIT_CALL.search(text)) or _writes_both_trees(text)


def judge_two_state(
    root: Path,
    rel: str,
    frontmatter: Mapping[str, Any],
    *,
    exemptions: Sequence[str],
    retired_gone: Collection[str] = (),
) -> list[Finding]:
    """The two-state-test findings for one story spec (Story 34.5, CAP-4's gate clause).

    Only a ``done`` spec with a complete ``flag:`` block is judged; a backlog spec has no test yet and an
    exempt one carries no flag. At most one finding, in this order: the Verification names no test file; a
    named path is not a readable file under the repo root; no named file runs the spec's key in both states.
    """
    if not _landed(frontmatter):
        return []
    if flag_rule.classify_frontmatter(frontmatter, exemptions).verdict != flag_rule.FLAG:
        return []
    keys = [key for key in _flag_keys(frontmatter) if key and key not in retired_gone]
    if not keys:
        return []
    station = station_of(rel)
    subject = subject_of(rel)
    try:
        spec_text = (root / rel).read_text(encoding="utf-8", errors="replace")
        if subject is not None and subject.record:  # what a build wrote beside the Story file judged
            spec_text += "\n" + (root / subject.record).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []  # the frontmatter was read a moment ago; a file that vanished is judged elsewhere

    named = _named_test_files(_verification_text(spec_text))
    findings: list[Finding] = []
    for key in keys:
        def finding(kind: str, message: str, *, key: str = key) -> Finding:
            return Finding(kind, FAIL, message, path=rel, station=station, key=key)

        if not named:
            findings.append(
                finding(
                    K_NO_TEST,
                    f"a `done` spec that declares flag `{key}` must name, in its `## Verification`, a test file that runs "
                    "both states (`test_*.py`, `*_test.py`, `*.test.*` or `*.spec.*` -- the testing kit's `flag_states`, "
                    "or two flagd trees); it names none",
                )
            )
            continue
        texts = {path: _read_test(root, path) for path in named}
        missing = [path for path, text in texts.items() if text is None]
        if missing:
            findings.append(
                finding(
                    K_TEST_MISSING,
                    f"the `## Verification` of a `done` spec that declares flag `{key}` names test file(s) that are not a "
                    f"readable file under the repo root: {', '.join(missing)}",
                )
            )
            continue
        if not any(runs_both_states(text or "", key) for text in texts.values()):
            findings.append(
                finding(
                    K_NOT_TWO_STATE,
                    f"no test file the `## Verification` names runs flag `{key}` in both states ({', '.join(named)}): each "
                    f"must name the key together with the testing kit's `{_KIT_HELPER}` "
                    '(`pyforge.testing_kit.flags`) or with two flagd trees, one `"on"` and one `"off"`',
                )
            )
    return findings


# --- the two modes --------------------------------------------------------------------------


@dataclass(frozen=True)
class Inputs:
    exemptions: tuple[str, ...]
    baseline: frozenset[str]
    rule_date: str | None
    tree: dict[str, Any]
    overlays: dict[str, Any]
    run_date: date
    #: Flag key its owning station retired -> that station's first retiring story spec (``retires-flag:``,
    #: Story 34.7). Another station's declaration is never here.
    retired: dict[str, str] = dataclass_field(default_factory=dict)
    #: Every declared ``retires-flag:`` key -> the first story spec declaring it, whoever it is (Story 34.7).
    declared: dict[str, str] = dataclass_field(default_factory=dict)
    #: The path of every subject of the planning store, listed once per run (doctor Story 83.6).
    subjects: tuple[str, ...] = ()
    retired_exemptions: tuple[str, ...] = ()
    kept_retired_exemptions: frozenset[str] = frozenset()

    @property
    def retired_gone(self) -> frozenset[str]:
        """The retired keys the tree no longer holds: a `done` spec naming one is the flag's history."""
        return frozenset(key for key in self.retired if key not in self.tree)

    @property
    def declared_gone(self) -> frozenset[str]:
        """Every declared key the tree no longer holds: the retired-read walk judges each one."""
        return frozenset(key for key in self.declared if key not in self.tree)


def load_inputs(root: Path, *, run_date: date | None = None) -> Inputs:
    """Roster, baseline, tree, overlays and the planning store's subjects, in that order; the first that cannot be
    read raises."""
    exemptions = flag_rule.load_exemptions(root)
    document = flag_rule.read_baseline(root)
    tree = load_tree(root)
    overlays = flag_rule.load_overlays(root)
    rule_date = document.get("rule_date")
    resolved_run = run_date if run_date is not None else date.today()
    listed = tuple(story_specs(root))
    retired, declared = retirement_declarations(root, tree, listed)
    return Inputs(
        exemptions,
        frozenset(document["specs"]),
        None if rule_date is None else str(rule_date),
        tree,
        overlays,
        resolved_run,
        retired,
        declared,
        listed,
        flag_rule.load_retired_exemptions(root),
        flag_rule.load_retired_exemption_stories(root),
    )


def judge_multi_key_and_retired(
    rel: str, frontmatter: Mapping[str, Any], inputs: Inputs
) -> list[Finding]:
    """Story 96.2: several keys when the switch is ON; a retired exemption only on a kept Story."""
    if not flag_rule.multi_key_flags_enabled(inputs.tree, inputs.overlays):
        keys = _flag_keys(frontmatter)
        if len(keys) > 1:
            return [
                Finding(
                    K_SEVERAL_KEYS,
                    FAIL,
                    "a Story declares one flag key while "
                    f"`{flag_rule.MULTI_KEY_FLAGS_FLAG}` is OFF; this block names {len(keys)}",
                    path=rel,
                    station=station_of(rel),
                )
            ]
        return []
    value = frontmatter.get("flag-exempt")
    if not isinstance(value, str) or value.strip() not in inputs.retired_exemptions:
        return []
    if rel in inputs.kept_retired_exemptions:
        return []
    return [
        Finding(
            K_EXEMPT_RETIRED,
            FAIL,
            f"a new Story may not take retired `flag-exempt: {value.strip()}`",
            path=rel,
            station=station_of(rel),
        )
    ]


def judge_one(
    root: Path,
    inputs: Inputs,
    rel: str,
    *,
    env_default_targets: frozenset[str],
) -> list[Finding]:
    frontmatter, why = read_story(root, rel)
    post_rule = flag_rule.is_post_rule(rel, baseline=inputs.baseline, repo_root=root)
    findings = judge_spec(
        rel,
        frontmatter,
        why,
        exemptions=inputs.exemptions,
        post_rule=post_rule,
        tree_keys=inputs.tree,
        retired_gone=inputs.retired_gone,
    )
    if frontmatter is not None:
        findings += judge_multi_key_and_retired(rel, frontmatter, inputs)
        findings += judge_spec_env_defaults(
            rel,
            frontmatter,
            inputs.tree,
            inputs.overlays,
            inputs.exemptions,
            env_default_targets=env_default_targets,
        )
        findings += judge_retirements(rel, frontmatter, inputs.tree)
    if post_rule and frontmatter is not None:
        findings += judge_two_state(
            root, rel, frontmatter, exemptions=inputs.exemptions, retired_gone=inputs.retired_gone
        )
    return findings


def judge_retired_reads(root: Path, inputs: Inputs, keys: Iterable[str]) -> list[Finding]:
    """One FAIL per (declared-retired key gone from the tree, reader file that still names it) -- Story 34.7.

    Every declared key the tree no longer holds is judged, whoever declared it: the check only ever adds a FAIL,
    so it needs no owner (a key with no station segment has none once it leaves the tree). A key still in the
    tree is judged as any tree key is. The retiring spec named is the owner's when there is one.
    """
    gone = sorted(set(keys) & inputs.declared_gone)
    findings: list[Finding] = []
    for key, files in sorted(reader_files(root, gone).items()):
        retiring = inputs.retired.get(key) or inputs.declared[key]
        for rel in files:
            findings.append(
                Finding(
                    K_RETIRED_STILL_READ,
                    FAIL,
                    f"flag key `{key}` is declared retired (`{RETIRES_FIELD}:` in {retiring}) and gone from "
                    f"{TREE_REL.as_posix()}, but {rel} still names it: a read of a missing key silently returns "
                    "its default, so remove the reader with the flag",
                    path=rel,
                    station=station_of(retiring),
                    key=key,
                )
            )
    return findings


def judge_tree(root: Path, inputs: Inputs) -> tuple[int, list[Finding]]:
    """(stories judged, findings) for every subject of the planning store and the tree."""
    specs = list(inputs.subjects)
    env_targets = env_default_judge_targets(root, inputs.exemptions, specs)
    findings = [f for rel in specs for f in judge_one(root, inputs, rel, env_default_targets=env_targets)]
    findings += judge_retired_reads(root, inputs, inputs.declared_gone)
    findings += judge_tree_metadata(inputs.tree, inputs.overlays, run_date=inputs.run_date)
    for key in orphan_keys(root, inputs.tree):
        findings.append(
            Finding(
                K_ORPHAN,
                FAIL,
                f"tree key `{key}` is read by no tracked file under {' or '.join(f'{r}/' for r in READER_ROOTS)} "
                "(the tree, tests, docs, fixtures and *.md do not count)",
                path=TREE_REL.as_posix(),
                key=key,
            )
        )
    findings.sort(key=lambda f: (f.severity != FAIL, f.kind, f.station, f.path, f.key))
    return len(specs), findings


def _resolve_spec(root: Path, raw: str) -> str:
    path = Path(raw)
    if not path.is_absolute() and not (root / path).is_file() and (Path.cwd() / path).is_file():
        path = Path.cwd() / path
    return flag_rule.repo_relative(path, root)


def _emit_json(payload: Mapping[str, Any]) -> None:
    print(json.dumps(payload, indent=2, sort_keys=False))


def run_spec(root: Path, raw: str, *, run_date: date | None = None) -> int:
    """Judge one story (its plan, or its story file); print one JSON object; exit 0 (pass, warn) / 1 (red) / 2
    (cannot judge)."""
    rel = _resolve_spec(root, raw)
    rule_date: str | None = None
    try:
        inputs = load_inputs(root, run_date=run_date)
        rule_date = inputs.rule_date
        if not (root / rel).is_file():
            raise flag_rule.FlagRuleError(f"cannot read {rel}: no such file")
        listed = list(inputs.subjects)
        if rel not in listed:
            raise flag_rule.FlagRuleError(
                f"{rel} is not a story of the planning store (an entry's build plan, or its story file while it "
                "has no plan; for a Story minted under BMAD v7, its Story file)"
            )
        env_targets = env_default_judge_targets(root, inputs.exemptions, listed)
        findings = judge_one(root, inputs, rel, env_default_targets=env_targets)
        # Story 34.7: a declaring spec is red while a reader still names a key it declared retired (tree mode reports the
        # same findings once, from the tree).
        frontmatter, _why = flag_rule.read_frontmatter(rel, repo_root=root)
        findings += judge_retired_reads(root, inputs, retired_by(frontmatter))
    except flag_rule.FlagRuleError as exc:
        _emit_json({"verdict": "unknown", "spec": rel, "rule_date": rule_date, "findings": [], "error": str(exc)})
        print(f"[flag-gate] unknown -- {exc}", file=sys.stderr)
        return 2
    verdict = _verdict(findings)
    _emit_json({"verdict": verdict, "spec": rel, "rule_date": rule_date, "findings": [f.as_dict() for f in findings]})
    return 1 if verdict == "red" else 0


def _print_tree_report(judged: int, findings: Sequence[Finding], rule_date: str | None, verbose: bool) -> None:
    fails = [f for f in findings if f.severity == FAIL]
    warns = [f for f in findings if f.severity == WARN]
    for f in fails:
        print(f"[flag-gate] fail -- {f.kind}: {f.path or f.key}: {f.message}")
    by_station: dict[str, list[Finding]] = {}
    for f in warns:
        by_station.setdefault(f.station or "(no project)", []).append(f)
    for station in sorted(by_station):
        group = by_station[station]
        print(
            f"[flag-gate] warn -- {station}: {len(group)} pre-rule `type: feature` spec(s) "
            "carry neither a flag block nor an exemption"
        )
        shown = group if verbose else group[:_WARN_LIST_LIMIT]
        for f in shown:
            print(f"    {f.path}")
        if len(shown) < len(group):
            print(f"    ... and {len(group) - len(shown)} more (-v lists them all)")
    state = "fail" if fails else "ok"
    print(
        f"[flag-gate] {state} -- {judged} story spec(s) judged (rule date {rule_date or 'unknown'}): "
        f"{len(fails)} fail, {len(warns)} warn"
    )


def run_tree(root: Path, *, as_json: bool, verbose: bool, run_date: date | None = None) -> int:
    try:
        inputs = load_inputs(root, run_date=run_date)
        judged, findings = judge_tree(root, inputs)
    except flag_rule.FlagRuleError as exc:
        if as_json:
            _emit_json({"verdict": "unknown", "rule_date": None, "findings": [], "error": str(exc)})
        print(f"[flag-gate] unknown -- {exc}", file=sys.stderr)
        return 2
    verdict = _verdict(findings)
    if as_json:
        _emit_json(
            {
                "verdict": verdict,
                "rule_date": inputs.rule_date,
                "specs_judged": judged,
                "findings": [f.as_dict() for f in findings],
            }
        )
    else:
        _print_tree_report(judged, findings, inputs.rule_date, verbose)
    return 1 if verdict == "red" else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python scripts/flag_gate_check.py",
        description="The flag gate (doctor Story 34.2, spec-feature-flag-governance CAP-2).",
    )
    parser.add_argument("--root", default=None, help="repo root to judge (default: the checkout this script lives in)")
    parser.add_argument(
        "--spec", default=None, help="judge one story (its plan, or its story file) and print one JSON object"
    )
    parser.add_argument("--json", action="store_true", help="tree mode: print one JSON object instead of text")
    parser.add_argument("-v", "--verbose", action="store_true", help="tree mode: list every pre-rule warning")
    parser.add_argument(
        "--run-date",
        default=None,
        metavar="YYYY-MM-DD",
        help="injectable run date for the 90-day clock (default: today)",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    try:
        from pyforge.core.gate_flags import skip_script_if_off
    except ImportError:
        skip_script_if_off = None  # type: ignore[assignment]
    if skip_script_if_off is not None:
        skipped = skip_script_if_off("flag_gate_check")
        if skipped is not None:
            return skipped
    root = Path(args.root).resolve() if args.root else _SCRIPTS_DIR.parent
    try:
        run_date = flag_rule.parse_run_date(args.run_date)
    except flag_rule.FlagRuleError as exc:
        print(f"[flag-gate] unknown -- {exc}", file=sys.stderr)
        if args.spec is not None or args.json:
            _emit_json({"verdict": "unknown", "rule_date": None, "findings": [], "error": str(exc)})
        return 2
    try:
        if args.spec is not None:
            return run_spec(root, args.spec, run_date=run_date)
        return run_tree(root, as_json=args.json, verbose=args.verbose, run_date=run_date)
    except Exception as exc:  # noqa: BLE001 -- a crash is unknown, never a false green or a false red
        message = f"the gate crashed: {exc.__class__.__name__}: {exc}"
        if args.spec is not None or args.json:
            _emit_json({"verdict": "unknown", "rule_date": None, "findings": [], "error": message})
        print(f"[flag-gate] unknown -- {message}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
