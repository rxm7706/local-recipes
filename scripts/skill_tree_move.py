"""Make ``.agents/skills/`` the one real skill tree (steward Story 164.9, STEWRD-CAP-191; operator ruling
2026-12-07 (bd): 'One real tree for everything').

Every real entry of ``.claude/skills/`` (a folder or a file the estate writes there) moves, by one ``git mv``, to
``.agents/skills/`` under the same name, its bytes and its own links untouched. An older link under ``.agents/skills/``
that points back into the entry it replaces is removed first. Then ``.claude/skills/<name>`` becomes a relative link,
``../../.agents/skills/<name>``, for every moved entry, and ``.devin/skills/<name>`` the same for every moved entry that
is a skill (it holds a top-level ``SKILL.md``). Everything is staged; nothing is committed.

Each moved entry is hashed before and after, every file by its bytes and executable bit and every link by its target's
text, without following a link; the move is held to both, and to the same hash read through the new
``.claude/skills/`` link.

It refuses, exit 2 with nothing changed, when an entry to move is untracked, when the three skill folders hold
uncommitted changes, when ``.agents/skills/`` already holds a real entry of the same name, or when ``.devin/skills/``
holds an entry of the same name that is not the link it would write. A second run on the moved tree finds nothing to
move and changes nothing.

``scripts/skill_lock_check.py`` holds the tree this leaves. Exit 0 moved or nothing to move, 1 a hash differs after
the move, 2 refused or cannot run.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

CANONICAL = ".agents/skills"
CLAUDE = ".claude/skills"
DEVIN = ".devin/skills"
FOLDERS = (CANONICAL, CLAUDE, DEVIN)


class Refused(Exception):
    """The tree cannot be moved as it stands; nothing was changed."""


def _git(root: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    if done.returncode != 0:
        raise Refused(
            f"git {' '.join(args)} failed: {done.stderr.strip() or done.stdout.strip()}"
        )
    return done.stdout


def _link_target(name: str) -> str:
    return f"../../{CANONICAL}/{name}"


def digest(path: Path) -> dict[str, str]:
    """Every file and link of an entry, without following a link: a file by its bytes and executable bit, a link by
    its target's text. Keys are paths relative to the entry (``.`` for an entry that is itself a file)."""
    if path.is_symlink():
        return {".": "link:" + os.readlink(path)}
    if path.is_file():
        return {".": _file_digest(path)}
    out: dict[str, str] = {}
    for top, dirs, files in os.walk(path, followlinks=False):
        here = Path(top)
        for name in files + [d for d in dirs if (here / d).is_symlink()]:
            full = here / name
            rel = full.relative_to(path).as_posix()
            out[rel] = (
                "link:" + os.readlink(full) if full.is_symlink() else _file_digest(full)
            )
    return out


def _file_digest(path: Path) -> str:
    executable = bool(path.stat().st_mode & stat.S_IXUSR)
    return hashlib.sha256(path.read_bytes()).hexdigest() + (":x" if executable else "")


def _movers(root: Path) -> list[str]:
    base = root / CLAUDE
    if not base.is_dir():
        return []
    return sorted(entry.name for entry in os.scandir(base) if not entry.is_symlink())


def _is_old_link(root: Path, name: str) -> bool:
    """A link under ``.agents/skills/`` whose target lies in the ``.claude/skills/`` entry of its own name."""
    link = root / CANONICAL / name
    target = os.readlink(link)
    if os.path.isabs(target):
        return False
    lexical = os.path.normpath(os.path.join(CANONICAL, target))
    own = f"{CLAUDE}/{name}"
    return lexical == own or lexical.startswith(own + "/")


