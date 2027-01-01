"""Story 37.2 / SCRIBE-CAP-36 (FR-55) -- the team-memory index is two-tier and holds no landing receipt.

`.agents/memory/MEMORY.md` is the index every session imports (root `CLAUDE.md`), so every line of
it is a cost every session pays. It lists hubs only: one line per hub under its `## Feedback`,
`## Project` and `## Reference` headings, each saying when to read the hub. Each hub,
`.agents/memory/hubs/<name>.md`, is read on demand and lists its records under `## Entries`, one line
per record under `feedback/`, `project/` or `reference/`. The budget is the tokens the import costs
and Claude Code's warning past 200 lines per instruction file; Claude Code truncates only its own
auto-memory `MEMORY.md`, never an `@` import, so the earlier "truncates past 200 lines" ground of
Story 32.2 is not the reason.

A landing receipt (what merged) and a trap episode (what one PR met) are not records: git, the
ledger, the story spec and the Dream's realization log hold them, and an episode's reusable rules are
records of their own. This guard names the file for each fault, and planted fixture trees prove it
fires on each.

Pruning stays a human decision (`.agents/memory/README.md` § When to prune): this module never moves
or deletes a record, it only says when the index, the hubs and the records disagree.

The module reads the repository's `.agents/memory/`, so it is marked `live_tree`; the repository
root is resolved only inside the live test, so collecting it outside the repository imports nothing
from it.
"""

from __future__ import annotations

import posixpath
import re
from collections.abc import Callable
from pathlib import Path

import pytest

from pyforge.scribe.capture import read_hub, record_hubs
from pyforge.scribe.models import CAPTURE_TYPES, CaptureRecord, CaptureType, parse_capture_file

pytestmark = pytest.mark.live_tree

INDEX = "MEMORY.md"
HUBS = "hubs"
ENTRIES = "## Entries"
#: Every session imports MEMORY.md, so it stays a short list of hubs.
INDEX_LINE_LIMIT = 60
#: A hub is read on demand; past 200 lines Claude Code warns, and a reader stops scanning.
HUB_LINE_LIMIT = 200
_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_RECEIPT = re.compile(r"\bLANDED\b")
#: A hub entry: `- [name](../kind/record.md) — <the record's description>`.
_HUB_ENTRY = re.compile(r"^- \[[^\]]*\]\((?P<target>[^)\s]+)\) — (?P<description>.+)$")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _links(lines: list[str]) -> list[tuple[int, str]]:
    return [(number, target) for number, line in enumerate(lines, start=1) for target in _LINK.findall(line)]


def _index_findings(memory: Path) -> tuple[list[str], dict[str, int]]:
    """Faults of MEMORY.md itself, and how many times it links each hub path."""
    lines = (memory / INDEX).read_text(encoding="utf-8").splitlines()
    findings: list[str] = []
    if len(lines) > INDEX_LINE_LIMIT:
        findings.append(f"{INDEX} has {len(lines)} lines; it must stay within {INDEX_LINE_LIMIT}")
    hub_links: dict[str, int] = {}
    for number, target in _links(lines):
        path = posixpath.normpath(target)
        if posixpath.dirname(path) != HUBS or not path.endswith(".md"):
            findings.append(f"{INDEX} line {number} links {target}, which is not a hub under {HUBS}/")
        elif not (memory / path).is_file():
            findings.append(f"{INDEX} line {number} links {target}, which does not exist")
        else:
            hub_links[path] = hub_links.get(path, 0) + 1
    return findings, hub_links


def _hub_findings(memory: Path, hub: str, records: set[str], linked_from: dict[str, list[str]]) -> list[str]:
    """Faults of one hub; records its derived listing names are added to `linked_from`."""
    path = memory / hub
    lines = path.read_text(encoding="utf-8").splitlines()
    findings: list[str] = []
    if ENTRIES not in lines:
        findings.append(f"{hub} has no {ENTRIES!r} heading")
        return findings
    derived = read_hub(memory, Path(hub).stem)
    derived_lines = derived.splitlines()
    line_count = max(len(lines), len(derived_lines))
    if line_count > HUB_LINE_LIMIT:
        findings.append(f"{hub} has {line_count} lines; it must stay within {HUB_LINE_LIMIT}")
    for number, target in _links(lines):
        linked = posixpath.normpath(posixpath.join(HUBS, target))
        if not (memory / linked).is_file():
            findings.append(f"{hub} line {number} links {target}, which does not exist")
        elif linked not in records:
            findings.append(
                f"{hub} line {number} links {target}, which is not a record under {', '.join(CAPTURE_TYPES)}"
            )
    for number, target in _links(derived_lines):
        linked = posixpath.normpath(posixpath.join(HUBS, target))
        if linked in records:
            linked_from.setdefault(linked, []).append(hub)
    return findings


