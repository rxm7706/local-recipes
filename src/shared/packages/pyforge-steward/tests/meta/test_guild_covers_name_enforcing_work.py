"""Story 166.4 (STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200): a cover of a guild capability rests on a ticket that
names the work that enforces it.

The guild initiative has no station and no code of its own. Its 30 capabilities are enforced by Stories that the
stations built, and operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', covers each one by an
entry of a guild epic. An entry that covers a guild id is a record of work another initiative built, so it must say
which Story built it and point at that Story's plan, which must exist and read ``done``. A cover whose entry names no
station Story, or whose plan cites no done plan of that station, is the cover this test fails on.

The module reads the guild's tickets and the stations' plans, so it is a live-tree test; the repository root is found
inside a function, never at import.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

PROGRAM = "_bmad-output/program-pyforge/tickets"
GUILD = f"{PROGRAM}/initiative-pyforge-guild"
STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
STORY = re.compile(rf"\b({'|'.join(STATIONS)}) Story (\d+\.\d+)\b")
PLAN_PATH = re.compile(rf"{PROGRAM}/initiative-pyforge-({'|'.join(STATIONS)})/tickets/[^\s`'\")]+-plan\.md")
GUILD_ID = re.compile(r"\b(?:GLDCHR|GATCOV|FTFLAG|CHNSTN)-CAP-\d+\b")
STATUS = re.compile(r"^status:\s*(\S+)\s*$", re.M)
TICKET = re.compile(r"^ticket:\s*(\S+)\s*$", re.M)


def _guild_entries(root: Path) -> list[tuple[str, dict, Path]]:
    """``(epic slug, entry table, epic's tickets folder)`` for each entry of each epic the guild initiative lists."""
    listing = root / GUILD / "tickets/tickets.toml"
    if not listing.is_file():
        return []
    out: list[tuple[str, dict, Path]] = []
    for epic in tomllib.loads(listing.read_text(encoding="utf-8")).get("epic", []):
        tickets = root / GUILD / "tickets" / epic["slug"] / "tickets"
        breakdown = tickets / "tickets.toml"
        if breakdown.is_file():
            for entry in tomllib.loads(breakdown.read_text(encoding="utf-8")).get("entry", []):
                out.append((epic["slug"], entry, tickets))
    return out


def _plan_of(tickets: Path, entry_id: object) -> str | None:
    """The text of the plan whose ``ticket`` is ``entry_id``, or ``None``."""
    for plan in sorted(tickets.glob("*-plan.md")):
        text = plan.read_text(encoding="utf-8")
        match = TICKET.search(text.split("---", 2)[1]) if text.startswith("---") else None
        if match and match.group(1) == str(entry_id):
            return text
    return None


def _station_entry_key(plan: Path) -> str | None:
    """The ``v6_key`` of the entry that ``plan`` belongs to, read from the ``tickets.toml`` beside it; ``""`` when the
    entry has none, ``None`` when no entry of that folder is the plan's ticket."""
    head = plan.read_text(encoding="utf-8").split("---", 2)[1]
    ticket = TICKET.search(head)
    breakdown = plan.parent / "tickets.toml"
    if ticket is None or not breakdown.is_file():
        return None
    for entry in tomllib.loads(breakdown.read_text(encoding="utf-8")).get("entry", []):
        if str(entry.get("id")) == ticket.group(1):
            return str(entry.get("v6_key", ""))
    return None


def _entry_text(entry: dict) -> str:
    parts = [str(entry.get(key, "")) for key in ("title", "description", "verify")]
    parts += [str(item) for key in ("notes", "references") for item in entry.get(key, [])]
    return "\n".join(parts)


def cover_problems(root: Path) -> list[str]:
    """Each cover of a guild id whose ticket names no work that enforces it: an entry that names no station Story, an
    entry with no plan, a plan that names another Story or cites no plan of the Story's station, and a cited plan that
    is missing, not ``done`` or the plan of another Story than the one named (its entry's ``v6_key`` must start
    ``<N>-<M>-`` for ``<station> Story N.M``)."""
    problems: list[str] = []
    for slug, entry, tickets in _guild_entries(root):
        ids = [cover for cover in entry.get("covers", []) if GUILD_ID.fullmatch(cover)]
        if not ids:
            continue
        who = f"{slug} entry {entry.get('id')} ({', '.join(ids)})"
        named = STORY.search(_entry_text(entry))
        if named is None:
            problems.append(f"{who} names no station Story that built the work")
            continue
        station, story = named.group(1), named.group(2)
        plan = _plan_of(tickets, entry.get("id"))
        if plan is None:
            problems.append(f"{who} has no plan")
            continue
        if f"{station} Story {story}" not in plan:
            problems.append(f"{who}: its plan names no {station} Story {story}")
            continue
        cited = [m for m in PLAN_PATH.finditer(plan) if m.group(1) == station]
        if not cited:
            problems.append(f"{who}: its plan cites no plan of the station ({station}) that built the work")
            continue
        for match in cited:
            path = root / match.group(0)
            if not path.is_file():
                problems.append(f"{who}: its plan cites a plan that does not exist: {match.group(0)}")
            elif (state := STATUS.search(path.read_text(encoding="utf-8").split("---", 2)[1])) is None or state.group(
                1
            ) != "done":
                problems.append(f"{who}: its plan cites a plan that is not done: {match.group(0)}")
            else:
                number, _, position = story.partition(".")
                key = _station_entry_key(path)
                if not key:
                    problems.append(
                        f"{who}: the cited plan's entry carries no v6_key to tie it to {station} Story {story}"
                    )
                elif not key.startswith(f"{number}-{position}-"):
                    problems.append(
                        f"{who}: {match.group(0)} is the plan of another Story ({key}), not {station} Story {story}"
                    )
    return problems


def covered_guild_ids(root: Path) -> set[str]:
    """Every guild id that an entry of a guild epic covers."""
    return {c for _, entry, _ in _guild_entries(root) for c in entry.get("covers", []) if GUILD_ID.fullmatch(c)}


def _repo_root() -> Path:
    """The checkout this test reads, resolved inside a function and never at import (the live-tree split rule)."""
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "pixi.toml").is_file() and (candidate / "src/shared/packages").is_dir():
            return candidate
    raise AssertionError("could not locate the repository root (pixi.toml beside src/shared/packages)")


