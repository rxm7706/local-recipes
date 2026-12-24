"""FR-37 / canopy AD-17: SKF domain skill compiled from a station package."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Steward Story 165.10: every skill path here names the one real tree, `.agents/skills/` (steward Story 164.9); the
# harness folders hold only links to it.

PROOF_STATION = "scribe"
SKILL_NAME = f"pyforge-{PROOF_STATION}"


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
    """Removing SKF create-skill / helpers must fail this suite (AD-17)."""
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


def test_proof_station_had_no_skill_is_scribe_not_atlas():
    """FR-37: demonstrate on a station that has no skill today — not atlas's existing one."""
    root = _repo_root()
    assert (_repo_root() / "src" / "shared" / "packages" / f"pyforge-{PROOF_STATION}").is_dir()
    assert _skill_package(root).is_dir()
    atlas_legacy = root / ".agents" / "skills" / "cf-atlas-legacy"
    assert atlas_legacy.is_dir()
    assert SKILL_NAME != "cf-atlas-legacy"
    # No SKF flat package for atlas: the path is absent, or it is scribe Story 43.3's depth-1 link to the
    # SKILL.md behind atlas's `active` link. A regular file, or a link that resolves elsewhere, is a flat package.
    flat = root / ".agents" / "skills" / "pyforge-atlas" / "SKILL.md"
    active = root / ".agents" / "skills" / "pyforge-atlas" / "active" / "pyforge-atlas" / "SKILL.md"
    if flat.is_symlink():
        assert os.path.realpath(flat) == os.path.realpath(active), (
            f"{flat.relative_to(root)} is a link that resolves to {os.path.realpath(flat)}, not atlas's active SKILL.md"
        )
    else:
        assert not flat.exists(), f"{flat.relative_to(root)} is an SKF flat package for atlas, not a depth-1 link"


def test_compiled_skill_is_agentskills_compliant_with_provenance():
    root = _repo_root()
    pkg = _skill_package(root)
    skill_md = pkg / "SKILL.md"
    provenance = json.loads((pkg / "provenance-map.json").read_text(encoding="utf-8"))
    meta = json.loads((pkg / "metadata.json").read_text(encoding="utf-8"))

    assert meta["generated_by"] == "create-skill"
    assert meta["name"] == SKILL_NAME
    assert meta["source_repo"].endswith(f"pyforge-{PROOF_STATION}")
    assert provenance["source_commit"]
    assert provenance["entries"], "provenance-map.json must pin at least one export"
    for entry in provenance["entries"]:
        src = entry["source_file"]
        assert f"pyforge-{PROOF_STATION}" in src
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
    assert f"src/shared/packages/pyforge-{PROOF_STATION}" in brief.read_text(encoding="utf-8")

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
    assert "scribe capture" in body
    assert "scribe graph compile" in body
    assert "scribe recall" in body


_AST_ANCHOR = re.compile(r"\[AST:(?P<path>[^\]:]+):L(?P<line>\d+)(?:-L\d+)?\]")
_DEF_OR_CLASS = re.compile(r"\s*(?:async\s+def|def|class)\s")


def test_ast_anchors_land_on_a_def_or_class():
    """EGM sample S59: every [AST:path:Ln] anchor in SKILL.md names a line that opens a def or class."""
    root = _repo_root()
    source_root = root / "src" / "shared" / "packages" / f"pyforge-{PROOF_STATION}"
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
    """skf-export-skill is the only allowed writer; this story skipped export."""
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


def test_conda_forge_expert_not_replaced():
    root = _repo_root()
    cfe = root / ".agents" / "skills" / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    # Not an SKF version-nested station skill.
    assert not (cfe / "active").exists()
    skill = (cfe / "SKILL.md").read_text(encoding="utf-8")
    assert "conda-forge" in skill.lower()


def test_story_does_not_add_pyforge_under_src_platform():
    """Host import boundary: this story must not write pyforge.* into src/platform/.

    Pre-existing ingest modules on main may already import pyforge; they are
    out of this write-set. Any platform path in *this* diff is scanned.
    """
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"


def test_every_station_brief_passes_the_brief_validator_and_names_its_active_version():
    """Story 100.11: a station brief the installed Skill Forge refuses halts that station's next rebuild.

    ``skf-create-skill`` validates a brief when it loads it. A brief's ``version`` is the version of its skill's
    active package, and it sets no ``target_version``: the validator requires the two equal, and a stale target
    would name the version to build.
    """
    root = _repo_root()
    validator = root / ".agents" / "skills" / "bmod-skf" / "scripts" / "skf-validate-brief-schema.py"
    assert validator.is_file(), validator
    briefs = sorted((root / ".agents" / "skills").glob("pyforge-*/skill-brief.yaml"))
    assert len(briefs) == 8, [str(brief) for brief in briefs]
    refused: dict[str, str] = {}
    for brief in briefs:
        name = brief.parent.name
        done = subprocess.run(
            [sys.executable, str(validator), str(brief)],
            check=False,
            capture_output=True,
            text=True,
        )
        if done.returncode != 0:
            refused[name] = (done.stdout or done.stderr)[:300]
            continue
        metadata = (brief.parent / "active").resolve() / name / "metadata.json"
        active = json.loads(metadata.read_text(encoding="utf-8"))["version"]
        text = brief.read_text(encoding="utf-8")
        if not re.search(rf"^version: {re.escape(active)}$", text, re.MULTILINE):
            refused[name] = f"set the brief's `version:` to its active package's version, {active} (Story 100.11)"
        elif re.search(r"^target_version:", text, re.MULTILINE):
            refused[name] = "remove the brief's `target_version:` line: the validator needs it equal to `version`"
    assert not refused, refused
