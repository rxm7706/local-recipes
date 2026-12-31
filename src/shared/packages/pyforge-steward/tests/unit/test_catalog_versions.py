"""Story 246.2 (STEWRD-CAP-223): unit coverage for pyforge.steward.catalog_versions.

The live-tree catalog proofs read the real checkout. These cases drive the
same functions on fixture trees so the unit floor sees the remaining branches.
"""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

import pytest

from pyforge.steward.catalog_versions import (
    catalog_findings,
    derived_version_cells,
    main,
    version_cells_on_page,
)
from pyforge.steward.root_layout import STATION_PACKAGES_DIR


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_skill_version_reads_brief_then_skill_md_then_bmod(tmp_path: Path) -> None:
    skills = tmp_path / ".agents" / "skills"
    brief = skills / "from-brief"
    brief.mkdir(parents=True)
    (brief / "skill-brief.yaml").write_text('name: from-brief\nversion: "1.2.3"\n', encoding="utf-8")
    (brief / "SKILL.md").write_text("---\nversion: 9.9.9\n---\n", encoding="utf-8")

    no_version_brief = skills / "brief-without-version"
    no_version_brief.mkdir()
    (no_version_brief / "skill-brief.yaml").write_text("name: brief-without-version\n", encoding="utf-8")
    (no_version_brief / "SKILL.md").write_text("---\nname: x\nversion: 4.5.6\n---\n# body\n", encoding="utf-8")

    nested = skills / "nested-skill"
    nested.mkdir()
    active = nested / "active" / "nested-skill"
    active.mkdir(parents=True)
    (active / "SKILL.md").write_text("---\nversion: '7.8.9'\n---\n", encoding="utf-8")

    no_frontmatter = skills / "plain-md"
    no_frontmatter.mkdir()
    (no_frontmatter / "SKILL.md").write_text("# no frontmatter\n", encoding="utf-8")
    (no_frontmatter / "bmod.toml").write_text('[bmod]\nversion = "3.2.1"\n', encoding="utf-8")

    frontmatter_no_version = skills / "frontmatter-no-version"
    frontmatter_no_version.mkdir()
    (frontmatter_no_version / "SKILL.md").write_text("---\nname: only\n---\n", encoding="utf-8")
    (frontmatter_no_version / "bmod.toml").write_text('[bmod]\nversion = "0.4.0"\n', encoding="utf-8")

    bmod_only = skills / "bmod-only"
    bmod_only.mkdir()
    (bmod_only / "bmod.toml").write_text('[bmod]\ncode = "bmod-only"\nversion = "2.0.0"\n', encoding="utf-8")

    empty_bmod = skills / "empty-bmod"
    empty_bmod.mkdir()
    (empty_bmod / "bmod.toml").write_text('[bmod]\ncode = "empty-bmod"\n', encoding="utf-8")

    missing = skills / "no-files"
    missing.mkdir()
    (skills / "not-a-dir").write_text("skip\n", encoding="utf-8")

    cells = derived_version_cells("skills-catalog.md", tmp_path)
    assert cells["from-brief"] == "1.2.3"
    assert cells["brief-without-version"] == "4.5.6"
    assert cells["nested-skill"] == "7.8.9"
    assert cells["plain-md"] == "3.2.1"
    assert cells["frontmatter-no-version"] == "0.4.0"
    assert cells["bmod-only"] == "2.0.0"
    assert cells["empty-bmod"] == "—"
    assert cells["no-files"] == "—"
    assert "not-a-dir" not in cells


def test_skills_catalog_is_empty_when_the_skills_dir_is_missing(tmp_path: Path) -> None:
    assert derived_version_cells("skills-catalog.md", tmp_path) == {}


