"""What was last published from a deck, and the hand merge that starts a refresh run
(spec-pyforge-herald CAP-66; herald Story 67.5).

People view, comment on and edit a deck where the operator publishes it, as Claude
Artifacts on the operator's claude.ai account. Herald never calls claude.ai: publishing
is the operator's act (CAP-47's rule), and so is reading an artifact back. This module
holds the repository's side of that loop:

* ``presentations/<slug>/published.json`` records, per published artifact, the deck
  source it was published from, its url, the version id of the last publish and the
  hash of the bytes published::

      {"artifacts": [{"name": "poster",
                      "source": "presentations/<slug>/project/<Persona> Infographic standalone.html",
                      "url": "https://claude.ai/...", "version": "<version id>",
                      "sha256": "<hex>"}]}

  ``record_publish`` writes a row after the operator publishes (``herald deck
  record-publish``); ``read_record`` refuses a row without a url or a version id.
  The file is tracked in a public repository, so ``record_publish`` writes only a
  plain artifact link (``check_url``): ``https://claude.ai/<path>``, with no query
  string, no fragment and no credentials, where a share token could ride, and no
  whitespace or control character anywhere in it.
* Every path this module builds from a deck slug or an artifact name is checked
  first: a slug is one existing directory directly under ``presentations/``
  (``check_slug``), and an artifact name is lowercase letters, digits and ``-``
  (``check_artifact_name``), since it names the fetched copy the hand merge reads.
* ``changes_since`` is the hand merge's list: given the artifact files an operator
  session fetched (``<dir>/<name><source suffix>``, with the version id it read in
  ``<dir>/<name>.version``), it names each artifact unchanged since its recorded
  version, edited (with a unified diff from the repository source to the fetched
  copy), or not fetched (``herald deck hand-merge``).

The procedure: before ``herald deck sync-all``, an operator session reads each recorded
artifact and its comments, saves each artifact's file into one directory, and runs
``herald deck hand-merge <slug> --fetched <dir>``; each wanted edit is re-applied to the
deck's repository source by hand. Then the run derives, and the operator publishes the
result and records it. A publish the artifact refuses over a newer, unmerged version
stops there: merge that version first, never force over it.
"""

from __future__ import annotations

import difflib
import hashlib
import json
import re
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import urlsplit

from pyforge.core.atomic_write import atomic_write_text

from . import errors

PUBLISHED_FILE = "published.json"
REQUIRED = ("name", "source", "url", "version")
ARTIFACT_HOST = "claude.ai"
_DIFF_LINES = 400
_URL_PATH = re.compile(r"/[A-Za-z0-9._~-][A-Za-z0-9._~/-]*")
_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")
"""A deck slug or an artifact name: one path segment of lowercase letters, digits and
``-`` (every deck under ``presentations/`` is named so), never ``.``, ``..`` or a ``/``."""


@dataclass(frozen=True)
class PublishedArtifact:
    """One published artifact: its name in the deck, the repository source it was
    published from, its url, the last published version id and the published hash."""

    name: str
    source: str
    url: str
    version: str
    sha256: str = ""


@dataclass(frozen=True)
class ArtifactChange:
    """One artifact's hand-merge state: ``unchanged`` since its recorded version,
    ``edited`` (``diff`` from the repository source to the fetched copy), or
    ``not-fetched``."""

    name: str
    url: str
    version: str
    state: str
    fetched_version: str | None = None
    diff: str = ""

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def check_slug(slug: str) -> str:
    """``slug``, when it can name one deck directory directly under ``presentations/``:
    lowercase letters, digits and ``-``. Anything else (``..``, a ``/``, an empty or
    padded name) is refused with ``errors.DeckUsageError`` (exit 2), never joined to a path."""
    if not isinstance(slug, str) or not _NAME.fullmatch(slug):
        raise errors.DeckUsageError(
            f"{slug!r} is not a deck slug: one directory name under presentations/, "
            "made of lowercase letters, digits and -"
        )
    return slug


def check_artifact_name(name: str) -> str:
    """``name``, when it is a safe artifact name: lowercase letters, digits and ``-``
    (``poster``, ``exec-summary``). It names the fetched copy the hand merge reads
    (``<dir>/<name><suffix>``), so anything else is refused with
    ``errors.DeckUsageError`` (exit 2)."""
    if not isinstance(name, str) or not _NAME.fullmatch(name):
        raise errors.DeckUsageError(
            f"{name!r} is not an artifact name: lowercase letters, digits and -, starting with a letter or digit"
        )
    return name


def record_path(repo_root: Path, slug: str) -> Path:
    return Path(repo_root) / "presentations" / check_slug(slug) / PUBLISHED_FILE


