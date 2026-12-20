"""pyforge.scribe.promote — the promotion boundary (FR-3/FR-4, AD-2, Story 1.3).

Scans a user-local Claude Code auto-memory directory (foreign input, never
written to by this module -- AD-2), classifies each entry, and drafts a
mechanical "team voice" rewrite for the entries worth promoting. Nothing
under `.agents/memory/` changes until the caller has shown the resulting
`PromotionProposal` to a human and gotten an explicit yes back —
`apply_promotion()` is the only function here that writes anything, and it
writes exclusively through `capture()` (capture.py's locked, no-clobber
write path), never directly.

Classification is strict priority order, first match wins:
  1. `promoted: true` (either frontmatter shape, any indentation)  -> already-promoted
  2. unparseable frontmatter, a backtick-quoted path under one of the
     known repo prefixes that does not exist on disk, or a `hub:` the
     team memory does not have                                     -> stale
  3. `description` contains a personal-tone keyword                -> personal
  4. a landing receipt (Story 46.2, SCRIBE-CAP-40; the two rules
     `description-is-a-receipt` and `body-is-mostly-receipts`)     -> receipt
  5. a project note that marks its own state finished or in flight
     (`finished-status`, `in-flight-handoff`)                      -> spent
  6. everything else                                               -> team-relevant

A team-relevant entry is filed under a topic hub, never only its type's hub (Story 46.2): the hub its
frontmatter names (`hub: <name>`), else the hub whose title and `Read when:` line best match the note, else
the type hub, and the proposal says which and why.

The team-voice rewrite (`rewrite_team_voice()`) is pure regex/string
manipulation -- no LLM or network call (AD-6: `promote.py` is scoped under
AD-2 only; `LLMAdapter` belongs exclusively to `recall.py`, Wave 2). It is
deliberately narrow: first-person "I prefer"/"I want" framing, "(the) user
prefers" framing, and parenthetical asides that contain a bare git-short-hash
token are stripped; everything else -- paths, commands, backticked
identifiers, `**Why:**`/`**How to apply:**` labels -- is left untouched. An
imperfect mechanical rewrite is caught at the human confirm step, not
silently shipped.

Pointer-stub write-back (Story 1.4): once an entry's promoted content is
durably written via `capture()`, `apply_promotion()` overwrites the SOURCE
user-local file in place with a pointer stub (`promoted: true` frontmatter +
a one-line redirect naming where the content actually landed), and, since Story 46.2,
the note's original body below that pointer line. That marker
is what makes classification's `already-promoted` branch (above) fire on
the next `--promote` invocation -- re-running promotion is then a no-op for
that entry: no re-proposal, no re-write, no duplicate `.agents/memory/`
file (FR-6).

The default source is the auto-memory folder of the repository's PRIMARY checkout (Story 46.2): every
worktree of a repository shares that one folder, and the folder a linked worktree's own path would name
does not exist.

A promotion refuses before any write when a team-relevant note's text holds a secret-shaped value
(`pyforge.scribe.secret_scan`).
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal

from pyforge.scribe.capture import (
    _DESCRIPTION_MAX_LEN,
    HUBS_DIR,
    CaptureResult,
    _truncate,
    canonical_text,
    check_text_enforcement,
    hub_names,
)
from pyforge.scribe.capture import capture as capture_write
from pyforge.scribe.models import CAPTURE_TYPES, TEAM_MEMORY_DIR, CaptureType, _unescape
from pyforge.scribe.secret_scan import SecretFinding, SecretRefusedError, scan_text

#: The start of the reason of a note the scan could not read; the lag report names each such note.
UNREADABLE_PREFIX = "unreadable: "

Classification = Literal["team-relevant", "personal", "already-promoted", "stale", "receipt", "spent"]

#: `description` substrings (case-insensitive) that mark an entry as personal
#: taste rather than a team-wide rule -- validated against the one worked
#: example in the epics AC + legacy spec ("a terseness/tone preference") and
#: this corpus's own `feedback_no_courtesy_comments.md` (description contains
#: "terse").
_PERSONAL_KEYWORDS: tuple[str, ...] = (
    "terse",
    "terseness",
    "tone",
    "verbosity",
    "communication style",
    "emoji",
)

#: Backtick-quoted paths are only checked for staleness when they start with
#: one of these repo-relative prefixes -- bounds false positives from
#: unrelated backticked text in prose.
_STALE_PATH_PREFIXES: tuple[str, ...] = (
    "src/",
    "recipes/",
    "docs/",
    ".claude/",
    ".agents/",
    "_bmad/",
    "_bmad-output/",
    "pixi.toml",
)

_BACKTICK_RE = re.compile(r"`([^`]+)`")
#: A parenthetical aside containing a bare 7-40 hex-char token (the concrete
#: shape this repo's own entries use, e.g. "(commit `31eb4e6bba`)") gets
#: dropped whole, including the whitespace immediately before it.
_HASH_PARENTHETICAL_RE = re.compile(r"\s*\([^()]*\b[0-9a-fA-F]{7,40}\b[^()]*\)")
_I_PREFER_RE = re.compile(r"\bI (?:prefer|want)\s+")
_USER_PREFERS_RE = re.compile(r"\b(?:the )?user prefers\s+", re.IGNORECASE)
_MULTI_SPACE_RE = re.compile(r"[ \t]{2,}")

# --- Story 46.2 (SCRIBE-CAP-40): a landing receipt and spent state are not rules -------------------------------------
# Each rule below is named, and the reason a proposal prints names the rule that fired, so a human at the confirm step
# can read why a note was left out. A false `receipt` or `spent` hides a note from promotion; the proposal still lists it
# with its reason, and the note's author opts back in with `hub: <name>` (it is filed on purpose) or `promote: true` in
# its frontmatter, which `_classify_one` reads before either check and names in the proposal.

#: A pull-request number: `#12` to `#12345`, alone or after `PR`. The bare words `PR` and `pull request` are not an id:
#: a rule about pull requests names no number.
_PR_REF_RE = re.compile(r"(?<![\w/&])#\d{2,5}\b")
#: A commit id: 7-40 hex characters holding at least one digit and one letter (so "deadbeef" and "20310203" are not ids).
_COMMIT_RE = re.compile(r"\b(?=[0-9a-f]*\d)(?=[0-9a-f]*[a-f])[0-9a-f]{7,40}\b")
#: A verb that says something landed: merged, landed, shipped, delivered, closed, resolved, or `merge <commit id>`.
_LANDING_VERB_RE = re.compile(
    r"(?i)\b(?:merged|landed|shipped|delivered|closed|resolved)\b|\bmerge\s+(?:commit\s+)?`?[0-9a-f]{7,40}"
)
_ROW_TOKEN = r"(?:DW-[\w.-]+|rows?|stories|story\s+\d+(?:\.\d+)?)"
#: A closed row or story: "story 9.9 closed", "closed row DW-x-1".
_CLOSED_ROW_RE = re.compile(rf"(?i)\b(?:closed|resolved)\b.*\b{_ROW_TOKEN}\b|\b{_ROW_TOKEN}\b.*\b(?:closed|resolved)\b")
#: A body is mostly receipts when at least this many of its non-empty lines are receipts, and they are at least
#: half of those lines.
_RECEIPT_MIN_LINES = 2

#: A status word an author writes in capitals to say a project's state is over, or a phrase that says so in prose.
_FINISHED_STATUS_RE = re.compile(
    r"\b(?:DONE|COMPLETE|COMPLETED|RESOLVED|CLOSED|LANDED|SHIPPED|MERGED|DELIVERED|SUPERSEDED|ABANDONED|OBSOLETE|RETIRED)\b"
    r"|(?i:\b(?:already[- ]landed|already merged|fully shipped|all work shipped|kept as history|drained to zero"
    r"|(?:is|are) on main|completed\s+\d{4}-\d{2}-\d{2})\b)"
)
#: A phrase that marks a note as the state of a session, a snapshot or a queue: it is spent once the work moves on.
_IN_FLIGHT_RE = re.compile(
    r"(?i)\b(?:START HERE|READ FIRST|session[- ](?:close|closed|pause|paused|log|end|baseline)|hand-?off"
    r"|resume (?:point|at|from)|punch list|queued for|next session|wind-down|as of \d{4}-\d{2}-\d{2}"
    r"|\d{4}-\d{2}-\d{2} close)\b"
)

_STOPWORDS = frozenset(
    "the and for with from that this when into over each any all are was were not one its your you can may "
    "read reading write writing run running change changing edit editing use using file files fits fit "
    "before after only never always must should".split()
)
#: A topic hub is chosen only on a firm match (review round, LOW-1: a thin match filed about one rule in five under the
#: wrong hub, and a confirm is all-or-nothing): at least this many of the hub's distinctive words (those no other hub
#: shares) match the note's, at least this many of them in the note's own description or name, and at least this much
#: weight in all, a description or name word weighing 3 and a body word 1. Anything thinner falls back to the type hub,
#: which a note's `hub:` overrides.
_HUB_MIN_WORDS = 2
_HUB_MIN_DESCRIBED = 2
_HUB_MIN_SCORE = 6


@dataclass(frozen=True)
class ClassifiedEntry:
    """One user-local entry after classification (+ draft, if team-relevant)."""

    source_path: Path
    classification: Classification
    reason: str
    capture_type: CaptureType | None = None
    slug: str | None = None
    target_path: Path | None = None
    rewritten_text: str | None = None
    rewritten_description: str | None = None
    memory_index_line: str | None = None
    #: The topic hub the record is filed under, and why (Story 46.2); `None` unless team-relevant.
    hub: str | None = None
    hub_reason: str | None = None


@dataclass(frozen=True)
class PromotionProposal:
    """The full scan result -- every entry, classified, plus drafts for the
    team-relevant ones. Nothing here has been written to disk."""

    source_root: Path
    entries: tuple[ClassifiedEntry, ...]

    @property
    def promotable(self) -> tuple[ClassifiedEntry, ...]:
        return tuple(e for e in self.entries if e.classification == "team-relevant")


def primary_checkout(start: Path) -> Path:
    """The primary checkout of the repository `start` sits in, or `start` itself when no repository holds it.

    A linked worktree's `.git` is a file (`gitdir: <primary>/.git/worktrees/<name>`) and that directory's
    `commondir` names the shared `.git`, whose parent is the primary checkout. Read as files, with no `git`
    process, so the answer never depends on the environment git exports to a hook. A `.git` file with no
    `commondir` (a submodule) or a shared git directory not named `.git` leaves the checkout its own root.
    """
    for directory in (start, *start.parents):
        marker = directory / ".git"
        if marker.is_dir():
            return directory
        if not marker.is_file():
            continue
        try:
            lines = marker.read_text(encoding="utf-8").splitlines()
            pointer = lines[0].partition(":")[2].strip() if lines and lines[0].startswith("gitdir:") else ""
            gitdir = (directory / pointer) if pointer else None
            commondir = gitdir / "commondir" if gitdir is not None else None
            if gitdir is None or commondir is None or not commondir.is_file():
                return directory
            common = (gitdir / commondir.read_text(encoding="utf-8").strip()).resolve()
        except OSError, UnicodeDecodeError:
            return directory
        return common.parent if common.name == ".git" else directory
    return start


def default_user_local_root() -> Path:
    """Claude Code's per-project auto-memory dir for the current repository.

    Empirically reverse-engineered from this repo's own
    `~/.claude/projects/` listing: every character in the absolute path
    that is not `[A-Za-z0-9]` becomes a literal `-` (one-for-one, not
    collapsed) -- e.g. `/home/x/.bmad-loops/y` encodes to
    `-home-x--bmad-loops-y` (the `/` before `.bmad-loops` and the `.` both
    become `-`, landing as a doubled hyphen). The path encoded is the
    repository's PRIMARY checkout (`primary_checkout()`), not the working directory:
    every worktree of a repository shares that one folder, and the folder a linked
    worktree's own path would name does not exist (Story 46.2, SCRIBE-CAP-40). Outside a
    repository it is the working directory, as before. `--source` is the escape
    hatch if this heuristic is ever wrong or Claude Code's scheme changes.
    """
    encoded = re.sub(r"[^A-Za-z0-9]", "-", str(primary_checkout(Path.cwd())))
    return Path.home() / ".claude" / "projects" / encoded / "memory"


def classify_and_draft(source_root: Path, memory_root: Path, repo_root: Path) -> PromotionProposal:
    """Scan every `*.md` in `source_root`, classify it, and draft a
    team-voice rewrite for each `team-relevant` entry.

    Read-only: nothing is written anywhere, including under `memory_root`
    (only consulted to preview a collision-free slug/target path) and
    `source_root` itself. `repo_root` is only used for the stale-path
    existence check. Raises `ValueError` if `source_root` does not exist --
    before any read.
    """
    if not source_root.is_dir():
        raise ValueError(
            f"{source_root} does not exist -- pass --source to point at the correct user-local auto-memory directory"
        )

    claimed_slugs: dict[str, set[str]] = {t: set() for t in CAPTURE_TYPES}
    hubs = _read_hubs(memory_root)
    entries = tuple(
        _classify_one(path, memory_root, repo_root, claimed_slugs, hubs) for path in sorted(source_root.glob("*.md"))
    )
    return PromotionProposal(source_root=source_root, entries=entries)


def apply_promotion(memory_root: Path, proposal: PromotionProposal) -> list[CaptureResult]:
    """Write every `team-relevant` entry in `proposal` via `capture()` --
    the only write path into `.agents/memory/` (AD-2) -- then rewrite each
    entry's SOURCE user-local file to a pointer stub (FR-5, Story 1.4) so a
    later `--promote` re-scan classifies it `already-promoted` and skips it
    (FR-6). The stub names the file `capture()` actually wrote
    (`result.path`), not the pre-write preview slug -- `capture()` runs its
    own independent collision check at write time, so this is the only
    value guaranteed to match reality.
    """
    refuse_secret_notes(proposal)  # before the first write: a promotion that holds a secret writes nothing
    refuse_bad_enforcement_notes(proposal)  # and neither does one with a line capture would refuse half-way through
    results: list[CaptureResult] = []
    for entry in proposal.promotable:
        result = capture_write(
            memory_root,
            entry.capture_type,
            entry.rewritten_text,
            slug=entry.slug,
            description=entry.rewritten_description,
            hub=entry.hub,
        )
        write_pointer_stub(entry.source_path, entry.capture_type, result.path.stem)
        results.append(result)
    return results


def secret_findings(proposal: PromotionProposal) -> list[tuple[Path, SecretFinding]]:
    """Every secret-shaped value in a team-relevant note, by note and line, never the value; one finding per match.

    The whole note is scanned once, frontmatter included: the rewrite that lands under `.agents/memory/` only removes
    text from it, and the note is what the pointer stub keeps, so a note that holds a secret is the one to clean first.
    """
    return [
        (entry.source_path, finding)
        for entry in proposal.promotable
        for finding in scan_text(entry.source_path.read_bytes().decode("utf-8", errors="replace"), where="note")
    ]


def refuse_bad_enforcement_notes(proposal: PromotionProposal) -> None:
    """Raise one `ValueError` naming every promotable note whose `Enforcement:` line `capture()` would refuse.

    `capture()` checks the line per note, so a bad one in the middle of a batch would write and stub the notes before
    it and stop; this checks every note first, so a bad line writes and stubs nothing.
    """
    problems: list[str] = []
    for entry in proposal.promotable:
        try:
            check_text_enforcement(entry.rewritten_text or "")
        except ValueError as exc:
            problems.append(f"{entry.source_path.name}: {exc}")
    if problems:
        raise ValueError("refused: " + "; ".join(problems) + " -- nothing was written")


def refuse_secret_notes(proposal: PromotionProposal) -> None:
    """Raise `SecretRefusedError` naming each note and pattern (never a value) when any promotable note holds a secret."""
    found = secret_findings(proposal)
    if found:
        raise SecretRefusedError([f"{path.name}: {finding.describe()}" for path, finding in found])


def write_pointer_stub(
    source_path: Path,
    capture_type: CaptureType,
    slug: str,
    *,
    promoted_date: str | None = None,
) -> None:
    """Overwrite `source_path` in place with a pointer-stub (FR-5) that keeps the original body.

    Fixed flat frontmatter shape regardless of the source file's original
    shape -- `_parse_frontmatter_fields()` already flattens either shape on
    read, so a fixed shape here is sufficient and simpler than trying to
    preserve the original. The pointer line follows it, and the note's original body follows
    that, byte for byte (Story 46.2, SCRIBE-CAP-40): the team-voice rewrite is the record's, so the note
    keeps its own text. A source that is already a stub keeps the body below its own pointer line, so
    calling this twice with the same arguments is idempotent: byte-identical output both times, never a
    stub nested in a stub.
    """
    date_str = promoted_date if promoted_date is not None else _today_iso()
    target = f"{TEAM_MEMORY_DIR}/{capture_type}/{slug}.md"
    kept = _kept_body(source_path.read_bytes().decode("utf-8", errors="replace"))
    stub = (
        "---\n"
        f"type: {capture_type}\n"
        "promoted: true\n"
        f"promoted_date: {date_str}\n"
        "---\n"
        f"Promoted to `{target}` on {date_str}.\n"
        f"{kept}"
    )
    source_path.write_bytes(stub.encode("utf-8"))


def _body_start(raw: str) -> int | None:
    """The offset just past the closing `---` line of `raw`'s frontmatter, or `None` when it has none."""
    lines = raw.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return None
    offset = len(lines[0])
    for line in lines[1:]:
        offset += len(line)
        if line.strip() == "---":
            return offset
    return None


