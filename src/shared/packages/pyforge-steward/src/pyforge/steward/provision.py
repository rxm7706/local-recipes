"""Steward's `provision` duty-adapter module (AD-1/AD-5) — Epic 3's single
file, mirrors `deploy.py`'s "one module per duty" precedent.

Epic 3 is a thin CLI face over the existing pixi estate and
`scripts/bmad-loop-worktree` — this module never reimplements pixi's own
environment-resolution logic, nor `bmad-loop-worktree`'s own worktree
provisioning (AD-1/AD-5). Every primitive below is either a read of
`pixi.toml`'s own declared `[environments]` table, or a thin `subprocess`
wrap of the real `pixi`/`bmad-loop-worktree` binaries.

Story 3.1 slice: `load_pixi_environments` (a read-only `tomllib` parse of
`pixi.toml`'s `[environments]` table — name -> composing features, handling
both the shorthand list form and the explicit `{ features = [...] }` table
form) and `materialize_environment` (a `pixi install -e <name>` subprocess
wrap). Wired as `steward provision --env <name>`.

Story 5.1 RETIRED the Story 3.2 slice. `provision --runner bmad-loop` used to
wrap the LEGACY `scripts/bmad-loop-worktree`; `marshal init` is a strict
superset (worktree + marker/symlink agreement + the pyforge-marshal:AD-11 never-write proof +
an idempotent step report), so two stations were shipping two ways to make the
same thing, one of them the weaker one. `--runner` now REPORTS and points at
`marshal init <slug>`; it never provisions. `run_bmad_loop_worktree` and its
stdout parser are deleted rather than left importable — a retirement that
leaves the old path callable is a deprecation, not a removal.
`_BMAD_LOOP_WORKTREE_RELATIVE_PATH` survives: `repo_root()` locates the
monorepo by finding that script, which is unrelated to running it.

Story 3.3 slice: `format_environments` — read-only text/`--json` rendering
of `load_pixi_environments`'s own output. Wired as `steward provision
--list [--json]`.

Story 3.4 slice: `check_environment_sync` — the same sync gate as the former
staged-recipes linter step (read `environment.yaml`, run `pixi project export
conda-environment -e build`, compare both `.rstrip()`'d) rather than
reimplementing the comparison a second way (AD-1). Wired as `steward provision
--verify` (Story 99.7 retired the linter workflows; this duty owns the check).

Module provisioning (`--module`, Epic 6; the present mechanism is Story
165.3's): a module is its row in `docs/governance/bmad-module-set.toml`, and
`provision_row` installs the skills of a row that the lock does not hold,
through the Skills CLI the locked `bmad-method` package carries. Steward
never reimplements that installer (AD-1).

Story 173.2 (STEWRD-CAP-214) RETIRED the mechanism before it: the setup-skill
scripts of `bmad-builder` (Story 6.1), the `*-install` entry points of the TEA,
CIS, utility-skills and manticore conda packages (Story 15.3), the code that
wrote the 6.x roster in `_bmad/custom/config.toml` and read it back (its tables
stay there), and the copy of a labs skill out of its conda package (Story 46.5).
No locked package holds those installers since the bmad packages that only
SelfExplainML holds left the lock, so the backends are deleted rather than left
to fail, as `--runner`'s was. A tree with no module set is refused by name.

`--list-modules` (Story 6.2): `module_install_states`, a read-only reading of
the tree's v7 install record, and `format_module_states`, which mirrors
`format_environments`'s own text/`--json` split.

`--plugin labs --skill <name>` (Story 46.5): the plugin-path class installs
exactly ONE named skill per invocation, from the plugin's row, gated by a
fixed three-name operator consent list (`_LABS_CONSENT_SKILLS`, the 2026-09-06
decision as amended 2026-12-27, register row 10 and its § 2) -- any other skill
the row's source ships is refused.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import signal
import subprocess
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from pyforge.core import planning_store
from pyforge.core.atomic_write import atomic_write
from pyforge.core.errors import PyforgeError

from . import skill_tree
from .interfaces import DutyResult

# ── Repo-root resolution (mirrors `deploy.py`'s/`keys.py`'s own walk-up
# precedent, keyed on a marker unique to the repo root that THIS duty
# actually cares about — `pixi.toml` itself is NOT a safe marker, because
# `src/shared/packages/pyforge-steward/pixi.toml` is a second, unrelated
# pixi.toml belonging to this very package, which a naive walk-up would hit
# FIRST when searching from this file's own location) ─────────────────────

_BMAD_LOOP_WORKTREE_RELATIVE_PATH = Path("scripts/bmad-loop-worktree")
_PIXI_TOML_RELATIVE_PATH = Path("pixi.toml")
_ENVIRONMENT_YAML_RELATIVE_PATH = Path("environment.yaml")


def repo_root() -> Path:
    """Return the local-recipes checkout root.

    Walks up from this file's own resolved location looking for
    `scripts/bmad-loop-worktree` — unlike `pixi.toml`, that path exists
    exactly once in this repo, at the true root, so it cannot be confused
    with the package-local `pixi.toml` this very module ships alongside.
    """
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / _BMAD_LOOP_WORKTREE_RELATIVE_PATH).is_file():
            return ancestor
    raise RuntimeError(
        f"provision.py: could not locate {_BMAD_LOOP_WORKTREE_RELATIVE_PATH} "
        f"by walking up from {here} — this module must live inside a "
        "local-recipes checkout."
    )


# ── Environment inventory (FR-12, Story 3.1) ────────────────────────────────


def load_pixi_environments(*, cwd: str | Path) -> dict[str, tuple[str, ...]]:
    """Parse `pixi.toml`'s `[environments]` table into `{name: features}`.

    Read-only — Steward never writes to `pixi.toml` (AD-5). Handles both
    shapes pixi's own manifest allows: the shorthand list form (`name =
    ["feat1", "feat2"]`, where the list doubles as both the environment's
    membership and its feature composition) and the explicit table form
    (`name = { features = [...], no-default-feature = true }`). An entry of
    neither shape degrades to an empty feature tuple rather than raising —
    this primitive reports what pixi.toml declares, it does not validate
    pixi's own manifest schema (that is `pixi`'s job, exercised the moment
    `materialize_environment` actually shells out to it).

    Raises `FileNotFoundError` if `pixi.toml` doesn't exist at `cwd`, and
    `tomllib.TOMLDecodeError` for a malformed manifest — both propagated,
    not swallowed.
    """
    pixi_toml = Path(cwd) / _PIXI_TOML_RELATIVE_PATH
    with pixi_toml.open("rb") as f:
        document = tomllib.load(f)
    raw = document.get("environments", {})
    environments: dict[str, tuple[str, ...]] = {}
    for name, value in raw.items():
        if isinstance(value, list):
            environments[name] = tuple(value)
        elif isinstance(value, dict):
            environments[name] = tuple(value.get("features", ()))
        else:
            environments[name] = ()
    return environments


def format_environments(environments: dict[str, tuple[str, ...]], *, as_json: bool) -> str:
    """Render `environments` for `steward provision --list`.

    `as_json=True`: a JSON object, `{name: [features...]}`, sorted by name —
    `{}` for no environments, the correct machine-parseable empty state.
    `as_json=False`: an aligned text table (name + composing features); a
    plain sentence for no environments.
    """
    if as_json:
        return json.dumps({name: list(environments[name]) for name in sorted(environments)}, indent=2)
    if not environments:
        return "provision --list: no environments found in pixi.toml"
    width = max(len(name) for name in environments)
    lines = [f"{name:<{width}}  {', '.join(environments[name])}" for name in sorted(environments)]
    return "\n".join(lines)


# ── Environment materialization (FR-12, Story 3.1) ──────────────────────────


def materialize_environment(name: str, *, cwd: str | Path) -> subprocess.CompletedProcess[str]:
    """`pixi install -e <name>` as a subprocess (AD-1/AD-5) — no reimplemented
    environment-resolution logic; this only shells out to the real `pixi`
    binary. `cwd` is the pixi project root to install into — the main repo
    root for `--env`, or a freshly provisioned worktree for `--runner
    bmad-loop --env` (Story 3.2).

    Raises `subprocess.CalledProcessError` on a non-zero exit — propagated,
    not swallowed — caught only at `ProvisionDuty`'s boundary.
    """
    return subprocess.run(
        ["pixi", "install", "-e", name],
        cwd=str(cwd),
        check=True,
        capture_output=True,
        text=True,
    )


# ── Runner provisioning (FR-13, Story 3.2) ──────────────────────────────────


def _run_list(ns: argparse.Namespace) -> DutyResult:
    """`provision --list [--json]` (Story 3.3)."""
    root = repo_root()
    environments = load_pixi_environments(cwd=root)
    return DutyResult(ok=True, summary=format_environments(environments, as_json=getattr(ns, "json", False)))


# ── Sync-gate check (FR-15, Story 3.4) ──────────────────────────────────────

_SYNC_EXPORT_CMD: tuple[str, ...] = ("pixi", "project", "export", "conda-environment", "-e", "build")


def check_environment_sync(*, cwd: str | Path) -> tuple[bool, str]:
    """Sync-gate check (Story 3.4 / FR-15; linter workflows retired in 99.7).

    Reads `environment.yaml`, runs `pixi project export conda-environment -e
    build`, and compares both `.rstrip()`'d — the same recipe the staged-recipes
    linter used before retirement (AD-1: one comparison, never two).

    Returns `(in_sync, diff_text)`. `diff_text` is empty when in sync,
    otherwise a unified diff (`environment.yaml` vs. the freshly exported
    text).

    Raises `FileNotFoundError` if `environment.yaml` doesn't exist at `cwd`,
    and `subprocess.CalledProcessError` if `pixi project export` itself
    fails — both propagated, not swallowed.
    """
    root = Path(cwd)
    original = (root / _ENVIRONMENT_YAML_RELATIVE_PATH).read_text(encoding="utf-8").rstrip()
    exported = subprocess.run(
        list(_SYNC_EXPORT_CMD),
        cwd=str(root),
        check=True,
        capture_output=True,
        text=True,
    ).stdout.rstrip()
    if original == exported:
        return True, ""
    diff = "".join(
        difflib.unified_diff(
            original.splitlines(keepends=True),
            exported.splitlines(keepends=True),
            fromfile="environment.yaml",
            tofile="pixi project export conda-environment -e build",
        )
    )
    return False, diff


def _run_verify(ns: argparse.Namespace) -> DutyResult:  # noqa: ARG001 -- no flags yet
    """`provision --verify` (Story 3.4)."""
    root = repo_root()
    in_sync, diff = check_environment_sync(cwd=root)
    if in_sync:
        return DutyResult(ok=True, summary="provision --verify: environment.yaml is in sync with pixi.toml")
    return DutyResult(
        ok=False,
        summary=(
            "provision --verify: environment.yaml is out of sync with pixi.toml. "
            "Fix by running `pixi project export conda-environment -e build > "
            f"environment.yaml`.\n{diff}"
        ),
    )


