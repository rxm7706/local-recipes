"""Story 46.1 / AD-2 & AD-6: the adoption register governs wiring.

`adoption-register.md` is authored and settled (this test verifies it, never
decides it -- see the story's own Boundaries & Constraints). Two invariants
are pinned here so the register cannot silently drift out from under the
live tree:

- AD-6 (status-cell hygiene): every § 1 "Status / story" cell stays a story
  key, never a bare lifecycle-status word (`done`, `blocked`, `backlog`,
  `in-progress`, `ready`) -- word-boundary matched so "unblocked" is not a
  false positive.
- STEWRD-REQ-84 (steward Story 173.3): every § 1 and § 4 version cell holds the
  versions the tree has for the member -- its conda records in `pixi.lock`, the
  refs of its rows in the module set and the refs of its skills in
  `skills-lock.json` -- and no version for a member none of them names.
- AD-2 (routing home): for every § 2 skill whose dir currently exists on
  disk, `CLAUDE.md` never mentions it; and when the row names exactly one
  wielding station, that station's persona skill (`bmad-agent-<station>`)
  does mention it.

Live 2026-09-07 finding (recorded in this story's spec Code Map and
`.memlog.md`): as of Story 46.1, only `bmad-cis-*` (herald, scribe --
multi-station) and `skf-*` (all stations) were provisioned among § 2's rows,
so no real row exercised the single-station positive branch. That branch is
still real code, not dead code -- `test_single_station_branch_is_not_dead_code`
proves it against a synthetic fixture root, both the positive and negative
case.

Story 46.5 update: `release-please` (labs) is now provisioned AND routed
(`bmad-agent-steward`), so it is the first REAL row to exercise the
single-station positive branch. Its three sibling labs skills
(`mcp-builder`, `slides-generator`, `multi-repo-git-ops`) were provisioned by
the same story; `mcp-builder` has since been routed by atlas 24.1
(`bmad-agent-atlas`), `slides-generator` by herald 18.3
(`bmad-agent-herald`), and `multi-repo-git-ops` by marshal 31.6
(`bmad-agent-marshal`) -- all three siblings now routed, none remaining in
`_ROUTING_STORY_NOT_YET_LANDED` below;
`test_no_labs_skill_outside_the_consent_list_is_present` guards the
separate CAP-35 invariant that only the operator's four-name 2026-09-06
consent list ever lands under `.claude/skills/`; since the move to BMAD v7
(Story 164.6) it reads the committed Skills CLI lock, the labs skills' one
source (Story 164.1).
"""

from __future__ import annotations

import fnmatch
import json
import re
import tomllib
from pathlib import Path

import pytest
from pyforge.core import planning_store

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

FORBIDDEN_STATUS_WORDS = re.compile(
    r"(?i)\b(?:done|blocked|backlog|in-progress|in-review|ready|draft|shipped|"
    r"complete|paused|superseded)\b"
)

# Story 165.5: the companion sits where the fold (Story 164.4) left it, reached through the resolver.
REGISTER_RELATIVE = (
    planning_store.initiative_dir(Path(), "steward") / "pyforge-steward" / "adoption-register.md"
).as_posix()


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _register_text(root: Path) -> str:
    return (root / REGISTER_RELATIVE).read_text(encoding="utf-8")


def _section(text: str, number: int) -> str:
    """Body of markdown section ``## <number>. ...`` up to the next ``## N.``."""
    pattern = rf"(?ms)^## {number}\.\s.*?\n(.*?)(?=^## \d+\.|\Z)"
    match = re.search(pattern, text)
    if not match:
        raise AssertionError(f"could not locate adoption-register.md section {number}")
    return match.group(1)


def _table_rows(section_text: str) -> list[list[str]]:
    """Markdown table rows (header included), the ``|---|---|`` rule dropped.

    Matches both bare-dash and colon-aligned separator rows (``:---``,
    ``:---:``, ``---:``) -- a colon-aligned separator would otherwise slip
    through as a spurious data row.
    """
    rows: list[list[str]] = []
    for line in section_text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        rows.append(cells)
    return rows


def test_table_rows_keep_an_escaped_pipe_inside_a_cell():
    rows = _table_rows("| skill | a \\| b |\n| --- | --- |\n")
    assert rows == [["skill", "a | b"]]


def _skill_names(cell: str) -> list[str]:
    """Backtick-quoted skill identifiers in a § 2 'Skill' cell."""
    return re.findall(r"`([^`]+)`", cell)


def _skill_dir_exists(skills_dir: Path, name: str) -> bool:
    """`name` may be an exact dir name or a fnmatch glob (``bmad-cis-*``)."""
    if any(char in name for char in "*?[]"):
        return skills_dir.is_dir() and any(
            path.is_dir() and fnmatch.fnmatchcase(path.name, name) for path in skills_dir.iterdir()
        )
    return (skills_dir / name).is_dir()