def _kept_body(raw: str) -> str:
    """What a stub keeps: the original body, or, for a source that is already a stub, what sits below its pointer line."""
    start = _body_start(raw)
    if start is None:
        return raw
    fields = _parse_frontmatter_fields(raw[:start])
    below = raw[start:]
    if fields.get("promoted", "").strip().lower() == "true":
        return below.partition("\n")[2]
    return below


def _today_iso() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def rewrite_team_voice(text: str) -> str:
    """Mechanically rewrite one entry's text into team voice (FR-4, AD-6).

    No LLM/network call -- pure regex. Strips first-person "I prefer"/"I
    want" framing, drops "(the) user prefers" framing, and drops
    parenthetical asides containing a bare git-short-hash token (7-40 hex
    chars). Everything else -- paths, commands, backticked identifiers,
    `**Why:**`/`**How to apply:**` labels -- is left untouched.
    """
    result = _HASH_PARENTHETICAL_RE.sub("", text)
    result = _I_PREFER_RE.sub("", result)
    result = _USER_PREFERS_RE.sub("", result)
    result = _MULTI_SPACE_RE.sub(" ", result)
    return result.strip()


def _classify_one(
    path: Path,
    memory_root: Path,
    repo_root: Path,
    claimed_slugs: dict[str, set[str]],
    hubs: dict[str, "_Hub"],
) -> ClassifiedEntry:
    try:
        raw = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        # The note is named and skipped, never a bare decode error that ends the scan (review round, LOW-5).
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason=f"{UNREADABLE_PREFIX}not UTF-8 text ({exc.reason} at byte {exc.start})",
        )
    except OSError as exc:
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason=f"{UNREADABLE_PREFIX}{exc.strerror or type(exc).__name__}",
        )
    split = _split_frontmatter(raw)
    if split is None:
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason="malformed frontmatter: missing closing '---' delimiter",
        )
    frontmatter, body = split
    fields = _parse_frontmatter_fields(frontmatter)

    if fields.get("promoted", "").strip().lower() == "true":
        return ClassifiedEntry(
            source_path=path,
            classification="already-promoted",
            reason="already carries promoted: true",
        )

    capture_type = fields.get("type")
    if capture_type not in CAPTURE_TYPES:
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason=f"malformed frontmatter: missing or invalid type {capture_type!r}",
        )

    named_hub = fields.get("hub")
    if named_hub is not None and named_hub not in hub_names(memory_root):
        known = ", ".join(hub_names(memory_root)) or "none"
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason=f"names unknown hub {named_hub!r}; the hubs under {memory_root / HUBS_DIR} are: {known}",
        )

    missing_path = _find_missing_repo_path(body, repo_root)
    if missing_path is not None:
        return ClassifiedEntry(
            source_path=path,
            classification="stale",
            reason=f"references missing path `{missing_path}`",
        )

    description = fields.get("description", "")
    matched_keyword = _matched_personal_keyword(description)
    if matched_keyword is not None:
        return ClassifiedEntry(
            source_path=path,
            classification="personal",
            reason=f"description matches personal-tone keyword {matched_keyword!r}",
        )

    # The author's opt-out, read before the receipt and spent checks and named in the proposal: a note that names its hub
    # was filed on purpose, and `promote: true` says the same without choosing a hub.
    opt_out = (
        f"hub: {named_hub}"
        if named_hub is not None
        else "promote: true"
        if fields.get("promote", "").strip().lower() == "true"
        else None
    )
    if opt_out is None:
        receipt_reason = _receipt_reason(capture_type, description, body)
        if receipt_reason is not None:
            return ClassifiedEntry(source_path=path, classification="receipt", reason=receipt_reason)

        spent_reason = _spent_reason(capture_type, description)
        if spent_reason is not None:
            return ClassifiedEntry(source_path=path, classification="spent", reason=spent_reason)

    slug_base = _derive_slug(path.stem, capture_type)
    type_dir = memory_root / capture_type
    slug = _preview_unique_slug(type_dir, slug_base, claimed_slugs[capture_type])
    rewritten_text = rewrite_team_voice(body)
    try:
        rewritten_text = canonical_text(rewritten_text)  # the preview shows the line as it will be written
    except ValueError:
        pass  # a bad line is left as it is: apply_promotion refuses the batch naming this note
    rewritten_description = _truncate(rewrite_team_voice(description or body), _DESCRIPTION_MAX_LEN)
    target_path = type_dir / f"{slug}.md"
    memory_index_line = f"- [{slug}](../{capture_type}/{slug}.md) — {rewritten_description}"
    hub, hub_reason = _choose_hub(named_hub, capture_type, slug, description, body, hubs)

    return ClassifiedEntry(
        source_path=path,
        classification="team-relevant",
        reason="passes the team-relevance test"
        + ("" if opt_out is None else f" (receipt and spent checks skipped: {opt_out})"),
        capture_type=capture_type,
        slug=slug,
        target_path=target_path,
        rewritten_text=rewritten_text,
        rewritten_description=rewritten_description,
        memory_index_line=memory_index_line,
        hub=hub,
        hub_reason=hub_reason,
    )


