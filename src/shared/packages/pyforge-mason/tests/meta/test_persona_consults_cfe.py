"""Story 11.1 — mason persona consults conda-forge-expert; grammar + MCP only."""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import (
    cfe_surface,
    changed_paths_since,
    commit_files,
    commits_since,
    pyforge_import_offenders,
    unsanctioned_commits,
)

# Story 38.2 (MASON-CAP-7, relaying STEWRD-CAP-175): this module reads the live tree
# outside its package (the persona's golden transcript under .agents/skills), so it runs in the station's live-tree
# half and fires on what it reads.
pytestmark = pytest.mark.live_tree

STATION = "mason"
PERSONA = "bmad-agent-mason"
STATION_SKILL = "pyforge-mason"
STATION_SKILL_MD = ".agents/skills/pyforge-mason/active/pyforge-mason/SKILL.md"
CONTENT_SKILL = "conda-forge-expert"
CONTENT_SKILL_MD = ".agents/skills/conda-forge-expert/SKILL.md"
CONSULT_SKILLS = frozenset({STATION_SKILL, CONTENT_SKILL})
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"
GOLDEN = "mason-doctor-e2e.json"
WORK_CLASS_01_PERSONAS = (
    "bmad-agent-chrome-probe",
    "bmad-agent-infra-probe",
    "bmad-agent-recipe-experiment",
)


class PersonaContractError(AssertionError):
    """Transcript or skill violates mason Path B / CAP-16."""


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
        if not isinstance(event, dict):
            raise PersonaContractError("transcript event must be an object")
        kind = event.get("kind")
        if kind in FREELANCE_KINDS:
            raise PersonaContractError(f"freelance {kind}")
        if kind not in ALLOWED_KINDS:
            raise PersonaContractError(f"disallowed kind {kind!r}")
        if kind == "consult_content_skill":
            skill = event.get("skill")
            if skill not in CONSULT_SKILLS:
                raise PersonaContractError("consult must name pyforge-mason or conda-forge-expert")
            path = str(event.get("path") or "").replace("\\", "/")
            expected = STATION_SKILL_MD if skill == STATION_SKILL else CONTENT_SKILL_MD
            if path != expected:
                raise PersonaContractError(f"consult path must be {expected}")
        elif kind == "grammar":
            argv = event.get("argv") or []
            if not isinstance(argv, list):
                raise PersonaContractError("grammar argv must be a list")
            if len(argv) < 3 or argv[0] != "pyforge" or argv[1] != STATION:
                raise PersonaContractError("grammar must be pyforge mason …")
            saw_surface = True
        elif kind == "mcp":
            if event.get("method") != "POST":
                raise PersonaContractError("mcp must be POST")
            if event.get("path") != MCP_PATH:
                raise PersonaContractError(f"mcp path must be {MCP_PATH}")
            url = str(event.get("url") or "")
            if url and MCP_PATH not in url.replace("\\", "/"):
                raise PersonaContractError("mcp url must target the mason face")
            saw_surface = True
    if not saw_surface:
        raise PersonaContractError("station task must use pyforge mason grammar or mason MCP")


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


def _git_dirty_under(*prefixes: str) -> list[str]:
    root = _repo_root()
    porcelain = subprocess.check_output(
        ["git", "status", "--porcelain", "-uall", "--", *prefixes],
        cwd=root,
        text=True,
    )
    dirty: list[str] = []
    for line in porcelain.splitlines():
        path = line[3:].strip()
        if path:
            dirty.append(path)
    return dirty


def test_golden_transcript_is_grammar_and_mcp_only():
    root = _repo_root()
    path = _persona_dir(root) / "transcripts" / GOLDEN
    events = json.loads(path.read_text(encoding="utf-8"))
    validate_transcript(events)
    kinds = {event["kind"] for event in events}
    consult_events = [event for event in events if event.get("kind") == "consult_content_skill"]
    assert len(consult_events) == 2
    assert consult_events[0]["skill"] == STATION_SKILL
    assert consult_events[0]["path"].replace("\\", "/") == STATION_SKILL_MD
    assert consult_events[1]["skill"] == CONTENT_SKILL
    assert consult_events[1]["path"].replace("\\", "/") == CONTENT_SKILL_MD
    consult_skills = {event["skill"] for event in consult_events}
    assert consult_skills == CONSULT_SKILLS
    assert "grammar" in kinds
    assert "mcp" in kinds
    assert kinds <= ALLOWED_KINDS


