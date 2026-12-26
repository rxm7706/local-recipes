"""Story 139.8: every path glob of the eight station policies follows the store.

Each glob in a policy's ``[epic_surfaces]`` and ``[[landing_rules]].trigger_path_glob`` matches at least one tracked
file (with the gate's own matcher, ``fnmatch``) or is listed below with its reason. A glob under a harness folder of
links (``.claude/skills/``, ``.devin/skills/``) reds whatever it matches, since git tracks the link and nothing below
it; the one exception is another station's skill-path line, listed with the Story that owns it. Both lists
shrink, but for a path a planned Story makes: an entry whose glob has left its file, or now matches, reds as
stale.

A glob that follows the store can still follow it too far: a Spec's memlog is now its initiative's ``.memlog.md``, and
``initiative-pyforge-*/.memlog.md`` also matches the memlogs of the PRD, architecture and brief folders (``*`` spans a
``/``). So no memlog line of any entry may match a memlog that is not an initiative's own.

The policies are read where ``marshal config`` reads them, ``cli.config.conventional_project_policy_path``.
"""

from __future__ import annotations

import bisect
import fnmatch
import re
import subprocess
import tomllib
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest
from pyforge.core.planning_store import initiative_dir, initiatives, store_root
from pyforge.core.roster import STATIONS, long_form

from pyforge.marshal.cli.config import conventional_project_policy_path, repo_root

pytestmark = pytest.mark.live_tree

HARNESS_LINK_FOLDERS = (".claude/skills/", ".devin/skills/")

_TIER3 = "Tier 3 stays where it is and is gitignored, so no tracked file sits there (operator ruling 2026-12-07 (ae))"
_RETIRED = (
    "the per-project project-context.md rulebooks retired on 2026-09-06 (Story 30.2); the root AGENTS.md bmad:context "
    "block replaced them and the v7 store holds none, so no tracked file answers the glob"
)
_GONE = "names no tracked file at b04c01cc82 and no path of the store, so re-pointing it is not Story 139.8's"
_TRANSIENT = (
    "a per-machine output of skf-export-skill (export-skill-result-<stamp>.json and its -latest copy), written beside "
    "the skills on each export run and gitignored (.gitignore, scribe Story 42.4): files do come here, none is tracked"
)

# A skill-path line of another station's file, with the Story that re-points it (Story 139.8's Then). Shrinks only.
SKILL_PATH_LINES_OF_OTHER_STATIONS: dict[tuple[str, str], str] = {
    ("steward", ".claude/skills/**"): "steward:S-164.11",
}

_PLANNED = (
    "a path scribe's Story 69.1 makes (the product pyforge-knowledge-packs); that Story's branch removes the line, "
    "which otherwise reds as stale"
)

