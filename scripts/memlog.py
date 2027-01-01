#!/usr/bin/env python3
# /// script
# requires-python = ">=3.8"
# ///
"""memlog — an append-only memory log: LLM-optimal working memory for a skill.

A memlog is the dense, chronological record of everything that mattered in a piece of
work — every item the user generated or accepted — kept minimal like human memory: only
what's important, never bloated. It persists ACROSS sessions, so a fresh session can
load it and continue. It is NOT a deliverable; downstream artifacts (a brief, a PRD, a
deck, a report) are *derived* from it on demand. The host skill supplies the vocabulary
by how it calls `append` — the tool stays neutral.

It is a FLAT log: there are no sections or grouping. Every entry is one line, recorded
at the END in the order it happened. The chronology itself is the structure — an event
like "started technique X" is just another entry, same as an idea or an insight.

Three invariants make it trustworthy:

  1. Append-only, chronological. Entries land at the end, in the order they happen.
     Nothing is ever inserted backward, reordered, edited, or removed. There is no
     edit or delete subcommand by design; history is never rewritten.
  2. Write-only / blind. Every command is an atomic, context-free write and echoes the
     new state as one line of JSON, so the caller never re-reads the file mid-session.
     The one time the file is read is on resume — and the caller reads it itself, not
     via this script.
  3. No lifecycle status. A memory log has no "complete" flag. Whether the work is done,
     blocked, or paused is itself a fact that happened, so it is recorded as an entry
     (e.g. `append --type event --text "session complete"`), never as frontmatter the
     log would have to mutate. The chronology stays the single source of truth, and a
     resume learns the state by reading the last entries — the same way it learns
     everything else.

Atomicity: every write goes to a temp file, is flushed and fsync'd, then atomically
renamed over the target, so a crash never leaves a half-written entry.

The file shape (.memlog.md):

    ---
    topic: Onboarding flow for a budgeting app
    goal: lift week-1 retention
    updated: 2026-06-07T14:22
    ---

    - (note) user picked techniques: SCAMPER, then Six Thinking Hats
    - (technique) started SCAMPER
    - (idea) skip the signup wall: let people try with sample data first
    - (idea) auto-import one bank account so the first screen shows real numbers
    - (question) is open-banking consent too heavy for step one?
    - (insight) the "scary numbers" risk and the "real numbers" idea are one lever: show real data, pre-categorized
    - (direction) optimize for the anxious first-timer, not the power user
    - (decision) lead with one pre-categorized account; defer multi-account import
    - (event) session complete

Each entry may carry an optional `--type` — what KIND it is (idea, insight, question,
decision, direction, assumption, gap, note, event, …) — and an optional `--by` naming
who it came from (e.g. `user`, `coach`), for sessions where authorship matters. Both
render into one short inline tag: `(idea)`, `(idea by user)`, `(by coach)`. Omit them
for a plain note. The host skill names the vocabulary; the script does not enforce one.

Commands:
  init   (--workspace DIR | --path FILE) [--field k=v ...]    create the memlog (errors if it exists)
  append (--workspace DIR | --path FILE) --text STR [--type T] [--by W]  append one entry at the end
  set    (--workspace DIR | --path FILE) --key K --value V    set/replace a descriptive frontmatter field

Addressing: `--workspace` is the run folder, and the memlog is always {workspace}/.memlog.md.
`--path` points straight at the memlog file instead, for callers that already hold the path.
"""
from __future__ import annotations  # keep type-hint syntax lazy so the script runs on 3.8+

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

MEMLOG = ".memlog.md"

# Station interpreters that launch this script (steward estate reconcile,
# marshal landing) cannot import pyforge.doctor from the installed env.
# Put this checkout's sources first, matching scripts/spec_surface_check.py.
_REPO_ROOT = Path(__file__).resolve().parent.parent


def _ensure_doctor_sources() -> None:
    for package in ("pyforge-core", "pyforge-doctor"):
        source = str(_REPO_ROOT / "src" / "shared" / "packages" / package / "src")
        if source not in sys.path:
            sys.path.insert(0, source)


_ensure_doctor_sources()


def now() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H:%M")


def resolve(args) -> Path:
    """The memlog file, from either addressing mode: {workspace}/.memlog.md or an explicit --path."""
    return Path(args.path) if args.path else Path(args.workspace) / MEMLOG


def split(text: str) -> tuple[dict, str]:
    """Return (frontmatter dict in source order, body str). Frontmatter is plain key: value.

    The closing fence is the first line that is *exactly* `---`, so a `---` inside a
    field value (topic/goal are free user text) never truncates the frontmatter.
    """
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError(".memlog.md has no frontmatter")
    end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
    if end is None:
        raise ValueError(".memlog.md frontmatter is not terminated")
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, "\n".join(lines[end + 1:]).lstrip("\n")


