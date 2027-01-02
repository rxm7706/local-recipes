"""Story 243.2 (STEWRD-CAP-220): the oracle map is derived from test metadata, contracts are split
per capability, pixi-derived pages render on demand, and the CI surface registry and preflight
budgets are split per workflow or station.

Flag ``pyforge.steward.derived_registries`` (permanent, default on). OFF keeps the oracle map,
pixi pages and CI config as one shared file each. ON:

* ``derived_oracle_rows`` reads steward test-module metadata (capability citations, live-tree
  marker, location) and overlays the per-capability files under the initiative's ``oracle-map/``;
* each capability contract lives in ``contract/<id>.md``; the assembled ``contract.md`` stays
  tracked so existing readers keep working;
* a pixi task edit does not rewrite ``docs/how-to/pixi-tasks.md``, ``docs/reference/environments.md``
  or the Dream env matrix; those pages render on demand; ``pixi.lock`` and ``environment.yaml``
  stay tracked;
* CI surfaces live one file per workflow under ``docs/governance/ci-surfaces/``; preflight budgets
  live one file per station or environment under ``docs/governance/preflight-budgets/``. The
  assembled ``ci-surfaces.yaml`` and ``preflight-budgets.toml`` stay tracked for existing readers.
"""

from __future__ import annotations

import ast
import re
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import planning_store
from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.process import PosixProcess

from .capability_registries import FLAG, flag_on

__all__ = ["FLAG"]
from .root_layout import STEWARD_PACKAGE_DIR

STEWARD_SPEC = planning_store.initiative_dir(Path(), "steward") / "pyforge-steward"
ORACLE_ASSEMBLED = STEWARD_SPEC / "oracle-map.md"
CONTRACT_ASSEMBLED = STEWARD_SPEC / "contract.md"
ORACLE_DIR = STEWARD_SPEC / "oracle-map"
CONTRACT_DIR = STEWARD_SPEC / "contract"
CI_ASSEMBLED = Path("docs/governance/ci-surfaces.yaml")
CI_DIR = Path("docs/governance/ci-surfaces")
BUDGETS_ASSEMBLED = Path("docs/governance/preflight-budgets.toml")
BUDGETS_DIR = Path("docs/governance/preflight-budgets")
PIXI_DERIVED_PAGES: tuple[str, ...] = (
    "docs/how-to/pixi-tasks.md",
    "docs/reference/environments.md",
    "docs/dreams/pyforge-unifying-strategy.md",
)
TESTS_ROOT = STEWARD_PACKAGE_DIR / "tests"
TEST_DIRS: tuple[str, ...] = ("unit", "meta", "integration")
_CAP_RE = re.compile(r"STEWRD-CAP-(\d+)")
_RANGE_RE = re.compile(r"STEWRD-CAP-(\d+)\.\.STEWRD-CAP-(\d+)")
_QUALIFIED_RE = re.compile(r"(?:spec-[a-z0-9-]+:)?[A-Z][A-Z0-9]*-CAP-\d+")
_HEADING = re.compile(r"^## (.+?)\s*$")
_TICK = re.compile(r"`([^`]+)`")
_SEPARATOR = re.compile(r"^:?-+:?$")


def oracle_decision_dir(root: Path) -> Path:
    return root / ORACLE_DIR


def contract_decision_dir(root: Path) -> Path:
    return root / CONTRACT_DIR


def ci_surface_dir(root: Path) -> Path:
    return root / CI_DIR


def budget_decision_dir(root: Path) -> Path:
    return root / BUDGETS_DIR


def oracle_decision_path(root: Path, cap_id: str) -> Path:
    safe = cap_id.replace(":", "__")
    return oracle_decision_dir(root) / f"{safe}.yaml"


def contract_decision_path(root: Path, cap_id: str) -> Path:
    safe = cap_id.replace(":", "-")
    return contract_decision_dir(root) / f"{safe}.md"


def _workflow_stem(workflow: str) -> str:
    return Path(workflow).stem


def ci_surface_path(root: Path, workflow: str) -> Path:
    return ci_surface_dir(root) / f"{_workflow_stem(workflow)}.yaml"


def budget_decision_path(root: Path, station: str) -> Path:
    return budget_decision_dir(root) / f"{station}.toml"


