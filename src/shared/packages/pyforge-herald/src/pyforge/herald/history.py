"""Every version of a deck's outputs, from git (spec-pyforge-herald CAP-67; herald Story 69.1).

Git is the history. No older version is copied into the tracked tree, so a deck's current
outputs still state the present (CAP-65); this module only reads git, through the kernel's one
process seam (``pyforge.core.process``), and writes an older version where the operator asks,
never under ``presentations/``.

* **Outputs.** A deck's outputs are the files of ``presentations/<slug>/`` of one of six kinds
  (``kind_of``): ``poster`` (``project/<Persona> Infographic standalone.html``), ``deck`` (every
  other ``project/*.dc.html``: the deck's named prototypes), ``summary`` (``project/* - Executive
  Summary.dc.html``), ``infographic-deck`` (``project/* - Infographic Deck.dc.html``), ``marp``
  (``src/marp/*.md`` and the standalone ``src/marp/*.html``) and ``pptx`` (``src/pptx/*.pptx``).
  Stamps (``*.stamp.json``) are not outputs.
* **The listing** (``deck_history``). For each output ``HEAD`` tracks, every commit that changed
  it, read with ``git log --follow`` so a rename is followed while it stays the same output
  (``same_output``: git guesses a rename from content, and two decks' posters look alike). A
  dated output (``<stem>-YYYY-MM-DD.<ext>``) is replaced by a newly dated file more often than it
  is renamed, so every earlier dated file of the same stem, extension and folder joins its
  listing, read from one ``git log`` over the deck folder; that log also lists an output the
  deck no longer tracks (``tracked: false``). Each version is a commit's short and full sha, its
  date (``YYYY-MM-DD``), its subject and the output's path at that commit, newest first; every
  path is in the deck folder. A commit that deleted a file holds no version of it and is not
  listed.
* **One version written** (``write_at``). The outputs of a kind that the deck folder held at a
  commit, each as ``git cat-file blob <commit>:<path>`` gives it (byte for byte, binary-safe),
  written under its own file name into a directory outside ``presentations/``.

Behind ``pyforge.herald.deck_history``: off, ``herald deck history`` refuses with exit 2.
"""

from __future__ import annotations

import os
import re
from collections.abc import Iterable
from dataclasses import asdict, dataclass, field
from pathlib import Path

from pyforge.core.atomic_write import atomic_write_bytes
from pyforge.core.flags import read_boolean
from pyforge.core.process import BytesProcessResult, PosixProcess, ProcessError

from . import errors, published, refresh

DECK_HISTORY_FLAG = "pyforge.herald.deck_history"


def deck_history_enabled(*, flags_path: Path | str | None = None) -> bool:
    """Whether ``pyforge.herald.deck_history`` is on: the Pages build reads it as ``PYFORGE_DECK_HISTORY``
    (``pages_env``) to build the History pages; the verb gates itself through the CLI's flag requirement.

    On, ``herald deck history`` lists and writes the versions git holds of a deck's outputs. Off, the verb
    stays listed in ``--help``, marked disabled, and refuses with exit 2."""
    return read_boolean(DECK_HISTORY_FLAG, default=False, flags_path=flags_path)


KINDS = ("poster", "deck", "summary", "infographic-deck", "marp", "pptx")
ALL = "all"
KIND_CHOICES = (*KINDS, ALL)
SUMMARY_SUFFIX = " - Executive Summary.dc.html"
PROTOTYPE_SUFFIX = ".dc.html"

#: The one process launcher (``pyforge.core.process``, the kernel's subprocess seam); a test may
#: replace it with a recorder.
PROCESS = PosixProcess()

GIT = ("git", "-c", "core.fsmonitor=false", "-c", "log.showSignature=false", "--literal-pathspecs")
"""Every git call: no fsmonitor hook (as ``scripts/deck_currency.py`` reads git), no signature
lines in a log, and every path taken literally, never as a glob."""

_LOG_FORMAT = "%x01%H%x1f%h%x1f%ct%x1f%cd%x1f%s"
_DATED = re.compile(r"^(?P<stem>.+)-\d{4}-\d{2}-\d{2}(?P<ext>\.[^/]+)$")


@dataclass(frozen=True)
class Version:
    """One version of an output: the commit that wrote it and the output's path at that commit."""

    sha: str
    commit: str
    date: str
    subject: str
    path: str
    timestamp: int = field(default=0, compare=False, repr=False)

    def to_dict(self) -> dict[str, str]:
        return {"sha": self.sha, "commit": self.commit, "date": self.date, "subject": self.subject, "path": self.path}


@dataclass
class OutputHistory:
    """One output of a deck: its kind, its path (the path ``HEAD`` tracks, else the newest path
    it had), whether ``HEAD`` still tracks it, and its versions, newest first."""

    kind: str
    path: str
    tracked: bool
    versions: list[Version] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "path": self.path,
            "tracked": self.tracked,
            "versions": [version.to_dict() for version in self.versions],
        }