def _hub_line_findings(memory: Path, hub: str, records: set[str]) -> list[str]:
    """Each hub entry whose text after the dash is not its record's description, as the record itself reads it."""
    findings: list[str] = []
    for number, line in enumerate((memory / hub).read_text(encoding="utf-8").splitlines(), start=1):
        entry = _HUB_ENTRY.match(line)
        path = posixpath.normpath(posixpath.join(HUBS, entry["target"])) if entry else ""
        if entry is None or path not in records:
            continue
        try:
            description = parse_capture_file(memory / path).description
        except ValueError:
            continue  # a record that does not parse is named by its own finding
        if entry["description"] != description:
            findings.append(
                f"{hub} line {number} reads {entry['description']!r}; {path}'s description reads {description!r}"
            )
    return findings


def index_findings(memory: Path) -> list[str]:
    """Every way the index, the hubs and the records under `memory` disagree, one line each, naming the file."""
    findings, hub_links = _index_findings(memory)
    hubs = sorted(path.relative_to(memory).as_posix() for path in (memory / HUBS).glob("*.md"))
    for kind in CAPTURE_TYPES:
        if f"{HUBS}/{kind}.md" not in hubs:
            findings.append(f"{HUBS}/{kind}.md, the {kind} type's hub, is missing")
    for hub in hubs:
        count = hub_links.get(hub, 0)
        if count != 1:
            findings.append(f"{hub} is linked {count} times from {INDEX}; it must be linked exactly once")

    records = {path.relative_to(memory).as_posix() for kind in CAPTURE_TYPES for path in (memory / kind).glob("*.md")}
    linked_from: dict[str, list[str]] = {}
    for hub in hubs:
        findings += _hub_findings(memory, hub, records, linked_from)
        findings += _hub_line_findings(memory, hub, records)
    for record in sorted(records):
        homes = linked_from.get(record, [])
        assigned = [f"{HUBS}/{name}.md" for name in record_hubs(memory, record)]
        if assigned:
            homes = assigned
        if not homes:
            findings.append(f"{record} is linked from no hub")
        elif len(homes) > 1:
            findings.append(f"{record} is linked from {len(homes)} hub lines ({', '.join(homes)}); it must be one")
        try:
            parsed = parse_capture_file(memory / record)
        except ValueError as exc:
            findings.append(f"{record} does not parse with the nested metadata.type: {exc}")
            continue
        if _RECEIPT.search(parsed.description) or parsed.description.startswith("Traps met"):
            findings.append(f"{record} is a landing receipt or a trap episode, not a record: {parsed.description}")
    return findings


def test_live_team_memory_index_agrees_with_its_hubs_and_records() -> None:
    findings = index_findings(_repo_root() / ".agents" / "memory")
    assert not findings, "team-memory index, hubs and records disagree:\n" + "\n".join(findings)


# ---------------------------------------------------------------- fixture trees


_CLEAN: dict[CaptureType, str] = {"feedback": "a-rule", "project": "a-decision", "reference": "a-fact"}


def _record(kind: CaptureType, slug: str, description: str | None = None) -> str:
    body = f"The {slug} body."
    record = CaptureRecord(type=kind, name=slug, description=description or f"The {slug} rule.", text=body)
    return record.to_frontmatter() + "\n" + body + "\n"


def _hub_text(title: str, entries: list[str]) -> str:
    return "\n".join([f"# {title}", "", "Read when: a fixture asks.", "", ENTRIES, "", *entries]) + "\n"


