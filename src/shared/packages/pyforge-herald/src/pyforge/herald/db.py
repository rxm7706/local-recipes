"""SQLite storage foundation for ``progress.py``/``claims.py``/``notices.py``
(Story 13.3, replacing Story 13.1's per-file ``fcntl``/``msvcrt`` advisory
lock for those three modules). Greenfield: no SQLite code, and no
migration-runner pattern, existed anywhere in this package -- or anywhere
else in this monorepo -- before this story, so this module establishes the
pattern from scratch rather than following an in-repo precedent.

**One shared database, not three files.** ``.herald/herald.db`` carries all
three modules' data (``progress``, ``claims``, ``notices_index``,
``notices_redirects`` tables) -- ``epics.md``'s own AC says "the database"
(singular). ``state.py``'s ``.herald/bridge-state.json`` is untouched and
out of this story's Surface; it keeps ``locking.py``.

**Migrations are embedded Python, not ``.sql`` files.** A separate
``migrations/*.sql`` directory would need to ship as package data through
hatchling -- a packaging-data risk with no in-repo precedent to follow (this
package has never shipped non-``.py`` data files). A version-indexed tuple
of plain Python functions, each executing its own SQL via
``sqlite3.Connection.executescript``/``execute``, needs nothing beyond what
every other module in this package already ships: importable ``.py`` source.

**Migration runner.** ``PRAGMA user_version`` (an integer baked into the
database file's own header, no schema table needed to track it) records the
schema version. ``connect()`` checks it on every open -- read or write alike
-- and applies any pending migration in ``_MIGRATIONS`` inside its own
``BEGIN IMMEDIATE``/``COMMIT`` transaction, so a migration that fails
(a corrupt legacy JSON file, see below) leaves nothing partially applied:
either the whole migration lands and ``user_version`` advances, or the
transaction rolls back and ``user_version`` stays exactly where it was.
A ``user_version`` ABOVE ``LATEST_VERSION`` -- a database written by a
future version of this module this one does not know how to read -- halts
immediately with ``errors.HeraldError`` rather than guessing whether to
upgrade or downgrade it (this story's spec, ``## Boundaries & Constraints``
-> Block If).

**Legacy JSON import, once.** Migration 1 (the only migration this story
ships) also imports any pre-existing ``.herald/{progress,claims,
notices-index}.json`` sitting next to the new database file, so an operator
who already recorded progress/claims/notices under Story 8.1/9.1/10.1's
JSON-file storage does not lose it. The three ``_import_legacy_*`` functions
below duplicate (rather than call) ``progress.py``/``claims.py``/
``notices.py``'s own field-validation logic: ``db.py`` is a dependency OF
those three modules (each redefines its ``DEFAULT_*_PATH`` to
``db.DEFAULT_DB_PATH``), so importing them back from here would be
circular. A legacy file that fails this validation raises
``errors.HeraldError`` naming the file -- the same structural-failure
discipline (AD-6) ``read_all``/``_load_index_document`` always applied --
and, because the import runs inside migration 1's own transaction, nothing
from ANY of the three files is partially imported: one corrupt file fails
the whole migration.

**Connection setup: WAL + a generous ``busy_timeout``, per the epic's own
named alternative to Story 13.1's fcntl lock** ("moving to one real
database with native locking/transactions"). ``WAL`` (write-ahead log) mode
lets an unlocked reader see the last-committed snapshot without ever
blocking behind an open writer transaction -- preserving today's exact
"reads never block" behavior. ``busy_timeout`` (30s, comfortably above any
contention window this package's own test suite or a real operator session
would hit) makes a second writer's ``BEGIN IMMEDIATE`` block-and-retry
against a held write lock instead of raising ``sqlite3.OperationalError:
database is locked`` -- the direct SQLite equivalent of ``locking.locked``'s
"no timeout, block however long it takes" contract.

**Read connections also apply pending migrations.** ``connect()`` makes no
read/write distinction: even a pure read (``progress.read_all``,
``claims.list_claims``, ...) against a fresh repo creates
``.herald/herald.db`` and applies migration 1, the same as a write would.
This is a deliberate simplification over threading a read/write flag
through every caller -- the migration check itself is cheap (one
``PRAGMA user_version`` read) once the schema is already current, and no
caller anywhere in this package's public API distinguishes "open for
reading" from "open for writing" today either (``locking.locked`` was
likewise only ever taken by writers, but every reader already tolerated a
missing file by returning ``[]``/an empty document -- creating an empty,
schema-applied database file instead is a strict superset of that, never a
behavior regression a caller can observe through the public read
functions)."""

