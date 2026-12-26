"""Story 166.4 (STEWRD-CAP-194, STEWRD-CAP-195, STEWRD-CAP-200): a cover of a guild capability rests on a ticket that
names the work that enforces it.

The guild initiative has no station and no code of its own. Its 30 capabilities are enforced by Stories that the
stations built, and operator ruling 2026-12-19 (dx), 'Guild epics per Spec (Recommended)', covers each one by an
entry of a guild epic. An entry that covers a guild id is a record of work another initiative built, so it must say
which Story built it and point at that Story's plan, which must exist and read ``done``. A cover whose entry names no
station Story, or whose plan cites no done plan of that station, is the cover this test fails on.

The ``tickets.py`` of BMAD v7.3.0 names a Story's new record ``-result.md``, where an earlier one is ``-plan.md``
(Story 164.20). "Plan" in this module's messages stands for either one: the guild entry's own record and the record
it cites may each be a plan or a result file, and both are read the same way.

The module reads the guild's tickets and the stations' records, so it is a live-tree test; the repository root is
found inside a function, never at import.
"""

from __future__ import annotations

import re
import shutil
import tomllib
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

PROGRAM = "_bmad-output/program-pyforge/tickets"
GUILD = f"{PROGRAM}/initiative-pyforge-guild"
STATIONS = ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
STORY = re.compile(rf"\b({'|'.join(STATIONS)}) Story (\d+\.\d+)\b")
RECORD_PATH = re.compile(
    rf"{PROGRAM}/initiative-pyforge-({'|'.join(STATIONS)})/tickets/[^\s`'\")]+-(?:plan|result)\.md"
)
GUILD_ID = re.compile(r"\b(?:GLDCHR|GATCOV|FTFLAG|CHNSTN)-CAP-\d+\b")
STATUS = re.compile(r"^status:\s*(\S+)\s*$", re.M)
TICKET = re.compile(r"^ticket:\s*(\S+)\s*$", re.M)
#: ``tickets.py`` takes a file whose ``type`` is story, spike or bug for the ticket itself, not for its record.
TICKET_FILE = re.compile(r"^type:\s*(?:story|spike|bug)\s*$", re.M)
#: From a first line ``---`` to the next line that is ``---``.
FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.M | re.S)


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


def _head(path: Path) -> str:
    """The frontmatter of the file at ``path``, or ``""`` when it has none or never closes it."""
    match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
    return match.group(1) if match else ""


def _is_unclosed(path: Path) -> bool:
    """Whether the file at ``path`` opens a frontmatter that no later ``---`` line closes."""
    text = path.read_text(encoding="utf-8")
    return text.startswith("---") and FRONTMATTER.match(text) is None


def _records(tickets: Path) -> list[Path]:
    return sorted([*tickets.glob("*-plan.md"), *tickets.glob("*-result.md")])


def _record_of(tickets: Path, entry_id: object) -> str | None:
    """The text of the plan or result file whose ``ticket`` is ``entry_id``, or ``None``."""
    for record in _records(tickets):
        match = TICKET.search(_head(record))
        if match and match.group(1) == str(entry_id):
            return record.read_text(encoding="utf-8")
    return None


def _minted_key(epic: Path, entry: dict) -> str:
    """``<N>-<M>-`` for an entry with no ``ledger_key``, as one minted under BMAD v7 has none: ``N`` is the ``id`` that the
    station's ``tickets/tickets.toml`` gives the ``epic`` folder, ``M`` the entry's own ``id``. ``""`` when there is no
    such listing or it does not list the folder."""
    listing = epic.parent / "tickets.toml"
    if listing.is_file():
        for row in tomllib.loads(listing.read_text(encoding="utf-8")).get("epic", []):
            if row.get("slug") == epic.name:
                return f"{row.get('id')}-{entry['id']}-"
    return ""


