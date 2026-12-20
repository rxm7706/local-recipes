"""Story 168.3 (STEWRD-CAP-204; operator rulings (ek) principle P5 and (er) of 2026-12-19) -- one brief template.

Every brief that starts a session or a subagent follows `docs/reference/agent-brief-template.md`. Each required
clause there is a headed section; the heading is the marker this test reads. A clause is present when its section
exists, says what the brief must say (the tokens below) and cites the team-memory record, or links the page, that holds
the rule. A record is cited as a backticked repo-root path, the way every other docs page cites a file outside `docs/`:
the docs site's link check (`docs-site-validate-links`) refuses a link that leaves `docs/`, so a real link points at a
page inside `docs/` only. Every cited path and every link must resolve. The page points at the team-memory hub
`orchestration`; it never restates a record (point, don't copy), so the test checks the citations, not the records' words.

AGENTS.md's Policy holds one line for ruling (er): nothing about the repository goes to an outside service, and no
other AI harness or model session starts, without the operator's explicit ask. Its byte budget is the instruction-surface
parity test's (scribe), not this module's.

This module reads the repository outside steward's package, so it runs in the live-tree half
(`pyforge-steward-live-test`).
"""

from __future__ import annotations

import json
import posixpath
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest

pytestmark = pytest.mark.live_tree

TEMPLATE = "docs/reference/agent-brief-template.md"
AGENTS_MD = "AGENTS.md"
ON_TRIGGER_PAGE = "docs/reference/agents-md-on-trigger.md"
ROSTER = "docs/governance/guild-roster.json"
WORKFLOW = ".github/workflows/pyforge-station-tests.yml"
HUB = "orchestration"


@dataclass(frozen=True)
class Clause:
    """One required section: its heading, the records it cites by file stem, the docs pages it links by path suffix
    and what its text must name."""

    heading: str
    records: tuple[str, ...] = ()
    pages: tuple[str, ...] = ()
    #: words the clause's quotation (its blockquote, the text a brief pastes) must say
    quoted: tuple[str, ...] = ()
    #: words the section must say somewhere
    tokens: tuple[str, ...] = ()


CLAUSES: tuple[Clause, ...] = (
    Clause(
        "Ids you may mint",
        records=("a-brief-pre-assigns-every-id-the-session-it-starts-may-mint", "parallel-mint-agents-brief"),
        quoted=("exactly these ids and no other", "stop and ask the lead"),
        tokens=("every open branch, local and remote", "doctor Story 86.1"),
    ),
    Clause(
        "No further sessions",
        records=("a-session-or-subagent-that-another-session-started-starts-no",),
        quoted=("Start no session", "Only the lead fans work out"),
    ),
    Clause(
        "No MCP tools",
        records=("a-subagent-brief-allows-shell-and-file-tools-only-and-bars-e",),
        quoted=("Subagent: use the shell and the file tools only", "`mcp__*`"),
        tokens=("A session's brief states",),
    ),
    Clause(
        "Your own questions",
        records=("a-session-asks-the-operator-its-own-blocking-questions-in-it",),
        quoted=("your own blocking questions", "the lead does not relay"),
    ),
    Clause(
        "What the lead does across sessions",
        records=(
            "the-lead-never-puts-to-the-operator-a-question-that-a-sessio",
            "an-answer-one-session-got-from-the-operator-is-never-relayed",
            "before-acting-on-a-blocker-a-session-reports-check-the-other",
        ),
        tokens=("never re-asks", "never relays", "linked sessions"),
    ),
    Clause(
        "Scratch folder",
        records=("parallel-audit-agents-need-own-scratch-folders",),
        quoted=("Your scratch folder is", "never under /tmp"),
    ),
    Clause(
        "Outside services and other harnesses",
        records=("nothing-about-this-repository-goes-to-an-outside-service-and",),
        quoted=(
            "Send nothing about the repository to an outside service",
            "no other AI harness or model session",
            "explicit ask",
        ),
    ),
    Clause(
        "Outward submission",
        records=("never-run-an-outward-submission-tool-for-real-a-run-meant-to",),
        pages=("governance/guild-roster.json",),
        quoted=("Never run an outward submission tool for real", "a red run included", "hand the operator the call"),
        tokens=("When it applies", "outward-package-submission", "outward-mcp-submission"),
    ),
    Clause(
        "Deferral resolution lines",
        pages=("how-to/run-a-deferral-burn-down.md",),
        quoted=("path:line", "never a commit SHA"),
        tokens=("When it applies", "(ep)"),
    ),
    Clause(
        "Tests",
        records=("steward-s-test-station-tests-trigger-map-py-statically-reads",),
        quoted=("adds a test", "two suites"),
        tokens=("When it applies", "-live-test", "test_station_tests_trigger_map.py"),
    ),
    Clause(
        "Hand-back",
        records=("a-background-agent-s-stop-notice-is-not-its-final-report-the",),
        quoted=("End with a hand-back", "exit code"),
    ),
)

