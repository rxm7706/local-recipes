"""Home-directory and private-memory citation gather (Story 86.2, DOCTOR-CAP-111).

A document that leans on a file only one machine has cannot be followed anywhere else. Two kinds of file are such a
file: one in a person's home directory, and one in an agent's private memory (an auto-memory note that lives under that
agent's own folder, never in the repository). This source reads the tracked documents and fails each citation of
either kind. It is a repo-scope source of ``detectors-ci``: every branch is judged by it, and it reads tracked files
and the git index only.

What is read. Every tracked ``.md``, ``.mdc``, ``.toml``, ``.yaml``, ``.yml`` and ``.json`` file under the skills
(the one real skill tree, ``skill_tree.SKILLS_ROOT``; the harness folders hold only links to it; not a skill
that ``skills-lock.json`` installs, below), the planning store (``store.store_rel()``), ``docs/``, team memory
(``.agents/memory/``), the Cursor rules, ``archive/``, and the root instruction files. Recipe folders, scripts, tests and
the package sources are outside it. A symlink is not read (its target is read where it is tracked), and a file that is
not UTF-8 is skipped.

What is a citation (each is one FAIL, naming the file, the line and the form):

* ``home-abs``: a path that starts ``/home/<user>/`` or ``/Users/<user>/`` (also after ``file://``) and ends in a file
  name, or is one bare name with no dot directly under that folder (``/home/<user>/NAME``: deeper, a bare name cannot be
  told from a folder, so it is a location). A name with a leading dot counts as a file name, so a hidden folder
  (``~/.cursor``) reads as a file until the tool-slot test below clears it;
* ``home-tilde`` and ``home-var``: a path that starts ``~/``, ``$HOME/`` or ``${HOME}/`` and ends in a file name;
* ``wiki-link``: ``[[feedback_<name>]]``, ``[[project_<name>]]``, ``[[reference_<name>]]`` or ``[[user_<name>]]``, the
  link form of an auto-memory note;
* ``memory-link``: a Markdown link to a ``feedback_``, ``project_``, ``reference_`` or ``user_`` note that resolves to
  no tracked file.

What is not (each is the plan's own reading, and each has a test):

* a folder: a path that ends in ``/`` or names no file (``~/.cache/scratch/``). A location named as a location is
  information about a machine, not a lean on one of its files;
* a placeholder in angle brackets anywhere in the path (``~/<project>/plan.md``, ``[[feedback_<name>]]``);
* a tool's own file at its fixed place under a home root (``~/.netrc``, ``~/.claude.json``, ``~/.pixi/config.toml``,
  ``~/.cache/nightly.log``): a hidden name at the home root and the file, nothing between them; under ``.config``,
  ``.local/share`` and ``.local/state`` one folder more (``~/.config/pip/pip.conf``). ``.cache`` is not such a root, so
  ``~/.cache/<work>/<file>`` is a citation, and so is a note under ``~/.claude/projects/``. The lead's reading of ruling (ek), principle P4, 2026-12-19,
  recorded on the doctor initiative's memlog and in DOCTOR-CAP-111's companion paragraph. A document that says where a
  tool reads its own file names a place on the reader's machine, which resolves on every machine that runs the tool. A
  file deeper than that slot is one particular object of a per-machine store (``~/.claude/projects/<...>/memory/<note>.md``,
  a work note under ``~/.cache/<work>/``), and a ``/home/<user>/`` path is a person's home folder whatever it names;
  both stay citations;
* anything under ``~/.cache/pyforge-preflight-tmp/``, the one documented scratch location (the ``TMPDIR`` that
  AGENTS.md prescribes for a full preflight).

A skill the repository's ``skills-lock.json`` installs (a BMAD, SKF or Skills CLI skill) is the vendor's text, held by the
lock's hash: a one-line edit of it fails the estate's lock checks, so it is outside the scope and counted as skipped.

Records that are never rewritten are counted, not judged, and the count is reported on the summary row: anything under
``archive/`` (or an ``archive-*`` folder), a memlog (``.memlog.md``), a dated entry of a Dream (from the first
``## YYYY-MM-DD`` heading of a ``docs/dreams/`` file), and a plan or a result file (doctor Story 88.1) at ``done``,
both counted as ``done-plan``.

Findings. One FAIL ``home-path-citation`` per judged citation. One OK ``home-path-citations`` summary row, always
last, whose evidence counts the files read, the citations judged, the citations in records (and by class), and the
locations named. A tree git cannot list, or one with no file in scope, is one ``home-path-citations-unevaluable`` WARN
(``spec-pyforge-doctor:AD-15``), never an OK.
"""

from __future__ import annotations

import json
import posixpath
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..skill_tree import SKILLS_ROOT_REL
from . import degrade_on_exception, store