# A glob that matches no tracked file yet, with its reason. Shrinks, but for a path a planned Story makes.
NOT_YET_MATCHING: dict[tuple[str, str], str] = {
    ("atlas", "_bmad-output/projects/pyforge-atlas/implementation-artifacts/**"): _TIER3,
    ("atlas", "_bmad/custom/bmad-cis-design-thinking.toml"): _GONE,
    (
        "atlas",
        "archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-atlas-kedro-catalog-expansion/complete-export-contract.md",
    ): _GONE,
    (
        "atlas",
        "archive/_bmad-output/projects/pyforge-atlas/planning-artifacts/specs/spec-upstream-discovery/tier-taxonomy.md",
    ): _GONE,
    ("atlas", "docs/dashboard/kedro-viz/**"): _GONE,
    ("atlas", "scripts/tests/test_ot_identity_dashboards*.py"): _GONE,
    ("doctor", "_bmad-output/projects/pyforge-doctor/implementation-artifacts/**"): _TIER3,
    ("doctor", "src/shared/packages/pyforge-core/tests/meta/test_flag_gate_stays_outside_every_station.py"): _GONE,
    ("doctor", "src/shared/packages/pyforge-herald/docs/**"): _GONE,
    ("doctor", "src/shared/packages/pyforge-marshal/docs/**"): _GONE,
    ("doctor", "src/shared/packages/pyforge-scribe/docs/**"): _GONE,
    ("doctor", "src/shared/packages/pyforge-steward/docs/**"): _GONE,
    ("herald", ".github/workflows/dashboard.yml"): _GONE,
    ("herald", ".github/workflows/docsite-check.yml"): _GONE,
    ("herald", ".github/workflows/herald-live-demo.yml"): _GONE,
    ("herald", "_bmad-output/projects/pyforge-herald/implementation-artifacts/**"): _TIER3,
    ("herald", "docsite/**"): _GONE,
    ("herald", "docsite/build.py"): _GONE,
    ("herald", "src/prototype/packages/pyforge-atlas-kedro-viz/README.md"): _GONE,
    ("herald", "src/shared/packages/pyforge-herald/tests/unit/test_cli_pull.py"): _GONE,
    ("marshal", "_bmad-output/projects/*/project-context.md"): _RETIRED,
    ("marshal", "_bmad-output/projects/pyforge-marshal/implementation-artifacts/**"): _TIER3,
    ("marshal", "_bmad/custom/bmad-spec.toml"): _GONE,
    ("marshal", "src/shared/packages/pyforge-marshal/docs/adoption-guide.md"): _GONE,
    ("marshal", "src/shared/packages/pyforge-marshal/docs/finding-remedy-reference.md"): _GONE,
    ("mason", ".agents/skills/export-skill-result-*.json"): _TRANSIENT,
    ("mason", "_bmad-output/projects/pyforge-mason/implementation-artifacts/**"): _TIER3,
    ("mason", "docs/specs/db-gpt-conda-forge.md"): _GONE,
    ("mason", "docs/specs/langflow-conda-forge.md"): _GONE,
    ("mason", "recipes/StringZilla/conda_build_config.yaml"): _GONE,
    ("mason", "recipes/StringZilla/recipe.yaml"): _GONE,
    ("mason", "recipes/vc/LICENSE.TXT"): _GONE,
    ("mason", "recipes/vc/activate.bat"): _GONE,
    ("mason", "recipes/vc/conda_build_config.yaml"): _GONE,
    ("mason", "recipes/vc/vc_repack.py"): _GONE,
    ("scribe", ".github/workflows/pyforge-knowledge-packs*"): _PLANNED,
    ("scribe", "_bmad-output/projects/pyforge-scribe/implementation-artifacts/**"): _TIER3,
    ("scribe", "src/domains/pyforge-knowledge-packs/**"): _PLANNED,
    ("scribe", "src/shared/packages/pyforge-scribe/docs/cli-runbooks.md"): _GONE,
    ("steward", ".agents/skills/export-skill-result-*.json"): _TRANSIENT,
    ("steward", ".claude/hooks/post-tool-call.py"): _GONE,
    ("steward", ".cursor/skills/**"): _GONE,
    ("steward", "_bmad-output/projects/pyforge-steward/implementation-artifacts/**"): _TIER3,
    ("steward", "factory/**"): _GONE,
    ("steward", "recipes/CTranslate2/**"): _GONE,
    ("steward", "scripts/station_suite_ci.py"): _GONE,
    ("steward", "skills/**"): _GONE,
    ("steward", "src/packages/**"): _GONE,
    ("steward", "src/platform/uv.lock"): _GONE,
    ("steward", "src/shared/packages/pyforge-warden/tests/fixtures/corpus/recipes/CTranslate2/**"): _GONE,
    ("steward", "tests/scripts/fixtures/protected_refs_ruleset/**"): _GONE,
    ("steward", "var/**"): _GONE,
    ("warden", "_bmad-output/projects/pyforge-warden/implementation-artifacts/**"): _TIER3,
}


def _tracked_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True, check=True).stdout
    return sorted(path for path in out.decode("utf-8").split("\0") if path)


def matches_a_tracked_file(glob: str, tracked: Sequence[str]) -> bool:
    """``fnmatch`` over the sorted tracked paths, narrowed to the glob's literal prefix (``*`` matches ``/``)."""
    wildcard = re.search(r"[*?\[]", glob)
    prefix = glob if wildcard is None else glob[: wildcard.start()]
    pattern = re.compile(fnmatch.translate(glob))
    index = bisect.bisect_left(tracked, prefix)
    while index < len(tracked) and tracked[index].startswith(prefix):
        if pattern.match(tracked[index]):
            return True
        index += 1
    return False