def pixi_pages_on_demand() -> bool:
    """Whether pixi-derived pages render on demand rather than on every pixi.toml edit."""
    return flag_on()


def _dump_yaml(row: Mapping[str, Any]) -> str:
    return yaml.safe_dump(dict(row), sort_keys=False, allow_unicode=True)


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _tables(text: str) -> dict[str, list[dict[str, str]]]:
    tables: dict[str, list[dict[str, str]]] = {}
    heading: str | None = None
    header: list[str] | None = None
    for line in text.splitlines():
        match = _HEADING.match(line)
        if match:
            heading, header = match.group(1), None
            continue
        if heading is None or not line.lstrip().startswith("|"):
            if not line.strip():
                header = None
            continue
        cells = _cells(line)
        if header is None:
            header = cells
            continue
        if all(_SEPARATOR.match(cell) for cell in cells if cell):
            continue
        tables.setdefault(heading, []).append(dict(zip(header, cells, strict=False)))
    return tables


def _ids_in(cell: str) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for start, end in _RANGE_RE.findall(cell):
        for number in range(int(start), int(end) + 1):
            cap_id = f"STEWRD-CAP-{number}"
            if cap_id not in seen:
                seen.add(cap_id)
                found.append(cap_id)
    for match in _QUALIFIED_RE.findall(cell):
        if match not in seen:
            seen.add(match)
            found.append(match)
    return found


def _tokens(cell: str) -> list[str]:
    return [token.strip() for token in _TICK.findall(cell)]


def _live_tree_marked(path: Path) -> bool:
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except OSError, SyntaxError:
        return False
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(target, ast.Name) and target.id == "pytestmark" for target in node.targets):
            continue
        return any(
            isinstance(sub, ast.Attribute)
            and sub.attr == "live_tree"
            and isinstance(sub.value, ast.Attribute)
            and sub.value.attr == "mark"
            for sub in ast.walk(node.value)
        )
    return False


def _cited_caps(path: Path) -> set[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return set()
    try:
        doc = ast.get_docstring(ast.parse(text)) or ""
    except SyntaxError:
        doc = ""
    window = doc + "\n" + "\n".join(text.splitlines()[:40])
    return {f"STEWRD-CAP-{number}" for number in _CAP_RE.findall(window)}


def _proof_for(rel: str, path: Path) -> str:
    if rel.startswith("integration/"):
        return "attended"
    return "live-tree" if _live_tree_marked(path) else "package"


def derived_oracle_rows(root: Path) -> list[dict[str, Any]]:
    """One oracle row per capability, derived from steward test metadata and overlaid with the
    per-capability files (notes, sources, and tests that do not cite the capability)."""
    derived: dict[str, dict[str, Any]] = {}
    folder = oracle_decision_dir(root)
    if folder.is_dir():
        for path in sorted(folder.glob("*.yaml")):
            held = _load_yaml(path)
            cap_id = str(held.get("id") or path.stem)
            row = derived.setdefault(
                cap_id,
                {"id": cap_id, "sources": [], "proof": [], "tests": [], "notes": ""},
            )
            for key in ("sources", "proof", "tests"):
                extra = held.get(key) or []
                if isinstance(extra, str):
                    extra = [extra]
                for item in extra:
                    if item not in row[key]:
                        row[key].append(item)
            if held.get("notes"):
                row["notes"] = str(held["notes"])
    tests_root = root / TESTS_ROOT
    for test_dir in TEST_DIRS:
        directory = tests_root / test_dir
        if not directory.is_dir():
            continue
        for path in sorted(directory.glob("test_*.py")):
            rel = f"{test_dir}/{path.name}"
            proof = _proof_for(rel, path)
            for cap_id in sorted(_cited_caps(path)):
                row = derived.setdefault(
                    cap_id,
                    {"id": cap_id, "sources": [], "proof": [], "tests": [], "notes": ""},
                )
                if rel not in row["tests"]:
                    row["tests"].append(rel)
                if proof not in row["proof"]:
                    row["proof"].append(proof)
    return [derived[key] for key in sorted(derived)]


def pixi_task_edit_paths(root: Path) -> tuple[str, ...]:
    """Paths a pixi task edit commits among pixi.toml and the pixi-derived pages.

    Flag ON: the pages render on demand, so the edit touches only ``pixi.toml``. Flag OFF: the
    pages stay generated with the edit.
    """
    if pixi_pages_on_demand():
        return ("pixi.toml",)
    changed = ["pixi.toml"]
    for rel in PIXI_DERIVED_PAGES:
        if (root / rel).is_file():
            changed.append(rel)
    return tuple(changed)


_PIXI_GENERATORS: tuple[tuple[str, str], ...] = (
    ("scripts/docs_pixi_tasks.py", "docs/how-to/pixi-tasks.md"),
    ("scripts/docs_environments.py", "docs/reference/environments.md"),
    ("scripts/pixi_env_matrix.py", "docs/dreams/pyforge-unifying-strategy.md"),
)


def refresh_pixi_derived_pages(root: Path) -> tuple[str, ...]:
    """Regenerate pixi-derived pages. Flag ON: render on demand, so this writes nothing."""
    if pixi_pages_on_demand():
        return ()
    ran: list[str] = []
    for script, page in _PIXI_GENERATORS:
        path = root / script
        if not path.is_file():
            continue
        argv = [sys.executable, str(path)]
        if script.endswith("pixi_env_matrix.py"):
            argv.extend(["--update", "--dream", "docs/dreams/pyforge-unifying-strategy.md"])
        PosixProcess().run(argv, cwd=root)
        ran.append(page)
    return tuple(ran)


def _tick_cell(values: list[str]) -> str:
    if not values:
        return "—"
    return ", ".join(f"`{item}`" for item in values)


def _proof_cell(values: list[str]) -> str:
    return ", ".join(values) if values else "none"


def _row_signature(row: Mapping[str, Any]) -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...], str]:
    return (
        tuple(row.get("sources") or []),
        tuple(row.get("proof") or []),
        tuple(row.get("tests") or []),
        str(row.get("notes") or ""),
    )