def _claude_md_search_term(name: str) -> str:
    """`bmad-cis-*` -> `bmad-cis-`; an exact name is used verbatim.

    Matches this story's own Verification command
    (``grep -c "bmad-cis\\|skf-" CLAUDE.md``), which greps the glob's prefix,
    not the literal glob string.
    """
    return name[:-1] if name.endswith("*") else name


def _station_shape(cell: str) -> tuple[str, str | None]:
    """Classify a § 2 'Wielding station' cell.

    ``("all", None)`` for the register's own `all stations` rows, ``("multi",
    None)`` for a cell naming more than one station -- comma-, slash-, or
    semicolon-joined (e.g. ``herald, scribe``, ``warden / marshal``,
    ``marshal (workflows, review lens); warden (advisory)``) -- else
    ``("single", <station>)`` with a trailing parenthetical annotation
    (``herald (studio only)``) stripped down to the leading station token.

    A bare parenthetical on an otherwise single station is not itself a
    multi-station marker (a comma *inside* one station's own parenthetical,
    as in ``marshal (workflows, review lens)`` alone, must not misclassify
    that station as multi) -- so the comma/slash/semicolon check runs on the
    cell with any parenthetical content removed first.
    """
    normalized = cell.strip()
    if normalized.lower() == "all stations":
        return ("all", None)
    stripped_of_parens = re.sub(r"\([^)]*\)", "", normalized)
    if any(sep in stripped_of_parens for sep in (",", "/", ";")):
        return ("multi", None)
    station = normalized.split("(")[0].strip()
    return ("single", station)


def _mention_re(name: str) -> re.Pattern[str]:
    """Word-boundary matcher for a skill name, honouring the glob-prefix form.

    Two defects this closes, both found by the 2026-09-08 deferred-work sweep and
    recorded as `pyforge-steward` DW-FU-46-1-2 / DW-FU-46-1-6 and `pyforge-atlas`
    DW-FU-24-1 (one helper, indicted from three ledger rows):

    * **Plain substring matching produced real false passes.** Verifying
      DW-FU-42-2-11 the sweep found `revoke` present twice in a persona card --
      both times as the CREDENTIAL duty (`steward keys {...,revoke}`), never the
      run duty being looked for. A substring test cannot tell those apart.
    * ``-`` must count as a word character here, or `bmad-os-changelog` matches
      inside `bmad-os-changelog-social` and a routing line for one skill would
      satisfy the check for its sibling.

    A glob name (`bmad-cis-*`) keeps its prefix semantics -- boundary required
    before the stem only, since the stem is deliberately open-ended.
    """
    term = _claude_md_search_term(name)
    tail = "" if name.endswith("*") else r"(?![\w-])"
    return re.compile(r"(?<![\w-])" + re.escape(term) + tail)


#: Files a persona skill may carry its routing text in. `SKILL.md` and
#: `customize.toml` were the original two; `reference/*.md` and `README.md` were
#: added 2026-09-08 (DW-FU-46-1-2) -- a persona that documented its routing in a
#: reference file read as un-routed to this check.
_PERSONA_ROUTING_FILES = ("SKILL.md", "customize.toml", "README.md")

# Story 27.4 / DW-FU-24-1: a bare skill-name hit is not routing — the persona must
# still carry the register row's grammar constraint, not a stray mention elsewhere.
_PERSONA_ROUTING_CONSTRAINTS: dict[tuple[str, str], re.Pattern[str]] = {
    ("atlas", "mcp-builder"): re.compile(r"grammar verbs only", re.I),
}


def _persona_mentions(root: Path, station: str, name: str) -> bool:
    persona_dir = root / ".agents" / "skills" / f"bmad-agent-{station}"
    rx = _mention_re(name)
    constraint = _PERSONA_ROUTING_CONSTRAINTS.get((station, name))
    candidates = [persona_dir / f for f in _PERSONA_ROUTING_FILES]
    candidates += sorted(persona_dir.glob("reference/*.md"))
    for path in candidates:
        if not path.is_file():
            continue
        body = path.read_text(encoding="utf-8")
        if not rx.search(body):
            continue
        if constraint is not None and not constraint.search(body):
            return False
        return True
    return False


def _claude_md_mentions(claude_md_text: str, name: str) -> bool:
    return bool(_mention_re(name).search(claude_md_text))


# ── § 1 status-cell hygiene (AD-6) ──────────────────────────────────────────


def test_status_story_cells_never_carry_a_bare_lifecycle_status_word():
    root = _repo_root()
    rows = _table_rows(_section(_register_text(root), 1))
    assert rows, "no § 1 table rows parsed at all -- table shape likely changed"
    header, data_rows = rows[0], rows[1:]
    assert header[-1] == "Status / story", f"§ 1 header shape changed: {header!r}"
    assert data_rows, "no § 1 member rows parsed -- table shape likely changed"

    offenders = []
    for row in data_rows:
        cell = row[-1]
        hit = FORBIDDEN_STATUS_WORDS.search(cell)
        if hit:
            offenders.append((row[1], cell, hit.group(0)))
    assert not offenders, (
        "§ 1 'Status / story' cell(s) contain a bare lifecycle-status word "
        f"(should be a story key, not a free-text state word): {offenders}"
    )