def policy_globs(text: str) -> dict[str, list[int]]:
    """Each path glob of a policy, with the lines (1-based, comments left out) that name it."""
    data = tomllib.loads(text)
    globs: set[str] = set()
    for values in (data.get("epic_surfaces") or {}).values():
        globs.update(values)
    for rule in data.get("landing_rules") or []:
        if "trigger_path_glob" in rule:
            globs.add(rule["trigger_path_glob"])
    lines = text.splitlines()
    return {
        glob: [n for n, line in enumerate(lines, 1) if f'"{glob}"' in line and not line.lstrip().startswith("#")]
        for glob in sorted(globs)
    }


def violations(
    station: str,
    rel: str,
    text: str,
    tracked: Sequence[str],
    skill_lines: Mapping[tuple[str, str], str],
    not_yet: Mapping[tuple[str, str], str],
) -> list[str]:
    """What one station's policy breaks, each naming the file and the line."""
    found: list[str] = []
    for glob, lines in policy_globs(text).items():
        where = f"{rel}:{','.join(map(str, lines)) or '?'}"
        if glob.startswith(HARNESS_LINK_FOLDERS):
            if (station, glob) not in skill_lines:
                found.append(
                    f"{where}: {glob!r} is under a harness folder of links; name the real tree, .agents/skills/"
                )
        elif (station, glob) not in not_yet and not matches_a_tracked_file(glob, tracked):
            found.append(f"{where}: {glob!r} matches no tracked file and is not listed with a reason")
    return found


def stale_entries(
    station: str,
    text: str,
    tracked: Sequence[str],
    skill_lines: Mapping[tuple[str, str], str],
    not_yet: Mapping[tuple[str, str], str],
) -> list[str]:
    """Listed entries of ``station`` that no longer earn their place."""
    globs = policy_globs(text)
    stale = [
        f"{key!r} ({owner}) is listed but its glob left the file"
        for key, owner in skill_lines.items()
        if key[0] == station and key[1] not in globs
    ]
    for key in not_yet:
        if key[0] != station:
            continue
        if key[1] not in globs:
            stale.append(f"{key!r} is listed but its glob left the file")
        elif matches_a_tracked_file(key[1], tracked):
            stale.append(f"{key!r} is listed but now matches a tracked file")
    return stale


def companion_memlogs(root: Path, tracked: Sequence[str]) -> list[str]:
    """The tracked memlogs of the store that are no initiative's own: the PRD, architecture and brief companions'."""
    store = store_root(root).relative_to(root).as_posix() + "/"
    own = {(initiative_dir(root, name) / ".memlog.md").relative_to(root).as_posix() for name in initiatives()}
    return [path for path in tracked if path.startswith(store) and path.endswith("/.memlog.md") and path not in own]


def memlog_lines_reaching_a_companion(rel: str, text: str, companions: Sequence[str]) -> list[str]:
    """Each memlog line of a policy whose glob matches a companion memlog, naming the file, the line and one match."""
    found: list[str] = []
    for glob, lines in policy_globs(text).items():
        if not glob.endswith(".memlog.md"):
            continue
        reached = [path for path in companions if fnmatch.fnmatch(path, glob)]
        if reached:
            found.append(
                f"{rel}:{','.join(map(str, lines)) or '?'}: {glob!r} also matches {len(reached)} memlogs that are no "
                f"initiative's own, such as {reached[0]}; name each initiative's memlog"
            )
    return found


def _policy(station: str) -> tuple[str, str]:
    root = repo_root()
    path = conventional_project_policy_path(long_form(station))
    return path.relative_to(root).as_posix(), path.read_text(encoding="utf-8")


# --- the tracked tree -------------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def tracked() -> list[str]:
    return _tracked_files(repo_root())


@pytest.mark.parametrize("station", STATIONS)
def test_every_glob_of_a_station_policy_follows_the_store(station, tracked):
    rel, text = _policy(station)
    found = violations(station, rel, text, tracked, SKILL_PATH_LINES_OF_OTHER_STATIONS, NOT_YET_MATCHING)
    assert not found, "\n".join(found)


@pytest.mark.parametrize("station", STATIONS)
def test_the_lists_only_shrink(station, tracked):
    _rel, text = _policy(station)
    stale = stale_entries(station, text, tracked, SKILL_PATH_LINES_OF_OTHER_STATIONS, NOT_YET_MATCHING)
    assert not stale, "\n".join(stale)


def test_the_store_holds_companion_memlogs_for_the_check_below_to_judge(tracked):
    companions = companion_memlogs(repo_root(), tracked)
    assert any("/prd-" in path for path in companions)
    assert any("/architecture-" in path for path in companions)
    assert any("/brief-" in path for path in companions)