__all__ = ("gather",)

_CHECK = "home-path-citation"
_CHECK_SUMMARY = "home-path-citations"
_CHECK_UNEVALUABLE = f"{_CHECK_SUMMARY}-unevaluable"

_EXTENSIONS = (".md", ".mdc", ".toml", ".yaml", ".yml", ".json")
_ROOT_FILES = frozenset({"AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md", ".github/copilot-instructions.md"})
_SCOPE_ROOTS = (
    f"{SKILLS_ROOT_REL}/",
    ".agents/memory/",
    ".cursor/rules/",
    "docs/",
    "archive/",
)
_SKILLS_PREFIX = f"{SKILLS_ROOT_REL}/"
_LOCK_REL = "skills-lock.json"
_DREAMS_ROOT = "docs/dreams/"

#: ``git ls-files -s`` mode of a symbolic link and of a submodule: neither is a document of this tree.
_UNREAD_MODES = frozenset({"120000", "160000"})

#: What a text must hold, somewhere, for any form below to match it; a file with none of these is not scanned line by
#: line. Kept as plain substrings so the pre-filter is a few C-speed ``in`` tests per file.
_TRIGGERS = ("/home/", "/Users/", "~/", "$HOME", "${HOME}", "feedback_", "project_", "reference_", "user_")

# A home path: a person's home folder, or a path in whoever reads it. The path runs to the next character a path does
# not hold in prose or markup; a trailing sentence mark is trimmed afterwards.
_HOME_RE = re.compile(
    r"(?:(?<![A-Za-z0-9_./~$}-])|(?<=file://))"
    r"(?:(?P<abs>/(?:home|Users)/[A-Za-z0-9_.-]+/)|(?P<tilde>~/)|(?P<var>\$HOME/|\$\{HOME\}/))"
    r"(?P<rest>[^\s`'\"()\[\],;|*]*)"
)
_WIKI_RE = re.compile(r"\[\[(?:feedback|project|reference|user)_[A-Za-z0-9._-]+(?:\|[^\]\n]*)?\]\]")
_LINK_RE = re.compile(r"\]\(\s*<?([^)\s>#]+)(?:#[^)\s]*)?")
_PRIVATE_NOTE_RE = re.compile(r"^(?:feedback|project|reference|user)_[A-Za-z0-9._-]+\.md$")
_HOME_LIKE_PREFIXES = ("/home/", "/Users/", "~/", "$HOME/", "${HOME}/")
_DATED_ENTRY_RE = re.compile(r"^##\s+\d{4}-\d{2}-\d{2}\b")
_FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.DOTALL)
_STATUS_RE = re.compile(r"^status:\s*['\"]?([A-Za-z0-9_-]+)['\"]?\s*$", re.MULTILINE)
#: A ``ticket`` key with a value: what tells a result file from a Story file whose slug ends in ``-result``.
_TICKET_RE = re.compile(r"^ticket:[ \t]*['\"]?[^\s'\"#]", re.MULTILINE)

#: Roots under a home folder that hold per-machine data, not a tool's own file: the folder below one of these is the
#: tool's, so it is not counted as the folder between the hidden name and the file.
_XDG_ROOTS = (".config", ".local/share", ".local/state")
#: A tool's own file sits at most this many names below its hidden root (``.pixi`` / ``config.toml``).
_TOOL_SLOT_DEPTH = 2
#: The one documented scratch location under a home folder: the ``TMPDIR`` AGENTS.md prescribes for a full preflight.
#: Anything under it is a location. ``.cache`` is not one of the relaxed roots above, so any other file under
#: ``~/.cache/<work>/`` is a citation.
_SCRATCH_LOCATION = (".cache", "pyforge-preflight-tmp")

_HINTS = {
    "home-abs": "a path in a person's home folder resolves on one machine only; state the rule in the document, or name the folder as a location",
    "home-tilde": "a file the reader's home folder holds is not in the repository; state its rule here, or cite the tracked record that holds it",
    "home-var": "a file the reader's home folder holds is not in the repository; state its rule here, or cite the tracked record that holds it",
    "wiki-link": "a wiki-link names an agent's private memory note, which no other machine has; state the rule here, or cite the team-memory record that holds it",
    "memory-link": "a link to a private memory note that resolves to no tracked file; state the rule here, or cite the team-memory record that holds it",
}


@dataclass(frozen=True)
class _Citation:
    line: int
    form: str
    text: str


@dataclass(frozen=True)
class _Scan:
    """One text's judged-or-counted citations and the locations it named."""

    citations: tuple[_Citation, ...]
    locations: int