# --- Story 46.2: receipts, spent state ----------------------------------------------------------------------------


def _is_receipt_line(text: str) -> bool:
    """True when `text` says what merged or landed: a pull request or commit id beside a landing verb, or a closed row."""
    has_id = _PR_REF_RE.search(text) is not None or _COMMIT_RE.search(text) is not None
    return (has_id and _LANDING_VERB_RE.search(text) is not None) or _CLOSED_ROW_RE.search(text) is not None


def _receipt_reason(capture_type: str, description: str, body: str) -> str | None:
    """The named rule that makes a note a landing receipt, or `None`.

    `description-is-a-receipt` and `body-is-mostly-receipts` (a project note only, both: a feedback or reference rule
    may name the pull requests that taught it; the body rule needs at least two of its non-empty lines to be receipts,
    and at least half of them).
    """
    if capture_type != "project":
        return None
    if _is_receipt_line(description):
        return "description-is-a-receipt: a project note whose description says what merged or landed"
    lines = [line for line in body.splitlines() if line.strip() and not line.lstrip().startswith("#")]
    receipts = sum(1 for line in lines if _is_receipt_line(line))
    if receipts >= _RECEIPT_MIN_LINES and receipts * 2 >= len(lines):
        return f"body-is-mostly-receipts: {receipts} of {len(lines)} lines say what merged, landed or closed"
    return None


