"""Generator: project the curated skills to the path every harness scans (scribe Story 43.3,
spec-pyforge-scribe CAP-27, operator rulings D11, D33 and D39), and render the Cursor rule from the
invariants card (scribe Story 43.2, rulings D6 and D42).

Antigravity and Codex read skills only from ``.agents/skills/<name>/SKILL.md``; Claude Code reads
only ``.claude/skills/<name>/SKILL.md``, one level deep. The eight station skills sit three levels
deep, behind each SKF group's tracked ``active`` link
(``.claude/skills/pyforge-<s>/active/pyforge-<s>/SKILL.md``). This script writes two sets of
relative links, both derived from the one tuple below, so every harness reaches one source file:

* ``.agents/skills/<name>`` -> the skill's directory, one link per curated skill. ``/.agents/``
  stays ignored (marshal's loop-home projection relies on it), so these links are force-added
  (``git add -f``); anything untracked under ``.agents/`` stays ignored.
* ``.claude/skills/pyforge-<s>/SKILL.md`` -> ``active/pyforge-<s>/SKILL.md``, one file link per
  station skill, beside the SKF-managed ``active`` link it reads through. A version bump moves
  ``active``, and the link follows it with no regeneration.

* ``.cursor/rules/invariants-card.mdc``, the one file it writes: the invariants card's body byte
  for byte under ``alwaysApply: true``, rendered from ``.agents/rules/invariants-card.md`` (the one
  source, an Antigravity always-on rule). Both are force-added; ``.cursor/`` stays ignored.

A link cannot drift in content, only in target, which the check reads; the rendered rule drifts in
content, which the check compares. Apart from that one file the script writes links only: it never
copies a skill's files, never touches another real file or directory, and never touches the
SKF-managed files of a station skill (``active``, the version directories, ``skill-brief.yaml``).
It is a repository script, not a registered detector, and imports nothing from ``pyforge``.

Usage::

    python scripts/harness_projection.py            # check: exit 0 clean, 1 drift, 2 could not run
    python scripts/harness_projection.py --write    # create or repoint every link, render the Cursor rule, remove a retired link

Drift (exit 1) is a link that is missing, points elsewhere, is not tracked by git, or is a tracked
link under ``.agents/skills`` whose name left the curated set, and a Cursor rule that is missing,
differs from the card, or is untracked, or a card that is untracked; each line names the path and
the fix. Could-not-run (exit 2) is a curated source with no ``SKILL.md``, a real file or directory
where a link belongs, a card that is missing or has no description in its frontmatter, a link or
directory where the Cursor rule belongs, or a git listing that fails inside a work tree.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

#: The eight station skills (SKF groups), each reached through its group's ``active`` link.
STATION_SKILLS = (
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-mason",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-warden",
)

#: The one curated tuple: D11's fifteen (the eight station skills and seven more) and D33's three
#: loop skills. The meta-test imports it; nothing restates it.
CURATED_SKILLS = (
    *STATION_SKILLS,
    "conda-forge-expert",
    "bmad-spec",
    "bmad-create-epics-and-stories",
    "bmad-sprint-planning",
    "bmad-build",
    "bmad-code-review",
    "bmad-retrospective",
    "bmad-build-auto",
    "bmad-loop-resolve",
    "bmad-loop-sweep",
)

AGENTS_SKILLS = ".agents/skills"
CLAUDE_SKILLS = ".claude/skills"
#: Story 43.2: the invariants card, the one source, and the Cursor rule rendered from it.
INVARIANTS_CARD = ".agents/rules/invariants-card.md"
CURSOR_INVARIANTS_RULE = ".cursor/rules/invariants-card.mdc"
_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)

EXIT_CLEAN = 0
EXIT_DRIFT = 1
EXIT_COULD_NOT_RUN = 2


@dataclass(frozen=True)
class Link:
    """One link the projection keeps: ``path`` relative to the root, ``target`` relative to the
    link's own directory, and the ``git add`` form that tracks it."""

    path: str
    target: str
    add: str


def agents_target(name: str) -> str:
    """The ``.agents/skills/<name>`` link target: a station skill through its ``active`` link."""
    if name in STATION_SKILLS:
        return f"../../{CLAUDE_SKILLS}/{name}/active/{name}"
    return f"../../{CLAUDE_SKILLS}/{name}"


def planned_links() -> tuple[Link, ...]:
    """Every link the projection keeps, derived from ``CURATED_SKILLS`` alone."""
    agents = tuple(
        Link(f"{AGENTS_SKILLS}/{name}", agents_target(name), f"git add -f {AGENTS_SKILLS}") for name in CURATED_SKILLS
    )
    depth_one = tuple(
        Link(f"{CLAUDE_SKILLS}/{name}/SKILL.md", f"active/{name}/SKILL.md", f"git add {CLAUDE_SKILLS}/{name}/SKILL.md")
        for name in STATION_SKILLS
    )
    return agents + depth_one