# ── Module and plugin provisioning (Story 165.3, STEWRD-CAP-196) ────────────
#
# A module is provisioned by its row in the module set, through the Skills CLI the locked `bmad-method` carries (see
# `provision_row` below). The 6.x way, a conda package's own installer or setup scripts run by steward, left with those
# packages (Story 173.2, STEWRD-CAP-214): no locked package holds them, so a tree with no module set is refused.

# Story 46.5: the operator's 2026-09-06 consent decision (adoption-register.md row 10 and its § 2), amended
# 2026-12-27 when `multi-repo-git-ops` left the estate -- exactly these three of the skills `bmad-labs/skills`
# ships. A fixed constant, never derived from the row or from upstream's folder (deriving it would silently
# consent to whatever upstream ships next).
_LABS_CONSENT_SKILLS: tuple[str, ...] = (
    "mcp-builder",
    "slides-generator",
    "release-please",
)

#: The plugin-path class: each plugin is a row of the module set, installed one named skill at a time from its consent
#: list, where `--module` installs the whole row.
_SUPPORTED_PLUGINS: dict[str, tuple[str, ...]] = {"labs": _LABS_CONSENT_SKILLS}

_BMAD_CUSTOM_CONFIG_TOML_RELATIVE_PATH = Path("_bmad/custom/config.toml")
# Story 164.13 (STEWRD-CAP-191): a provisioned skill is a real folder in the one real tree,
# `.agents/skills/`, linked into `.claude/skills/` and `.devin/skills/` (`skill_tree`); no write goes to a
# harness folder.
_SKILLS_RELATIVE_PATH = skill_tree.CANONICAL
# Story 63.6 (STEWRD-CAP-152): only pyforge-guild exists at runtime; the locked `bmad-method`, which carries the Skills
# CLI, is in it. `cfe` is the recipe factory, never a runtime.
_GUILD_ENV_RELATIVE_PATH = Path(".pixi/envs/pyforge-guild")

# TEA's own default (`"{output_folder}/test-artifacts"`) is overridden -- stored as an UNRESOLVED template string, never
# a pre-resolved absolute path. Story 165.3: the answer follows Story 164.3's config change (judgment J22), the planning
# store's program folder under `{project-root}`, read from `pyforge.core.planning_store`.
_TEST_ARTIFACTS_ANSWER_OVERRIDE = "{project-root}/" + planning_store.store_root(Path()).as_posix()
_TEST_ARTIFACTS_ANSWER_KEY = "test_artifacts"


def _conda_prefix(*, cwd: Path) -> Path:
    """The conda/pixi prefix that holds the locked ``bmad-method``: this checkout's `.pixi/envs/pyforge-guild`, else
    ``CONDA_PREFIX`` (set when the operator is inside an environment)."""
    local = cwd / _GUILD_ENV_RELATIVE_PATH
    if local.is_dir():
        return local
    env = os.environ.get("CONDA_PREFIX")
    if env:
        return Path(env)
    raise FileNotFoundError(
        f"CONDA_PREFIX is not set and {_GUILD_ENV_RELATIVE_PATH} is missing under {cwd} -- run "
        "`pixi install -e pyforge-guild`, or run through `pixi run -e pyforge-guild`"
    )


def _toml_string(value: str) -> str:
    """A TOML basic-string literal for `value`: JSON's escaping rules serve, without a TOML-writing dependency.
    ``ensure_ascii`` stays off: a non-BMP scalar dumped as a surrogate escape is not a TOML string."""
    return json.dumps(value, ensure_ascii=False)


