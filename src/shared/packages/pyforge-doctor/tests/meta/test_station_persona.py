"""Story 18.1 — CAP-16 doctor persona acts only through grammar and MCP."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION = "doctor"
PERSONA = "bmad-agent-doctor"
CONTENT_SKILL = f"pyforge-{STATION}"
# Doctor Story 83.12: every skill is a real folder under `.agents/skills/` (steward Story 164.9, operator ruling
# 2026-12-07 (bd)); `.claude/skills/` holds only links to it, so the persona names the real tree.
SKILLS_ROOT = ".agents/skills"
CONTENT_SKILL_MD = f"{SKILLS_ROOT}/{CONTENT_SKILL}/active/{CONTENT_SKILL}/SKILL.md"
# The one routed utility skill (AD-2) a doctor task may consult, advisory only.
ROUTED_UTILITY_SKILL = "bmad-os-root-cause-analysis"
ROUTED_UTILITY_SKILL_MD = f"{SKILLS_ROOT}/{ROUTED_UTILITY_SKILL}/SKILL.md"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"


class PersonaContractError(AssertionError):
    """Transcript or skill violates CAP-16."""


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / SKILLS_ROOT).is_dir():
            return candidate
    raise AssertionError(f"could not locate repo root (pixi.toml + {SKILLS_ROOT})")


def _persona_dir(root: Path) -> Path:
    return root / SKILLS_ROOT / PERSONA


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
            path = str(event.get("path") or "").replace("\\", "/")
            if event.get("skill") == ROUTED_UTILITY_SKILL:
                if not path.endswith(ROUTED_UTILITY_SKILL_MD):
                    raise PersonaContractError("utility consult path must be the routed skill's SKILL.md")
                continue
            if event.get("skill") != CONTENT_SKILL:
                raise PersonaContractError("consult must name the CAP-15 content skill")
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
    path = _persona_dir(root) / "transcripts" / "doctor-monitor-e2e.json"
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    kinds = {event["kind"] for event in events}
    assert "consult_content_skill" in kinds
    assert "grammar" in kinds
    assert "mcp" in kinds
    assert kinds <= ALLOWED_KINDS


def test_freelance_filesystem_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "doctor-monitor-e2e.json").read_text(encoding="utf-8"))
    events.append({"kind": "filesystem", "path": "src/platform/Containerfile"})
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "freelance" in str(exc)
        return
    raise AssertionError("filesystem freelance was permitted")


def test_adhoc_http_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "doctor-monitor-e2e.json").read_text(encoding="utf-8"))
    events.append({"kind": "http", "method": "GET", "url": "https://example.com"})
    try:
        validate_transcript(events)
    except PersonaContractError as extra:
        assert "freelance" in str(extra)
        return
    raise AssertionError("ad-hoc HTTP freelance was permitted")


def test_station_binary_without_pyforge_grammar_fails():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "grammar", "argv": ["doctor", "monitor", "--fleet"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare doctor binary was accepted as FR-13 grammar")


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


def test_consult_of_non_skill_file_is_not_cap15():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": "src/shared/packages/pyforge-doctor/README.md",
        },
        {"kind": "grammar", "argv": ["pyforge", "doctor", "monitor", "--fleet"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("consult of README.md was accepted as CAP-15")


def test_mcp_other_station_is_not_doctor_face():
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
    raise AssertionError("scribe MCP was accepted as the doctor face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert CONTENT_SKILL in skill
    assert "pyforge doctor" in skill
    assert MCP_PATH in skill
    assert "_bmad/scripts/resolve_customization.py" in skill
    lowered = skill.lower()
    assert "advisory" in lowered
    assert "second pr gate" in lowered or "competing pr" in lowered


def test_allowed_actions_name_the_routed_utility_skill_consult():
    # DW-FU-20-4: the AD-2 routing note names the skill; CAP-16 must name how
    # a station task reaches it.
    skill = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    assert ROUTED_UTILITY_SKILL in _section(skill, "Utility skill routing (AD-2)")
    allowed = _section(skill, "Allowed actions (spec-pyforge-unifying-strategy:CAP-16)")
    consult = next(line for line in allowed.splitlines() if line.startswith("- `consult_content_skill`"))
    assert ROUTED_UTILITY_SKILL_MD in consult
    assert "advisory" in consult
    assert (_repo_root() / ROUTED_UTILITY_SKILL_MD).is_file()


def test_transcript_may_consult_the_routed_utility_skill_only():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / "doctor-monitor-e2e.json").read_text(encoding="utf-8"))
    routed = {"kind": "consult_content_skill", "skill": ROUTED_UTILITY_SKILL, "path": ROUTED_UTILITY_SKILL_MD}
    validate_transcript([routed, *events])
    other = {
        "kind": "consult_content_skill",
        "skill": "bmad-os-gh-triage",
        "path": f"{SKILLS_ROOT}/bmad-os-gh-triage/SKILL.md",
    }
    try:
        validate_transcript([other, *events])
    except PersonaContractError:
        pass
    else:
        raise AssertionError("an unrouted bmad-os skill consult was accepted")
    wrong_path = {**routed, "path": f"{SKILLS_ROOT}/bmad-os-root-cause-analysis/references/notes.md"}
    try:
        validate_transcript([wrong_path, *events])
    except PersonaContractError:
        return
    raise AssertionError("a routed-skill consult of a non-SKILL.md file was accepted")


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
    assert "pyforge doctor" in customize
    assert MCP_PATH in customize
    assert "bmad-build" not in customize
    assert "advisory" in customize.lower()


def test_consults_cap15_content_skill_on_disk():
    root = _repo_root()
    content = root / SKILLS_ROOT / CONTENT_SKILL / "active" / CONTENT_SKILL / "SKILL.md"
    assert content.is_file()
    body = content.read_text(encoding="utf-8")
    assert "doctor monitor" in body


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / SKILLS_ROOT / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"


# Doctor Story 83.12: the persona's activation is v7's, as steward Story 165.6 made warden's, atlas's, mason's and
# steward's. The customization call passes `--project-root`, the configuration is loaded through
# `_bmad/scripts/resolve_config.py` (the form v7's installed personas use, `.agents/skills/bmad-agent-pm/SKILL.md`),
# and no v6 module `config.yaml` (removed by steward Story 164.2) or harness-folder skill path is named.
_V7_CUSTOMIZATION_CALL = (
    '_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root "{project-root}" --key agent'
)
_V7_CONFIG_CALL = '_bmad/scripts/resolve_config.py" --project-root "{project-root}"'
_V6_MODULE_CONFIG = re.compile(r"_bmad/[\w-]+/config\.yaml")
_HARNESS_SKILL_PATH = re.compile(r"\.(?:claude|devin)/skills/[\w./-]*")


def v7_activation_problems(text: str) -> list[str]:
    problems = []
    if _V7_CUSTOMIZATION_CALL not in text:
        problems.append("the customization call is not v7's: it must pass --project-root")
    if _V7_CONFIG_CALL not in text:
        problems.append("the configuration is not loaded through _bmad/scripts/resolve_config.py")
    problems += [f"names a v6 module config: {found}" for found in _V6_MODULE_CONFIG.findall(text)]
    problems += [f"names a skill through a harness folder: {found}" for found in _HARNESS_SKILL_PATH.findall(text)]
    return problems


def test_live_persona_activation_is_v7():
    persona = _persona_dir(_repo_root())
    for name in ("SKILL.md", "customize.toml", "transcripts/doctor-monitor-e2e.json"):
        text = (persona / name).read_text(encoding="utf-8")
        problems = v7_activation_problems(text) if name == "SKILL.md" else _HARNESS_SKILL_PATH.findall(text)
        assert problems == [], (name, problems)


def test_a_planted_v6_activation_is_named():
    live = (_persona_dir(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    planted = live + (
        "\nRun: `uv run {project-root}/_bmad/scripts/resolve_customization.py --skill {skill-root} --key agent`\n"
        "Load config from `{project-root}/_bmad/bmm/config.yaml` and resolve `{user_name}`.\n"
        "Consult `.claude/skills/pyforge-doctor/active/pyforge-doctor/SKILL.md`.\n"
    )
    assert v7_activation_problems(planted) == [
        "names a v6 module config: _bmad/bmm/config.yaml",
        "names a skill through a harness folder: .claude/skills/pyforge-doctor/active/pyforge-doctor/SKILL.md",
    ]
    v6 = (
        "Run: `uv run {project-root}/_bmad/scripts/resolve_customization.py --skill {skill-root} --key agent`\n"
        "Load config from `{project-root}/_bmad/bmm/config.yaml` and resolve `{user_name}`.\n"
    )
    assert v7_activation_problems(v6) == [
        "the customization call is not v7's: it must pass --project-root",
        "the configuration is not loaded through _bmad/scripts/resolve_config.py",
        "names a v6 module config: _bmad/bmm/config.yaml",
    ]