def test_status_hygiene_regex_word_boundary_does_not_false_positive():
    """Guards the guard: § 1 row 5 reads `45.2 unblocked; mason 14.1` today --
    a substring scan for `blocked` would misfire on it."""
    assert not FORBIDDEN_STATUS_WORDS.search("45.2 unblocked; mason 14.1")
    assert FORBIDDEN_STATUS_WORDS.search("blocked")
    assert FORBIDDEN_STATUS_WORDS.search("Done")  # case-insensitive


# ── § 2 skill routing (AD-2) ────────────────────────────────────────────────


ALL_STATIONS = (
    "herald",
    "doctor",
    "warden",
    "scribe",
    "marshal",
    "steward",
    "atlas",
    "mason",
)


def _other_personas_silent(root: Path, station: str, name: str) -> list[str]:
    """Every `bmad-agent-<other>` that also mentions `name` -- AD-2's 'exactly
    one' half, not just 'the named one does'."""
    return [other for other in ALL_STATIONS if other != station and _persona_mentions(root, other, name)]


# Story 46.5 landed all four consented `bmad-labs-skills` directories
# unconditionally (its own AC), but is scoped to route ONLY `release-please`
# -- the other three names' routing lines were each a DIFFERENT,
# not-yet-landed station story named directly in the register's own § 2
# rows (`mcp-builder` -> atlas 24.1, `slides-generator` -> herald 18.3,
# `multi-repo-git-ops` -> marshal 31.6; epics.md Epic 46's own boundary
# text: "Station-side halves are their own stories ... and are named in
# each story's acceptance, never restated here"). All three now have their
# persona mention landed (`bmad-agent-atlas`, `bmad-agent-herald`,
# `bmad-agent-marshal` respectively, all 2026-09-07), so this carve-out is
# empty -- the single-station routing assertion below now runs
# unconditionally for every labs skill, carved out or not (review finding:
# an earlier draft's `continue` skipped both the positive and exclusivity
# halves, silently widening the carve-out past what it needed to cover;
# fixed to skip only the positive half while a name is still carved out).
# Remove a name from this set the same day its own cited story lands the
# persona mention, never before -- kept as an empty dict (not deleted) so a
# future labs skill provisioned ahead of its station story has somewhere to
# go.
_ROUTING_STORY_NOT_YET_LANDED: dict[str, str] = {
    # skill name -> wielding station. Empty: every consented labs skill's persona mention has landed.
}


def test_a_routing_carve_out_still_lacks_its_persona_mention():
    root = _repo_root()
    for name, station in _ROUTING_STORY_NOT_YET_LANDED.items():
        assert not _persona_mentions(root, station, name), (
            f"{name!r} is still carved out, but bmad-agent-{station} already mentions it; delete the carve-out"
        )


def _assert_single_station_skill(root: Path, station: str, name: str, claude_md: str) -> None:
    """The single-station half of the § 2 routing check, shared by the live tree and a violating fixture."""
    assert not _claude_md_mentions(claude_md, name), f"CLAUDE.md must never route {name!r} (AD-2)"
    if name not in _ROUTING_STORY_NOT_YET_LANDED:
        assert _persona_mentions(root, station, name), (
            f"bmad-agent-{station} does not mention {name!r}, but "
            f"the register names {station!r} its sole wielding station"
        )
    others = _other_personas_silent(root, station, name)
    assert not others, (
        f"{name!r} is meant to have exactly one wielding "
        f"station ({station!r}), but bmad-agent-{{{', '.join(others)}}} "
        f"also mention it (AD-2)"
    )