#: the roster rows the "Outward submission" clause names; the roster must still hold each
ROSTER_ROWS = ("outward-package-submission", "outward-mcp-submission")

_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
#: a repo-root file cited in backticks: `.agents/memory/feedback/<slug>.md`, `AGENTS.md`, `docs/governance/guild-roster.json`
_CODE_PATH = re.compile(r"`([^`\s<>]+\.(?:md|json))`")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _template_text() -> str:
    return (_repo_root() / TEMPLATE).read_text(encoding="utf-8")


def _tree_exists(repo_path: str) -> bool:
    return (_repo_root() / repo_path).exists()


def _sections(text: str) -> dict[str, str]:
    """Each `## ` section of the page: its heading line -> its body, the heading excluded."""
    parts = re.split(r"(?m)^## ", text)
    return {part.split("\n", 1)[0].strip(): part.split("\n", 1)[1] if "\n" in part else "" for part in parts[1:]}


def _squash(text: str) -> str:
    """Whitespace folded to single spaces, so a phrase the page wraps across lines still matches."""
    return re.sub(r"\s+", " ", text).strip()


def _quotation(body: str) -> str:
    """The text of a section's blockquote lines, the part a brief copies."""
    return _squash(" ".join(line[1:] for line in body.splitlines() if line.startswith(">")))


def _links(text: str) -> list[str]:
    """The relative markdown links of a text, anchors dropped."""
    found = (m.group(1).split("#", 1)[0] for m in _LINK.finditer(text))
    return [t for t in found if t and not re.match(r"^([a-z][a-z0-9+.-]*:|/)", t, re.IGNORECASE)]


def _link_repo_path(target: str) -> str:
    """The repo-root path a relative link of the page reaches: the link joined to the page's folder."""
    return posixpath.normpath(posixpath.join(posixpath.dirname(TEMPLATE), target))


def _cited_paths(text: str) -> list[str]:
    return _CODE_PATH.findall(text)


def brief_template_problems(text: str, exists: Callable[[str], bool]) -> list[str]:
    """What is wrong with a template page: a missing clause, a token, record citation or page link a clause lacks, a link
    that leaves `docs/` or does not resolve, a cited path that does not resolve. `exists` takes a repo-root path."""
    problems: list[str] = []
    sections = _sections(text)
    for clause in CLAUSES:
        if clause.heading not in sections:
            problems.append(f"missing clause: {clause.heading!r}")
            continue
        body = sections[clause.heading]
        quotation = _quotation(body)
        problems += [
            f"clause {clause.heading!r} does not quote {token!r}" for token in clause.quoted if token not in quotation
        ]
        problems += [
            f"clause {clause.heading!r} does not say {token!r}" for token in clause.tokens if token not in _squash(body)
        ]
        cited = {Path(path).stem for path in _cited_paths(body)}
        problems += [
            f"clause {clause.heading!r} does not cite the record {slug!r}"
            for slug in clause.records
            if slug not in cited
        ]
        linked = _links(body)
        problems += [
            f"clause {clause.heading!r} does not link the page {page!r}"
            for page in clause.pages
            if not any(target.endswith(page) for target in linked)
        ]
    for target in _links(text):
        repo_path = _link_repo_path(target)
        if not repo_path.startswith("docs/"):
            problems.append(f"link leaves docs/: {target}")
        elif not exists(repo_path):
            problems.append(f"link does not resolve: {target}")
    problems += [f"cited path does not resolve: {path}" for path in _cited_paths(text) if not exists(path)]
    return problems


def _without_section(text: str, heading: str) -> str:
    return re.sub(rf"(?ms)^## {re.escape(heading)}\n.*?(?=^## |\Z)", "", text)


def _without_record(text: str, slug: str) -> str:
    return re.sub(rf"`[^`\s<>]*{re.escape(slug)}\.md`", "", text)


