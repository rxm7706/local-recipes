#!/usr/bin/env python3
"""Mutation-only residual: stamp the spec-surface drift baseline.

Story 6.9 ("the `scripts/` shims retire") ported this script's own
read-only VERDICT — coverage (every tracked file governed by a spec
surface or explicitly allowlisted) and drift (a governed file changed
without its spec's contract moving) — into
`pyforge.doctor.sources.chain::gather_spec_surface`
(`python -m pyforge.doctor.sources spec-surface`). That port is the one
place the verdict lives now; this file is NOT a detector any more (no
`DETECTOR = {...}` marker, and `scripts/detectors.py`'s AST scan correctly
no longer discovers it).

What survives here is the mutation the read-only source deliberately lacks
(Charter §6): merge the live state into the committed
`scripts/.spec-surface-baseline.json`, scoped to the Specs named, and
`--prune`.

Doctor Story 83.4 (DOCTOR-CAP-59, DOCTOR-CAP-88): after the move to BMAD v7
each Spec is folded into its initiative ticket, which keeps `surface` and
`surface-drift-exclude` as mappings by Spec slug. This script no longer
restates the source's reader: it imports it (`chain.spec_surface_state`,
through the store adapter), so the stamp and the verdict cannot read a
surface two ways. It therefore runs where `pyforge.doctor` imports (`pixi run
-e pyforge-guild python scripts/spec_surface_check.py ...`); the checkout's
own `pyforge-core` and `pyforge-doctor` sources are put first on `sys.path`.
A Spec is keyed `<initiative>/<spec slug>` (`doctor/pyforge-doctor`,
`marshal/pyforge-core`, `guild/pyforge-charter`), and `--spec`, `--accept`
and `--prune` take that key. Drift is reconciled by a `Surface reconcile`
line on the initiative's `.memlog.md` naming the Spec slug and the file's
full path (operator ruling 2026-12-07 (ak), "Line on the initiative memlog
(Recommended)"), and a scoped stamp appends that line itself, under the
baseline's lock, before it writes the baseline: one line per Spec stamped,
naming each path that differs from its baseline entry (a first stamp names
the count). When a memlog cannot be written, nothing is written, and the
memlogs this stamp already appended to are restored.

Story 12.5 closed the concurrent-stamp race (CAP-5's `DW-13-5-2`, recorded
in the atlas ledger as `DW-13-5-3`): the whole read-modify-write span now
holds an advisory flock on a sidecar `.spec-surface-baseline.json.lock`,
and the write itself is atomic (temp file + `os.replace`), so two
concurrent `--write-baseline` invocations serialize instead of silently
clobbering each other, and a concurrent reader never sees a torn baseline.
(A full, `--spec`-less stamp still deliberately replaces EVERY entry with
its own pre-lock live snapshot -- that is its documented accept-everything
semantics, unchanged by the serialization; only the scoped path reads and
merges.)

**What the lock does NOT span (DW-12-5-3).** `fcntl.flock` is per-inode, so
it serializes stamps against ONE baseline file. Two git worktrees of this
repo each hold their OWN `scripts/.spec-surface-baseline.json` at their own
inode, and a stamp in each one takes a different lock: both succeed, and the
two divergent files meet later as a git merge conflict, which no advisory
lock can prevent or detect. That is the documented boundary of this
serialization, not a gap in it -- resolve such a conflict by re-stamping the
specs each side reconciled, never by hand-merging the JSON.

**Refusals that leave the baseline byte-identical.** A corrupt committed
baseline is a diagnostic naming the file and the recovery path, exit 1,
never an `except -> {}` fallback that silently turns a scoped stamp into a
full one (DW-FU-12-5). A `--spec`-less full stamp that discovers zero Specs
over a non-empty baseline refuses rather than wiping it (DW-FU-12-5-2). A
spec whose surface declares nothing readable is never stamped, scoped or
not (DW-FU-6-6-9).

Marshal Story 82.3 (DW-9-1-1): a SCOPED stamp does not accept a path
nobody narrated. A path that differs from the Spec's baseline entry
(changed, added or removed) is reconciled only when it is named with
`--accept PATH`, or the Spec's contract moved since the baseline AND one of
its `Surface reconcile` lines names the path (the rule `gather_spec_surface`
reads as clean). Any other differing path refuses the whole stamp -- exit 1,
nothing written, every path listed with the explicit form that accepts it.
A spec with no usable baseline entry stamps as before, and the unscoped
`--write-baseline` is unchanged (it appends no line). The names
`REPO_ROOT`, `_live_state`, `_read_baseline` and `_unreconciled_paths` are
loaded by marshal's landing (`pyforge.marshal.dispatch_land`) and keep their
shapes.

Doctor Story 58.3 (CAP-59, the `--prune` clause): `--prune` removes, under
the same lock, the baseline entries whose initiative or Spec slug is gone:
every key an initiative ticket names stays, readable surface or not, and so
does every key of an initiative whose ticket cannot be read. The prune
removes keys only, prints each, and writes nothing when there is nothing to
remove. Zero discovered Specs over a non-empty baseline refuses (exit 1,
baseline untouched), as the full stamp does. `--prune` is exclusive with
`--write-baseline`, `--spec`, `--accept` and `--reason` (exit 2).

Usage (no pixi task -- the `spec-surface-check` pixi task runs the verdict,
which does not understand these flags):
        pixi run -e pyforge-guild python scripts/spec_surface_check.py --write-baseline --spec INITIATIVE/SLUG [--accept PATH ...] [--reason TEXT]
        pixi run -e pyforge-guild python scripts/spec_surface_check.py --prune
Verdict (coverage/drift/blindness):
        pixi run -e pyforge-guild spec-surface-check
        python -m pyforge.doctor.sources spec-surface
"""
from __future__ import annotations

