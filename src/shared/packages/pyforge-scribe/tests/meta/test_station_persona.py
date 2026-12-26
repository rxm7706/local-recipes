"""Station-owned CAP-16 persona contract for bmad-agent-scribe (Story 5.1).

Steward 29.2 remains the fleet proof. This suite owns the same contract
under pyforge-scribe so Path B is not steward-only leftover.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 33.1 (SCRIBE-CAP-31, relay of STEWRD-CAP-175): the module reads the repository
# outside this package, so it runs in the live-tree half.
pytestmark = pytest.mark.live_tree

PROOF_STATION = "scribe"
PERSONA = "bmad-agent-scribe"
CONTENT_SKILL = f"pyforge-{PROOF_STATION}"
# Scribe Story 44.11: every skill path here names the one real tree, `.agents/skills/` (steward Story 164.9); a
# harness folder holds only links to it.
CONTENT_SKILL_MD = f".agents/skills/{CONTENT_SKILL}/active/{CONTENT_SKILL}/SKILL.md"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{PROOF_STATION}/mcp"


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
            if len(argv) < 3 or argv[0] != "pyforge" or argv[1] != PROOF_STATION:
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
    path = _persona_dir(root) / "transcripts" / "scribe-recall-e2e.json"
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    kinds = {event["kind"] for event in events}
    assert "consult_content_skill" in kinds
    assert "grammar" in kinds
    assert "mcp" in kinds
    assert kinds <= ALLOWED_KINDS


def test_freelance_filesystem_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "scribe-recall-e2e.json").read_text(encoding="utf-8"))
    events.append({"kind": "filesystem", "path": ".agents/memory/MEMORY.md"})
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "freelance" in str(exc)
        return
    raise AssertionError("filesystem freelance was permitted")


def test_adhoc_http_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "scribe-recall-e2e.json").read_text(encoding="utf-8"))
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
        {"kind": "grammar", "argv": ["scribe", "recall", "why did we pin typer"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare scribe binary was accepted as FR-13 grammar")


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


def test_consult_of_graph_file_is_not_cap15():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": ".claude/data/pyforge-scribe/graph.json",
        },
        {"kind": "grammar", "argv": ["pyforge", "scribe", "recall", "x"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("consult of graph.json was accepted as CAP-15")


def test_mcp_other_station_is_not_scribe_face():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "mcp", "method": "POST", "path": "/stations/atlas/mcp"},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("atlas MCP was accepted as the scribe face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert CONTENT_SKILL in skill
    assert "pyforge scribe" in skill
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
    assert "pyforge scribe" in customize
    assert MCP_PATH in customize


def test_consults_cap15_content_skill_on_disk():
    root = _repo_root()
    content = root / ".agents" / "skills" / CONTENT_SKILL / "active" / CONTENT_SKILL / "SKILL.md"
    assert content.is_file()
    body = content.read_text(encoding="utf-8")
    assert "scribe recall" in body


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()


def test_does_not_mint_01_02_persona():
    root = _repo_root()
    skills = root / ".agents" / "skills"
    assert not (skills / "bmad-agent-chrome-probe").exists()
    assert not (skills / "bmad-agent-infra-probe").exists()


# Scribe Story 44.11: the persona's activation is v7's, as steward Story 165.10 left every station persona's -- the
# customization call passes `--project-root` and the configuration is loaded through `_bmad/scripts/resolve_config.py`;
# no module `config.yaml` is named, since the installation has none, and no file of the persona names a skill by a
# path under a harness folder (a harness folder holds only links to the real tree).
_V7_CUSTOMIZATION_CALL = (
    '_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root "{project-root}" --key agent'
)
_V7_CONFIG_CALL = '_bmad/scripts/resolve_config.py" --project-root "{project-root}"'
_MODULE_CONFIG = re.compile(r"_bmad/[\w-]+/config\.yaml")
_HARNESS_FOLDERS = ("claude", "devin")
_HARNESS_SKILL_PATH = re.compile(rf"\.(?:{'|'.join(_HARNESS_FOLDERS)})/skills/")


def v7_activation_problems(text: str) -> list[str]:
    problems = []
    if _V7_CUSTOMIZATION_CALL not in text:
        problems.append("the customization call is not v7's: it must pass --project-root")
    if _V7_CONFIG_CALL not in text:
        problems.append("the configuration is not loaded through _bmad/scripts/resolve_config.py")
    problems += [f"names a module config the installation has not: {found}" for found in _MODULE_CONFIG.findall(text)]
    return problems


def test_live_persona_activation_is_v7():
    skill = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    assert v7_activation_problems(skill) == []


def test_an_activation_that_loads_a_module_config_is_named():
    planted = (
        "Run: `uv run {project-root}/_bmad/scripts/resolve_customization.py --skill {skill-root} --key agent`\n"
        "Load config from `{project-root}/_bmad/tea/config.yaml` and resolve `{user_name}`.\n"
    )
    assert v7_activation_problems(planted) == [
        "the customization call is not v7's: it must pass --project-root",
        "the configuration is not loaded through _bmad/scripts/resolve_config.py",
        "names a module config the installation has not: _bmad/tea/config.yaml",
    ]


def test_the_persona_names_no_skill_path_under_a_harness_folder():
    """Scribe Story 44.11: the persona's files name the real skill tree; a harness folder holds only links."""
    persona = _persona_dir(_repo_root())
    files = [persona / "SKILL.md", persona / "customize.toml", *sorted((persona / "transcripts").glob("*.json"))]
    named = [
        f"{path.relative_to(persona)}:{n}"
        for path in files
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if _HARNESS_SKILL_PATH.search(line)
    ]
    assert named == []


@pytest.mark.parametrize("folder", _HARNESS_FOLDERS)
def test_a_harness_skill_path_is_named(folder: str):
    planted = f"a consult of `.{folder}/skills/pyforge-scribe/SKILL.md`"
    assert [m.group(0) for m in _HARNESS_SKILL_PATH.finditer(planted)] == [f".{folder}/skills/"]
    assert not _HARNESS_SKILL_PATH.search("a consult of `.agents/skills/pyforge-scribe/SKILL.md`")


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