class CardError(ValueError):
    """The invariants card is missing or carries no description, so the Cursor rule cannot be rendered."""


def render_cursor_rule(card: str) -> str:
    """The Cursor rule: the card's description under ``alwaysApply: true``, then the card's body byte for byte."""
    match = _FRONTMATTER.match(card)
    if match is None:
        raise CardError(f"{INVARIANTS_CARD} has no frontmatter")
    fields = dict(line.split(":", 1) for line in match.group(1).splitlines() if ":" in line)
    description = fields.get("description", "").strip()
    if not description:
        raise CardError(f"{INVARIANTS_CARD} has no description in its frontmatter")
    return f"---\ndescription: {description}\nalwaysApply: true\n---\n{card[match.end() :]}"


def _expected_rule(root: Path) -> str:
    card = root / INVARIANTS_CARD
    if not card.is_file():
        raise CardError(f"{INVARIANTS_CARD} is missing; the Cursor rule is rendered from it")
    return render_cursor_rule(card.read_text(encoding="utf-8"))


def _rule_blocked(root: Path) -> bool:
    """A link or a directory sits where the rendered Cursor rule belongs."""
    rule = root / CURSOR_INVARIANTS_RULE
    return rule.is_symlink() or (rule.exists() and not rule.is_file())


class ListingError(RuntimeError):
    """``git ls-files`` failed inside a work tree, so which links git tracks is unknown."""


def _tracked_links(root: Path) -> dict[str, str] | None:
    """Tracked paths under the two projected trees and the two rule files, with their git modes, or ``None``
    outside a work tree."""
    probe = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
    )
    if probe.returncode != 0 or Path(probe.stdout.strip()).resolve() != root.resolve():
        return None
    listing = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "ls-files",
            "-s",
            "-z",
            "--",
            AGENTS_SKILLS,
            INVARIANTS_CARD,
            CURSOR_INVARIANTS_RULE,
            *(link.path for link in planned_links()),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    if listing.returncode != 0:
        raise ListingError(f"git ls-files failed in {root}: {listing.stderr.strip()}")
    tracked: dict[str, str] = {}
    for record in listing.stdout.split("\0"):
        if not record:
            continue
        meta, _, path = record.partition("\t")
        tracked[path] = meta.split(" ", 1)[0]
    return tracked


def _retired(root: Path, tracked: dict[str, str] | None) -> list[str]:
    """Links under ``.agents/skills`` whose name left the curated set: tracked ones in a work tree,
    every link on disk elsewhere. Untracked content in a work tree is marshal's, never judged here."""
    curated = {f"{AGENTS_SKILLS}/{name}" for name in CURATED_SKILLS}
    if tracked is not None:
        return sorted(p for p in tracked if p.startswith(f"{AGENTS_SKILLS}/") and p not in curated)
    base = root / AGENTS_SKILLS
    if not base.is_dir():
        return []
    return sorted(
        f"{AGENTS_SKILLS}/{entry.name}"
        for entry in base.iterdir()
        if entry.is_symlink() and f"{AGENTS_SKILLS}/{entry.name}" not in curated
    )


def check(root: Path, *, require_tracked: bool = True) -> tuple[list[str], list[str]]:
    """``(drift, errors)``: one line per drifted path with its fix, one per could-not-run cause.

    ``require_tracked=False`` (what ``--write`` reports after writing) judges the links on disk
    only; the ``git add`` each still needs is then a reminder, not drift."""
    drift: list[str] = []
    errors: list[str] = []
    try:
        tracked = _tracked_links(root)
    except ListingError as exc:
        return drift, [str(exc)]
    for link in planned_links():
        path = root / link.path
        source = (path.parent / link.target).resolve()
        skill = source if source.name == "SKILL.md" else source / "SKILL.md"
        if not skill.is_file():
            errors.append(f"{link.path}: its source {link.target} has no SKILL.md")
            continue
        if path.exists() and not path.is_symlink():
            errors.append(f"{link.path}: a real file or directory sits where the link belongs; move it aside")
            continue
        if not path.is_symlink():
            drift.append(f"{link.path}: missing; run --write, then {link.add}")
        elif os.readlink(path) != link.target:
            drift.append(f"{link.path}: points at {os.readlink(path)}, not {link.target}; run --write, then {link.add}")
        elif require_tracked and tracked is not None and tracked.get(link.path) != "120000":
            drift.append(f"{link.path}: not tracked as a link; run {link.add}")
    for path in _retired(root, tracked):
        drift.append(f"{path}: its name left the curated set; run --write, then git rm --cached {path}")
    rule_drift, rule_errors = _check_rule(root, tracked if require_tracked else None)
    return drift + rule_drift, errors + rule_errors


