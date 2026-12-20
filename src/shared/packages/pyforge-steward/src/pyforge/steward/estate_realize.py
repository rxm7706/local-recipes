"""``steward estate realize`` — re-apply side-effect installs after pin moves (Story 100.5)."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Protocol

import yaml
from pyforge.core.loop_home import loop_home_root

from .estate import (
    EstateDeps,
    SubprocessRunner,
    _bmad_locked_ref,
    _ensure_flag,
    _list_journals,
    _load_journal,
    _production_deps,
    _write_journal,
)
from .interfaces import DutyResult

REGISTER_REL = Path("docs/governance/realization-register.yaml")


class _Completed(Protocol):
    args: list[str] | str
    returncode: int
    stdout: str
    stderr: str


@dataclass
class RealizeDeps:
    root: Path
    runner: SubprocessRunner
    flag_on: Callable[[], bool] = field(default=lambda: True)
    enforce_require: bool = True
    loop_homes: Callable[[], list[Path]] = field(default=list)
    platform: Callable[[], str] = field(default=lambda: "linux-64")
    in_linked_worktree: Callable[[], bool] = field(default=lambda: False)


def linked_worktree(root: Path) -> bool:
    """True when ``root`` is a linked worktree, whose git hooks belong to every checkout."""

    def rev_parse(flag: str) -> Path | None:
        proc = subprocess.run(  # noqa: S603
            ["git", "-C", str(root), "rev-parse", flag],  # noqa: S607
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            return None
        return (root / proc.stdout.strip()).resolve()

    git_dir, common = rev_parse("--git-dir"), rev_parse("--git-common-dir")
    return git_dir is not None and common is not None and git_dir != common


def _load_register(root: Path) -> dict[str, Any]:
    path = root / REGISTER_REL
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected mapping")
    return data


def _rows_by_package(data: dict[str, Any]) -> dict[str, dict[str, Any]]:
    rows = data.get("rows") or []
    return {str(r["package"]): r for r in rows if isinstance(r, dict) and r.get("package")}


def packages_moved_in_journal(journal: dict[str, Any]) -> set[str]:
    moved: set[str] = set()
    for move in journal.get("moves") or []:
        if isinstance(move, dict) and move.get("package"):
            frm = str(move.get("from") or "")
            to = str(move.get("to") or "")
            if frm != to:
                moved.add(str(move["package"]))
    return moved


def realize_due_packages(journal: dict[str, Any], register: dict[str, Any], *, all_rows: bool) -> list[str]:
    by_pkg = _rows_by_package(register)
    if all_rows:
        return sorted(by_pkg)
    moved = packages_moved_in_journal(journal)
    return sorted(pkg for pkg in moved if pkg in by_pkg)


def _locked_version(root: Path, env: str, package: str, platform: str) -> str | None:
    scripts = root / "scripts"
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    from pin_policy_lib import locked_version_in_env  # noqa: PLC0415

    lock_path = root / "pixi.lock"
    if not lock_path.is_file():
        return None
    lock = _lock_document(lock_path)
    ver = locked_version_in_env(lock, env, package, platform=platform)
    return str(ver) if ver is not None else None


#: PyYAML's C safe loader where libyaml is built in, else the pure-Python one: the same safe construction, about five
#: times faster on the 4 MB ``pixi.lock`` (Story 117.14).
_SAFE_LOADER: Any = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

#: The parsed lockfile per path, with the size and modification time it was read at; a changed file is read again.
_LOCK_DOCUMENTS: dict[str, tuple[bytes, Any]] = {}


def _lock_document(lock_path: Path) -> Any:
    """``pixi.lock`` parsed once per content (Story 117.14).

    A realize run asks for one locked version per register row, and each ask used to parse the whole lockfile again.
    The file is read and hashed on every ask, which costs milliseconds, and parsed only when its bytes changed: size
    and modification time alone would serve a stale document for a same-size rewrite inside one clock tick. The
    cached document is shared: callers read it and never change it.
    """
    raw = lock_path.read_bytes()
    digest = hashlib.blake2b(raw, digest_size=16).digest()
    key = str(lock_path.resolve())
    held = _LOCK_DOCUMENTS.get(key)
    if held is not None and held[0] == digest:
        return held[1]
    document = yaml.load(raw.decode("utf-8"), Loader=_SAFE_LOADER)  # noqa: S506 -- a safe loader
    _LOCK_DOCUMENTS[key] = (digest, document)
    return document


def _yaml_dotted_get(doc: dict[str, Any], dotted: str) -> str | None:
    cur: object = doc
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return None
        cur = cur[part]
    return str(cur) if cur is not None else None


def _probe_locked_version_file(root: Path, probe: dict[str, Any], env: str, platform: str, *, package: str) -> str:
    rel = str(probe.get("path") or "")
    key = str(probe.get("key") or "")
    path = root / rel
    if not path.is_file():
        return "missing"
    # A v7 install record is TOML (``.agents/skills/bmod-core-tools/bmod.toml``, Story 165.2); the rest are YAML. A file
    # that is not UTF-8 or does not parse holds no version the probe can read: ``missing`` (DW-steward-165-2-5).
    try:
        text = path.read_text(encoding="utf-8")
        doc = tomllib.loads(text) if path.suffix == ".toml" else yaml.safe_load(text)
    except UnicodeDecodeError, tomllib.TOMLDecodeError, yaml.YAMLError:
        return "missing"
    if not isinstance(doc, dict):
        return "missing"
    installed = _yaml_dotted_get(doc, key) if key else None
    if installed is None:
        return "missing"
    locked = _locked_version(root, env, package, platform)
    if locked is None:
        return "missing"
    return "live" if str(installed) == str(locked) else "stale"


def _in_env(env: str, argv: list[Any], *, install: bool = False) -> list[str]:
    """Run a register argv inside the row's pixi env, as an executable (``-x``), never a task.

    Register steps and probes name bare tools (``osv-scanner``, ``pre-commit``); each row's
    ``env`` says where they live, and the calling env (pyforge-steward) carries only some.
    A probe runs ``--as-is``: it never installs or syncs the env, so an env behind its lock
    reads stale or missing instead of being brought current by the probe itself. A realize
    step runs ``--frozen`` and may install the env from the lock, which is realizing it.
    """
    mode = "--frozen" if install else "--as-is"
    return ["pixi", "run", mode, "-x", "-e", env, *(str(part) for part in argv)]


def _probe_locked_version_command(deps: RealizeDeps, probe: dict[str, Any], env: str, package: str) -> str:
    cmd = probe.get("command")
    if isinstance(cmd, str):
        cmd = shlex_split(cmd)
    if not isinstance(cmd, list) or not cmd:
        return "missing"
    proc = _run_in_env(deps, env, cmd)
    if proc is None or proc.returncode != 0:
        return "missing"
    out = (proc.stdout or proc.stderr or "").strip()
    locked = _locked_version(deps.root, env, package, deps.platform())
    if locked is None:
        return "missing"
    if locked in out or out.endswith(locked):
        return "live"
    # semver loose: first token on last line
    m = re.search(r"(\d+\.\d+\.\d+(?:\.\d+)?)", out)
    if m and m.group(1) == ".".join(locked.split(".")[0:3]):
        return "live"
    if m and locked.startswith(m.group(1).rsplit(".", 1)[0]):
        return "live"
    if m and m.group(1) in locked:
        return "live"
    return "stale" if out else "missing"


def shlex_split(text: str) -> list[str]:
    import shlex

    return shlex.split(text)


def _parse_seed_kit(stdout: str) -> list[dict[str, Any]]:
    try:
        payload = json.loads(stdout)
    except json.JSONDecodeError:
        return []
    result = payload.get("result") if isinstance(payload, dict) else None
    if not isinstance(result, dict):
        return []
    kit = result.get("kit")
    return kit if isinstance(kit, list) else []


def _run_in_env(deps: RealizeDeps, env: str, argv: list[Any], *, install: bool = False) -> _Completed | None:
    try:
        return deps.runner(_in_env(env, argv, install=install), deps.root)
    except OSError:
        return None


def _probe_kit_ok(deps: RealizeDeps, probe: dict[str, Any], env: str) -> str:
    proc = _run_in_env(deps, env, ["pyforge", "marshal", "seed", "check", "--json"])
    if proc is None:
        return "missing"
    kit = _parse_seed_kit(proc.stdout or "")
    if not kit:
        return "missing"
    item_id = str(probe.get("item") or "")
    for entry in kit:
        if not isinstance(entry, dict):
            continue
        if str(entry.get("item")) != item_id:
            continue
        status = str(entry.get("status") or "")
        if status in ("ok", "layer-off"):
            return "live"
        if status == "missing":
            return "missing"
        return "stale"
    return "missing"


def _probe_stage_ok(deps: RealizeDeps, probe: dict[str, Any], env: str) -> str:
    proc = _run_in_env(deps, env, ["pyforge", "steward", "suite", "pipeline-truth", "--json"])
    if proc is None:
        return "missing"
    if proc.returncode != 0 and not (proc.stdout or "").strip():
        return "missing"
    try:
        data = json.loads(proc.stdout or "{}")
    except json.JSONDecodeError:
        return "missing"
    packages = data.get("packages", data)
    member = str(probe.get("member") or "")
    stages = probe.get("stages") or ["installed", "wired"]
    for pkg in packages if isinstance(packages, list) else []:
        if not isinstance(pkg, dict) or str(pkg.get("name")) != member:
            continue
        for stage in stages:
            cell = pkg.get(stage)
            if isinstance(cell, dict):
                # pipeline-truth's verdict per stage is its `ok`; `value` is the evidence
                # (a version for installed, present/runnable/wired/n/a for wired).
                if "ok" in cell:
                    if cell["ok"] is not True:
                        return "stale"
                    continue
                val = str(cell.get("value") or "").lower()
                if val not in ("ok", "green", "true", "wired", "installed"):
                    return "stale"
            elif cell is False:
                return "stale"
        return "live"
    return "missing"


def _probe_exit_0(deps: RealizeDeps, probe: dict[str, Any], env: str) -> str:
    cmd = probe.get("command")
    if isinstance(cmd, str):
        cmd = shlex_split(cmd)
    if not isinstance(cmd, list) or not cmd:
        return "missing"
    proc = _run_in_env(deps, env, cmd)
    if proc is None:
        return "missing"
    return "live" if proc.returncode == 0 else "stale"


def _probe_import(deps: RealizeDeps, probe: dict[str, Any], env: str) -> str:
    cmd = str(probe.get("command") or "")
    if not cmd:
        return "missing"
    proc = _run_in_env(deps, env, ["python", "-c", cmd])
    if proc is None:
        return "missing"
    return "live" if proc.returncode == 0 else "missing"


def run_probe(deps: RealizeDeps, row: dict[str, Any], *, package: str) -> str:
    probe = row.get("probe") or {}
    expect = str(probe.get("expect") or "")
    env = str(row.get("env") or "pyforge-guild")
    if expect == "locked-version":
        if probe.get("path"):
            return _probe_locked_version_file(deps.root, probe, env, deps.platform(), package=package)
        return _probe_locked_version_command(deps, probe, env, package)
    if expect == "kit-ok":
        return _probe_kit_ok(deps, probe, env)
    if expect == "stage-ok":
        return _probe_stage_ok(deps, probe, env)
    if expect == "exit-0":
        return _probe_exit_0(deps, probe, env)
    if expect == "import-probe":
        return _probe_import(deps, probe, env)
    return "missing"


def _realize_steps_for_row(deps: RealizeDeps, row: dict[str, Any]) -> list[list[str]]:
    realize = row.get("realize") or {}
    steps = list(realize.get("steps") or [])
    if realize.get("per_loop_home"):
        out: list[list[str]] = []
        for home in deps.loop_homes():
            slug = home.name
            out.append(["pyforge", "marshal", "refresh", "--project", slug])
        out.append([sys.executable, "scripts/pin_policy_check.py", "--fan-out", "--json"])
        return out
    return [list(s) for s in steps if s]


def _module_set_core(root: Path) -> tuple[str, str] | None:
    """``(ref, commit)`` the module set pins BMAD-METHOD's rows at (Story 164.1), or ``None`` when it cannot be read
    or its rows disagree. A BMAD move names an upstream tag or commit; the conda version names neither (Story 165.2)."""
    from .upgrade import UpgradeError, read_module_set, select_rows  # noqa: PLC0415

    try:
        rows = select_rows(read_module_set(root)[1], None)
    except UpgradeError:
        return None
    pins = {(row.ref, row.commit) for row in rows}
    return next(iter(pins)) if len(pins) == 1 and next(iter(pins))[0] else None


def _bmad_ref_already_locked(deps: RealizeDeps) -> bool:
    """Whether the lock already holds BMAD-METHOD's skills at the module set's one ref. The register's step is the add
    form at that ref, which installs nothing then, and the apply refuses an apply that changes nothing beside the
    module set (``zero_diff``, trap 12): realize reports the row unchanged and runs no apply (operator ruling
    2026-12-18 (dp), DW-steward-165-2-2)."""
    core = _module_set_core(deps.root)
    return core is not None and core[0] == _bmad_locked_ref(deps.root, "bmad-method")


def bmad_row(deps: RealizeDeps) -> dict[str, str]:
    """The BMAD row realize prints (Story 165.2), read from the lock and the module set: the conda package's locked
    version, the module set's ref and commit for BMAD-METHOD, and the ref the lock holds its skills at."""
    core = _module_set_core(deps.root)
    return {
        "package": "bmad-method",
        "conda_locked": _locked_version(deps.root, "pyforge-guild", "bmad-method", deps.platform()) or "unknown",
        "module_set_ref": core[0] if core else "unknown",
        "module_set_commit": core[1] if core else "unknown",
        "skills_locked": _bmad_locked_ref(deps.root, "bmad-method"),
    }