def test_skill_routing_matches_ad2_for_every_currently_provisioned_row():
    root = _repo_root()
    rows = _table_rows(_section(_register_text(root), 2))
    assert rows, "no § 2 table rows parsed at all -- table shape likely changed"
    header, data_rows = rows[0], rows[1:]
    assert header[0] == "Skill", f"§ 2 header shape changed: {header!r}"
    assert header[2] == "Wielding station", f"§ 2 header shape changed: {header!r}"
    assert data_rows, "no § 2 routing rows parsed -- table shape likely changed"

    skills_dir = root / ".agents" / "skills"
    claude_md = (root / "CLAUDE.md").read_text(encoding="utf-8")

    checked_names: list[str] = []
    for row in data_rows:
        skill_cell, station_cell = row[0], row[2]
        shape, station = _station_shape(station_cell)
        for name in _skill_names(skill_cell):
            if not _skill_dir_exists(skills_dir, name):
                # Not provisioned in this tree (mc-*, which lives in the studio
                # root; eval-quality, a CLI; and, since the move to BMAD v7, the
                # bmad-builder and bmad-cis-* skills): this story never asserts
                # against a skill that does not exist (I/O & Edge-Case Matrix).
                continue
            checked_names.append(name)
            assert not _claude_md_mentions(claude_md, name), f"CLAUDE.md must never route {name!r} (AD-2)"
            if shape == "single":
                _assert_single_station_skill(root, station, name, claude_md)

    # Not vacuous: the currently-provisioned all-station prefix (skf-*) was
    # actually exercised. The multi-station bmad-cis-* row no longer is: the
    # creative suite left the suite's active set at the move to BMAD v7
    # (operator ruling 2026-12-07 (aq), Story 164.6), Story 164.1 retired its
    # skills and Creative's come from the Skills CLI lock.
    assert not any(n.startswith("bmad-cis") for n in checked_names), (
        "a bmad-cis-* skill is provisioned again, though the creative suite left at the move to BMAD v7"
    )
    assert any(n.startswith("skf-") for n in checked_names), (
        "expected the skf-* row to be checked -- register or skill tree shape changed"
    )
    # Since the move to BMAD v7 (Story 164.6) TEA's row names the skills the lock installs, so its multi-station
    # row is exercised too.
    assert any(n.startswith("bmad-tea") for n in checked_names), (
        "expected the TEA row's bmad-tea* skills to be checked -- register or skill tree shape changed"
    )


def test_multi_and_all_stations_rows_are_exempt_from_single_station_assertion():
    """AC: CIS (multi-station) and skf (all-stations) never get the
    single-station positive assertion, but DO get the CLAUDE.md-never half."""
    root = _repo_root()
    rows = _table_rows(_section(_register_text(root), 2))[1:]

    cis_row = next((row for row in rows if "bmad-cis" in row[0]), None)
    assert cis_row is not None, "expected a bmad-cis-* row in § 2 -- register shape changed"
    skf_row = next((row for row in rows if "skf-" in row[0]), None)
    assert skf_row is not None, "expected a skf-* row in § 2 -- register shape changed"

    assert _station_shape(cis_row[2]) == ("multi", None)
    assert _station_shape(skf_row[2]) == ("all", None)

    claude_md = (root / "CLAUDE.md").read_text(encoding="utf-8")
    for row in (cis_row, skf_row):
        for name in _skill_names(row[0]):
            assert not _claude_md_mentions(claude_md, name)


# ── § 1 wired-column agreement (the story's headline AC) ────────────────────


def _wired_base_category(cell: str) -> str:
    """`"present, 16 skills"` -> `"present"`; `"wired (1 revision behind)"` ->
    `"wired"`; a bare category (`"unwired"`, `"n/a"`, ...) is unchanged."""
    return re.split(r"[,(]", cell, maxsplit=1)[0].strip()


def test_wired_column_agrees_with_live_pipeline_truth_for_every_row():
    """The story's own Given/When/Then: `steward suite pipeline-truth`'s
    `wired` column agrees with the register for every row of its § 1 (a
    disagreement is a finding on the register, not silently ignored). Since
    the move to BMAD v7 (Story 164.6) § 1 and the live report hold the six
    active members. Only the `wired` stage is
    probed live (a local skills-tree/`_bmad`-dir census, no network) -- every
    other stage is stubbed out via `ProbeHooks` so this stays as fast and
    offline-safe as the rest of the suite; a one-time hand-run of the full
    live CLI (all stages) is recorded in this story's `.memlog.md` instead.
    """
    from pyforge.steward.suite import ACTIVE_SUITE_PACKAGES, SUITE_PACKAGES, ProbeHooks, build_pipeline_truth_report

    root = _repo_root()
    rows = _table_rows(_section(_register_text(root), 1))[1:]
    register_category = {}
    for row in rows:
        names = _skill_names(row[1])
        assert names, f"§ 1 'Member (version)' cell has no backtick-quoted name: {row!r}"
        register_category[names[0]] = _wired_base_category(row[3])

    no_network_hooks = ProbeHooks(
        npm=lambda *_a: None,
        github=lambda *_a: None,
        channel=lambda *_a: None,
        recipe=lambda *_a: None,
        installed=lambda *_a: None,
        # wired: left as the real, local, offline-safe default probe.
    )
    report = build_pipeline_truth_report(root, packages=ACTIVE_SUITE_PACKAGES, hooks=no_network_hooks)

    assert {p.name for p in report.packages} == set(register_category), (
        "ACTIVE_SUITE_PACKAGES and the register's § 1 member list have diverged -- "
        "the agreement cannot be checked until they name the same members"
    )

    # bmad-eval-quality (pending-submission-to-conda-forge, no public channel
    # yet) and bmad-manticore (a separate, multi-GB, out-of-repo studio
    # install at $PYFORGE_STUDIO_ROOT) are genuinely operator-machine
    # artifacts -- the register's "runnable"/"wired" documents THIS
    # maintainer's own provisioned machine, which a fresh CI checkout can
    # never reproduce without installing either. Real drift on either is
    # still worth catching locally; only CI's stateless runner exempts them.
    import os

    _CI_MACHINE_ONLY_MEMBERS = {"bmad-eval-quality", "bmad-manticore"}

    disagreements = []
    for pkg in report.packages:
        live = pkg.wired.value
        expected = register_category[pkg.name]
        if live != expected:
            if os.environ.get("CI") and pkg.name in _CI_MACHINE_ONLY_MEMBERS:
                continue
            disagreements.append((pkg.name, expected, live, pkg.wired.detail))
    assert not disagreements, (
        "adoption-register.md § 1 'Wired' column disagrees with a live "
        f"steward suite pipeline-truth run (register, live, detail): {disagreements}"
    )
    assert len(SUITE_PACKAGES) == 13, "the story's own '13-row register' claim assumes 13 members"