def render_oracle_map(root: Path, assembled: str | None = None) -> str:
    """Assemble oracle-map.md from derived rows, keeping the tracked header, ranges and Unmapped table."""
    text = (
        assembled
        if assembled is not None
        else ((root / ORACLE_ASSEMBLED).read_text(encoding="utf-8") if (root / ORACLE_ASSEMBLED).is_file() else "")
    )
    derived = {row["id"]: row for row in derived_oracle_rows(root)}
    tables = _tables(text)
    lines = text.splitlines()
    # Rebuild capability tables in place, keeping every other line.
    out: list[str] = []
    heading: str | None = None
    skipping_table = False
    seen: set[str] = set()
    for line in lines:
        match = _HEADING.match(line)
        if match:
            heading = match.group(1)
            skipping_table = False
            out.append(line)
            continue
        if heading in {
            "Capabilities",
            "Capabilities of other Specs this package realizes",
        } and line.lstrip().startswith("|"):
            if not skipping_table:
                skipping_table = True
                out.append(line)
                continue
            cells = _cells(line)
            if all(_SEPARATOR.match(cell) for cell in cells if cell):
                out.append(line)
                section_rows = tables.get(heading) or []
                for held in section_rows:
                    ids = _ids_in(held.get("Capability") or "")
                    rows = [derived[cap_id] for cap_id in ids if cap_id in derived]
                    if not rows:
                        out.append(
                            "| "
                            + " | ".join(
                                [
                                    held.get("Capability") or "",
                                    held.get("Source modules") or "—",
                                    held.get("Proof") or "",
                                    held.get("Tests") or "—",
                                    held.get("Notes") or "",
                                ]
                            )
                            + " |"
                        )
                        continue
                    signatures = {_row_signature(row) for row in rows}
                    groups: list[tuple[str, dict[str, Any]]]
                    if len(ids) > 1 and len(signatures) == 1:
                        groups = [(held.get("Capability") or ids[0], rows[0])]
                    else:
                        groups = [(cap_id, derived[cap_id]) for cap_id in ids if cap_id in derived]
                    for cap_cell, row in groups:
                        notes = str(row.get("notes") or held.get("Notes") or "")
                        out.append(
                            "| "
                            + " | ".join(
                                [
                                    cap_cell,
                                    _tick_cell(list(row.get("sources") or [])),
                                    _proof_cell(list(row.get("proof") or [])),
                                    _tick_cell(list(row.get("tests") or [])),
                                    notes,
                                ]
                            )
                            + " |"
                        )
                        seen.update(ids)
                continue
            continue
        if skipping_table and not line.lstrip().startswith("|"):
            skipping_table = False
        out.append(line)
    rendered = "\n".join(out)
    if text.endswith("\n"):
        rendered += "\n"
    return rendered