@dataclass(frozen=True)
class DeckHistory:
    """``herald deck history <slug>``'s listing."""

    slug: str
    kind: str
    outputs: tuple[OutputHistory, ...]

    def to_dict(self) -> dict[str, object]:
        return {"slug": self.slug, "kind": self.kind, "outputs": [output.to_dict() for output in self.outputs]}


@dataclass(frozen=True)
class Written:
    """One output ``write_at`` wrote: its path at the commit, the file written and its size."""

    path: str
    file: str
    bytes: int

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


# --- outputs ------------------------------------------------------------------


def kinds_for(kind: str) -> tuple[str, ...]:
    """The output kinds ``kind`` names: one kind, or every kind for ``all``."""
    if kind == ALL:
        return KINDS
    if kind not in KINDS:
        raise errors.DeckUsageError(f"{kind!r} is not an output kind: one of {', '.join(KIND_CHOICES)}")
    return (kind,)


def kind_of(path: str, deck_rel: str) -> str | None:
    """The output kind of the repository path ``path`` in the deck folder ``deck_rel``, or ``None``."""
    prefix = f"{deck_rel}/"
    if not path.startswith(prefix):
        return None
    folder, _, name = path[len(prefix) :].rpartition("/")
    if folder == "project":
        if name.endswith(refresh.POSTER_SUFFIX):
            return "poster"
        if name.endswith(SUMMARY_SUFFIX):
            return "summary"
        if name.endswith(refresh.DECK_SUFFIX):
            return "infographic-deck"
        if name.endswith(PROTOTYPE_SUFFIX):
            return "deck"
    elif folder == "src/marp" and name.endswith((".md", ".html")):
        return "marp"
    elif folder == "src/pptx" and name.endswith(".pptx"):
        return "pptx"
    return None


def _kind_in(path: str, deck_rel: str, kinds: tuple[str, ...]) -> str | None:
    found = kind_of(path, deck_rel)
    return found if found in kinds else None


def series_key(path: str) -> str:
    """What makes two paths one output: a dated file's folder, stem and extension, else the path."""
    folder, _, name = path.rpartition("/")
    match = _DATED.match(name)
    if match is None:
        return path
    return f"{folder}/{match['stem']}-YYYY-MM-DD{match['ext']}"


def same_output(candidate: str, path: str, deck_rel: str) -> bool:
    """Whether ``git log --follow -- path`` still follows ``path``'s output at ``candidate``: a dated
    output keeps its folder, stem and extension; any other output stays in the deck folder as the
    same kind. Git guesses a rename from content, so two decks' near-identical files can look like
    one renamed file; a follow that crosses to another kind, stem or deck stops there."""
    if series_key(path) != path:
        return series_key(candidate) == series_key(path)
    return kind_of(candidate, deck_rel) == kind_of(path, deck_rel)


# --- git ----------------------------------------------------------------------


def _git(top: Path, *args: str) -> BytesProcessResult:
    try:
        return PROCESS.run_bytes([*GIT, *args], cwd=top)
    except ProcessError as exc:
        raise errors.HeraldError(f"cannot run git: {exc}") from exc


def _git_out(top: Path, *args: str) -> bytes:
    result = _git(top, *args)
    if result.returncode != 0:
        reason = result.stderr.decode("utf-8", "replace").strip().splitlines()
        raise errors.HeraldError(f"git {args[0]} exited {result.returncode}: {reason[0] if reason else 'no message'}")
    return result.stdout


def _locate(repo_root: Path, slug: str) -> tuple[Path, str, Path]:
    """The checkout's top level, the deck folder relative to it, and ``presentations/``. Refuses
    (``DeckUsageError``) a slug that names no deck folder, or a deck outside a git checkout."""
    deck = published._deck_dir(Path(repo_root), slug)
    result = _git(deck, "rev-parse", "--show-toplevel")
    if result.returncode != 0:
        raise errors.DeckUsageError(f"presentations/{slug} is not inside a git checkout")
    top = Path(os.fsdecode(result.stdout.strip()))
    try:
        deck_rel = deck.resolve().relative_to(top.resolve()).as_posix()
    except ValueError as exc:
        raise errors.DeckUsageError(f"presentations/{slug} is outside the checkout {top}") from exc
    return top, deck_rel, deck.parent.resolve()


def _ls_tree(top: Path, rev: str, deck_rel: str) -> list[str]:
    raw = _git_out(top, "ls-tree", "-r", "-z", "--name-only", "--full-tree", rev, "--", deck_rel)
    return [os.fsdecode(name) for name in raw.split(b"\0") if name]


