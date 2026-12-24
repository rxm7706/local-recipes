"""Story 27.1: SKF domain skill compiled from the marshal station package."""

from __future__ import annotations

import importlib.util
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

# Story 116.2 (MARSHL-CAP-305): this module reads the repository outside this package, so it runs in
# the live-tree half; it finds the repository root when a test runs, never at import, so the module imports off
# the tree (the package half collects it before the marker deselects it).
pytestmark = pytest.mark.live_tree

STATION = "marshal"
SKILL_NAME = f"pyforge-{STATION}"

_ADDED_TEXT_PATH = Path(__file__).resolve().parents[1] / "_support" / "branch_added_text.py"
_ADDED_TEXT_MODULE = "pyforge_marshal_tests_support_branch_added_text"


def _added_text_since(root: Path) -> dict[str, str]:
    """The text the branch adds to each path, a moved file followed (``tests/_support/branch_added_text.py``).

    ``tests/_support`` is not a package on ``sys.path``; load the module by path, once per process."""
    module = sys.modules.get(_ADDED_TEXT_MODULE)
    if module is None:
        spec = importlib.util.spec_from_file_location(_ADDED_TEXT_MODULE, _ADDED_TEXT_PATH)
        assert spec is not None and spec.loader is not None, f"cannot load {_ADDED_TEXT_PATH}"
        module = importlib.util.module_from_spec(spec)
        sys.modules[_ADDED_TEXT_MODULE] = module
        spec.loader.exec_module(module)
    return module.added_text_since(root)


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


def test_compiled_skill_exists_with_provenance():
    root = _repo_root()
    assert (root / "src" / "shared" / "packages" / f"pyforge-{STATION}").is_dir()
    pkg = _skill_package(root)
    assert pkg.is_dir()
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


_AST_ANCHOR = re.compile(r"\[AST:(?P<path>[^\]:]+):L(?P<line>\d+)(?:-L\d+)?\]")
_DEF_OR_CLASS = re.compile(r"\s*(?:async\s+def|def|class)\s")


def ast_anchor_problems(text: str, source_root: Path) -> list[str]:
    """Each [AST:path:Ln] anchor of ``text`` whose file is not under ``source_root`` or whose line opens no def or class."""
    off = []
    for anchor in _AST_ANCHOR.finditer(text):
        rel, line = anchor["path"], int(anchor["line"])
        path = source_root / rel
        if not path.is_file():
            off.append(f"{anchor[0]}: {rel} is not a file under {source_root.name}")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        if not 1 <= line <= len(lines) or not _DEF_OR_CLASS.match(lines[line - 1]):
            found = lines[line - 1].strip() if 1 <= line <= len(lines) else "<out of range>"
            off.append(f"{anchor[0]}: {found!r}")
    return off


def test_ast_anchors_land_on_a_def_or_class():
    """EGM sample S59: every [AST:path:Ln] anchor in SKILL.md, and in each references/*.md it links (marshal Story
    139.20: the Full API Reference lives there), names a line that opens a def or class."""
    root = _repo_root()
    source_root = root / "src" / "shared" / "packages" / f"pyforge-{STATION}"
    package = _skill_package(root)
    texts = {"SKILL.md": (package / "SKILL.md").read_text(encoding="utf-8")}
    texts.update(
        {
            f"references/{ref.name}": ref.read_text(encoding="utf-8")
            for ref in sorted((package / "references").glob("*.md"))
        }
    )
    assert _AST_ANCHOR.search(texts["SKILL.md"]), "SKILL.md carries no [AST:...] anchor"
    assert len(texts) > 1 and any(_AST_ANCHOR.search(text) for name, text in texts.items() if name != "SKILL.md"), (
        "no reference carries an [AST:...] anchor"
    )
    off = [f"{name}: {found}" for name, text in texts.items() for found in ast_anchor_problems(text, source_root)]
    assert not off, "AST anchors that do not land on a def or class:\n" + "\n".join(off)