def oracle_guard_text(root: Path) -> str:
    """Text steward's live oracle guards read. Flag ON: derived per-capability records. Flag OFF: the shared map."""
    assembled = (root / ORACLE_ASSEMBLED).read_text(encoding="utf-8") if (root / ORACLE_ASSEMBLED).is_file() else ""
    if not flag_on():
        return assembled
    return render_oracle_map(root, assembled)


def refresh_assembled_oracle(root: Path) -> Path:
    path = root / ORACLE_ASSEMBLED
    assembled = path.read_text(encoding="utf-8") if path.is_file() else ""
    rendered = render_oracle_map(root, assembled)
    path.parent.mkdir(parents=True, exist_ok=True)
    if rendered != assembled:
        atomic_write_text(path, rendered)
    for row in derived_oracle_rows(root):
        write_oracle_decision(
            root,
            str(row["id"]),
            {
                "sources": list(row.get("sources") or []),
                "proof": list(row.get("proof") or []),
                "tests": list(row.get("tests") or []),
                "notes": str(row.get("notes") or ""),
            },
        )
    return path


def _oracle_field_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value] if value else []
    return [str(item) for item in value]


def _rewrite_assembled_oracle_row(root: Path, cap_id: str, fields: Mapping[str, Any]) -> Path:
    """Update one capability row in the shared oracle-map.md. Flag OFF writes this file only."""
    path = root / ORACLE_ASSEMBLED
    original = path.read_text(encoding="utf-8") if path.is_file() else ""
    sections = {"Capabilities", "Capabilities of other Specs this package realizes"}
    lines = original.splitlines()
    heading: str | None = None
    header: list[str] | None = None
    found = False
    out: list[str] = []
    last_table_index: int | None = None
    for line in lines:
        match = _HEADING.match(line)
        if match:
            heading, header = match.group(1), None
            out.append(line)
            continue
        if heading in sections and line.lstrip().startswith("|"):
            cells = _cells(line)
            if header is None:
                header = cells
                out.append(line)
                continue
            if all(_SEPARATOR.match(cell) for cell in cells if cell):
                out.append(line)
                last_table_index = len(out)
                continue
            row = dict(zip(header, cells, strict=False))
            if cap_id in _ids_in(row.get("Capability") or ""):
                found = True
                sources = (
                    _oracle_field_list(fields["sources"])
                    if "sources" in fields
                    else _tokens(row.get("Source modules") or "")
                )
                proof = (
                    _oracle_field_list(fields["proof"])
                    if "proof" in fields
                    else [item.strip() for item in (row.get("Proof") or "").split(",") if item.strip()]
                )
                tests = _oracle_field_list(fields["tests"]) if "tests" in fields else _tokens(row.get("Tests") or "")
                notes = str(fields["notes"]) if "notes" in fields else (row.get("Notes") or "")
                out.append(
                    "| "
                    + " | ".join(
                        [
                            row.get("Capability") or cap_id,
                            _tick_cell(sources),
                            _proof_cell(proof),
                            _tick_cell(tests),
                            notes,
                        ]
                    )
                    + " |"
                )
                last_table_index = len(out)
                continue
            out.append(line)
            last_table_index = len(out)
            continue
        out.append(line)
    if not found:
        sources = _oracle_field_list(fields.get("sources"))
        proof = _oracle_field_list(fields.get("proof"))
        tests = _oracle_field_list(fields.get("tests"))
        notes = str(fields.get("notes") or "")
        new_row = "| " + " | ".join([cap_id, _tick_cell(sources), _proof_cell(proof), _tick_cell(tests), notes]) + " |"
        if last_table_index is not None:
            out.insert(last_table_index, new_row)
        else:
            if out and out[-1].strip():
                out.append("")
            out.extend(
                [
                    "## Capabilities",
                    "",
                    "| Capability | Source modules | Proof | Tests | Notes |",
                    "|---|---|---|---|---|",
                    new_row,
                ]
            )
    rendered = "\n".join(out)
    if original.endswith("\n") or not original:
        rendered += "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    if rendered != original:
        atomic_write_text(path, rendered)
    return path


