"""Story 44.8 / SCRIBE-CAP-38 (FR-57) -- no live team-memory rule teaches a retired planning artifact.

The move to BMAD v7 retires planning artifacts that team-memory rules name: the v6 Spec and story files, the sprint
ledger with its feed, the removed planning skills, the project switch script and the two 6.x reference files beside
the v7 snapshot. By operator ruling 2026-12-07 (bd), 'One real tree for everything', a skill's files are real under
``.agents/skills/``, and a path below a harness folder's link is one git neither stages nor diffs. A session that
opens a hub must not be sent to any of them.

This guard reads the live ``.agents/memory/``: every line of ``MEMORY.md``, every line of each hub under ``hubs/``
(its ``Read when:`` line and its entry lines), each derived hub-listing line a flag-on capture adds, and each record's description and *How to apply* text, against the
closed list in ``data/team_memory_retired_names.toml``. A ``project`` record is judged by its description alone. A
record's *Why* text is not judged, and ``archive/.claude/memory/`` is never read: a dated record stays as written.

The same data file holds the kept list: one row per file with the names it carries and its reason. Story 44.9 re-pointed
or archived every row but the class 3 ones (two records held until the Tier-3 feed retires, an operator ruling, and the
hub and ``MEMORY.md`` lines that carry their descriptions). The list only shrinks: a row that lists a name its file no longer
carries, or whose file is gone, is a finding too. Every finding names the file and the name; planted fixture trees
prove each, beside a clean twin.

The closed list lives in the data file, not in string constants here: this module names retired artifacts and reads
none of them, and a constant that equals a tracked path counts as a read in steward's trigger map.

The module reads the repository's ``.agents/memory/``, so it is marked ``live_tree``; the repository root is resolved
only inside the live test.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

import pytest

from pyforge.scribe.capture import read_hub
from pyforge.scribe.models import CAPTURE_TYPES, CaptureRecord, CaptureType, parse_capture_file

pytestmark = pytest.mark.live_tree

DATA_FILE = Path(__file__).resolve().parent / "data" / "team_memory_retired_names.toml"
INDEX = "MEMORY.md"
HUBS = "hubs"
#: The kept list's bound is the list: 90 (the union Story 44.8 counted on 2026-12-07) when that Story landed, 7 once
#: Story 44.9 re-pointed or archived the rest (two held records, an operator ruling, three hubs and ``MEMORY.md``).
#: Lower it with the list; the bound test fails when the list is shorter than its bound.
KEPT_ROW_LIMIT = 7
#: What the live reader must have found to judge anything: a wrong memory path would otherwise read no hub and no
#: record, and pass once the kept list is gone (the review of Story 44.8, closed by Story 44.9).
HUB_FLOOR = 10
RECORD_FLOOR = 200
#: A label that opens a part of a record's body, bold or plain: ``**Why:**``, ``How to apply:``, ``**Source:**``.
_LABEL = re.compile(r"(?:^|(?<=\s))(?:\*{1,2})?(Why|How to apply|Source):(?:\*{1,2})?", re.MULTILINE)
_MATCHES = ("word", "prefix", "below")


@dataclass(frozen=True)
class Retired:
    """One name on the closed list, and how it matches."""

    name: str
    match: str
    why: str

    def pattern(self) -> re.Pattern[str]:
        literal = re.escape(self.name)
        if self.match == "word":
            return re.compile(rf"(?<![\w-]){literal}(?![\w-])")
        if self.match == "prefix":
            return re.compile(rf"(?<![\w-]){literal}")
        # "below": a path below the folder (a name, a placeholder, a glob or a dot-file), never its bare name
        return re.compile(rf"(?<![\w-]){literal}(?:[\w<*{{$]|\.\w)")


@dataclass(frozen=True)
class Kept:
    """One row of the kept list: a file under ``.agents/memory/``, the names it carries, and why it is kept."""

    path: str
    names: tuple[str, ...]
    reason: str


@dataclass(frozen=True)
class Hit:
    """A retired name found in one judged text of one file."""

    file: str
    where: str
    name: str


def load(data_file: Path) -> tuple[list[Retired], list[Kept]]:
    """The closed list and the kept list from the data file."""
    data = tomllib.loads(data_file.read_text(encoding="utf-8"))
    retired = [Retired(row["name"], row["match"], row.get("why", "")) for row in data.get("retired", [])]
    kept = [Kept(row["path"], tuple(row.get("names", [])), row.get("reason", "")) for row in data.get("kept", [])]
    return retired, kept


def how_to_apply(body: str) -> str:
    """The *How to apply* text of a record's body: from each such label to the next label, or to the end."""
    labels = list(_LABEL.finditer(body))
    parts = []
    for i, label in enumerate(labels):
        if label.group(1) == "How to apply":
            end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
            parts.append(body[label.end() : end])
    return "\n".join(parts)


