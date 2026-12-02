#!/usr/bin/env python3
"""Promote each project's Tier-3 story-status map to a TRACKED twin.

`_bmad-output/projects/*/implementation-artifacts/` is gitignored wholesale
(`.gitignore:736`), so `sprint-status.yaml` — the only place that knows a story is
done — does not survive a clone and **CI cannot read it**. The dashboard therefore
reconstructed DONE from commit-subject archaeology, which fails the moment a
completion signal is not an ancestor of `main`: squash-merging PR #132 made Epic
10's `Merge bmad-loop/<run>/10-N-…` subjects unreachable, and the published board
sat at 36/38 with a ticking wall clock on a finished story.

This promotes the `development_status:` map to
`planning-artifacts/sprint-status-ledger.yaml`, which IS tracked, so the deploy
reads truth instead of guessing. It is the same move this repo already made for
`deferred-work-ledger.md` in atlas and doctor, for the same reason.

The twin is written in the SAME shape the Tier-3 feed uses, so
``fleet_scan.parse_sprint_status`` reads it unchanged — no second parser to drift.

Idempotent: re-running with no upstream change rewrites nothing, so it is safe in
a pre-commit hook or a loop's post-story step.

**Monotonic in terminal states** (added 2026-08-08, DW-SYNC-2026-08-08-1). The Tier-3
feed is a statement of *intent* — bmad-loop marks a story `done` at DEV completion, and
a feed can lag, be truncated by a worktree teardown, or predate work that landed by
another route. The tracked twin is the record of *fact*. So a sync that let the feed
overwrite the twin wholesale could — and did — destroy real completions: on 2026-08-08
a stale marshal feed silently dropped six `done` keys and printed success. Measured the
same day, `pyforge-atlas` was one command away from losing **35**.

When the feed is behind the tracked twin — it would move a key backwards out of
`done` or story `blocked`, or drop such a key — a bare sync repairs the feed from
the twin (one line per repaired key on stdout) and then promotes. ``--allow-regression``
is the one way to move a key out of ``done`` instead: it skips repair and writes the
feed's regression, naming every affected key. ``--repair-feed`` is accepted and means
the same as a bare sync. `done` is STRICTLY senior to `blocked` — a key moving
`done` -> `blocked` is repaired (or refused only under ``--allow-regression``), never
treated as a lateral move between two protected states (found live 2026-09-10,
DW-SYNC-2026-09-10-1). The pre-existing empty-feed guard below is the same idea at
whole-file granularity; the per-key guard is where the real losses happen.

**Stale-slug keys never reach the twin** (Story 107.1). A story key in the feed that the
twin lacks, while the twin carries the same epic, story and suffix number under another key,
is a stale copy of that story: ``marshal refresh`` used to write one through
``sprint_plan.py generate``, whose slugs are cut at 60 characters and keep ``_`` and
non-ASCII letters, beside the twin's ``chain.slugify_title`` key. A sync drops each such key
from the feed and names it before it promotes, so it never lands in the twin as a duplicate.
A stale key further along than the best value its story already has (a run working the
story under its old title) is kept and named instead, for a ``--rekey``. A feed key whose number the
twin lacks is not stale and is promoted as before.
``--feed-only`` runs the twin-to-feed half alone (drop the stale keys, then ``repair_feed``
with the twin's full map), writes only the feed and prints one JSON report; it is the step
``marshal refresh`` runs to keep each loop's feed in step with the tracked ledger.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from datetime import datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
GENERATE = REPO_ROOT / "scripts" / "fleet_scan.py"
LEDGER_NAME = "sprint-status-ledger.yaml"

_HEADER = """\
# GENERATED — do not hand-edit. Regenerate with:
#     pixi run -e pyforge-guild sprint-ledger-sync
#
# TRACKED twin of {src}
# which is gitignored Tier-3 (.gitignore:736) and therefore invisible to CI and
# absent from every fresh clone. The dashboard's deploy-time render reads THIS
# file, so a story's completion no longer has to be reconstructed from commit
# subjects — the archaeology that failed when squash-merging PR #132 made Epic
# 10's bmad-loop merge subjects unreachable from main.
#
# Same shape as the Tier-3 feed on purpose: fleet_scan.parse_sprint_status
# reads both, so there is no second parser to drift.
#
# project: {project}
# stories: {count}
development_status:
"""


def _load_generate():
    spec = importlib.util.spec_from_file_location("_dashboard_generate", GENERATE)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["_dashboard_generate"] = mod
    spec.loader.exec_module(mod)
    return mod


def ledger_path_for(slug: str) -> Path:
    return (REPO_ROOT / "_bmad-output" / "projects" / slug
            / "planning-artifacts" / LEDGER_NAME)


def render(project: str, src_rel: str, statuses: dict[str, str]) -> str:
    body = "".join(f"  {k}: {v}\n" for k, v in sorted(statuses.items()))
    return _HEADER.format(src=src_rel, project=project, count=len(statuses)) + body


# Statuses that must never move backwards. `done` is terminal; `blocked` is sticky
# on stories (mirrors sprint_plan.py:77) — both are protected from feed overwrite.
TERMINAL = frozenset({"done"})
STICKY_STATUSES = {"story": frozenset({"blocked"})}

_EPIC_KEY_RE = re.compile(r"^epic-(\d+)$")
_RETRO_KEY_RE = re.compile(r"^epic-(\d+)-retrospective$")
_STORY_KEY_RE = re.compile(r"^(\d+)-(\d+)([a-z]?)-.+")
_STORY_PROGRESS_RANK = {
    "backlog": 0,
    "ready-for-dev": 1,
    "in-progress": 2,
    "review": 3,
    "done": 4,
}


def _classify_key(key: str) -> tuple[str, int] | None:
    m = _RETRO_KEY_RE.match(key)
    if m:
        return "retro", int(m.group(1))
    m = _EPIC_KEY_RE.match(key)
    if m:
        return "epic", int(m.group(1))
    m = _STORY_KEY_RE.match(key)
    if m:
        return "story", int(m.group(1))
    return None


def _is_protected(kind: str | None, status: str) -> bool:
    if status in TERMINAL:
        return True
    return kind == "story" and status in STICKY_STATUSES.get("story", frozenset())


def regressions(existing: dict[str, str], incoming: dict[str, str]) -> list[tuple[str, str, str]]:
    """Keys the incoming feed would move OUT of a protected state (``done`` or story
    ``blocked``), as ``(key, old, new)`` where ``new`` is ``"<absent>"`` if the feed
    drops the key entirely.

    ``done`` is STRICTLY senior to ``blocked``: unlike the other protected pairing
    (``blocked`` guarded only against silently reverting to an earlier-progress
    status like ``backlog``), a ``done`` key moving to ANY other value — including
    ``blocked`` — is a regression, never accepted as a lateral move between two
    equally-protected states. Found live 2026-09-10: a genuinely `done` story
    (confirmed by its own spec's frontmatter and a landed commit) had a stale
    Tier-3 `blocked` value that neither this check nor `--repair-feed` caught,
    because both previously treated `done` and `blocked` as interchangeable
    "protected" states — `done -> blocked` silently overwrote the tracked twin's
    correct `done` with no refusal and no repair."""
    out: list[tuple[str, str, str]] = []
    for key, old in sorted(existing.items()):
        kind = _classify_key(key)
        kind_name = kind[0] if kind else None
        new = incoming.get(key)
        if old == "done":
            if new != "done":
                out.append((key, old, new if new is not None else "<absent>"))
            continue
        if not _is_protected(kind_name, old):
            continue
        if new is None:
            out.append((key, old, "<absent>"))
        elif not _is_protected(kind_name, new):
            out.append((key, old, new))
    return out


def _compute_epic_status(story_statuses: list[str]) -> str:
    if not story_statuses:
        return "backlog"
    if all(s == "done" for s in story_statuses):
        return "done"
    active = [s for s in story_statuses if s != "blocked"]
    if not active:
        return "backlog"
    if max(_STORY_PROGRESS_RANK.get(s, 0) for s in active) >= 1:
        return "in-progress"
    return "backlog"


def apply_epic_rollups(statuses: dict[str, str]) -> dict[str, str]:
    """Refresh ``epic-N`` rows from child story statuses before writing the twin."""
    by_epic: dict[int, list[str]] = {}
    for key, value in statuses.items():
        parsed = _classify_key(key)
        if parsed and parsed[0] == "story":
            by_epic.setdefault(parsed[1], []).append(value)
    out = dict(statuses)
    for epic_num, story_values in by_epic.items():
        epic_key = f"epic-{epic_num}"
        if epic_key in out:
            out[epic_key] = _compute_epic_status(story_values)
    return out


def _load_rekey_parser():
    """``pyforge.doctor.rekey.parse_rekey`` -- the ONE grammar for a fold PR's
    re-key map (doctor Story 25.3). Imported lazily so a plain sync never
    needs the doctor package on its path."""
    try:
        from pyforge.doctor.rekey import parse_rekey  # type: ignore
    except ImportError:
        sys.path.insert(
            0, str(REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src")
        )
        from pyforge.doctor.rekey import parse_rekey  # type: ignore
    return parse_rekey


def apply_rekey(
    feed_path: Path,
    statuses: dict[str, str],
    mapping: dict[str, str],
) -> tuple[dict[str, str] | None, list[str]]:
    """Translate the Tier-3 feed's keys through ``mapping`` (old -> new), write
    the translated feed back (so the next bare sync agrees), and return the
    translated map. Refuses -- returns ``(None, reasons)`` -- when an old key
    is not in the feed (a dangling line: the map claims a move that cannot
    happen) or two feed keys would collapse onto one new key. Statuses are
    carried, never changed: the map moves keys and only keys."""
    reasons: list[str] = []
    for old in sorted(mapping):
        if old not in statuses:
            reasons.append(f"dangling: {old} -> {mapping[old]} ({old} not in the feed)")
    translated: dict[str, str] = {}
    for k, v in statuses.items():
        new = mapping.get(k, k)
        if new in translated:
            reasons.append(f"collision: two feed keys map onto {new}")
            continue
        translated[new] = v
    if reasons:
        return None, reasons
    lost_done = [k for k, v in statuses.items() if v == "done"
                 and translated.get(mapping.get(k, k)) != "done"]
    if lost_done:
        return None, [f"would drop done: {k}" for k in lost_done]
    feed_body = "".join(f"  {k}: {v}\n" for k, v in sorted(translated.items()))
    head = feed_path.read_text(encoding="utf-8").split("development_status:")[0]
    feed_path.write_text(head + "development_status:\n" + feed_body, encoding="utf-8")
    return translated, []


def _split_development_status(text: str) -> tuple[str, str, str]:
    """Split a sprint-status file into head, map body, and trailing tail.

    Matches ``fleet_scan.parse_sprint_status`` boundaries: map entries are
    indented; the first non-empty, non-comment line that is not indented ends
    the map and begins ``tail`` (preserved byte-for-byte on rewrite).
    """
    head_lines: list[str] = []
    map_lines: list[str] = []
    tail_lines: list[str] = []
    phase = "head"
    for line in text.splitlines(keepends=True):
        stripped = line.strip()
        if phase == "head":
            head_lines.append(line)
            if stripped == "development_status:":
                phase = "map"
            continue
        if phase == "map":
            if line and not line[0].isspace() and not stripped.startswith("#"):
                phase = "tail"
                tail_lines.append(line)
            else:
                map_lines.append(line)
            continue
        tail_lines.append(line)
    head = "".join(head_lines)
    if phase == "head":
        return text, "", ""
    return head, "".join(map_lines), "".join(tail_lines)


def _write_feed_development_status(feed_path: Path, merged: dict[str, str]) -> None:
    text = feed_path.read_text(encoding="utf-8")
    head, _old_map, tail = _split_development_status(text)
    block = "".join(f"  {k}: {v}\n" for k, v in sorted(merged.items()))
    feed_path.write_text(head + block + tail, encoding="utf-8")


def repair_feed(
    feed_path: Path,
    incoming: dict[str, str],
    twin_values: dict[str, str],
) -> tuple[dict[str, str] | None, list[tuple[str, str, str]], list[str]]:
    """The merge-then-write half of ``--repair-feed`` (extracted so
    ``pyforge.marshal.cli.deploy::run_reconcile_completions`` (Story 5.9,
    "a story finished by hand is not invisible to the ledger") can reuse
    the SAME logic to close the Tier-3 divergence its own ledger-advancing
    write creates, scoped to only the keys it just advanced, rather than
    re-deriving it). ``incoming`` is the Tier-3 feed's own already-parsed
    ``development_status`` map; ``twin_values`` is the tracked twin's own
    state for whichever keys the CALLER cares about — ``main()``'s own
    ``--repair-feed`` path below passes the twin's FULL map (every key),
    while ``run_reconcile_completions`` passes ONLY the raw keys it just
    wrote ``done`` for, so a scoped call never touches any OTHER
    pre-existing divergence the twin may carry.

    Computes ``regressions()`` (a terminal state the feed would lose) plus
    ``missing`` (present in ``twin_values``, absent from ``incoming``
    altogether — the same "absence is loss whatever the state" case
    ``main()`` already guards, folded in here so a caller need run only
    ONE function). When there is nothing to repair (both empty), returns
    ``(None, [], [])`` and writes nothing. Otherwise folds ``twin_values``'
    own state for every ``missing``/``lost`` key back into ``incoming``,
    writes the merged map into ``feed_path`` — preserving everything in
    the file before its own ``development_status:`` marker untouched —
    and returns ``(merged, lost, missing)``.

    Never commits: ``feed_path`` (the Tier-3 feed) is gitignored (Tier-3),
    so there is nothing to commit — only ``sprint-status-ledger.yaml``,
    the tracked twin, is ever git-committed, and that happens elsewhere."""
    lost = regressions(twin_values, incoming)
    missing = [k for k in twin_values if k not in incoming]
    if not lost and not missing:
        return None, lost, missing
    merged = dict(incoming)
    for k in missing:
        merged[k] = twin_values[k]
    for k, old, _new in lost:
        merged[k] = old
    _write_feed_development_status(feed_path, merged)
    return merged, lost, missing


def _story_number(key: str) -> tuple[int, int, str] | None:
    m = _STORY_KEY_RE.match(key)
    return (int(m.group(1)), int(m.group(2)), m.group(3)) if m else None


def stale_slug_keys(feed: dict[str, str], twin: dict[str, str]) -> list[tuple[str, str]]:
    """Story keys in ``feed`` that ``twin`` lacks while it carries the same epic, story
    and suffix number under another key, as ``(feed_key, twin_key)`` (Story 107.1).

    Such a key is a second spelling of a story the twin already records -- the shape
    ``sprint_plan.py generate`` wrote into every feed on 2026-10-25 (slugs cut at 60
    characters, ``_`` and non-ASCII letters kept). A feed key whose number the twin lacks
    is not returned: it may be a story the ledger has not received yet."""
    carried: dict[tuple[int, int, str], str] = {}
    for key in sorted(twin):
        number = _story_number(key)
        if number is not None:
            carried.setdefault(number, key)
    out: list[tuple[str, str]] = []
    for key in sorted(feed):
        if key in twin:
            continue
        number = _story_number(key)
        if number is not None and number in carried:
            out.append((key, carried[number]))
    return out


def split_stale_keys(
    feed: dict[str, str], twin: dict[str, str]
) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """``stale_slug_keys`` split into ``(drop, keep)``. A stale key is kept only when it is
    further along (``_STORY_PROGRESS_RANK``) than the best value the story already has --
    the twin's value for its key, or the feed's own value for that key when the feed has
    advanced it -- so a run working the story under its old title never loses its
    progress; the caller names it for a ``--rekey``. Everything else goes, including a key
    that is behind or level. A twin key at ``done`` or ``blocked`` keeps nothing: the
    ledger already holds the story's outcome, and ``blocked`` is the operator's to lift.
    A stale ``blocked`` (or any status outside the rank table) ranks lowest and goes."""
    drop: list[tuple[str, str]] = []
    keep: list[tuple[str, str]] = []
    for key, twin_key in stale_slug_keys(feed, twin):
        twin_value = twin[twin_key]
        best = max(_progress_rank(twin_value), _progress_rank(feed.get(twin_key)))
        if twin_value not in ("done", "blocked") and _progress_rank(feed[key]) > best:
            keep.append((key, twin_key))
        else:
            drop.append((key, twin_key))
    return drop, keep


def _progress_rank(status: str | None) -> int:
    return _STORY_PROGRESS_RANK.get(status, -1) if status is not None else -1


def drop_stale_feed_keys(
    feed_path: Path,
    incoming: dict[str, str],
    twin_values: dict[str, str],
) -> tuple[dict[str, str], list[tuple[str, str]], list[tuple[str, str]]]:
    """Remove the droppable ``split_stale_keys`` from the feed file and from ``incoming``.
    Returns the kept map, the dropped and the kept-ahead ``(feed_key, twin_key)`` pairs;
    writes nothing when nothing is dropped. The feed's head and tail stay byte-for-byte."""
    drop, keep = split_stale_keys(incoming, twin_values)
    if not drop:
        return incoming, [], keep
    gone = {key for key, _twin_key in drop}
    kept = {k: v for k, v in incoming.items() if k not in gone}
    _write_feed_development_status(feed_path, kept)
    return kept, drop, keep


def _print_stale_keys(
    stale: list[tuple[str, str]], incoming: dict[str, str], twin: dict[str, str]
) -> None:
    for key, twin_key in stale:
        print(f"  {key}: feed {incoming[key]} (the twin carries it as {twin_key}: "
              f"{twin[twin_key]})")


def _print_repaired_keys(
    lost: list[tuple[str, str, str]],
    missing: list[str],
    existing: dict[str, str],
    incoming: dict[str, str],
) -> None:
    # A key the feed dropped while the twin holds it `done` is in both `lost` (as
    # `<absent>`) and `missing`; name it once.
    rows = {k: (old, new) for k, old, new in lost}
    for k in missing:
        rows.setdefault(k, (existing[k], "<absent>"))
    for key in sorted(rows):
        twin_val, feed_val = rows[key]
        print(f"  {key}: feed {feed_val} -> twin {twin_val}")


def _new_feed_text(slug: str, key: str) -> str:
    """A feed's head in the fields ``sprint_plan.py generate`` writes, for ``--feed-only``
    when no feed exists yet."""
    stamp = datetime.now().strftime("%m-%d-%Y %H:%M")
    return (
        f"generated: {stamp}\n"
        f"last_updated: {stamp}\n"
        f"project: {slug}\n"
        f"project_key: {key}\n"
        "tracking_system: file-system\n"
        f"story_location: _bmad-output/projects/{slug}/implementation-artifacts\n"
        "development_status:\n"
    )


def feed_only(key: str) -> tuple[int, dict[str, object]]:
    """``--feed-only`` (Story 107.1): bring one project's Tier-3 feed into step with its
    tracked twin and never write the twin. Drops ``stale_slug_keys``, then runs
    ``repair_feed`` with the twin's full map, so the twin's ``done`` and story ``blocked``
    values win, twin keys the feed lacks are added, and a value the feed has advanced is
    kept. Returns ``(exit code, JSON report)``."""
    gen = _load_generate()
    if key not in gen.PROJECT_SOURCES:
        return 2, {"ok": False, "project": key,
                   "error": f"unknown --project key {key!r}; valid: {', '.join(sorted(gen.PROJECT_SOURCES))}"}
    rel = gen.PROJECT_SOURCES[key]
    src = REPO_ROOT / rel
    slug = gen._KEY_SLUG_OVERRIDE.get(key, f"pyforge-{key}")
    dest = ledger_path_for(slug)
    report: dict[str, object] = {"ok": True, "project": key, "feed": rel, "dropped": [],
                                 "kept": [], "repaired": []}
    if not dest.is_file():
        report["skipped"] = f"no tracked twin at {dest.relative_to(REPO_ROOT).as_posix()}"
        return 0, report
    twin = gen.parse_sprint_status(dest)
    has_map = src.is_file() and any(
        line.strip() == "development_status:"
        for line in src.read_text(encoding="utf-8").splitlines()
    )
    if has_map:
        incoming = gen.parse_sprint_status(src)
    else:
        # Absent, empty or truncated past its marker: nothing in it parses, and
        # repair_feed would append entries under no `development_status:` line.
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(_new_feed_text(slug, key), encoding="utf-8")
        incoming = {}
    incoming, dropped, kept = drop_stale_feed_keys(src, incoming, twin)
    _merged, lost, missing = repair_feed(src, incoming, twin)
    report["dropped"] = [k for k, _twin_key in dropped]
    report["kept"] = [k for k, _twin_key in kept]
    report["repaired"] = sorted({k for k, _old, _new in lost} | set(missing))
    return 0, report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="sprint-ledger-sync",
        description="Promote each project's Tier-3 story-status map to its tracked twin.",
    )
    ap.add_argument(
        "--project",
        metavar="KEY",
        action="append",
        help="Limit the sync to this dashboard key (repeatable). Default is EVERY "
             "project, which is how a single-project task destroyed 96 `done` markers "
             "across four other stations on 2026-08-08 — scope deliberately when the "
             "work is scoped.",
    )
    ap.add_argument(
        "--repair-feed",
        action="store_true",
        help="Same as a bare sync (accepted for scripts that already pass it): when "
             "the feed is behind the tracked twin, pull the twin's protected values "
             "into the feed and name every repaired key before promoting.",
    )
    ap.add_argument(
        "--allow-regression",
        action="store_true",
        help="Write even when the feed would move a key out of `done` or drop it. "
             "Every affected key is still named. Use only when the tracked twin is "
             "genuinely the wrong one.",
    )
    ap.add_argument(
        "--rekey",
        metavar="MAP",
        help="A fold PR's re-key map (planning-artifacts/rekey-<date>.md, one `old -> new` "
             "per line; doctor Story 25.3). Translates the Tier-3 feed's keys through it, "
             "writes the translated feed back, and compares against the tracked twin "
             "THROUGH the same map so a renumbered `done` row is continuity, not a "
             "regression. Requires exactly one --project. Refuses on a malformed map, a "
             "dangling old key, a collision, or any `done` row that would not survive.",
    )
    ap.add_argument(
        "--feed-only",
        action="store_true",
        help="Bring one project's Tier-3 feed into step with its tracked twin and write "
             "nothing else: drop stale-slug keys, pull the twin's protected values and "
             "missing keys forward, print one JSON report. Never writes the twin. "
             "Requires exactly one --project; `marshal refresh` runs it (Story 107.1).",
    )
    args = ap.parse_args(argv)

    if args.feed_only:
        if len(args.project or []) != 1 or args.rekey or args.allow_regression:
            print(json.dumps({"ok": False, "error": "--feed-only takes exactly one --project "
                                                   "and no --rekey or --allow-regression"}))
            return 2
        rc, report = feed_only(args.project[0])
        print(json.dumps(report))
        return rc

    rekey_mapping: dict[str, str] | None = None
    if args.rekey:
        if len(args.project or []) != 1:
            print("--rekey requires exactly one --project (a fold is one station's PR)")
            return 2
        map_path = Path(args.rekey)
        if not map_path.is_absolute():
            map_path = REPO_ROOT / map_path
        try:
            parsed = _load_rekey_parser()(map_path.read_text(encoding="utf-8"))
        except OSError as exc:
            print(f"cannot read re-key map {map_path}: {exc}")
            return 2
        if not parsed.clean:
            print(f"re-key map {map_path} is not clean:")
            for no, txt in parsed.malformed:
                print(f"  line {no}: malformed: {txt.strip()!r}")
            for no, old in parsed.duplicates:
                print(f"  line {no}: duplicate old key {old!r}")
            for k in parsed.collisions:
                print(f"  collision: two old keys -> {k!r}")
            return 2
        rekey_mapping = parsed.mapping

    gen = _load_generate()
    wrote, unchanged, skipped, refused = [], [], [], []

    selected = set(args.project or [])
    if selected:
        unknown = selected - set(gen.PROJECT_SOURCES)
        if unknown:
            print(f"unknown --project key(s): {', '.join(sorted(unknown))}; "
                  f"valid: {', '.join(sorted(gen.PROJECT_SOURCES))}")
            return 2

    for key, rel in sorted(gen.PROJECT_SOURCES.items()):
        if selected and key not in selected:
            continue
        src = REPO_ROOT / rel
        slug = gen._KEY_SLUG_OVERRIDE.get(key, f"pyforge-{key}")
        if not src.is_file():
            skipped.append(f"{key} (no Tier-3 feed at {rel})")
            continue
        statuses = gen.parse_sprint_status(src)
        if not statuses:
            # An empty map would silently blank a good twin — refuse rather than
            # write nothing over something.
            skipped.append(f"{key} (feed parsed 0 statuses — refusing to blank the twin)")
            continue
        if rekey_mapping is not None:
            translated, reasons = apply_rekey(src, statuses, rekey_mapping)
            if translated is None:
                refused.append(f"{key} — --rekey refused: " + "; ".join(reasons[:8]))
                continue
            moved = sum(1 for k in statuses if k in rekey_mapping)
            print(f"  REKEYED   {key}: {moved} key(s) moved through {Path(args.rekey).name}; "
                  f"feed rewritten")
            statuses = translated
        dest = ledger_path_for(slug)
        if not dest.parent.is_dir():
            skipped.append(f"{key} (no planning-artifacts dir at {dest.parent})")
            continue

        # Per-key monotonic guard (DW-SYNC-2026-08-08-1). Read the twin we are about
        # to overwrite and refuse to un-finish anything, unless explicitly allowed.
        if dest.is_file():
            existing = gen.parse_sprint_status(dest)
            if rekey_mapping is not None:
                # Judge the twin THROUGH the map: a done row whose key moved is
                # the same row, not a dropped one. Statuses carry unchanged.
                existing = {rekey_mapping.get(k, k): v for k, v in existing.items()}
            # Story 107.1: a stale-slug copy of a story the twin already records never
            # reaches the twin, whatever the flags: nothing regresses by leaving it out.
            before_drop = statuses
            statuses, dropped, kept_ahead = drop_stale_feed_keys(src, statuses, existing)
            if dropped:
                print(f"  DROPPED   {key}: {len(dropped)} stale-slug key(s) the tracked twin "
                      f"carries under another slug, removed from the Tier-3 feed (a re-key "
                      f"goes through --rekey)")
                _print_stale_keys(dropped, before_drop, existing)
            if kept_ahead:
                print(f"  KEPT      {key}: {len(kept_ahead)} stale-slug key(s) further along "
                      f"than the twin's key for their number; re-key them with --rekey")
                _print_stale_keys(kept_ahead, before_drop, existing)
            lost = regressions(existing, statuses)
            # Repair triggers on EITHER a terminal regression or a key the feed has
            # simply lost. The first cut keyed only on regression, so a feed already
            # carrying every `done` still silently dropped the twin's seven
            # `epic-N-retrospective: optional` rows — absence is loss whatever the state.
            missing = [k for k in existing if k not in statuses]
            if (lost or missing) and not args.allow_regression:
                lost_report = list(lost)
                missing_report = list(missing)
                merged, lost, missing = repair_feed(src, statuses, existing)
                assert merged is not None
                lost_keys = {k for k, _old, _new in lost_report}
                missing_only = [k for k in missing_report if k not in lost_keys]
                print(f"  REPAIRED  {key}: restored {len(lost_report)} regressed + "
                      f"{len(missing_only)} missing key(s) into the Tier-3 feed from the "
                      f"tracked twin")
                _print_repaired_keys(lost_report, missing_report, existing, statuses)
                statuses = merged
                lost = []
                missing = []
            if lost or missing:
                if lost:
                    detail = ", ".join(f"{k} ({old} -> {new})" for k, old, new in lost)
                    label = "un-finish"
                else:
                    detail = ", ".join(sorted(missing))
                    label = "drop"
                if not args.allow_regression:
                    refused.append(
                        f"{key} — feed would {label} {len(lost or missing)} "
                        f"twin key(s): {detail}"
                    )
                    continue
                print(f"  WARNING   {key}: --allow-regression, {label}ing "
                      f"{len(lost or missing)} key(s): {detail}")

        statuses = apply_epic_rollups(statuses)
        text = render(key, rel, statuses)
        if dest.is_file() and dest.read_text(encoding="utf-8") == text:
            unchanged.append(f"{key} ({len(statuses)})")
            continue

        _write_ledger_locked(dest, text)
        wrote.append(f"{key} ({len(statuses)})")

    print(f"sprint-status ledger sync — wrote {len(wrote)}, unchanged {len(unchanged)}, "
          f"skipped {len(skipped)}, refused {len(refused)}")
    for label, items in (("wrote", wrote), ("unchanged", unchanged),
                         ("skipped", skipped), ("refused", refused)):
        for i in items:
            print(f"  {label:9} {i}")
    if refused:
        print("\nREFUSED: the Tier-3 feed would move a protected twin key backwards.\n"
              "A bare sync repairs feed-behind-twin drift automatically; this refusal\n"
              "means the feed would un-finish the twin. Pass --allow-regression only\n"
              "when the tracked twin is genuinely the wrong one.")
        return 1
    if not wrote and not unchanged:
        print("\nNOTHING promoted — every feed was missing or unparseable.")
        return 1
    return 0


