"""Meta test -- Story 114.2 (a fix under MARSHL-CAP-229 and
CHNSTN-CAP-6): no marshal capability names a file, script
or check that is gone.

Restated for the v7 store (green-fix g7, 2026-12-17). The Spec is folded into
marshal's initiative ticket: a capability is now one ``- MARSHL-CAP-n: <intent>.
Success: <success>`` line there, no longer a ``- **CAP-n — ...**`` block of a
``SPEC.md`` (archived byte for byte under ``archive-v6/specs/``), and the
``(retired <date>...)`` mark of its heading lives on the capability's row of
``docs/foundry/capability-id-map.yaml`` as ``marker``. The guard reads the lines
and the markers; its rule and its ``ALLOW`` table (now keyed by prefixed id) stay.

Since marshal Story 140.1 a capability line is one intent clause and its former text, byte for byte, sits under
``## MARSHL-CAP-n`` in the capabilities companion ``capabilities-pyforge-marshal.md``: the guard reads the lines and
the companion's sections, so every name the former text carried is still judged.

At 82a2b18828 fourteen capabilities still named the Guildhall console's
``data.js`` and ``generate.py`` (deleted 2026-08-25, steward Story 30.2) or
``scripts/forward_dependency_check.py`` and ``scripts/dashboard_drift_check.py``
(deleted 2026-08-10, ported to ``pyforge.doctor.sources``), and nothing read
the Spec's names against the tree. This guard does.

The rule. In every capability line of the initiative ticket whose id-map marker
is not ``(retired <date>...)``, every name below must resolve in
``git ls-files``:

* a backticked repo path, its first segment a tracked top-level directory;
* a backticked file name with a known extension, optionally carrying a
  ``:line``, ``:line-line`` or ``::test`` suffix;
* a backticked symbol ``<path>.<name>``, judged by its path;
* every ``<x>_check`` name, backticked or bare, judged as ``<x>_check.py``.

A name resolves when it is a tracked file or directory, the basename of one,
a path suffix of one, or a glob matching one. A templated token (one carrying
``<``, ``{``, ``$``, ``~`` or a space) is a shape, not a name, and passes.

A name that is right by design -- a loop home's runtime file, bmad-loop's own
module, an upstream file, a fixture name, a name kept as history, a file a
later story writes -- sits on ``ALLOW`` with its reason; story spec 114.2
copies the table. An entry whose capability no longer carries its token is
stale and fails ``test_every_allow_entry_is_still_carried``.

The ticket and the id map sit outside this package, so the module is marked
``live_tree`` and fails, never skips, when either or git is absent. The checkout root is
found at call time, never at import.
"""

from __future__ import annotations

import fnmatch
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pytest
import yaml

pytestmark = pytest.mark.live_tree

_MARSHAL_PACKAGE_RELPATH = Path("src/shared/packages/pyforge-marshal")
_INITIATIVE_RELPATH = Path(
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md"
)
_COMPANION_RELPATH = Path(
    "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/"
    "capabilities-pyforge-marshal/capabilities-pyforge-marshal.md"
)
_ID_MAP_RELPATH = Path("docs/foundry/capability-id-map.yaml")
_PREFIX = "MARSHL"

_CAP_LINE = re.compile(rf"^- ({_PREFIX}-CAP-\d+): ")
_CAP_SECTION = re.compile(rf"^## ({_PREFIX}-CAP-\d+)$")
_RETIRED = re.compile(r"\(retired \d{4}-\d{2}-\d{2}")
_TICKED = re.compile(r"`([^`\n]+)`")
_CHECK_NAME = re.compile(r"(?<![\w./-])([a-z][a-z0-9_]*_check)(?![\w-])")
_LOCATION_SUFFIX = re.compile(r"(?:::[\w\[\]-]+|:\d+(?:-\d+)?)$")
_TEMPLATED = frozenset("<{$~ ")
_GLOB = frozenset("*?[")
_KNOWN_EXTENSIONS = frozenset(
    {
        "cfg",
        "css",
        "csv",
        "html",
        "ini",
        "j2",
        "js",
        "json",
        "jsonl",
        "lock",
        "md",
        "mdc",
        "patch",
        "py",
        "sh",
        "sql",
        "toml",
        "ts",
        "txt",
        "yaml",
        "yml",
    }
)