def _bmad_row_line(row: dict[str, str]) -> str:
    return (
        f"{row['package']}: conda locked {row['conda_locked']} (pyforge-guild); module set {row['module_set_ref']} at "
        f"{row['module_set_commit'][:12]}; skills-lock {row['skills_locked']}"
    )


def _run_bmad_preflight(deps: RealizeDeps) -> dict[str, Any]:
    block: dict[str, Any] = {}
    core = _module_set_core(deps.root)
    target = core[0] if core else None
    if target is None:
        block["preflight_exit"] = None
        block["preflight_error"] = "the module set pins no one ref for bmad-code-org/BMAD-METHOD"
    else:
        pre = _run_in_env(deps, "pyforge-guild", ["pyforge", "steward", "upgrade", "bmad-core", "--target", target])
        block["preflight_exit"] = None if pre is None else pre.returncode
        block["preflight_target"] = target
    fan = deps.runner([sys.executable, "scripts/pin_policy_check.py", "--fan-out", "--json"], deps.root)
    block["fan_out_exit"] = fan.returncode
    if (fan.stdout or "").strip():
        try:
            block["fan_out"] = json.loads(fan.stdout)
        except json.JSONDecodeError:
            block["fan_out_raw"] = fan.stdout.strip()
    return block


def run_realize(
    deps: RealizeDeps,
    *,
    plan: bool,
    yes: bool,
    all_rows: bool,
    journal_path: Path | None,
) -> DutyResult:
    estate = EstateDeps(
        root=deps.root,
        runner=deps.runner,
        flag_on=deps.flag_on,
        enforce_require=deps.enforce_require,
        platform=deps.platform,
    )
    refused = _ensure_flag(estate)
    if refused is not None:
        return refused

    register = _load_register(deps.root)
    if journal_path is None:
        journals = _list_journals(deps.root)
        journal_path = journals[-1] if journals else None
    journal: dict[str, Any] = _load_journal(journal_path) if journal_path and journal_path.is_file() else {"moves": []}

    due = realize_due_packages(journal, register, all_rows=all_rows)
    by_pkg = _rows_by_package(register)
    lines: list[str] = []
    entries: dict[str, Any] = {}
    bmad_block: dict[str, Any] | None = None

    if plan:
        for pkg in due:
            lines.append(pkg)
        return DutyResult(
            ok=True,
            summary="\n".join(lines) if lines else "estate realize --plan: nothing due",
            details={"due": due, "plan": True},
        )

    for pkg in due:
        row = by_pkg[pkg]
        realize_state = "none"
        steps = _realize_steps_for_row(deps, row)
        operator_gate = bool((row.get("realize") or {}).get("operator_gate"))
        if not steps:
            realize_state = "none"
        elif operator_gate and not yes:
            realize_state = "skipped-operator-gate"
        elif (row.get("realize") or {}).get("primary_checkout_only") and deps.in_linked_worktree():
            # git hooks are shared by every checkout; installing them from a worktree points
            # them at that worktree's interpreter, which a workspace clean then deletes.
            realize_state = "skipped-worktree"
        elif pkg == "bmad-method" and _bmad_ref_already_locked(deps):
            realize_state = "unchanged"
        else:
            realize_state = "ran"
            env = str(row.get("env") or "pyforge-guild")
            # {locked}: the version the refresh locked; {module_set_ref}: the module set's ref for BMAD-METHOD.
            core = _module_set_core(deps.root)
            values = {
                "{locked}": _locked_version(deps.root, env, pkg, deps.platform()),
                "{module_set_ref}": core[0] if core else None,
            }
            for argv in steps:
                wanted = [key for key in values if any(key in str(part) for part in argv)]
                if any(values[key] is None for key in wanted):
                    realize_state = "failed"
                    break
                for key in wanted:
                    argv = [str(part).replace(key, str(values[key])) for part in argv]
                proc = _run_in_env(deps, env, argv, install=True)
                if proc is None or proc.returncode != 0:
                    realize_state = "failed"
                    break

        probe_state = run_probe(deps, row, package=pkg)
        from_v = ""
        to_v = ""
        for move in journal.get("moves") or []:
            if isinstance(move, dict) and move.get("package") == pkg:
                from_v = str(move.get("from") or "")
                to_v = str(move.get("to") or "")
        entries[pkg] = {
            "package": pkg,
            "from": from_v,
            "to": to_v,
            "platform": deps.platform(),
            "realize": realize_state,
            "probe": probe_state,
        }

        if pkg == "bmad-method" and (pkg in packages_moved_in_journal(journal) or all_rows):
            bmad_block = _run_bmad_preflight(deps)
        if row.get("class") == "module" and probe_state == "stale":
            entries[pkg]["suite_advance"] = "operator: steward suite advance"

    if journal_path and journal_path.is_file():
        doc = _load_journal(journal_path)
        doc["realize"] = entries
        if bmad_block is not None:
            doc.setdefault("bmad", {})
            if isinstance(doc["bmad"], dict):
                doc["bmad"]["realize_preflight"] = bmad_block
        _write_journal(journal_path, doc, deps.root)

    bmad = bmad_row(deps)
    summary = f"estate realize: {len(due)} row(s)\n{_bmad_row_line(bmad)}"
    return DutyResult(ok=True, summary=summary, details={"due": due, "realize": entries, "bmad": bmad})


def compute_realize_due_for_refresh(root: Path, moves: list[dict[str, Any]]) -> list[str]:
    try:
        register = _load_register(root)
    except OSError, ValueError, yaml.YAMLError, FileNotFoundError:
        return []
    journal = {"moves": moves}
    return realize_due_packages(journal, register, all_rows=False)


def default_loop_homes() -> list[Path]:
    from .upgrade import _list_loop_homes  # noqa: PLC0415

    return _list_loop_homes(loop_home_root())


def production_realize_deps(root: Path) -> RealizeDeps:
    base = _production_deps(root)
    return RealizeDeps(
        root=root,
        runner=base.runner,
        flag_on=base.flag_on,
        enforce_require=base.enforce_require,
        loop_homes=default_loop_homes,
        platform=base.platform,
        in_linked_worktree=lambda: linked_worktree(root),
    )
