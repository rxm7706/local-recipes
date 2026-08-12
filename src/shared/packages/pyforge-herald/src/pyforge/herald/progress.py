"""Progress record storage (Story 8.1, scaled-down Epic 8; Story 13.3
swapped the backing store to SQLite).

The full Epic 8 spec
(``_bmad-output/projects/pyforge-herald/planning-artifacts/epics-with-stories.md``
lines 359-568) assumes a live PostgreSQL/SQLite database behind SQLAlchemy +
Alembic migrations. Story 13.3 delivers the SQLite half of that (one shared
``.herald/herald.db``, via ``db.py``'s stdlib-only connection/migration
layer) behind this module's unchanged public API -- every function
signature and the ``Progress`` dataclass are identical to Story 8.1's
original JSON-file design; only the internals changed. See ``db.py``'s own
module docstring for the migration runner, and
``docs/dreams/herald-moments-2-4-live-backend.md`` for the still-deferred
live-backend shape (a running server) this module's data-access seam is
meant to swap behind without a CLI/web-tab contract change.

**Uniqueness key.** ``(station, date)`` -- the epics doc's own Story 8.2 AC
("Creates new Progress record for today (if not exists)") implies at most
one record per station per calendar day. ``upsert`` enforces this: a second
``--update`` for the same station/day replaces the existing record in place
(bumping ``updated_at``, preserving the original ``id``/``created_at``)
rather than accumulating duplicates.

**Concurrency (Story 13.1, closing ``DW-1-4-2``; Story 13.3 moved the
mechanism).** ``upsert``'s whole read-modify-write span now runs inside
``db.transaction`` -- SQLite's own ``BEGIN IMMEDIATE``/``COMMIT``, WAL mode
plus a generous ``busy_timeout`` -- rather than ``locking.locked`` on a
sidecar lock file: a second concurrent ``upsert`` call for the same
``progress_path`` blocks until the first transaction commits, so two
writers targeting different ``(station, date)`` keys can never silently
drop one update. See ``db.py``'s module docstring for why this replaces
Story 13.1's fcntl/msvcrt lock for this module.

``write_all`` -- this module's other public writer -- takes the same
transaction ``upsert`` does, for the same reason the old lock-based design
required it: a lock-free (or, now, transaction-free) public whole-table
writer would reopen the same lost-update race against a concurrent
``upsert``. ``upsert`` calls the private ``_write_all_conn`` from inside its
own already-open transaction instead of the public ``write_all``, since
SQLite (like ``locking.locked``) does not support a connection opening a
second transaction on top of one it already holds."""

from __future__ import annotations

import json
import sqlite3
import uuid
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from datetime import date as date_cls
from pathlib import Path

from . import db, errors

DEFAULT_PROGRESS_PATH = db.DEFAULT_DB_PATH
"""Story 13.3: redefined to ``db.DEFAULT_DB_PATH`` (``.herald/herald.db``,
shared with ``claims.py``/``notices.py``) rather than removed, so every
existing call site (``cli.py``'s ``progress.DEFAULT_PROGRESS_PATH``) needs
zero changes."""

STATIONS: tuple[str, ...] = (
    "warden",
    "atlas",
    "marshal",
    "mason",
    "doctor",
    "scribe",
    "steward",
    "herald",
)
"""The known PyForge Guild stations -- mirrors ``web/src/components/Sidebar.jsx``'s
``STATIONS`` list. Used only to produce a helpful "did you mean" error
message (``cli.py``'s unknown-station check); an operator naming a station
outside this tuple is still free to record progress for it -- this module
never rejects an unrecognized station, only the CLI's own error message
consults the list."""


@dataclass(frozen=True)
class Progress:
    """One station's progress record for one date.

    ``date`` is an ISO ``YYYY-MM-DD`` string (a calendar day, not a
    timestamp -- matches the CLI's own ``--date-range`` convention).
    ``created_at``/``updated_at`` are ISO 8601 UTC datetimes."""

    id: str
    station: str
    date: str
    shipped_capabilities: list[str] = field(default_factory=list)
    compute_hours: float = 0.0
    token_spend: int = 0
    wall_clock_hours: float = 0.0
    unblock_narrative: str = ""
    created_at: str = ""
    updated_at: str = ""


def new_id() -> str:
    return uuid.uuid4().hex


def now_iso() -> str:
    return datetime.now(UTC).isoformat()


# --- storage (Story 13.3: SQLite via db.py) --------------------------------

_SELECT_ALL_SQL = (
    "SELECT id, station, date, shipped_capabilities, compute_hours, "
    "token_spend, wall_clock_hours, unblock_narrative, created_at, "
    "updated_at FROM progress ORDER BY station, date"
)


def _row_to_progress(row: sqlite3.Row) -> Progress:
    return Progress(
        id=row["id"],
        station=row["station"],
        date=row["date"],
        shipped_capabilities=json.loads(row["shipped_capabilities"]),
        compute_hours=row["compute_hours"],
        token_spend=row["token_spend"],
        wall_clock_hours=row["wall_clock_hours"],
        unblock_narrative=row["unblock_narrative"],
        created_at=row["created_at"],
        updated_at=row["updated_at"],
    )