import argparse
import fcntl
import importlib.util
import json
import os
import sys
from contextlib import contextmanager
from datetime import date
from pathlib import Path
from types import ModuleType

# Explicit opt-out: this file still matches detectors.py's `*_check.py` glob
# by name (kept for doc/CLI continuity), but Story 6.9 reduced it to a
# mutation-only residual -- it is not a detector and must not trip the
# registry's "looks like one but declares nothing" gap.
DETECTOR = None

REPO_ROOT = Path(__file__).resolve().parent.parent
BASELINE = REPO_ROOT / "scripts" / ".spec-surface-baseline.json"

#: The checkout's own sources of the reader this stamp shares with the verdict (doctor Story 83.4).
for _package in ("pyforge-core", "pyforge-doctor"):
    _source = str(REPO_ROOT / "src" / "shared" / "packages" / _package / "src")
    if _source not in sys.path:
        sys.path.insert(0, _source)
try:
    from pyforge.doctor.sources import chain, store
except ImportError as _exc:  # PyYAML or a sibling library missing: a bare interpreter
    chain = store = None  # type: ignore[assignment]
    _IMPORT_ERROR: ImportError | None = _exc
else:
    _IMPORT_ERROR = None

#: Why a scoped stamp appends its line, when `--reason` gives none.
_DEFAULT_REASON = "a scoped stamp accepts the governed files that differ from the baseline as reconciled"
_FIRST_REASON = "first stamp of this Spec's surface"


def _live(unevaluable: dict[str, str] | None = None) -> tuple[dict[str, dict], dict[str, dict]]:
    """(each readable Spec's parsed surface, each stampable Spec's CURRENT `{memlog, files}` entry), from the
    verdict's own reader (`chain.spec_surface_state`). A Spec, or an initiative, whose surface or contract cannot be
    read is recorded in `unevaluable` (when a dict is passed) and left OUT of the current state, so it can never be
    stamped: a baseline written from a surface nobody could read would record "this spec governs nothing" as a
    reconciled fact. `main()` refuses on any such key in scope."""
    specs, current, dark = chain.spec_surface_state(REPO_ROOT)
    if unevaluable is not None:
        unevaluable.update(dark)
    return specs, current


def _live_state(unevaluable: dict[str, str] | None = None) -> dict[str, dict]:
    """Every stampable Spec's CURRENT `{memlog, files}` baseline entry (`_live`'s second half); marshal's landing reads
    it by this name."""
    return _live(unevaluable)[1]


def _discover() -> tuple[set[str], set[str]]:
    """(every key an initiative ticket names, the initiatives whose ticket cannot be read): what `--prune` keeps. A tree
    with no planning store discovers nothing."""
    try:
        keys, dark = chain.spec_surface_keys(REPO_ROOT)
    except store.StoreUnavailable:
        return set(), set()
    return set(keys), set(dark)