def write_oracle_decision(root: Path, cap_id: str, fields: Mapping[str, Any]) -> Path:
    """Write one oracle decision. Flag ON: that capability's file. Flag OFF: the shared oracle-map.md only."""
    if not flag_on():
        return _rewrite_assembled_oracle_row(root, cap_id, fields)
    path = oracle_decision_path(root, cap_id)
    held = _load_yaml(path)
    held.update(dict(fields))
    held["id"] = cap_id
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump_yaml(held))
    return path


def write_contract_decision(root: Path, cap_id: str, text: str) -> Path:
    path = contract_decision_path(root, cap_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, text if text.endswith("\n") else text + "\n")
    return path


def _assembled_ci(root: Path) -> dict[str, Any]:
    return _load_yaml(root / CI_ASSEMBLED)


def _split_ci_rows(root: Path) -> dict[str, dict[str, Any]]:
    rows: dict[str, dict[str, Any]] = {}
    folder = ci_surface_dir(root)
    if not folder.is_dir():
        return rows
    for path in sorted(folder.glob("*.yaml")):
        held = _load_yaml(path)
        for row in held.get("surfaces") or []:
            if isinstance(row, dict) and row.get("id"):
                rows[str(row["id"])] = row
    return rows


def _ordered_ci_surfaces(
    assembled: Mapping[str, Any], split_rows: Mapping[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    ordered: list[dict[str, Any]] = []
    seen: set[str] = set()
    for row in assembled.get("surfaces") or []:
        if not isinstance(row, dict) or not row.get("id"):
            continue
        cap = str(row["id"])
        ordered.append(dict(split_rows.get(cap) or row))
        seen.add(cap)
    for cap, row in split_rows.items():
        if cap not in seen:
            ordered.append(dict(row))
    return ordered


def _ci_surface_blocks(text: str) -> tuple[str, list[tuple[str, str]]]:
    marker = "\nsurfaces:\n"
    if marker not in text:
        return text, []
    head, rest = text.split(marker, 1)
    blocks: list[tuple[str, str]] = []
    current_id: str | None = None
    current: list[str] = []
    for line in rest.splitlines(keepends=True):
        if line.startswith("- id:"):
            if current_id is not None:
                blocks.append((current_id, "".join(current)))
            current_id = line.split(":", 1)[1].strip()
            current = [line]
        elif current_id is not None:
            current.append(line)
    if current_id is not None:
        blocks.append((current_id, "".join(current)))
    return head + marker, blocks


def _dump_ci_surface_row(row: Mapping[str, Any]) -> str:
    dumped = yaml.safe_dump([dict(row)], sort_keys=False, allow_unicode=True)
    return dumped if dumped.endswith("\n") else dumped + "\n"


def refresh_assembled_ci(root: Path) -> Path:
    path = root / CI_ASSEMBLED
    original = path.read_text(encoding="utf-8") if path.is_file() else ""
    assembled = _assembled_ci(root)
    split_rows = _split_ci_rows(root)
    surfaces = _ordered_ci_surfaces(assembled, split_rows) or list(assembled.get("surfaces") or [])
    held_surfaces = [row for row in (assembled.get("surfaces") or []) if isinstance(row, dict)]
    path.parent.mkdir(parents=True, exist_ok=True)
    if original and surfaces == held_surfaces:
        return path
    if original:
        head, blocks = _ci_surface_blocks(original)
        by_block = {cap: block for cap, block in blocks}
        held_by_id = {str(row.get("id")): row for row in held_surfaces if row.get("id")}
        rendered = [head]
        for row in surfaces:
            cap = str(row.get("id") or "")
            if cap in by_block and held_by_id.get(cap) == row:
                rendered.append(by_block[cap])
            else:
                rendered.append(_dump_ci_surface_row(row))
        text = "".join(rendered)
        if original.endswith("\n") and not text.endswith("\n"):
            text += "\n"
        atomic_write_text(path, text)
        return path
    payload = {
        "version": assembled.get("version", 1),
        "conventions": assembled.get("conventions")
        or {
            "pause_prefix": "PAUSE_",
            "enable_prefix": "ENABLE_",
            "master": "PAUSE_ALL_CI",
            "dispatch_ignores_pauses": True,
        },
        "grandfathered_names": assembled.get("grandfathered_names") or [],
        "surfaces": surfaces,
    }
    atomic_write_text(path, _dump_yaml(payload))
    return path


def write_ci_surface(root: Path, workflow: str, row: Mapping[str, Any]) -> Path:
    """Write one CI surface. Flag ON: that workflow's file, then refresh the assembled registry.
    Flag OFF: the shared ``ci-surfaces.yaml`` only."""
    held_row = dict(row)
    held_row.setdefault("workflow", workflow)
    assembled_path = root / CI_ASSEMBLED
    if not flag_on():
        assembled = _assembled_ci(root)
        surfaces = [item for item in (assembled.get("surfaces") or []) if isinstance(item, dict)]
        surfaces = [item for item in surfaces if item.get("id") != held_row.get("id")]
        surfaces.append(held_row)
        assembled["surfaces"] = surfaces
        assembled.setdefault("version", 1)
        assembled_path.parent.mkdir(parents=True, exist_ok=True)
        atomic_write_text(assembled_path, _dump_yaml(assembled))
        return assembled_path
    path = ci_surface_path(root, workflow)
    held = _load_yaml(path)
    rows = [item for item in (held.get("surfaces") or []) if isinstance(item, dict)]
    rows = [item for item in rows if item.get("id") != held_row.get("id")]
    rows.append(held_row)
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump_yaml({"workflow": workflow, "surfaces": rows}))
    refresh_assembled_ci(root)
    return path


def load_ci_surfaces(root: Path) -> dict[str, Any]:
    if flag_on() and ci_surface_dir(root).is_dir():
        assembled = _assembled_ci(root)
        split_rows = _split_ci_rows(root)
        surfaces = _ordered_ci_surfaces(assembled, split_rows)
        if surfaces:
            return {
                "version": assembled.get("version", 1),
                "conventions": assembled.get("conventions") or {},
                "grandfathered_names": assembled.get("grandfathered_names") or [],
                "surfaces": surfaces,
            }
    return _assembled_ci(root)


def _parse_budget_toml(text: str) -> dict[str, Any]:
    import tomllib

    return tomllib.loads(text) if text.strip() else {}


def _dump_budget_toml(defaults: Mapping[str, Any], lanes: Mapping[str, Any], work: Mapping[str, Any]) -> str:
    lines = ["[defaults]"]
    for key, value in defaults.items():
        lines.append(f"{key} = {value}")
    lines.append("")
    lines.append("[lanes]")
    for key, value in lanes.items():
        lines.append(f'"{key}" = {value}')
    lines.append("")
    lines.append("[work]")
    for key, value in work.items():
        lines.append(f'"{key}" = {value}')
    lines.append("")
    return "\n".join(lines)


def _budget_assignment(line: str) -> tuple[str, str] | None:
    stripped = line.strip()
    if not stripped or stripped.startswith("#") or stripped.startswith("[") or "=" not in stripped:
        return None
    key, _, value = stripped.partition("=")
    return key.strip().strip('"'), value.strip()


def _rewrite_budget_text(original: str, lanes: Mapping[str, Any], work: Mapping[str, Any]) -> str:
    table = ""
    seen_lanes: set[str] = set()
    seen_work: set[str] = set()
    out: list[str] = []
    for line in original.splitlines():
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            table = stripped[1:-1]
            out.append(line)
            continue
        parsed = _budget_assignment(line)
        if parsed is None:
            out.append(line)
            continue
        key, _value = parsed
        if table == "lanes" and key in lanes:
            out.append(f'"{key}" = {lanes[key]}')
            seen_lanes.add(key)
        elif table == "work" and key in work:
            out.append(f'"{key}" = {work[key]}')
            seen_work.add(key)
        else:
            out.append(line)
    missing_lanes = [key for key in lanes if key not in seen_lanes]
    missing_work = [key for key in work if key not in seen_work]
    if missing_lanes or missing_work:
        rebuilt: list[str] = []
        table = ""
        inserted_lanes = False
        inserted_work = False
        for line in out:
            stripped = line.strip()
            if stripped.startswith("[") and stripped.endswith("]"):
                if table == "lanes" and missing_lanes and not inserted_lanes:
                    rebuilt.extend(f'"{key}" = {lanes[key]}' for key in missing_lanes)
                    inserted_lanes = True
                if table == "work" and missing_work and not inserted_work:
                    rebuilt.extend(f'"{key}" = {work[key]}' for key in missing_work)
                    inserted_work = True
                table = stripped[1:-1]
            rebuilt.append(line)
        if table == "lanes" and missing_lanes and not inserted_lanes:
            rebuilt.extend(f'"{key}" = {lanes[key]}' for key in missing_lanes)
        if table == "work" and missing_work and not inserted_work:
            rebuilt.extend(f'"{key}" = {work[key]}' for key in missing_work)
        out = rebuilt
    text = "\n".join(out)
    if original.endswith("\n"):
        text += "\n"
    return text


def refresh_assembled_budgets(root: Path) -> Path:
    assembled_path = root / BUDGETS_ASSEMBLED
    original = assembled_path.read_text(encoding="utf-8") if assembled_path.is_file() else ""
    defaults: dict[str, Any] = {"single_station": 90, "full": 240}
    lanes: dict[str, Any] = {}
    work: dict[str, Any] = {}
    held: dict[str, Any] = {}
    if original:
        held = _parse_budget_toml(original)
        defaults = dict(held.get("defaults") or defaults)
        lanes = dict(held.get("lanes") or {})
        work = dict(held.get("work") or {})
    folder = budget_decision_dir(root)
    if folder.is_dir():
        lanes = {}
        work = {}
        for path in sorted(folder.glob("*.toml")):
            split = _parse_budget_toml(path.read_text(encoding="utf-8"))
            lanes.update(split.get("lanes") or {})
            work.update(split.get("work") or {})
        # Keep assembled key order, then append any new split keys.
        ordered_lanes: dict[str, Any] = {}
        for key in held.get("lanes") or {}:
            if key in lanes:
                ordered_lanes[key] = lanes[key]
        for key, value in lanes.items():
            ordered_lanes.setdefault(key, value)
        ordered_work: dict[str, Any] = {}
        for key in held.get("work") or {}:
            if key in work:
                ordered_work[key] = work[key]
        for key, value in work.items():
            ordered_work.setdefault(key, value)
        lanes, work = ordered_lanes, ordered_work
    assembled_path.parent.mkdir(parents=True, exist_ok=True)
    if original and dict(held.get("lanes") or {}) == lanes and dict(held.get("work") or {}) == work:
        return assembled_path
    if original:
        atomic_write_text(assembled_path, _rewrite_budget_text(original, lanes, work))
        return assembled_path
    atomic_write_text(assembled_path, _dump_budget_toml(defaults, lanes, work))
    return assembled_path


def write_budget_row(root: Path, station: str, lane: str, seconds: float, work: float) -> Path:
    assembled_path = root / BUDGETS_ASSEMBLED
    if not flag_on():
        original = assembled_path.read_text(encoding="utf-8") if assembled_path.is_file() else ""
        held = _parse_budget_toml(original) if original else {}
        lanes = dict(held.get("lanes") or {})
        work_rows = dict(held.get("work") or {})
        lanes[lane] = seconds
        work_rows[lane] = work
        assembled_path.parent.mkdir(parents=True, exist_ok=True)
        if original:
            atomic_write_text(assembled_path, _rewrite_budget_text(original, lanes, work_rows))
        else:
            atomic_write_text(
                assembled_path,
                _dump_budget_toml(held.get("defaults") or {"single_station": 90, "full": 240}, lanes, work_rows),
            )
        return assembled_path
    path = budget_decision_path(root, station)
    held = _parse_budget_toml(path.read_text(encoding="utf-8")) if path.is_file() else {}
    lanes = dict(held.get("lanes") or {})
    work_rows = dict(held.get("work") or {})
    lanes[lane] = seconds
    work_rows[lane] = work
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump_budget_toml({}, lanes, work_rows))
    refresh_assembled_budgets(root)
    return path