from __future__ import annotations

import contextlib
import json
import sqlite3
from collections.abc import Callable, Iterator
from pathlib import Path

from . import errors

DEFAULT_DB_PATH = Path(".herald/herald.db")
"""Mirrors every other module's ``DEFAULT_*_PATH`` convention: relative to
a repo root the caller resolves. ``progress.DEFAULT_PROGRESS_PATH``,
``claims.DEFAULT_CLAIMS_PATH``, and ``notices.DEFAULT_INDEX_PATH`` are all
redefined to this same constant (see their own modules) -- one physical
file backs all three."""

_BUSY_TIMEOUT_MS = 30_000
"""30s: comfortably above the longest deliberate contention window this
package's own test suite forces (0.2s, in the ``threading.Barrier``
concurrency tests) or a real operator would plausibly wait through, while
still eventually surfacing a genuinely stuck writer as an error rather than
hanging forever -- ``locking.locked``'s own "no timeout" contract is an
OS-level advisory lock released automatically on process exit/crash, which
has no SQLite equivalent to lean on the same way."""

LATEST_VERSION = 1
"""The schema version this module knows how to read and write. Checked
against ``PRAGMA user_version`` on every ``connect()`` -- see the module
docstring's Migration runner section."""


def _create_schema(conn: sqlite3.Connection) -> None:
    """Migration 1's table set -- illustrative shape from this story's spec
    Design Notes, exhaustively: nested lists (``shipped_capabilities``,
    ``evidence``, ``edit_history``, ``revisions``) are stored as JSON TEXT
    columns rather than normalized child tables, since no cross-record
    query is named by any acceptance criterion (Simplicity First).

    ``claims.id`` and ``notices_redirects``/``notices_index`` are
    deliberately NOT declared ``PRIMARY KEY``/``UNIQUE`` at the SQL level
    where the Python layer above already tolerates (and, for claims, has
    tests that deliberately construct) a duplicate: ``claims.py``'s own
    ``_require_unique_ids`` is a request-time Python guard specifically
    because a hand-edited or ``id_factory``-injected duplicate claim id
    must be readable long enough to be DIAGNOSED (``revalidate_all`` raises
    naming the file), not rejected by a `write` that already happened. A
    SQL ``UNIQUE`` constraint would instead raise a raw
    ``sqlite3.IntegrityError`` out of whichever write happened to insert
    the second row -- the wrong failure mode, at the wrong time. ``progress``
    keeps its ``UNIQUE(station, date)`` constraint (the story's own Design
    Notes show it explicitly): ``upsert`` already guarantees at most one row
    per key before this constraint would ever be tested, and
    ``notices_index.component``/``notices_redirects.old_component`` keep
    their ``PRIMARY KEY``s -- both already behave as dict keys one level up
    (``document["notices"][component] = ...``), so a second write for the
    same key was always a silent overwrite, never a coexisting duplicate."""
    conn.executescript(
        """
        CREATE TABLE progress (
            id TEXT NOT NULL,
            station TEXT NOT NULL,
            date TEXT NOT NULL,
            shipped_capabilities TEXT NOT NULL,
            compute_hours REAL NOT NULL,
            token_spend INTEGER NOT NULL,
            wall_clock_hours REAL NOT NULL,
            unblock_narrative TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            UNIQUE(station, date)
        );

        CREATE TABLE claims (
            id TEXT NOT NULL,
            project_name TEXT NOT NULL,
            status TEXT NOT NULL,
            thesis TEXT,
            shipped_date TEXT,
            created_at TEXT NOT NULL,
            published_at TEXT,
            closed_at TEXT,
            updated_at TEXT NOT NULL,
            evidence TEXT NOT NULL,
            edit_history TEXT NOT NULL
        );

        CREATE TABLE notices_index (
            component TEXT PRIMARY KEY,
            type TEXT NOT NULL,
            what TEXT NOT NULL,
            why TEXT NOT NULL,
            migration TEXT NOT NULL,
            deadline TEXT,
            reason_link TEXT,
            status TEXT NOT NULL,
            path TEXT NOT NULL,
            created_at TEXT NOT NULL,
            published_at TEXT,
            closed_at TEXT,
            closed_by TEXT,
            close_reason TEXT,
            revisions TEXT NOT NULL
        );

        CREATE TABLE notices_redirects (
            old_component TEXT PRIMARY KEY,
            new_component TEXT NOT NULL
        );
        """
    )


