#!/usr/bin/env python3
"""The cutover's own checks and its Tier-3 copy (steward Story 165.9, STEWRD-CAP-199).

The move to BMAD v7 reaches ``main`` as one merge, and its way back is a revert of that merge. Neither a clone nor a
revert carries the gitignored Tier-3 folder of each station (``pyforge.core.planning_store.execution_dir``: the run
records, the deferred work and the feeds under ``implementation-artifacts``), so the runbook,
``docs/how-to/cut-over-to-bmad-v7.md``, copies them out before the merge and restores them on the way back. Four verbs:

``deps``
    Story 165.9's first step. Reads the Story's own entry in steward's ticket tree (its ``after`` list and its
    ``needs: <station>:<ref>`` notes, where ``<ref>`` may end in ``.*`` for a whole Epic) and every Story they name,
    and judges that each reads ``done``. Two Stories run after the merge, each as its own Story, and each is named
    with its gate (lead decision L1 of 2026-12-18; operator ruling 2026-12-07 (av)): marshal's Story 139.24, the one
    Dep that does not read ``done``, which is no finding while it stays so, and herald's Story 74.6, which is no Dep.
``copy``
    Copies each station's Tier-3 folder of the checkout ``--root`` into a dated directory, ``<into>/<date>/``,
    outside that checkout, this script's own and every other git work tree, writes ``MANIFEST.json`` there (each
    file's path, size and sha256), then verifies the copy against the source by file count and digest.
``verify``
    Verifies a copy against its manifest, and with ``--root`` the live Tier-3 folders against it too.
``restore``
    The way back. Verifies the copy, checks every live Tier-3 folder (a link is refused, and nothing has moved yet),
    moves each live Tier-3 folder aside into ``<copy>/displaced-<UTC time>/`` (so nothing written after the copy is
    lost), puts the copy in its place and verifies the result.

``copy`` and ``verify`` write nothing inside either checkout: a destination inside one, or inside any other git work
tree (a checkout or a worktree), is refused, and this script writes no bytecode. A symbolic link is copied as a link
and digested by its target; an empty folder is not counted.
A station whose Tier-3 folder is absent (a fresh clone) is recorded as absent and restored as absent.

Run it from a checkout that holds it (the execution branch's head before the merge, the merge commit after it: the
reverted tree no longer does), naming the primary checkout with ``--root``:

    pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py deps
    pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py copy --root <primary checkout>
    pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py verify --copy <dated dir> --root <primary checkout>
    pixi run -e pyforge-guild python scripts/bmad_v7_cutover.py restore --copy <dated dir> --root <primary checkout>

Exit 0: every Dep reads ``done`` but marshal's Story 139.24, which runs after the merge; the copy (or the restore)
matches by count and digest.
Exit 1: a Dep that does not read ``done``; a difference in count or digest, each named.
Exit 2: it cannot run (a root that is no git work tree, a destination inside any git work tree, a dated directory
that already holds files, a live Tier-3 folder that is a link, a manifest that is missing or does not parse, a
ticket the Story's entry names and the tree does not hold).
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True  # `copy` and `verify` write nothing inside a checkout, this script's own included

import argparse  # after the bytecode switch, so no import writes a cache
import datetime as dt
import hashlib
import json
import os
import shutil
import subprocess
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

# pyforge-core imports only the standard library, so the script loads it from its own tree (as
# scripts/v6_planning_path_check.py does): the resolver of the checkout that holds this script names the folders.
_CORE_SRC = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "shared"
    / "packages"
    / "pyforge-core"
    / "src"
)
if str(_CORE_SRC) not in sys.path:
    sys.path.insert(0, str(_CORE_SRC))

from pyforge.core import planning_store
from pyforge.core.roster import STATIONS
from pyforge.core.ticket_tree import TicketRow, TicketTreeError, read_statuses

DETECTOR = None  # an operator's tool the runbook names, never a gate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "MANIFEST.json"
MANIFEST_SCHEMA = 1
DEFAULT_INTO = Path.home() / "pyforge-tier3-copies"

EXIT_OK = 0
EXIT_DIFFERENCE = 1
EXIT_CANNOT_RUN = 2

#: Story 165.9, as steward's ticket tree names it.
STORY = ("steward", "165.9")

#: The two Stories that run after the merge, each with its gate (lead decision L1 of 2026-12-18; ruling (av)).
AFTER_THE_MERGE: dict[tuple[str, str], str] = {
    ("marshal", "139.24"): (
        "gated outside this repository on a released bmad-loop whose ticket mode marshal has verified against its "
        "harness range and which drives bmad-agent-dev (the un-park condition (1) of marshal's core/status.py); it "
        "runs after the merge as its own "
        "Story (lead decision L1, 2026-12-18)"
    ),
    ("herald", "74.6"): (
        "its own run after the merge (operator ruling 2026-12-07 (av): 'Own run after the merge (Recommended)'); "
        "no Dep of Story 165.9"
    ),
}


class CannotRun(Exception):
    """The script cannot judge (exit 2)."""


# -- deps ---------------------------------------------------------------------------------------------------------


def _rows(
    root: Path, station: str, cache: dict[str, list[TicketRow]]
) -> list[TicketRow]:
    if station not in cache:
        try:
            cache[station] = read_statuses(root, station)
        except (TicketTreeError, planning_store.PlanningStoreError) as exc:
            raise CannotRun(f"cannot read {station}'s ticket tree: {exc}") from exc
    return cache[station]


def _needs(notes: Iterable[str]) -> list[tuple[str, str]]:
    """``needs: <station>:<ref>`` notes as ``(station, ref)``; ``<ref>`` may end in ``.*``."""
    out: list[tuple[str, str]] = []
    for note in notes:
        head, _, rest = note.partition(":")
        if head.strip() != "needs":
            continue
        station, sep, ref = rest.strip().partition(":")
        if not sep or not station or not ref:
            raise CannotRun(
                f"Story {STORY[1]}'s note {note!r} names no <station>:<ref>"
            )
        out.append((station.strip(), ref.strip()))
    return out


def resolve_deps(
    root: Path, cache: dict[str, list[TicketRow]]
) -> list[tuple[str, TicketRow]]:
    """Each Story Story 165.9's entry names, as ``(station, row)``, in the order the entry names them."""
    station, ref = STORY
    me = next((row for row in _rows(root, station, cache) if row.ref == ref), None)
    if me is None:
        raise CannotRun(f"{station}'s ticket tree holds no Story {ref}")
    wanted = [(station, str(item)) for item in me.after] + _needs(me.notes)
    out: list[tuple[str, TicketRow]] = []
    for dep_station, dep_ref in wanted:
        rows = _rows(root, dep_station, cache)
        if dep_ref.endswith(".*"):
            epic = dep_ref[:-2] + "."
            hits = [row for row in rows if row.ref.startswith(epic)]
        else:
            hits = [row for row in rows if row.ref == dep_ref]
        if not hits:
            raise CannotRun(
                f"Story {ref} names {dep_station}:{dep_ref}, which {dep_station}'s ticket tree does not hold"
            )
        out.extend((dep_station, row) for row in hits)
    return out