def load_budgets(root: Path) -> dict[str, Any]:
    if flag_on() and budget_decision_dir(root).is_dir():
        defaults: dict[str, Any] = {}
        lanes: dict[str, Any] = {}
        work: dict[str, Any] = {}
        assembled = root / BUDGETS_ASSEMBLED
        if assembled.is_file():
            held = _parse_budget_toml(assembled.read_text(encoding="utf-8"))
            defaults = dict(held.get("defaults") or {})
        for path in sorted(budget_decision_dir(root).glob("*.toml")):
            held = _parse_budget_toml(path.read_text(encoding="utf-8"))
            lanes.update(held.get("lanes") or {})
            work.update(held.get("work") or {})
        if lanes or work:
            return {"defaults": defaults, "lanes": lanes, "work": work}
    path = root / BUDGETS_ASSEMBLED
    if not path.is_file():
        return {}
    return _parse_budget_toml(path.read_text(encoding="utf-8"))


def seed_from_assembled(root: Path) -> dict[str, int]:
    """Split the live assembled registries into per-capability, per-workflow and per-station files."""
    counts = {"oracle": 0, "contract": 0, "ci": 0, "budgets": 0}
    oracle_text = (root / ORACLE_ASSEMBLED).read_text(encoding="utf-8") if (root / ORACLE_ASSEMBLED).is_file() else ""
    tables = _tables(oracle_text)
    for section in ("Capabilities", "Capabilities of other Specs this package realizes"):
        for cells in tables.get(section, []):
            sources = _tokens(cells.get("Source modules") or "")
            proof = [item.strip() for item in (cells.get("Proof") or "").split(",") if item.strip()]
            tests = _tokens(cells.get("Tests") or "")
            notes = cells.get("Notes") or ""
            for cap_id in _ids_in(cells.get("Capability") or ""):
                write_oracle_decision(
                    root,
                    cap_id,
                    {"sources": sources, "proof": proof, "tests": tests, "notes": notes},
                )
                counts["oracle"] += 1
    contract_text = (
        (root / CONTRACT_ASSEMBLED).read_text(encoding="utf-8") if (root / CONTRACT_ASSEMBLED).is_file() else ""
    )
    by_cap: dict[str, list[str]] = {}
    for line in contract_text.splitlines():
        for cap_id in _ids_in(line):
            by_cap.setdefault(cap_id, []).append(line)
        for cap_id in _QUALIFIED_RE.findall(line):
            by_cap.setdefault(cap_id, [])
            if line not in by_cap[cap_id]:
                by_cap[cap_id].append(line)
    if "STEWRD-CAP-220" not in by_cap:
        by_cap["STEWRD-CAP-220"] = ["STEWRD-CAP-220: derived registries. Flag `pyforge.steward.derived_registries`."]
    for cap_id, lines in sorted(by_cap.items()):
        body = f"# Contract — {cap_id}\n\n" + "\n".join(lines) + "\n"
        write_contract_decision(root, cap_id, body)
        counts["contract"] += 1
    assembled_ci = _assembled_ci(root)
    grouped: dict[str, list[dict[str, Any]]] = {}
    for row in assembled_ci.get("surfaces") or []:
        if not isinstance(row, dict):
            continue
        workflow = str(row.get("workflow") or "")
        if not workflow:
            continue
        grouped.setdefault(workflow, []).append(row)
    for workflow, rows in grouped.items():
        path = ci_surface_path(root, workflow)
        path.parent.mkdir(parents=True, exist_ok=True)
        atomic_write_text(path, _dump_yaml({"workflow": workflow, "surfaces": rows}))
        counts["ci"] += 1
    assembled_budgets = root / BUDGETS_ASSEMBLED
    if assembled_budgets.is_file():
        held = _parse_budget_toml(assembled_budgets.read_text(encoding="utf-8"))
        by_station: dict[str, dict[str, dict[str, Any]]] = {}
        for table in ("lanes", "work"):
            for label, value in (held.get(table) or {}).items():
                station = str(label).rpartition("@")[2] or "guild"
                by_station.setdefault(station, {"lanes": {}, "work": {}})
                by_station[station][table][str(label)] = value
        for station, tables_held in by_station.items():
            path = budget_decision_path(root, station)
            path.parent.mkdir(parents=True, exist_ok=True)
            atomic_write_text(
                path,
                _dump_budget_toml({}, tables_held.get("lanes") or {}, tables_held.get("work") or {}),
            )
            counts["budgets"] += 1
    return counts