def _spent_reason(capture_type: str, description: str) -> str | None:
    """The named rule that marks a project note's own state finished or in flight, or `None`.

    A project note is a state, and a state is spent once it is finished (`finished-status`) or once the work it
    hands over has moved on (`in-flight-handoff`). A feedback or reference note has no state to be past.
    """
    if capture_type != "project":
        return None
    finished = _FINISHED_STATUS_RE.search(description)
    if finished is not None:
        return f"finished-status: the description marks its own state finished ({finished.group(0)!r})"
    in_flight = _IN_FLIGHT_RE.search(description)
    if in_flight is not None:
        return f"in-flight-handoff: the description is a session or queue state ({in_flight.group(0)!r})"
    return None


# --- Story 46.2: the topic hub ------------------------------------------------------------------------------------


@dataclass(frozen=True)
class _Hub:
    name: str
    words: frozenset[str]


def _stem(word: str) -> str:
    return word[:-1] if len(word) > 4 and word.endswith("s") and not word.endswith("ss") else word


def _words(text: str) -> set[str]:
    return {_stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) >= 3 and w not in _STOPWORDS}


def _read_hubs(memory_root: Path) -> dict[str, _Hub]:
    """Each topic hub's distinctive words: its title, its `Read when:` line and its own name's parts, less the words
    that two or more hubs share (a word every hub says, such as `list`, `test` or `code`, names no topic).

    The three type hubs are the fallback, never a topic.
    """
    raw: dict[str, frozenset[str]] = {}
    for name in hub_names(memory_root):
        if name in CAPTURE_TYPES:
            continue
        lines = (memory_root / HUBS_DIR / f"{name}.md").read_text(encoding="utf-8").splitlines()
        title = next((line.lstrip("# ").strip() for line in lines if line.startswith("# ")), "")
        trigger = next((line.partition(":")[2] for line in lines if line.startswith("Read when:")), "")
        parts = {_stem(part) for part in name.split("-") if len(part) >= 2}
        raw[name] = frozenset(_words(f"{title} {trigger}") | parts)
    shared = {word for word, count in Counter(w for words in raw.values() for w in words).items() if count > 1}
    return {name: _Hub(name=name, words=words - shared) for name, words in raw.items()}