def _format_called_process_error(exc: subprocess.CalledProcessError) -> str:
    """Format a `subprocess.CalledProcessError` as `` `{cmd}` exited {code}: {stderr} ``, for `_run_row` and
    `ProvisionDuty.run()` alike."""
    stderr = (exc.stderr or "").strip()
    cmd_name = " ".join(str(part) for part in exc.cmd) if exc.cmd else "subprocess"
    return f"`{cmd_name}` exited {exc.returncode}: {stderr}"


def _run_module(ns: argparse.Namespace) -> DutyResult:
    """`provision --module <name>`: the module set's row of that name, or the row a 6.x module name became."""
    return _run_row(ns, "--module", _V6_MODULE_NAMES.get(ns.module, ns.module), root=repo_root(), only=None)


def _run_plugin(ns: argparse.Namespace) -> DutyResult:
    """`provision --plugin <name> --skill <name>` (Story 46.5): one consented skill of the plugin's row.

    Argparse-level validation stays permissive: an unregistered `--plugin` name, a `--skill` name outside the consent
    list, or `--plugin` given without `--skill` are all reported through `DutyResult(ok=False, ...)` here, never an
    argparse crash. `ns.plugin`'s registration is checked first, then `ns.skill`'s presence, so `--plugin bogus` names
    `bogus` as unsupported before it asks for a skill.
    """
    plugin = ns.plugin
    if plugin not in _SUPPORTED_PLUGINS:
        supported = ", ".join(sorted(_SUPPORTED_PLUGINS))
        message = f"{plugin!r} is not a supported plugin. Supported plugins: {supported}"
        return DutyResult(ok=False, summary=ProvisionDuty._render_error(ns, message))
    skill = getattr(ns, "skill", None)
    if skill is None:
        return DutyResult(
            ok=False,
            summary=ProvisionDuty._render_error(ns, "--skill is required together with --plugin"),
        )
    if skill not in _SUPPORTED_PLUGINS[plugin]:
        allowed = ", ".join(_SUPPORTED_PLUGINS[plugin])
        message = f"skill {skill!r} is not on the {plugin!r} consent list. Allowed skills: {allowed}"
        return DutyResult(ok=False, summary=ProvisionDuty._render_error(ns, message))
    return _run_row(ns, "--plugin", plugin, root=repo_root(), only=(skill,))


# ── The v7 install record (Story 165.3, STEWRD-CAP-196 and STEWRD-CAP-191) ──────────────────────────────────
#
# On BMAD v7 there is no `_bmad/_config/manifest.yaml`: what is installed is the lock the Skills CLI writes
# (`skills-lock.json`) and each installed module's own record, the `bmod.toml` in the real tree, read the way upstream's
# `bmad` skill reads it (`.agents/skills/bmad/scripts/setup.py`, `discover_installation` and `member_names`): a
# `bmod.toml` with a `[bmod]` table that holds a `code` is a module record; its skills are its `skills` list, else the
# folder that holds it when the file also holds a `[skill]` table (a module of one skill); a skill whose `[skill] bmod`
# names a folder with no record, a skill its named record does not list, and a listed skill with no folder are the
# partial install upstream warns of ("a record without its skills, or skills without their record").

_MODULE_RECORD_NAME = "bmod.toml"
#: The module set's rows that a 6.x module name installed (`--module utility-skills` laid the utility skills).
_V6_MODULE_NAMES: dict[str, str] = {"utility-skills": "utility"}


@dataclass(frozen=True)
class ModuleRecord:
    """One installed module as its ``bmod.toml`` states it: its code and version, the folder that holds the record, the
    skills the record lists, and those of them with no folder under ``.agents/skills/``."""

    code: str
    version: str | None
    folder: str
    skills: tuple[str, ...]
    absent: tuple[str, ...]


@dataclass(frozen=True)
class InstallRecord:
    """The v7 install record of one tree: the module records, the module set's rows, the lock's skills, and each skill
    that names a record which is missing or does not list it."""

    modules: tuple[ModuleRecord, ...]
    rows: tuple[dict[str, object], ...]
    harnesses: tuple[str, ...]  # the harnesses the estate serves, by name; the Skills CLI is given `install_ids`
    install_ids: tuple[str, ...]  # the ids the Skills CLI is given (Story 172.2, STEWRD-CAP-213); none if one is bad
    bad_install_ids: tuple[str, ...]  # each entry of `install_ids` that is no id, as `repr` writes it
    lock: dict[str, dict[str, object]]
    orphans: tuple[tuple[str, str, str], ...]  # (skill, the record folder it names, why)


#: What a TOML value that is not an array is called when `_read_module_set` names one.
_TOML_KINDS = {bool: "a boolean", int: "an integer", float: "a float", str: "a string", dict: "a table"}


def _read_module_set(root: Path) -> dict[str, Any]:
    """The module set as parsed. ``RuntimeError`` names the file when it is not valid TOML, and when ``source``,
    ``harnesses`` or ``install_ids`` is there and is not an array, which the readers below would iterate
    (DW-steward-165-3-11). An entry of ``install_ids`` that is no id is not this reader's to refuse: what only lists
    or reports reads on, and what installs refuses it (``provision_row``, the BMAD apply)."""
    path = root / skill_tree.MODULE_SET
    if not path.is_file():
        return {}
    try:
        with path.open("rb") as f:
            document = tomllib.load(f)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"{skill_tree.MODULE_SET.as_posix()} is not valid TOML ({exc})") from exc
    for key in ("source", "harnesses", "install_ids"):
        value = document.get(key, [])
        if not isinstance(value, list):
            kind = _TOML_KINDS.get(type(value), type(value).__name__)
            raise RuntimeError(f"{skill_tree.MODULE_SET.as_posix()}: `{key}` is not an array (it is {kind})")
    return document


def _read_lock_skills(root: Path) -> dict[str, dict[str, object]]:
    path = root / skill_tree.LOCK
    if not path.is_file():
        return {}
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"{skill_tree.LOCK.as_posix()} is not valid JSON ({exc})") from exc
    skills = document.get("skills") if isinstance(document, dict) else None
    if not isinstance(skills, dict):
        return {}
    return {name: entry for name, entry in skills.items() if isinstance(entry, dict)}


