"""Story 17.1: station-owned SKF skill + CAP-16 persona gates."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 52.1 (spec-pyforge-steward:CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION = "herald"
SKILL_NAME = f"pyforge-{STATION}"
PERSONA = f"bmad-agent-{STATION}"
CONTENT_SKILL_MD = f".claude/skills/{SKILL_NAME}/active/{SKILL_NAME}/SKILL.md"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"
GOLDEN = "herald-deck-sync-all-e2e.json"


class PersonaContractError(AssertionError):
    """Transcript or skill violates CAP-16."""


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude/skills)")


def _skill_package(root: Path) -> Path:
    active = (root / ".claude" / "skills" / SKILL_NAME / "active").resolve()
    return active / SKILL_NAME


def _persona_dir(root: Path) -> Path:
    return root / ".claude" / "skills" / PERSONA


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
            if event.get("skill") != SKILL_NAME:
                raise PersonaContractError("consult must name the CAP-15 content skill")
            path = str(event.get("path") or "").replace("\\", "/")
            if CONTENT_SKILL_MD not in path and not path.endswith(f"{SKILL_NAME}/SKILL.md"):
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


def test_skf_compile_path_is_present():
    root = _repo_root()
    required = [
        root / "_bmad" / "skf" / "skf-create-skill" / "SKILL.md",
        root / ".claude" / "skills" / "skf-create-skill" / "SKILL.md",
        root / ".claude" / "skills" / "shared" / "scripts" / "skf-extract-public-api.py",
        root / ".claude" / "skills" / "shared" / "scripts" / "skf-validate-frontmatter.py",
        root / ".claude" / "skills" / "shared" / "scripts" / "skf-validate-output.py",
    ]
    missing = [str(p.relative_to(root)) for p in required if not p.is_file()]
    assert not missing, f"SKF compile path removed: {missing}"


def test_compiled_skill_exists_with_provenance():
    root = _repo_root()
    pkg = _skill_package(root)
    skill_md = pkg / "SKILL.md"
    provenance = json.loads((pkg / "provenance-map.json").read_text(encoding="utf-8"))
    meta = json.loads((pkg / "metadata.json").read_text(encoding="utf-8"))

    assert meta["generated_by"] == "create-skill"
    assert meta["name"] == SKILL_NAME
    assert meta["source_repo"].endswith(f"pyforge-{STATION}")
    assert provenance["source_commit"]
    assert provenance["entries"], "provenance-map.json must pin at least one export"
    for entry in provenance["entries"]:
        src = entry["source_file"]
        assert f"pyforge-{STATION}" in src
        line = int(entry["source_line"])
        path = root / src
        assert path.is_file(), src
        assert line >= 1
        text = path.read_text(encoding="utf-8").splitlines()
        assert line <= len(text), f"{src}:{line} out of range"
        # EGM sample S59: a line in range is not enough; the export must be named on it.
        name = entry["export_name"]
        assert name in text[line - 1], f"{src}:{line} does not name {name!r}: {text[line - 1].strip()!r}"

    brief = root / ".claude" / "skills" / SKILL_NAME / "skill-brief.yaml"
    assert brief.is_file()
    assert f"src/shared/packages/pyforge-{STATION}" in brief.read_text(encoding="utf-8")

    body = skill_md.read_text(encoding="utf-8")
    assert "herald deck sync-all" in body
    assert "herald deck qa" in body
    assert "pyforge herald" in body
    # spec-pyforge-herald CAP-4 retired 2026-11-28 (herald Story 67.3): the skill teaches no Design verb.
    for verb in ("seed", "pull", "push", "watch", "status"):
        assert f"herald deck {verb}" not in body, verb


_AST_ANCHOR = re.compile(r"\[AST:(?P<path>[^\]:]+):L(?P<line>\d+)(?:-L\d+)?\]")
_DEF_OR_CLASS = re.compile(r"\s*(?:async\s+def|def|class)\s")


def test_ast_anchors_land_on_a_def_or_class():
    """EGM sample S59: every [AST:path:Ln] anchor in SKILL.md names a line that opens a def or class."""
    root = _repo_root()
    source_root = root / "src" / "shared" / "packages" / f"pyforge-{STATION}"
    body = (_skill_package(root) / "SKILL.md").read_text(encoding="utf-8")
    anchors = list(_AST_ANCHOR.finditer(body))
    assert anchors, "SKILL.md carries no [AST:...] anchor"
    off = []
    for anchor in anchors:
        rel, line = anchor["path"], int(anchor["line"])
        path = source_root / rel
        if not path.is_file():
            off.append(f"{anchor[0]}: {rel} is not a file under {source_root.relative_to(root)}")
            continue
        text = path.read_text(encoding="utf-8").splitlines()
        if not 1 <= line <= len(text) or not _DEF_OR_CLASS.match(text[line - 1]):
            found = text[line - 1].strip() if 1 <= line <= len(text) else "<out of range>"
            off.append(f"{anchor[0]}: {found!r}")
    assert not off, "AST anchors that do not land on a def or class:\n" + "\n".join(off)


def test_skf_validators_pass():
    root = _repo_root()
    pkg = _skill_package(root)
    skill_md = pkg / "SKILL.md"
    fm = subprocess.run(
        [
            "uv",
            "run",
            str(root / ".claude" / "skills" / "shared" / "scripts" / "skf-validate-frontmatter.py"),
            str(skill_md),
            "--skill-dir-name",
            SKILL_NAME,
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert fm.returncode == 0, fm.stdout + fm.stderr
    fm_payload = json.loads(fm.stdout)
    assert fm_payload["status"] in {"pass", "warn"}
    assert fm_payload["summary"]["high"] == 0

    out = subprocess.run(
        [
            sys.executable,
            str(root / ".claude" / "skills" / "shared" / "scripts" / "skf-validate-output.py"),
            str(pkg),
            "--generated-by",
            "create-skill",
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    payload = json.loads(out.stdout)
    high = payload["summary"]["by_severity"]["high"]
    assert high == 0, payload


def test_context_files_not_hand_edited():
    root = _repo_root()
    for name in ("CLAUDE.md", "AGENTS.md"):
        # skf-export-skill (3d745c2c31, 2026-08-26) made the SKF:BEGIN/END managed
        # section the legitimate, tool-generated content of these files — a flat
        # ban on the marker is stale. The invariant is "not hand-edited", checked
        # via the exporter's own well-formedness gate, not marker absence.
        result = json.loads(
            subprocess.check_output(
                [
                    sys.executable,
                    str(root / ".claude" / "skills" / "shared" / "scripts" / "skf-rebuild-managed-sections.py"),
                    str(root / name),
                    "check",
                ],
                text=True,
            )
        )
        if result["has_managed_section"]:
            assert result["markers_valid"], f"{name}: malformed SKF managed section"
        # A second managed marker, `bmad:context`, is the sanctioned surface for
        # content moved by `bmad-project-context adopt`/`audit` (Story 30.2,
        # 2026-09-06, D1). A well-formed bmad:context block is legitimate,
        # tool-mediated content the same way an SKF managed section is; the
        # unconditional "must not change" assertion this test used to carry is
        # retired in favor of checking both markers stay well-formed. CLAUDE.md
        # carries no bmad:context marker, so this check applies to AGENTS.md
        # only -- checking it against CLAUDE.md would be a vacuous 0==0 pass.
        if name == "AGENTS.md":
            text = (root / name).read_text(encoding="utf-8")
            opens = text.count("<!-- bmad:context -->")
            closes = text.count("<!-- /bmad:context -->")
            assert opens == closes, f"{name}: unbalanced bmad:context markers"
            assert opens <= 1, f"{name}: more than one bmad:context block"


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".claude" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()
    skill = (cfe / "SKILL.md").read_text(encoding="utf-8")
    assert "conda-forge" in skill.lower()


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
    events.append({"kind": "filesystem", "path": "presentations/pyforge-warden/project/index.html"})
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
            "skill": SKILL_NAME,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "grammar", "argv": ["herald", "deck", "qa", "pyforge-warden"]},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("bare herald binary was accepted as FR-13 grammar")


def test_mcp_get_is_not_the_service_face():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": SKILL_NAME,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "mcp", "method": "GET", "path": MCP_PATH},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("GET MCP was accepted as FR-11")


def test_mcp_other_station_is_not_herald_face():
    events = [
        {
            "kind": "consult_content_skill",
            "skill": SKILL_NAME,
            "path": CONTENT_SKILL_MD,
        },
        {"kind": "mcp", "method": "POST", "path": "/stations/scribe/mcp"},
    ]
    try:
        validate_transcript(events)
    except PersonaContractError:
        return
    raise AssertionError("scribe MCP was accepted as the herald face")


def test_live_persona_skill_forbids_filesystem_and_adhoc_http():
    root = _repo_root()
    skill = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert_skill_forbids_freelance(skill)
    assert SKILL_NAME in skill
    assert "pyforge herald" in skill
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
    assert "pyforge herald" in customize
    assert MCP_PATH in customize
    assert "bmad-build" not in customize


_DJANGO_HERALD_PREFIX = "src/shared/packages/django-herald/"
# Story 29.2 (CAP-54 FR-10.2): portal projection + refresh — not Wave B / Lane 1 CMS.
_DJANGO_HERALD_DECK_EXPORT_MARKERS = (
    "deck_export",
    "deck_twin",
    "deck_viewer",
    "refresh_deck_exports",
    "portal_runner",
    "django_herald_portal/models.py",
    "django_herald_portal/migrations/",
    "django_herald_portal/management/",
    "herald_portal/deck_list.html",
    "herald_portal/deck_view.html",
    "herald_portal/home.html",
    "django_herald_portal/views.py",
    "django_herald_portal/urls.py",
    "django_herald_portal/herald_guard.py",
    # Story 38.1 (lint clean): stale noqa removal only — not Wave B / CMS.
    "django_herald_portal/apps.py",
    "django_herald_portal/mcp_asgi.py",
    # steward Story 152.2 (with herald Story 67.3): the description drops the retired deck status — not Wave B / CMS.
    "django-herald/pyproject.toml",
)


def test_does_not_implement_wave_b_or_cms():
    root = _repo_root()
    changed = changed_paths_since(root)
    for line in changed:
        if "django-herald" not in line:
            continue
        if any(marker in line for marker in _DJANGO_HERALD_DECK_EXPORT_MARKERS):
            continue
        if line.startswith(_DJANGO_HERALD_PREFIX):
            raise AssertionError(f"django-herald change outside deck-export scope (Wave B/CMS): {line}")
    persona = (_persona_dir(root) / "SKILL.md").read_text(encoding="utf-8")
    assert "Lane 1 CMS stays steward" in persona


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