def hits(memory: Path, retired: Sequence[Retired]) -> tuple[list[Hit], list[str]]:
    """Every retired name in the judged text under ``memory``, and each record that could not be read."""
    patterns = [(entry.name, entry.pattern()) for entry in retired]

    def names(text: str) -> list[str]:
        return [name for name, pattern in patterns if pattern.search(text)]

    found: list[Hit] = []
    unreadable: list[str] = []
    for number, line in enumerate((memory / INDEX).read_text(encoding="utf-8").splitlines(), start=1):
        found += [Hit(INDEX, f"line {number}", name) for name in names(line)]
    for hub in sorted((memory / HUBS).glob("*.md")):
        rel = f"{HUBS}/{hub.name}"
        file_lines = hub.read_text(encoding="utf-8").splitlines()
        for number, line in enumerate(file_lines, start=1):
            found += [Hit(rel, f"line {number}", name) for name in names(line)]
        try:
            derived_lines = read_hub(memory, hub.stem).splitlines()
        except ValueError:
            derived_lines = []
        file_line_set = set(file_lines)
        for number, line in enumerate(derived_lines, start=1):
            if line in file_line_set:
                continue
            found += [Hit(rel, f"derived line {number}", name) for name in names(line)]
    for kind in CAPTURE_TYPES:
        for path in sorted((memory / kind).glob("*.md")):
            rel = f"{kind}/{path.name}"
            try:
                record = parse_capture_file(path)
            except ValueError as exc:
                unreadable.append(f"{rel} could not be read, so its text was not judged: {exc}")
                continue
            found += [Hit(rel, "description", name) for name in names(record.description)]
            if kind != "project":  # a project record states a decision or a state on its date
                found += [Hit(rel, "How to apply", name) for name in names(how_to_apply(record.text))]
    return found, unreadable


def _kept_row_findings(retired: Sequence[Retired], kept: Sequence[Kept]) -> tuple[dict[str, Kept], list[str]]:
    listed = {entry.name for entry in retired}
    rows: dict[str, Kept] = {}
    findings: list[str] = []
    for row in kept:
        if row.path in rows:
            findings.append(f"kept row {row.path} is listed twice")
        rows[row.path] = row
        if not row.reason.strip():
            findings.append(f"kept row {row.path} gives no reason")
        if not row.names:
            findings.append(f"kept row {row.path} lists no name")
        findings += [
            f"kept row {row.path} lists `{name}`, which is not on the closed list"
            for name in row.names
            if name not in listed
        ]
    return rows, findings


def retired_name_findings(memory: Path, retired: Sequence[Retired], kept: Sequence[Kept]) -> list[str]:
    """Every retired name the kept list does not hold, and every kept row that no longer holds; one line each."""
    findings: list[str] = []
    for entry in retired:
        if entry.match not in _MATCHES:
            findings.append(f"retired name `{entry.name}` has match {entry.match!r}, not one of {', '.join(_MATCHES)}")
    rows, row_findings = _kept_row_findings(retired, kept)
    findings += row_findings
    found, unreadable = hits(memory, retired)
    findings += unreadable
    carried: dict[str, set[str]] = {}
    for hit in found:
        carried.setdefault(hit.file, set()).add(hit.name)
        row = rows.get(hit.file)
        if row is None or hit.name not in row.names:
            findings.append(f"{hit.file} {hit.where} names `{hit.name}`, a retired planning artifact")
    listed = {entry.name for entry in retired}
    for row in rows.values():
        if not (memory / row.path).is_file():
            findings.append(f"kept row {row.path}: the file no longer exists; remove the row")
            continue
        for name in row.names:
            if name in listed and name not in carried.get(row.path, set()):
                findings.append(f"kept row {row.path} lists `{name}`, which the file no longer carries; remove it")
    return findings


