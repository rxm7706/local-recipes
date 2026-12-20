"""Story 33.1: steward UNIFY-CAP-16 persona acts only through grammar and MCP."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Steward Story 165.10: every skill path here names the one real tree, `.agents/skills/` (steward Story 164.9); the
# harness folders hold only links to it.

STATION = "steward"
PERSONA = "bmad-agent-steward"
CONTENT_SKILL = f"pyforge-{STATION}"
CONTENT_SKILL_MD = f".agents/skills/{CONTENT_SKILL}/active/{CONTENT_SKILL}/SKILL.md"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"
GOLDEN = "steward-provision-list-e2e.json"


class PersonaContractError(AssertionError):
    """Transcript or skill violates UNIFY-CAP-16."""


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
    path = _persona_dir(root) / "transcripts" / GOLDEN
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    kinds = {event["kind"] for event in events}
    assert "consult_content_skill" in kinds
    assert "grammar" in kinds
    assert "mcp" in kinds
    assert kinds <= ALLOWED_KINDS


def test_freelance_filesystem_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / GOLDEN).read_text(encoding="utf-8"))
    events.append({"kind": "filesystem", "path": "src/platform/Containerfile"})
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "freelance" in str(exc)
        return
    raise AssertionError("filesystem freelance was permitted")


def test_adhoc_http_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / GOLDEN).read_text(encoding="utf-8"))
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
        {"kind": "grammar", "argv": ["steward", "provision", "--list"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare steward binary was accepted as FR-13 grammar")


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


def test_mcp_other_station_is_not_steward_face():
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
    raise AssertionError("scribe MCP was accepted as the steward face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert CONTENT_SKILL in skill
    assert "pyforge steward" in skill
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
    assert "pyforge steward" in customize
    assert MCP_PATH in customize
    assert "bmad-build" not in customize


def test_consults_cap15_content_skill_on_disk():
    root = _repo_root()
    content = root / ".agents" / "skills" / CONTENT_SKILL / "active" / CONTENT_SKILL / "SKILL.md"
    assert content.is_file()
    body = content.read_text(encoding="utf-8")
    assert "steward provision" in body


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()


STATION_PERSONAS = tuple(
    f"bmad-agent-{name}" for name in ("atlas", "doctor", "herald", "marshal", "mason", "scribe", "steward", "warden")
)
# Story 136.4: a station's own PRD and Spec number their own requirements and capabilities, so a persona cites the host's
# requirements as canopy:FR-n and the strategy's capabilities as spec-pyforge-unifying-strategy:CAP-n.
QUALIFIED_IDS = {
    "FR-11": "canopy:",
    "FR-13": "canopy:",
    "CAP-15": "spec-pyforge-unifying-strategy:",
    "CAP-16": "spec-pyforge-unifying-strategy:",
}
_CITED_ID = re.compile(r"(?<![A-Za-z0-9-])((?:[a-z][a-z0-9-]*:)?)((?:FR|CAP)-\d+)(?!\d)")


def bare_persona_citations(text: str) -> list[str]:
    """Each citation of one of the four ids that does not carry its qualifier, as written."""
    return [
        match.group(0)
        for match in _CITED_ID.finditer(text)
        if match.group(2) in QUALIFIED_IDS and match.group(1) != QUALIFIED_IDS[match.group(2)]
    ]


def test_every_station_persona_cites_the_four_ids_in_qualified_form():
    root = _repo_root()
    offenders: list[str] = []
    for persona in STATION_PERSONAS:
        cited_qualified = False
        for name in ("SKILL.md", "customize.toml"):
            path = root / ".agents" / "skills" / persona / name
            assert path.is_file(), f"missing persona file {path}"
            text = path.read_text(encoding="utf-8")
            cited_qualified = cited_qualified or any(
                f"{prefix}{ident}" in text for ident, prefix in QUALIFIED_IDS.items()
            )
            offenders += [f"{persona}/{name}: {cited}" for cited in bare_persona_citations(text)]
        assert cited_qualified, f"{persona} cites none of the four ids, so the check would pass on an empty read"
    assert not offenders, f"persona cites an id without its qualifier: {offenders}"


@pytest.mark.parametrize(
    "line",
    [
        "Act only through FR-13 grammar.",
        "POST /stations/steward/mcp (FR-11).",
        "Consult the CAP-15 content skill.",
        "## Allowed actions (CAP-16)",
        "the wrong prefix: pap:FR-13",
        "the wrong Spec: spec-pyforge-steward:CAP-16",
    ],
)
def test_a_bare_or_wrongly_qualified_id_is_caught(line):
    assert bare_persona_citations(line)


def test_qualified_and_unrelated_ids_are_not_caught():
    text = (
        "canopy:FR-13 grammar and canopy:FR-11 MCP; spec-pyforge-unifying-strategy:CAP-15 and "
        "spec-pyforge-unifying-strategy:CAP-16's set; FR-130, FR-1, CAP-150 and CAP-1 are other ids."
    )
    assert bare_persona_citations(text) == []


# Steward Story 165.10: the persona's activation is v7's -- the customization call passes `--project-root` and the
# configuration is loaded through `_bmad/scripts/resolve_config.py`, as v7's installed personas do
# (`.agents/skills/bmad-agent-pm/SKILL.md`); no v6 module `config.yaml` (removed by steward Story 164.2) is named.
_V7_CUSTOMIZATION_CALL = (
    '_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root "{project-root}" --key agent'
)
_V7_CONFIG_CALL = '_bmad/scripts/resolve_config.py" --project-root "{project-root}"'
_V6_MODULE_CONFIG = re.compile(r"_bmad/[\w-]+/config\.yaml")
_HARNESS_SKILL_PATH = re.compile(r"\.(?:claude|devin)/skills/")


def v7_activation_problems(text: str) -> list[str]:
    problems = []
    if _V7_CUSTOMIZATION_CALL not in text:
        problems.append("the customization call is not v7's: it must pass --project-root")
    if _V7_CONFIG_CALL not in text:
        problems.append("the configuration is not loaded through _bmad/scripts/resolve_config.py")
    problems += [f"names a v6 module config: {found}" for found in _V6_MODULE_CONFIG.findall(text)]
    return problems


def test_live_persona_activation_is_v7():
    skill = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    assert v7_activation_problems(skill) == []


def test_v6_activation_text_is_named():
    v6 = (
        "Run: `uv run {project-root}/_bmad/scripts/resolve_customization.py --skill {skill-root} --key agent`\n"
        "Load config from `{project-root}/_bmad/tea/config.yaml` and resolve `{user_name}`.\n"
    )
    assert v7_activation_problems(v6) == [
        "the customization call is not v7's: it must pass --project-root",
        "the configuration is not loaded through _bmad/scripts/resolve_config.py",
        "names a v6 module config: _bmad/tea/config.yaml",
    ]


def test_the_persona_names_no_skill_path_under_a_harness_folder():
    """Steward Story 165.10: the persona's files name the real skill tree; a harness folder holds only links."""
    persona = _persona_dir(_repo_root())
    files = [persona / "SKILL.md", persona / "customize.toml", *sorted((persona / "transcripts").glob("*.json"))]
    named = [
        f"{path.relative_to(persona)}:{n}"
        for path in files
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
        if _HARNESS_SKILL_PATH.search(line)
    ]
    assert named == []


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform", include_untracked=True)
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
