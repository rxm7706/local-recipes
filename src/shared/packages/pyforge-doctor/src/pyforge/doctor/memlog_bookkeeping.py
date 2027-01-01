"""DOCTOR-CAP-123 (Story 95.1): read-only bookkeeping classification and merged memlog reads.

WHILE ``pyforge.doctor.parallel_planning`` is on, the estate memlog script writes a
bookkeeping entry to ``story-<slug>-bookkeeping.md`` beside the Story file. A
reader of an initiative ``.memlog.md`` merges every such file under that
initiative with the memlog. Writes stay in ``scripts/memlog.py``: this package
is read-only (NFR-1).
"""

from __future__ import annotations

import re
from pathlib import Path

from pyforge.doctor.parallel_planning import PARALLEL_PLANNING_FLAG

BOOKKEEPING_SUFFIX = "-bookkeeping.md"
_STORY_LANDED = re.compile(r"Story \d+\.\d+ landed")
_BOOKKEEPING_GLOB = "story-*-bookkeeping.md"


def bookkeeping_path(story_file: Path) -> Path:
    """``story-<slug>-bookkeeping.md`` beside ``story_file``."""
    return story_file.with_name(f"{story_file.stem}{BOOKKEEPING_SUFFIX}")


def entry_is_bookkeeping(tag_inner: str, text: str) -> bool:
    """True for a surface-reconcile or marshal-landing ``(event…)`` line."""
    kind = tag_inner.split(" by ", 1)[0].strip()
    if kind != "event":
        return False
    body = text.lstrip()
    return body.startswith("Surface reconcile") or bool(_STORY_LANDED.match(body))


def resolve_story_file(memlog: Path, story: str | None = None) -> Path | None:
    """The Story file a bookkeeping write belongs to: ``story`` as a path or slug."""
    if not story:
        return None
    initiative = memlog.parent
    candidate = Path(story)
    if candidate.is_file():
        return candidate
    slug = story if story.startswith("story-") else f"story-{story}"
    if not slug.endswith(".md"):
        slug = f"{slug}.md"
    matches = sorted(initiative.glob(f"tickets/epic-*/tickets/{slug}"))
    if len(matches) == 1:
        return matches[0]
    return None


def per_story_files(memlog: Path) -> tuple[Path, ...]:
    """Every ``story-*-bookkeeping.md`` under the initiative that owns ``memlog``."""
    initiative = memlog.parent
    if not initiative.is_dir():
        return ()
    return tuple(sorted(initiative.glob(f"tickets/epic-*/tickets/{_BOOKKEEPING_GLOB}")))


def read_memlog(memlog: Path) -> str:
    """The shared memlog merged with every per-Story bookkeeping file under its initiative."""
    chunks: list[str] = []
    if memlog.is_file():
        try:
            chunks.append(memlog.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            pass
    for path in per_story_files(memlog):
        try:
            extra = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if extra.strip():
            chunks.append(extra)
    if not chunks:
        return ""
    return "\n".join(chunk.rstrip("\n") for chunk in chunks) + "\n"


__all__ = (
    "BOOKKEEPING_SUFFIX",
    "PARALLEL_PLANNING_FLAG",
    "bookkeeping_path",
    "entry_is_bookkeeping",
    "per_story_files",
    "read_memlog",
    "resolve_story_file",
)