def read_floor_findings(memory: Path, min_hubs: int, min_records: int) -> list[str]:
    """One line for each part of ``memory`` that holds fewer files than the reader must have judged.

    ``hits`` adds nothing for a folder with no hub and no record, so a wrong path would pass with no text read once the
    kept list is empty; this is the floor that closes it (the live test passes ``HUB_FLOOR`` and ``RECORD_FLOOR``).
    """
    hubs = len(list((memory / HUBS).glob("*.md")))
    records = sum(len(list((memory / kind).glob("*.md"))) for kind in CAPTURE_TYPES)
    findings: list[str] = []
    if hubs < min_hubs:
        findings.append(f"{memory} holds {hubs} hub(s) under {HUBS}/, fewer than the {min_hubs} the reader must judge")
    if records < min_records:
        findings.append(f"{memory} holds {records} record(s), fewer than the {min_records} the reader must judge")
    return findings


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "memory").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/memory)")


def test_live_team_memory_teaches_no_retired_name() -> None:
    retired, kept = load(DATA_FILE)
    memory = _repo_root() / ".agents" / "memory"
    findings = retired_name_findings(memory, retired, kept) + read_floor_findings(memory, HUB_FLOOR, RECORD_FLOOR)
    assert not findings, "live team memory names a retired planning artifact:\n" + "\n".join(findings)


# ---------------------------------------------------------------- the data file


@pytest.mark.parametrize(
    "name",
    [
        "SPEC.md",
        "memlog.py",
        "bmad-spec",
        "bmad-create-epics-and-stories",
        "bmad-sprint-planning",
        "bmad-correct-course",
        "epics.md",
        "sprint-status",
        "sprint-ledger-sync",
        "Tier-3 feed",
        "planning-artifacts/",
        "scripts/bmad-switch",
        "bmad-method-llms-full.txt",
        "bmad-skill-customization-mechanics.md",
        ".claude/skills/",
    ],
)
def test_the_closed_list_holds_each_name_the_story_lists(name: str) -> None:
    retired, _ = load(DATA_FILE)
    assert name in {entry.name for entry in retired}


def test_tier_3_is_not_a_retired_name() -> None:
    retired, _ = load(DATA_FILE)
    assert not [entry.name for entry in retired if "implementation-artifacts" in entry.name]


def test_every_retired_name_has_a_known_match_and_a_why() -> None:
    retired, _ = load(DATA_FILE)
    assert len({entry.name for entry in retired}) == len(retired), "a retired name is listed twice"
    assert not [entry.name for entry in retired if entry.match not in _MATCHES or not entry.why.strip()]


def test_the_kept_list_stays_within_its_bound() -> None:
    _, kept = load(DATA_FILE)
    assert len(kept) <= KEPT_ROW_LIMIT, (
        f"the kept list holds {len(kept)} rows; Story 44.8 bounds it at {KEPT_ROW_LIMIT}"
    )
    assert len(kept) >= KEPT_ROW_LIMIT, (
        f"the kept list holds {len(kept)} rows and its bound {KEPT_ROW_LIMIT}: lower the bound with the list, so the "
        "list cannot grow back to a bound it left"
    )


# ---------------------------------------------------------------- how a name matches


def test_each_retired_name_matches_itself_in_a_line() -> None:
    retired, _ = load(DATA_FILE)
    missed = []
    for entry in retired:
        sample = entry.name + ("x/SKILL.md" if entry.match == "below" else "")
        if not entry.pattern().search(f"see `{sample}` first"):
            missed.append(entry.name)
    assert not missed


