"""pyforge.scribe.capture — the direct-capture write path (AD-1 / AD-2 / FR-7).

`capture()` is the ONLY write path this module exposes. WHILE
``pyforge.scribe.gate.bmad_estate`` is on it writes ONLY the new record under
`<memory_root>/<type>/`; a hub listing is derived from the records when the
hub is read (SCRIBE-CAP-53, Story 73.1). WHILE the flag is off it also
appends one index line in a hub, `<memory_root>/hubs/<name>.md`. The hub is
the record type's own (`hubs/feedback.md`, `hubs/project.md`,
`hubs/reference.md`) unless the caller names another existing hub (CAP-1 as
amended 2026-11-28, Story 37.3).
`<memory_root>/MEMORY.md`, which every session imports, lists hubs only
(CAP-36) and is never read or written here; a new hub is a deliberate hand
edit with its `MEMORY.md` line, never created by a capture. It is append-only / no-clobber:
a slug collision appends a numeric suffix rather than overwriting an
existing file (AD-1). `memory_root` is always an injected `Path`, never a
hardcoded repo-relative constant, so this module has no notion of "the
repo" at all.

The whole record-file-write + index-update is one locked critical section
(`_locked()`): the hub's read-modify-write is not otherwise atomic, so
concurrent invocations (a realistic scenario -- multiple agent worktrees
capturing at once) would otherwise race and corrupt or drop entries.
`memory_root` itself must already exist (Story 1.1 scaffolds it as a
checked-in tree) -- `capture()` fails loudly rather than silently
materializing a disconnected `.agents/memory/` tree if invoked from the
wrong working directory.
"""

from __future__ import annotations

import contextlib
import hashlib
import re
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path

from pyforge.scribe.gate_flags import bmad_estate_hubs_derived
from pyforge.scribe.models import CAPTURE_TYPES, CaptureRecord, CaptureType, parse_capture_file
from pyforge.scribe.secret_scan import refuse_secrets

HUBS_DIR = "hubs"
ENTRIES_HEADING = "## Entries"
#: The tiers a feedback record's `Enforcement:` line names (Story 46.1, SCRIBE-CAP-39): a merge-bar check, a session-hook
#: denial row, or prose only.
ENFORCEMENT_TIERS = ("detector", "hook", "prose")
ENFORCEMENT_LABEL = "Enforcement:"
_ENFORCEMENT_VALUE = re.compile(r"(?P<tier>[a-z]+)\s+(?:—|--|-)\s+(?P<enforcer>\S.*)")
#: A line of a text that is an `Enforcement:` line, however it is spaced: Story 46.3's check reads the line the same way.
_ENFORCEMENT_LINE = re.compile(rf"(?m)^{ENFORCEMENT_LABEL}[^\r\n]*")
_HUB_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")

_SLUG_MAX_LEN = 60
_DESCRIPTION_MAX_LEN = 120
_LOCK_TIMEOUT_S = 10.0
#: A hub entry: `- [name](../kind/record.md) — <the record's description>`.
_HUB_ENTRY = re.compile(r"^- \[[^\]]*\]\((?P<target>[^)\s]+)\) — (?P<description>.+)$")


@dataclass(frozen=True)
class CaptureResult:
    """What `capture()` did, for the CLI layer to report back."""

    record: CaptureRecord
    path: Path
    memory_index_line: str