def _log(top: Path, *args: str) -> Iterable[tuple[Version, str]]:
    """Each ``(version, status)`` a ``git log --name-status`` names: the commit and each path
    it wrote (the new path of a rename or copy), newest first."""
    raw = _git_out(top, "log", "-z", "-M", "--date=short", f"--format={_LOG_FORMAT}", "--name-status", *args)
    for chunk in raw.split(b"\x01")[1:]:
        header, _, rest = chunk.partition(b"\0")
        fields = header.decode("utf-8", "replace").split("\x1f", 4)
        if len(fields) != 5:
            raise errors.HeraldError(f"cannot read git log's commit header {header[:80]!r}")
        commit, sha, stamp, day, subject = fields
        tokens = [token for token in rest.lstrip(b"\n").split(b"\0") if token]
        index = 0
        while index < len(tokens):
            status = tokens[index].decode("ascii", "replace")
            width = 3 if status[:1] in ("R", "C") else 2
            if index + width > len(tokens):
                break
            path = os.fsdecode(tokens[index + width - 1])
            version = Version(sha, commit, day, subject, path, int(stamp) if stamp.isdigit() else 0)
            yield version, status[:1]
            index += width


def _newest_first(versions: list[Version]) -> list[Version]:
    return sorted(versions, key=lambda version: -version.timestamp)


# --- the listing --------------------------------------------------------------


def deck_history(repo_root: Path, slug: str, *, kind: str = ALL) -> DeckHistory:
    """Every version git holds of the deck's outputs of ``kind`` (module docstring, *The listing*)."""
    kinds = kinds_for(kind)
    top, deck_rel, _ = _locate(repo_root, slug)
    outputs: dict[str, OutputHistory] = {}
    claimed: set[tuple[str, str]] = set()
    for path in sorted(_ls_tree(top, "HEAD", deck_rel)):
        found = _kind_in(path, deck_rel, kinds)
        if found is None:
            continue
        output = outputs.setdefault(series_key(path), OutputHistory(found, path, True))
        output.path = max(output.path, path)  # two dated files of one stem: the newest names it
        for version, status in _log(top, "--follow", "--", path):
            if not same_output(version.path, path, deck_rel):
                break  # git's rename guess left this output: what it follows now is another file
            if status != "D" and (version.commit, version.path) not in claimed:
                claimed.add((version.commit, version.path))
                output.versions.append(version)
    former: dict[str, OutputHistory] = {}
    for version, status in _log(top, "--", deck_rel):
        found = _kind_in(version.path, deck_rel, kinds)
        if status == "D" or found is None or (version.commit, version.path) in claimed:
            continue
        claimed.add((version.commit, version.path))
        key = series_key(version.path)
        output = outputs.get(key) or former.setdefault(key, OutputHistory(found, version.path, False))
        output.versions.append(version)
    listed = [*outputs.values(), *former.values()]
    for output in listed:
        output.versions = _newest_first(output.versions)
    listed.sort(key=lambda output: (KINDS.index(output.kind), not output.tracked, output.path))
    return DeckHistory(slug, kind, tuple(output for output in listed if output.versions))


# --- one version written ------------------------------------------------------


def _check_out(out: Path, presentations: Path) -> Path:
    """``out``, refused (``DeckUsageError``) when it is ``presentations/`` or inside it, or a file."""
    resolved = Path(out).resolve()
    if resolved == presentations or presentations in resolved.parents:
        raise errors.DeckUsageError(
            f"--out {out} is inside presentations/; history is never written into the tracked tree"
        )
    if resolved.exists() and not resolved.is_dir():
        raise errors.DeckUsageError(f"--out {out} is a file, not a directory")
    return resolved


def resolve_commit(top: Path, commit: str) -> str:
    """``commit``'s full sha, or ``DeckUsageError`` when git cannot resolve it to a commit."""
    result = _git(top, "rev-parse", "--verify", "--quiet", "--end-of-options", f"{commit}^{{commit}}")
    full = result.stdout.decode("ascii", "replace").strip()
    if result.returncode != 0 or not full:
        raise errors.DeckUsageError(f"git cannot resolve {commit!r} to a commit")
    return full


def write_at(repo_root: Path, slug: str, commit: str, out: Path, *, kind: str = ALL) -> tuple[str, list[Written]]:
    """Write each output of ``kind`` the deck folder held at ``commit`` into ``out``, under its own
    file name, byte for byte; return the commit's full sha and what was written. Refuses
    (``DeckUsageError``) an ``out`` inside ``presentations/``, a commit git cannot resolve, a
    kind with no output at that commit, and two outputs that share a file name."""
    kinds = kinds_for(kind)
    top, deck_rel, presentations = _locate(repo_root, slug)
    out_dir = _check_out(out, presentations)
    full = resolve_commit(top, commit)
    paths = [path for path in _ls_tree(top, full, deck_rel) if _kind_in(path, deck_rel, kinds) is not None]
    if not paths:
        raise errors.DeckUsageError(f"no {kind} output in {deck_rel}/ at {commit}")
    by_name: dict[str, str] = {}
    for path in sorted(paths):
        name = path.rpartition("/")[2]
        if name in by_name:
            raise errors.DeckUsageError(f"{by_name[name]} and {path} share the file name {name!r}; pass --kind")
        by_name[name] = path
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Written] = []
    for name, path in by_name.items():
        data = _git_out(top, "cat-file", "blob", f"{full}:{path}")
        target = out_dir / name
        atomic_write_bytes(target, data)
        written.append(Written(path, str(target), len(data)))
    return full, written