class BaselineCorrupt(Exception):
    """The committed baseline exists but is not the `{name: entry}` JSON
    object every read path assumes (DW-FU-12-5).

    Deliberately NOT an `except -> {}` fallback. Collapsing a corrupt
    baseline to `{}` makes a scoped stamp's merge start from nothing, so the
    one spec named is written and EVERY other spec's entry is dropped -- the
    stamp silently becomes the full, accept-everything stamp it exists to
    avoid, at exit 0. The message names the file and the recovery path
    instead, and nothing is written."""


def _read_baseline() -> dict:
    """The committed baseline, `{}` only when the file genuinely does not
    exist. Raises `BaselineCorrupt` when it exists and cannot be read as a
    JSON object (DW-FU-12-5) -- `main()` turns that into a diagnostic and a
    non-zero exit, never a silent empty merge base."""
    if not BASELINE.exists():
        return {}
    try:
        data = json.loads(BASELINE.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise BaselineCorrupt(
            f"{BASELINE.relative_to(REPO_ROOT)} exists but could not be read as "
            f"JSON ({exc.__class__.__name__}: {exc}); nothing written. Recover it "
            f"from git (`git checkout -- {BASELINE.relative_to(REPO_ROOT)}`), then "
            f"re-stamp the spec you reconciled with --write-baseline --spec NAME"
        ) from exc
    if not isinstance(data, dict):
        raise BaselineCorrupt(
            f"{BASELINE.relative_to(REPO_ROOT)} holds a JSON "
            f"{type(data).__name__}, not the expected object of "
            f"{{spec: {{memlog, files}}}} entries; nothing written. Recover it "
            f"from git (`git checkout -- {BASELINE.relative_to(REPO_ROOT)}`), then "
            f"re-stamp the spec you reconciled with --write-baseline --spec NAME"
        )
    return data


@contextmanager
def _baseline_lock():
    # Lock the SIDECAR, never the baseline itself -- `_write_baseline`'s
    # os.replace swaps the baseline's inode, so a lock held on the baseline
    # would not exclude the next locker. Holding an advisory flock across the
    # whole read -> merge -> write span closes the DW-13-5-2/DW-13-5-3
    # lost-write race. No timeout, no staleness detection, no retry, and this
    # script's lockfile is never unlinked (an unlink while others wait would
    # recreate the race), written inline here (the script once had to stay stdlib-only; it now imports the
    # source's reader and needs PyYAML, doctor Story 83.4).
    # Marshal's primitive (fs_local.acquire_advisory_lock) differs: its release
    # unlinks its sidecar while it still holds the lock, then unlocks and
    # closes, and its acquire re-checks the inode and retries (Story 136.7).
    # Path resolved here at call time so the sidecar always
    # sits beside whatever BASELINE currently points at (the test harness
    # repoints REPO_ROOT in a patched copy of this script, which moves
    # BASELINE and the sidecar together).
    fd = os.open(BASELINE.with_name(BASELINE.name + ".lock"),
                 os.O_CREAT | os.O_RDWR, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        os.close(fd)  # closing the fd releases the flock


def _write_baseline(merged: dict) -> None:
    # Atomic: sibling temp file + os.replace, so the read-only Doctor
    # detector never sees a torn baseline. The fixed .tmp name is safe
    # because it is only ever written under _baseline_lock().
    # os.replace gives atomic VISIBILITY, not durability: on a delayed-
    # allocation filesystem a crash between the write and the writeback can
    # publish a zero-length baseline, which reads as "every spec ungoverned"
    # -- the exact silent-governance-loss this file exists to prevent. fsync
    # the temp before the rename (Story 41.1).
    tmp = BASELINE.with_name(BASELINE.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(merged, indent=1, sort_keys=True) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, BASELINE)


class StampAborted(Exception):
    """A stamp (or a prune) refused for a reason that needs no per-path
    rendering -- its `str()` IS the stderr text. Raised inside the locked
    section, before any write, so the baseline is left byte-identical."""


class StampRefused(Exception):
    """A scoped stamp found paths that differ from a spec's baseline entry and
    are not reconciled (Story 82.3). Raised inside the locked section, before
    any write, so the baseline is left byte-identical."""

    def __init__(self, refusals: list[tuple[str, str, str]]) -> None:
        super().__init__(f"{len(refusals)} unreconciled path(s)")
        self.refusals = refusals

    def render(self) -> str:
        """The stderr text: one `NAME: PATH (what)` line per path, then, per
        spec, the explicit command that accepts exactly those paths."""
        by_name: dict[str, list[str]] = {}
        lines = [
            ("refusing to stamp: these path(s) differ from the spec's baseline "
             "and no Surface reconcile line naming the Spec names them (the "
             "Spec's lines on its initiative's memlog must move AND name the path):")
        ]
        for name, path, what in self.refusals:
            lines.append(f"  {name}: {path} ({what})")
            by_name.setdefault(name, []).append(path)
        lines.append("name them on the initiative's memlog, or accept the path(s) explicitly:")
        for name, paths in by_name.items():
            accepts = " ".join(f"--accept {path}" for path in paths)
            lines.append(
                f"  python scripts/spec_surface_check.py --write-baseline --spec {name} {accepts}"
            )
        lines.append("baseline untouched")
        return "\n".join(lines)


def _spec_lines(name: str) -> tuple[str, ...]:
    """The `Surface reconcile` lines of Spec NAME (`<initiative>/<slug>`) on its initiative's memlog -- what
    `gather_spec_surface` tests a path's mention against; an absent or unreadable memlog has none.

    Story 95.1: a reader of a memlog merges every per-Story bookkeeping file with that memlog, so a
    `Surface reconcile` that lives only in ``story-<slug>-bookkeeping.md`` still names its path."""
    initiative, _, slug = name.partition("/")
    try:
        memlog = store.initiative_memlog(REPO_ROOT, initiative)
        from pyforge.doctor.memlog_bookkeeping import read_memlog

        text = read_memlog(memlog)
    except (OSError, ValueError, ImportError, store.StoreUnavailable):
        return ()
    return chain.reconcile_lines(text, initiative, slug)


def _differing_paths(base: dict, cur: dict) -> list[tuple[str, str]]:
    """`(path, changed|added|removed)` for every path where a live entry `cur` differs from its baseline entry
    `base`."""
    base_files = base.get("files") if isinstance(base.get("files"), dict) else {}
    out: list[tuple[str, str]] = []
    for path in sorted(set(base_files) | set(cur["files"])):
        old, new = base_files.get(path), cur["files"].get(path)
        if old != new:
            out.append((path, "changed" if old and new else ("added" if new else "removed")))
    return out


def _unreconciled_paths(name: str, base: dict, cur: dict,
                        accept: frozenset[str]) -> list[tuple[str, str]]:
    """`(path, changed|added|removed)` for every path where spec NAME's live
    state differs from its baseline entry `base` and nothing reconciles it:
    not `--accept`ed, and not (contract hash moved since the baseline AND one
    of the Spec's `Surface reconcile` lines names the path) -- the same
    clean-pass bar `gather_spec_surface` applies, so "moved but silent" and
    "names it but did not move" both stay unreconciled."""
    moved = base["memlog"] != cur["memlog"]
    named = _spec_lines(name) if moved else ()
    return [
        (path, what) for path, what in _differing_paths(base, cur)
        if path not in accept and not (moved and any(chain.line_names_path(line, path) for line in named))
    ]


def _usable(entry: object) -> bool:
    return isinstance(entry, dict) and isinstance(entry.get("memlog"), str)


def _load_memlog_script() -> ModuleType | None:
    """The checkout's ``scripts/memlog.py``, or ``None`` when it cannot be loaded."""
    path = Path(__file__).resolve().parent / "memlog.py"
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("_spec_surface_memlog", path)
    if spec is None or spec.loader is None:
        return None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def _stamp_write_target(memlog: Path) -> Path:
    """Where a stamp's ``Surface reconcile`` line lands: the per-Story file while parallel planning is on
    and this branch names one Story, else the shared memlog."""
    try:
        from pyforge.doctor.memlog_bookkeeping import bookkeeping_write_path
        from pyforge.doctor.parallel_planning import parallel_planning_enabled
    except ImportError:
        return memlog
    if not parallel_planning_enabled():
        return memlog
    script = _load_memlog_script()
    if script is None:
        return memlog
    story = script._changed_story_file(memlog)
    if story is None:
        return memlog
    return bookkeeping_write_path(memlog, story)


def _append_one_line(path: Path, line: str) -> None:
    prior = path.read_bytes() if path.exists() else b""
    gap = "" if not prior or prior.endswith(b"\n") else "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(gap + line + "\n")


def _append_lines(lines: dict[Path, list[str]]) -> dict[Path, bytes | None]:
    """Append each memlog's lines, and return what each written file held before (`None`: it was absent), for
    `_restore`. On a write that fails, restore those already written and raise `StampAborted`: nothing is written.

    Story 95.1: WHILE ``pyforge.doctor.parallel_planning`` is on, the line goes to the Story's bookkeeping file
    when this branch names one Story, the same write other bookkeeping uses."""
    before: dict[Path, bytes | None] = {}
    written = Path()
    try:
        for memlog, new in lines.items():
            target = _stamp_write_target(memlog)
            for line in new:
                written = target
                if written not in before:
                    before[written] = written.read_bytes() if written.exists() else None
                _append_one_line(written, line)
    except OSError as exc:
        _restore(before)
        raise StampAborted(
            f"refusing to stamp: {written} cannot be written ({exc.__class__.__name__}: {exc}), so the "
            f"`{chain.SURFACE_RECONCILE}` line the stamp records first cannot be appended.\n"
            f"memlogs and baseline untouched"
        ) from exc
    return before


def _restore(before: dict[Path, bytes | None]) -> None:
    for memlog, text in before.items():
        try:
            if text is None:
                memlog.unlink(missing_ok=True)
            else:
                memlog.write_bytes(text)
        except OSError:
            pass  # the write that failed is the one reported; a memlog that will not take its bytes back stays so


def _stamp_baseline(spec_names: list[str] | None, current: dict[str, dict],
                    accept: frozenset[str] = frozenset(),
                    specs: dict[str, dict] | None = None,
                    reason: str | None = None,
                    today: date | None = None) -> str:
    """The locked critical section: read -> merge -> write, fully serialized
    against every other concurrent stamp. Returns the scope message. A scoped
    stamp raises `StampRefused` (nothing written) when a named spec has a
    differing path that is neither `accept`ed nor named by one of its
    `Surface reconcile` lines. Given each named Spec's parsed surface
    (`specs`), a scoped stamp then appends one `Surface reconcile` line per
    Spec to its initiative's memlog, naming the paths that differ from its
    baseline entry (doctor Story 83.4), records each Spec's contract as it
    reads after that line, and writes the baseline; a stamp with nothing to
    record appends nothing."""
    with _baseline_lock():
        # S-13.1 -- SCOPED stamping. Stamping every spec in one write made the
        # sanctioned fix for a single `[no-baseline]` unusable: it necessarily
        # accepted every OTHER spec's pending drift as correct, so the honest
        # move was to leave the finding standing. With --spec, one spec
        # reconciles in isolation.
        before: dict[Path, bytes | None] = {}
        if spec_names:
            # MERGE, never rewrite: building from `current` alone would
            # silently drop every spec this invocation did not name.
            merged = _read_baseline()
            names = sorted(set(spec_names))
            # Story 82.3 (DW-9-1-1): check EVERY named spec before writing
            # any, so one refusal stamps none. A spec with no usable baseline
            # entry has no per-path diff to judge and stamps as before.
            refusals: list[tuple[str, str, str]] = []
            for name in names:
                base = merged.get(name)
                if _usable(base):
                    refusals.extend((name, path, what) for path, what
                                    in _unreconciled_paths(name, base, current[name], accept))
            if refusals:
                raise StampRefused(refusals)
            if specs is not None:
                lines: dict[Path, list[str]] = {}
                day = today or date.today()
                for name in names:
                    spec, base = specs[name], merged.get(name)
                    if _usable(base):
                        paths = [path for path, _ in _differing_paths(base, current[name])]
                        if not paths:
                            continue
                        why = reason or _DEFAULT_REASON
                    else:
                        paths = []
                        count = f"{len(current[name]['files'])} governed file(s)"
                        # Doctor Story 84.5: a reason is said beside the count on a first stamp, never instead of it.
                        why = f"{reason} ({count})" if reason else f"{_FIRST_REASON}: {count}"
                    lines.setdefault(spec["memlog"], []).append(
                        chain.reconcile_line(spec["initiative"], spec["slug"], paths, today=day, reason=why))
                before = _append_lines(lines)
                for name in names:
                    current[name] = {**current[name], "memlog": chain.contract_hash(REPO_ROOT, specs[name])}
            for name in names:
                merged[name] = current[name]
            scope = f"{len(names)} spec(s): {', '.join(names)}"
        else:
            # DW-FU-12-5-2: a full stamp replaces the WHOLE baseline with its
            # own live snapshot. Discovery returning zero Specs over a
            # non-empty committed baseline is never a real "the repo governs
            # nothing now" -- it is a run from the wrong directory, a tree with
            # no planning store, or an unreadable store -- and the write would
            # have wiped the baseline to `{}` at exit 0, turning every governed
            # file in the fleet into `no-baseline`. Read the committed baseline
            # first so a corrupt file refuses before any write (Story 41.1
            # landing review), not only on the zero-spec path.
            prior = _read_baseline()
            if not current and prior:
                raise StampAborted(
                    "refusing to stamp: discovery found zero Specs, but the "
                    f"committed {BASELINE.relative_to(REPO_ROOT)} is not empty — "
                    "writing would wipe every entry. Run this from the repository "
                    "root and check that the planning store's initiative tickets "
                    "are readable.\nbaseline untouched"
                )
            merged = current
            scope = f"{len(current)} spec(s) — ALL (accepts every spec's pending drift)"
        try:
            _write_baseline(merged)
        except OSError as exc:
            _restore(before)
            raise StampAborted(
                f"refusing to stamp: {BASELINE.relative_to(REPO_ROOT)} cannot be written "
                f"({exc.__class__.__name__}: {exc}); the memlog lines this stamp appended are removed again"
            ) from exc
    return scope


def _prune_baseline(live: set[str], dark: frozenset[str] | set[str] = frozenset()) -> list[str]:
    """The prune's locked critical section (Story 58.3): read -> drop every
    key whose initiative or Spec slug is gone -> write, serialized against
    every stamp. `live` is every key an initiative ticket names; a key of an
    initiative in `dark` (its ticket cannot be read) is kept, since its slugs
    are unknown. Returns the removed keys, sorted. Keys only: a live key's
    entry is carried over as read, never recomputed. Nothing to remove writes
    nothing. Raises `StampAborted` (nothing written) when discovery found no
    Spec and no initiative it could not read, over a non-empty baseline, and
    `BaselineCorrupt` from the read."""
    with _baseline_lock():
        prior = _read_baseline()
        if not live and not dark and prior:
            raise StampAborted(
                "refusing to prune: discovery found zero Specs, but the "
                f"committed {BASELINE.relative_to(REPO_ROOT)} is not empty — "
                "pruning would remove every entry. Run this from the repository "
                "root and check that the planning store's initiative tickets "
                "are readable.\nbaseline untouched"
            )
        removed = sorted(name for name in prior
                         if name not in live and name.partition("/")[0] not in dark)
        if removed:
            _write_baseline({name: entry for name, entry in prior.items() if name not in removed})
    return removed


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write-baseline", action="store_true",
                    help="stamp the drift baseline after a spec reconciliation")
    ap.add_argument("--spec", action="append", metavar="INITIATIVE/SLUG", default=None,
                    help=("limit --write-baseline to this spec, keyed by its initiative and "
                          "Spec slug, as doctor/pyforge-doctor (repeatable). WITHOUT it the "
                          "stamp covers EVERY spec, which accepts every other spec's pending "
                          "drift as correct."))
    ap.add_argument("--accept", action="append", metavar="PATH", default=None,
                    help=("with --spec: accept this drifted path as reconciled although no "
                          "Surface reconcile line names it (repeatable); the stamp's own line "
                          "then names it. A scoped stamp otherwise refuses any path that differs "
                          "from its baseline and is not named on the initiative's memlog."))
    ap.add_argument("--reason", metavar="TEXT", default=None,
                    help="with --spec: why, in the Surface reconcile line the stamp appends")
    ap.add_argument("--prune", action="store_true",
                    help=("remove the baseline entries whose initiative or Spec slug is gone, "
                          "and print each one; never edits a live Spec's entry. Exclusive with "
                          "--write-baseline, --spec, --accept and --reason."))
    args = ap.parse_args()

    if args.prune and (args.write_baseline or args.spec or args.accept or args.reason):
        ap.error("--prune is exclusive with --write-baseline, --spec, --accept and --reason: "
                 "it only removes the entries whose initiative or Spec slug is gone")
    if args.spec and not args.write_baseline:
        ap.error("--spec only makes sense with --write-baseline")
    if args.accept and not args.write_baseline:
        ap.error("--accept only makes sense with --write-baseline")
    if args.accept and not args.spec:
        ap.error("--accept only makes sense with --spec (an unscoped stamp "
                 "already accepts every path)")
    if args.reason and not args.spec:
        ap.error("--reason only makes sense with --spec (an unscoped stamp appends no line)")
    if _IMPORT_ERROR is not None:
        print(f"pyforge.doctor cannot be imported here ({_IMPORT_ERROR}); run this under "
              "`pixi run -e pyforge-guild python scripts/spec_surface_check.py ...`. Nothing written.",
              file=sys.stderr)
        return 2

    if args.prune:
        try:
            removed = _prune_baseline(*_discover())
        except (StampAborted, BaselineCorrupt) as aborted:
            print(str(aborted), file=sys.stderr)
            return 1
        rel = BASELINE.relative_to(REPO_ROOT)
        if not removed:
            print(f"prune: nothing to remove from {rel}")
            return 0
        print(f"prune: removed {len(removed)} "
              f"entr{'y' if len(removed) == 1 else 'ies'} from {rel}:")
        for name in removed:
            print(f"  - {name}")
        return 0

    if not args.write_baseline:
        print(
            "this script no longer computes the coverage/drift verdict -- run "
            "`python -m pyforge.doctor.sources spec-surface` for that. Pass "
            "--write-baseline [--spec INITIATIVE/SLUG ...] to stamp the baseline after a "
            "spec reconciliation, or --prune to remove the entries of Specs "
            "that no longer exist.",
            file=sys.stderr,
        )
        return 2

    # Story 94.1 (DOCTOR-CAP-122): WHILE narrowed_docs_checks is on, the stamp writes nothing.
    # WHILE it is off, or the flag cannot be read, the stamp still runs (the story fallback).
    try:
        from pyforge.doctor.narrowed_docs_checks import narrowed_docs_checks_enabled
    except ImportError:
        narrowed_on = False
    else:
        narrowed_on = narrowed_docs_checks_enabled()
    if narrowed_on:
        print(
            "spec-surface stamp skipped: pyforge.doctor.narrowed_docs_checks is on; "
            "baseline untouched",
            file=sys.stderr,
        )
        return 0

    # Expensive live-state walk and arg validation stay OUTSIDE the lock --
    # they read the working tree and the spec set, never the baseline.
    unevaluable: dict[str, str] = {}
    try:
        specs, current = _live(unevaluable)
    except chain.CliBridgeError as exc:
        print(f"refusing to stamp: {exc}\nbaseline untouched", file=sys.stderr)
        return 2

    if args.spec:
        named = set(args.spec)
        dark = sorted(name for name in unevaluable
                      if name in named or any(n.partition("/")[0] == name for n in named))
        if dark:
            print("refusing to stamp: these spec(s) declare a surface nothing "
                  "could be read from, so what they govern is unknown:",
                  file=sys.stderr)
            for name in dark:
                print(f"  {name}: {unevaluable[name]}", file=sys.stderr)
            print("baseline untouched", file=sys.stderr)
            return 2
        unknown = sorted(named - set(current))
        if unknown:
            print(f"unknown spec(s): {', '.join(unknown)}\n"
                  f"known: {', '.join(sorted(current))}", file=sys.stderr)
            return 2
    elif unevaluable:
        # An unscoped stamp writes EVERY entry, so one dark surface would be
        # stamped as "governs nothing" along with the rest.
        print("refusing to stamp every spec: these spec(s) declare a surface "
              "nothing could be read from, so what they govern is unknown:",
              file=sys.stderr)
        for name in sorted(unevaluable):
            print(f"  {name}: {unevaluable[name]}", file=sys.stderr)
        print("fix the surface, or stamp the unaffected specs individually "
              "with --spec INITIATIVE/SLUG\nbaseline untouched", file=sys.stderr)
        return 2

    accept = frozenset(os.path.normpath(p) for p in args.accept or ())
    try:
        scope = _stamp_baseline(args.spec, current, accept,
                                specs=specs if args.spec else None, reason=args.reason)
    except StampRefused as refused:
        print(refused.render(), file=sys.stderr)
        return 1
    except (StampAborted, BaselineCorrupt) as aborted:
        print(str(aborted), file=sys.stderr)
        return 1
    print(f"baseline stamped: {BASELINE.relative_to(REPO_ROOT)} — {scope}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
