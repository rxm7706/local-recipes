"""Story 18.1 — SKF domain skill compiled from pyforge-doctor (CAP-15)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import pytest
from pyforge.testing_kit import changed_paths_since, pyforge_import_offenders

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

STATION = "doctor"
SKILL_NAME = f"pyforge-{STATION}"
# Doctor Story 83.12: every skill is a real folder under `.agents/skills/` (steward Story 164.9, operator ruling
# 2026-12-07 (bd)); `.claude/skills/` holds only links to it, so this module reads the real tree.
SKILLS_ROOT = ".agents/skills"


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / SKILLS_ROOT).is_dir():
            return candidate
    raise AssertionError(f"could not locate repo root (pixi.toml + {SKILLS_ROOT})")


def _skill_package(root: Path) -> Path:
    active = (root / SKILLS_ROOT / SKILL_NAME / "active").resolve()
    return active / SKILL_NAME


def test_skf_compile_path_is_present():
    root = _repo_root()
    required = [
        root / "_bmad" / "skf" / "scripts" / "skf-preflight.py",
        root / SKILLS_ROOT / "skf-create-skill" / "SKILL.md",
        root / SKILLS_ROOT / "skf-export-skill" / "SKILL.md",
        root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-extract-public-api.py",
        root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-validate-frontmatter.py",
        root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-validate-output.py",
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
        text = path.read_text(encoding="utf-8").splitlines()
        assert 1 <= line <= len(text), f"{src}:{line} out of range"
        # EGM sample S59: a line in range is not enough; the export must be named on it.
        name = entry["export_name"]
        assert name in text[line - 1], f"{src}:{line} does not name {name!r}: {text[line - 1].strip()!r}"

    brief = root / SKILLS_ROOT / SKILL_NAME / "skill-brief.yaml"
    assert brief.is_file()
    assert f"src/shared/packages/pyforge-{STATION}" in brief.read_text(encoding="utf-8")

    fm = subprocess.run(
        [
            sys.executable,
            str(root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-validate-frontmatter.py"),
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
            str(root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-validate-output.py"),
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
    assert "doctor check" in body
    assert "doctor monitor" in body
    assert "doctor diagnose" in body
    assert "pyforge doctor" in body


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


def test_findings_stay_advisory_not_a_second_pr_gate():
    root = _repo_root()
    skill = (_skill_package(root) / "SKILL.md").read_text(encoding="utf-8")
    lowered = skill.lower()
    assert "advisory" in lowered
    assert "second pr gate" in lowered or "competing pr" in lowered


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
                    str(root / SKILLS_ROOT / "bmod-skf" / "scripts" / "skf-rebuild-managed-sections.py"),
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
    cfe = root / SKILLS_ROOT / "conda-forge-expert"
    assert (cfe / "SKILL.md").is_file()
    assert not (cfe / "metadata.json").exists()
    assert not (cfe / "active").exists()
    skill = (cfe / "SKILL.md").read_text(encoding="utf-8")
    assert "conda-forge" in skill.lower()


def test_story_does_not_add_pyforge_under_src_platform():
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