@pytest.mark.parametrize(
    ("text", "matches"),
    [
        ("run bmad-spec now", True),
        ("edit _bmad/custom/bmad-spec.toml", True),
        ("run bmad-spec-tools now", False),
        ("run xbmad-spec now", False),
        ("read sprint-status-ledger.yaml", True),
        ("read the .claude/skills/ folder", False),
        ("read .claude/skills", False),
        ("under `.claude/skills/`, links only", False),
        ("read .claude/skills/conda-x/SKILL.md", True),
        ("read .claude/skills/<name>/SKILL.md", True),
        ("read .claude/skills/*/SKILL.md", True),
        ("read .claude/skills/.export-manifest.json", True),
        ("it sits in .claude/skills/.", False),
    ],
)
def test_a_name_matches_by_its_edges(text: str, matches: bool) -> None:
    retired, _ = load(DATA_FILE)
    found = [entry.name for entry in retired if entry.pattern().search(text)]
    assert bool(found) is matches, found


def test_how_to_apply_runs_to_the_next_label_and_reads_plain_labels() -> None:
    body = "The rule. **Why:** a dated tale. **How to apply:** do this. **Source:** an archived note."
    assert how_to_apply(body).strip() == "do this."
    plain = "The rule. How to apply: run it. Why: it broke once."
    assert how_to_apply(plain).strip() == "run it."
    assert how_to_apply("**How to apply:**\n- first\n- second").strip() == "- first\n- second"
    assert how_to_apply("A record with no labels.") == ""


# ---------------------------------------------------------------- fixture trees


_CLEAN: dict[CaptureType, str] = {"feedback": "a-rule", "project": "a-decision", "reference": "a-fact"}


def _record(kind: CaptureType, slug: str, description: str | None = None, body: str | None = None) -> str:
    text = body or f"The {slug} rule.\n\n**Why:** it held on its date.\n\n**How to apply:** follow the {slug} rule."
    record = CaptureRecord(type=kind, name=slug, description=description or f"The {slug} rule.", text=text)
    return record.to_frontmatter() + "\n" + text + "\n"


def _plant_clean_tree(root: Path) -> Path:
    memory = root / ".agents" / "memory"
    (memory / HUBS).mkdir(parents=True)
    index = ["# Team Memory Index", ""]
    for kind, slug in _CLEAN.items():
        (memory / kind).mkdir(parents=True)
        (memory / kind / f"{slug}.md").write_text(_record(kind, slug), encoding="utf-8")
        hub = [f"# {kind.title()}", "", "Read when: a fixture asks.", "", "## Entries", ""]
        hub.append(f"- [{slug}](../{kind}/{slug}.md) — The {slug} rule.")
        (memory / HUBS / f"{kind}.md").write_text("\n".join(hub) + "\n", encoding="utf-8")
        index += [f"## {kind.title()}", "", f"- [{kind.title()}]({HUBS}/{kind}.md) — read when a fixture asks.", ""]
    (memory / INDEX).write_text("\n".join(index) + "\n", encoding="utf-8")
    return memory


def _append_line(path: Path, line: str) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    lines.append(line)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def _rewrite(
    memory: Path, kind: CaptureType, slug: str, description: str | None = None, body: str | None = None
) -> None:
    (memory / kind / f"{slug}.md").write_text(_record(kind, slug, description, body), encoding="utf-8")


def _findings(memory: Path, kept: Sequence[Kept] = ()) -> list[str]:
    retired, _ = load(DATA_FILE)
    return retired_name_findings(memory, retired, kept)


def _plant_hub_entry_line(memory: Path) -> list[str]:
    number = _append_line(memory / HUBS / "feedback.md", "- [x](../feedback/x.md) — Merge epics.md main-first.")
    return [f"{HUBS}/feedback.md line {number} names `epics.md`"]


def _plant_hub_read_when_line(memory: Path) -> list[str]:
    hub = memory / HUBS / "reference.md"
    hub.write_text(hub.read_text(encoding="utf-8").replace("a fixture asks", "rendering a SPEC.md"), encoding="utf-8")
    return [f"{HUBS}/reference.md line 3 names `SPEC.md`"]


def _plant_how_to_apply_line(memory: Path) -> list[str]:
    body = "The a-rule rule.\n\n**Why:** it held.\n\n**How to apply:** run `pixi run sprint-ledger-sync` after it."
    _rewrite(memory, "feedback", "a-rule", body=body)
    return ["feedback/a-rule.md How to apply names `sprint-ledger-sync`"]