def _write_ledger_locked(dest: Path, text: str) -> None:
    """Write ``dest`` under ``FsPort.acquire_advisory_lock`` when
    ``pyforge.marshal`` is importable (Story 15.2 / FR-139 / AD-42).

    Concurrent ``marshal land`` promotions and this script must serialize on
    the SAME lock primitive — never a second lock implementation. When
    marshal is absent (plain ``local-recipes`` env), fall back to a direct
    write: the land path still holds the lock for its own concurrent writers.

    On win32 (``pyforge-foundry-full`` installs marshal on win-64) write
    directly too, before the import (Story 136.7): marshal's acquire refuses
    there, since win32 has no ``fcntl``, so land's ledger write and
    ``deploy reconcile-completions`` refuse with their WARNs and never write
    the ledger. This script is then the ledger's one writer, and two of its
    runs at once can still overwrite each other, as before Story 136.7.
    """
    if sys.platform == "win32":
        dest.write_text(text, encoding="utf-8")
        return
    try:
        from pyforge.marshal.adapters.fs_local import FsError, LocalFs
    except ImportError:
        dest.write_text(text, encoding="utf-8")
        return

    fs = LocalFs()
    lock = None
    try:
        lock = fs.acquire_advisory_lock(dest, timeout_s=5.0)
        dest.write_text(text, encoding="utf-8")
    except FsError as exc:
        raise SystemExit(
            f"sprint-ledger-sync: cannot acquire lock on {dest}: {exc}"
        ) from exc
    finally:
        if lock is not None:
            fs.release_advisory_lock(lock)


if __name__ == "__main__":
    raise SystemExit(main())