def _choose_hub(
    named_hub: str | None,
    capture_type: str,
    slug: str,
    description: str,
    body: str,
    hubs: dict[str, _Hub],
) -> tuple[str, str]:
    """The hub a team-relevant note is filed under and why: the hub it names, else the best `Read when:` match, else its type's."""
    if named_hub is not None:
        return named_hub, f"named by the note's frontmatter (hub: {named_hub})"
    described = _words(f"{slug.replace('-', ' ')} {description}")
    in_body = _words(body)
    best: tuple[int, int, str, list[str]] | None = None
    for hub in hubs.values():
        matched = sorted(word for word in hub.words if word in described or word in in_body)
        score = sum(3 if word in described else 1 for word in matched)
        in_description = sum(1 for word in matched if word in described)
        if len(matched) < _HUB_MIN_WORDS or in_description < _HUB_MIN_DESCRIBED or score < _HUB_MIN_SCORE:
            continue
        candidate = (-score, -len(matched), hub.name, matched)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        return (
            capture_type,
            f"no topic hub fits (its Read when: lines match too few of the note's words); the {capture_type} hub",
        )
    return best[2], f"its Read when: line matches the note's words: {', '.join(best[3])}"


def _split_frontmatter(content: str) -> tuple[str, str] | None:
    """Return `(frontmatter_body, body)`, or `None` if the `---` delimiters
    can't be located -- mirrors `parse_capture_file()`'s boundary-finding,
    but tolerates arbitrary extra keys and never raises."""
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        closing_idx = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None
    frontmatter = "\n".join(lines[1:closing_idx])
    body = "\n".join(lines[closing_idx + 1 :]).strip("\n")
    return frontmatter, body