# ── § 1 and § 4 version cells against the tree (Story 173.3) ────────────────

LOCK_RELATIVE = "pixi.lock"
MODULE_SET_RELATIVE = "docs/governance/bmad-module-set.toml"
SKILLS_LOCK_RELATIVE = "skills-lock.json"

#: The register's tables whose second column is `Member (version)`.
_MEMBER_SECTIONS = (1, 4)

#: What follows the edits the stale rows ask for, printed after them.
_REGISTER_RECONCILE = (
    f"edit {REGISTER_RELATIVE} as each line says, then run "
    "`pixi run -e pyforge-guild scribe catalog bmad-estate --write`, whose page reads the register"
)


def _ref_version(ref: str) -> str:
    """`v7.3.0` -> `7.3.0`; a commit is its own text."""
    return re.sub(r"^v(?=\d)", "", ref)


def _tree_versions(root: Path, member: str, repo: str) -> dict[str, set[str]]:
    """`{source file: versions}` the tree holds for a member: its conda package's records in `pixi.lock`, and the refs
    of its repository's rows in the module set and of its repository's skills in `skills-lock.json`."""
    record = re.compile(
        rf"^\s*- conda: \S+/{re.escape(member)}-(?P<version>[^-/\s]+)-[^-/\s]+\.(?:conda|tar\.bz2)\s*$", re.MULTILINE
    )
    lock_text = (root / LOCK_RELATIVE).read_text(encoding="utf-8")
    module_set = tomllib.loads((root / MODULE_SET_RELATIVE).read_text(encoding="utf-8"))
    skills = json.loads((root / SKILLS_LOCK_RELATIVE).read_text(encoding="utf-8"))["skills"]
    found = {
        LOCK_RELATIVE: {match["version"] for match in record.finditer(lock_text)},
        MODULE_SET_RELATIVE: {_ref_version(row["ref"]) for row in module_set["source"] if row["repo"] == repo},
        SKILLS_LOCK_RELATIVE: {_ref_version(e["ref"]) for e in skills.values() if e.get("source") == repo},
    }
    return {source: versions for source, versions in found.items() if versions}


def _stale_version_cells(root: Path, repos: dict[str, str]) -> list[str]:
    """One line for each § 1 and § 4 row whose version text is not what the tree holds, saying what the cell reads,
    what the tree holds and what the cell must be.

    The text wanted is the version every source agrees on, or each distinct one joined by ` / ` when they differ, or
    no text when no source names the member. `repos` maps each member to its GitHub repository."""
    stale = []
    for section in _MEMBER_SECTIONS:
        for row in _table_rows(_section(_register_text(root), section))[1:]:
            cell = re.fullmatch(r"`([^`]+)`(.*)", row[1])
            assert cell, f"§ {section} 'Member (version)' cell does not begin with a backtick-quoted name: {row[1]!r}"
            member, version = cell[1], cell[2].strip()
            held = _tree_versions(root, member, repos[member])
            wanted = " / ".join(sorted(set().union(*held.values())))
            if version == wanted:
                continue
            sources = "; ".join(f"{source} {', '.join(sorted(v))}" for source, v in held.items())
            stale.append(
                f"§ {section} {member}: the cell holds {f'the version {version!r}' if version else 'no version'}, "
                + (f"the tree {wanted!r} ({sources})" if wanted else "and none of the three sources names the member")
                + f"; make the cell {f'`{member}` {wanted}'.strip()}"
            )
    return stale


def test_every_version_cell_is_the_version_the_tree_holds():
    """Story 173.3 (STEWRD-REQ-84): both sides are read, so a source that moves reds this test until the row follows."""
    from pyforge.steward.suite import SUITE_PACKAGES

    repos = {pkg.name: pkg.github_repo for pkg in SUITE_PACKAGES if pkg.github_repo}
    stale = _stale_version_cells(_repo_root(), repos)
    assert not stale, (
        f"{len(stale)} version cell(s) of the register differ from the tree; {_REGISTER_RECONCILE}:\n"
        + "\n".join(stale)
    )