def read_install_record(*, cwd: str | Path) -> InstallRecord | None:
    """The v7 install record of the tree at ``cwd``, or ``None`` on a tree with neither a lock nor a module set.

    Read-only. A ``bmod.toml`` that does not parse is named as an orphan of its own folder, never skipped silently."""
    root = Path(cwd)
    if not (root / skill_tree.LOCK).is_file() and not (root / skill_tree.MODULE_SET).is_file():
        return None
    module_set = _read_module_set(root)
    rows = tuple(row for row in module_set.get("source", ()) or () if isinstance(row, dict))
    harnesses = tuple(h for h in module_set.get("harnesses", ()) or () if isinstance(h, str))
    listed = module_set.get("install_ids", ()) or ()
    bad_install_ids = tuple(repr(i) for i in listed if not skill_tree.is_install_id(i))
    install_ids = () if bad_install_ids else tuple(listed)
    lock = _read_lock_skills(root)
    tree = root / skill_tree.CANONICAL
    folders = sorted(p.name for p in tree.iterdir() if p.is_dir()) if tree.is_dir() else []
    present = set(folders)
    orphans: list[tuple[str, str, str]] = []
    documents: dict[str, dict[str, object]] = {}
    for name in folders:
        path = tree / name / _MODULE_RECORD_NAME
        if not path.is_file():
            continue
        try:
            documents[name] = tomllib.loads(path.read_text(encoding="utf-8"))
        except (tomllib.TOMLDecodeError, UnicodeDecodeError) as exc:
            orphans.append((name, name, f"its {_MODULE_RECORD_NAME} does not parse ({exc})"))
    # Steward Story 170.5 (STEWRD-CAP-211): the module set is the estate's choice of a module's skills. A skill a
    # record lists and its row leaves out is not carried here, so its missing folder is not an absent skill.
    chosen: dict[str, set[str]] = {}
    for row in rows:
        row_skills = _row_skills(row)
        for carried in row_skills:
            chosen.setdefault(carried, set()).update(row_skills)
    records: dict[str, ModuleRecord] = {}
    for name, document in documents.items():
        bmod = document.get("bmod")
        if not isinstance(bmod, dict) or not isinstance(bmod.get("code"), str):
            continue
        listed = bmod.get("skills")
        if isinstance(listed, list):
            skills = tuple(skill for skill in listed if isinstance(skill, str))
        else:
            skills = (name,) if isinstance(document.get("skill"), dict) else ()
        version = bmod.get("version")
        records[name] = ModuleRecord(
            code=str(bmod["code"]),
            version=version if isinstance(version, str) else None,
            folder=name,
            skills=skills,
            absent=tuple(
                skill for skill in skills if skill not in present and (name not in chosen or skill in chosen[name])
            ),
        )
    for name, document in documents.items():
        skill = document.get("skill")
        owner = skill.get("bmod") if isinstance(skill, dict) else None
        if isinstance(document.get("bmod"), dict) or not isinstance(owner, str):
            continue
        record = records.get(owner)
        if record is None:
            orphans.append((name, owner, f"names {owner} as its module record, and {owner} holds none"))
        elif name not in record.skills:
            orphans.append((name, owner, f"names {owner} as its module record, which does not list it"))
    return InstallRecord(
        modules=tuple(records[name] for name in sorted(records)),
        rows=rows,
        harnesses=harnesses,
        install_ids=install_ids,
        bad_install_ids=bad_install_ids,
        lock=lock,
        orphans=tuple(orphans),
    )


def _row_skills(row: dict[str, object]) -> tuple[str, ...]:
    skills = row.get("skills")
    return tuple(skill for skill in skills if isinstance(skill, str)) if isinstance(skills, list) else ()


def _row_holds(record: InstallRecord, row: dict[str, object], skill: str, *, root: Path) -> bool:
    """Whether the lock holds ``skill`` from ``row``'s source at its ref and the real tree holds its folder."""
    entry = record.lock.get(skill)
    folder = root / skill_tree.CANONICAL / skill
    return (
        entry is not None
        and entry.get("source") == row.get("repo")
        and entry.get("ref") == row.get("ref")
        and folder.is_dir()
        and not folder.is_symlink()
    )


def install_record_states(record: InstallRecord, *, cwd: str | Path) -> dict[str, str]:
    """``{module: state}`` from the v7 record: each module record by its code and each module-set row by its name.

    ``installed`` when the record's skills have their folders, no skill names the record wrongly, and the row's skills
    are in the lock at the row's ref with their folders; otherwise ``partial: ...``, naming what disagrees."""
    root = Path(cwd)
    problems: dict[str, list[str]] = {}
    by_folder = {module.folder: module for module in record.modules}
    for module in record.modules:
        problems.setdefault(module.code, [])
        if module.absent:
            problems[module.code].append(
                f"its record ({skill_tree.CANONICAL.as_posix()}/{module.folder}/{_MODULE_RECORD_NAME}) lists "
                f"{', '.join(module.absent)}, which no folder holds"
            )
    for skill, owner, why in record.orphans:
        key = by_folder[owner].code if owner in by_folder else owner
        problems.setdefault(key, []).append(f"{skill} {why}")
    for row in record.rows:
        name = row.get("name")
        if not isinstance(name, str):
            continue
        missing = [skill for skill in _row_skills(row) if not _row_holds(record, row, skill, root=root)]
        problems.setdefault(name, [])
        if missing:
            problems[name].append(
                f"its row in {skill_tree.MODULE_SET.as_posix()} names {', '.join(missing)}, which "
                f"{skill_tree.LOCK.as_posix()} does not hold at {row.get('ref')} with a folder"
            )
    return {name: ("installed" if not found else "partial: " + "; ".join(found)) for name, found in problems.items()}


def applied_core_version(*, cwd: str | Path) -> str | None:
    """The BMAD core version the v7 record says is installed: the version of the module record that lists the ``bmad``
    skill, else the lock's ``ref`` for ``bmad`` when it is a release tag; ``None`` when the tree holds neither."""
    try:
        record = read_install_record(cwd=cwd)
    except RuntimeError:
        return None
    if record is None:
        return None
    for module in record.modules:
        if "bmad" in module.skills and module.version:
            return module.version
    return release_tag_version(record.lock.get("bmad", {}).get("ref"))


#: A release tag: `v` and a version, `MAJOR.MINOR.PATCH` with an optional pre-release (`v7.2.1`, `v7.0.0-alpha.3`).
_RELEASE_TAG_RE = re.compile(r"v(\d+\.\d+\.\d+(?:-[0-9A-Za-z.]+)?)")


def release_tag_version(ref: object) -> str | None:
    """The version a lock ``ref`` names when it is a release tag, else ``None``: the one version test the applied core's
    readers share (Story 165.3's review, D13), so ``v7`` followed by anything but a version is no version."""
    match = _RELEASE_TAG_RE.fullmatch(ref) if isinstance(ref, str) else None
    return match.group(1) if match else None


# ── Provisioning a module on v7: its row in the module set, through the Skills CLI (Story 165.3) ──────────────────
#
# A module is provisioned by its row in `docs/governance/bmad-module-set.toml` and the route of Story 164.1: the Skills
# CLI the locked `bmad-method` carries, run with the environment's `node` in the installer's argv form
# (`src/skills-cli.js` `addArgv`, less its `--metadata` and `--copy`), for the module set's install ids (Story 172.2:
# `claude-code`, `devin` and `universal`, never a harness name in their place), with telemetry
# off, and only on a committed tree, since the CLI replaces a folder under `.agents/skills/` by its name alone. The CLI
# writes the locked names; steward's own writers still never do (Story 164.13). Adding a row is the operator's tracked edit: a row needs the commit its
# ref resolved to, and the module set changes together with the lock.

#: The Skills CLI inside the locked `bmad-method` package, relative to the environment's prefix.
_SKILLS_CLI_RELATIVE_PATH = Path("lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs")
_SKILLS_CLI_TIMEOUT_S = 600