def _write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _plant(
    root: Path,
    *,
    entry_text: str,
    plan_text: str | None,
    cited_plan: str | None = "done",
    station_key: str | None = "24-1-the-evaluator",
) -> None:
    """A guild with one epic holding one entry that covers ``GATCOV-CAP-1``, and the doctor plan its text may cite.

    ``station_key`` is the ``v6_key`` of the doctor entry that plan belongs to (``None``: the entry has none)."""
    epic = "epic-the-coverage-gate-rule-is-enforced"
    _write(root / GUILD / "tickets/tickets.toml", f'[[epic]]\nid = 1\nslug = "{epic}"\ncovers = ["GATCOV-CAP-1"]\n')
    folder = root / GUILD / "tickets" / epic
    _write(
        folder / "tickets/tickets.toml",
        f'[[entry]]\nid = 1\ntype = "story"\ntitle = "{entry_text}"\ncovers = ["GATCOV-CAP-1"]\n',
    )
    if plan_text is not None:
        _write(folder / "tickets/story-the-entry-plan.md", f"---\nticket: 1\nstatus: done\n---\n\n{plan_text}\n")
    if cited_plan is not None:
        station_plan = root / PROGRAM / "initiative-pyforge-doctor/tickets/epic-x/tickets/story-the-evaluator-plan.md"
        _write(station_plan, f"---\nticket: 1\nstatus: {cited_plan}\n---\n\nThe doctor plan.\n")
        key = f'v6_key = "{station_key}"\n' if station_key is not None else ""
        _write(
            station_plan.parent / "tickets.toml", f'[[entry]]\nid = 1\ntype = "story"\ntitle = "the evaluator"\n{key}'
        )


CITED = f"{PROGRAM}/initiative-pyforge-doctor/tickets/epic-x/tickets/story-the-evaluator-plan.md"


def test_the_guild_covers_name_their_enforcing_work() -> None:
    root = _repo_root()
    assert cover_problems(root) == []
    assert covered_guild_ids(root), "no guild epic covers a guild id: the check would pass on nothing"


def test_a_cover_whose_entry_and_plan_cite_a_done_station_plan_is_clean(tmp_path: Path) -> None:
    _plant(
        tmp_path,
        entry_text="doctor Story 24.1: the evaluator moves out of marshal",
        plan_text=f"Built by doctor Story 24.1. Its plan: {CITED}",
    )
    assert cover_problems(tmp_path) == []
    assert covered_guild_ids(tmp_path) == {"GATCOV-CAP-1"}


@pytest.mark.parametrize(
    ("entry_text", "plan_text", "cited_plan", "needle"),
    [
        (
            "the evaluator moves out of marshal",
            f"Built by doctor Story 24.1. Its plan: {CITED}",
            "done",
            "names no station Story",
        ),
        (
            "doctor Story 24.1: the evaluator moves out of marshal",
            None,
            "done",
            "has no plan",
        ),
        (
            "doctor Story 24.1: the evaluator moves out of marshal",
            "A plan that names the Story, doctor Story 24.1, and no plan of it.",
            "done",
            "cites no plan of the station",
        ),
        (
            "doctor Story 24.1: the evaluator moves out of marshal",
            f"Built by doctor Story 24.1. Its plan: {CITED}",
            None,
            "cites a plan that does not exist",
        ),
        (
            "doctor Story 24.1: the evaluator moves out of marshal",
            f"Built by doctor Story 24.1. Its plan: {CITED}",
            "in-progress",
            "cites a plan that is not done",
        ),
        (
            "doctor Story 24.1: the evaluator moves out of marshal",
            f"Built by marshal Story 24.1. Its plan: {CITED}",
            "done",
            "names no doctor Story",
        ),
    ],
    ids=[
        "entry-names-no-story",
        "no-plan",
        "plan-cites-no-plan",
        "cited-plan-missing",
        "cited-plan-not-done",
        "wrong-station",
    ],
)
def test_a_cover_that_names_no_enforcing_work_is_a_problem(
    tmp_path: Path, entry_text: str, plan_text: str | None, cited_plan: str | None, needle: str
) -> None:
    _plant(tmp_path, entry_text=entry_text, plan_text=plan_text, cited_plan=cited_plan)
    problems = cover_problems(tmp_path)
    assert len(problems) == 1 and needle in problems[0], problems


@pytest.mark.parametrize(
    ("station_key", "needle"),
    [
        ("24-2-an-import-linter-contract", "is the plan of another Story"),
        (None, "carries no v6_key"),
    ],
    ids=["cited-plan-of-another-story", "cited-plan-entry-has-no-key"],
)
def test_a_cover_whose_cited_plan_is_not_the_named_storys_is_a_problem(
    tmp_path: Path, station_key: str | None, needle: str
) -> None:
    _plant(
        tmp_path,
        entry_text="doctor Story 24.1: the evaluator moves out of marshal",
        plan_text=f"Built by doctor Story 24.1. Its plan: {CITED}",
        station_key=station_key,
    )
    problems = cover_problems(tmp_path)
    assert len(problems) == 1 and needle in problems[0], problems