def _plant_clean_tree(root: Path) -> Path:
    memory = root / "memory"
    (memory / HUBS).mkdir(parents=True)
    index = ["# Team Memory Index", ""]
    for kind, slug in _CLEAN.items():
        (memory / kind).mkdir(parents=True)
        (memory / kind / f"{slug}.md").write_text(_record(kind, slug), encoding="utf-8")
        entry = f"- [{slug}](../{kind}/{slug}.md) — The {slug} rule."
        (memory / HUBS / f"{kind}.md").write_text(_hub_text(kind.title(), [entry]), encoding="utf-8")
        index += [f"## {kind.title()}", "", f"- [{kind.title()}]({HUBS}/{kind}.md) — read when a fixture asks.", ""]
    (memory / INDEX).write_text("\n".join(index) + "\n", encoding="utf-8")
    return memory


def _append_line(path: Path, line: str) -> int:
    lines = path.read_text(encoding="utf-8").splitlines()
    lines.append(line)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(lines)


def _plant_index_links_a_record(memory: Path) -> str:
    number = _append_line(memory / INDEX, "- [a-rule](feedback/a-rule.md) — A record, not a hub.")
    return f"{INDEX} line {number} links feedback/a-rule.md, which is not a hub under {HUBS}/"


def _plant_dangling_hub_link(memory: Path) -> str:
    number = _append_line(memory / INDEX, f"- [Gone]({HUBS}/gone.md) — read never.")
    return f"{INDEX} line {number} links {HUBS}/gone.md, which does not exist"


def _plant_long_index(memory: Path) -> str:
    lines = (memory / INDEX).read_text(encoding="utf-8").splitlines()
    lines += [""] * (INDEX_LINE_LIMIT + 1 - len(lines))
    (memory / INDEX).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return f"{INDEX} has {INDEX_LINE_LIMIT + 1} lines; it must stay within {INDEX_LINE_LIMIT}"


def _plant_unlinked_hub(memory: Path) -> str:
    (memory / HUBS / "loose.md").write_text(_hub_text("Loose", []), encoding="utf-8")
    return f"{HUBS}/loose.md is linked 0 times from {INDEX}; it must be linked exactly once"


def _plant_hub_linked_twice(memory: Path) -> str:
    _append_line(memory / INDEX, f"- [Feedback again]({HUBS}/feedback.md) — read twice.")
    return f"{HUBS}/feedback.md is linked 2 times from {INDEX}; it must be linked exactly once"


def _plant_hub_links_a_missing_record(memory: Path) -> str:
    number = _append_line(memory / HUBS / "project.md", "- [gone](../project/gone.md) — A record that left.")
    return f"{HUBS}/project.md line {number} links ../project/gone.md, which does not exist"


def _plant_missing_type_hub(memory: Path) -> str:
    (memory / HUBS / "reference.md").rename(memory / HUBS / "facts.md")
    text = (memory / INDEX).read_text(encoding="utf-8").replace(f"{HUBS}/reference.md", f"{HUBS}/facts.md")
    (memory / INDEX).write_text(text, encoding="utf-8")
    return f"{HUBS}/reference.md, the reference type's hub, is missing"


def _plant_hub_without_entries(memory: Path) -> str:
    hub = memory / HUBS / "project.md"
    hub.write_text(hub.read_text(encoding="utf-8").replace(ENTRIES, "## Records"), encoding="utf-8")
    return f"{HUBS}/project.md has no {ENTRIES!r} heading"


def _plant_long_hub(memory: Path) -> str:
    hub = memory / HUBS / "feedback.md"
    lines = hub.read_text(encoding="utf-8").splitlines()
    lines += [""] * (HUB_LINE_LIMIT + 1 - len(lines))
    hub.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return f"{HUBS}/feedback.md has {HUB_LINE_LIMIT + 1} lines; it must stay within {HUB_LINE_LIMIT}"


def _plant_orphan_record(memory: Path) -> str:
    (memory / "feedback" / "orphan.md").write_text(_record("feedback", "orphan"), encoding="utf-8")
    return "feedback/orphan.md is linked from no hub"


def _plant_doubly_linked_record(memory: Path) -> str:
    _append_line(memory / HUBS / "project.md", "- [a-rule](../feedback/a-rule.md) — The a-rule rule.")
    return "feedback/a-rule.md is linked from 2 hub lines"


def _plant_hub_links_a_non_record(memory: Path) -> str:
    (memory / "README.md").write_text("# Team memory\n", encoding="utf-8")
    number = _append_line(memory / HUBS / "reference.md", "- [readme](../README.md) — The schema.")
    return f"{HUBS}/reference.md line {number} links ../README.md, which is not a record under"