def run_deps(root: Path) -> int:
    cache: dict[str, list[TicketRow]] = {}
    deps = resolve_deps(root, cache)
    missing = [
        (station, row)
        for station, row in deps
        if row.status != "done" and (station, row.ref) not in AFTER_THE_MERGE
    ]
    for (station, ref), gate in AFTER_THE_MERGE.items():
        row = next((r for r in _rows(root, station, cache) if r.ref == ref), None)
        if row is None:
            raise CannotRun(f"{station}'s ticket tree holds no Story {ref}")
        own = [note for note in row.notes if note.startswith("gated:")]
        print(
            f"after the merge: {station} {ref} ({row.status}): {gate}"
            + "".join(f"; its own note: {n}" for n in own)
        )
    for station, row in missing:
        print(f"{station} {row.ref}: {row.status}, not done: {row.title}")
    if missing:
        print(
            f"deps: {len(missing)} of {len(deps)} Stories Story {STORY[1]} names do not read done"
        )
        return EXIT_DIFFERENCE
    later = [
        f"{station} {row.ref}"
        for station, row in deps
        if row.status != "done" and (station, row.ref) in AFTER_THE_MERGE
    ]
    if not later:
        print(
            f"deps: ok, each of the {len(deps)} Stories Story {STORY[1]} names reads done"
        )
    else:
        print(
            f"deps: ok, {len(deps) - len(later)} of the {len(deps)} Stories Story {STORY[1]} names read done, "
            f"and {', '.join(later)} {'runs' if len(later) == 1 else 'run'} after the merge"
        )
    return EXIT_OK