# (capability, token, reason): names that are right by design.
ALLOW: tuple[tuple[str, str, str], ...] = (
    ("MARSHL-CAP-19", "policy.toml", "a loop home's rendered bmad-loop policy, a runtime file never tracked"),
    ("MARSHL-CAP-20", "policy.toml", "a loop home's rendered bmad-loop policy, a runtime file never tracked"),
    ("MARSHL-CAP-39", "project-context.md", "the eight per-station rulebooks this capability refreshed, since retired"),
    ("MARSHL-CAP-40", "removals.txt", "bmad-method's own removals list, an upstream file"),
    ("MARSHL-CAP-41", "project-context.md", "the per-station rulebooks this capability retired"),
    ("MARSHL-CAP-42", "llms-full.txt", "bmad-method's discontinued upstream documentation file"),
    ("MARSHL-CAP-42", "llms.txt", "bmad-method's discontinued upstream documentation file"),
    ("MARSHL-CAP-45", "policy.toml", "the eight loop homes' rendered bmad-loop policy, runtime files"),
    ("MARSHL-CAP-50", "failed/*/changes.patch", "a bmad-loop run output under .bmad-loop/runs/"),
    ("MARSHL-CAP-52", "engine.py:1707", "bmad-loop's own module, cited in the upstream issue"),
    ("MARSHL-CAP-52", "runs.py:872-908", "bmad-loop's own module, cited in the upstream issue"),
    ("MARSHL-CAP-59", ".bmad-loop/policy.toml", "a loop home's rendered bmad-loop policy, gitignored"),
    ("MARSHL-CAP-69", "src/pyforge_genesis", "the pre-split installer tree, named as what was removed"),
    ("MARSHL-CAP-72", "project-context.md", "the per-station rulebooks this capability regenerated, since retired"),
    ("MARSHL-CAP-74", "product-brief-pyforge-marshal.md", "the loose name of the brief this capability moved, history"),
    ("MARSHL-CAP-105", "orphans.json", "a consolidation run's output under its run folder"),
    ("MARSHL-CAP-105", "orphans.md", "a consolidation run's output under its run folder"),
    ("MARSHL-CAP-132", ".bmad-loop/policy.toml", "a loop home's rendered bmad-loop policy, gitignored"),
    ("MARSHL-CAP-134", ".bmad-loop/policy.toml", "a loop home's rendered bmad-loop policy, gitignored"),
    ("MARSHL-CAP-134", "policy.toml", "a loop home's rendered bmad-loop policy, a runtime file never tracked"),
    ("MARSHL-CAP-164", "changes.patch", "a bmad-loop run output, named as the analog dispatch keeps"),
    ("MARSHL-CAP-165", "policy.toml", "a loop home's rendered bmad-loop policy, a runtime file never tracked"),
    (
        "MARSHL-CAP-166",
        ".cursor/pyforge-fleet-drain/",
        "the interim oracle's coordination kit, retired by scribe Story 42.4; named as history",
    ),
    ("MARSHL-CAP-171", ".bmad-loop/runs/", "bmad-loop's runtime run directory, gitignored"),
    ("MARSHL-CAP-172", ".bmad-loop/runs/", "bmad-loop's runtime run directory, gitignored"),
    ("MARSHL-CAP-227", ".bmad-loop/runs", "bmad-loop's runtime run directory, the literal the guard matches"),
    ("MARSHL-CAP-263", ".pixi/envs/local-recipes", "named as what the watch must never reach"),
    ("MARSHL-CAP-273", "_bmad/custom/.active-project", "the shared active-project marker, untracked by design"),
    ("MARSHL-CAP-279", ".bmad-loop/policy.toml", "a loop home's rendered bmad-loop policy, gitignored"),
    ("MARSHL-CAP-279", "_bmad/custom/.active-project", "the shared active-project marker, untracked by design"),
    ("MARSHL-CAP-279", "docs/dreams/demo.md", "a fixture name in the seed check's test project"),
    ("MARSHL-CAP-279", "run_check", "a function in seed/verbs/check.py, not a script"),
    ("MARSHL-CAP-298", "installed_plugins.json", "Claude Code's own plugin registry, outside the repository"),
    ("MARSHL-CAP-298", "plugin.json", "the cached EGM plugin's manifest, outside the repository"),
    ("MARSHL-CAP-298", "report.json", "a challenge run's output under implementation-artifacts/egm/<run>/"),
    # Phase 3 of harness parity (2026-11-30 render): names a later Story of the same PR, or a blocked one, creates.
    (
        "MARSHL-CAP-133",
        ".mcp.json",
        "the tracked MCP config steward Story 158.4 lands once Copilot's record exists (D40)",
    ),
    (
        "MARSHL-CAP-306",
        "codex.toml",
        "the Codex dispatch profile marshal Story 136.3 creates, blocked until codex installs",
    ),
    # The plan for the move to BMAD v7 (2026-12-06 render): names the v7 store's files, which the blocked Stories
    # of the execution branch write, and two gitignored runtime files.
    ("MARSHL-CAP-60", "tickets.toml", "the v7 ticket tree's table file, written at the cutover by steward Story 164.3"),
    (
        "MARSHL-CAP-298",
        "tickets.toml",
        "the v7 ticket tree's table file, written at the cutover by steward Story 164.3",
    ),
    (
        "MARSHL-CAP-307",
        "tickets.toml",
        "the v7 ticket tree's table file, written at the cutover by steward Story 164.3",
    ),
    ("MARSHL-CAP-309", ".bmad-loop/policy.toml", "a loop home's rendered bmad-loop policy, gitignored"),
    ("MARSHL-CAP-311", "*.user.toml", "BMAD's personal config files, gitignored by design"),
    (
        "MARSHL-CAP-311",
        "_bmad/method/scripts/tickets.py",
        "upstream's ticket script, laid by v7 setup in steward Story 164.2",
    ),
    (
        "MARSHL-CAP-312",
        "_bmad/method/scripts/tickets.py",
        "upstream's ticket script, laid by v7 setup in steward Story 164.2",
    ),
    # The fold (steward Story 164.4) carried each capability's v6 text into the initiative ticket unchanged. These
    # names are v6 paths or files the move and marshal Story 139.17 retired; an ALLOW entry is the reason the guard
    # tolerates each until the lead amends the capability through the memlog (that amendment makes the entry stale,
    # and `test_every_allow_entry_is_still_carried` then fails until the entry is dropped).
    # -- a v6 planning path whose file the fold moved to the initiative folder
    (
        "MARSHL-CAP-45",
        "planning-artifacts/reviews/tea-equivalence-2026-09-07.md",
        "v6 path in the folded text; the file is `reviews/tea-equivalence-2026-09-07.md` in marshal's initiative",
    ),
    (
        "MARSHL-CAP-74",
        "briefs/brief-pyforge-marshal-2026-07-25/brief.md",
        "v6 destination of the brief this capability moved, kept as history; it sits in marshal's initiative folder",
    ),
    (
        "MARSHL-CAP-299",
        "_bmad-output/projects/pyforge-marshal/planning-artifacts/marshal-policy.toml",
        "v6 path in the folded text; marshal's policy file is `marshal-policy.toml` in marshal's initiative folder",
    ),
    (
        "MARSHL-CAP-135",
        "spec-39-4-*.md",
        "v6 story-spec glob in the folded text; a v7 plan is `story-<slug>-plan.md` in its epic folder",
    ),
    # -- a v6 skill file the v7 bmad-spec and bmad-build-auto skills no longer ship
    (
        "MARSHL-CAP-298",
        "spec-template.md",
        "the v6 spec template, named as the file the v7 skills no longer ship",
    ),
    (
        "MARSHL-CAP-299",
        ".claude/skills/bmad-spec/assets/spec-template.md",
        "v6 skill file in the folded text; the v7 bmad-spec skill ships no template under `assets/`",
    ),
    (
        "MARSHL-CAP-299",
        ".claude/skills/bmad-build-auto/spec-template.md",
        "v6 skill file in the folded text; no installed skill ships it, and the readiness standard is "
        "`bmad-agent-dev`'s factory contract (`cli/challenge.py`, Story 141.1)",
    ),
    (
        "MARSHL-CAP-310",
        "_bmad/custom/bmad-build-auto.toml",
        "the dated record of 2026-12-07 in the former text; the amendment of 2026-12-23 names the live home, "
        "`_bmad/custom/bmad-agent-dev.toml` (Story 141.3)",
    ),
    (
        "MARSHL-CAP-310",
        ".agents/skills/bmad-build-auto/",
        "the same dated record: the build skill's folder of that day; the amendment of 2026-12-23 names "
        "`.agents/skills/bmad-agent-dev` (Story 141.3)",
    ),
    (
        "MARSHL-CAP-310",
        "spec-template.md",
        "a file of the v6 bmad-build-auto skill, named as the behaviour marshal edited into it before the cutover",
    ),
    (
        "MARSHL-CAP-310",
        "compile-epic-context.md",
        "a file of the v6 bmad-build-auto skill, named as one of the two behaviours the cutover retires",
    ),
    # -- the active-project launcher under scripts/, removed with its two test modules by marshal Story 139.17
    (
        "MARSHL-CAP-76",
        "scripts/bmad-switch",
        "removed by marshal Story 139.17 (MARSHL-CAP-201); this line still names it: amend through the memlog",
    ),
    (
        "MARSHL-CAP-201",
        "scripts/bmad-switch",
        "named as what marshal Story 139.17 removes, in the capability that records the removal",
    ),
    (
        "MARSHL-CAP-278",
        "scripts/bmad-switch",
        "removed by marshal Story 139.17 (MARSHL-CAP-201); this line still names it: amend through the memlog",
    ),
    (
        "MARSHL-CAP-278",
        "tests/scripts/test_bmad_switch_hard_fail.py",
        "a test module removed with the launcher by marshal Story 139.17: amend through the memlog",
    ),
    # -- the team-memory folder moved from `.claude/memory/` to `.agents/memory/` (2026-12-20 reset)
    (
        "MARSHL-CAP-49",
        ".claude/memory/MEMORY.md",
        "the team-memory index's former path in the folded text; it is `.agents/memory/MEMORY.md` since the 2026-12-20 move",
    ),
)