def _plant_flat_type_record(memory: Path) -> str:
    flat = '---\nname: "flat"\ndescription: "A flat type record."\ntype: project\n---\n\nThe flat body.\n'
    (memory / "project" / "flat.md").write_text(flat, encoding="utf-8")
    _append_line(memory / HUBS / "project.md", "- [flat](../project/flat.md) — A flat type record.")
    return "project/flat.md does not parse with the nested metadata.type: invalid or missing metadata.type"


def _plant_hub_line_that_differs_from_its_record(memory: Path) -> str:
    hub = memory / HUBS / "feedback.md"
    text = hub.read_text(encoding="utf-8")
    assert f"— The {_CLEAN['feedback']} rule." in text
    hub.write_text(text.replace(f"— The {_CLEAN['feedback']} rule.", "— A different line."), encoding="utf-8")
    number = next(
        n for n, line in enumerate(hub.read_text(encoding="utf-8").splitlines(), start=1) if "different" in line
    )
    return f"{HUBS}/feedback.md line {number} reads 'A different line.'; feedback/{_CLEAN['feedback']}.md's description"


def _plant_landing_receipt(memory: Path) -> str:
    slug = "2026-11-27-landed-a-pr"
    description = "2026-11-27 LANDED: a PR merged as abc123."
    (memory / "project" / f"{slug}.md").write_text(_record("project", slug, description), encoding="utf-8")
    _append_line(memory / HUBS / "project.md", f"- [{slug}](../project/{slug}.md) — {description}")
    return f"project/{slug}.md is a landing receipt or a trap episode, not a record"


def _plant_trap_episode(memory: Path) -> str:
    slug = "traps-met-doing-a-thing"
    description = "Traps met doing a thing (2026-11-27, PR #1): (1) a lesson…"
    (memory / "feedback" / f"{slug}.md").write_text(_record("feedback", slug, description), encoding="utf-8")
    _append_line(memory / HUBS / "feedback.md", f"- [{slug}](../feedback/{slug}.md) — {description}")
    return f"feedback/{slug}.md is a landing receipt or a trap episode, not a record"


def test_clean_fixture_tree_has_no_findings(tmp_path: Path) -> None:
    assert index_findings(_plant_clean_tree(tmp_path)) == []


def test_a_topic_hub_beside_the_type_hubs_is_clean(tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    (memory / "feedback" / "a-ci-rule.md").write_text(_record("feedback", "a-ci-rule"), encoding="utf-8")
    entry = "- [a-ci-rule](../feedback/a-ci-rule.md) — The a-ci-rule rule."
    (memory / HUBS / "ci.md").write_text(_hub_text("CI", [entry]), encoding="utf-8")
    _append_line(memory / INDEX, f"- [CI]({HUBS}/ci.md) — read before editing a workflow.")
    assert index_findings(memory) == []


@pytest.mark.parametrize(
    "plant",
    [
        _plant_index_links_a_record,
        _plant_dangling_hub_link,
        _plant_long_index,
        _plant_unlinked_hub,
        _plant_hub_linked_twice,
        _plant_hub_links_a_missing_record,
        _plant_missing_type_hub,
        _plant_hub_without_entries,
        _plant_long_hub,
        _plant_orphan_record,
        _plant_doubly_linked_record,
        _plant_hub_links_a_non_record,
        _plant_flat_type_record,
        _plant_landing_receipt,
        _plant_trap_episode,
        _plant_hub_line_that_differs_from_its_record,
    ],
    ids=[
        "index-links-a-record",
        "dangling-hub-link",
        "long-index",
        "unlinked-hub",
        "hub-linked-twice",
        "hub-links-a-missing-record",
        "missing-type-hub",
        "hub-without-entries",
        "long-hub",
        "orphan-record",
        "doubly-linked-record",
        "hub-links-a-non-record",
        "flat-type-record",
        "landing-receipt",
        "trap-episode",
        "hub-line-differs-from-its-record",
    ],
)
def test_index_guard_names(plant: Callable[[Path], str], tmp_path: Path) -> None:
    memory = _plant_clean_tree(tmp_path)
    expected = plant(memory)
    findings = index_findings(memory)
    assert len(findings) == 1, findings
    assert findings[0].startswith(expected), findings
