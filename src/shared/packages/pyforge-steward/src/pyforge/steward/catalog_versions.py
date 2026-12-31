"""Story 246.2 (STEWRD-CAP-223): derive shared-catalog version cells from the tree."""

from __future__ import annotations

import argparse
import re
import tomllib
from pathlib import Path

from pyforge.steward.root_layout import STATION_PACKAGES_DIR

_VERSION = re.compile(r"\d+(?:\.\d+)*")

_SKILL_ROW = re.compile(r"^\| `([^`]+)` \| ([^|]+) \|")
_LIB_ENTRY = re.compile(r"\*\*([A-Za-z0-9_.@ /-]+?)\*\* \(([^)]*)\)")
_SPEC_OK = re.compile(r"^\s*[><=~^*\d]")
_ESTATE_MODULE = re.compile(r"^\| `([^`]+)` \| ([0-9][^|]*) \|")


def _skill_version(skill_dir: Path) -> str:
    brief = skill_dir / "skill-brief.yaml"
    if brief.is_file():
        for line in brief.read_text(encoding="utf-8").splitlines():
            if line.startswith("version:"):
                return line.split(":", 1)[1].strip().strip("\"'")
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        active = skill_dir / "active" / skill_dir.name / "SKILL.md"
        skill_md = active if active.is_file() else skill_md
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        if text.startswith("---"):
            block = text.split("---", 2)[1]
            for line in block.splitlines():
                if line.startswith("version:"):
                    return line.split(":", 1)[1].strip().strip("\"'")
    bmod = skill_dir / "bmod.toml"
    if bmod.is_file():
        data = tomllib.loads(bmod.read_text(encoding="utf-8"))
        version = (data.get("bmod") or {}).get("version")
        if version:
            return str(version)
    return "—"


def derived_version_cells(page_name: str, repo_root: Path) -> dict[str, str]:
    if page_name == "skills-catalog.md":
        skills = repo_root / ".agents" / "skills"
        cells: dict[str, str] = {}
        if skills.is_dir():
            for entry in sorted(skills.iterdir()):
                if entry.is_dir():
                    cells[entry.name] = _skill_version(entry)
        return cells
    if page_name == "library-llms-full.md":
        manifest = tomllib.loads((repo_root / "pixi.toml").read_text(encoding="utf-8"))
        collected: dict[str, set[str]] = {}

        def walk(node: object) -> None:
            if not isinstance(node, dict):
                return
            for key, value in node.items():
                if str(key).endswith("dependencies") and isinstance(value, dict):
                    for name, spec in value.items():
                        if isinstance(spec, dict):
                            spec = str(spec.get("version", "*"))
                        collected.setdefault(str(name), set()).add(str(spec))
                elif isinstance(value, dict):
                    walk(value)

        walk(manifest)
        packages = repo_root / STATION_PACKAGES_DIR
        if packages.is_dir():
            for manifest_path in sorted(packages.glob("pyforge-*/pixi.toml")):
                package = tomllib.loads(manifest_path.read_text(encoding="utf-8")).get("package", {})
                tables = [package.get("run-dependencies", {}), *package.get("extra-dependencies", {}).values()]
                for name, spec in (item for table in tables for item in table.items()):
                    if isinstance(spec, dict):
                        spec = str(spec.get("version", "*"))
                    collected.setdefault(str(name), set()).add(str(spec))
        return {name: _preferred_spec(specs) for name, specs in collected.items()}
    if page_name == "bmad-estate-llms-full.md":
        cells = {}
        skills = repo_root / ".agents" / "skills"
        for bmod in sorted(skills.glob("*/bmod.toml")):
            data = tomllib.loads(bmod.read_text(encoding="utf-8"))
            meta = data.get("bmod") or {}
            code = str(meta.get("code") or bmod.parent.name)
            version = meta.get("version")
            if version:
                cells[code] = str(version)
        return cells
    raise ValueError(page_name)


def version_cells_on_page(page_name: str, text: str) -> dict[str, str]:
    cells: dict[str, str] = {}
    if page_name == "skills-catalog.md":
        for line in text.splitlines():
            match = _SKILL_ROW.match(line)
            if not match:
                continue
            name, second = match.group(1), match.group(2).strip()
            if second in {"bmad", "project", "pyforge station", "skf"}:
                continue
            cells[name] = second
        return cells
    if page_name == "library-llms-full.md":
        for line in text.splitlines():
            if not line.lstrip().startswith("- "):
                continue
            for match in _LIB_ENTRY.finditer(line):
                spec = match.group(2)
                if not _SPEC_OK.match(spec):
                    continue
                for name in match.group(1).split("/"):
                    name = name.strip()
                    cells.setdefault(name, spec)
        return cells
    if page_name == "bmad-estate-llms-full.md":
        in_modules = False
        for line in text.splitlines():
            if line.startswith("## 1. Installed modules"):
                in_modules = True
                continue
            if in_modules and line.startswith("## "):
                break
            match = _ESTATE_MODULE.match(line)
            if match:
                cells[match.group(1)] = match.group(2).strip()
        return cells
    raise ValueError(page_name)


def _first_version(spec: str) -> tuple[int, ...] | None:
    match = _VERSION.search(spec or "")
    if not match:
        return None
    return tuple(int(part) for part in match.group(0).split("."))


def _preferred_spec(specs: set[str]) -> str:
    ranked = sorted(specs, key=lambda spec: (_first_version(spec) or (), spec))
    return ranked[-1]


_CATALOG_PAGES = (
    "skills-catalog.md",
    "library-llms-full.md",
    "bmad-estate-llms-full.md",
)


def catalog_findings(repo_root: Path, pages: list[Path] | None = None) -> list[str]:
    findings: list[str] = []
    targets = pages or [repo_root / "docs" / "reference" / name for name in _CATALOG_PAGES]
    for page in targets:
        name = page.name
        on_page = version_cells_on_page(name, page.read_text(encoding="utf-8"))
        derived = derived_version_cells(name, repo_root)
        for cell_name in sorted(set(on_page) & set(derived)):
            if on_page[cell_name] != derived[cell_name]:
                findings.append(f"{name} {cell_name}: page {on_page[cell_name]!r} derived {derived[cell_name]!r}")
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pyforge.steward.catalog_versions")
    parser.add_argument("--root", type=Path, default=None)
    parser.add_argument("--page", type=Path, action="append", default=None)
    args = parser.parse_args(argv)
    root = (args.root or Path.cwd()).resolve()
    pages = [path.resolve() for path in args.page] if args.page else None
    findings = catalog_findings(root, pages)
    if findings:
        print(f"catalog-versions: {len(findings)} version cell(s) are not derived:")
        for line in findings:
            print(f"  {line}")
        return 1
    print("catalog-versions: every version cell is derived")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