def _select_all(conn: sqlite3.Connection) -> list[Progress]:
    """Every stored record, read through ``conn`` directly -- shared by
    ``read_all`` (an ad hoc unlocked connection, via ``db.connect``) and
    ``upsert`` (the same connection its own ``db.transaction`` already
    holds), so a caller inside a transaction reads its own connection's
    view rather than opening a second, uncoordinated one."""
    rows = conn.execute(_SELECT_ALL_SQL).fetchall()
    return [_row_to_progress(row) for row in rows]


def _write_all_conn(conn: sqlite3.Connection, records: list[Progress]) -> None:
    """``write_all``'s body, against an already-open connection -- for
    callers that already hold ``db.transaction`` (``upsert``). Never call
    this outside of one: it issues no ``BEGIN``/``COMMIT`` of its own.

    Full replace (delete every row, then insert ``records``), mirroring the
    JSON-era ``_write_all_unlocked``'s whole-array overwrite semantics --
    ``write_all`` is a public whole-table writer, not a merge."""
    ordered = sorted(records, key=lambda r: (r.station, r.date))
    conn.execute("DELETE FROM progress")
    conn.executemany(
        "INSERT INTO progress (id, station, date, shipped_capabilities, "
        "compute_hours, token_spend, wall_clock_hours, unblock_narrative, "
        "created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                r.id,
                r.station,
                r.date,
                json.dumps(r.shipped_capabilities),
                r.compute_hours,
                r.token_spend,
                r.wall_clock_hours,
                r.unblock_narrative,
                r.created_at,
                r.updated_at,
            )
            for r in ordered
        ],
    )


def read_all(progress_path: Path) -> list[Progress]:
    """Every stored record, sorted by ``(station, date)``, or ``[]`` when
    the database (and every legacy JSON file next to it) has no records
    yet."""
    with db.connect(progress_path) as conn:
        return _select_all(conn)


def write_all(progress_path: Path, records: list[Progress]) -> None:
    """Persist ``records`` wholesale (replacing every existing row),
    inside its own ``db.transaction`` -- see ``_write_all_conn``."""
    with db.transaction(progress_path) as conn:
        _write_all_conn(conn, records)


def upsert(
    progress_path: Path,
    *,
    station: str,
    date: str,
    shipped_capabilities: list[str],
    compute_hours: float,
    token_spend: int,
    wall_clock_hours: float,
    unblock_narrative: str,
) -> Progress:
    """Create today's (or ``date``'s) record for ``station``, or replace it
    in place if one already exists for the same ``(station, date)`` key
    (Story 8.2/8.3's "Creates new Progress record for today (if not
    exists)" AC). Returns the stored record.

    Raises ``errors.HeraldError`` for a negative cost field -- none of
    compute_hours/token_spend/wall_clock_hours can meaningfully be
    negative, and without this check a typo'd flag was silently stored
    and rendered as-is (e.g. "-5h compute") with no indication anything
    was wrong."""
    if compute_hours < 0:
        raise db.errors.HeraldError("compute_hours must not be negative")
    if token_spend < 0:
        raise db.errors.HeraldError("token_spend must not be negative")
    if wall_clock_hours < 0:
        raise db.errors.HeraldError("wall_clock_hours must not be negative")
    with db.transaction(progress_path) as conn:
        records = _select_all(conn)
        timestamp = now_iso()
        for index, existing in enumerate(records):
            if existing.station == station and existing.date == date:
                updated = Progress(
                    id=existing.id,
                    station=station,
                    date=date,
                    shipped_capabilities=list(shipped_capabilities),
                    compute_hours=compute_hours,
                    token_spend=token_spend,
                    wall_clock_hours=wall_clock_hours,
                    unblock_narrative=unblock_narrative,
                    created_at=existing.created_at,
                    updated_at=timestamp,
                )
                records[index] = updated
                _write_all_conn(conn, records)
                return updated
        created = Progress(
            id=new_id(),
            station=station,
            date=date,
            shipped_capabilities=list(shipped_capabilities),
            compute_hours=compute_hours,
            token_spend=token_spend,
            wall_clock_hours=wall_clock_hours,
            unblock_narrative=unblock_narrative,
            created_at=timestamp,
            updated_at=timestamp,
        )
        records.append(created)
        _write_all_conn(conn, records)
        return created


def latest_for_station(progress_path: Path, station: str) -> Progress | None:
    """The most recent (by ``date``) record for ``station``, or ``None``
    when there is none."""
    matches = [r for r in read_all(progress_path) if r.station == station]
    if not matches:
        return None
    return max(matches, key=lambda r: r.date)


def list_records(
    progress_path: Path,
    *,
    station: str | None = None,
    date_range: tuple[date_cls, date_cls] | None = None,
) -> list[Progress]:
    """Every record matching the optional ``station``/``date_range``
    filters, newest first (by ``date``, then ``station`` as a tiebreak for
    determinism)."""
    records = read_all(progress_path)
    if station is not None:
        records = [r for r in records if r.station == station]
    if date_range is not None:
        start, end = date_range
        records = [r for r in records if start <= date_cls.fromisoformat(r.date) <= end]
    return sorted(records, key=lambda r: (r.date, r.station), reverse=True)