def _deck_dir(repo_root: Path, slug: str) -> Path:
    """The deck directory ``presentations/<slug>/``: a real directory directly under
    ``presentations/``. A symbolic link (git tracks them, so a change could plant one), or
    a directory that resolves anywhere else, is refused with ``errors.DeckUsageError``
    (exit 2): nothing outside the repository's ``presentations/`` is read or written."""
    presentations = Path(repo_root) / "presentations"
    deck = presentations / check_slug(slug)
    if deck.is_symlink():
        raise errors.DeckUsageError(f"presentations/{slug} is a symbolic link, not a deck directory")
    if not deck.is_dir():
        raise errors.DeckUsageError(f"no deck presentations/{slug}")
    if deck.resolve().parent != presentations.resolve():
        raise errors.DeckUsageError(f"presentations/{slug} resolves outside presentations/")
    return deck


_VERSION = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")
"""A published version id: letters, digits and ``. _ : -``, at most 128 characters."""


def check_version(version: str) -> str:
    """``version``, when it is a plain version id (``_VERSION``). It is written to the
    tracked ``published.json`` and echoed to the terminal, so whitespace, a control
    character (an ANSI escape among them) or any other character is refused with
    ``errors.DeckUsageError`` (exit 2)."""
    if not isinstance(version, str) or not _VERSION.fullmatch(version):
        raise errors.DeckUsageError(
            f"{version!r} is not a version id: letters, digits and . _ : -, at most 128 characters"
        )
    return version


def parse_record(text: str, *, where: str) -> tuple[PublishedArtifact, ...]:
    """The artifacts a ``published.json`` records. Raises ``errors.HeraldError``
    naming ``where`` and the field when a row lacks a url or a version id (or a name
    or a source), names an artifact ``check_artifact_name`` would refuse, or the file
    is not this shape."""
    try:
        document = json.loads(text)
    except json.JSONDecodeError as exc:
        raise errors.HeraldError(f"{where} is not valid JSON: {exc}") from exc
    rows = document.get("artifacts") if isinstance(document, dict) else None
    if not isinstance(rows, list):
        raise errors.HeraldError(f"{where} has no 'artifacts' list")
    artifacts: list[PublishedArtifact] = []
    names: set[str] = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise errors.HeraldError(f"{where} artifact {index} is not an object")
        for key in REQUIRED:
            value = row.get(key)
            if not isinstance(value, str) or not value.strip():
                raise errors.HeraldError(f"{where} artifact {index} lacks a {key}")
        sha = row.get("sha256", "")
        if not isinstance(sha, str):
            raise errors.HeraldError(f"{where} artifact {index} sha256 is not a string")
        if not _NAME.fullmatch(row["name"]):
            raise errors.HeraldError(
                f"{where} artifact {index} name {row['name']!r} is not lowercase letters, digits and -"
            )
        if row["name"] in names:
            raise errors.HeraldError(f"{where} names artifact {row['name']!r} twice")
        names.add(row["name"])
        artifacts.append(PublishedArtifact(row["name"], row["source"], row["url"], row["version"], sha))
    return tuple(artifacts)


def read_record(repo_root: Path, slug: str) -> tuple[PublishedArtifact, ...] | None:
    """The deck's recorded artifacts, or ``None`` when nothing was published yet."""
    path = record_path(repo_root, slug)
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise errors.HeraldError(f"presentations/{slug}/{PUBLISHED_FILE} could not be read: {exc}") from exc
    return parse_record(text, where=f"presentations/{slug}/{PUBLISHED_FILE}")


def check_url(url: str) -> str:
    """``url``, exactly as validated, when it is a plain artifact link:
    ``https://claude.ai/`` and a path of URL-safe characters, nothing else.
    ``published.json`` is tracked in a public repository, so a query string or a
    fragment (where a share token could ride), credentials, a port, another scheme or
    host, or an empty path is refused with ``errors.DeckUsageError`` (exit 2) naming
    what is wrong, never written. So is any whitespace or control character anywhere
    in the given text, surrounding ones included: ``urlsplit`` drops a tab, a newline
    or a carriage return (and leading control characters) before it parses, so the
    parts it checks would not be the text written."""
    text = url if isinstance(url, str) else ""
    if not text.strip():
        raise errors.DeckUsageError("record-publish needs a non-empty url")
    for offset, char in enumerate(text):
        if char.isspace() or unicodedata.category(char).startswith("C"):
            raise errors.DeckUsageError(
                f"record-publish refuses a url with whitespace or a control character "
                f"(U+{ord(char):04X} at offset {offset}); record the artifact's plain link"
            )
    if "?" in text or "#" in text:
        raise errors.DeckUsageError(
            "record-publish refuses a url with a query string or a fragment: published.json is tracked "
            "in a public repository and a share token could ride there; record the artifact's plain link"
        )
    parts = urlsplit(text)
    if parts.scheme != "https" or parts.netloc != ARTIFACT_HOST:
        raise errors.DeckUsageError(
            f"record-publish needs an artifact link of the form https://{ARTIFACT_HOST}/<path> "
            "(no other scheme or host, no credentials, no port)"
        )
    if not _URL_PATH.fullmatch(parts.path) or "//" in parts.path:
        raise errors.DeckUsageError(
            f"record-publish needs an artifact link of the form https://{ARTIFACT_HOST}/<path>, "
            "the path made of letters, digits and . _ ~ - /"
        )
    return text