def test_library_cells_prefer_the_highest_spec_and_read_package_tables(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "pixi.toml",
        """
[project]
name = "fixture"

[dependencies]
alpha = ">=1.0.0"
plain = "*"

[feature.extra.dependencies]
alpha = { version = ">=2.1.0" }
beta = { version = "*" }

[feature.nested.inner]
keep = "no"
""",
    )
    package = tmp_path / STATION_PACKAGES_DIR / "pyforge-demo" / "pixi.toml"
    package.parent.mkdir(parents=True)
    package.write_text(
        """
[package.run-dependencies]
gamma = ">=3.0.0"
delta = { version = ">=4.0.0" }

[package.extra-dependencies.gpu]
epsilon = ">=5.0.0"
""",
        encoding="utf-8",
    )
    cells = derived_version_cells("library-llms-full.md", tmp_path)
    assert cells["alpha"] == ">=2.1.0"
    assert cells["plain"] == "*"
    assert cells["beta"] == "*"
    assert cells["gamma"] == ">=3.0.0"
    assert cells["delta"] == ">=4.0.0"
    assert cells["epsilon"] == ">=5.0.0"


def test_library_cells_skip_package_scan_when_packages_dir_is_missing(tmp_path: Path) -> None:
    _write(tmp_path, "pixi.toml", '[dependencies]\nsolo = ">=1.0.0"\n')
    cells = derived_version_cells("library-llms-full.md", tmp_path)
    assert cells == {"solo": ">=1.0.0"}


def test_estate_cells_come_from_bmod_toml(tmp_path: Path) -> None:
    skills = tmp_path / ".agents" / "skills"
    named = skills / "named-mod"
    named.mkdir(parents=True)
    (named / "bmod.toml").write_text('[bmod]\ncode = "core"\nversion = "7.3.0"\n', encoding="utf-8")
    unnamed = skills / "folder-code"
    unnamed.mkdir()
    (unnamed / "bmod.toml").write_text('[bmod]\nversion = "1.0.0"\n', encoding="utf-8")
    no_version = skills / "no-version"
    no_version.mkdir()
    (no_version / "bmod.toml").write_text('[bmod]\ncode = "skip-me"\n', encoding="utf-8")
    cells = derived_version_cells("bmad-estate-llms-full.md", tmp_path)
    assert cells == {"core": "7.3.0", "folder-code": "1.0.0"}


def test_unknown_page_raises_for_derived_and_on_page() -> None:
    with pytest.raises(ValueError, match="other.md"):
        derived_version_cells("other.md", Path("."))
    with pytest.raises(ValueError, match="other.md"):
        version_cells_on_page("other.md", "")


def test_skills_catalog_page_skips_kind_rows_and_non_rows() -> None:
    text = "\n".join(
        [
            "| Skill | Kind |",
            "| `keep-me` | 1.2.3 | notes |",
            "| `kind-bmad` | bmad |",
            "| `kind-project` | project |",
            "| `kind-station` | pyforge station |",
            "| `kind-skf` | skf |",
            "not a table row",
        ]
    )
    assert version_cells_on_page("skills-catalog.md", text) == {"keep-me": "1.2.3"}


def test_library_page_keeps_spec_entries_and_splits_slash_names() -> None:
    text = "\n".join(
        [
            "intro",
            "- **alpha/beta** (>=1.0.0) and **skip-me** (see notes)",
            "- **alpha** (>=9.9.9)",
            "  - **gamma** (~2.0)",
        ]
    )
    cells = version_cells_on_page("library-llms-full.md", text)
    assert cells["alpha"] == ">=1.0.0"
    assert cells["beta"] == ">=1.0.0"
    assert cells["gamma"] == "~2.0"
    assert "skip-me" not in cells


def test_estate_page_stops_at_the_heading_after_installed_modules() -> None:
    text = "\n".join(
        [
            "| `before` | 0.0.1 |",
            "## 1. Installed modules",
            "| `core` | 7.3.0 | extra |",
            "plain line",
            "## 2. Next",
            "| `after` | 9.9.9 |",
        ]
    )
    assert version_cells_on_page("bmad-estate-llms-full.md", text) == {
        "before": "0.0.1",
        "core": "7.3.0",
    }
    assert version_cells_on_page("bmad-estate-llms-full.md", "") == {}