def skills_cli_command(source: str, *, cwd: str | Path) -> str:
    """The Skills CLI the locked bmad-method carries, as a command to paste at the checkout's root: ``add <source>`` for
    the module set's install ids (none named when the tree has no module set, or when an entry of them is no id)."""
    try:
        listed = _read_module_set(Path(cwd)).get("install_ids", ()) or ()
    except RuntimeError:
        listed = ()
    install_ids = list(listed) if all(skill_tree.is_install_id(i) for i in listed) else []
    agents = f" -a {' '.join(install_ids)}" if install_ids else ""
    cli = (_GUILD_ENV_RELATIVE_PATH / _SKILLS_CLI_RELATIVE_PATH).as_posix()
    return f"pixi run -e pyforge-guild node {cli} add {source}{agents} -y"


def module_provision_hint(code: str, *, cwd: str | Path) -> str | None:
    """The ``steward provision --module`` command that installs the module ``code`` on the tree at ``cwd``: a module is
    its row in the module set, so the command names the row ``code`` is (a 6.x name by the row it became), and there is
    none when no row is, or when the tree has no module set."""
    row = _V6_MODULE_NAMES.get(code, code)
    try:
        rows = _read_module_set(Path(cwd)).get("source", ()) or ()
    except RuntimeError:
        return None
    named = any(isinstance(r, dict) and r.get("name") == row for r in rows)
    return f"steward provision --module {row}" if named else None


def _row_source(row: dict[str, object]) -> str:
    """The row's source as the Skills CLI takes it: ``owner/repo/folder#ref`` (the installer's `sourceAtRef`)."""
    path = str(row.get("path") or "").strip("/")
    return f"{row.get('repo')}{'/' + path if path else ''}#{row.get('ref')}"


def _node_binary(prefix: Path) -> Path:
    return prefix / "node.exe" if os.name == "nt" else prefix / "bin" / "node"


def skills_cli_argv(
    row: dict[str, object], skills: tuple[str, ...], install_ids: tuple[str, ...], *, prefix: Path
) -> list[str]:
    """The argv that installs ``skills`` of ``row`` for ``install_ids``: the installer's form without its ``--metadata``
    and ``--copy`` (``-s`` and ``-a`` swallow every following non-dash token, so ``-y`` and ``--json`` come after
    them)."""
    return [
        str(_node_binary(prefix)),
        str(prefix / _SKILLS_CLI_RELATIVE_PATH),
        "add",
        _row_source(row),
        "-s",
        *skills,
        "-a",
        *install_ids,
        "-y",
        "--json",
    ]


class SkillsCliDidNotFinish(PyforgeError, RuntimeError):
    """The Skills CLI was stopped at its timeout, or its ``node`` could not be run. ``started`` says whether ``node``
    ran: a CLI that never started wrote nothing, one stopped at its timeout may have written part of a row."""

    def __init__(self, message: str, *, started: bool = True) -> None:
        super().__init__(message)
        self.started = started


def _stop_process_group(process: subprocess.Popen[str]) -> None:
    """Kill the Skills CLI and every process it started: it leads its own session, so its group is its own."""
    try:
        if os.name == "nt":
            process.kill()
        else:
            os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass  # it ended between the stop and the kill


def _run_skills_cli(argv: list[str], *, cwd: Path) -> subprocess.CompletedProcess[str]:
    """Run the Skills CLI with telemetry off and no stdin; a non-zero exit raises ``CalledProcessError``.

    It runs in its own session, and a timeout (or a Ctrl-C, which that session never sees) kills the whole group:
    ``subprocess.run`` kills only the direct child, so a ``git clone`` the CLI started would outlive it
    (DW-steward-165-3-6). Its stdin is ``/dev/null``, so a prompt cannot wait on a terminal (DW-steward-165-3-7)."""
    with subprocess.Popen(  # noqa: S603 -- argv is built from the module set and the env's own node
        argv,
        cwd=cwd,
        env={**os.environ, "DO_NOT_TRACK": "1"},
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        start_new_session=os.name != "nt",
    ) as process:
        try:
            stdout, stderr = process.communicate(timeout=_SKILLS_CLI_TIMEOUT_S)
        except BaseException:
            _stop_process_group(process)
            process.communicate()
            raise
    if process.returncode:
        raise subprocess.CalledProcessError(process.returncode, argv, output=stdout, stderr=stderr)
    return subprocess.CompletedProcess(argv, process.returncode, stdout, stderr)


def _require_committed_tree(root: Path) -> None:
    """Refuse unless ``git status --porcelain`` is empty, so what the CLI changes shows as a diff against a commit."""
    try:
        result = subprocess.run(  # noqa: S603 -- fixed argv
            ["git", "-C", str(root), "status", "--porcelain"],  # noqa: S607 -- git from PATH, as every steward duty
            check=False,
            capture_output=True,
            text=True,
        )
    except OSError as exc:
        raise RuntimeError(f"cannot tell whether the tree at {root} is committed ({exc})") from exc
    if result.returncode != 0:
        raise RuntimeError(f"cannot tell whether the tree at {root} is committed: {result.stderr.strip()}")
    if result.stdout.strip():
        first = result.stdout.strip().splitlines()[0]
        raise RuntimeError(
            "the tree is not committed (`git status --porcelain` shows " + first + "); the Skills CLI replaces a "
            "folder by its name alone, so it runs only on a committed tree, where git shows what it changed"
        )


def _module_set_row(record: InstallRecord, name: str) -> dict[str, object]:
    row = next((r for r in record.rows if r.get("name") == name), None)
    if row is None:
        names = ", ".join(str(r.get("name")) for r in record.rows if isinstance(r.get("name"), str)) or "none"
        raise FileNotFoundError(
            f"{skill_tree.MODULE_SET.as_posix()} has no row named {name!r} (its rows: {names}). A module is provisioned "
            f"by its row: add a [[source]] with name, repo, path, ref, commit and skills to "
            f"{skill_tree.MODULE_SET.as_posix()}, commit it, then run `steward provision --module {name}`"
        )
    return row


def _foreign_folders(record: InstallRecord, row: dict[str, object], names: tuple[str, ...], *, root: Path) -> list[str]:
    """Real folders under ``.agents/skills/`` the CLI would replace that the lock does not hold from ``row``'s repo."""
    foreign = []
    for name in names:
        folder = root / skill_tree.CANONICAL / name
        if not folder.is_dir() or folder.is_symlink():
            continue
        entry = record.lock.get(name)
        if entry is None or entry.get("source") != row.get("repo"):
            holder = (
                f"the lock holds it from {entry.get('source')}" if entry is not None else "the lock does not hold it"
            )
            foreign.append(f"{(skill_tree.CANONICAL / name).as_posix()} is a real folder and {holder}")
    return foreign


#: TEA's `test_artifacts` answer: the program folder of the planning store, as Story 164.3's conversion pinned it in
#: `_bmad/custom/config.toml` (judgment J22), unresolved, so BMAD resolves `{project-root}` per checkout.
_TEA_ROW = "tea"


def tea_test_artifacts_answer() -> str:
    return _TEST_ARTIFACTS_ANSWER_OVERRIDE


def _toml_key_pattern(word: str) -> str:
    """A TOML key that reads as ``word``: bare, or in either quote."""
    return rf"""(?:{re.escape(word)}|"{re.escape(word)}"|'{re.escape(word)}')"""