def record_publish(repo_root: Path, slug: str, *, name: str, source: Path, url: str, version: str) -> PublishedArtifact:
    """Record that ``source`` was published as artifact ``name`` at ``url``, version
    ``version``: the row for ``name`` is replaced (or added) with the source's current
    hash. Raises ``errors.DeckUsageError`` for a slug ``check_slug`` refuses or an
    unknown deck, a source outside it or missing, a name ``check_artifact_name``
    refuses, a version ``check_version`` refuses, or a url ``check_url`` refuses."""
    repo_root = Path(repo_root)
    deck = _deck_dir(repo_root, slug)
    name = check_artifact_name(name)
    version = check_version(version)
    url = check_url(url)
    source = Path(source) if Path(source).is_absolute() else repo_root / source
    try:
        rel = source.resolve().relative_to(deck.resolve())
    except ValueError as exc:
        raise errors.DeckUsageError(f"{source} is not a source of presentations/{slug}") from exc
    if not source.is_file():
        raise errors.DeckUsageError(f"no source {source}")
    row = PublishedArtifact(
        name=name,
        source=f"presentations/{slug}/{rel.as_posix()}",
        url=url,
        version=version,
        sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
    )
    existing = read_record(repo_root, slug) or ()
    artifacts = sorted([a for a in existing if a.name != row.name] + [row], key=lambda a: a.name)
    payload = {"artifacts": [asdict(a) for a in artifacts]}
    try:
        atomic_write_text(record_path(repo_root, slug), json.dumps(payload, indent=2, sort_keys=True) + "\n")
    except (OSError, ValueError) as exc:
        raise errors.HeraldError(f"could not write presentations/{slug}/{PUBLISHED_FILE}: {exc}") from exc
    return row


def changes_since(repo_root: Path, slug: str, fetched: Path | None) -> list[ArtifactChange]:
    """Each recorded artifact's hand-merge state, given the directory an operator session
    saved the fetched artifacts into (``None``: every artifact is ``not-fetched``). The
    slug is checked as ``record_publish`` checks it, each recorded name as
    ``check_artifact_name`` does (``parse_record``), and a recorded source outside the
    deck is an ``errors.HeraldError``: nothing outside ``presentations/<slug>/`` and the
    fetched directory is read."""
    repo_root = Path(repo_root)
    deck = _deck_dir(repo_root, slug).resolve()
    changes: list[ArtifactChange] = []
    for artifact in read_record(repo_root, slug) or ():
        source = repo_root / artifact.source
        if not source.resolve().is_relative_to(deck):
            raise errors.HeraldError(
                f"presentations/{slug}/{PUBLISHED_FILE} artifact {artifact.name!r} names a source outside "
                f"presentations/{slug}/: {artifact.source!r}"
            )
        copy = fetched / f"{artifact.name}{source.suffix}" if fetched is not None else None
        if copy is None or not copy.is_file():
            changes.append(ArtifactChange(artifact.name, artifact.url, artifact.version, "not-fetched"))
            continue
        version_file = copy.with_name(f"{artifact.name}.version")
        fetched_version = version_file.read_text(encoding="utf-8").strip() if version_file.is_file() else None
        fetched_bytes = copy.read_bytes()
        published = artifact.sha256 or (hashlib.sha256(source.read_bytes()).hexdigest() if source.is_file() else "")
        if hashlib.sha256(fetched_bytes).hexdigest() == published:
            changes.append(ArtifactChange(artifact.name, artifact.url, artifact.version, "unchanged", fetched_version))
            continue
        ours = source.read_text(encoding="utf-8", errors="replace").splitlines() if source.is_file() else []
        theirs = fetched_bytes.decode("utf-8", errors="replace").splitlines()
        diff = list(difflib.unified_diff(ours, theirs, fromfile=artifact.source, tofile=f"{artifact.url}", lineterm=""))
        if len(diff) > _DIFF_LINES:
            diff = [*diff[:_DIFF_LINES], f"... {len(diff) - _DIFF_LINES} more diff line(s)"]
        changes.append(
            ArtifactChange(artifact.name, artifact.url, artifact.version, "edited", fetched_version, "\n".join(diff))
        )
    return changes