# --- legacy JSON import (migration 1 only; see module docstring) -----------


def _reject_duplicate_keys(pairs: list[tuple[str, object]]) -> dict[str, object]:
    """Mirrors every module's own ``_reject_duplicate_keys``: a duplicated
    key within one legacy JSON object is a hand-edit that must fail the
    import structurally, never silently last-wins."""
    document: dict[str, object] = {}
    for key, value in pairs:
        if key in document:
            raise ValueError(f"duplicate key {key!r}")
        document[key] = value
    return document


def _load_legacy_json(legacy_path: Path) -> object:
    """The parsed JSON value at ``legacy_path``. Raises ``errors.HeraldError``
    naming the file for malformed JSON or an unreadable file -- the three
    ``_import_legacy_*`` callers each additionally check the top-level
    shape and per-record fields their own module's read path always
    checked."""
    try:
        with legacy_path.open(encoding="utf-8") as fh:
            return json.load(fh, object_pairs_hook=_reject_duplicate_keys)
    except (ValueError, OSError, RecursionError) as exc:
        raise errors.HeraldError(
            f"legacy file {legacy_path} could not be imported: {exc}"
        ) from exc


_LEGACY_PROGRESS_FIELDS = frozenset(
    (
        "id",
        "station",
        "date",
        "shipped_capabilities",
        "compute_hours",
        "token_spend",
        "wall_clock_hours",
        "unblock_narrative",
        "created_at",
        "updated_at",
    )
)


def _legacy_progress_problem(record: object) -> str | None:
    """Duplicates ``progress._fields_problem`` -- see the module docstring's
    Legacy JSON import section for why this can't call it directly."""
    if not isinstance(record, dict):
        return "entry is not a JSON object"
    unknown = sorted(set(record) - _LEGACY_PROGRESS_FIELDS)
    if unknown:
        return f"unknown field(s) {', '.join(map(repr, unknown))}"
    missing = sorted(_LEGACY_PROGRESS_FIELDS - set(record))
    if missing:
        return f"missing field(s) {', '.join(map(repr, missing))}"
    if not isinstance(record["id"], str):
        return "field 'id' must be a string"
    if not isinstance(record["station"], str):
        return "field 'station' must be a string"
    if not isinstance(record["date"], str):
        return "field 'date' must be a string"
    caps = record["shipped_capabilities"]
    if not isinstance(caps, list) or not all(isinstance(c, str) for c in caps):
        return "field 'shipped_capabilities' must be an array of strings"
    if not isinstance(record["compute_hours"], (int, float)) or isinstance(
        record["compute_hours"], bool
    ):
        return "field 'compute_hours' must be a number"
    if not isinstance(record["token_spend"], int) or isinstance(
        record["token_spend"], bool
    ):
        return "field 'token_spend' must be an integer"
    if not isinstance(record["wall_clock_hours"], (int, float)) or isinstance(
        record["wall_clock_hours"], bool
    ):
        return "field 'wall_clock_hours' must be a number"
    if not isinstance(record["unblock_narrative"], str):
        return "field 'unblock_narrative' must be a string"
    if not isinstance(record["created_at"], str):
        return "field 'created_at' must be a string"
    if not isinstance(record["updated_at"], str):
        return "field 'updated_at' must be a string"
    return None


def _import_legacy_progress(conn: sqlite3.Connection, legacy_path: Path) -> None:
    """One-time import of a pre-Story-13.3 ``.herald/progress.json`` array
    into the new ``progress`` table. A no-op when ``legacy_path`` does not
    exist."""
    if not legacy_path.exists():
        return
    document = _load_legacy_json(legacy_path)
    if not isinstance(document, list):
        raise errors.HeraldError(
            f"legacy file {legacy_path} does not hold a JSON array at its "
            f"top level; refusing to import"
        )
    rows = []
    for index, entry in enumerate(document):
        problem = _legacy_progress_problem(entry)
        if problem:
            raise errors.HeraldError(
                f"legacy file {legacy_path} has a malformed record at "
                f"index {index}: {problem}"
            )
        rows.append(
            (
                entry["id"],
                entry["station"],
                entry["date"],
                json.dumps(entry["shipped_capabilities"]),
                entry["compute_hours"],
                entry["token_spend"],
                entry["wall_clock_hours"],
                entry["unblock_narrative"],
                entry["created_at"],
                entry["updated_at"],
            )
        )
    conn.executemany(
        "INSERT INTO progress (id, station, date, shipped_capabilities, "
        "compute_hours, token_spend, wall_clock_hours, unblock_narrative, "
        "created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        rows,
    )