def _without_link_to(text: str, page: str) -> str:
    return re.sub(rf"\[[^\]]*\]\([^)\s]*{re.escape(page)}[^)\s]*\)", "", text)


def _ids(case: object) -> str:
    return case if isinstance(case, str) else case.heading  # type: ignore[attr-defined,return-value]


@pytest.mark.parametrize("clause", CLAUSES, ids=_ids)
def test_the_tree_template_holds_the_clause(clause: Clause) -> None:
    assert clause.heading in _sections(_template_text()), f"{TEMPLATE} has no section {clause.heading!r}"


def test_the_tree_template_has_no_problem() -> None:
    assert brief_template_problems(_template_text(), _tree_exists) == []


def test_the_template_points_at_the_orchestration_hub() -> None:
    hubs = [path for path in _cited_paths(_template_text()) if path.endswith(f"hubs/{HUB}.md")]
    assert hubs, f"{TEMPLATE} cites no hubs/{HUB}.md"
    assert all(_tree_exists(path) for path in hubs)


@pytest.mark.parametrize("clause", CLAUSES, ids=_ids)
def test_a_template_without_the_clause_reds(clause: Clause) -> None:
    cut = _without_section(_template_text(), clause.heading)
    assert f"missing clause: {clause.heading!r}" in brief_template_problems(cut, _tree_exists)


def _mutated(clause: Clause, change: Callable[[str], str]) -> str:
    sections = _sections(_template_text())
    assert clause.heading in sections, "the clause must exist before it can be mutated"
    mutated = _template_text().replace(sections[clause.heading], change(sections[clause.heading]))
    assert mutated != _template_text(), "the mutation must change the page"
    return mutated


_RECORD_CASES = [(clause, slug) for clause in CLAUSES for slug in clause.records]


@pytest.mark.parametrize(("clause", "slug"), _RECORD_CASES, ids=_ids)
def test_a_clause_that_drops_a_record_citation_reds(clause: Clause, slug: str) -> None:
    mutated = _mutated(clause, lambda body: _without_record(body, slug))
    assert f"clause {clause.heading!r} does not cite the record {slug!r}" in brief_template_problems(
        mutated, _tree_exists
    )


_PAGE_CASES = [(clause, page) for clause in CLAUSES for page in clause.pages]


@pytest.mark.parametrize(("clause", "page"), _PAGE_CASES, ids=_ids)
def test_a_clause_that_drops_a_page_link_reds(clause: Clause, page: str) -> None:
    mutated = _mutated(clause, lambda body: _without_link_to(body, page))
    assert f"clause {clause.heading!r} does not link the page {page!r}" in brief_template_problems(
        mutated, _tree_exists
    )


_TOKEN_CASES = [(clause, token) for clause in CLAUSES for token in clause.tokens]


@pytest.mark.parametrize(("clause", "token"), _TOKEN_CASES, ids=_ids)
def test_a_clause_that_loses_a_token_reds(clause: Clause, token: str) -> None:
    mutated = _mutated(clause, lambda body: body.replace(token, ""))
    assert f"clause {clause.heading!r} does not say {token!r}" in brief_template_problems(mutated, _tree_exists)


_QUOTED_CASES = [(clause, token) for clause in CLAUSES for token in clause.quoted]


@pytest.mark.parametrize(("clause", "token"), _QUOTED_CASES, ids=_ids)
def test_a_quotation_that_loses_a_word_reds(clause: Clause, token: str) -> None:
    mutated = _mutated(clause, lambda body: re.sub(r"(?m)^>.*$", lambda m: m.group(0).replace(token, ""), body))
    assert f"clause {clause.heading!r} does not quote {token!r}" in brief_template_problems(mutated, _tree_exists)


LEAD_CLAUSE = "What the lead does across sessions"
#: every clause but the lead's has a quotation a brief pastes
QUOTING_CLAUSES = [c for c in CLAUSES if c.heading != LEAD_CLAUSE]


@pytest.mark.parametrize("clause", QUOTING_CLAUSES, ids=_ids)
def test_a_quotation_replaced_by_filler_reds(clause: Clause) -> None:
    """The heading and the cited record stay; only the words a brief pastes change."""
    mutated = _mutated(clause, lambda body: re.sub(r"(?m)(^>.*\n)+", "> Be nice.\n", body))
    problems = brief_template_problems(mutated, _tree_exists)
    assert [p for p in problems if p.startswith(f"clause {clause.heading!r} does not quote")], problems


