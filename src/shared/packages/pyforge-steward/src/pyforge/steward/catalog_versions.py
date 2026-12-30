"""Story 246.2 (STEWRD-CAP-223): derive shared-catalog version cells from the tree."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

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
        cells = {}

        def walk(node: object) -> None:
            if not isinstance(node, dict):
                return
            for key, value in node.items():
                if str(key).endswith("dependencies") and isinstance(value, dict):
                    for name, spec in value.items():
                        if isinstance(spec, dict):
                            spec = str(spec.get("version", "*"))
                        cells.setdefault(str(name), str(spec))
                elif isinstance(value, dict):
                    walk(value)

        walk(manifest)
        return cells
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