def test_freelance_filesystem_in_transcript_fails():
    root = _repo_root()
    events = json.loads((_persona_dir(root) / "transcripts" / GOLDEN).read_text(encoding="utf-8"))
    events.append({"kind": "filesystem", "path": "recipes/example/recipe.yaml"})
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
        {"kind": "grammar", "argv": ["mason", "self-check"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare mason binary was accepted as grammar")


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
    raise AssertionError("GET MCP was accepted as the mason face")


def test_third_content_skill_consult_fails():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": STATION_SKILL,
            "path": STATION_SKILL_MD,
        },
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": CONTENT_SKILL_MD,
        },
        {
            "kind": "consult_content_skill",
            "skill": "pyforge-steward",
            "path": ".agents/skills/pyforge-steward/active/pyforge-steward/SKILL.md",
        },
        {"kind": "grammar", "argv": ["pyforge", "mason", "self-check"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError as exc:
        assert "pyforge-steward" in str(exc) or "consult" in str(exc)
        return
    raise AssertionError("third skill consult was permitted")


def test_consult_path_must_be_exact_cfe_skill_md():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": CONTENT_SKILL,
            "path": "tmp/evil/.agents/skills/conda-forge-expert/SKILL.md",
        },
        {"kind": "grammar", "argv": ["pyforge", "mason", "self-check"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("substring CFE path was accepted as the operating skill")


def test_mcp_other_station_is_not_mason_face():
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
    raise AssertionError("scribe MCP was accepted as the mason face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert STATION_SKILL in skill
    assert CONTENT_SKILL in skill
    assert STATION_SKILL_MD.replace("\\", "/") in skill.replace("\\", "/")
    assert "pyforge mason" in skill
    assert MCP_PATH in skill
    assert "_bmad/scripts/resolve_customization.py" in skill
    assert "skf-create-skill" in skill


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
    assert STATION_SKILL_MD in customize
    assert CONTENT_SKILL_MD in customize
    assert "pyforge mason" in customize
    assert MCP_PATH in customize
    assert "bmad-build" not in customize
    assert "skf-create-skill" in customize


def test_cfe_guard_reads_the_one_cfe_surface_owner():
    """Story 83.24: mason guard uses ``pyforge.testing_kit.cfe_surface``."""
    source = Path(__file__).read_text(encoding="utf-8")
    assert "cfe_surface.CFE_GIT_PATHSPECS" in source
    assert "cfe_surface.CFE_CHANGELOG_PATH" in source


def test_conda_forge_expert_not_replaced_or_skf_nested():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / CONTENT_SKILL
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()
    assert not (cfe / "provenance-map.json").exists()
    version_dirs = [path for path in cfe.iterdir() if path.is_dir() and re.fullmatch(r"\d+\.\d+\.\d+", path.name)]
    assert not version_dirs, f"CFE became version-nested SKF: {version_dirs}"
    for path in cfe.rglob("*"):
        if path.name in {"metadata.json", "SKILL.md"} and path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            assert "generated_by: create-skill" not in text
            assert '"generated_by": "create-skill"' not in text
    unsanctioned = unsanctioned_commits(
        root,
        pathspec=cfe_surface.CFE_GIT_PATHSPECS,
        changelog_path=cfe_surface.CFE_CHANGELOG_PATH,
    )
    dirty = _git_dirty_under(".agents/skills/conda-forge-expert")
    assert not unsanctioned, (
        "this story must not edit conda-forge-expert outside a sanctioned `retro:` "
        f"commit that moves its CHANGELOG: {unsanctioned}"
    )
    assert not dirty, f"untracked CFE files: {dirty}"
    assert (root / ".agents" / "skills" / STATION_SKILL / "active").exists()
    assert not list(cfe.rglob("metadata.json"))


_MASON_SOURCE = "src/shared/packages/pyforge-mason/src"


#: Configuration and script files whose whole-line ``#`` comments are not code.
_HASH_COMMENT_SUFFIXES = frozenset({".yaml", ".yml", ".toml", ".sh", ".cfg", ".ini"})


def _code_form(rel: str, text: str | None) -> str | None:
    """What of a file's text is its code, for comparing two versions of it: a Python module's syntax tree without its
    docstrings (comments are not in a tree), a configuration file's text without its comment lines, any other file's text
    whole. A Python file that does not parse is compared whole, so an edit to it is never taken for a comment."""
    if text is None:
        return None
    suffix = Path(rel).suffix
    if suffix == ".py":
        try:
            tree = ast.parse(text)
        except SyntaxError:
            return text
        for node in ast.walk(tree):
            if isinstance(node, ast.Module | ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef):
                body = node.body
                if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant):
                    if isinstance(body[0].value.value, str):
                        node.body = body[1:]
        return ast.dump(tree)
    if suffix in _HASH_COMMENT_SUFFIXES:
        return "\n".join(line for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#"))
    return text


def _blob(root: Path, rev: str, rel: str) -> str | None:
    """``rel`` as it reads at ``rev``, or ``None`` when ``rev`` does not hold it."""
    shown = subprocess.run(
        ["git", "show", f"{rev}:{rel}"], cwd=root, capture_output=True, text=True, errors="replace", check=False
    )
    return shown.stdout if shown.returncode == 0 else None


def _edits_code(root: Path, sha: str, rel: str) -> bool:
    """Whether commit ``sha`` changes the code of ``rel``, as against only its comments and docstrings; a file the
    commit adds or removes is a change."""
    return _code_form(rel, _blob(root, f"{sha}^", rel)) != _code_form(rel, _blob(root, sha, rel))


def _mason_commits_touching(*paths: str, root: Path | None = None, code_only: bool = False) -> list[str]:
    """Files under ``paths`` edited by a commit on this branch that ALSO edits
    mason's own source tree -- i.e. by a mason story. The Wave A / 11.1
    invariants below are story-scoped ("a mason story must not mint these"),
    so they are checked per commit, not as a whole-branch diff: a fleet branch
    that also carries platform or context-file work is not a mason story
    editing the platform (2026-09-04, PR #1043).

    ``root`` is the repository to read (the live tree when ``None``). ``code_only`` names a file only when the commit
    changes its code, not only its comments and docstrings: a rewrite of capability citations, which touches both
    mason's source and the platform in one commit, is not a mason story editing the platform."""

    def _under(rel: str) -> bool:
        return any(rel == p or rel.startswith(f"{p}/") for p in paths)

    root = root or _repo_root()
    hits: list[str] = []
    for sha in commits_since(root, pathspec=_MASON_SOURCE, no_merges=True):
        files = [f for f in commit_files(root, sha) if _under(f) and (not code_only or _edits_code(root, sha, f))]
        hits.extend(f"{sha[:10]} {f}" for f in files)
    return hits


def test_claude_unchanged_by_mason_story_commits():
    named = _mason_commits_touching("CLAUDE.md")
    assert not named, f"Wave A must not edit CLAUDE.md: {named}"


def test_agents_skf_managed_section_well_formed():
    root = _repo_root()
    result = json.loads(
        subprocess.check_output(
            [
                sys.executable,
                str(root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-rebuild-managed-sections.py"),
                str(root / "AGENTS.md"),
                "check",
            ],
            text=True,
        )
    )
    assert result["has_managed_section"]
    assert result["markers_valid"]
    section = (root / "AGENTS.md").read_text(encoding="utf-8")
    begin = section.index("<!-- SKF:BEGIN")
    end = section.index("<!-- SKF:END -->")
    violations = skf_block_violations(section[begin:end])
    assert not violations, violations


# Story 19.6 (CAP-29, MAS-M-D5): the block is skf-export-skill's to write, so this
# test requires each station's entry, never a skill count or a version literal --
# a ninth SKF skill or a re-export at a new version is not a mason change.
SKF_HEADER_RE = re.compile(r"^\[SKF Skills\]\|\d+ skills\|\d+ stack$", re.MULTILINE)
# The row's root names the real tree or, until an attended skf-export-skill re-exports it, the harness link to it
# (steward Story 165.6 leaves the block to that skill).
MASON_SKF_ENTRY_RE = re.compile(
    r"^\|\[pyforge-mason v[^\]\s]+\]\|root: \.(?:agents|claude)/skills/pyforge-mason/$", re.MULTILINE
)
OTHER_SKF_STATIONS = (
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-warden",
)


def skf_block_violations(block: str) -> list[str]:
    violations: list[str] = []
    if not SKF_HEADER_RE.search(block):
        violations.append("SKF block has no '[SKF Skills]|<n> skills|<n> stack' header")
    if not MASON_SKF_ENTRY_RE.search(block):
        violations.append("SKF block has no '|[pyforge-mason v…]|root: .agents/skills/pyforge-mason/' entry")
    violations.extend(f"SKF block has no '|[{s} v…]|' entry" for s in OTHER_SKF_STATIONS if f"|[{s} v" not in block)
    return violations


def test_skf_block_check_survives_a_ninth_skill_and_a_re_export():
    root = _repo_root()
    section = (root / "AGENTS.md").read_text(encoding="utf-8")
    block = section[section.index("<!-- SKF:BEGIN") : section.index("<!-- SKF:END -->")]
    bumped = re.sub(r"\|\d+ skills\|", "|9 skills|", block).replace("[pyforge-mason v0.1.0]", "[pyforge-mason v0.2.0]")
    bumped += "|\n|[pyforge-ninth v0.1.0]|root: .agents/skills/pyforge-ninth/\n"
    assert skf_block_violations(bumped) == []
    dropped = MASON_SKF_ENTRY_RE.sub("|[elsewhere v0.1.0]|root: .agents/skills/elsewhere/", block)
    assert skf_block_violations(dropped) == [
        "SKF block has no '|[pyforge-mason v…]|root: .agents/skills/pyforge-mason/' entry"
    ]


NOTES_MD = "docs/reference/agent-instruction-notes.md"
SKF_NOTES_SECTION_RE = re.compile(r"^### SKF skills block\b.*?(?=^#{2,3} |\Z)", re.MULTILINE | re.DOTALL)


def notes_name_mason_as_skf_skill(text: str) -> bool:
    match = SKF_NOTES_SECTION_RE.search(text)
    return match is not None and "`pyforge-mason`" in match.group(0)


def test_agent_instruction_notes_name_pyforge_mason_as_an_skf_skill():
    """Story 19.6 (CAP-29): the old 'delete the no-pyforge-mason sentence' clause, as a positive check."""
    text = (_repo_root() / NOTES_MD).read_text(encoding="utf-8")
    assert notes_name_mason_as_skf_skill(text), f"{NOTES_MD} § SKF skills block must name `pyforge-mason`"
    assert not notes_name_mason_as_skf_skill(text.replace("`pyforge-mason`", "the station skill"))


#: Commits that edit mason's source and the platform in one commit but are not mason stories, each with its
#: reason (operator ruling 2026-11-29, PR #2460). Only this test skips them; never name a mason story here.
_NOT_MASON_STORIES = {
    "54de38fab4": "deferral burn-down 'clear the red preflight lanes': every station's lane repairs in one commit",
    "ce17df0200": "deferral burn-down 'the last eleven quick fixes': steward platform tests beside mason fixes",
    "dd2a779081": "canonical follow-up pixi 0.87.0 bump: registered pin sites include platform Containerfiles beside mason's engine range",
}


def test_does_not_mint_01_portal_mcp_or_persona():
    root = _repo_root()
    skills = root / ".agents" / "skills"
    for name in WORK_CLASS_01_PERSONAS:
        assert not (skills / name).exists()
    named = [
        hit
        for hit in _mason_commits_touching(
            "src/shared/packages/django-mason",
            "src/platform",
            code_only=True,
        )
        if hit.split(" ", 1)[0] not in _NOT_MASON_STORIES
    ]
    assert not named, f"11.1 must not mint 01 portal/MCP/persona or edit platform: {named}"


# Steward Story 165.13's citation rewrite (`edef7ec09d`) changed capability citations in the comments and docstrings of
# `src/platform` in one commit with mason's source, and this guard read that commit as mason Story 11.1 editing the
# platform. The guard's rule is that a mason story mints no 01 portal, MCP or persona and edits no platform code, so it
# judges what a commit changes of a file's code, never of its comments and docstrings.
_PLANTED_MASON_SRC = "src/shared/packages/pyforge-mason/src/pyforge/mason/planted.py"
_PLANTED_PLATFORM_PY = "src/platform/config/planted.py"
_PLANTED_PLATFORM_YAML = "src/platform/deploy/planted.yaml"
_PLANTED_PORTAL = "src/shared/packages/django-mason/portal.py"
_PLANTED_PATHS = ("src/shared/packages/django-mason", "src/platform")


def _planted_git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def _planted_commit(repo: Path, files: dict[str, str], subject: str) -> str:
    for rel, text in files.items():
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8")
    _planted_git(repo, "add", "-A")
    _planted_git(repo, "commit", "-q", "-m", subject)
    return _planted_git(repo, "rev-parse", "HEAD")[:10]


@pytest.fixture
def planted_branch(tmp_path: Path) -> Path:
    """A repository whose ``origin/main`` is a base holding mason's source, two platform files and a portal file;
    ``HEAD`` is the same commit, so each test adds the commits it judges."""
    base = {
        _PLANTED_MASON_SRC: "# pap:CAP-2\nVALUE = 1\n",
        _PLANTED_PLATFORM_PY: '"""Langflow (pap:CAP-2)."""\n# pap:CAP-3\nVALUE = 1\n',
        _PLANTED_PLATFORM_YAML: "# fnd:CAP-12\nkey: value\n",
        _PLANTED_PORTAL: '"""The portal."""\nVALUE = 1\n',
    }
    _planted_git(tmp_path, "init", "-q", "-b", "main")
    sha = _planted_commit(tmp_path, base, "base")
    _planted_git(tmp_path, "update-ref", "refs/remotes/origin/main", sha)
    return tmp_path


def _planted_judged(repo: Path) -> list[str]:
    return _mason_commits_touching(*_PLANTED_PATHS, root=repo, code_only=True)


def test_a_citation_only_rewrite_is_not_a_mason_story_editing_the_platform(planted_branch: Path):
    rewrite = _planted_commit(
        planted_branch,
        {
            _PLANTED_MASON_SRC: "# PLTFRM-CAP-2\nVALUE = 1\n",
            _PLANTED_PLATFORM_PY: '"""Langflow (PLTFRM-CAP-2)."""\n# PLTFRM-CAP-3\nVALUE = 1\n',
            _PLANTED_PLATFORM_YAML: "# CUTOVR-CAP-12\nkey: value\n",
            _PLANTED_PORTAL: '"""The portal (PLTFRM-CAP-2)."""\nVALUE = 1\n',
        },
        "citation rewrite",
    )
    assert _mason_commits_touching(*_PLANTED_PATHS, root=planted_branch) != [], (
        "the commit reads as a mason story editing the platform when every changed line counts"
    )
    assert _planted_judged(planted_branch) == [], f"{rewrite} changes only comments and docstrings"


@pytest.mark.parametrize(
    ("rel", "text"),
    [
        (_PLANTED_PLATFORM_PY, '"""Langflow (pap:CAP-2)."""\n# pap:CAP-3\nVALUE = 2\n'),
        (
            _PLANTED_PLATFORM_PY,
            '"""Langflow (pap:CAP-2)."""\n# pap:CAP-3\nVALUE = 1\n\n\ndef serve_mcp():\n    return 1\n',
        ),
        (_PLANTED_PLATFORM_YAML, "# fnd:CAP-12\nkey: value\nmcp: enabled\n"),
        (_PLANTED_PORTAL, '"""The portal."""\nVALUE = 1\n\n\nclass PortalView:\n    pass\n'),
        ("src/platform/config/portal_mcp.py", "def serve():\n    return 1\n"),
    ],
    ids=["changed-value", "added-def", "added-yaml-key", "added-portal-class", "new-platform-file"],
)
def test_a_commit_that_wires_a_portal_mcp_or_platform_file_is_named(planted_branch: Path, rel: str, text: str):
    wiring = _planted_commit(
        planted_branch,
        {_PLANTED_MASON_SRC: "# pap:CAP-2\nVALUE = 2\n", rel: text},
        "wire the portal",
    )
    assert _planted_judged(planted_branch) == [f"{wiring} {rel}"]


def test_a_rewrite_that_also_wires_a_file_names_only_the_wired_file(planted_branch: Path):
    mixed = _planted_commit(
        planted_branch,
        {
            _PLANTED_MASON_SRC: "# PLTFRM-CAP-2\nVALUE = 1\n",
            _PLANTED_PLATFORM_PY: '"""Langflow (PLTFRM-CAP-2)."""\n# PLTFRM-CAP-3\nVALUE = 1\n',
            _PLANTED_PORTAL: '"""The portal."""\nVALUE = 1\n\n\ndef mount():\n    return 1\n',
        },
        "rewrite and wire",
    )
    assert _planted_judged(planted_branch) == [f"{mixed} {_PLANTED_PORTAL}"]


def test_a_deleted_platform_file_is_named(planted_branch: Path):
    (planted_branch / _PLANTED_PLATFORM_PY).unlink()
    (planted_branch / _PLANTED_MASON_SRC).write_text("VALUE = 2\n", encoding="utf-8")
    _planted_git(planted_branch, "add", "-A")
    _planted_git(planted_branch, "commit", "-q", "-m", "remove a platform file")
    sha = _planted_git(planted_branch, "rev-parse", "HEAD")[:10]
    assert _planted_judged(planted_branch) == [f"{sha} {_PLANTED_PLATFORM_PY}"]


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"


# Steward Story 165.6: the persona's activation is v7's. The customization call passes `--project-root` and the
# configuration is loaded through `_bmad/scripts/resolve_config.py`, the form v7's installed personas use
# (`.agents/skills/bmad-agent-pm/SKILL.md`); no v6 module `config.yaml` (removed by steward Story 164.2) is named.
_V7_CUSTOMIZATION_CALL = (
    '_bmad/scripts/resolve_customization.py" --skill "{skill-root}" --project-root "{project-root}" --key agent'
)
_V7_CONFIG_CALL = '_bmad/scripts/resolve_config.py" --project-root "{project-root}"'
_V6_MODULE_CONFIG = re.compile(r"_bmad/[\w-]+/config\.yaml")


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