#: A line that opens a table or an array of tables (a line inside a multi-line array holds a comma or a value).
_TOML_ANY_HEADER = re.compile(r"""^[ \t]*\[\[?[ \t]*[A-Za-z0-9_\-"'. \t]+\]\]?[ \t]*(?:#.*)?$""")


def _module_key_held_text(original: str, name: str, key: str, value: str) -> str | None:
    """``original`` with ``[modules.<name>] <key> = "<value>"`` held by a line edit that keeps every other line and the
    file's line ends, or ``None`` when the key already holds ``value``.

    The edit is read back with ``tomllib``: unless ``[modules.<name>] <key>`` reads as ``value`` and every other key reads
    as it did, ``RuntimeError`` names the file and what to write by hand (a table written inline or by dotted keys, a
    multi-line value, a header the line edit cannot place)."""
    rel = _BMAD_CUSTOM_CONFIG_TOML_RELATIVE_PATH.as_posix()
    by_hand = f"write {key} = {_toml_string(value)} under [modules.{name}] in {rel} by hand, then run the command again"
    try:
        document = tomllib.loads(original)
    except tomllib.TOMLDecodeError as exc:
        raise RuntimeError(f"{rel} is not valid TOML ({exc})") from exc
    modules = document.get("modules", {})
    section = modules.get(name, {}) if isinstance(modules, dict) else None
    if not isinstance(section, dict):
        raise RuntimeError(f"{rel} was left as it is: modules.{name} is not a table; {by_hand}")
    if section.get(key) == value:
        return None
    newline = "\r\n" if "\r\n" in original else "\n"
    line = f"{key} = {_toml_string(value)}"
    lines = re.findall(r"[^\n]*\n|[^\n]+\Z", original)
    header = re.compile(
        rf"^[ \t]*\[[ \t]*{_toml_key_pattern('modules')}[ \t]*\.[ \t]*{_toml_key_pattern(name)}[ \t]*\][ \t]*(?:#.*)?$"
    )
    header_idx = next((i for i, text in enumerate(lines) if header.match(text.rstrip("\r\n"))), None)
    if header_idx is None:
        head = original.rstrip("\r\n") + newline + newline if original.strip() else ""
        updated = f"{head}[modules.{name}]{newline}{line}{newline}"
    else:
        end_idx = next(
            (i for i in range(header_idx + 1, len(lines)) if _TOML_ANY_HEADER.match(lines[i].rstrip("\r\n"))),
            len(lines),
        )
        key_line = re.compile(rf"^[ \t]*{_toml_key_pattern(key)}[ \t]*=")
        key_idx = next((i for i in range(header_idx + 1, end_idx) if key_line.match(lines[i])), None)
        if key_idx is not None:
            old = lines[key_idx]
            indent = old[: len(old) - len(old.lstrip(" \t"))]
            lines[key_idx] = indent + line + old[len(old.rstrip("\r\n")) :]
        else:
            body = [
                i for i in range(header_idx + 1, end_idx) if lines[i].strip() and not lines[i].lstrip().startswith("#")
            ]
            at = body[-1] if body else header_idx
            if lines[at].endswith("\n"):
                lines.insert(at + 1, line + newline)
            else:  # the file's last line, with no line end: the held key becomes the last line, also with none
                lines[at] += newline
                lines.insert(at + 1, line)
        updated = "".join(lines)
    try:
        after = tomllib.loads(updated)
    except tomllib.TOMLDecodeError as exc:
        raise RuntimeError(f"{rel} was left as it is: the line edit would not parse ({exc}); {by_hand}") from None
    if after != {**document, "modules": {**modules, name: {**section, key: value}}}:
        raise RuntimeError(
            f"{rel} was left as it is: the line edit would not read back as [modules.{name}] {key} alone changed; "
            + by_hand
        )
    return updated


def _hold_module_key(name: str, key: str, value: str, *, cwd: Path) -> bool:
    """Hold ``[modules.<name>] <key> = "<value>"`` in ``_bmad/custom/config.toml`` by a targeted line edit that keeps
    every other line and the file's line ends (``_module_key_held_text``; a refusal writes nothing). Returns whether the
    file was written (``False`` when the key already holds ``value``)."""
    updated = _module_key_held_text(_custom_config_text(cwd), name, key, value)
    if updated is None:
        return False

    def _write(tmp: Path) -> None:
        tmp.write_bytes(updated.encode("utf-8"))

    atomic_write(cwd / _BMAD_CUSTOM_CONFIG_TOML_RELATIVE_PATH, _write)
    return True


def _custom_config_text(cwd: Path) -> str:
    """``_bmad/custom/config.toml`` as it is on disk, its line ends kept; empty when there is none. A folder in its
    place, or bytes that are not UTF-8, raise ``RuntimeError`` naming the file (DW-steward-165-3-8), so the TEA
    pre-check refuses before the Skills CLI runs."""
    path = cwd / _BMAD_CUSTOM_CONFIG_TOML_RELATIVE_PATH
    rel = _BMAD_CUSTOM_CONFIG_TOML_RELATIVE_PATH.as_posix()
    if path.is_dir():
        raise RuntimeError(f"{rel} is not a file: it is a folder, so nothing was run or written")
    if not path.is_file():
        return ""
    try:
        return path.read_bytes().decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RuntimeError(f"{rel} is not valid UTF-8 ({exc}), so nothing was run or written") from exc