def _catalog_tree(tmp_path: Path, *, mismatch: bool) -> tuple[Path, Path]:
    skills = tmp_path / ".agents" / "skills" / "demo"
    skills.mkdir(parents=True)
    (skills / "skill-brief.yaml").write_text("version: 1.0.0\n", encoding="utf-8")
    _write(tmp_path, "pixi.toml", '[dependencies]\ndemo-lib = ">=1.0.0"\n')
    page_version = "0.0.0" if mismatch else "1.0.0"
    page = _write(
        tmp_path,
        "skills-catalog.md",
        f"| `demo` | {page_version} |\n",
    )
    return tmp_path, page


def test_catalog_findings_reports_a_mismatch_and_is_silent_when_cells_match(tmp_path: Path) -> None:
    root, page = _catalog_tree(tmp_path, mismatch=True)
    findings = catalog_findings(root, pages=[page])
    assert findings == ["skills-catalog.md demo: page '0.0.0' derived '1.0.0'"]

    match_root = tmp_path / "match"
    match_root.mkdir()
    root, page = _catalog_tree(match_root, mismatch=False)
    assert catalog_findings(root, pages=[page]) == []


def test_catalog_findings_reads_the_default_catalog_pages(tmp_path: Path) -> None:
    skills = tmp_path / ".agents" / "skills" / "demo"
    skills.mkdir(parents=True)
    (skills / "skill-brief.yaml").write_text("version: 1.0.0\n", encoding="utf-8")
    _write(tmp_path, "pixi.toml", '[dependencies]\ndemo-lib = ">=1.0.0"\n')
    docs = tmp_path / "docs" / "reference"
    docs.mkdir(parents=True)
    (docs / "skills-catalog.md").write_text("| `demo` | 1.0.0 |\n", encoding="utf-8")
    (docs / "library-llms-full.md").write_text("- **demo-lib** (>=1.0.0)\n", encoding="utf-8")
    (docs / "bmad-estate-llms-full.md").write_text(
        "## 1. Installed modules\n| `demo` | 1.0.0 |\n",
        encoding="utf-8",
    )
    (skills / "bmod.toml").write_text('[bmod]\ncode = "demo"\nversion = "1.0.0"\n', encoding="utf-8")
    assert catalog_findings(tmp_path) == []


def test_main_prints_findings_or_ok(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root, page = _catalog_tree(tmp_path, mismatch=True)
    assert main(["--root", str(root), "--page", str(page)]) == 1
    err_out = capsys.readouterr().out
    assert "catalog-versions: 1 version cell(s) are not derived:" in err_out
    assert "skills-catalog.md demo:" in err_out

    match_root = tmp_path / "ok"
    match_root.mkdir()
    root, page = _catalog_tree(match_root, mismatch=False)
    assert main(["--root", str(root), "--page", str(page)]) == 0
    assert capsys.readouterr().out.strip() == "catalog-versions: every version cell is derived"


def test_main_defaults_root_to_cwd(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root, page = _catalog_tree(tmp_path, mismatch=False)
    monkeypatch.chdir(root)
    assert main(["--page", str(page)]) == 0


def test_module_main_exits_with_main(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root, page = _catalog_tree(tmp_path, mismatch=False)
    monkeypatch.setattr(
        sys,
        "argv",
        ["pyforge.steward.catalog_versions", "--root", str(root), "--page", str(page)],
    )
    monkeypatch.delitem(sys.modules, "pyforge.steward.catalog_versions", raising=False)
    with pytest.raises(SystemExit) as caught:
        runpy.run_module("pyforge.steward.catalog_versions", run_name="__main__")
    assert caught.value.code == 0