@dataclass(frozen=True)
class _Tree:
    """The tracked tree as the guard judges it."""

    paths: frozenset[str]
    tops: frozenset[str]
    basenames: frozenset[str]
    suffixes: frozenset[str]


def _checkout_root() -> Path:
    """The source checkout this test file sits in: the nearest ancestor carrying the package."""
    for ancestor in Path(__file__).resolve().parents:
        if (ancestor / _MARSHAL_PACKAGE_RELPATH).is_dir():
            return ancestor
    pytest.fail(f"{__file__} is not inside a source checkout of {_MARSHAL_PACKAGE_RELPATH}")


def _tracked_tree(root: Path) -> _Tree:
    try:
        listing = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-s", "-z"],
            capture_output=True,
            check=True,
            text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as exc:
        pytest.fail(f"git ls-files could not list {root}: {exc}")
    files: list[str] = []
    links: list[str] = []
    for entry in listing.split("\0"):
        if not entry:
            continue
        meta, _tab, name = entry.partition("\t")
        files.append(name)
        if meta.startswith("120000 "):
            links.append(name)
    if not files:
        pytest.fail(f"git ls-files listed nothing under {root}")
    # Since steward Story 164.9 each skill is a real folder under `.agents/skills/` and `.claude/skills/` holds only
    # tracked relative links to those folders: a name under a link resolves through it, as it does on disk.
    for link in links:
        target = Path(os.path.normpath(Path(link).parent / os.readlink(root / link))).as_posix()
        prefix = f"{target}/"
        files += [f"{link}/{name[len(prefix) :]}" for name in list(files) if name.startswith(prefix)]
    paths: set[str] = set()
    for name in files:
        parts = name.split("/")
        for depth in range(1, len(parts) + 1):
            paths.add("/".join(parts[:depth]))
    suffixes: set[str] = set()
    for path in paths:
        parts = path.split("/")
        for start in range(len(parts)):
            suffixes.add("/".join(parts[start:]))
    tops = {name.split("/", 1)[0] for name in files if "/" in name}
    return _Tree(
        paths=frozenset(paths),
        tops=frozenset(tops),
        basenames=frozenset(path.rsplit("/", 1)[-1] for path in paths),
        suffixes=frozenset(suffixes),
    )