def _names_a_file(rest: str, *, bare_name_is_file: bool = False) -> bool:
    """Whether the path ``rest`` (the part after the home prefix) ends in a file name, not in a folder.

    A last name with a dot is a file name (a leading dot counts, so a hidden folder reads as a file here, and only the
    tool-slot test then clears it). A bare name with no dot is a file only where the caller says so
    (``bare_name_is_file``) and it sits directly under the home folder: ``/home/<user>/NAME`` names one thing, and a
    person's home folder holds files of that person only. Deeper, a bare name cannot be told from a folder."""
    if not rest or rest.endswith("/"):
        return False
    last = rest.rsplit("/", 1)[-1]
    if "." in last and last not in (".", ".."):
        return True
    return bare_name_is_file and "/" not in rest


def _is_tool_slot(rest: str) -> bool:
    """Whether ``rest`` is a tool's own file at its fixed place under a home root (see the module docstring)."""
    names = [n for n in rest.split("/") if n]
    if not names or not names[0].startswith("."):
        return False
    if tuple(names[:2]) == _SCRATCH_LOCATION:
        return True
    joined = "/".join(names)
    for root in _XDG_ROOTS:
        if joined.startswith(root + "/"):
            return len(joined[len(root) + 1 :].split("/")) <= _TOOL_SLOT_DEPTH
    return len(names) <= _TOOL_SLOT_DEPTH


def _scan(rel: str, text: str, tracked: frozenset[str], *, first_line: int = 1) -> _Scan:
    """The citations in ``text`` (a file at ``rel``) from line ``first_line`` on, and the locations it names."""
    if not any(trigger in text for trigger in _TRIGGERS):
        return _Scan((), 0)
    found: list[_Citation] = []
    locations = 0
    directory = posixpath.dirname(rel)
    for number, line in enumerate(text.splitlines(), start=1):
        if number < first_line:
            continue
        for match in _HOME_RE.finditer(line):
            rest = match.group("rest").rstrip(".:;,!?")
            if "<" in rest or ">" in rest:
                continue  # a placeholder in angle brackets is a pattern, not a path
            form = "home-abs" if match.group("abs") else "home-tilde" if match.group("tilde") else "home-var"
            if not _names_a_file(rest, bare_name_is_file=form == "home-abs"):
                locations += 1
                continue
            if form != "home-abs" and _is_tool_slot(rest):
                locations += 1
                continue
            prefix = match.group("abs") or match.group("tilde") or match.group("var")
            found.append(_Citation(number, form, prefix + rest))
        for match in _WIKI_RE.finditer(line):
            found.append(_Citation(number, "wiki-link", match.group(0)))
        for match in _LINK_RE.finditer(line):
            target = match.group(1)
            if "://" in target or target.startswith(("mailto:", *_HOME_LIKE_PREFIXES)):
                continue  # a URL, or a home path the first loop already judged
            if not _PRIVATE_NOTE_RE.match(posixpath.basename(target)):
                continue
            resolved = (
                posixpath.normpath(posixpath.join(directory, target))
                if not target.startswith("/")
                else target.lstrip("/")
            )
            if resolved not in tracked:
                found.append(_Citation(number, "memory-link", target))
    return _Scan(tuple(found), locations)


def _record_class(rel: str, text: str) -> str | None:
    """The class of never-rewritten record the whole file ``rel`` is, or ``None``."""
    parts = rel.split("/")
    if any(part == "archive" or part.startswith("archive-") for part in parts):
        return "archive"
    if parts[-1] == ".memlog.md":
        return "memlog"
    if rel.endswith(store.PLAN_SUFFIXES):
        front = _FRONTMATTER_RE.match(text)
        keys = front.group(1) if front else ""
        status = _STATUS_RE.search(keys)
        if status is not None and status.group(1) == "done":
            if not rel.endswith(store.RESULT_SUFFIX) or _TICKET_RE.search(keys):
                return "done-plan"
    return None


def _dream_entries_start(rel: str, text: str) -> int | None:
    """The line the first dated entry of a Dream file starts on (its heading), or ``None`` for any other file."""
    if not (rel.startswith(_DREAMS_ROOT) and rel.endswith(".md")):
        return None
    for number, line in enumerate(text.splitlines(), start=1):
        if _DATED_ENTRY_RE.match(line):
            return number
    return None


def _in_scope(rel: str, roots: tuple[str, ...]) -> bool:
    return rel.endswith(_EXTENSIONS) and (rel in _ROOT_FILES or rel.startswith(roots))


def _listing(target: Path) -> tuple[list[str], frozenset[str]]:
    """Every tracked path the index holds (for resolving a link), and the readable ones, as ``(readable, tracked)``."""
    raw = run_git(target, ["-c", "core.quotePath=false", "ls-files", "-s", "-z"])
    readable: list[str] = []
    tracked: set[str] = set()
    for entry in raw.split("\0"):
        if not entry or "\t" not in entry:
            continue
        meta, path = entry.split("\t", 1)
        tracked.add(path)
        if meta.split(" ", 1)[0] not in _UNREAD_MODES:
            readable.append(path)
    return readable, frozenset(tracked)


