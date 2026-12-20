"""A v6 ledger's rows written as plans, for the ledger and status detectors' tests (doctor Story 83.5).

Before the move to BMAD v7 these tests wrote a project's ``sprint-status-ledger.yaml``; a story's status is now its
plan's frontmatter. ``write(root, project, rows)`` writes ``rows`` (a ledger's ``key: status`` pairs) as the
project's initiative through the testing kit (marshal Story 139.3): one entry per story key, whose plan reads the
row's status and carries the key as its ``story`` (the v6 key the conversion keeps) and its ``v6_key``; an ``epic-<n>``
row is that epic ticket's ``status``. Every call rebuilds the whole store from the rows and files each project of
``root`` was given, so a later call replaces only its own project's, and ``delete`` takes a project out.

A test loads this module with ``importlib`` (``load()``), as ``tests/fixtures/ticket_tree/program.py`` is loaded.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
from pathlib import Path
from types import ModuleType

from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

#: Project names the v6 tests gave that are no station: each stands for a station of its own.
_ALIASES = {"alpha": "atlas", "beta": "herald", "proj": "mason"}
_STORY = re.compile(r"^(\d+)-(\d+)-")
_EPIC = re.compile(r"^epic-(\d+)$")
#: The epic a key that holds no ``<epic>-<seq>`` id is written under, and the first id it takes there.
_SPARE_EPIC = 900
_STATE: dict[Path, dict[str, dict[str, dict[str, str]]]] = {}


def initiative(project: str) -> str:
    """The station a test's project name stands for (``pyforge-doctor``, ``doctor``, ``alpha``)."""
    short = project.removeprefix("pyforge-")
    return _ALIASES.get(short, short)


def folder(root: Path, project: str) -> Path:
    return planning_store.initiative_dir(Path(root), initiative(project))


def _state(root: Path) -> dict[str, dict[str, dict[str, str]]]:
    return _STATE.setdefault(Path(root).resolve(), {})


def write(root: Path, project: str, rows: dict[str, str]) -> Path:
    """Write ``rows`` as ``project``'s plans and return its initiative's folder."""
    entry = _state(root).setdefault(initiative(project), {"rows": {}, "files": {}})
    entry["rows"] = dict(rows)
    _rebuild(Path(root))
    return folder(root, project)


def merge(root: Path, project: str, rows: dict[str, str], *, keep: bool = False) -> Path:
    """Add ``rows`` to ``project``'s plans; a key already written keeps its status when ``keep`` is set. A test that
    wrote a Tier-3 feed and a ledger for one project wrote two files; both are now the one initiative's plans."""
    entry = _state(root).setdefault(initiative(project), {"rows": {}, "files": {}})
    entry["rows"] = {**entry["rows"], **rows} if not keep else {**rows, **entry["rows"]}
    _rebuild(Path(root))
    return folder(root, project)


def write_file(root: Path, project: str, name: str, text: str) -> Path:
    """Write ``name`` beside ``project``'s initiative ticket (a ``marshal-policy.toml``, a ``rekey-<date>.md``)."""
    entry = _state(root).setdefault(initiative(project), {"rows": {}, "files": {}})
    entry["files"][name] = text
    _rebuild(Path(root))
    return folder(root, project) / name


def write_ticket(root: Path, project: str, text: str, memlog: str | None = None) -> Path:
    """Make ``text`` ``project``'s initiative ticket (where the fold carries its Spec) and ``memlog`` the
    ``.memlog.md`` beside it (none when ``None``); a v6 test copied a ``SPEC.md`` and its memlog."""
    entry = _state(root).setdefault(initiative(project), {"rows": {}, "files": {}})
    entry["ticket"] = (text, memlog)
    _rebuild(Path(root))
    return planning_store.initiative_dir(Path(root), initiative(project)) / f"{folder(root, project).name}.md"


def delete(root: Path, project: str) -> None:
    _state(root).pop(initiative(project), None)
    _rebuild(Path(root))


def plan(root: Path, project: str, key: str) -> Path:
    """The plan written for ``key``."""
    for path in folder(root, project).glob("tickets/*/tickets/*-plan.md"):
        if f'\nstory: "{key}"\n'.encode() in path.read_bytes():
            return path
    raise KeyError(key)


def _epics(rows: dict[str, str]) -> tuple[kit.Epic, ...]:
    epics: dict[int, list[kit.Entry]] = {}
    statuses: dict[int, str] = {}
    taken: set[tuple[int, int]] = set()
    spare = 1000
    for key, status in rows.items():
        epic = _EPIC.match(key)
        if epic is not None:
            statuses[int(epic.group(1))] = status
            continue
        if key.startswith("epic-"):
            continue  # an epic's retrospective row: no ticket of v7 holds it
        story = _STORY.match(key)
        number = (int(story.group(1)), int(story.group(2))) if story else None
        if number is None or number in taken:
            number, spare = (_SPARE_EPIC, spare), spare + 1
        taken.add(number)
        epics.setdefault(number[0], []).append(
            kit.Entry(
                id=number[1],
                title=key,
                v6_key=key,
                plan=kit.Plan(status=status, frontmatter={"story": key}),
            )
        )
    for number in statuses:
        epics.setdefault(number, [])
    return tuple(
        kit.Epic(
            id=number,
            title=f"Epic {number}",
            entries=tuple(entries),
            frontmatter={"status": statuses[number]} if number in statuses else {},
        )
        for number, entries in sorted(epics.items())
    )


def _rebuild(root: Path) -> None:
    store = planning_store.store_root(root)
    if store.exists():
        shutil.rmtree(store)
    state = _state(root)
    if not state:
        return
    kit.build_store(
        root,
        tuple(
            kit.Initiative(name=name, epics=_epics(entry["rows"]), files=dict(entry["files"]))
            for name, entry in state.items()
        ),
    )
    for name, entry in state.items():
        if "ticket" not in entry:
            continue
        text, memlog = entry["ticket"]
        home = planning_store.initiative_dir(root, name)
        (home / f"{home.name}.md").write_text(text, encoding="utf-8")
        if memlog is None:
            (home / ".memlog.md").unlink(missing_ok=True)
        else:
            (home / ".memlog.md").write_text(memlog, encoding="utf-8")


def load() -> ModuleType:
    """This module, loaded by path (a test module's own import of it)."""
    spec = importlib.util.spec_from_file_location("doctor_plan_ledger_rows", Path(__file__))
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