def _live_capability_blocks(ticket_text: str, retired: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    """(capability, text) for each marshal capability of the text whose capability is not retired.

    A capability is a ``- MARSHL-CAP-n: ...`` requirement line (its indented continuation lines, if a ticket ever
    carries any, belong to it) or a ``## MARSHL-CAP-n`` section of the capabilities companion, which holds the line's
    former text byte for byte (marshal Story 140.1: a capability line is now one intent clause)."""
    blocks: list[tuple[str, str]] = []
    lines = ticket_text.splitlines()
    index = 0
    while index < len(lines):
        match = _CAP_LINE.match(lines[index])
        section = _CAP_SECTION.match(lines[index])
        if match is not None:
            body = [lines[index]]
            index += 1
            while index < len(lines) and lines[index].startswith("  "):
                body.append(lines[index])
                index += 1
            if match.group(1) not in retired:
                blocks.append((match.group(1), "\n".join(body)))
        elif section is not None:
            body = []
            index += 1
            while index < len(lines) and not lines[index].startswith("## "):
                body.append(lines[index])
                index += 1
            if section.group(1) not in retired:
                blocks.append((section.group(1), "\n".join(body)))
        else:
            index += 1
    return blocks


def _retired_capabilities(id_map_text: str) -> frozenset[str]:
    """The ids of marshal's capabilities whose id-map marker reads ``(retired <date>...``."""
    rows = yaml.safe_load(id_map_text)["capabilities"]
    return frozenset(
        row["id"]
        for row in rows
        if row["id"].startswith(f"{_PREFIX}-CAP-") and _RETIRED.search(row.get("marker") or "") is not None
    )


def _is_file_name(name: str) -> bool:
    stem, dot, extension = name.rpartition(".")
    return bool(dot) and extension in _KNOWN_EXTENSIONS and bool(stem.rsplit("/", 1)[-1])


def _named_path(token: str, tree: _Tree) -> str | None:
    """The path a backticked token names, or None when it names no path."""
    if any(char in _TEMPLATED for char in token):
        return None
    name = _LOCATION_SUFFIX.sub("", token)
    if "/" in name and name.split("/", 1)[0] in tree.tops:
        return name
    if _is_file_name(name):
        return name
    head, dot, attribute = name.rpartition(".")
    if dot and attribute.isidentifier() and _is_file_name(head):
        return head
    if re.fullmatch(r"[a-z][a-z0-9_]*_check", name):
        return name
    return None


def _resolves(name: str, tree: _Tree) -> bool:
    candidates = [name.rstrip("/")]
    if re.fullmatch(r"[a-z][a-z0-9_]*_check", name):
        candidates.append(f"{name}.py")
    for candidate in candidates:
        if candidate in tree.paths or candidate in tree.suffixes:
            return True
        if "/" not in candidate and candidate in tree.basenames:
            return True
        if any(char in _GLOB for char in candidate):
            for path in tree.paths:
                if fnmatch.fnmatchcase(path, candidate) or fnmatch.fnmatchcase(path, f"*/{candidate}"):
                    return True
    return False


def _carried_names(block: str, tree: _Tree) -> list[str]:
    """Every name a capability block carries, in order, once each."""
    names: dict[str, None] = {}
    for token in _TICKED.findall(block):
        if _named_path(token, tree) is not None:
            names.setdefault(token, None)
    for check_name in _CHECK_NAME.findall(_TICKED.sub(" ", block)):
        names.setdefault(check_name, None)
    return list(names)


def _unresolved(ticket_text: str, tree: _Tree, retired: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    """(capability, token) for every carried name that resolves nowhere."""
    found: list[tuple[str, str]] = []
    for capability, block in _live_capability_blocks(ticket_text, retired):
        for token in _carried_names(block, tree):
            name = _named_path(token, tree) or token
            if not _resolves(name, tree):
                found.append((capability, token))
    return found


@pytest.fixture(scope="module")
def tree() -> _Tree:
    return _tracked_tree(_checkout_root())


def _read_live(relpath: Path) -> str:
    path = _checkout_root() / relpath
    if not path.is_file():
        pytest.fail(f"the live tree has no {relpath}")
    return path.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def ticket_text() -> str:
    """The initiative ticket's capability lines (the intent clauses) and the companion's former text of each."""
    return _read_live(_INITIATIVE_RELPATH) + "\n" + _read_live(_COMPANION_RELPATH)


@pytest.fixture(scope="module")
def retired() -> frozenset[str]:
    return _retired_capabilities(_read_live(_ID_MAP_RELPATH))


def test_every_name_a_live_capability_carries_resolves_or_is_allowed(
    ticket_text: str, retired: frozenset[str], tree: _Tree
) -> None:
    allowed = {(capability, token) for capability, token, _reason in ALLOW}
    offenders = [pair for pair in _unresolved(ticket_text, tree, retired) if pair not in allowed]
    assert offenders == [], (
        "capabilities name a file, script or check the tree does not hold (amend the text through the "
        "memlog, or add an ALLOW entry with its reason when the name is right by design): "
        + "; ".join(f"{capability} names `{token}`" for capability, token in offenders)
    )


def test_every_allow_entry_is_still_carried(ticket_text: str, retired: frozenset[str], tree: _Tree) -> None:
    carried = {
        (capability, token)
        for capability, block in _live_capability_blocks(ticket_text, retired)
        for token in _carried_names(block, tree)
    }
    stale = [(capability, token) for capability, token, _reason in ALLOW if (capability, token) not in carried]
    assert stale == [], f"ALLOW entries whose capability no longer carries the token: {stale}"
    assert all(reason.strip() for _capability, _token, reason in ALLOW)
    assert len({(capability, token) for capability, token, _reason in ALLOW}) == len(ALLOW)


def test_a_capability_naming_a_missing_script_fails_the_guard(tree: _Tree) -> None:
    fixture = (
        "## Requirements\n\n"
        "- MARSHL-CAP-1: `scripts/no_such_check.py` judges the tree. "
        "Success: `scripts/detectors.py` registers it.\n"
    )

    assert _unresolved(fixture, tree) == [("MARSHL-CAP-1", "scripts/no_such_check.py")]


def test_a_bare_check_name_that_is_gone_fails_the_guard(tree: _Tree) -> None:
    fixture = "- MARSHL-CAP-2: bare names. Success: no_such_check and spec_surface_check run.\n"

    assert _unresolved(fixture, tree) == [("MARSHL-CAP-2", "no_such_check")]


def test_a_retired_capability_and_a_templated_token_are_not_judged(tree: _Tree) -> None:
    fixture = (
        "- MARSHL-CAP-3: `scripts/no_such_check.py` refreshed `data.js`.\n"
        "- MARSHL-CAP-4: `spec-<e>-<n>-*.md` and `python -m pyforge.doctor.sources <name>` are shapes; "
        "`core/dispatch_retry.py:115` and `cli/spin.py::_latest_run_dir` resolve.\n"
    )

    assert _unresolved(fixture, tree, frozenset({"MARSHL-CAP-3"})) == []
    assert _unresolved(fixture, tree) == [("MARSHL-CAP-3", "scripts/no_such_check.py"), ("MARSHL-CAP-3", "data.js")]


def test_the_id_map_retires_a_capability_by_its_marker_alone() -> None:
    id_map = (
        "capabilities:\n"
        '  - {id: "MARSHL-CAP-3", marker: "(retired 2026-08-25: gone with its console)"}\n'
        '  - {id: "MARSHL-CAP-4", marker: "(shipped 2026-09-09; retired 2026-12-12 by a Story, superseded)"}\n'
        '  - {id: "MARSHL-CAP-5", marker: "(shipped 2026-01-01)"}\n'
        '  - {id: "MARSHL-CAP-6"}\n'
        '  - {id: "CORE-CAP-3", marker: "(retired 2026-08-25: another station\'s)"}\n'
    )

    assert _retired_capabilities(id_map) == frozenset({"MARSHL-CAP-3"})


def test_a_name_under_a_tracked_link_resolves_through_it(tmp_path: Path) -> None:
    """Steward Story 164.9 turned `.claude/skills/<name>` into a tracked relative link to `.agents/skills/<name>`."""
    git = ["git", "-C", str(tmp_path)]
    subprocess.run([*git, "init", "-q"], check=True)
    real = tmp_path / ".agents" / "skills" / "demo"
    real.mkdir(parents=True)
    (real / "SKILL.md").write_text("demo\n", encoding="utf-8")
    link = tmp_path / ".claude" / "skills" / "demo"
    link.parent.mkdir(parents=True)
    link.symlink_to("../../.agents/skills/demo")
    subprocess.run([*git, "add", "-A"], check=True)
    linked = _tracked_tree(tmp_path)
    fixture = "- MARSHL-CAP-1: `.claude/skills/demo/SKILL.md` and `.claude/skills/other/SKILL.md` are named.\n"

    assert _unresolved(fixture, linked) == [("MARSHL-CAP-1", ".claude/skills/other/SKILL.md")]