_LEGACY_EVIDENCE_FIELDS = frozenset(("type", "url", "label", "validated", "validated_at"))
_LEGACY_THESIS_VERSION_FIELDS = frozenset(("thesis", "edited_at"))
_LEGACY_CLAIM_FIELDS = frozenset(
    (
        "id",
        "project_name",
        "status",
        "thesis",
        "shipped_date",
        "created_at",
        "published_at",
        "closed_at",
        "updated_at",
        "evidence",
        "edit_history",
    )
)


def _legacy_evidence_problem(entry: object) -> str | None:
    if not isinstance(entry, dict):
        return "evidence entry is not a JSON object"
    unknown = sorted(set(entry) - _LEGACY_EVIDENCE_FIELDS)
    if unknown:
        return f"evidence entry has unknown field(s) {', '.join(map(repr, unknown))}"
    missing = sorted({"type", "url", "label"} - set(entry))
    if missing:
        return f"evidence entry is missing field(s) {', '.join(map(repr, missing))}"
    return None


def _legacy_thesis_version_problem(entry: object) -> str | None:
    if not isinstance(entry, dict):
        return "edit_history entry is not a JSON object"
    unknown = sorted(set(entry) - _LEGACY_THESIS_VERSION_FIELDS)
    if unknown:
        return f"edit_history entry has unknown field(s) {', '.join(map(repr, unknown))}"
    missing = sorted(_LEGACY_THESIS_VERSION_FIELDS - set(entry))
    if missing:
        return f"edit_history entry is missing field(s) {', '.join(map(repr, missing))}"
    return None


def _legacy_claim_problem(entry: object) -> str | None:
    """Duplicates ``claims._claim_from_dict``'s validation -- see the module
    docstring's Legacy JSON import section."""
    if not isinstance(entry, dict):
        return "entry is not a JSON object"
    unknown = sorted(set(entry) - _LEGACY_CLAIM_FIELDS)
    if unknown:
        return f"unknown field(s) {', '.join(map(repr, unknown))}"
    missing = sorted({"id", "project_name", "status", "created_at", "updated_at"} - set(entry))
    if missing:
        return f"missing field(s) {', '.join(map(repr, missing))}"
    for item in entry.get("evidence", []):
        problem = _legacy_evidence_problem(item)
        if problem:
            return problem
    for item in entry.get("edit_history", []):
        problem = _legacy_thesis_version_problem(item)
        if problem:
            return problem
    return None


def _import_legacy_claims(conn: sqlite3.Connection, legacy_path: Path) -> None:
    """One-time import of a pre-Story-13.3 ``.herald/claims.json`` array
    into the new ``claims`` table. A no-op when ``legacy_path`` does not
    exist."""
    if not legacy_path.exists():
        return
    document = _load_legacy_json(legacy_path)
    if not isinstance(document, list):
        raise errors.HeraldError(
            f"legacy file {legacy_path} does not hold a JSON array at its "
            f"top level; refusing to import"
        )
    rows = []
    for index, entry in enumerate(document):
        problem = _legacy_claim_problem(entry)
        if problem:
            raise errors.HeraldError(
                f"legacy file {legacy_path} has a malformed record at "
                f"index {index}: {problem}"
            )
        evidence = [
            {
                "type": item["type"],
                "url": item["url"],
                "label": item["label"],
                "validated": bool(item.get("validated", False)),
                "validated_at": item.get("validated_at"),
            }
            for item in entry.get("evidence", [])
        ]
        edit_history = [
            {"thesis": item["thesis"], "edited_at": item["edited_at"]}
            for item in entry.get("edit_history", [])
        ]
        rows.append(
            (
                entry["id"],
                entry["project_name"],
                entry["status"],
                entry.get("thesis"),
                entry.get("shipped_date"),
                entry["created_at"],
                entry.get("published_at"),
                entry.get("closed_at"),
                entry["updated_at"],
                json.dumps(evidence),
                json.dumps(edit_history),
            )
        )
    conn.executemany(
        "INSERT INTO claims (id, project_name, status, thesis, shipped_date, "
        "created_at, published_at, closed_at, updated_at, evidence, "
        "edit_history) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        rows,
    )