def _parse_frontmatter_fields(frontmatter: str) -> dict[str, str]:
    """Flatten a frontmatter block's keys, regardless of nesting depth.

    Real auto-memory files use both a flat `type: feedback` shape and a
    nested `metadata:\n  type: feedback` shape (any indentation). Since only
    leaf key names matter for classification (`type`, `promoted`,
    `description`) and none collide across nesting levels in practice, a
    per-line `key: value` scan with `.strip()`'d indentation is enough --
    no need for a real YAML parser (same lean-dep rationale as models.py).
    A bare nesting header line (e.g. `metadata:` with no value) is skipped;
    its children arrive as their own lines regardless of indent.
    """
    fields: dict[str, str] = {}
    for raw_line in frontmatter.splitlines():
        stripped = raw_line.strip()
        if not stripped or ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        key = key.strip()
        value = value.strip()
        if not value:
            continue
        fields[key] = _unescape(value)
    return fields


def _matched_personal_keyword(description: str) -> str | None:
    lowered = description.lower()
    for keyword in _PERSONAL_KEYWORDS:
        if keyword in lowered:
            return keyword
    return None


def _find_missing_repo_path(body: str, repo_root: Path) -> str | None:
    """First backtick-quoted, known-prefix path in `body` that does not
    exist under `repo_root`, or `None` if every such reference resolves."""
    for match in _BACKTICK_RE.finditer(body):
        candidate = match.group(1)
        if not candidate.startswith(_STALE_PATH_PREFIXES):
            continue
        if any(ch in candidate for ch in " \t*?[]()"):
            continue  # not a literal single-path reference -- skip to bound false positives
        if not (repo_root / candidate).exists():
            return candidate
    return None


def _derive_slug(filename_stem: str, capture_type: str) -> str:
    """Source filename -> promoted slug (legacy spec Q9): drop the
    `<type>_` prefix if present, then `_` -> `-`."""
    stem = filename_stem.removeprefix(f"{capture_type}_")
    return stem.replace("_", "-")


def _preview_unique_slug(type_dir: Path, base_slug: str, claimed: set[str]) -> str:
    """Mirror `capture.py`'s `_unique_slug()` collision check for the
    proposal preview, additionally accounting for other team-relevant
    entries drafted earlier in the same batch that haven't been written to
    disk yet (so a plain `type_dir` existence check alone wouldn't see
    them) -- keeps the preview accurate even when two source entries in one
    scan would otherwise derive the same slug."""
    slug = base_slug
    suffix = 1
    while (type_dir / f"{slug}.md").exists() or slug in claimed:
        suffix += 1
        slug = f"{base_slug}-{suffix}"
    claimed.add(slug)
    return slug