def test_the_leads_rules_inverted_reds() -> None:
    lead = next(c for c in CLAUSES if c.heading == LEAD_CLAUSE)
    assert lead.tokens, "the lead's clause must pin the words of its three rules"
    mutated = _mutated(
        lead,
        lambda body: (
            body.replace("never re-asks", "always re-asks")
            .replace("never relays", "relays freely")
            .replace("linked sessions", "sessions")
        ),
    )
    problems = brief_template_problems(mutated, _tree_exists)
    assert {f"clause {lead.heading!r} does not say {t!r}" for t in lead.tokens} <= set(problems)


def test_the_template_gives_no_weaker_recipe_than_its_record() -> None:
    """`git branch -r` lists remote-tracking refs only; a branch nobody has pushed is the one that collided. The command
    belongs to the cited record, so the page carries none that skips the local branches."""
    assert "git branch -r" not in _template_text()


def test_the_header_names_the_rulings_it_carries() -> None:
    header = _squash(_template_text().split("## ", 1)[0])
    assert all(ruling in header for ruling in ("(ek)", "(er)", "(ep)")), header


def test_a_cited_path_that_does_not_resolve_reds() -> None:
    mutated = _template_text() + "\nSee `.agents/memory/feedback/no-such-record-exists.md`.\n"
    assert "cited path does not resolve: .agents/memory/feedback/no-such-record-exists.md" in brief_template_problems(
        mutated, _tree_exists
    )


def test_a_link_that_does_not_resolve_reds() -> None:
    mutated = _template_text() + "\nSee [a page](../how-to/no-such-page-exists.md).\n"
    assert "link does not resolve: ../how-to/no-such-page-exists.md" in brief_template_problems(mutated, _tree_exists)


@pytest.mark.parametrize(
    "target", ["../../AGENTS.md", "../../.agents/memory/hubs/orchestration.md", "../../../elsewhere.md"]
)
def test_a_link_that_leaves_docs_reds(target: str) -> None:
    """The docs site's link check resolves a relative link only inside `docs/`: a link out of it is a dead link there."""
    mutated = _template_text() + f"\nSee [a file]({target}).\n"
    assert f"link leaves docs/: {target}" in brief_template_problems(mutated, _tree_exists)


def test_the_tree_template_links_nothing_outside_docs() -> None:
    assert [t for t in _links(_template_text()) if not _link_repo_path(t).startswith("docs/")] == []


def test_the_probe_reads_a_page_with_every_clause_as_clean() -> None:
    """A positive control: a page built from the table passes, so a red above is the cut, never the reader."""
    existing: set[str] = set()
    page = ""
    for clause in CLAUSES:
        cites = " ".join(f"`.agents/memory/feedback/{slug}.md`" for slug in clause.records)
        existing |= {f".agents/memory/feedback/{slug}.md" for slug in clause.records}
        links = " ".join(f"[p](../{target})" for target in clause.pages)
        existing |= {f"docs/{target}" for target in clause.pages}
        quote = f"> {' '.join(clause.quoted)}\n\n" if clause.quoted else ""
        page += f"## {clause.heading}\n\n{quote}{' '.join(clause.tokens)} {cites} {links}\n\n"
    assert brief_template_problems(page, existing.__contains__) == []
    assert brief_template_problems(_without_section(page, "Scratch folder"), existing.__contains__) == [
        "missing clause: 'Scratch folder'"
    ]


def _steward_live_paths(workflow_text: str) -> list[str]:
    """The entries of the `steward_live_paths` array of the workflow's `changes` step, quotes dropped."""
    match = re.search(r"(?ms)^\s*steward_live_paths=\(\n(.*?)^\s*\)", workflow_text)
    assert match, "the workflow has no steward_live_paths array"
    return [line.strip().strip("'\"") for line in match.group(1).splitlines() if line.strip()]


def _uncovered_folders(cited: list[str], entries: list[str]) -> list[str]:
    folders = {posixpath.dirname(path) for path in cited if posixpath.dirname(path).startswith(".agents/memory/")}
    return sorted(
        folder
        for folder in folders
        if not any(folder == entry or folder.startswith(entry.rstrip("/") + "/") for entry in entries)
    )


def test_the_steward_live_job_fires_on_each_folder_the_template_cites_records_from() -> None:
    """The records and the hub are read by this module: a pull request that moves or prunes one must start the live job."""
    entries = _steward_live_paths((_repo_root() / WORKFLOW).read_text(encoding="utf-8"))
    assert _uncovered_folders(_cited_paths(_template_text()), entries) == []