def plan(root: Path) -> dict[str, list[str]]:
    """What the move does, or ``Refused`` naming every problem."""
    try:
        top = Path(_git(root, "rev-parse", "--show-toplevel").strip()).resolve()
    except Refused as exc:
        raise Refused(f"{root} is not a git checkout ({exc})") from None
    if top != root.resolve():
        raise Refused(f"{root} is not the top of its git checkout ({top})")
    movers = _movers(root)
    steps: dict[str, list[str]] = {
        "move": movers,
        "remove": [],
        "claude": [],
        "devin": [],
    }
    if not movers:
        return steps
    problems: list[str] = []
    tracked = {
        path.split("/", 3)[2]
        for path in _git(root, "ls-files", "-z", "--", CLAUDE).split("\0")
        if path.startswith(CLAUDE + "/")
    }
    for name in movers:
        if name not in tracked:
            problems.append(
                f"{CLAUDE}/{name} is untracked; track it or move it out of {CLAUDE}/ by hand before the move"
            )
    dirty = _git(root, "status", "--porcelain", "--", *FOLDERS).splitlines()
    if dirty:
        problems.append(
            "the skill folders hold uncommitted changes; commit them first:\n  "
            + "\n  ".join(dirty)
        )
    for name in movers:
        dest = root / CANONICAL / name
        if dest.is_symlink():
            if _is_old_link(root, name):
                steps["remove"].append(name)
            else:
                problems.append(
                    f"{CANONICAL}/{name} is a link (-> {os.readlink(dest)}) that does not point into {CLAUDE}/{name}"
                )
        elif os.path.lexists(dest):
            problems.append(
                f"{CANONICAL}/{name} already holds a real entry of the same name"
            )
        steps["claude"].append(name)
        if (root / CLAUDE / name / "SKILL.md").exists():
            devin = root / DEVIN / name
            if not os.path.lexists(devin):
                steps["devin"].append(name)
            elif not (devin.is_symlink() and os.readlink(devin) == _link_target(name)):
                problems.append(
                    f"{DEVIN}/{name} is in the way: not the link {_link_target(name)}"
                )
    if problems:
        raise Refused("\n".join(problems))
    return steps


def move(root: Path, steps: dict[str, list[str]]) -> list[str]:
    """Run the plan; return each entry whose hash differs after the move."""
    movers = steps["move"]
    before = {name: digest(root / CLAUDE / name) for name in movers}
    tracked = set(_git(root, "ls-files", "-z", "--", CANONICAL).split("\0"))
    for name in steps["remove"]:
        rel = f"{CANONICAL}/{name}"
        if rel in tracked:
            _git(root, "rm", "-q", "--", rel)
        if os.path.lexists(root / rel):
            (root / rel).unlink()
    (root / CANONICAL).mkdir(parents=True, exist_ok=True)
    _git(root, "mv", "--", *(f"{CLAUDE}/{name}" for name in movers), f"{CANONICAL}/")
    links: list[str] = []
    for folder, names in ((CLAUDE, steps["claude"]), (DEVIN, steps["devin"])):
        (root / folder).mkdir(parents=True, exist_ok=True)
        for name in names:
            (root / folder / name).symlink_to(_link_target(name))
            links.append(f"{folder}/{name}")
    if links:
        _git(root, "add", "--", *links)
    differs = []
    for name in movers:
        moved = digest(root / CANONICAL / name)
        through = digest((root / CLAUDE / name).resolve())
        if moved != before[name] or through != before[name]:
            differs.append(name)
    return differs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n", 1)[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="the repository's top (default: here)",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="print the plan and change nothing"
    )
    parser.add_argument(
        "--report", type=Path, help="write the plan and each moved entry's hash as JSON"
    )
    args = parser.parse_args(argv)
    root = args.root
    try:
        steps = plan(root)
    except Refused as exc:
        print(f"skill-tree-move: refused:\n{exc}", file=sys.stderr)
        return 2
    if not steps["move"]:
        print(f"skill-tree-move: nothing to move; every entry of {CLAUDE}/ is a link")
        return 0
    for name in steps["remove"]:
        print(f"remove {CANONICAL}/{name} -> {os.readlink(root / CANONICAL / name)}")
    for name in steps["move"]:
        print(f"move   {CLAUDE}/{name} -> {CANONICAL}/{name}")
    for folder, key in ((CLAUDE, "claude"), (DEVIN, "devin")):
        for name in steps[key]:
            print(f"link   {folder}/{name} -> {_link_target(name)}")
    report = {
        "plan": steps,
        "files": {name: len(digest(root / CLAUDE / name)) for name in steps["move"]},
        "sha256": {
            name: hashlib.sha256(
                json.dumps(digest(root / CLAUDE / name), sort_keys=True).encode()
            ).hexdigest()
            for name in steps["move"]
        },
    }
    if args.dry_run:
        print(
            f"skill-tree-move: dry run; {len(steps['move'])} entries would move, nothing changed"
        )
        differs: list[str] = []
    else:
        try:
            differs = move(root, steps)
        except Refused as exc:
            print(f"skill-tree-move: stopped part way: {exc}", file=sys.stderr)
            return 2
        report["differs"] = differs
        print(
            f"skill-tree-move: moved {len(steps['move'])} entries ({sum(report['files'].values())} files and links), "
            f"removed {len(steps['remove'])} old links, wrote {len(steps['claude'])} links in {CLAUDE}/ and "
            f"{len(steps['devin'])} in {DEVIN}/; staged, not committed"
        )
    if args.report:
        args.report.write_text(
            json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    if differs:
        print(
            f"skill-tree-move: hash differs after the move: {', '.join(differs)}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
