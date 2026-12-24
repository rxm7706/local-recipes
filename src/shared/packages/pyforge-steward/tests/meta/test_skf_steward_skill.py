"""Story 33.1: SKF domain skill compiled from the steward station package."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import (
    cfe_surface,
    changed_paths_since,
    pyforge_import_offenders,
    unsanctioned_commits,
)

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Steward Story 165.10: every skill path here names the one real tree, `.agents/skills/` (steward Story 164.9); the
# harness folders hold only links to it.

STATION = "steward"
SKILL_NAME = f"pyforge-{STATION}"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/skills)")


def _skill_package(root: Path) -> Path:
    active = (root / ".agents" / "skills" / SKILL_NAME / "active").resolve()
    return active / SKILL_NAME


def test_skf_compile_path_is_present():
    root = _repo_root()
    required = [
        root / "_bmad" / "skf" / "scripts" / "skf-preflight.py",
        root / ".agents" / "skills" / "skf-create-skill" / "SKILL.md",
        root / ".agents" / "skills" / "skf-export-skill" / "SKILL.md",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-extract-public-api.py",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-frontmatter.py",
        root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-output.py",
    ]
    missing = [str(p.relative_to(root)) for p in required if not p.is_file()]
    assert not missing, f"SKF compile path removed: {missing}"


def test_compiled_skill_is_agentskills_compliant_with_provenance():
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

    fm = subprocess.run(
        [
            sys.executable,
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
    body = skill_md.read_text(encoding="utf-8")
    assert "steward keys" in body
    assert "steward provision" in body
    assert "pyforge steward" in body


def test_the_brief_names_its_contract_where_the_store_holds_it():
    """Steward Story 165.10: each `doc_urls` entry of the brief names a file this checkout holds -- the contract in
    steward's initiative after the move, never its v6 path -- so the next rebuild reads it."""
    root = _repo_root()
    brief = (root / ".agents" / "skills" / SKILL_NAME / "skill-brief.yaml").read_text(encoding="utf-8")
    urls = re.findall(r"(?m)^\s*-\s*url:\s*(\S+)\s*$", brief)
    assert urls, "the brief names no doc_urls entry"
    missing = [url for url in urls if not (root / url).is_file()]
    assert missing == [], f"the brief names a doc that is not in this checkout: {missing}"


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


def test_context_files_not_hand_edited():
    """Wave A prefers skip export; CLAUDE.md/AGENTS.md must not be hand-edited.

    Matches the sibling `test_skf_domain_skills.py`'s already-loosened form: the
    SKF managed-section well-formedness check is the real invariant (a flat
    zero-diff-vs-origin/main ban predates the SKF-export shift and also blocks
    a legitimate `bmad-project-context adopt`/`audit` content migration, e.g.
    Story 30.2, 2026-09-06).
    """
    root = _repo_root()
    for name in ("CLAUDE.md", "AGENTS.md"):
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


def test_cfe_guard_reads_the_one_cfe_surface_owner():
    """Story 83.24: steward guard uses ``pyforge.testing_kit.cfe_surface``."""
    source = Path(__file__).read_text(encoding="utf-8")
    assert "cfe_surface.CFE_GIT_PATHSPECS" in source
    assert "cfe_surface.CFE_CHANGELOG_PATH" in source


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()
    skill = (cfe / "SKILL.md").read_text(encoding="utf-8")
    assert "conda-forge" in skill.lower()
    # Sanctioned Rule-2 retro -- subject starts `retro:` AND the CFE CHANGELOG
    # moves in the same commit, the fleet rule
    # `scripts/mason_cfe_surface_check.py` enforces for mason. A station story
    # never touches the surface; a fleet hygiene branch may carry the one
    # sanctioned retro (2026-09-04, PR #1043).
    bad = unsanctioned_commits(
        root,
        pathspec=cfe_surface.CFE_GIT_PATHSPECS,
        changelog_path=cfe_surface.CFE_CHANGELOG_PATH,
    )
    assert not bad, (
        "conda-forge-expert must not be replaced in this story -- only a sanctioned "
        f"`retro:` commit that moves its CHANGELOG may touch it: {bad}"
    )


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(
        root,
        base="origin/main...HEAD",
        require="origin/main",
        pathspec="src/platform",
        include_untracked=True,
    )
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"


def test_wave_b_portal_slice_is_owned_by_33_2():
    """33.1 must not own the portal slice; 33.2's suite gates django-steward."""
    root = _repo_root()
    views = root / "src/shared/packages/django-steward/src/django_steward_portal/views.py"
    assert views.is_file()
    text = views.read_text(encoding="utf-8")
    assert "PortalClient" in text
    assert "provision_list" in text


def test_the_skill_describes_setup_with_the_step_it_runs():
    """Review of Story 168.1, L4: the skill's verb table says what ``steward setup`` does, now including the clone's
    untracked ``.mcp.json``; the edit moves no line, so no citation of the skill moves with it."""
    skill = (_skill_package(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    row = next(line for line in skill.splitlines() if line.startswith("| `setup` |"))
    assert ".mcp.json" in row, row


def test_the_skill_describes_the_machine_baseline_on_setup_and_on_session_check():
    """Story 168.2 (STEWRD-CAP-203): the skill's verb table names the baseline setup installs and the three rows the
    session check reports; the edit moves no line of the skill's own text that a citation holds."""
    skill = (_skill_package(_repo_root()) / "SKILL.md").read_text(encoding="utf-8")
    lines = skill.splitlines()
    setup = next(line for line in lines if line.startswith("| `setup` |"))
    session = next(line for line in lines if line.startswith("| `session` |"))
    assert "pyforge.steward.machine_baseline" in setup and "--dry-run" in setup, setup
    assert "machine-allows" in session and "machine-guards" in session and "machine-only-denials" in session, session
    assert "steward setup [--json] [--url URL] [--dest PATH] [--env NAME] [--dry-run]" in skill