def _version_fixture(root: Path, *members: str, left: tuple[str, ...] = ()) -> Path:
    """A tree whose lock holds `one` 2.0.0 on two platforms, whose module set and skills lock hold `one` and `two` at
    v2.0.0 and v3.1.0, and whose register has a row in § 1 for each of `members` and in § 4 for each of `left`."""
    head = "| # | Member (version) | Class | Wired |\n|---|---|---|---|\n"
    tables = [
        head + "".join(f"| {n} | {member} | c | w |\n" for n, member in enumerate(names, 1))
        for names in (members, left)
    ]
    files = {
        REGISTER_RELATIVE: f"## 1. Members\n\n{tables[0]}\n## 4. Members that left\n\n{tables[1]}",
        LOCK_RELATIVE: (
            "packages:\n"
            "- conda: https://conda.example/noarch/one-2.0.0-unix_0.conda\n"
            "- conda: https://conda.example/noarch/one-2.0.0-win_0.conda\n"
            "- conda: https://conda.example/noarch/one-extra-9.9.9-0.conda\n"
        ),
        MODULE_SET_RELATIVE: (
            '[[source]]\nname = "one"\nrepo = "org/one"\nref = "v2.0.0"\n'
            '[[source]]\nname = "two"\nrepo = "org/two"\nref = "v3.1.0"\n'
        ),
        SKILLS_LOCK_RELATIVE: json.dumps({"skills": {"two-a": {"source": "org/two", "ref": "v3.1.0"}}}),
    }
    for relative, text in files.items():
        (root / relative).parent.mkdir(parents=True, exist_ok=True)
        (root / relative).write_text(text, encoding="utf-8")
    return root


_FIXTURE_REPOS = {"one": "org/one", "two": "org/two", "three": "org/three"}


def test_a_version_cell_that_differs_from_the_tree_is_named(tmp_path):
    """The check on trees of its own: the right cells pass; an older version, a suffix, a missing version and a
    version for a member no source names are each one line; a source that moved alone wants both versions."""
    right = _version_fixture(tmp_path, "`one` 2.0.0", "`two` 3.1.0", "`three`", left=("`two` 3.1.0", "`three`"))
    assert _stale_version_cells(right, _FIXTURE_REPOS) == []

    wrong = _version_fixture(tmp_path, "`one` 1.9.0", "`two` 3.1.0 @abc", "`three` 4.0.0", "`one`")
    stale = _stale_version_cells(wrong, _FIXTURE_REPOS)
    assert [line.partition(":")[0] for line in stale] == ["§ 1 one", "§ 1 two", "§ 1 three", "§ 1 one"]
    assert "'1.9.0', the tree '2.0.0'" in stale[0] and LOCK_RELATIVE in stale[0]
    assert "'3.1.0 @abc', the tree '3.1.0'" in stale[1] and SKILLS_LOCK_RELATIVE in stale[1]
    assert "'4.0.0', and none of the three sources names the member" in stale[2]
    assert "no version, the tree '2.0.0'" in stale[3]

    moved = _version_fixture(tmp_path, "`one` 2.0.0")
    lock = moved / LOCK_RELATIVE
    lock.write_text(lock.read_text(encoding="utf-8").replace("one-2.0.0", "one-2.0.1"), encoding="utf-8")
    assert "the tree '2.0.0 / 2.0.1'" in _stale_version_cells(moved, _FIXTURE_REPOS)[0]


def test_a_version_cell_of_a_member_that_left_is_held_too(tmp_path):
    """§ 4's rows name versions as § 1's do, so a row that names one no source holds is a line there as well."""
    root = _version_fixture(tmp_path, "`one` 2.0.0", left=("`two` 3.1.0 @HEAD", "`three` 4.0.0"))
    assert [line.partition(":")[0] for line in _stale_version_cells(root, _FIXTURE_REPOS)] == ["§ 4 two", "§ 4 three"]


@pytest.mark.parametrize("cell", ["`one` 1.9.0", "`one`", "`three` 4.0.0", "`three` no version"])
def test_the_cell_a_stale_line_asks_for_passes(tmp_path, cell: str):
    """The line ends with the cell to write, whole: for a member no source names it is the name alone."""
    (line,) = _stale_version_cells(_version_fixture(tmp_path, cell), _FIXTURE_REPOS)
    asked = line.rpartition("make the cell ")[2]
    assert _stale_version_cells(_version_fixture(tmp_path, asked), _FIXTURE_REPOS) == []


# ── § 4 the members that left at the move to BMAD v7 (Story 164.6) ─────────

#: A § 4 Wired cell that begins with this word is the value the row held at the move, kept as history; the page says
#: so once, in § 4's opening paragraph. Every other § 4 Wired cell is what the live wired probe reads.
_HISTORICAL_WIRED_MARK = "was "