def capture(
    memory_root: Path,
    capture_type: CaptureType,
    text: str,
    *,
    slug: str | None = None,
    description: str | None = None,
    supersedes: str | None = None,
    hub: str | None = None,
    enforcement: str | None = None,
) -> CaptureResult:
    """Append one new record under ``memory_root/<capture_type>/`` (AD-1/AD-2/FR-7).

    By default ``name``/``description`` are derived from ``text`` — passing
    ``slug``/``description`` explicitly (Story 1.3's ``promote.py``) overrides
    that derivation so a promoted entry can keep its own rewritten
    description and a filename-derived slug instead of one re-derived from
    the (already rewritten) body text; leaving both ``None`` preserves the
    original direct-capture behavior byte-for-byte. Either way the slug is
    sanitized and collision-checked exactly the same way, and a collision
    appends a numeric suffix — the original file is never touched. Raises
    ``ValueError`` for an invalid ``capture_type``, blank ``text``, or a
    missing/malformed ``memory_root`` -- always before any filesystem write.

    ``supersedes`` (Wave 2, Story 2.3, AD-9-additive) names the ``<type>/<slug>``
    of a prior record this one replaces -- ``compile.py`` reads it to mark
    the prior node's graph validity as ended (AD-4) rather than deleting it.
    ``None`` (the default) preserves Wave 1 behavior byte-for-byte; this
    function does NOT validate that the named record exists -- that check
    belongs to the compile step, which must tolerate a dangling reference
    without crashing an unattended nightly run.

    ``hub`` (CAP-1 as amended 2026-11-28) names the hub the record belongs to
    (``None``: the type's own). WHILE the flag is on, capture writes ``hub:`` on
    the record; WHILE it is off, the hub file receives the index line. An unknown
    or malformed hub name raises ``ValueError`` before any write.

    ``enforcement`` (``"<tier> — <enforcer>"``, the tier one of ``detector``, ``hook``, ``prose``) is written as the
    record's last paragraph, ``Enforcement: <tier> — <enforcer>``, the one line a feedback record carries (Story 46.3's
    check reads it). A feedback record given none gets ``Enforcement: prose — <its description>``; a project or
    reference record gets a line only when one is given. A ``text`` that already holds the line keeps it, as the one:
    two lines, an invalid one, or one beside ``enforcement`` raise ``ValueError`` before any write.

    A ``text`` or ``description`` that holds a secret-shaped value raises
    ``SecretRefusedError`` (a ``ValueError``; Story 46.2, SCRIBE-CAP-40), before any
    write. The checked-in tree is public, so nothing a capture or a promotion
    carries may be a token, a key, a password assignment or a private-key block;
    the message names the pattern and the line, never the value.
    """
    if capture_type not in CAPTURE_TYPES:
        raise ValueError(f"invalid capture type {capture_type!r}; must be one of {CAPTURE_TYPES}")
    if not text.strip():
        raise ValueError("capture text must not be blank")
    if not memory_root.is_dir():
        raise ValueError(
            f"{memory_root} does not exist -- run `scribe capture` from the repo root "
            "(the checked-in .agents/memory/ tree must already exist)"
        )

    given = normalize_enforcement(enforcement) if enforcement is not None else None
    in_text = check_text_enforcement(text)
    if in_text is not None and given is not None:
        raise ValueError(
            f"the text already holds an {ENFORCEMENT_LABEL} line and --enforcement is given as well; "
            "pass the line in one place, not both"
        )
    refuse_secrets(text=text, description=description, enforcement=enforcement)

    with _locked(memory_root):
        hub_path = _require_hub(memory_root, hub if hub is not None else capture_type)

        type_dir = memory_root / capture_type
        type_dir.mkdir(parents=True, exist_ok=True)

        base_slug = _slugify(slug) if slug is not None else _slugify(text)
        final_slug = _unique_slug(type_dir, base_slug)
        final_description = _truncate(description if description is not None else text, _DESCRIPTION_MAX_LEN)
        body = canonical_text(text).strip()
        if given is not None:
            body += f"\n\n{ENFORCEMENT_LABEL} {given}"
        elif capture_type == "feedback" and in_text is None:
            body += f"\n\n{ENFORCEMENT_LABEL} {default_enforcement(final_description)}"
        hub_name = hub if hub is not None else capture_type
        record = CaptureRecord(
            type=capture_type,
            name=final_slug,
            description=final_description,
            text=body,
            supersedes=supersedes,
            hub=hub_name,
        )

        path = type_dir / f"{final_slug}.md"
        path.write_text(record.to_frontmatter() + "\n" + body + "\n", encoding="utf-8")

        index_line = f"- [{final_slug}](../{capture_type}/{final_slug}.md) — {final_description}"
        if not bmad_estate_hubs_derived():
            _append_hub_line(hub_path, index_line)

    return CaptureResult(record=record, path=path, memory_index_line=index_line)