def _plant_plain_how_to_apply(memory: Path) -> list[str]:
    _rewrite(memory, "reference", "a-fact", body="The a-fact fact. How to apply: open bmad-prd first. Why: once.")
    return ["reference/a-fact.md How to apply names `bmad-prd`"]


def _plant_skill_path_how_to_apply(memory: Path) -> list[str]:
    body = "The rule.\n\n**How to apply:** edit `.claude/skills/bmad-gone/SKILL.md` in place."
    _rewrite(memory, "feedback", "a-rule", body=body)
    return ["feedback/a-rule.md How to apply names `.claude/skills/`"]


def _plant_index_trigger(memory: Path) -> list[str]:
    number = _append_line(memory / INDEX, f"- [Ledger]({HUBS}/feedback.md) — read before moving Tier-3 feeds")
    return [f"{INDEX} line {number} names `Tier-3 feed`"]


def _plant_record_description(memory: Path) -> list[str]:
    _rewrite(memory, "feedback", "a-rule", description="Render each SPEC.md with bmad-spec")
    return [
        "hubs/feedback.md derived line 7 names `SPEC.md`",
        "hubs/feedback.md derived line 7 names `bmad-spec`",
        "feedback/a-rule.md description names `SPEC.md`",
        "feedback/a-rule.md description names `bmad-spec`",
    ]


def _plant_project_description(memory: Path) -> list[str]:
    _rewrite(memory, "project", "a-decision", description="Planning moved out of planning-artifacts/ on a date")
    return [
        "hubs/project.md derived line 7 names `planning-artifacts/`",
        "project/a-decision.md description names `planning-artifacts/`",
    ]