def render(meta: dict, body: str) -> str:
    # Neutralize newlines in values so a multi-line field can't break the fence on re-read.
    fm = "\n".join(f"{k}: {' '.join(str(v).splitlines())}" for k, v in meta.items())
    return "---\n" + fm + "\n---\n\n" + body.rstrip("\n") + "\n"


def touch(meta: dict) -> None:
    """Stamp `updated` and keep it last so the field order stays predictable."""
    meta.pop("updated", None)
    meta["updated"] = now()


def write_atomic(path: Path, text: str) -> None:
    """Temp + flush + fsync + atomic rename, so a crash never half-writes an entry."""
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def entry_count(body: str) -> int:
    return sum(1 for ln in body.splitlines() if ln.startswith("- "))


def ack(path: Path, body: str) -> None:
    """Echo new state so the caller never re-reads the file to know where it stands."""
    print(json.dumps({
        "ok": True,
        "memlog": str(path),
        "entries": entry_count(body),
    }))


def cmd_init(args) -> int:
    path = resolve(args)
    if path.exists():
        print(f"error: {path} already exists; use append/set to update it", file=sys.stderr)
        return 2
    path.parent.mkdir(parents=True, exist_ok=True)
    meta: dict[str, str] = {}
    for pair in args.field or []:
        if "=" not in pair:
            print(f"error: --field expects key=value, got {pair!r}", file=sys.stderr)
            return 2
        k, v = pair.split("=", 1)
        meta[k.strip()] = v.strip()
    touch(meta)
    write_atomic(path, render(meta, ""))
    ack(path, "")
    return 0


def _format_entry(text: str, *, entry_type: str | None, by: str | None) -> str:
    collapsed = " ".join(text.split())
    label = entry_type or ""
    if by:
        label = f"{label} by {by}".strip()
    tag = f"({label}) " if label else ""
    return f"- {tag}{collapsed}"


def _append_per_story(path: Path, entry: str) -> None:
    """Append ``entry`` to a ``story-<slug>-bookkeeping.md`` file, creating it when absent."""
    path.parent.mkdir(parents=True, exist_ok=True)
    prior = path.read_text(encoding="utf-8") if path.is_file() else ""
    body = (prior.rstrip("\n") + "\n" + entry) if prior.strip() else entry
    write_atomic(path, body.rstrip("\n") + "\n")


def _git_root(start: Path) -> Path | None:
    """The git checkout that holds ``start``, or None."""
    for parent in (start, *start.parents):
        if (parent / ".git").exists():
            return parent
    return None


def _story_ticket_name(filename: str) -> str | None:
    """``story-<slug>.md`` for a Story ticket, plan, result or bookkeeping file."""
    if not filename.startswith("story-") or not filename.endswith(".md"):
        return None
    for suffix in ("-result.md", "-plan.md", "-bookkeeping.md"):
        if filename.endswith(suffix):
            return filename[: -len(suffix)] + ".md"
    return filename


def _changed_names(initiative: Path) -> list[str]:
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    names: list[str] = []
    root = _git_root(initiative)
    run_kw: dict = {"capture_output": True, "text": True, "env": env, "check": False}
    if root is not None:
        run_kw["cwd"] = root
    for args in (
        ["git", "diff", "--name-only", "origin/main"],
        ["git", "diff", "--name-only", "HEAD"],
        ["git", "ls-files", "--others", "--exclude-standard"],
    ):
        try:
            proc = subprocess.run(args, **run_kw)
        except OSError:
            continue
        if proc.returncode == 0:
            names.extend(proc.stdout.splitlines())
    return names


def _stories_named_by(initiative: Path, names: list[str]) -> list[Path]:
    found: list[Path] = []
    for name in names:
        path = Path(name)
        ticket = _story_ticket_name(path.name)
        if ticket is None or path.parent.name != "tickets":
            continue
        under = [p for p in initiative.glob(f"tickets/epic-*/tickets/{ticket}") if p.is_file()]
        found.extend(under)
    return list(dict.fromkeys(found))


def _changed_story_file(memlog: Path) -> Path | None:
    """The unique Story this branch changed, or None when the set is empty or not unique.

    A Story ticket often stays still while its plan or result moves, so a
    changed ``story-<slug>-plan.md`` or ``story-<slug>-result.md`` names the
    same Story as the ticket itself. When the target initiative names no unique
    Story, the writing Story is named across sibling initiatives.
    """
    initiative = memlog.parent
    names = _changed_names(initiative)
    unique = _stories_named_by(initiative, names)
    if len(unique) == 1:
        return unique[0]
    if unique:
        return None
    parent = initiative.parent
    if not parent.is_dir():
        return None
    found: list[Path] = []
    for sibling in sorted(parent.iterdir()):
        if sibling == initiative or not sibling.is_dir():
            continue
        found.extend(_stories_named_by(sibling, names))
    unique_across = tuple(dict.fromkeys(found))
    if len(unique_across) == 1:
        return unique_across[0]
    return None


