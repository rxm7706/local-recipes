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
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import yaml
from pyforge.core.atomic_write import atomic_write_text

from .capability_registries import FLAG, flag_on

__all__ = ["FLAG"]
from .root_layout import STEWARD_PACKAGE_DIR

STEWARD_SPEC = Path("_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward")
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
    return oracle_decision_dir(root) / f"{cap_id}.yaml"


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


def write_oracle_decision(root: Path, cap_id: str, fields: Mapping[str, Any]) -> Path:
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


def refresh_assembled_ci(root: Path) -> Path:
    assembled = _assembled_ci(root)
    surfaces: list[dict[str, Any]] = []
    folder = ci_surface_dir(root)
    if folder.is_dir():
        for path in sorted(folder.glob("*.yaml")):
            held = _load_yaml(path)
            rows = held.get("surfaces") or []
            if isinstance(rows, list):
                surfaces.extend(row for row in rows if isinstance(row, dict))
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
        "surfaces": surfaces or assembled.get("surfaces") or [],
    }
    path = root / CI_ASSEMBLED
    path.parent.mkdir(parents=True, exist_ok=True)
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
        surfaces: list[dict[str, Any]] = []
        for path in sorted(ci_surface_dir(root).glob("*.yaml")):
            held = _load_yaml(path)
            rows = held.get("surfaces") or []
            if isinstance(rows, list):
                surfaces.extend(row for row in rows if isinstance(row, dict))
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


def refresh_assembled_budgets(root: Path) -> Path:
    assembled_path = root / BUDGETS_ASSEMBLED
    defaults: dict[str, Any] = {"single_station": 90, "full": 240}
    lanes: dict[str, Any] = {}
    work: dict[str, Any] = {}
    if assembled_path.is_file():
        held = _parse_budget_toml(assembled_path.read_text(encoding="utf-8"))
        defaults = dict(held.get("defaults") or defaults)
        lanes = dict(held.get("lanes") or {})
        work = dict(held.get("work") or {})
    folder = budget_decision_dir(root)
    if folder.is_dir():
        lanes = {}
        work = {}
        for path in sorted(folder.glob("*.toml")):
            held = _parse_budget_toml(path.read_text(encoding="utf-8"))
            lanes.update(held.get("lanes") or {})
            work.update(held.get("work") or {})
    assembled_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(assembled_path, _dump_budget_toml(defaults, lanes, work))
    return assembled_path


def write_budget_row(root: Path, station: str, lane: str, seconds: float, work: float) -> Path:
    path = budget_decision_path(root, station)
    held = _parse_budget_toml(path.read_text(encoding="utf-8")) if path.is_file() else {}
    lanes = dict(held.get("lanes") or {})
    work_rows = dict(held.get("work") or {})
    lanes[lane] = seconds
    work_rows[lane] = work
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, _dump_budget_toml({}, lanes, work_rows))
    if flag_on():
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