def _check_rule(root: Path, tracked: dict[str, str] | None) -> tuple[list[str], list[str]]:
    """The rendered Cursor rule against the card; with ``tracked``, both files tracked as regular files."""
    try:
        expected = _expected_rule(root)
    except CardError as exc:
        return [], [str(exc)]
    if _rule_blocked(root):
        return [], [
            f"{CURSOR_INVARIANTS_RULE}: a link or directory sits where the rendered rule belongs; move it aside"
        ]
    rule = root / CURSOR_INVARIANTS_RULE
    add = f"git add -f {CURSOR_INVARIANTS_RULE}"
    drift: list[str] = []
    if not rule.is_file():
        drift.append(f"{CURSOR_INVARIANTS_RULE}: missing; run --write, then {add}")
    elif rule.read_text(encoding="utf-8") != expected:
        drift.append(f"{CURSOR_INVARIANTS_RULE}: differs from {INVARIANTS_CARD}; run --write, then {add}")
    elif tracked is not None and tracked.get(CURSOR_INVARIANTS_RULE) != "100644":
        drift.append(f"{CURSOR_INVARIANTS_RULE}: not tracked as a file; run {add}")
    if tracked is not None and tracked.get(INVARIANTS_CARD) != "100644":
        drift.append(f"{INVARIANTS_CARD}: not tracked as a file; run git add -f {INVARIANTS_CARD}")
    return drift, []


def _link_atomically(path: Path, target: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    scratch = path.with_name(f".{path.name}.harness-projection-tmp")
    if scratch.is_symlink() or scratch.exists():
        scratch.unlink()
    os.symlink(target, scratch)
    os.replace(scratch, path)


def write(root: Path) -> list[str]:
    """Create or repoint every link and remove each retired one; return the paths changed.

    Refuses (raises ``FileExistsError``, before any write) when a real file or directory sits where
    a link belongs, or a link or directory where the rendered Cursor rule belongs: this script never
    touches a non-link, the rule apart. A missing card writes no rule; the check then names it."""
    links = planned_links()
    blocked = [link.path for link in links if (root / link.path).exists() and not (root / link.path).is_symlink()]
    if _rule_blocked(root):
        blocked.append(CURSOR_INVARIANTS_RULE)
    if blocked:
        raise FileExistsError(f"a real file or directory sits where a link belongs: {', '.join(blocked)}")
    changed: list[str] = []
    for link in links:
        path = root / link.path
        if path.is_symlink() and os.readlink(path) == link.target:
            continue
        _link_atomically(path, link.target)
        changed.append(link.path)
    try:
        tracked = _tracked_links(root)
    except ListingError:
        tracked = None
    for rel in _retired(root, tracked):
        path = root / rel
        if path.is_symlink():
            path.unlink()
            changed.append(rel)
    try:
        expected = _expected_rule(root)
    except CardError:
        return changed
    rule = root / CURSOR_INVARIANTS_RULE
    if not rule.is_file() or rule.read_text(encoding="utf-8") != expected:
        rule.parent.mkdir(parents=True, exist_ok=True)
        scratch = rule.with_name(f".{rule.name}.harness-projection-tmp")
        scratch.write_text(expected, encoding="utf-8")
        os.replace(scratch, rule)
        changed.append(CURSOR_INVARIANTS_RULE)
    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write", action="store_true", help="create or repoint every link, remove a retired one")
    parser.add_argument(
        "--root", type=Path, default=None, help="repository root (default: this script's parent's parent)"
    )
    args = parser.parse_args(argv)
    root = (args.root or Path(__file__).resolve().parent.parent).resolve()

    if args.write:
        try:
            changed = write(root)
        except (FileExistsError, OSError) as exc:
            print(f"harness-projection: could not run: {exc}", file=sys.stderr)
            return EXIT_COULD_NOT_RUN
        for rel in changed:
            print(f"wrote: {rel}")
        print(f"harness-projection: {len(changed)} path(s) changed")
        if changed:
            print(
                f"next: git add -f {AGENTS_SKILLS} {INVARIANTS_CARD} {CURSOR_INVARIANTS_RULE}"
                f" && git add {CLAUDE_SKILLS}/pyforge-*/SKILL.md"
            )

    drift, errors = check(root, require_tracked=not args.write)
    for line in errors:
        print(f"harness-projection: could not run: {line}", file=sys.stderr)
    if errors:
        return EXIT_COULD_NOT_RUN
    for line in drift:
        print(f"harness-projection: drift: {line}")
    if drift:
        return EXIT_DRIFT
    if not args.write:
        print(f"harness-projection: clean ({len(planned_links())} links and the Cursor rule)")
    return EXIT_CLEAN


if __name__ == "__main__":
    sys.exit(main())