def _vendored_skills(target: Path, tracked: frozenset[str]) -> frozenset[str]:
    """The skills ``skills-lock.json`` installs, by folder name; empty when the lock is absent or is not a skills lock."""
    if _LOCK_REL not in tracked:
        return frozenset()
    try:
        skills = json.loads((target / _LOCK_REL).read_text(encoding="utf-8")).get("skills")
    except OSError, UnicodeDecodeError, ValueError, AttributeError:
        return frozenset()
    return frozenset(skills) if isinstance(skills, dict) else frozenset()


def _is_vendored(rel: str, vendored: frozenset[str]) -> bool:
    """Whether ``rel`` lies in the folder of a vendored skill."""
    return rel.startswith(_SKILLS_PREFIX) and rel[len(_SKILLS_PREFIX) :].split("/", 1)[0] in vendored


def _unevaluable(reason: str) -> tuple[Finding, ...]:
    return (
        Finding(
            source=Source.HOME_PATH_CITATIONS,
            check=_CHECK_UNEVALUABLE,
            status=DoctorStatus.WARN,
            message=f"home-path-citations: cannot evaluate: {reason}",
            evidence={UNEVALUABLE_EVIDENCE_KEY: True, "reason": reason},
        ),
    )


def _gather_all(target: Path) -> tuple[Finding, ...]:
    try:
        readable, tracked = _listing(target)
    except CliBridgeError as exc:
        return _unevaluable(f"the git index cannot be listed ({exc})")
    roots = (*_SCOPE_ROOTS, store.store_rel() + "/")
    in_scope = sorted(rel for rel in readable if _in_scope(rel, roots))
    if not in_scope:
        return _unevaluable("no tracked document is in scope (the skills, the planning store, docs, team memory)")

    vendored = _vendored_skills(target, tracked)
    vendored_skipped = sum(1 for rel in in_scope if _is_vendored(rel, vendored))
    in_scope = [rel for rel in in_scope if not _is_vendored(rel, vendored)]

    fails: list[Finding] = []
    files_read = 0
    locations = 0
    judged = 0
    records: Counter[str] = Counter()
    for rel in in_scope:
        try:
            text = (target / rel).read_text(encoding="utf-8")
        except OSError, UnicodeDecodeError:
            continue
        files_read += 1
        whole = _record_class(rel, text)
        dream_start = _dream_entries_start(rel, text)
        if whole is not None:
            scan = _scan(rel, text, tracked)
            records[whole] += len(scan.citations)
            locations += scan.locations
            continue
        if dream_start is not None:
            header = _scan(rel, text, tracked)
            entries = _scan(rel, text, tracked, first_line=dream_start)
            records["dated-dream-entry"] += len(entries.citations)
            locations += header.locations
            citations = tuple(c for c in header.citations if c.line < dream_start)
        else:
            scan = _scan(rel, text, tracked)
            locations += scan.locations
            citations = scan.citations
        for citation in citations:
            judged += 1
            fails.append(
                Finding(
                    source=Source.HOME_PATH_CITATIONS,
                    check=_CHECK,
                    status=DoctorStatus.FAIL,
                    message=f"{rel}:{citation.line}: {citation.form} citation {citation.text!r}: {_HINTS[citation.form]}",
                    evidence={"path": rel, "line": citation.line, "form": citation.form, "citation": citation.text},
                )
            )
    counted = sum(records.values())
    by_class = {name: records[name] for name in sorted(records) if records[name]}
    classes = ", ".join(f"{name} {count}" for name, count in by_class.items())
    summary = Finding(
        source=Source.HOME_PATH_CITATIONS,
        check=_CHECK_SUMMARY,
        status=DoctorStatus.OK,
        message=(
            f"{files_read} file(s) read; {judged} citation(s) judged; {counted} citation(s) in records counted, "
            f"not judged" + (f" ({classes})" if classes else "") + f"; {locations} location(s) named"
            f"; {vendored_skipped} vendored-skill file(s) skipped"
        ),
        evidence={
            "files_scanned": files_read,
            "judged": judged,
            "records_counted": counted,
            "records_by_class": by_class,
            "locations_named": locations,
            "vendored_skipped": vendored_skipped,
        },
    )
    return (*fails, summary)


def gather(target: Path) -> tuple[Finding, ...]:
    """Citations of a home-directory file or an agent's private-memory file in the tracked documents (Story 86.2)."""
    return degrade_on_exception(
        Source.HOME_PATH_CITATIONS,
        _CHECK,
        lambda: _gather_all(target),
    )