# -- the copy -----------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class Entry:
    """One file of a Tier-3 folder: its path under the folder, its size and its digest."""

    path: str
    size: int
    sha256: str


def _digest_file(path: Path) -> tuple[int, str]:
    """A file's size and sha256; a link's target text and its digest, marked as a link."""
    if path.is_symlink():
        data = os.readlink(path).encode("utf-8", "surrogateescape")
        return len(data), "symlink:" + hashlib.sha256(data).hexdigest()
    if not path.is_file():
        raise CannotRun(
            f"{path} is neither a file nor a link; a Tier-3 folder holds no other kind"
        )
    h = hashlib.sha256()
    size = 0
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
            size += len(chunk)
    return size, h.hexdigest()


def scan_folder(folder: Path) -> dict[str, Entry] | None:
    """Every file under ``folder`` (links not followed), by its POSIX path under it; ``None`` when it is absent."""
    if not folder.exists():
        return None
    if not folder.is_dir():
        raise CannotRun(f"{folder} is not a folder")
    out: dict[str, Entry] = {}
    for dirpath, dirnames, filenames in os.walk(folder, followlinks=False):
        base = Path(dirpath)
        names = list(filenames) + [d for d in dirnames if (base / d).is_symlink()]
        for name in names:
            path = base / name
            rel = path.relative_to(folder).as_posix()
            size, digest = _digest_file(path)
            out[rel] = Entry(rel, size, digest)
    return out


def total_digest(entries: dict[str, Entry] | None) -> str | None:
    """One digest over every file's path and digest, in path order; ``None`` for an absent folder."""
    if entries is None:
        return None
    h = hashlib.sha256()
    for rel in sorted(entries):
        h.update(f"{rel}\0{entries[rel].sha256}\n".encode("utf-8", "surrogateescape"))
    return h.hexdigest()


def _folder_rel(root: Path, station: str) -> str:
    return planning_store.execution_dir(root, station).relative_to(root).as_posix()


