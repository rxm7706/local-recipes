"""Story 27.1: marshal persona acts only through grammar and MCP."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree

STATION = "marshal"
PERSONA = "bmad-agent-marshal"
CONTENT_SKILL = f"pyforge-{STATION}"
CONTENT_SKILL_MD = f".agents/skills/{CONTENT_SKILL}/active/{CONTENT_SKILL}/SKILL.md"
RUN_WATCH = "marshal-run-watch"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"


class PersonaContractError(AssertionError):
    """Transcript or skill violates CAP-16."""


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _persona_dir(root: Path) -> Path:
    return root / ".agents" / "skills" / PERSONA


def _section(text: str, heading: str) -> str:
    pattern = rf"(?ms)^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)"
    match = re.search(pattern, text)
    return match.group(1) if match else ""


def validate_transcript(events: list[dict]) -> None:
    if not events:
        raise PersonaContractError("empty transcript")
    saw_surface = False
    for event in events:
        kind = event.get("kind")
        if kind in FREELANCE_KINDS:
            raise PersonaContractError(f"freelance {kind}")
        if kind not in ALLOWED_KINDS:
            raise PersonaContractError(f"disallowed kind {kind!r}")
        if kind == "consult_content_skill":
            if event.get("skill") != CONTENT_SKILL:
                raise PersonaContractError("consult must name the CAP-15 content skill")
            path = str(event.get("path") or "").replace("\\", "/")
            if CONTENT_SKILL_MD not in path and not path.endswith(f"{CONTENT_SKILL}/SKILL.md"):
                raise PersonaContractError("consult path must be the CAP-15 SKILL.md")
        elif kind == "grammar":
            argv = event.get("argv") or []
            if len(argv) < 3 or argv[0] != "pyforge" or argv[1] != STATION:
                raise PersonaContractError("grammar must be pyforge <station> …")
            saw_surface = True
        elif kind == "mcp":
            if event.get("method") != "POST":
                raise PersonaContractError("mcp must be POST")
            if event.get("path") != MCP_PATH:
                raise PersonaContractError(f"mcp path must be {MCP_PATH}")
            saw_surface = True
    if not saw_surface:
        raise PersonaContractError("station task must use FR-13 grammar or FR-11 MCP")


def assert_skill_forbids_freelance(text: str) -> None:
    allowed = _section(text, "Allowed actions (spec-pyforge-unifying-strategy:CAP-16)")
    forbidden = _section(text, "Forbidden actions")
    if not allowed.strip():
        raise PersonaContractError("persona skill missing Allowed actions (spec-pyforge-unifying-strategy:CAP-16)")
    if not forbidden.strip():
        raise PersonaContractError("persona skill missing Forbidden actions")
    if re.search(r"(?i)\b(read|write|delete|strreplace)\b tool", allowed):
        raise PersonaContractError("persona is allowed to use filesystem tools")
    if re.search(r"(?i)\b(curl|requests|httpx|webfetch|websearch|urllib)\b", allowed):
        raise PersonaContractError("persona is allowed to use ad-hoc HTTP")
    if re.search(r"(?i)direct filesystem", allowed) and "no direct" not in allowed.lower():
        raise PersonaContractError("persona is allowed to use filesystem")
    if not re.search(r"(?i)no direct filesystem", forbidden):
        raise PersonaContractError("persona skill does not forbid direct filesystem")
    if not re.search(r"(?i)no ad-hoc HTTP", forbidden):
        raise PersonaContractError("persona skill does not forbid ad-hoc HTTP")


def test_golden_transcript_is_grammar_and_mcp_only():
    root = _repo_root()
    path = _persona_dir(root) / "transcripts" / "marshal-status-e2e.json"
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    kinds = {event["kind"] for event in events}
    assert "consult_content_skill" in kinds
    assert "grammar" in kinds
    assert "mcp" in kinds
    assert kinds <= ALLOWED_KINDS


def test_freelance_filesystem_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "marshal-status-e2e.json").read_text(encoding="utf-8"))
    events.append({"kind": "filesystem", "path": ".bmad-loops/journal.jsonl"})
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "freelance" in str(exc)
        return
    raise AssertionError("filesystem freelance was permitted")


def test_adhoc_http_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "marshal-status-e2e.json").read_text(encoding="utf-8"))
    events.append({"kind": "http", "method": "GET", "url": "https://example.com"})
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "freelance" in str(exc)
        return
    raise AssertionError("ad-hoc HTTP freelance was permitted")


def test_station_binary_without_pyforge_grammar_fails():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "grammar", "argv": ["marshal", "status"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare marshal binary was accepted as FR-13 grammar")


def test_mcp_get_is_not_the_service_face():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "mcp", "method": "GET", "path": MCP_PATH},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("GET MCP was accepted as FR-11")


def test_mcp_other_station_is_not_marshal_face():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "mcp", "method": "POST", "path": "/stations/scribe/mcp"},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("scribe MCP was accepted as the marshal face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert CONTENT_SKILL in skill
    assert "pyforge marshal" in skill
    assert MCP_PATH in skill
    assert "_bmad/scripts/resolve_customization.py" in skill


def test_permissive_skill_text_fails_contract():
    live = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    allowed = (
        "## Allowed actions (spec-pyforge-unifying-strategy:CAP-16)\n\n"
        "- You may use the Read tool and curl https://example.com\n"
    )
    forbidden = "## Forbidden actions\n\nNothing.\n"
    permissive = re.sub(
        r"(?ms)^## Allowed actions \(spec-pyforge-unifying-strategy:CAP-16\).*?(?=^## Forbidden actions)",
        allowed,
        live,
    )
    permissive = re.sub(
        r"(?ms)^## Forbidden actions.*",
        forbidden,
        permissive,
    )
    try:
        assert_skill_forbids_freelance(permissive)
    except PersonaContractError:
        return
    raise AssertionError("permissive persona skill was accepted")


def test_persona_is_bmad_launcher_not_skf_compiled():
    root = _repo_root()
    persona = _persona_dir(root)
    assert (persona / "SKILL.md").is_file()
    assert (persona / "customize.toml").is_file()
    assert not (persona / "metadata.json").exists()
    assert not (persona / "provenance-map.json").exists()
    assert not (persona / "active").exists()
    customize = (persona / "customize.toml").read_text(encoding="utf-8")
    assert CONTENT_SKILL_MD in customize
    assert "pyforge marshal" in customize
    assert MCP_PATH in customize
    assert "bmad-build" not in customize
    assert 'code = "WATCH"' in customize
    assert "pyforge marshal watch" in customize


def test_watch_menu_transcript_is_grammar_only():
    root = _repo_root()
    path = _persona_dir(root) / "transcripts" / "marshal-watch-e2e.json"
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    grammar = [event for event in events if event["kind"] == "grammar"]
    assert grammar[0]["argv"][:3] == ["pyforge", "marshal", "watch"]


def test_consults_cap15_content_skill_on_disk():
    root = _repo_root()
    content = root / ".agents" / "skills" / CONTENT_SKILL / "active" / CONTENT_SKILL / "SKILL.md"
    assert content.is_file()
    body = content.read_text(encoding="utf-8")
    assert "marshal status" in body


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"


# Story 139.20: the persona's activation is v7's, as steward Story 165.6 left atlas's, mason's and warden's. The
# customization call passes `--project-root` and the configuration is loaded through `_bmad/scripts/resolve_config.py`
# (`.agents/skills/bmad-agent-pm/SKILL.md`); no v6 module `config.yaml` (removed by steward Story 164.2) is named, and
# the forbidden list names a plan's status where it named sprint ledgers.
_V7_CUSTOMIZATION_CALL = (
    '_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root "{project-root}" --key agent'
)
_V7_CONFIG_CALL = '_bmad/scripts/resolve_config.py" --project-root "{project-root}"'
_V6_MODULE_CONFIG = re.compile(r"_bmad/[\w-]+/config\.yaml")
_V6_LEDGER = re.compile(r"sprint[ -](?:ledger|status)", re.IGNORECASE)


def v7_activation_problems(text: str) -> list[str]:
    problems = []
    if _V7_CUSTOMIZATION_CALL not in text:
        problems.append("the customization call is not v7's: it must pass --project-root")
    if _V7_CONFIG_CALL not in text:
        problems.append("the configuration is not loaded through _bmad/scripts/resolve_config.py")
    problems += [f"names a v6 module config: {found}" for found in _V6_MODULE_CONFIG.findall(text)]
    problems += [f"names a v6 ledger: {found}" for found in _V6_LEDGER.findall(text)]
    return problems


def test_live_persona_activation_is_v7():
    skill = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    assert v7_activation_problems(skill) == []
    assert "a plan's status" in _section(skill, "Forbidden actions")


def test_v6_activation_text_is_named():
    v6 = (
        "Run: `uv run {project-root}/_bmad/scripts/resolve_customization.py --skill {skill-root} --key agent`\n"
        "Load config from `{project-root}/_bmad/bmm/config.yaml` and resolve `{user_name}`.\n"
        "- Do not edit sprint ledgers or policy by hand.\n"
    )
    assert v7_activation_problems(v6) == [
        "the customization call is not v7's: it must pass --project-root",
        "the configuration is not loaded through _bmad/scripts/resolve_config.py",
        "names a v6 module config: _bmad/bmm/config.yaml",
        "names a v6 ledger: sprint ledger",
    ]


# Story 139.20: the run-watch skill reads a station's stories through the ticket tree, never a v6 planning path except
# as dated history, and describes `factory spin`, `attach` and `resume` as parked with the condition that ends it
# (MARSHL-CAP-309); `planning chain-regenerate`, which Story 139.22 removed, it names only as dated history.
_V6_PLANNING = re.compile(r"planning-artifacts/|sprint-status|epics\.md|_bmad-output/projects/|chain-regenerate")
_DATED = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
_PARK_FACTS = (
    "`marshal factory spin`, `attach` and `resume` refuse with `MRS-SPIN-019`",
    "a released bmad-loop whose ticket mode marshal has verified against its harness range",
    "one Story that proves `factory spin` in one home",
)


def run_watch_problems(text: str) -> list[str]:
    problems = [
        f"line {number} names a v6 planning path or a removed verb: {line.strip()}"
        for number, line in enumerate(text.splitlines(), start=1)
        if _V6_PLANNING.search(line) and not _DATED.search(line)
    ]
    flowing = " ".join(text.split())  # a fact may wrap across lines
    problems += [f"does not say: {fact!r}" for fact in _PARK_FACTS if fact not in flowing]
    return problems


def test_live_run_watch_reads_the_ticket_tree_and_names_the_park():
    text = (_repo_root() / ".agents" / "skills" / RUN_WATCH / "SKILL.md").read_text(encoding="utf-8")
    assert run_watch_problems(text) == []


def test_v6_run_watch_text_is_named():
    v6 = (
        "derive LIVE from `_bmad-output/projects/<slug>/planning-artifacts/epics.md`\n"
        "never the sprint-status ledger alone\n"
        "On 2026-09-14 the queue came from epics.md.\n"
    )
    assert run_watch_problems(v6) == [
        "line 1 names a v6 planning path or a removed verb: derive LIVE from "
        "`_bmad-output/projects/<slug>/planning-artifacts/epics.md`",
        "line 2 names a v6 planning path or a removed verb: never the sprint-status ledger alone",
        *[f"does not say: {fact!r}" for fact in _PARK_FACTS],
    ]


# Marshal Story 139.20: no file of the persona or the run-watch skill names a skill by a path under a harness folder (a
# harness folder holds only links to the real tree, so a path below one matches nothing git lists).
_HARNESS_FOLDERS = ("claude", "devin")
_HARNESS_SKILL_PATH = re.compile(rf"\.(?:{'|'.join(_HARNESS_FOLDERS)})/skills/")


def harness_skill_path_lines(text: str) -> list[int]:
    return [n for n, line in enumerate(text.splitlines(), start=1) if _HARNESS_SKILL_PATH.search(line)]


def test_the_persona_and_run_watch_name_no_skill_path_under_a_harness_folder():
    root = _repo_root()
    persona = _persona_dir(root)
    files = [
        persona / "SKILL.md",
        persona / "customize.toml",
        *sorted((persona / "transcripts").glob("*.json")),
        root / ".agents" / "skills" / RUN_WATCH / "SKILL.md",
    ]
    named = [
        f"{path.relative_to(root)}:{n}"
        for path in files
        for n in harness_skill_path_lines(path.read_text(encoding="utf-8"))
    ]
    assert named == []


@pytest.mark.parametrize("folder", _HARNESS_FOLDERS)
def test_a_harness_skill_path_is_named(folder: str):
    planted = f"a consult of `.{folder}/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`"
    assert harness_skill_path_lines(f"clean\n{planted}\nclean") == [2]
    assert (
        harness_skill_path_lines("a consult of `.agents/skills/pyforge-marshal/active/pyforge-marshal/SKILL.md`") == []
    )


def test_marshal_skills_are_linked_from_the_harness_folder():
    """Steward Story 164.9's layout, on marshal's three skills: each a real folder under `.agents/skills/`, and the
    harness folder Claude Code reads holding a relative link that resolves to it. (`skill-lock-check` holds the same of
    every skill in both harness folders; this suite reads only the one its trigger globs cover.)"""
    root = _repo_root()
    for name in (CONTENT_SKILL, PERSONA, RUN_WATCH):
        real = root / ".agents" / "skills" / name
        assert real.is_dir() and not real.is_symlink(), name
        link = root / ".claude" / "skills" / name
        assert link.is_symlink() and not link.readlink().is_absolute(), name
        assert link.resolve() == real.resolve(), name