_LEGACY_NOTICE_FIELDS = frozenset(
    (
        "type",
        "component",
        "what",
        "why",
        "migration",
        "deadline",
        "reason_link",
        "status",
        "path",
        "created_at",
        "published_at",
        "closed_at",
        "closed_by",
        "close_reason",
        "revisions",
    )
)
_LEGACY_REQUIRED_NOTICE_FIELDS = frozenset(
    (
        "type",
        "component",
        "what",
        "why",
        "migration",
        "deadline",
        "reason_link",
        "status",
        "path",
        "created_at",
    )
)


def _legacy_notice_problem(component: object, entry: object) -> str | None:
    """Duplicates ``notices._entry_to_notice``'s validation -- see the
    module docstring's Legacy JSON import section."""
    if not isinstance(entry, dict):
        return f"notice entry for {component!r} is not a JSON object"
    unknown = sorted(set(entry) - _LEGACY_NOTICE_FIELDS)
    if unknown:
        return f"notice entry for {component!r} has unknown field(s) {', '.join(map(repr, unknown))}"
    missing = sorted(_LEGACY_REQUIRED_NOTICE_FIELDS - set(entry))
    if missing:
        return f"notice entry for {component!r} is missing field(s) {', '.join(map(repr, missing))}"
    if not isinstance(entry.get("revisions", []), list):
        return f"notice entry for {component!r} has a malformed 'revisions' field"
    return None


def _import_legacy_notices(conn: sqlite3.Connection, legacy_path: Path) -> None:
    """One-time import of a pre-Story-13.3 ``.herald/notices-index.json``
    document (``{"notices": {...}, "redirects": {...}}``) into the new
    ``notices_index``/``notices_redirects`` tables. A no-op when
    ``legacy_path`` does not exist."""
    if not legacy_path.exists():
        return
    document = _load_legacy_json(legacy_path)
    if (
        not isinstance(document, dict)
        or not isinstance(document.get("notices"), dict)
        or not isinstance(document.get("redirects"), dict)
    ):
        raise errors.HeraldError(
            f"legacy file {legacy_path} is malformed: expected an object "
            f"with 'notices' and 'redirects' sub-objects"
        )
    notice_rows = []
    for component, entry in document["notices"].items():
        problem = _legacy_notice_problem(component, entry)
        if problem:
            raise errors.HeraldError(f"legacy file {legacy_path}: {problem}")
        notice_rows.append(
            (
                component,
                entry["type"],
                entry["what"],
                entry["why"],
                entry["migration"],
                entry.get("deadline"),
                entry.get("reason_link"),
                entry["status"],
                entry["path"],
                entry["created_at"],
                entry.get("published_at"),
                entry.get("closed_at"),
                entry.get("closed_by"),
                entry.get("close_reason"),
                json.dumps(entry.get("revisions", [])),
            )
        )
    redirect_rows = list(document["redirects"].items())
    for old_component, new_component in redirect_rows:
        if not isinstance(old_component, str) or not isinstance(new_component, str):
            raise errors.HeraldError(
                f"legacy file {legacy_path} has a malformed redirect entry: "
                f"{old_component!r} -> {new_component!r}"
            )
    conn.executemany(
        "INSERT INTO notices_index (component, type, what, why, migration, "
        "deadline, reason_link, status, path, created_at, published_at, "
        "closed_at, closed_by, close_reason, revisions) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        notice_rows,
    )
    conn.executemany(
        "INSERT INTO notices_redirects (old_component, new_component) VALUES (?, ?)",
        redirect_rows,
    )


def _migration_1(conn: sqlite3.Connection, db_path: Path) -> None:
    """Version 0 -> 1: create every table, then import whatever legacy JSON
    sits next to ``db_path`` (same directory, the three fixed filenames
    Story 8.1/9.1/10.1 always used) -- see the module docstring."""
    _create_schema(conn)
    legacy_dir = db_path.parent
    _import_legacy_progress(conn, legacy_dir / "progress.json")
    _import_legacy_claims(conn, legacy_dir / "claims.json")
    _import_legacy_notices(conn, legacy_dir / "notices-index.json")