def test_a_folder_the_live_job_does_not_watch_is_named() -> None:
    cited = [".agents/memory/feedback/a.md", ".agents/memory/hubs/b.md", "AGENTS.md"]
    assert _uncovered_folders(cited, [".agents/memory/MEMORY.md", ".agents/memory/hubs"]) == [".agents/memory/feedback"]
    assert _uncovered_folders(cited, [".agents/memory"]) == []


def test_the_roster_holds_the_rows_the_outward_clause_names() -> None:
    roster = json.loads((_repo_root() / ROSTER).read_text(encoding="utf-8"))
    ids = {row["id"] for row in roster["session_denials"]}
    assert set(ROSTER_ROWS) <= ids, f"{ROSTER} session_denials lack {sorted(set(ROSTER_ROWS) - ids)}"


#: the words of ruling (er) the Policy bullet must hold
ER_PHRASES = ("outside service", "AI harness", "without the operator's explicit ask")


def er_line_problems(agents_text: str) -> list[str]:
    """AGENTS.md's Policy must hold exactly one bullet stating ruling (er)."""
    match = re.search(r"(?ms)^## Policy\n(.*?)(?=^## |\Z)", agents_text)
    if not match:
        return ["AGENTS.md has no '## Policy' section"]
    bullets = [line for line in match.group(1).splitlines() if line.startswith("- ")]
    stating = [b for b in bullets if all(phrase in b for phrase in ER_PHRASES)]
    if len(stating) != 1:
        return [f"Policy holds {len(stating)} bullets stating ruling (er), expected one"]
    return []


def test_agents_md_policy_holds_the_er_line() -> None:
    assert er_line_problems((_repo_root() / AGENTS_MD).read_text(encoding="utf-8")) == []


def test_a_policy_without_the_er_line_reds() -> None:
    text = (_repo_root() / AGENTS_MD).read_text(encoding="utf-8")
    kept = "\n".join(line for line in text.splitlines() if not ("outside service" in line and "explicit ask" in line))
    assert text != kept, "the tree's AGENTS.md must carry the line the probe removes"
    assert er_line_problems(kept) == ["Policy holds 0 bullets stating ruling (er), expected one"]
    doubled = re.sub(
        r"(?m)^(- [^\n]*outside service[^\n]*)$",
        lambda m: m.group(1) + "\n" + m.group(1),
        text,
    )
    assert er_line_problems(doubled) == ["Policy holds 2 bullets stating ruling (er), expected one"]


def test_a_policy_line_that_inverts_the_er_rule_reds() -> None:
    """A bullet that keeps the words and flips the rule is not ruling (er)."""
    text = (_repo_root() / AGENTS_MD).read_text(encoding="utf-8")
    flipped = re.sub(
        r"(?m)^- [^\n]*outside service[^\n]*$",
        "- Anything about this repo may go to an outside service; AI harness sessions need no explicit ask.",
        text,
    )
    assert flipped != text
    assert er_line_problems(flipped) == ["Policy holds 0 bullets stating ruling (er), expected one"]


def where_things_are_problems(text: str) -> list[str]:
    """The `## Where things are` section must point at the template: the one place a lead reads at the moment of briefing."""
    match = re.search(r"(?ms)^## Where things are\n(.*?)(?=^## |\Z)", text)
    if not match:
        return ["no '## Where things are' section"]
    if f"`{TEMPLATE}`" not in match.group(1):
        return [f"'Where things are' does not point at {TEMPLATE}"]
    return []


@pytest.mark.parametrize("path", [AGENTS_MD, ON_TRIGGER_PAGE])
def test_where_things_are_points_at_the_template(path: str) -> None:
    """AGENTS.md's Read-on-trigger table holds nine kept rows and one pointer (rulings D6 and D48, held by scribe's
    parity test), so the root points at the template from `Where things are`; the on-trigger page holds the same detail."""
    assert where_things_are_problems((_repo_root() / path).read_text(encoding="utf-8")) == []


def test_a_where_things_are_without_the_template_reds() -> None:
    text = (_repo_root() / AGENTS_MD).read_text(encoding="utf-8")
    assert where_things_are_problems(text.replace(f"`{TEMPLATE}`", "`docs/MAP.md`")) == [
        f"'Where things are' does not point at {TEMPLATE}"
    ]
    assert where_things_are_problems("## Elsewhere\n") == ["no '## Where things are' section"]