@pytest.mark.parametrize(
    "plant",
    [
        _plant_hub_entry_line,
        _plant_hub_read_when_line,
        _plant_how_to_apply_line,
        _plant_plain_how_to_apply,
        _plant_skill_path_how_to_apply,
        _plant_index_trigger,
        _plant_record_description,
        _plant_project_description,
    ],
    ids=[
        "hub-entry-line",
        "hub-read-when-line",
        "how-to-apply-line",
        "plain-how-to-apply",
        "skill-path-how-to-apply",
        "index-trigger",
        "record-description",
        "project-description",
    ],
)
def test_a_planted_retired_name_is_named(plant: Callable[[Path], list[str]], tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    expected = plant(memory)
    findings = _findings(memory)
    assert len(findings) == len(expected), findings
    for line, prefix in zip(sorted(findings), sorted(expected), strict=True):
        assert line.startswith(prefix), findings


def test_the_clean_tree_has_no_findings(tmp_path: Path) -> None:
    assert _findings(_plant_clean_tree(tmp_path)) == []


def test_a_name_only_in_a_why_paragraph_is_not_judged(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    body = "The a-rule rule.\n\n**Why:** on a date `pixi run sprint-ledger-sync` rewrote epics.md.\n\n**How to apply:** do it."
    _rewrite(memory, "feedback", "a-rule", body=body)
    assert _findings(memory) == []


def test_a_project_record_is_judged_by_its_description_alone(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    _rewrite(memory, "project", "a-decision", body="Decided.\n\n**How to apply:** the SPEC.md render waits.")
    assert _findings(memory) == []


@pytest.mark.parametrize("former_home", [".claude", ".agents"])
def test_an_archived_record_is_never_read(tmp_path: Path, former_home: str) -> None:
    """``.claude`` is the folder before scribe Story 46.5, ``.agents`` the prune destination since."""
    memory = _plant_clean_tree(tmp_path)
    archive = tmp_path / "archive" / former_home / "memory" / "feedback"
    archive.mkdir(parents=True)
    (archive / "old.md").write_text(_record("feedback", "old", description="Render each SPEC.md"), encoding="utf-8")
    assert _findings(memory) == []


# ---------------------------------------------------------------- the kept list only shrinks


def test_a_kept_row_holds_the_names_its_file_carries(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    _plant_record_description(memory)
    kept = [
        Kept("feedback/a-rule.md", ("SPEC.md", "bmad-spec"), "Story 44.9 re-points it"),
        Kept("hubs/feedback.md", ("SPEC.md", "bmad-spec"), "the derived listing carries the kept description"),
    ]
    assert _findings(memory, kept) == []


def test_a_kept_record_that_gains_a_name_is_named(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    _plant_record_description(memory)
    kept = [
        Kept("feedback/a-rule.md", ("SPEC.md",), "Story 44.9 re-points it"),
        Kept("hubs/feedback.md", ("SPEC.md",), "the derived listing carries the kept description"),
    ]
    assert _findings(memory, kept) == [
        "hubs/feedback.md derived line 7 names `bmad-spec`, a retired planning artifact",
        "feedback/a-rule.md description names `bmad-spec`, a retired planning artifact",
    ]


def test_a_kept_row_whose_file_no_longer_carries_its_name_is_named(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    kept = [Kept("feedback/a-rule.md", ("epics.md",), "Story 44.9 re-points it")]
    assert _findings(memory, kept) == [
        "kept row feedback/a-rule.md lists `epics.md`, which the file no longer carries; remove it"
    ]


def test_a_kept_row_whose_file_is_gone_is_named(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    kept = [Kept("feedback/gone.md", ("epics.md",), "Story 44.9 archives it")]
    assert _findings(memory, kept) == ["kept row feedback/gone.md: the file no longer exists; remove the row"]


@pytest.mark.parametrize(
    ("row", "expected"),
    [
        (Kept("MEMORY.md", ("Tier-3 feed",), ""), "kept row MEMORY.md gives no reason"),
        (Kept("MEMORY.md", (), "a reason"), "kept row MEMORY.md lists no name"),
        (
            Kept("MEMORY.md", ("memlog",), "a reason"),
            "kept row MEMORY.md lists `memlog`, which is not on the closed list",
        ),
    ],
    ids=["no-reason", "no-name", "unlisted-name"],
)
def test_a_malformed_kept_row_is_named(row: Kept, expected: str, tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    _plant_index_trigger(memory)
    findings = _findings(memory, [row])
    assert expected in findings, findings


def test_a_kept_row_listed_twice_is_named(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    _plant_index_trigger(memory)
    row = Kept(INDEX, ("Tier-3 feed",), "Story 44.9 rewords it")
    assert _findings(memory, [row, row]) == [f"kept row {INDEX} is listed twice"]


def test_the_floor_names_a_folder_that_holds_no_hub_and_no_record(tmp_path: Path) -> None:
    findings = read_floor_findings(tmp_path / "nowhere", 1, 1)
    assert len(findings) == 2, findings
    assert any("hub" in line for line in findings) and any("record" in line for line in findings), findings


def test_the_floor_names_each_shortfall_on_a_tree_that_holds_less(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)  # three hubs, three records
    findings = read_floor_findings(memory, 4, 4)
    assert len(findings) == 2, findings
    assert "3 hub" in findings[0] and "3 record" in findings[1], findings


def test_the_floor_passes_a_tree_that_holds_enough(tmp_path: Path) -> None:
    assert read_floor_findings(_plant_clean_tree(tmp_path), 3, 3) == []


def test_a_record_that_cannot_be_read_is_named(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    (memory / "feedback" / "flat.md").write_text("no frontmatter here\n", encoding="utf-8")
    findings = _findings(memory)
    assert len(findings) == 1 and findings[0].startswith("feedback/flat.md could not be read"), findings


def test_a_flag_on_capture_is_judged_on_the_derived_hub_listing(tmp_path: Path) -> None:
    """A record the hub file does not list still appears when the hub is read from the records."""
    memory = _plant_clean_tree(tmp_path)
    slug = "flag-on-rule"
    record = CaptureRecord(
        type="feedback",
        name=slug,
        description="Render each SPEC.md before work",
        text="The flag-on rule.\n\n**How to apply:** follow it.",
        hub="feedback",
    )
    (memory / "feedback" / f"{slug}.md").write_text(
        record.to_frontmatter() + "\n" + record.text + "\n", encoding="utf-8"
    )
    hub_text = (memory / HUBS / "feedback.md").read_text(encoding="utf-8")
    assert slug not in hub_text

    findings = _findings(memory)

    assert any(line.startswith(f"{HUBS}/feedback.md") and "SPEC.md" in line for line in findings), findings