#: What the live wired probe answers for a member it does not find. The mark is for these alone (Story 173.3,
#: DW-steward-164-6-8): a member the probe still finds has a live value, which its cell gives.
_WIRED_NOT_FOUND = frozenset({"unwired", "missing"})


def _section_4_disagreements(root: Path) -> list[tuple[str, str, str, str]]:
    """(member, cell, live, detail) for each § 4 Wired cell that does not agree with the live wired probe, but for a
    cell with the historical mark on a member the probe no longer finds; an AssertionError when § 4's members are not
    the roster's deprecated rows."""
    from pyforge.steward.suite import SUITE_PACKAGES, probe_wired

    rows = _table_rows(_section(_register_text(root), 4))
    assert rows, "no § 4 table rows parsed -- table shape likely changed"
    header, data_rows = rows[0], rows[1:]
    assert header[1] == "Member (version)" and header[3] == "Wired (row date)", f"§ 4 header shape changed: {header!r}"
    cells: dict[str, str] = {}
    for row in data_rows:
        names = _skill_names(row[1])
        assert names, f"§ 4 'Member (version)' cell has no backtick-quoted name: {row!r}"
        cells[names[0]] = row[3]
    deprecated = {pkg.name: pkg for pkg in SUITE_PACKAGES if pkg.deprecated}
    assert set(cells) == set(deprecated), (
        f"§ 4 lists {sorted(cells)}, but the roster's deprecated rows are {sorted(deprecated)}"
    )
    disagreements = []
    for name, cell in cells.items():
        probe = probe_wired(root, deprecated[name])
        if cell.startswith(_HISTORICAL_WIRED_MARK) and probe.value in _WIRED_NOT_FOUND:
            continue
        if _wired_base_category(cell) != probe.value:
            disagreements.append((name, cell, probe.value, probe.detail))
    return disagreements


def test_section_4_holds_the_departed_members_and_each_wired_cell_is_live_or_marked():
    """Since the move to BMAD v7 (Story 164.6) § 4 holds the seven members that left the suite's active set: its rows
    are exactly the roster's `deprecated` rows, and each Wired cell either agrees with the live wired probe (local and
    offline, like § 1's test) or begins with `was`, the page's mark of the value the row held at the move, on a member
    the probe no longer finds."""
    disagreements = _section_4_disagreements(_repo_root())
    assert not disagreements, (
        "adoption-register.md § 4 'Wired' cell(s) disagree with the live wired probe; the historical mark "
        f"{_HISTORICAL_WIRED_MARK.strip()!r} is for a member the probe answers {sorted(_WIRED_NOT_FOUND)} for "
        f"(member, cell, live, detail): {disagreements}"
    )


@pytest.mark.parametrize("member", ["bmad-utility-skills", "bmad-labs-skills"])
@pytest.mark.parametrize("planted", ["was wired", "was unwired"])
def test_a_historical_mark_on_a_member_the_probe_still_finds_is_named(member: str, planted: str, monkeypatch):
    """Story 173.3 (DW-steward-164-6-8): the mark is no way past the live probe. A cell that carries it on a member the
    probe finds is a disagreement, whatever value stands behind it."""
    root = _repo_root()
    real = _register_text(root)
    (row,) = [line for line in real.splitlines() if re.match(rf"\| \d+ \| `{member}`", line)]
    cells = row.split(" | ")
    assert cells[3] == "wired", f"the Wired cell of {member} is not the fourth of the row: {cells[3]!r}"
    marked = " | ".join([*cells[:3], planted, *cells[4:]])
    monkeypatch.setitem(globals(), "_register_text", lambda _root: real.replace(row, marked))

    assert [(name, cell, live) for name, cell, live, _ in _section_4_disagreements(root)] == [
        (member, planted, "wired")
    ]


def test_persona_routing_requires_constraint_not_skill_name_alone(tmp_path):
    """DW-FU-24-1: dropping the atlas mcp-builder grammar constraint must fail."""
    fake_root = tmp_path
    persona_dir = fake_root / ".agents" / "skills" / "bmad-agent-atlas"
    persona_dir.mkdir(parents=True)
    (persona_dir / "SKILL.md").write_text(
        "# Atlas\n\nWe mention `mcp-builder` in passing with no grammar rule.\n",
        encoding="utf-8",
    )
    (fake_root / ".agents" / "skills" / "mcp-builder").mkdir(parents=True)
    assert not _persona_mentions(fake_root, "atlas", "mcp-builder")