def provision_row(name: str, *, cwd: str | Path, only: tuple[str, ...] | None = None) -> dict[str, object]:
    """Provision the module set's row ``name`` (or ``only`` those of its skills) through the Skills CLI.

    Every wanted skill is first held to ``skill_tree.refuse_write``. A row whose skills the lock already holds at the
    row's ref, each a real folder, runs nothing: each missing harness link is made and the row is reported installed.
    Otherwise, on a committed tree whose paths the CLI may write, the CLI installs the missing skills (only those) for
    the module set's install ids; the lock is read again, and a skill it still does not hold fails the run. Every wanted
    skill then gets its missing harness links. ``FileNotFoundError`` names a missing row or a missing CLI,
    ``RuntimeError`` a refusal, ``subprocess.CalledProcessError`` a CLI that exited non-zero, and
    ``SkillsCliDidNotFinish`` one stopped at its timeout or whose ``node`` could not be run; nothing is written before a
    refusal."""
    root = Path(cwd)
    if not skill_tree.is_one_folder_name(name):
        raise RuntimeError(f"{name!r} is not one folder name, so it names no row of {skill_tree.MODULE_SET.as_posix()}")
    record = read_install_record(cwd=root)
    if record is None:
        raise FileNotFoundError(f"{skill_tree.MODULE_SET.as_posix()} is missing, so no row can be installed")
    row = _module_set_row(record, name)
    row_skills = _row_skills(row)
    if only is not None:
        outside = [skill for skill in only if skill not in row_skills]
        if outside:
            raise RuntimeError(
                f"the row {name!r} of {skill_tree.MODULE_SET.as_posix()} does not name {', '.join(outside)}; "
                f"its skills: {', '.join(row_skills) or 'none'}"
            )
    wanted = only if only is not None else row_skills
    if not wanted:
        raise RuntimeError(f"the row {name!r} of {skill_tree.MODULE_SET.as_posix()} names no skill")
    if record.bad_install_ids:
        # No partial list is passed, and no entry the CLI would read as an option or as every agent.
        raise RuntimeError(
            f"{skill_tree.MODULE_SET.as_posix()}: `install_ids` holds {record.bad_install_ids[0]}, which is no id "
            "(an id is lower-case letters, digits and hyphens, a letter or a digit first), so nothing is run"
        )
    if not record.install_ids:
        # STEWRD-REQ-81: the harness names the module set still holds are not passed in their place.
        raise RuntimeError(f"{skill_tree.MODULE_SET.as_posix()} names no install id (`install_ids`)")
    # The CLI reads a token that starts with a dash as an option (DW-steward-165-3-9); row and skill names are held to
    # that by `is_one_folder_name`, the install ids by `is_install_id` above, and the row's source here.
    if _row_source(row).startswith("-"):
        raise RuntimeError(
            f"{skill_tree.MODULE_SET.as_posix()}: the source {_row_source(row)!r} starts with a dash, which the "
            "Skills CLI would read as an option, so nothing is run"
        )
    if name == _TEA_ROW:  # an answer the line edit cannot hold refuses here, before anything runs or is written
        _module_key_held_text(
            _custom_config_text(root), _TEA_ROW, _TEST_ARTIFACTS_ANSWER_KEY, tea_test_artifacts_answer()
        )
    # Every wanted skill, not only the missing ones: each gets its harness links below, so a real entry in a harness
    # folder refuses here, before the CLI runs or a link is made. The CLI, not steward, writes the locked names.
    skill_tree.refuse_write(root, wanted, check_locked=())
    missing = tuple(skill for skill in wanted if not _row_holds(record, row, skill, root=root))
    argv: list[str] | None = None
    if missing:
        foreign = _foreign_folders(record, row, missing, root=root)
        if foreign:
            raise RuntimeError(
                "; ".join(foreign) + f"; the Skills CLI would replace it with {_row_source(row)}, so nothing is run"
            )
        _require_committed_tree(root)
        prefix = _conda_prefix(cwd=root)
        if not (prefix / _SKILLS_CLI_RELATIVE_PATH).is_file():
            raise FileNotFoundError(
                f"the Skills CLI the locked bmad-method carries is missing at {prefix / _SKILLS_CLI_RELATIVE_PATH}: "
                "run `pixi install -e pyforge-guild`"
            )
        argv = skills_cli_argv(row, missing, record.install_ids, prefix=prefix)
        try:
            _run_skills_cli(argv, cwd=root)
        except subprocess.TimeoutExpired as exc:
            raise SkillsCliDidNotFinish(
                f"the Skills CLI ({' '.join(argv)}) did not finish within {exc.timeout:g} s and was stopped"
            ) from exc
        except OSError as exc:
            raise SkillsCliDidNotFinish(
                f"the Skills CLI ({' '.join(argv)}) could not be run ({exc})", started=False
            ) from exc
        after = read_install_record(cwd=root)
        still = [skill for skill in missing if after is None or not _row_holds(after, row, skill, root=root)]
        if still:
            raise RuntimeError(
                f"the Skills CLI exited 0, but {skill_tree.LOCK.as_posix()} does not hold {', '.join(still)} from "
                f"{row.get('repo')} at {row.get('ref')} with a folder -- not counted as provisioned"
            )
    notes = [note for skill in wanted for note in skill_tree.link_harnesses(root, skill)]
    steps: dict[str, object] = {
        "route": "skills-cli",
        "row": name,
        "source": _row_source(row),
        "install_ids": list(record.install_ids),
        "skills_installed": list(missing),
        "skills_already_installed": [skill for skill in wanted if skill not in missing],
        "argv": argv,
        "link_notes": notes,
    }
    if name == _TEA_ROW:
        answer = tea_test_artifacts_answer()
        written = _hold_module_key(_TEA_ROW, _TEST_ARTIFACTS_ANSWER_KEY, answer, cwd=root)
        steps["test_artifacts"] = {"value": answer, "written": written}
    return steps


_NEXT_SETUP_STEP = "pixi run -e pyforge-guild bmad-setup"


def _format_row_steps(kind: str, steps: dict[str, object]) -> str:
    installed = steps.get("skills_installed") or []
    already = steps.get("skills_already_installed") or []
    row = steps.get("row")
    if installed:
        head = (
            f"provision {kind}: row {row!r} provisioned through the Skills CLI ({len(installed)} skill(s) from "
            f"{steps.get('source')} for {len(steps.get('install_ids') or [])} install id(s) -> {_SKILLS_RELATIVE_PATH})"
        )
    else:
        head = (
            f"provision {kind}: row {row!r} is already provisioned ({len(already)} skill(s) the lock holds at "
            f"{steps.get('source')}); nothing was run"
        )
    tea = steps.get("test_artifacts")
    if isinstance(tea, dict):
        head += f"; [modules.tea] test_artifacts = {tea['value']}" + (" written" if tea["written"] else " held")
    notes = steps.get("link_notes")
    head += "".join(f"\n  note: {note}" for note in (notes if isinstance(notes, list) else []))
    if installed:  # the CLI wrote skills: the estate's setup step is what sets them up (DW-steward-165-3-16)
        head += f"\n  next: `{_NEXT_SETUP_STEP}` sets the estate's BMAD up from the tracked answers"
    return head


def _run_row(ns: argparse.Namespace, kind: str, name: str, *, root: Path, only: tuple[str, ...] | None) -> DutyResult:
    try:
        steps = provision_row(name, cwd=root, only=only)
    except (subprocess.CalledProcessError, SkillsCliDidNotFinish) as exc:
        failed = _format_called_process_error(exc) if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        started = isinstance(exc, subprocess.CalledProcessError) or exc.started
        message = failed + (
            (
                f"; the Skills CLI may have written under {_SKILLS_RELATIVE_PATH} and {skill_tree.LOCK.as_posix()}: "
                "`git status` shows what it changed"
            )
            if started
            else ""
        )
        return DutyResult(ok=False, summary=ProvisionDuty._render_error(ns, message))
    except (RuntimeError, FileNotFoundError) as exc:
        return DutyResult(ok=False, summary=ProvisionDuty._render_error(ns, str(exc)))
    if getattr(ns, "json", False):
        return DutyResult(ok=True, summary=json.dumps(steps, indent=2))
    return DutyResult(ok=True, summary=_format_row_steps(kind, steps))


def module_install_states(*, cwd: str | Path) -> dict[str, str]:
    """Each module's state from the tree's v7 install record (`install_record_states`): each module record and each
    module-set row, `installed` or `partial: ...`. A tree with neither a lock nor a module set holds no module steward
    can name, so it has no states. A malformed record raises, for `ProvisionDuty.run()`'s boundary to report."""
    record = read_install_record(cwd=cwd)
    return {} if record is None else install_record_states(record, cwd=cwd)