@contextlib.contextmanager
def _locked(memory_root: Path):
    """Serialize concurrent `capture()` calls against the same `memory_root`.

    A cross-platform advisory lock on a fixed lock file -- stdlib only
    (``fcntl`` on POSIX, ``msvcrt`` on Windows), no new dependency. This is
    the fix for the reproduced concurrent-capture data loss: without it,
    two processes race a hub's read-modify-write and silently drop
    each other's index lines (or corrupt a section heading entirely).

    The lock file itself lives in the OS temp dir, keyed by `memory_root`'s
    resolved path, never inside `memory_root` -- `capture()` writes ONLY
    under `<memory_root>/<type>/` plus one hub (AD-2/FR-7), and the
    legacy spec's Story 1 AC is explicit that `.agents/memory/`'s
    `.gitignore` stays untouched (everything there is intentionally
    tracked), so a stray runtime artifact must not land in that tree.
    """
    root_key = hashlib.sha256(str(memory_root.resolve()).encode("utf-8")).hexdigest()[:16]
    lock_path = Path(tempfile.gettempdir()) / f"pyforge-scribe-{root_key}.lock"
    lock_file = open(lock_path, "a+")
    deadline = time.monotonic() + _LOCK_TIMEOUT_S
    try:
        if sys.platform == "win32":
            import msvcrt

            while True:
                try:
                    lock_file.seek(0)  # lock a consistent byte-0 region across processes
                    msvcrt.locking(lock_file.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError:
                    if time.monotonic() > deadline:
                        raise TimeoutError(f"timed out waiting for capture lock: {lock_path}") from None
                    time.sleep(0.05)
            try:
                yield
            finally:
                lock_file.seek(0)
                msvcrt.locking(lock_file.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl

            while True:
                try:
                    fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() > deadline:
                        raise TimeoutError(f"timed out waiting for capture lock: {lock_path}") from None
                    time.sleep(0.05)
            try:
                yield
            finally:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)
    finally:
        lock_file.close()


def normalize_enforcement(value: str) -> str:
    """``"<tier> — <enforcer>"`` with the dash an em dash and the spaces collapsed; ``ValueError`` when it is not one.

    The tier is one of ``ENFORCEMENT_TIERS``; ``--`` and ``-`` are accepted for the dash, since an em dash is
    awkward to type. The enforcer is one line.
    """
    if "\n" in value or "\r" in value:
        raise ValueError(f"an enforcement is one line, '<tier> — <enforcer>' with the tier one of {_tiers()}")
    match = _ENFORCEMENT_VALUE.fullmatch(" ".join(value.split()))
    if match is None or match["tier"] not in ENFORCEMENT_TIERS:
        raise ValueError(f"an enforcement is '<tier> — <enforcer>' with the tier one of {_tiers()}; got {value!r}")
    return f"{match['tier']} — {match['enforcer']}"


def default_enforcement(description: str) -> str:
    """What a feedback record with no enforcement carries: prose only, the enforcer being its own description."""
    return f"prose — {description}"


def _tiers() -> str:
    return ", ".join(ENFORCEMENT_TIERS)


def text_enforcement_lines(text: str) -> list[str]:
    """Every line of `text` that starts `Enforcement:`, as written."""
    return _ENFORCEMENT_LINE.findall(text)


def check_text_enforcement(text: str) -> str | None:
    """The one `Enforcement:` line `text` holds, as ``"<tier> — <enforcer>"``; `None` when it holds none.

    ``ValueError`` when it holds two, or one that is not a tier and an enforcer (the same grammar as ``--enforcement``).
    """
    lines = text_enforcement_lines(text)
    if len(lines) > 1:
        raise ValueError(f"the text holds {len(lines)} {ENFORCEMENT_LABEL} lines; a record carries exactly one")
    if not lines:
        return None
    try:
        return normalize_enforcement(lines[0].removeprefix(ENFORCEMENT_LABEL))
    except ValueError as exc:
        raise ValueError(f"the text's {ENFORCEMENT_LABEL} line is invalid: {exc}") from exc


def canonical_text(text: str) -> str:
    """`text` with its one `Enforcement:` line written as ``Enforcement: <tier> — <enforcer>``, every other byte as it was.

    That is the one form Story 46.3's check reads (one space either side of an em dash), whether the line was typed with
    ``-`` or ``--``, with extra spaces, or with none after the colon. ``ValueError`` as ``check_text_enforcement``.
    """
    value = check_text_enforcement(text)
    if value is None:
        return text
    return _ENFORCEMENT_LINE.sub(lambda _match: f"{ENFORCEMENT_LABEL} {value}", text, count=1)


def hub_names(memory_root: Path) -> list[str]:
    """The hubs under ``memory_root/hubs/``, by name, sorted."""
    return sorted(path.stem for path in (memory_root / HUBS_DIR).glob("*.md"))


def record_hubs(memory_root: Path, record_rel: str) -> list[str]:
    """The hubs a record belongs to: its ``hub:`` field, else every hub file that lists it."""
    path = memory_root / record_rel
    try:
        record = parse_capture_file(path)
    except ValueError:
        record = None
    if record is not None and record.hub:
        return [record.hub]
    return _hubs_listing_record(memory_root, record_rel)


def record_hub_name(memory_root: Path, record_rel: str) -> str | None:
    """The one hub a record belongs to, or None when it has none or more than one."""
    hubs = record_hubs(memory_root, record_rel)
    if len(hubs) == 1:
        return hubs[0]
    return None


def read_hub(memory_root: Path, name: str) -> str:
    """The hub text whose ``## Entries`` listing is derived from the records (SCRIBE-CAP-53)."""
    hub_path = _require_hub(memory_root, name)
    lines = hub_path.read_text(encoding="utf-8").splitlines()
    heading_idx = lines.index(ENTRIES_HEADING)
    body_end = len(lines)
    for i in range(heading_idx + 1, len(lines)):
        if lines[i].startswith("## "):
            body_end = i
            break
    entries = _derived_hub_entries(memory_root, name)
    body = [""] + entries if entries else [""]
    tail = [""] + lines[body_end:] if body_end < len(lines) else []
    return "\n".join(lines[: heading_idx + 1] + body + tail).rstrip("\n") + "\n"


def _derived_hub_entries(memory_root: Path, hub: str) -> list[str]:
    """One listing line per record assigned to ``hub``, ordered by type then slug."""
    entries: list[tuple[str, str, str]] = []
    for capture_type in CAPTURE_TYPES:
        type_dir = memory_root / capture_type
        if not type_dir.is_dir():
            continue
        for path in sorted(type_dir.glob("*.md")):
            rel = f"{capture_type}/{path.name}"
            if hub not in record_hubs(memory_root, rel):
                continue
            try:
                record = parse_capture_file(path)
            except ValueError:
                continue
            line = f"- [{record.name}](../{capture_type}/{record.name}.md) — {record.description}"
            entries.append((capture_type, record.name, line))
    return [line for _type, _name, line in entries]


def _hubs_listing_record(memory_root: Path, record_rel: str) -> list[str]:
    """Hub names whose on-disk listing still links ``record_rel`` (legacy records with no ``hub:``)."""
    found: list[str] = []
    target = f"../{record_rel}"
    for name in hub_names(memory_root):
        text = (memory_root / HUBS_DIR / f"{name}.md").read_text(encoding="utf-8")
        for line in text.splitlines():
            match = _HUB_ENTRY.match(line)
            if match is not None and match["target"] == target:
                found.append(name)
                break
    return found


def _require_hub(memory_root: Path, name: str) -> Path:
    """The hub's path; fail before writing anything if it is unknown or has no `## Entries` heading."""
    path = memory_root / HUBS_DIR / f"{name}.md"
    if not _HUB_NAME.fullmatch(name) or not path.is_file():
        known = ", ".join(hub_names(memory_root)) or "none"
        raise ValueError(f"unknown hub {name!r}; the hubs under {memory_root / HUBS_DIR} are: {known}")
    if ENTRIES_HEADING not in path.read_text(encoding="utf-8").splitlines():
        raise ValueError(f"{path} is missing the {ENTRIES_HEADING!r} heading")
    return path


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    slug = slug[:_SLUG_MAX_LEN].strip("-")
    return slug or "capture"


def _unique_slug(type_dir: Path, base_slug: str) -> str:
    slug = base_slug
    suffix = 1
    while (type_dir / f"{slug}.md").exists():
        suffix += 1
        slug = f"{base_slug}-{suffix}"
    return slug


def _truncate(text: str, limit: int) -> str:
    collapsed = " ".join(text.split())
    if len(collapsed) <= limit:
        return collapsed
    return collapsed[: limit - 1].rstrip() + "…"


def _append_hub_line(hub_path: Path, index_line: str) -> None:
    """Add exactly one new line as the last entry under the hub's `## Entries` heading."""
    lines = hub_path.read_text(encoding="utf-8").splitlines()
    heading_idx = lines.index(ENTRIES_HEADING)

    body_end = len(lines)
    for i in range(heading_idx + 1, len(lines)):
        if lines[i].startswith("## "):
            body_end = i
            break

    # Every existing line stays byte for byte (blank lines that group entries included), so the
    # landing heal reads the change as an append (marshal Story 128.1); only trailing blanks move.
    body = lines[heading_idx + 1 : body_end]
    while body and not body[-1].strip():
        body.pop()
    if not body:
        body = [""]
    body.append(index_line)

    tail = [""] + lines[body_end:] if body_end < len(lines) else []
    new_lines = lines[: heading_idx + 1] + body + tail
    hub_path.write_text("\n".join(new_lines).rstrip("\n") + "\n", encoding="utf-8")
