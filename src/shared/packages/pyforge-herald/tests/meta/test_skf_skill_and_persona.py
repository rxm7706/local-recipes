"""Story 17.1: station-owned SKF skill + CAP-16 persona gates."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION = "herald"
SKILL_NAME = f"pyforge-{STATION}"
PERSONA = f"bmad-agent-{STATION}"
CONTENT_SKILL_MD = f".agents/skills/{SKILL_NAME}/active/{SKILL_NAME}/SKILL.md"
ALLOWED_KINDS = frozenset({"consult_content_skill", "grammar", "mcp"})
FREELANCE_KINDS = frozenset({"filesystem", "fs", "http", "adhoc_http"})
MCP_PATH = f"/stations/{STATION}/mcp"
GOLDEN = "herald-deck-sync-all-e2e.json"


class PersonaContractError(AssertionError):
    """Transcript or skill violates CAP-16."""


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _skill_package(root: Path) -> Path:
    active = (root / ".agents" / "skills" / SKILL_NAME / "active").resolve()
    return active / SKILL_NAME


def _skill_texts(pkg: Path) -> dict[str, str]:
    """SKILL.md and every references/*.md of one compiled skill package, by path inside the package."""
    texts = {"SKILL.md": (pkg / "SKILL.md").read_text(encoding="utf-8")}
    for ref in sorted((pkg / "references").glob("*.md")):
        texts[f"references/{ref.name}"] = ref.read_text(encoding="utf-8")
    return texts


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
        root / "_bmad" / "skf" / "scripts" / "skf-preflight.py",
        root / ".agents" / "skills" / "skf-create-skill" / "SKILL.md",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-extract-public-api.py",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-frontmatter.py",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-output.py",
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

    brief = root / ".agents" / "skills" / SKILL_NAME / "skill-brief.yaml"
    assert brief.is_file()
    assert f"src/shared/packages/pyforge-{STATION}" in brief.read_text(encoding="utf-8")

    body = skill_md.read_text(encoding="utf-8")
    assert "herald deck sync-all" in body
    assert "herald deck qa" in body
    assert "pyforge herald" in body
    # HERALD-CAP-4 retired 2026-11-28 (herald Story 67.3): the skill teaches no Design verb.
    for verb in ("seed", "pull", "push", "watch", "status"):
        assert f"herald deck {verb}" not in body, verb


_BRIEF_VERSION = re.compile(r"(?m)^version:\s*(?P<version>\S+)\s*$")
_AGENTS_SKF_ROW = re.compile(rf"\[{re.escape(SKILL_NAME)} v(?P<version>[^\]\s]+)\]")
_VERSION_HOMES = {
    "active": "the `active` link",
    "brief": "skill-brief.yaml `version`",
    "manifest": "the export manifest's `active_version`",
    "row": "the AGENTS.md SKF row",
}


def _version_homes(root: Path) -> dict[str, str]:
    """The version each of the skill's four homes names: the ``active`` link, the brief, the export manifest and the
    SKF row of ``AGENTS.md``."""
    skills = root / ".agents" / "skills"
    brief = _BRIEF_VERSION.search((skills / SKILL_NAME / "skill-brief.yaml").read_text(encoding="utf-8"))
    row = _AGENTS_SKF_ROW.search((root / "AGENTS.md").read_text(encoding="utf-8"))
    manifest = json.loads((skills / ".export-manifest.json").read_text(encoding="utf-8"))
    return {
        "active": os.readlink(skills / SKILL_NAME / "active"),
        "brief": brief["version"] if brief else "<none>",
        "manifest": manifest["exports"][SKILL_NAME]["active_version"],
        "row": row["version"] if row else "<none>",
    }


def _version_disagreements(homes: dict[str, str]) -> list[str]:
    """One line per home when the four do not name one version, none when they do."""
    if len(set(homes.values())) == 1:
        return []
    return [f"{_VERSION_HOMES[home]}: {version}" for home, version in homes.items()]


def _planted_skill_root(tmp_path: Path, **versions: str) -> Path:
    named = {"active": "0.1.11", "brief": "0.1.11", "manifest": "0.1.11", "row": "0.1.11"} | versions
    skills = tmp_path / ".agents" / "skills"
    (skills / SKILL_NAME).mkdir(parents=True)
    (skills / SKILL_NAME / "active").symlink_to(named["active"])
    (skills / SKILL_NAME / "skill-brief.yaml").write_text(
        f"name: {SKILL_NAME}\nversion: {named['brief']}\n", encoding="utf-8"
    )
    (skills / ".export-manifest.json").write_text(
        json.dumps({"exports": {SKILL_NAME: {"active_version": named["manifest"]}}}), encoding="utf-8"
    )
    (tmp_path / "AGENTS.md").write_text(f"|[{SKILL_NAME} v{named['row']}]|root: the harness link\n", encoding="utf-8")
    return tmp_path


def test_the_skills_four_version_homes_name_one_version():
    """DW-herald-74-7-2: with ``active`` put back on 0.1.10 only the two tests of Story 74.7 failed; the four homes of
    the skill's version must agree: the ``active`` link, the brief, the export manifest and the AGENTS.md SKF row."""
    assert _version_disagreements(_version_homes(_repo_root())) == []


def test_four_version_homes_that_name_one_version_agree(tmp_path):
    assert _version_disagreements(_version_homes(_planted_skill_root(tmp_path))) == []


@pytest.mark.parametrize("home", ["active", "brief", "manifest", "row"])
def test_a_version_home_that_names_another_version_is_found(tmp_path, home):
    homes = _version_homes(_planted_skill_root(tmp_path, **{home: "0.1.10"}))
    assert _version_disagreements(homes) == [
        f"{_VERSION_HOMES[name]}: {'0.1.10' if name == home else '0.1.11'}" for name in _VERSION_HOMES
    ]


_AST_ANCHOR = re.compile(r"\[AST:(?P<path>[^\]:]+):L(?P<line>\d+)(?:-L\d+)?\]")
_DEF_OR_CLASS = re.compile(r"\s*(?:async\s+def|def|class)\s")


def _anchor_offenders(texts: dict[str, str], source_root: Path) -> list[str]:
    """Each [AST:path:Ln] anchor, in SKILL.md or a references/*.md file, that does not land on a def or class."""
    off = []
    for name, text in texts.items():
        for anchor in _AST_ANCHOR.finditer(text):
            rel, line = anchor["path"], int(anchor["line"])
            path = source_root / rel
            if not path.is_file():
                off.append(f"{name}: {anchor[0]}: {rel} is not a file under {source_root}")
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            if not 1 <= line <= len(lines) or not _DEF_OR_CLASS.match(lines[line - 1]):
                found = lines[line - 1].strip() if 1 <= line <= len(lines) else "<out of range>"
                off.append(f"{name}: {anchor[0]}: {found!r}")
    return off


def test_ast_anchors_land_on_a_def_or_class():
    """EGM sample S59: every [AST:path:Ln] anchor in SKILL.md and its references names a line that opens a def or class."""
    root = _repo_root()
    source_root = root / "src" / "shared" / "packages" / f"pyforge-{STATION}"
    texts = _skill_texts(_skill_package(root))
    assert _AST_ANCHOR.search(texts["SKILL.md"]), "SKILL.md carries no [AST:...] anchor"
    off = _anchor_offenders(texts, source_root)
    assert not off, "AST anchors that do not land on a def or class:\n" + "\n".join(off)


def test_ast_anchor_check_reads_the_references(tmp_path):
    """Story 74.7: the detail moved to references/ keeps its anchors checked; an anchor off a def there is found."""
    source_root = tmp_path / "src"
    (source_root / "pkg").mkdir(parents=True)
    (source_root / "pkg" / "mod.py").write_text('"""doc"""\n\n\ndef real():\n    return 1\n', encoding="utf-8")
    texts = {
        "SKILL.md": "`real` [AST:pkg/mod.py:L4]\n",
        "references/full-api-reference.md": "`real` [AST:pkg/mod.py:L1]\n",
    }
    off = _anchor_offenders(texts, source_root)
    assert len(off) == 1, off
    assert off[0].startswith("references/full-api-reference.md: [AST:pkg/mod.py:L1]"), off
    assert _anchor_offenders({"SKILL.md": texts["SKILL.md"]}, source_root) == []


# Story 74.7 (HERALD-CAP-62): the compiled skill passes the operator's skill-check, which reports
# body.max_lines at 500 (an error) and body.max_tokens at 5000 (a warning); the detail lives in references/.
_FRONTMATTER = re.compile(r"\A---\n.*?\n---\n(?P<body>.*)\Z", re.DOTALL)
SKILL_CHECK_MAX_BODY_LINES = 500
SKILL_CHECK_MAX_BODY_TOKENS = 5000
_REFERENCE_LINK = re.compile(r"\]\((?P<path>references/[^)#\s]+)(?:#[^)\s]*)?\)")


def _body_size(skill_md: str) -> tuple[int, int]:
    """Lines and tokens of the body after the frontmatter, counted as skill-check counts them."""
    match = _FRONTMATTER.match(skill_md)
    assert match, "SKILL.md has no frontmatter"
    body = match["body"]
    return len(body.split("\n")), len([word for word in re.split(r"\s+", body) if word])


def _reference_link_offenders(texts: dict[str, str]) -> list[str]:
    """References the body does not link, and body links that name no references/*.md file."""
    body = texts["SKILL.md"]
    linked = {match["path"] for match in _REFERENCE_LINK.finditer(body)}
    off = [f"{name} is not linked from the body" for name in texts if name != "SKILL.md" and name not in linked]
    off += [f"{path} is linked from the body and is not a file" for path in sorted(linked) if path not in texts]
    return off


def test_skill_body_fits_skill_check_limits():
    pkg = _skill_package(_repo_root())
    lines, tokens = _body_size((pkg / "SKILL.md").read_text(encoding="utf-8"))
    assert lines <= SKILL_CHECK_MAX_BODY_LINES, f"body.max_lines: {lines} > {SKILL_CHECK_MAX_BODY_LINES}"
    assert tokens <= SKILL_CHECK_MAX_BODY_TOKENS, f"body.max_tokens: {tokens} > {SKILL_CHECK_MAX_BODY_TOKENS}"


def test_body_size_counts_lines_and_whitespace_split_tokens():
    lines, tokens = _body_size("---\nname: x\n---\n" + "one two\n" * 600)
    assert (lines, tokens) == (601, 1200)


def test_every_reference_is_linked_from_the_body():
    texts = _skill_texts(_skill_package(_repo_root()))
    assert len(texts) > 1, "the body fits only because the detail moved to references/*.md: none is there"
    assert not _reference_link_offenders(texts)


def test_a_reference_the_body_does_not_link_is_found():
    texts = {
        "SKILL.md": "See [the verbs](references/verbs.md) and [gone](references/gone.md#top).\n",
        "references/verbs.md": "x\n",
        "references/orphan.md": "y\n",
    }
    assert _reference_link_offenders(texts) == [
        "references/orphan.md is not linked from the body",
        "references/gone.md is linked from the body and is not a file",
    ]


def test_skf_validators_pass():
    root = _repo_root()
    pkg = _skill_package(root)
    skill_md = pkg / "SKILL.md"
    fm = subprocess.run(
        [
            "uv",
            "run",
            str(root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-frontmatter.py"),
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
            str(root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-output.py"),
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
                    str(root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-rebuild-managed-sections.py"),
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
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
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