def test_an_anchor_off_a_def_or_in_a_missing_file_is_named(tmp_path: Path):
    (tmp_path / "cli").mkdir()
    (tmp_path / "cli" / "a.py").write_text("x = 1\ndef f():\n    pass\nclass C:\n    pass\n", encoding="utf-8")
    text = "[AST:cli/a.py:L2] [AST:cli/a.py:L4-L5] [AST:cli/a.py:L1] [AST:cli/a.py:L9] [AST:cli/b.py:L1]"
    assert ast_anchor_problems(text, tmp_path) == [
        "[AST:cli/a.py:L1]: 'x = 1'",
        "[AST:cli/a.py:L9]: '<out of range>'",
        f"[AST:cli/b.py:L1]: cli/b.py is not a file under {tmp_path.name}",
    ]


def test_compiled_skill_is_agentskills_compliant():
    root = _repo_root()
    pkg = _skill_package(root)
    skill_md = pkg / "SKILL.md"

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
    assert "marshal status" in body
    assert "marshal homes" in body
    assert "marshal check" in body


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
        # 2026-09-06, D1 -- the project-context surface migration off the retired
        # per-station rulebooks). A well-formed bmad:context block is legitimate,
        # tool-mediated content the same way an SKF managed section is; the
        # zero-diff assertion this test used to carry unconditionally is retired
        # in favor of checking both markers stay well-formed, matching the
        # docstring's own stated invariant ("not hand-edited", not "never
        # touched"). CLAUDE.md carries no bmad:context marker (only AGENTS.md
        # does) and has no other managed-block mechanism, so this second check
        # applies to AGENTS.md only -- checking it against CLAUDE.md would be a
        # vacuous 0==0 pass, not a real assertion.
        if name == "AGENTS.md":
            text = (root / name).read_text(encoding="utf-8")
            opens = text.count("<!-- bmad:context -->")
            closes = text.count("<!-- /bmad:context -->")
            assert opens == closes, f"{name}: unbalanced bmad:context markers"
            assert opens <= 1, f"{name}: more than one bmad:context block"


def test_cfe_guard_reads_the_one_cfe_surface_owner():
    """Story 83.24: this guard must use ``pyforge.testing_kit.cfe_surface``, not a hardcoded prefix."""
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
        "conda-forge-expert changed vs origin/main outside a sanctioned `retro:` "
        f"commit that moves its CHANGELOG: {bad}"
    )


def test_does_not_add_loop_supervisor_ingest():
    """The diff adds no ingest text. A file the branch only moved (the v7 conversion moved the planning documents)
    adds none of the text it had, so the markers are looked for in the lines the diff adds (green-fix g7)."""
    root = _repo_root()
    changed = changed_paths_since(root)
    added = _added_text_since(root)
    ingest_markers = ("supervisor ingest", "bmad-loop ingest", "loop-home list")
    offenders: list[str] = []
    for rel in changed:
        if (
            rel.endswith(".py")
            and "supervisor" in rel
            and "src/platform" in rel
            and not Path(rel).name.startswith("test_")
        ):
            offenders.append(rel)
        path = root / rel
        if not path.is_file() or path.suffix not in {".py", ".md"}:
            continue
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        prohibits = (
            "do not implement" in lowered
            or "do not wire" in lowered
            or "never" in lowered
            or "no bmad-loop ingest" in lowered
            or "no supervisor ingest" in lowered
        )
        if any(marker in added.get(rel, "") for marker in ingest_markers) and not prohibits:
            if "test_" in rel:
                continue
            offenders.append(rel)
    assert not offenders, f"bmad-loop ingest wire appeared: {offenders}"


def test_story_does_not_add_pyforge_under_src_platform():
    # NOTE (retro-2026-09-04 action item 11 follow-up): unlike doctor's copy of
    # this guard (test_portal_fleet_pulse.py), this one flags any `pyforge`
    # import currently present in a changed src/platform file, not only ones
    # ADDED by this diff -- bringing it up to doctor's ADDED-only correctness
    # is a policy change, deliberately left as a separate, still-open finding
    # rather than folded into this mechanism-only consolidation.
    root = _repo_root()
    changed = changed_paths_since(root, pathspec="src/platform")
    offenders = pyforge_import_offenders(changed, root)
    assert not offenders, f"src/platform pyforge imports in this diff: {changed} {offenders}"