_MIGRATIONS: tuple[Callable[[sqlite3.Connection, Path], None], ...] = (_migration_1,)
"""Index ``N - 1`` is the migration that takes the schema from version
``N - 1`` to version ``N``. Extend by appending, never by editing an
already-shipped entry."""


def _migrate(conn: sqlite3.Connection, db_path: Path) -> None:
    """Bring ``conn`` up to ``LATEST_VERSION``, or halt.

    A ``user_version`` above ``LATEST_VERSION`` means this database was
    written by a newer version of this module -- halts with
    ``errors.HeraldError`` rather than guessing whether to upgrade or
    downgrade it (Block If). Each pending migration runs inside its own
    ``BEGIN IMMEDIATE``/``COMMIT`` -- a failure (most likely: a corrupt
    legacy JSON file) rolls back that migration's own changes and leaves
    ``user_version`` exactly where it was, so nothing is partially
    imported."""
    current = conn.execute("PRAGMA user_version").fetchone()[0]
    if current > LATEST_VERSION:
        raise errors.HeraldError(
            f"herald database {db_path} is at schema version {current}, "
            f"newer than this version of herald knows how to read (latest "
            f"known: {LATEST_VERSION}); refusing to guess whether to "
            f"upgrade or downgrade it"
        )
    for version in range(current + 1, LATEST_VERSION + 1):
        migration = _MIGRATIONS[version - 1]
        conn.execute("BEGIN IMMEDIATE")
        try:
            migration(conn, db_path)
            conn.execute(f"PRAGMA user_version = {version}")
        except BaseException:
            conn.execute("ROLLBACK")
            raise
        else:
            conn.execute("COMMIT")


@contextlib.contextmanager
def connect(db_path: Path) -> Iterator[sqlite3.Connection]:
    """Open ``db_path``, applying WAL + ``busy_timeout`` and any pending
    migration, and yield the connection -- closed automatically when the
    ``with`` block exits. For an ad hoc, unlocked read (mirrors
    ``locking``'s equivalent of "no lock needed, just open and read").

    Creates ``db_path``'s parent directory if missing, exactly like every
    other module's writer already did for its own JSON file -- a caller
    never has to pre-create ``.herald/`` (see the module docstring's Read
    connections section for why this runs for reads too).

    Every failure opening the connection or applying pending pragmas/
    migrations that is not already an ``errors.HeraldError`` (raised by
    ``_migrate`` for the Block If / corrupt-legacy-file cases) is wrapped
    into one -- naming ``db_path`` -- rather than leaking a raw
    ``sqlite3.Error``/``OSError`` (AD-6)."""
    try:
        db_path.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise errors.HeraldError(
            f"herald database {db_path} could not be opened: {exc}"
        ) from exc
    try:
        conn = sqlite3.connect(db_path, isolation_level=None)
    except sqlite3.Error as exc:
        raise errors.HeraldError(
            f"herald database {db_path} could not be opened: {exc}"
        ) from exc
    try:
        conn.row_factory = sqlite3.Row
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute(f"PRAGMA busy_timeout={_BUSY_TIMEOUT_MS}")
            _migrate(conn, db_path)
        except errors.HeraldError:
            raise
        except sqlite3.Error as exc:
            raise errors.HeraldError(
                f"herald database {db_path} could not be opened: {exc}"
            ) from exc
        yield conn
    finally:
        conn.close()


@contextlib.contextmanager
def transaction(db_path: Path) -> Iterator[sqlite3.Connection]:
    """``connect()``, wrapped in one ``BEGIN IMMEDIATE``/``COMMIT`` --
    ``progress.py``/``claims.py``/``notices.py``'s replacement for
    ``locking.locked()``: acquires SQLite's own write lock immediately
    (blocking, up to ``busy_timeout``, if another writer already holds it --
    never raising "database is locked") and holds it for the ``with``
    block's whole read-modify-write span, exactly the span
    ``locking.locked`` used to guard. An exception raised inside the block
    rolls back instead of committing; either way the connection is closed
    on exit."""
    with connect(db_path) as conn:
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
        except BaseException:
            conn.execute("ROLLBACK")
            raise
        else:
            conn.execute("COMMIT")