def write_bookkeeping(
    memlog: Path,
    story_file: Path,
    text: str,
    *,
    entry_type: str | None = "event",
    by: str | None = None,
) -> Path:
    """Write one memlog entry; return the file that received it.

    WHILE ``pyforge.doctor.parallel_planning`` is on, a bookkeeping line goes to
    ``story-<slug>-bookkeeping.md`` beside the Story. WHILE the flag is off, the
    shared memlog still receives the entry. Doctor is imported from this
    checkout's sources so a station interpreter still routes the write.
    """
    entry = _format_entry(text, entry_type=entry_type, by=by)
    tag = entry_type or ""
    if by:
        tag = f"{tag} by {by}".strip()
    body = " ".join(text.split())
    try:
        from pyforge.doctor.memlog_bookkeeping import bookkeeping_write_path, entry_is_bookkeeping
        from pyforge.doctor.parallel_planning import parallel_planning_enabled
    except ImportError:
        _append_shared_entry(memlog, entry)
        return memlog
    if entry_is_bookkeeping(tag, body) and parallel_planning_enabled():
        target = bookkeeping_write_path(memlog, story_file)
        _append_per_story(target, entry)
        return target
    _append_shared_entry(memlog, entry)
    return memlog


def _append_shared_entry(memlog: Path, entry: str) -> None:
    if not memlog.is_file():
        memlog.parent.mkdir(parents=True, exist_ok=True)
        write_atomic(memlog, entry + "\n")
        return
    meta, body = split(memlog.read_text(encoding="utf-8"))
    body = (body.rstrip("\n") + "\n" + entry) if body.strip() else entry
    touch(meta)
    write_atomic(memlog, render(meta, body))


def _maybe_per_story_bookkeeping(path: Path, text: str, entry_type: str | None, by: str | None, story: str | None):
    """Route a bookkeeping append to a per-Story file when Doctor's flag is on. Returns True when routed."""
    try:
        from pyforge.doctor.memlog_bookkeeping import entry_is_bookkeeping, resolve_story_file
    except ImportError:
        return False
    tag = entry_type or ""
    if by:
        tag = f"{tag} by {by}".strip()
    if not entry_is_bookkeeping(tag, text):
        return False
    story_file = resolve_story_file(path, story) if story else _changed_story_file(path)
    if story_file is None:
        return False
    written = write_bookkeeping(path, story_file, text, entry_type=entry_type, by=by)
    print(json.dumps({"ok": True, "memlog": str(written), "entries": 1}))
    return True


def cmd_append(args) -> int:
    path = resolve(args)
    text = " ".join(args.text.split())  # collapse newlines/runs → one-line entry, no prose bloat
    if _maybe_per_story_bookkeeping(path, text, args.type, args.by, getattr(args, "story", None)):
        return 0
    meta, body = split(path.read_text(encoding="utf-8"))
    label = args.type or ""
    if args.by:
        label = f"{label} by {args.by}".strip()  # attribution: "(idea by user)" / "(by coach)"
    tag = f"({label}) " if label else ""
    entry = f"- {tag}{text}"
    body = (body.rstrip("\n") + "\n" + entry) if body.strip() else entry  # always at the end
    touch(meta)
    write_atomic(path, render(meta, body))
    ack(path, body)
    return 0


def cmd_set(args) -> int:
    path = resolve(args)
    meta, body = split(path.read_text(encoding="utf-8"))
    meta[args.key] = args.value
    touch(meta)
    write_atomic(path, render(meta, body))
    ack(path, body)
    return 0


def add_target(sp) -> None:
    """Every command addresses the memlog the same way: a run folder or an explicit path."""
    g = sp.add_mutually_exclusive_group(required=True)
    g.add_argument("--workspace", help="run folder; the memlog is {workspace}/.memlog.md")
    g.add_argument("--path", help="explicit memlog file path (alternative to --workspace)")


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("init", help="create the memlog")
    add_target(pi)
    pi.add_argument("--field", action="append", metavar="KEY=VALUE", help="frontmatter field (repeatable)")
    pi.set_defaults(func=cmd_init)

    pa = sub.add_parser("append", help="append one entry at the end")
    add_target(pa)
    pa.add_argument("--text", required=True)
    pa.add_argument("--type", help="entry kind, rendered as an inline tag")
    pa.add_argument("--by", help="who the entry came from (e.g. user, coach); rendered into the tag")
    pa.add_argument("--story", help="Story slug or path; bookkeeping goes to that Story's file while the flag is on")
    pa.set_defaults(func=cmd_append)

    pset = sub.add_parser("set", help="set a descriptive frontmatter field")
    add_target(pset)
    pset.add_argument("--key", required=True)
    pset.add_argument("--value", required=True)
    pset.set_defaults(func=cmd_set)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    if sys.platform == "win32":
        # Piped output on Windows defaults to a legacy code page, not UTF-8.
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