@pytest.mark.parametrize("station", STATIONS)
def test_no_memlog_line_of_a_station_policy_matches_a_companion_memlog(station, tracked):
    rel, text = _policy(station)
    found = memlog_lines_reaching_a_companion(rel, text, companion_memlogs(repo_root(), tracked))
    assert not found, "\n".join(found)


def test_only_other_stations_skill_path_lines_are_excepted():
    owners = {"steward:S-164.11", "doctor:S-83.14", "herald:S-74.5", "scribe:S-44.11"}
    assert all(station != "marshal" for station, _glob in SKILL_PATH_LINES_OF_OTHER_STATIONS)
    assert set(SKILL_PATH_LINES_OF_OTHER_STATIONS.values()) <= owners
    assert all(glob.startswith(HARNESS_LINK_FOLDERS) for _station, glob in SKILL_PATH_LINES_OF_OTHER_STATIONS)


# --- planted inputs: the check reds where it must ---------------------------------------------------------------

_PLANTED_TRACKED = sorted(["src/a.py", ".agents/skills/x/SKILL.md", ".claude/skills/x", ".devin/skills/x"])


@pytest.mark.parametrize("folder", HARNESS_LINK_FOLDERS)
def test_a_glob_under_a_harness_folder_reds_naming_file_and_line(folder):
    text = f'[epic_surfaces]\n"1" = [\n  "src/**",\n  "{folder}x/**",\n]\n'
    found = violations("marshal", "p.toml", text, _PLANTED_TRACKED, {}, {})
    assert found == [
        f"p.toml:4: {folder + 'x/**'!r} is under a harness folder of links; name the real tree, .agents/skills/"
    ]


def test_another_stations_listed_skill_line_passes_and_marshals_never_does():
    text = '[epic_surfaces]\n"1" = [".claude/skills/x/**"]\n'
    listed = {("doctor", ".claude/skills/x/**"): "doctor:S-83.14"}
    assert violations("doctor", "p.toml", text, _PLANTED_TRACKED, listed, {}) == []
    assert violations("marshal", "p.toml", text, _PLANTED_TRACKED, listed, {})


def test_an_unlisted_glob_that_matches_nothing_reds_and_a_listed_one_passes():
    text = '[[landing_rules]]\ntrigger_path_glob = "gone/**"\n'
    assert violations("atlas", "p.toml", text, _PLANTED_TRACKED, {}, {}) == [
        "p.toml:2: 'gone/**' matches no tracked file and is not listed with a reason"
    ]
    assert violations("atlas", "p.toml", text, _PLANTED_TRACKED, {}, {("atlas", "gone/**"): _GONE}) == []


def test_a_listed_glob_that_now_matches_or_left_its_file_is_stale():
    text = '[epic_surfaces]\n"1" = ["src/**"]\n'
    not_yet = {("atlas", "src/**"): _GONE, ("atlas", "gone/**"): _GONE}
    skill = {("atlas", ".claude/skills/y/**"): "steward:S-164.11"}
    assert len(stale_entries("atlas", text, _PLANTED_TRACKED, skill, not_yet)) == 3


def test_a_wide_memlog_glob_reds_naming_file_line_and_a_match_and_an_explicit_path_passes():
    companions = ["s/initiative-pyforge-a/prd-x/.memlog.md", "s/initiative-pyforge-a/architecture-x/.memlog.md"]
    wide = '[epic_surfaces]\n"1" = [\n  "src/**",\n  "s/initiative-pyforge-*/.memlog.md",\n]\n'
    assert memlog_lines_reaching_a_companion("p.toml", wide, companions) == [
        "p.toml:4: 's/initiative-pyforge-*/.memlog.md' also matches 2 memlogs that are no initiative's own, such as "
        "s/initiative-pyforge-a/prd-x/.memlog.md; name each initiative's memlog"
    ]
    explicit = '[epic_surfaces]\n"1" = [\n  "src/**",\n  "s/initiative-pyforge-a/.memlog.md",\n]\n'
    assert memlog_lines_reaching_a_companion("p.toml", explicit, companions) == []


def test_a_star_matches_across_folders_as_the_gate_matches():
    assert matches_a_tracked_file("src/*", ["src/a/b.py"])
    assert not matches_a_tracked_file("src/b*", ["src/a/b.py"])