def _station_entry_key(record: Path) -> str | None:
    """The key, starting ``<N>-<M>-``, of the Story that ``record`` belongs to, read from the ``tickets.toml`` beside
    it: the entry's ``ledger_key``, or for an entry that has none its ``_minted_key``. ``""`` when neither gives one,
    ``None`` when no entry of that folder is the record's ticket."""
    ticket = TICKET.search(_head(record))
    breakdown = record.parent / "tickets.toml"
    if ticket is None or not breakdown.is_file():
        return None
    for entry in tomllib.loads(breakdown.read_text(encoding="utf-8")).get("entry", []):
        if str(entry.get("id")) == ticket.group(1):
            return str(entry.get("ledger_key", "")) or _minted_key(record.parents[1], entry)
    return None


def _entry_text(entry: dict) -> str:
    parts = [str(entry.get(key, "")) for key in ("title", "description", "verify")]
    parts += [str(item) for key in ("notes", "references") for item in entry.get(key, [])]
    return "\n".join(parts)


def cover_problems(root: Path) -> list[str]:
    """Each cover of a guild id whose ticket names no work that enforces it: an entry that names no station Story, an
    entry with no plan, a plan that names another Story or cites no plan of the Story's station, and a cited plan that
    is missing, not ``done`` or the plan of another Story than the one named (``_station_entry_key`` must start
    ``<N>-<M>-`` for ``<station> Story N.M``). A result file counts as a plan does, on both sides; a
    cited file with an unquoted ``type: story``, ``spike`` or ``bug`` line is a ticket, not one. A plan that does not
    close its frontmatter is a problem on both sides."""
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
        plan = _record_of(tickets, entry.get("id"))
        if plan is None:
            unclosed = ", ".join(record.name for record in _records(tickets) if _is_unclosed(record))
            why = f" whose frontmatter is closed: that of {unclosed} is not" if unclosed else ""
            problems.append(f"{who} has no plan{why}")
            continue
        if f"{station} Story {story}" not in plan:
            problems.append(f"{who}: its plan names no {station} Story {story}")
            continue
        cited = [
            m
            for m in RECORD_PATH.finditer(plan)
            if m.group(1) == station
            and not ((root / m.group(0)).is_file() and TICKET_FILE.search(_head(root / m.group(0))))
        ]
        if not cited:
            problems.append(f"{who}: its plan cites no plan of the station ({station}) that built the work")
            continue
        for match in cited:
            path = root / match.group(0)
            if not path.is_file():
                problems.append(f"{who}: its plan cites a plan that does not exist: {match.group(0)}")
            elif _is_unclosed(path):
                problems.append(f"{who}: its plan cites a plan whose frontmatter is not closed: {match.group(0)}")
            elif (state := STATUS.search(_head(path))) is None or state.group(1) != "done":
                problems.append(f"{who}: its plan cites a plan that is not done: {match.group(0)}")
            else:
                number, _, position = story.partition(".")
                key = _station_entry_key(path)
                if key is None:
                    problems.append(
                        f"{who}: no entry beside the cited plan is its ticket, so nothing ties {match.group(0)} "
                        f"to {station} Story {story}"
                    )
                elif not key:
                    problems.append(
                        f"{who}: the cited plan's entry carries no ledger_key and no listed epic number "
                        f"to tie it to {station} Story {story}"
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

    ``station_key`` is the ``ledger_key`` of the doctor entry that plan belongs to (``None``: the entry has none)."""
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
        key = f'ledger_key = "{station_key}"\n' if station_key is not None else ""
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
        (None, "carries no ledger_key"),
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


DOCTOR = f"{PROGRAM}/initiative-pyforge-doctor/tickets"
READER = f"{DOCTOR}/epic-x/tickets/story-a-reader-result.md"
STANDARD = f"{DOCTOR}/epic-x/tickets/story-the-standard-result.md"
GATE_PLAN = f"{DOCTOR}/epic-x/tickets/story-the-gate-plan.md"
#: A Story file, not a record of its build, whose title ends in "result": its name ends as a result file's does.
STORY_FILE = f"{DOCTOR}/epic-x/tickets/story-a-status-read-from-a-result.md"


def _plant_v7(
    root: Path,
    *,
    named: str = "doctor Story 89.1",
    record: str = "result",
    cites: tuple[str, ...] = (READER,),
    status: str = "done",
    listed: str = "epic-x",
    ledger_key: str | None = None,
    ticket: str = "1",
    story_type: str = "story",
) -> None:
    """A guild entry, and a doctor epic as BMAD v7 mints one. Doctor's listing gives the folder ``listed`` the id 89.
    The epic's entries 1, 2 and 3 carry no ``ledger_key`` (``ledger_key`` gives entry 1 one); their records, which read
    ``status``, are a result file, a plan and a result file; the first one's ``ticket`` line reads ``ticket``. The guild
    entry names ``named``, and its own record, a ``record`` file, cites ``cites``. ``STORY_FILE`` is a ticket file of
    type ``story_type``."""
    epic = "epic-the-coverage-gate-rule-is-enforced"
    _write(root / GUILD / "tickets/tickets.toml", f'[[epic]]\nid = 1\nslug = "{epic}"\n')
    folder = root / GUILD / "tickets" / epic / "tickets"
    _write(folder / "tickets.toml", f'[[entry]]\nid = 1\ntitle = "{named}: built"\ncovers = ["GATCOV-CAP-1"]\n')
    _write(
        folder / f"story-the-entry-{record}.md",
        f"---\nticket: 1\nstatus: done\n---\n\nBuilt by {named}. Its record: {' '.join(cites)}\n",
    )
    _write(root / DOCTOR / "tickets.toml", f'[[epic]]\nid = 89\nslug = "{listed}"\n')
    key = f'ledger_key = "{ledger_key}"\n' if ledger_key is not None else ""
    breakdown = f"[[entry]]\nid = 1\n{key}\n[[entry]]\nid = 2\n\n[[entry]]\nid = 3\n"
    _write(root / DOCTOR / "epic-x/tickets/tickets.toml", breakdown)
    for path, of in ((READER, ticket), (GATE_PLAN, 2), (STANDARD, 3)):
        _write(root / path, f"---\nticket: {of}\nstatus: {status}\n---\n\nThe doctor record.\n")
    _write(root / STORY_FILE, f"---\nid: 1\ntype: {story_type}\n---\n\nThe Story itself.\n")


@pytest.mark.parametrize(
    "plant",
    [
        {},
        {"record": "plan"},
        {"named": "doctor Story 89.2", "cites": (GATE_PLAN,)},
        {"cites": (STORY_FILE, READER)},
        {"cites": (STORY_FILE, READER), "story_type": "spike"},
        {"cites": (STORY_FILE, READER), "story_type": "bug"},
        {"named": "doctor Story 24.1", "ledger_key": "24-1-the-evaluator"},
    ],
    ids=[
        "result-file-cites-result-file",
        "plan-cites-result-file",
        "result-file-cites-plan",
        "a-story-file-beside-the-result-file",
        "a-spike-file-beside-the-result-file",
        "a-bug-file-beside-the-result-file",
        "a-ledger-key-gives-the-number",
    ],
)
def test_a_cover_may_rest_on_a_result_file(tmp_path: Path, plant: dict) -> None:
    _plant_v7(tmp_path, **plant)
    assert cover_problems(tmp_path) == []
    assert covered_guild_ids(tmp_path) == {"GATCOV-CAP-1"}


@pytest.mark.parametrize(
    ("plant", "needle"),
    [
        ({"status": "in-review"}, "cites a plan that is not done"),
        ({"cites": (f"{DOCTOR}/epic-x/tickets/story-nobody-result.md",)}, "cites a plan that does not exist"),
        ({"cites": (STANDARD,)}, "is the plan of another Story (89-3-)"),
        ({"named": "doctor Story 90.1"}, "is the plan of another Story (89-1-)"),
        ({"named": "the reader"}, "names no station Story"),
        ({"listed": "epic-y"}, "carries no ledger_key"),
        ({"ticket": '"1"'}, "no entry beside the cited plan is its ticket"),
        ({"ticket": "89.1"}, "no entry beside the cited plan is its ticket"),
        ({"ticket": "a-reader"}, "no entry beside the cited plan is its ticket"),
        ({"cites": (STORY_FILE,)}, "cites no plan of the station"),
        ({"ledger_key": "24-1-the-evaluator"}, "is the plan of another Story (24-1-the-evaluator)"),
    ],
    ids=[
        "result-file-not-done",
        "result-file-missing",
        "another-story-of-the-epic",
        "the-same-entry-of-another-epic",
        "entry-names-no-story",
        "epic-not-listed",
        "a-quoted-ticket",
        "a-dotted-ticket",
        "a-slug-for-a-ticket",
        "a-story-file-is-not-a-record",
        "a-ledger-key-outranks-the-epic-number",
    ],
)
def test_a_cover_that_rests_on_the_wrong_result_file_is_a_problem(tmp_path: Path, plant: dict, needle: str) -> None:
    _plant_v7(tmp_path, **plant)
    problems = cover_problems(tmp_path)
    assert len(problems) == 1 and needle in problems[0], problems


@pytest.mark.parametrize(
    ("record", "body", "needle"),
    [
        (READER, "The doctor record.\nstatus: done", "cites a plan whose frontmatter is not closed"),
        (
            f"{GUILD}/tickets/epic-the-coverage-gate-rule-is-enforced/tickets/story-the-entry-result.md",
            f"Built by doctor Story 89.1. Its record: {READER}",
            "has no plan whose frontmatter is closed: that of story-the-entry-result.md is not",
        ),
    ],
    ids=["the-cited-record", "the-guild-entrys-own-record"],
)
def test_a_record_whose_frontmatter_is_not_closed_is_a_problem(
    tmp_path: Path, record: str, body: str, needle: str
) -> None:
    """Steward Story 173.3: the reader took the whole file for its frontmatter, so a line of the body counted."""
    _plant_v7(tmp_path)
    _write(tmp_path / record, f"---\nticket: 1\n\n{body}\n")
    problems = cover_problems(tmp_path)
    assert len(problems) == 1 and needle in problems[0], problems


def test_the_result_file_of_a_real_v7_story_is_read(tmp_path: Path) -> None:
    """Doctor's listing and its Epic 89 folder are copied into a planted guild tree and read there: Story 89.1's result
    file satisfies a cover that names doctor Story 89.1, and not one that names 89.3."""
    slug = "epic-three-guild-rules-hold-for-work-built-under-bmad-v7"
    shutil.copytree(_repo_root() / DOCTOR / slug, tmp_path / DOCTOR / slug)
    shutil.copy(_repo_root() / DOCTOR / "tickets.toml", tmp_path / DOCTOR / "tickets.toml")
    name = "story-no-reader-keeps-a-hand-typed-copy-of-a-value-the-charter-fix-result.md"
    cited = f"{DOCTOR}/{slug}/tickets/{name}"
    assert (tmp_path / cited).is_file()
    epic = "epic-the-coverage-gate-rule-is-enforced"
    _write(tmp_path / GUILD / "tickets/tickets.toml", f'[[epic]]\nid = 1\nslug = "{epic}"\n')
    folder = tmp_path / GUILD / "tickets" / epic / "tickets"
    for story, expected in (("89.1", 0), ("89.3", 1)):
        _write(
            folder / "tickets.toml",
            f'[[entry]]\nid = 1\ntitle = "doctor Story {story}"\ncovers = ["GATCOV-CAP-1"]\n',
        )
        _write(
            folder / "story-the-entry-result.md",
            f"---\nticket: 1\nstatus: done\n---\n\ndoctor Story {story}: {cited}\n",
        )
        assert len(cover_problems(tmp_path)) == expected, (story, cover_problems(tmp_path))