def format_module_states(states: dict[str, str], *, as_json: bool) -> str:
    """Render `states` for `steward provision --list-modules`.

    Mirrors `format_environments`'s own JSON/text split: `as_json=True` ->
    `{name: state}`, sorted by name (`{}` for no registered modules, the
    correct machine-parseable empty state); `as_json=False` -> aligned
    `name  state` text lines sorted by name, or a plain sentence when no
    modules are registered.
    """
    if as_json:
        return json.dumps({name: states[name] for name in sorted(states)}, indent=2)
    if not states:
        return "provision --list-modules: no modules registered"
    width = max(len(name) for name in states)
    lines = [f"{name:<{width}}  {states[name]}" for name in sorted(states)]
    return "\n".join(lines)


def _run_list_modules(ns: argparse.Namespace) -> DutyResult:
    """`provision --list-modules [--json]` (Story 6.2). Read-only: derives
    state from the filesystem at call time and writes no file."""
    states = module_install_states(cwd=repo_root())
    return DutyResult(ok=True, summary=format_module_states(states, as_json=getattr(ns, "json", False)))


# ── ProvisionDuty (Duty-protocol adapter) ───────────────────────────────────

_PROVISION_HELP = (
    "available flags: --list-modules [--json] | --module <name> [--json] | "
    "--plugin labs --skill <name> [--json] | "
    "--prove-class-path [--json] | --env <name> | --list [--json] | --verify"
)


def _run_prove_class_path(ns: argparse.Namespace) -> DutyResult:
    """`provision --prove-class-path` — Story 31.3 / CAP-29."""
    from .fresh_clone import prove

    report = prove()
    if getattr(ns, "json", False):
        return DutyResult(ok=report.ok, summary=report.as_json())
    return DutyResult(ok=report.ok, summary=report.summary())


def _run_env(ns: argparse.Namespace) -> DutyResult:
    """`provision --env <name>` (Story 3.1)."""
    root = repo_root()
    environments = load_pixi_environments(cwd=root)
    name = ns.env
    if name not in environments:
        valid = ", ".join(sorted(environments))
        return DutyResult(
            ok=False,
            summary=ProvisionDuty._render_error(
                ns,
                f"provision --env: {name!r} is not a valid pixi environment. Valid environments: {valid}",
            ),
        )
    materialize_environment(name, cwd=root)
    return DutyResult(ok=True, summary=f"provision --env: {name!r} materialized (pixi install -e {name})")


def _run_runner(ns: argparse.Namespace) -> DutyResult:
    """`provision --runner bmad-loop` — RETIRED (Story 5.1, AD-5).

    This wrapped the *legacy* `scripts/bmad-loop-worktree` while `marshal init`
    (Marshal Epic 1, 10 shipped stories) is a strict superset: the same worktree
    plus the marker/symlink agreement invariant, the pyforge-marshal:AD-11 never-write proof, and
    an idempotent `done | skipped | failed` step report. Two stations shipping
    two ways to make the same thing, one of them the weaker one.

    It REPORTS rather than DELEGATES, deliberately. This station imports nothing
    from `pyforge.marshal` and shells to no `marshal` binary; proxying the front
    door would create the first cross-station coupling and re-wrap exactly the
    machinery this story removes. The Marshal/Steward seam puts judgment with the
    owning station and the front door with Marshal, so Steward points at it.

    Never silently provisions: the legacy path is gone, not deprecated-but-live.
    `--env <name>` alone (pixi environments, genuinely Steward's) is untouched.
    """
    runner = ns.runner
    if runner != "bmad-loop":
        return DutyResult(
            ok=False,
            summary=ProvisionDuty._render_error(
                ns, f"provision --runner: unknown runner {runner!r} (only 'bmad-loop' is supported)"
            ),
        )
    slug = ns.env or "<slug>"
    return DutyResult(
        ok=False,
        summary=(
            f"provision --runner bmad-loop is RETIRED (Story 5.1). Use "
            f"`marshal init {slug}` — it provisions the same worktree plus the "
            f"marker/symlink agreement check, the never-write proof and an "
            f"idempotent step report, none of which the legacy "
            f"scripts/bmad-loop-worktree this wrapped provides. "
            f"`steward provision --env {slug}` still materializes the pixi "
            f"environment, which remains Steward's."
        ),
    )


class ProvisionDuty:
    """The real `provision` duty — dispatches the `--list-modules`/
    `--module`/`--env`/`--runner`/`--list`/`--verify` flags (Epic 3 grew
    this class one flag per story through `--verify`; Epic 6 Story 6.1
    added `--module`, Story 6.2 adds `--list-modules`).

    Unlike `keys`/`deploy`, `provision` has no verb subcommands — every
    action is a flag on the bare `provision` duty parser, matching each
    story's own `steward provision --env <name>` shape. Precedence when
    more than one flag is passed: `--list-modules` > `--module` > `--verify`
    > `--list` > `--runner` > `--env` (a documented judgment call, not a
    silent one — mirrors `DeployDuty`'s own `--build`-wins-over-`--dry-run`
    precedent; no AC defines combining them; `--list-modules` lands at the
    top, matching each new story's flag landing at the top of this
    if-chain). Bare
    `steward provision` (no flags) degrades to `DutyResult(ok=True, ...)`
    naming the available flags (AD-7), matching `KeysDuty`'s/`DeployDuty`'s
    identical precedent. A subprocess failure (pixi, the Skills CLI) is
    caught here as `subprocess.CalledProcessError` and reported as a
    duty-level failure, never conflated with an internal crash (AD-8 — that
    boundary is `cli.main()`'s alone).
    """

    name = "provision"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        try:
            if getattr(ns, "list_modules", False):
                return _run_list_modules(ns)
            if getattr(ns, "module", None) is not None:
                return _run_module(ns)
            if getattr(ns, "plugin", None) is not None:
                # Story 46.5: a new provisioning-class flag joins the group of
                # provisioning flags at the top of this precedence chain —
                # matching how each prior story's own new flag landed at the
                # top of its own group (a documented judgment call, not a
                # silent one; no AC defines combining --plugin with --module
                # or --list-modules).
                return _run_plugin(ns)
            if getattr(ns, "prove_class_path", False):
                return _run_prove_class_path(ns)
            if getattr(ns, "verify", False):
                return _run_verify(ns)
            if getattr(ns, "list", False):
                return _run_list(ns)
            if getattr(ns, "runner", None):
                return _run_runner(ns)
            if getattr(ns, "env", None):
                return _run_env(ns)
            return DutyResult(ok=True, summary=f"provision: {_PROVISION_HELP}")
        except subprocess.CalledProcessError as exc:
            return DutyResult(ok=False, summary=self._render_error(ns, _format_called_process_error(exc)))
        except (
            RuntimeError,
            FileNotFoundError,
            tomllib.TOMLDecodeError,
            UnicodeDecodeError,
        ) as exc:
            return DutyResult(ok=False, summary=self._render_error(ns, str(exc)))

    @staticmethod
    def _render_error(ns: argparse.Namespace, message: str) -> str:
        """Every success path this duty has (`_run_list`'s own
        `format_environments(..., as_json=...)`) already honors `--json`;
        an error raised on ANY flag's path must too (review finding: an
        earlier draft only formatted the happy path, so `--list --json`
        against e.g. a malformed `pixi.toml` emitted a plain-text summary
        `cli.main()` prints verbatim -- unparseable by a caller that
        `json.loads()`s the output because `--json` was passed)."""
        if getattr(ns, "json", False):
            return json.dumps({"error": message}, indent=2)
        return f"provision: {message}"