def test_single_station_branch_is_not_dead_code(tmp_path):
    """Design Notes: branch (a) (exactly-one-station + on-disk skill) has no
    real § 2 row today. Exercises the same helper functions the live test
    above uses, against a synthetic fixture root, proving the branch works
    both when the persona mentions the skill and when it does not.
    """
    fake_root = tmp_path
    skills_dir = fake_root / ".agents" / "skills"
    persona_dir = skills_dir / "bmad-agent-herald"
    persona_dir.mkdir(parents=True)
    (persona_dir / "SKILL.md").write_text(
        "# Herald persona\n\nRoutes `bmad-os-fixture-skill` (synthetic).\n",
        encoding="utf-8",
    )
    (skills_dir / "bmad-os-fixture-skill").mkdir(parents=True)
    (skills_dir / "bmad-os-other-fixture").mkdir(parents=True)
    (fake_root / "CLAUDE.md").write_text("# CLAUDE.md\n\nNo skill routing here.\n", encoding="utf-8")

    shape, station = _station_shape("herald (studio only)")
    assert (shape, station) == ("single", "herald")

    assert _skill_dir_exists(skills_dir, "bmad-os-fixture-skill")
    _assert_single_station_skill(
        fake_root,
        station,
        "bmad-os-fixture-skill",
        (fake_root / "CLAUDE.md").read_text(encoding="utf-8"),
    )

    with pytest.raises(AssertionError, match="does not mention"):
        _assert_single_station_skill(
            fake_root,
            station,
            "bmad-os-other-fixture",
            (fake_root / "CLAUDE.md").read_text(encoding="utf-8"),
        )

    # CLAUDE.md hit is caught too.
    (fake_root / "CLAUDE.md").write_text("# CLAUDE.md\n\nSee `bmad-os-fixture-skill` for details.\n", encoding="utf-8")
    assert _claude_md_mentions((fake_root / "CLAUDE.md").read_text(encoding="utf-8"), "bmad-os-fixture-skill")

    # Not-yet-provisioned: skipped, not asserted either way.
    assert not _skill_dir_exists(skills_dir, "bmad-os-never-provisioned")


# ── § 2 labs consent boundary (Story 46.5, CAP-35) ──────────────────────────


def _locked_skill_names(root: Path, source_name: str) -> set[str]:
    """The `skills-lock.json` entries whose source is the module set's `[[source]]` named `source_name`.

    The source's repository is read from `docs/governance/bmad-module-set.toml` (Story 164.1), never re-declared."""
    module_set = tomllib.loads((root / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    repos = [source["repo"] for source in module_set["source"] if source["name"] == source_name]
    assert len(repos) == 1, f"bmad-module-set.toml names {len(repos)} source(s) called {source_name!r}"
    lock = json.loads((root / "skills-lock.json").read_text(encoding="utf-8"))
    return {name for name, entry in lock["skills"].items() if entry.get("source") == repos[0]}


def _labs_consent_violations(locked_labs: set[str], consent: tuple[str, ...]) -> list[str]:
    """Labs skill names the lock holds outside the consent list -- the CAP-35 consent-boundary invariant
    (Story 46.5). Since the move to BMAD v7 the lock is the labs skills' one source (Story 164.1): a skill under
    `.claude/skills/` is a link to a locked skill or on the estate's own list (`skill-lock-check`)."""
    return sorted(set(locked_labs) - set(consent))


def test_no_labs_skill_outside_the_consent_list_is_present():
    """Story 46.5 CAP-35: only the operator's four-name 2026-09-06 consent
    list (read from `provision.py`'s own `_LABS_CONSENT_SKILLS` -- never
    re-declared here, avoiding a second, divergent copy of the same list)
    may ever land from `bmad-labs/skills`, whose repository holds 22 skills.
    Since the move to BMAD v7 (Story 164.6) they land through the committed
    Skills CLI lock (Story 164.1), so the lock's entries from the labs source
    are what this checks."""
    from pyforge.steward.provision import _LABS_CONSENT_SKILLS

    locked = _locked_skill_names(_repo_root(), "labs")
    assert locked, "the lock holds no entry from the labs source -- the module set or the lock changed shape"
    violations = _labs_consent_violations(locked, _LABS_CONSENT_SKILLS)
    assert not violations, (
        f"skills-lock.json holds non-consented bmad-labs skill(s) {violations} -- only "
        f"{_LABS_CONSENT_SKILLS} are consented (2026-09-06)"
    )


def test_labs_consent_violation_check_is_not_vacuous(tmp_path):
    """Not-dead-code proof (mirrors `test_single_station_branch_is_not_dead_code`'s
    own synthetic-fixture precedent): the consent-violation check above must
    actually RED when a fifth, non-consented labs skill is locked -- never a
    check that only ever reports clean. Since the move to BMAD v7 (Story
    164.6) the names are the lock's labs entries."""
    consent = ("mcp-builder", "slides-generator", "multi-repo-git-ops", "release-please")
    locked = {"mcp-builder", "release-please"}

    # Positive: no non-consented entry locked yet -- clean.
    assert _labs_consent_violations(locked, consent) == []

    # Lock a fifth, non-consented (but real, upstream-present) skill -- must red.
    assert _labs_consent_violations(locked | {"software-research"}, consent) == ["software-research"]