def _git_toplevel(path: Path) -> Path:
    proc = subprocess.run(
        ["git", "-C", str(path), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise CannotRun(f"{path} is not a git work tree: {proc.stderr.strip()}")
    return Path(proc.stdout.strip()).resolve()


def _head(root: Path) -> str:
    proc = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _enclosing_work_tree(path: Path) -> Path | None:
    """The nearest folder at or above ``path`` that holds a ``.git`` (a folder, or a worktree's file), if any."""
    here = path
    while not here.exists() and here != here.parent:
        here = here.parent
    for folder in (here, *here.parents):
        marker = folder / ".git"
        if marker.exists() or marker.is_symlink():
            return folder
    return None


def _outside(dest: Path, checkouts: Sequence[Path]) -> None:
    """Refuse ``dest`` inside a named checkout or inside any other git work tree: a checkout, or a worktree."""
    for checkout in checkouts:
        if dest == checkout or dest.is_relative_to(checkout):
            raise CannotRun(
                f"{dest} is inside the checkout {checkout}; the copy goes outside every checkout"
            )
    other = _enclosing_work_tree(dest)
    if other is not None:
        raise CannotRun(
            f"{dest} is inside the git work tree {other}; the copy goes outside every checkout"
        )


def _copy_tree(src: Path, dst: Path) -> None:
    shutil.copytree(src, dst, symlinks=True, copy_function=_copy_file)


def _copy_file(src: str, dst: str) -> object:
    return shutil.copy2(src, dst)


def compare(
    want: dict[str, Entry] | None, have: dict[str, Entry] | None, where: str
) -> list[str]:
    """Each difference between two scans of one folder: presence, file count, a file missing or extra, a digest."""
    if want is None and have is None:
        return []
    if want is None:
        return [f"{where}: present, but absent where it was copied from"]
    if have is None:
        return [f"{where}: absent, but {len(want)} file(s) were copied"]
    problems: list[str] = []
    if len(want) != len(have):
        problems.append(f"{where}: {len(have)} file(s), not {len(want)}")
    problems += [f"{where}/{rel}: missing" for rel in sorted(want.keys() - have.keys())]
    problems += [
        f"{where}/{rel}: not in the copy's manifest"
        for rel in sorted(have.keys() - want.keys())
    ]
    problems += [
        f"{where}/{rel}: digest {have[rel].sha256[:12]} is not {want[rel].sha256[:12]}"
        for rel in sorted(want.keys() & have.keys())
        if want[rel].sha256 != have[rel].sha256
    ]
    return problems


def _manifest_entries(raw: object) -> dict[str, Entry] | None:
    if raw is None:
        return None
    if not isinstance(raw, list):
        raise CannotRun("the manifest's files is not a list")
    out: dict[str, Entry] = {}
    for item in raw:
        if not isinstance(item, dict) or not {"path", "size", "sha256"} <= item.keys():
            raise CannotRun(
                f"the manifest holds a file entry without path, size and sha256: {item!r}"
            )
        try:
            out[str(item["path"])] = Entry(
                str(item["path"]), int(item["size"]), str(item["sha256"])
            )
        except (TypeError, ValueError) as exc:
            raise CannotRun(
                f"the manifest holds a file entry whose size is no number: {item!r}"
            ) from exc
    return out


def read_manifest(copy: Path) -> dict[str, object]:
    path = copy / MANIFEST
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise CannotRun(f"{copy} holds no {MANIFEST}") from exc
    except (OSError, ValueError) as exc:
        raise CannotRun(f"{path} does not parse: {exc}") from exc
    if (
        not isinstance(data, dict)
        or data.get("schema") != MANIFEST_SCHEMA
        or not isinstance(data.get("folders"), dict)
    ):
        raise CannotRun(f"{path} is not a manifest of schema {MANIFEST_SCHEMA}")
    unknown = sorted(set(data["folders"]) - set(STATIONS))
    if unknown:
        raise CannotRun(f"{path} names folders of no station: {', '.join(unknown)}")
    bad = sorted(
        s
        for s, row in data["folders"].items()
        if not isinstance(row, dict) or not row.get("path")
    )
    if bad:
        raise CannotRun(f"{path} gives no folder path for {', '.join(bad)}")
    return data


def _folders(manifest: dict[str, object]) -> dict[str, dict[str, object]]:
    folders = manifest["folders"]
    assert isinstance(folders, dict)
    return folders


def check_copy(copy: Path, manifest: dict[str, object]) -> list[str]:
    """The copy against its own manifest, each station's folder by file count and digest."""
    problems: list[str] = []
    for station, row in sorted(_folders(manifest).items()):
        want = _manifest_entries(row.get("files"))
        have = scan_folder(copy / str(row["path"]))
        problems += compare(want, have, f"copy {row['path']}")
        if want is not None and row.get("digest") != total_digest(want):
            problems.append(
                f"copy {row['path']}: the manifest's digest does not match its files"
            )
    return problems


def check_live(root: Path, manifest: dict[str, object]) -> list[str]:
    """The live Tier-3 folders of ``root`` against the manifest."""
    problems: list[str] = []
    for station, row in sorted(_folders(manifest).items()):
        want = _manifest_entries(row.get("files"))
        have = scan_folder(planning_store.execution_dir(root, station))
        problems += compare(want, have, f"{root.name} {row['path']}")
    return problems


def run_copy(root: Path, into: Path, date: str) -> int:
    root = _git_toplevel(root)
    dest = (into / date).resolve()
    _outside(dest, (root, _git_toplevel(ROOT)))
    if dest.exists() and any(dest.iterdir()):
        raise CannotRun(
            f"{dest} already holds files; a copy is never written over another"
        )
    sources = {
        station: planning_store.execution_dir(root, station) for station in STATIONS
    }
    before = {station: scan_folder(folder) for station, folder in sources.items()}
    dest.mkdir(parents=True, exist_ok=True)
    folders: dict[str, dict[str, object]] = {}
    for station, folder in sources.items():
        rel = _folder_rel(root, station)
        entries = before[station]
        if entries is not None:
            _copy_tree(folder.resolve(), dest / rel)
        folders[station] = {
            "path": rel,
            "files": None
            if entries is None
            else [vars(entries[k]) for k in sorted(entries)],
            "count": None if entries is None else len(entries),
            "digest": total_digest(entries),
        }
    manifest: dict[str, object] = {
        "schema": MANIFEST_SCHEMA,
        "story": "steward 165.9",
        "date": date,
        "root": str(root),
        "head": _head(root),
        "folders": folders,
    }
    (dest / MANIFEST).write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    problems = check_copy(dest, manifest) + check_live(root, manifest)
    for station in STATIONS:
        row = folders[station]
        print(
            f"{row['path']}: {'absent' if row['count'] is None else str(row['count']) + ' file(s)'}"
        )
    return _report(problems, f"copy: {dest}")


def run_verify(copy: Path, root: Path | None) -> int:
    copy = copy.resolve()
    manifest = read_manifest(copy)
    problems = check_copy(copy, manifest)
    if root is not None:
        problems += check_live(_git_toplevel(root), manifest)
    return _report(problems, f"verify: {copy}")


def run_restore(copy: Path, root: Path) -> int:
    copy = copy.resolve()
    root = _git_toplevel(root)
    manifest = read_manifest(copy)
    problems = check_copy(copy, manifest)
    if problems:
        return _report(
            problems,
            f"restore: the copy {copy} does not match its manifest; nothing restored",
        )
    stations = sorted(_folders(manifest).items())
    # Every live folder first, so a refusal leaves everything as it was.
    for station, _row in stations:
        live = planning_store.execution_dir(root, station)
        if live.is_symlink():
            raise CannotRun(
                f"{live} is a link; restore into the checkout that holds the folder itself"
            )
    stamp = dt.datetime.now(dt.UTC).strftime("%Y%m%dT%H%M%SZ")
    displaced = copy / f"displaced-{stamp}"
    for station, row in stations:
        live = planning_store.execution_dir(root, station)
        rel = str(row["path"])
        if live.exists():
            target = displaced / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(live), str(target))
            print(f"{rel}: the live folder moved aside to {target}")
        if row.get("files") is not None:
            live.parent.mkdir(parents=True, exist_ok=True)
            _copy_tree(copy / rel, live)
            print(f"{rel}: restored from {copy}")
    return _report(check_live(root, manifest), f"restore: {root}")


def _report(problems: list[str], what: str) -> int:
    for problem in problems:
        print(problem)
    if problems:
        print(f"{what}: {len(problems)} difference(s) by file count or digest")
        return EXIT_DIFFERENCE
    print(f"{what}: ok, every folder matches by file count and digest")
    return EXIT_OK


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    sub = parser.add_subparsers(dest="verb", required=True)
    deps = sub.add_parser(
        "deps",
        help="judge that every Story Story 165.9 names reads done but marshal's 139.24, which runs after the merge",
    )
    deps.add_argument(
        "--root",
        type=Path,
        default=ROOT,
        help="the checkout whose ticket tree to read (default: this)",
    )
    copy = sub.add_parser(
        "copy", help="copy each Tier-3 folder to a dated directory and verify it"
    )
    copy.add_argument(
        "--root",
        type=Path,
        required=True,
        help="the checkout whose Tier-3 folders to copy",
    )
    copy.add_argument(
        "--into",
        type=Path,
        default=DEFAULT_INTO,
        help=f"the parent of the dated directory ({DEFAULT_INTO})",
    )
    copy.add_argument(
        "--date",
        default=dt.date.today().isoformat(),
        help="the dated directory's name (today)",
    )
    verify = sub.add_parser(
        "verify",
        help="verify a copy against its manifest, and the live folders with --root",
    )
    verify.add_argument(
        "--copy", type=Path, required=True, help="the dated directory a copy wrote"
    )
    verify.add_argument(
        "--root",
        type=Path,
        help="also verify this checkout's live Tier-3 folders against it",
    )
    restore = sub.add_parser(
        "restore", help="the way back: put a verified copy in place of the live folders"
    )
    restore.add_argument(
        "--copy", type=Path, required=True, help="the dated directory a copy wrote"
    )
    restore.add_argument(
        "--root",
        type=Path,
        required=True,
        help="the checkout whose Tier-3 folders to restore",
    )
    args = parser.parse_args(argv)
    try:
        if args.verb == "deps":
            return run_deps(args.root.resolve())
        if args.verb == "copy":
            return run_copy(args.root, args.into, args.date)
        if args.verb == "verify":
            return run_verify(args.copy, args.root)
        return run_restore(args.copy, args.root)
    except CannotRun as exc:
        print(f"bmad-v7-cutover {args.verb}: cannot run: {exc}", file=sys.stderr)
        return EXIT_CANNOT_RUN
    except OSError as exc:
        print(f"bmad-v7-cutover {args.verb}: cannot run: {exc}", file=sys.stderr)
        return EXIT_CANNOT_RUN


if __name__ == "__main__":
    sys.exit(main())
