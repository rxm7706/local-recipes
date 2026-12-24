"""Steward's ``upgrade`` duty — moving BMAD and proving the move landed (Epic 14; on v7 since Story 165.1).

Story 165.1 / STEWRD-CAP-196 (with STEWRD-CAP-9, STEWRD-CAP-10, STEWRD-CAP-11, STEWRD-CAP-14 and STEWRD-CAP-15 as amended): ``upgrade
bmad-core`` moves BMAD by pinned refs. Its pre-flight (``--target REF``, report-only) reads the module set
(``docs/governance/bmad-module-set.toml``), the rows that move (every BMAD-METHOD row, or ``--source NAME``; one
repository per move) and the target's own records from a checkout of that repository at the ref
(``--target-tree DIR``, or one fetched by git at run time). It reports each installed skill a target
``retired.toml`` renames or removes, each ``_bmad/custom/<skill>.toml`` key the target skill's ``customize.toml``
does not take, each setup question with no row in ``docs/governance/bmad-setup-answers.toml`` and each migration the
target offers. A ref that is not a release tag or a full commit is refused, by the lock check's own rule.

Its apply (``--apply``) runs on a committed tree, never on ``main``, on a new review branch, in one of three forms:
the add form writes the moved rows' ``ref`` and skill names into the module set and installs them through the
Skills CLI the locked bmad-method package carries (``DO_NOT_TRACK=1``, stdin closed, the install ids the module
set names), removes each retired name and writes each row's ``commit`` from the lock; ``--restore`` restores from the
lock by the frozen form; ``--update`` moves skills by the update form. Each then runs the estate's setup step with the
tracked answers, the override check (a render that halts stops it), lays Skill Forge's folders from the conda package
``pixi.lock`` pins (CAP-15), and holds the tree to the lock check, which stops it on a finding, so an update that moves
a skill to a ref no row names stops there. An apply whose installs change nothing is a refusal (trap 12), never a
green. ``_bmad/custom/**`` changes only by a rename the pre-flight named; the scripts
``docs/governance/bmad-estate-scripts.toml`` lists, which carry the estate's multi-project layers (CAP-11), and
``_bmad/skf/**`` keep their bytes. The 6.x installer drive, its release catalogs (archived under
``data/bmad_core_releases/``, read by no steward code), the local-customization re-apply (STEWRD-CAP-16)
and the shim retirement (STEWRD-CAP-17) are gone: v7 keeps no manifest, ships no shims, and its package
carries no skill source to merge against.

Story 14.4 / CAP-12: report-only pin fan-out enumeration for a bmad-method or
bmad-loop version change — every known pin site with moved/not-moved status, the
module set's BMAD-METHOD ref among them since Story 165.1. Foreign-station sites
(marshal, loop-home relays) are reported, never edited.

Story 14.5 / CAP-13, on v7 since Story 165.2 (STEWRD-CAP-196): post-apply prove-landed — one command judges the lock
against the folders (``scripts/skill_lock_check.py``), the render of every override
(``scripts/bmad_override_check.py``), the ticket store (``tickets.py status`` on the program and on each initiative)
and, for each loop home ``marshal homes`` lists, marshal's own answer, then reports a single verdict. A home marshal
reports parked is counted as parked, neither passed nor failed, and nothing runs in it. The only foreign-tree mutation
is the documented relay refresh (``bmad-loop init``) of a home that is not parked; the rows themselves are report-only.

Story 15.4 / CAP-24 dual-path orbit: prove-landed also advisory-spot-checks one
cited native command per install-matrix class (dashboards = check-by-doc).
Spot-check failures never flip CAP-13 ``verdict`` / ``DutyResult.ok``.

Verb naming (SPEC open question): a dedicated ``steward upgrade bmad-core``
duty — not an extension of ``provision`` — because Epic 14's later CAPs
share this surface and must not crowd Epic 3's provisioning flags.

Detection of ambient "you're behind" stays doctor's
(``bmad-method-version-drift``); this module is the deliberate pre-flight
and apply surface an operator runs.
"""

from __future__ import annotations

import argparse
import contextlib
import functools
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import asdict, dataclass
from importlib import resources
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import planning_store, ticket_tree
from pyforge.core.loop_home import loop_home_root, loop_home_root_override
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

from . import skill_tree
from .interfaces import DutyResult
from .root_layout import MARSHAL_PACKAGE_DIR

_BMAD_LOOP_WORKTREE_RELATIVE_PATH = Path("scripts/bmad-loop-worktree")
_CUSTOM_RELATIVE_PATH = Path("_bmad/custom")
# Where the Skills CLI's `node` lives when it is not on PATH — always derived from the repo path, never a machine
# path. Story 63.6 (STEWRD-CAP-152): the Guild env is the only runtime env.
_PIXI_LOCAL_RECIPES_BIN_RELATIVE_PATH = Path(".pixi/envs/pyforge-guild/bin")
# Stable ``X.Y.Z`` plus optional npm prerelease suffix (e.g. ``6.12.1-next.0``): the pin fan-out's version shape.
_VERSION_RE = re.compile(r"^\d+\.\d+\.\d+(-[\w.]+)?$")

# Trap IDs from failure-modes.md this module still reports.
TRAP_PIN_FANOUT = 5  # CAP-12 report surface
TRAP_LOOP_RELAY = 7  # CAP-13: stale hook relays → bmad-loop init, then marshal's own check of the home
TRAP_SILENT_NOOP_APPLY = 12  # an apply whose installs changed nothing: a refusal, never a green

# 2026-08-21 worked example: eight loop homes validate clean, zero warnings.
WORKED_EXAMPLE_LOOP_HOME_COUNT = 8
# The state ``marshal homes`` gives a home while the loop homes are parked (marshal Story 139.7):
# the value of the ``home_state`` key of a home's row. Steward reads marshal's answer and never imports marshal.
_HOME_STATE_PARKED = "parked"
# The companion sits where the fold (Story 164.4) left it, reached through the resolver (Story 165.5).
_INSTALL_MATRIX_REL = planning_store.initiative_dir(Path(), "steward") / "pyforge-steward" / "install-matrix.md"
# Matrix table native URL for bmad-loop (uv-from-git class). Mirrors the
# install-matrix.md `bmad-loop` row verbatim — the two move together
# (DW-FU-15-4-3 closed 2026-09-06: v0.11.0 sat here while the matrix said v0.11.1).
_BMAD_LOOP_UV_GIT_SPEC = "bmad-loop[tui] @ git+https://github.com/bmad-code-org/bmad-loop.git@v0.11.1"
# Matrix table custom-source URL for bmad-manticore.
_MANTICORE_CUSTOM_SOURCE_URL = "https://github.com/bmad-code-org/bmad-manticore"

# Relative paths for the trap-5 pin fan-out catalog (2026-08-21 session).
_MARSHAL_PKG = MARSHAL_PACKAGE_DIR
_PIN_ROOT_PIXI = Path("pixi.toml")
_PIN_MARSHAL_PYPROJECT = _MARSHAL_PKG / "pyproject.toml"
_PIN_MARSHAL_PIXI = _MARSHAL_PKG / "pixi.toml"
_PIN_HARNESS = _MARSHAL_PKG / "src" / "pyforge" / "marshal" / "adapters" / "harness_bmadloop.py"
_PIN_SEED_MANIFEST = _MARSHAL_PKG / "src" / "pyforge" / "marshal" / "seed" / "templates" / "manifest.yaml"
_PIN_DRIFT_TEST = _MARSHAL_PKG / "tests" / "unit" / "test_seed_templates_manifest.py"
_HOOK_SCRIPT_REL = Path(".bmad-loop") / "bmad_loop_hook.py"
_VERSION_CORE_RE = re.compile(r"(\d+\.\d+\.\d+)")
_PIN_LOWER_RE = re.compile(r">=\s*(\d+\.\d+\.\d+)")
_HARNESS_RANGE_RE = re.compile(r"""HARNESS_VERSION_RANGE_TEXT\s*=\s*["']([^"']+)["']""")
_DRIFT_MAP_ENTRY_RE = re.compile(
    r"""["'](?P<id>bmad-(?:loop|method|installed-skills))["']\s*:\s*["'](?P<pin>[^"']+)["']"""
)


class UpgradeError(RuntimeError):
    """A pre-flight request failed in a duty-level (ok=False) way."""


def repo_root() -> Path:
    """Return the local-recipes checkout root (same marker as provision)."""
    here = Path(__file__).resolve()
    for candidate in (here, *here.parents):
        if (candidate / _BMAD_LOOP_WORKTREE_RELATIVE_PATH).is_file():
            return candidate
    raise UpgradeError("cannot locate repo root (scripts/bmad-loop-worktree not found walking up)")


# ── Skill Forge, the one custom module (CAP-15) ─────────────────────────────


@dataclass(frozen=True)
class SkillDirVerification:
    """``.agents/skills/<name>-*`` and the catalog's ``beside_skills`` folders compared
    against the catalog's packaged source (CAP-15).

    A finding, never a gate: a missing pixi env must not turn a coherent apply red.
    The apply lays a folder that differs before it verifies (Story 100.12), so a
    mismatch here means the lay step could not run or could not write.
    """

    packaged_source: str
    expected: int
    equal: int
    mismatched: tuple[str, ...]
    missing: tuple[str, ...]
    ok: bool

    def to_dict(self) -> dict[str, Any]:
        return {
            "packaged_source": self.packaged_source,
            "expected": self.expected,
            "equal": self.equal,
            "mismatched": list(self.mismatched),
            "missing": list(self.missing),
            "ok": self.ok,
        }


@dataclass(frozen=True)
class CustomModuleDef:
    """One release-catalog ``custom_modules`` entry (CAP-15, Story 14.7).

    The catalog only ANNOTATES: selection comes from the installed manifest.
    ``own_installer`` is the argv steward runs from the repo root after the
    core apply; ``config_paths`` are the module-owned files steward snapshots
    before and restores verbatim after; ``pin`` (optional) lands on the core
    argv as ``--pin <name>=<pin>``, which the 6.12 core installer does not apply
    to a custom module's skills; ``packaged_source`` (optional, repo-relative) is
    the locked package's source tree, which the apply lays ``.agents/skills/<name>-*``
    from, linking each into the harness folders, and verifies them against (Stories
    100.12 and 164.13); ``beside_skills`` (optional)
    names the folders the module's skill scripts load from beside the skills
    (skf: ``shared``, ``knowledge``), laid and verified the same way.
    """

    name: str
    own_installer: tuple[str, ...]
    config_paths: tuple[str, ...]
    pin: str | None
    packaged_source: str | None
    notes: str
    beside_skills: tuple[str, ...] = ()


def load_custom_modules(catalog: Mapping[str, Any]) -> tuple[CustomModuleDef, ...]:
    """Parse ``custom_modules`` from a loaded catalog (tolerant of a missing key).

    Raises ``UpgradeError`` naming the catalog key on a non-list value, a
    non-mapping entry, an empty ``name``, or an ``own_installer`` that is not a
    non-empty list of strings. ``pin`` is ``None`` unless a non-empty string.
    """
    raw = catalog.get("custom_modules") or []
    if not isinstance(raw, list):
        raise UpgradeError(f"release catalog key `custom_modules` must be a list, got {type(raw).__name__}")
    out: list[CustomModuleDef] = []
    for index, entry in enumerate(raw):
        key = f"custom_modules[{index}]"
        if not isinstance(entry, Mapping):
            raise UpgradeError(f"release catalog key `{key}` is not a mapping")
        name = entry.get("name")
        if not isinstance(name, str) or not name.strip():
            raise UpgradeError(f"release catalog key `{key}.name` must be a non-empty string")
        own = entry.get("own_installer")
        if not isinstance(own, list) or not own or not all(isinstance(part, str) and part.strip() for part in own):
            raise UpgradeError(
                f"release catalog key `{key}.own_installer` must be a non-empty list "
                "of argv strings (e.g. [bmad-module-skill-forge, update])"
            )
        config_paths_raw = entry.get("config_paths") or []
        if not isinstance(config_paths_raw, list):
            raise UpgradeError(f"release catalog key `{key}.config_paths` must be a list")
        config_paths = tuple(str(p).replace("\\", "/") for p in config_paths_raw if str(p).strip())
        pin_raw = entry.get("pin")
        pin = pin_raw.strip() if isinstance(pin_raw, str) and pin_raw.strip() else None
        source_raw = entry.get("packaged_source")
        packaged_source = (
            str(source_raw).replace("\\", "/") if isinstance(source_raw, str) and source_raw.strip() else None
        )
        beside_raw = entry.get("beside_skills") or []
        if not isinstance(beside_raw, list) or not all(_is_plain_folder_name(part) for part in beside_raw):
            raise UpgradeError(
                f"release catalog key `{key}.beside_skills` must be a list of plain folder names "
                "(no path separator, no leading dot), e.g. [shared, knowledge]"
            )
        out.append(
            CustomModuleDef(
                name=name.strip(),
                own_installer=tuple(part.strip() for part in own),
                config_paths=config_paths,
                pin=pin,
                packaged_source=packaged_source,
                notes=str(entry.get("notes") or "").strip(),
                beside_skills=tuple(dict.fromkeys(beside_raw)),
            )
        )
    return tuple(out)


def _is_plain_folder_name(value: object) -> bool:
    """A single path component the apply may lay under ``.agents/skills`` — never a way out of it."""
    return (
        isinstance(value, str)
        and bool(value)
        and value == value.strip()
        and not value.startswith(".")
        and "/" not in value
        and "\\" not in value
    )


# ── the review branch and the tree fingerprints (CAP-10) ──────────────────


def default_apply_branch(target_version: str) -> str:
    """Review-branch name for a deliberate apply of *target_version*."""
    return f"steward/bmad-core-upgrade-{target_version}"


def _git(
    *args: str,
    cwd: Path,
    check: bool = True,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=check,
        capture_output=True,
        text=True,
    )


def assert_clean_tree(repo: Path) -> None:
    """Refuse apply when the working tree is dirty (uncommitted changes)."""
    if not (repo / ".git").exists() and not (repo / ".git").is_file():
        # Bare fixtures without git are only allowed via injected runners in tests;
        # production apply always requires a git checkout.
        raise UpgradeError("apply requires a git checkout (no .git found) — refuse to mutate in place")
    status = _git("status", "--porcelain", cwd=repo)
    dirty = status.stdout.strip()
    if dirty:
        preview = "\n".join(dirty.splitlines()[:20])
        raise UpgradeError(f"apply requires a clean working tree; refuse to start with dirty paths:\n{preview}")


def _walk_files(folder: Path, ancestors: frozenset[str]) -> Iterator[Path]:
    """Every file under *folder* as the real tree holds it (Story 164.13).

    A link to a folder is entered and a link to a file is read, so a folder of
    harness links and a skill's ``active`` link are walked as what they reach. A
    link back into a folder this walk is inside is not entered again, and a link
    that resolves nowhere is no file. A folder the walk cannot read, and a link it
    cannot follow (a loop of two links raises ``ELOOP``), are no file either, as
    they were to the ``rglob`` walk this one replaced (Story 165.1).
    """
    try:
        with os.scandir(folder) as scan:
            entries = sorted(scan, key=lambda entry: entry.name)
    except OSError:
        return
    for entry in entries:
        path = Path(entry.path)
        try:
            is_dir = entry.is_dir()
            is_file = not is_dir and entry.is_file()
        except OSError:
            continue
        if is_dir:
            real = os.path.realpath(path)
            if real not in ancestors:
                yield from _walk_files(path, ancestors | {real})
        elif is_file:
            yield path


def _fingerprint_tree(repo: Path, root: Path) -> dict[str, str]:
    """``{path relative to repo: sha256-hex}`` for every file under *root*, read through its links.

    Pass ``root`` as *repo* too to key a tree by its own root (CAP-15 compares an
    installed skill dir against the packaged copy that way). Since Story 164.13 the
    walk enters links (``_walk_files``): ``Path.rglob`` entered none, so a folder of
    links fingerprinted as empty and two skills whose ``active`` links reach
    different versions fingerprinted as equal.
    """
    if not root.is_dir():
        return {}
    out: dict[str, str] = {}
    for path in _walk_files(root, frozenset({os.path.realpath(root)})):
        rel = str(path.relative_to(repo)).replace("\\", "/")
        out[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return dict(sorted(out.items()))


def fingerprint_custom_tree(repo: Path) -> dict[str, str]:
    """Return ``{relative_path: sha256-hex}`` for every file under ``_bmad/custom/**``."""
    return _fingerprint_tree(repo, repo / _CUSTOM_RELATIVE_PATH)


def compare_custom_fingerprints(
    before: Mapping[str, str],
    after: Mapping[str, str],
) -> tuple[bool, tuple[str, ...], str | None]:
    """Return ``(identical, differing_paths, reason_or_none)``."""
    before_keys = set(before)
    after_keys = set(after)
    differs: list[str] = []
    for path in sorted(before_keys | after_keys):
        if path not in before:
            differs.append(f"{path} (added)")
        elif path not in after:
            differs.append(f"{path} (removed)")
        elif before[path] != after[path]:
            differs.append(f"{path} (content changed)")
    if not differs:
        return True, (), None
    reason = (
        "_bmad/custom/** is NOT byte-identical after apply — "
        "installer or side effect touched custom; named paths: " + ", ".join(differs)
    )
    return False, tuple(differs), reason


def create_review_branch(repo: Path, branch: str) -> str:
    """Create and check out *branch* from HEAD; return the snapshot SHA.

    Refuses if *branch* already exists — never clobber an existing review branch.
    """
    head = _git("rev-parse", "HEAD", cwd=repo).stdout.strip()
    exists = _git(
        "show-ref",
        "--verify",
        "--quiet",
        f"refs/heads/{branch}",
        cwd=repo,
        check=False,
    )
    if exists.returncode == 0:
        raise UpgradeError(
            f"review branch {branch!r} already exists — refuse to clobber; "
            "choose --branch or delete the stale branch after review"
        )
    _git("checkout", "-b", branch, cwd=repo)
    return head


def list_changed_paths(repo: Path) -> tuple[str, ...]:
    """Porcelain paths after the installer ran (the reviewable installer diff)."""
    status = _git("status", "--porcelain", cwd=repo, check=False)
    paths: list[str] = []
    for line in status.stdout.splitlines():
        if not line.strip():
            continue
        # porcelain: XY PATH or XY ORIG -> PATH
        rest = line[3:] if len(line) > 3 else line.strip()
        if " -> " in rest:
            rest = rest.split(" -> ", 1)[1]
        paths.append(rest.strip())
    return tuple(paths)


_PYCACHE_DIR_NAME = "__pycache__"


_EXECUTABLE_MARK = ":x"


def _fingerprint_skill_dir(root: Path) -> dict[str, str]:
    """``_fingerprint_tree`` keyed by *root*, without ``__pycache__`` (a helper that ran is no difference), and with an
    executable file's digest marked: a folder that lost a script's executable bit is a changed folder
    (DW-steward-164-7-9). Only this fingerprint reads a mode; ``_fingerprint_tree`` stays the content of a file."""
    return {
        rel: digest + (_EXECUTABLE_MARK if (root / rel).stat().st_mode & 0o111 else "")
        for rel, digest in _fingerprint_tree(root, root).items()
        if _PYCACHE_DIR_NAME not in rel.split("/")
    }


def _packaged_skill_dir_names(source: Path, module: CustomModuleDef) -> tuple[list[str], list[str]]:
    """``(names to compare, beside_skills names the package does not ship)`` for one module."""
    prefix = f"{module.name}-"
    names = sorted(p.name for p in source.iterdir() if p.is_dir() and p.name.startswith(prefix))
    absent: list[str] = []
    for name in module.beside_skills:
        if name in names:
            continue
        if (source / name).is_dir():
            names.append(name)
        else:
            absent.append(name)
    return names, absent


def _verify_custom_module_skill_dirs(
    repo: Path, module: CustomModuleDef
) -> tuple[SkillDirVerification | None, tuple[str, ...]]:
    """Compare every packaged ``<name>-*`` dir, and every ``beside_skills`` dir, with ``.agents/skills/<dir>``."""
    if not module.packaged_source:
        return None, (f"{module.name}: no packaged_source in the catalog — skill-dir verification skipped",)
    source = repo / module.packaged_source
    if not source.is_dir():
        return None, (
            f"{module.name}: packaged source {module.packaged_source} absent — skill-dir verification skipped",
        )
    prefix = f"{module.name}-"
    installed_root = repo / skill_tree.CANONICAL
    names, absent = _packaged_skill_dir_names(source, module)
    if not names:
        return None, (
            f"{module.name}: packaged source {module.packaged_source} holds no "
            f"{prefix}* dirs — skill-dir verification skipped",
        )
    equal = 0
    mismatched: list[str] = []
    missing: list[str] = []
    unreadable: list[str] = []
    for name in names:
        installed = installed_root / name
        if not installed.is_dir():
            missing.append(name)
            continue
        packaged = source / name
        try:
            same = _fingerprint_skill_dir(installed) == _fingerprint_skill_dir(packaged)
        except OSError as exc:
            unreadable.append(f"{name} ({exc})")
            same = False
        if same:
            equal += 1
        else:
            mismatched.append(name)
    verification = SkillDirVerification(
        packaged_source=module.packaged_source,
        expected=len(names),
        equal=equal,
        mismatched=tuple(mismatched),
        missing=tuple(missing),
        ok=not mismatched and not missing,
    )
    notes: list[str] = []
    if absent:
        notes.append(
            f"{module.name}: the catalog names {', '.join(absent)} beside the skills, but the packaged "
            f"source {module.packaged_source} holds no such folder — not compared"
        )
    if unreadable:
        notes.append(f"{module.name}: could not read {'; '.join(unreadable)} — counted as mismatched")
    if not verification.ok:
        notes.append(
            f"{module.name}: {skill_tree.CANONICAL.as_posix()}/{prefix}* differs from the packaged "
            f"source {module.packaged_source} — mismatched: {', '.join(mismatched) or '(none)'}; "
            f"missing: {', '.join(missing) or '(none)'} (finding only — does not gate ok)"
        )
    return verification, tuple(notes)


def _remove_path(path: Path) -> None:
    """Remove a file, a link or a whole folder. A link is unlinked, never followed."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def _replace_skill_dir(packaged: Path, installed: Path) -> str | None:
    """Make *installed* a copy of *packaged* by a swap; the old copy is moved aside, never deleted in place.

    The packaged copy is written beside *installed* first. Then the old copy is
    renamed aside and the new one renamed in; when the second rename fails the
    old copy is renamed back. So *installed* is the whole old copy or the whole
    new one, with one exception the error names: when the way back fails too,
    the old copy stays beside the folder as ``.<name>.replaced``. A run that
    finds that copy and no folder puts it back before anything else, so neither
    such a failure nor a run killed between the two renames loses it. Raises
    ``OSError``. Returns a note when the swap held but the old copy could not be
    removed afterwards, else ``None``. Refuses, with nothing written, an *installed*
    that is a link (Story 164.13): a writer never writes through a link.
    """
    staging = installed.with_name(f".{installed.name}.laying")
    retired = installed.with_name(f".{installed.name}.replaced")
    if (retired.is_symlink() or retired.exists()) and not (installed.is_symlink() or installed.exists()):
        retired.rename(installed)  # an interrupted swap: the only copy goes back first
    if installed.is_symlink():
        raise skill_tree.SkillWriteRefused(
            f"{installed.name} is a link (-> {os.readlink(installed)}); a writer never writes through a link"
        )
    _remove_path(staging)  # what an interrupted run left
    _remove_path(retired)
    try:
        shutil.copytree(packaged, staging, ignore=shutil.ignore_patterns(_PYCACHE_DIR_NAME))
        had_old = installed.is_symlink() or installed.exists()
        if had_old:
            installed.rename(retired)
        try:
            staging.rename(installed)
        except OSError as exc:
            if had_old:
                try:
                    retired.rename(installed)
                except OSError as back:
                    raise OSError(
                        f"{exc}; and the copy it replaced could not be put back ({back}): it is kept at "
                        f"{retired.name} beside the folder, and the next run restores it"
                    ) from exc
            raise
    except OSError as exc:
        with contextlib.suppress(OSError):
            _remove_path(staging)
        if staging.is_symlink() or staging.exists():
            raise OSError(f"{exc}; a partial copy stays at {staging.name} beside the folder") from exc
        raise
    try:
        _remove_path(retired)
    except OSError as exc:
        return f"the copy it replaced could not be removed and stays at {retired.name}: {exc}"
    return None


def _lay_custom_module_skill_dirs(repo: Path, module: CustomModuleDef) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """Lay ``.agents/skills/<name>-*`` and the ``beside_skills`` dirs from the packaged source (Stories 100.12, 164.13).

    The lock pins the module's package; the core installer clones the module's
    repository at a ref of its own choosing, and on this estate no installer
    writes the folders beside the skills. So after both installers a dir that
    differs from the packaged source, or is missing, is replaced whole by the
    packaged copy. A dir that already equals it is not touched. Since Story
    164.13 the dir is the real one under ``.agents/skills/``, and each missing
    link to it in ``.claude/skills/`` and ``.devin/skills/`` is made after it
    (``skill_tree``): a name whose write would go through a link, whose harness
    entry is a real folder, or that a locked module owns is refused and noted,
    and a link that resolves is never removed. Returns ``(names laid, notes)``;
    no packaged source means nothing is laid.
    """
    if not module.packaged_source:
        return (), ()
    source = repo / module.packaged_source
    if not source.is_dir():
        return (), ()
    installed_root = repo / skill_tree.CANONICAL
    shown = skill_tree.CANONICAL.as_posix()
    names, _absent = _packaged_skill_dir_names(source, module)
    laid: list[str] = []
    notes: list[str] = []
    for name in names:
        packaged = source / name
        installed = installed_root / name
        try:
            skill_tree.refuse_write(repo, (name,))
            same = (
                installed.is_dir()
                and not installed.is_symlink()
                and _fingerprint_skill_dir(installed) == _fingerprint_skill_dir(packaged)
            )
            leftover = None if same else _replace_skill_dir(packaged, installed)
        except (OSError, skill_tree.SkillWriteRefused) as exc:
            # A refusal, or a read, a copy or a swap that failed: the folder is as it was, and the verification
            # reports it.
            notes.append(f"{module.name}: could not lay {shown}/{name} from the packaged source: {exc}")
            continue
        if not same:
            laid.append(name)
        if leftover:
            notes.append(f"{module.name}: {shown}/{name} was laid, but {leftover}")
        try:
            notes.extend(f"{module.name}: {note}" for note in skill_tree.link_harnesses(repo, name))
        except (OSError, skill_tree.SkillWriteRefused) as exc:
            notes.append(f"{module.name}: {shown}/{name} is in place, but could not be linked: {exc}")
    if laid:
        notes.append(
            f"{module.name}: laid from the packaged source {module.packaged_source} (each differed from it "
            f"or was missing after the installers ran): {', '.join(laid)}"
        )
    return tuple(laid), tuple(notes)


# ============================================================================ BMAD v7: one move = a change of pinned refs
#
# Story 165.1 (STEWRD-CAP-196): the pre-flight reads the module set, the rows that move and the target's
# own records; the apply installs at pinned refs through the Skills CLI the locked bmad-method package carries, runs
# the estate's setup step and the override check, and holds the result to the lock check. Each rule this section
# judges by is a script's of this repository (scripts/skill_lock_check.py, scripts/bmad_setup.py,
# scripts/bmad_override_check.py), called and never copied, so the duty and those checks cannot disagree.

_MODULE_SET_RELATIVE_PATH = skill_tree.MODULE_SET
_LOCK_RELATIVE_PATH = skill_tree.LOCK
_SETUP_ANSWERS_RELATIVE_PATH = Path("docs/governance/bmad-setup-answers.toml")
_ESTATE_SCRIPTS_RELATIVE_PATH = Path("docs/governance/bmad-estate-scripts.toml")
_SETUP_STEP_RELATIVE_PATH = Path("scripts/bmad_setup.py")
_OVERRIDE_CHECK_RELATIVE_PATH = Path("scripts/bmad_override_check.py")
_SKF_RELATIVE_PATH = Path("_bmad/skf")
_SKILL_ROOTS = (skill_tree.CANONICAL, *skill_tree.HARNESS_FOLDERS)
# The rows a move takes by default: BMAD-METHOD's modules, which share one ref.
_BMAD_METHOD_REPO = "bmad-code-org/BMAD-METHOD"
# The Skills CLI the module set names: the copy the locked bmad-method package carries, never `npx` (the station
# Dream's 2026-12-11 entry), run with node from the Guild environment when node is not on PATH.
_SKILLS_CLI_RELATIVE_PATH = Path(
    ".pixi/envs/pyforge-guild/lib/node_modules/bmad-method/node_modules/skills/bin/cli.mjs"
)
_GITHUB_CLONE_URL = "https://github.com/{repo}.git"
# Overrides that are not a skill's layer (the override check's NOT_SKILL_LAYERS).
_NOT_SKILL_LAYERS = frozenset({"config", "rules"})
_APPLY_FORMS = ("add", "restore", "update")

#: Skill Forge, the one custom module (CAP-15; STEWRD-CAP-193): outside the lock (operator ruling 2026-12-07 (y)), its
#: folders laid under ``.agents/skills/`` from the conda package ``pixi.lock`` pins. Since Story 165.1 this is its
#: definition; the 6.x release catalogs that carried it are archived.
SKILL_FORGE_MODULE: dict[str, Any] = {
    "name": "skf",
    "own_installer": ["bmad-module-skill-forge", "update"],
    "config_paths": ["_bmad/skf/config.yaml"],
    "packaged_source": ".pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src",
    "beside_skills": ["shared", "knowledge"],
}

#: Runs one argv in a folder with an environment (``None``: the caller's); tests pass a fake.
ToolRunner = Callable[[Sequence[str], Path, Mapping[str, str] | None], subprocess.CompletedProcess[str]]


def default_tool_runner(
    argv: Sequence[str], cwd: Path, env: Mapping[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    """Run *argv* in *cwd* with stdin closed, so nothing it runs can wait on a prompt."""
    return subprocess.run(
        list(argv),
        cwd=cwd,
        env=dict(env) if env is not None else None,
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        check=False,
    )


def _last_line(text: str | None) -> str:
    lines = [line for line in (text or "").strip().splitlines() if line.strip()]
    return lines[-1] if lines else "(no output)"


def _layout_check(repo: Path) -> Any:
    """``scripts/skill_lock_check.py`` of *repo*, loaded as ``skill_tree`` loads it: its rules are the move's."""
    script = repo / skill_tree.LAYOUT_CHECK
    if not script.is_file():
        raise UpgradeError(f"{skill_tree.LAYOUT_CHECK.as_posix()} is missing, so no ref and no lock can be judged")
    try:
        return skill_tree._load_layout_check(script)
    except Exception as exc:  # a refusal to load, or the script's own error on import: no rule to judge by
        raise UpgradeError(f"cannot load {skill_tree.LAYOUT_CHECK.as_posix()}: {exc}") from None


def refuse_branch_ref(repo: Path, ref: str | None) -> str:
    """*ref* when it is a release tag or a full commit, by the lock check's own rule; else ``UpgradeError``."""
    if not ref:
        raise UpgradeError("--target REF is required: a release tag or a full commit")
    if not _layout_check(repo)._is_pinned(ref):
        raise UpgradeError(
            f"refuse the ref {ref!r}: it is a branch name, not a release tag or a full commit, so an install at it "
            "would move with the branch"
        )
    return ref


@dataclass(frozen=True)
class ModuleSetRow:
    """One ``[[source]]`` row of ``docs/governance/bmad-module-set.toml``."""

    name: str
    repo: str
    path: str
    ref: str
    commit: str
    skills: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "skills": list(self.skills)}


def read_module_set(repo: Path) -> tuple[tuple[str, ...], tuple[ModuleSetRow, ...]]:
    """``(install ids, rows)`` of the module set: the ids the Skills CLI is given (``install_ids``; Story 172.2,
    STEWRD-CAP-213), not the list of harnesses the estate serves (``harnesses``). An ``install_ids`` that is no list
    of plain ids (a non-string, an empty id, an id that starts with a dash, which the CLI would read as an option)
    reads as none: the apply then refuses it whole, and never goes on with the entries that are left."""
    path = repo / _MODULE_SET_RELATIVE_PATH
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise UpgradeError(f"{_MODULE_SET_RELATIVE_PATH.as_posix()} cannot be read: {exc}") from None
    listed = data.get("install_ids", [])
    plain = isinstance(listed, list) and all(
        isinstance(item, str) and item and not item.startswith("-") for item in listed
    )
    install_ids = tuple(listed) if plain else ()
    rows: list[ModuleSetRow] = []
    for raw in data.get("source", []) or []:
        if not isinstance(raw, dict):
            continue
        rows.append(
            ModuleSetRow(
                name=str(raw.get("name", "")),
                repo=str(raw.get("repo", "")),
                path=str(raw.get("path", "")).strip("/"),
                ref=str(raw.get("ref", "")),
                commit=str(raw.get("commit", "")),
                skills=tuple(item for item in raw.get("skills", []) or [] if isinstance(item, str)),
            )
        )
    if not rows:
        raise UpgradeError(f"{_MODULE_SET_RELATIVE_PATH.as_posix()} names no [[source]] row")
    return install_ids, tuple(rows)


def select_rows(rows: Sequence[ModuleSetRow], names: Sequence[str] | None) -> tuple[ModuleSetRow, ...]:
    """The rows a move takes: *names*, or every BMAD-METHOD row; one repository per move."""
    if names:
        by_name = {row.name: row for row in rows}
        unknown = [name for name in names if name not in by_name]
        if unknown:
            raise UpgradeError(f"the module set has no row named {', '.join(unknown)}")
        chosen = tuple(by_name[name] for name in dict.fromkeys(names))
    else:
        chosen = tuple(row for row in rows if row.repo == _BMAD_METHOD_REPO)
        if not chosen:
            raise UpgradeError(f"the module set has no {_BMAD_METHOD_REPO} row; name the rows with --source")
    repos = sorted({row.repo for row in chosen})
    if len(repos) != 1:
        raise UpgradeError(
            f"one move is one repository at one ref, and the rows named span {', '.join(repos)}: run once per repository"
        )
    return chosen


def fetch_target_tree(repo_slug: str, ref: str, dest: Path, *, runner: ToolRunner = default_tool_runner) -> Path:
    """A checkout of *repo_slug* at *ref* in *dest*, fetched by git at depth 1.

    The pre-flight's one network step, taken only when no ``--target-tree`` is given; no test runs it. Git never
    prompts on a terminal (``GIT_TERMINAL_PROMPT=0``): a repository that asks for credentials is a failed fetch.
    """
    url = _GITHUB_CLONE_URL.format(repo=repo_slug)
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    for argv in (
        ["git", "init", "-q", str(dest)],
        ["git", "-C", str(dest), "fetch", "-q", "--depth", "1", url, ref],
        ["git", "-C", str(dest), "checkout", "-q", "FETCH_HEAD"],
    ):
        done = runner(argv, dest.parent, env)
        if done.returncode != 0:
            raise UpgradeError(
                f"cannot fetch {repo_slug} at {ref}: `{' '.join(argv)}` exited {done.returncode}: "
                f"{_last_line(done.stderr or done.stdout)}"
            )
    return dest


def _read_toml_file(path: Path) -> dict[str, Any] | None:
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, tomllib.TOMLDecodeError:
        return None


def _lock_skills(repo: Path) -> dict[str, dict[str, Any]]:
    try:
        data = json.loads((repo / _LOCK_RELATIVE_PATH).read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, ValueError:
        return {}
    skills = data.get("skills") if isinstance(data, dict) else None
    return {name: entry for name, entry in (skills or {}).items() if isinstance(entry, dict)}


def _remove_retired_skill(repo: Path, name: str) -> tuple[str, ...]:
    """Take away what is left of a retired skill: its folder, its harness links and its lock row (STEWRD-CAP-209).

    The Skills CLI's ``remove`` can leave any of the three: 1.9.1 took only the harness links of the two skills v7.3.0
    retires (the rehearsal of 2026-12-22), and the lock check then stopped the apply. Returns what this step removed,
    in that order; an empty tuple when the CLI left nothing. A name that is not one folder name is never touched.
    """
    if not _is_plain_folder_name(name):
        return ()
    left: list[str] = []
    folder = repo / skill_tree.CANONICAL / name
    if os.path.lexists(folder):
        _remove_path(folder)
        left.append("its folder")
    links = [repo / harness / name for harness in skill_tree.HARNESS_FOLDERS]
    found = [link for link in links if os.path.lexists(link)]
    for link in found:
        _remove_path(link)
    if found:
        left.append("its harness links")
    lock_path = repo / _LOCK_RELATIVE_PATH
    try:
        data = json.loads(lock_path.read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, ValueError:
        data = None
    skills = data.get("skills") if isinstance(data, dict) else None
    if isinstance(skills, dict) and name in skills:
        del skills[name]
        lock_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")  # the Skills CLI's own layout
        left.append("its lock row")
    return tuple(left)


def _installed_skill_names(repo: Path, rows: Sequence[ModuleSetRow]) -> set[str]:
    """Every skill the estate installs: the module set's rows, the lock, and the entries of the real tree."""
    names = {skill for row in rows for skill in row.skills} | set(_lock_skills(repo))
    canonical = repo / skill_tree.CANONICAL
    if canonical.is_dir():
        names.update(entry.name for entry in canonical.iterdir())
    return names


# --------------------------------------------------------------------------- the pre-flight (CAP-9 as amended)


@dataclass(frozen=True)
class RetiredSkillFinding:
    """A skill the estate installs that a target ``retired.toml`` renames (``successor``) or removes."""

    name: str
    successor: str | None
    row: str
    record: str

    @property
    def kind(self) -> str:
        return "renamed" if self.successor else "removed"

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "kind": self.kind}


@dataclass(frozen=True)
class OverrideFinding:
    """A key of ``_bmad/custom/<skill>.toml`` the target skill's ``customize.toml`` does not take."""

    file: str
    key: str
    kind: str
    message: str

    def line(self) -> str:
        return f"{self.file}: {self.key or '-'}: {self.kind}: {self.message}"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class QuestionFinding:
    """A target ``[[bmod.config_questions]]`` key with no row in the tracked answers."""

    module: str
    key: str
    scope: str
    record: str

    def line(self) -> str:
        return (
            f"setup question {self.module}.{self.key} ({self.scope}; {self.record}) has no answer in "
            f"{_SETUP_ANSWERS_RELATIVE_PATH.as_posix()}"
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class MigrationOffer:
    """A target ``migration-<n>.toml`` the installed records do not hold."""

    module: str
    record: str
    from_version: str
    to_version: str
    title: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PreflightReport:
    """CAP-9 on v7: what a move of *rows* to *target_ref* would change, read from the target's own records."""

    target_ref: str
    repo_slug: str
    rows: tuple[ModuleSetRow, ...]
    retired: tuple[RetiredSkillFinding, ...]
    overrides: tuple[OverrideFinding, ...]
    questions: tuple[QuestionFinding, ...]
    migrations: tuple[MigrationOffer, ...]
    added: tuple[tuple[str, str], ...]
    notes: tuple[str, ...] = ()

    @property
    def blocking(self) -> tuple[str, ...]:
        """Why the apply refuses: a question setup would ask, or an override that would stop rendering."""
        return tuple(finding.line() for finding in self.questions) + tuple(
            f"override {finding.line()}" for finding in self.overrides
        )

    def renames(self) -> dict[str, str]:
        return {item.name: item.successor for item in self.retired if item.successor}

    def skills_after(self, row: ModuleSetRow) -> tuple[str, ...]:
        """The row's skill names at the target: a renamed name takes its successor, a removed one goes."""
        removed = {item.name for item in self.retired if not item.successor}
        renames = self.renames()
        return tuple(dict.fromkeys(renames.get(name, name) for name in row.skills if name not in removed))

    def to_dict(self) -> dict[str, Any]:
        return {
            "target_ref": self.target_ref,
            "repo": self.repo_slug,
            "rows": [row.to_dict() for row in self.rows],
            "retired": [item.to_dict() for item in self.retired],
            "overrides": [item.to_dict() for item in self.overrides],
            "questions": [item.to_dict() for item in self.questions],
            "migrations": [item.to_dict() for item in self.migrations],
            "added": [{"row": row, "skill": skill} for row, skill in self.added],
            "blocking": list(self.blocking),
            "notes": list(self.notes),
        }


# Where v7 keeps its override rule: the locked ``bmad`` skill's copy, then the copy setup writes into _bmad/scripts/.
_CONFIG_UTILS_CANDIDATES = (
    skill_tree.CANONICAL / "bmad" / "scripts" / "config_utils.py",
    Path("_bmad/scripts/config_utils.py"),
)

OverrideRule = Callable[..., None]


def _v7_override_rule(repo: Path) -> tuple[OverrideRule | None, str]:
    """v7's own ``config_utils._validate_override_against_schema`` from the installed, locked copy, and where it was
    read; ``(None, why)`` when no copy loads. The fetched target's copy is never run: the apply's override check runs
    the target's own rule once it is installed."""
    why = "no installed config_utils.py"
    for rel in _CONFIG_UTILS_CANDIDATES:
        path = repo / rel
        if not path.is_file():
            continue
        try:
            rule = getattr(skill_tree._load_layout_check(path), "_validate_override_against_schema")
        except Exception as exc:  # an import error of the installed copy: no rule from it
            why = f"{rel.as_posix()} does not load: {exc}"
            continue
        if callable(rule):
            return rule, rel.as_posix()
        why = f"{rel.as_posix()} has no _validate_override_against_schema"
    return None, why


def _override_schema_findings(override: Any, schema: Any, *, file: str, prefix: str) -> list[OverrideFinding]:
    """The part of v7's rule steward can state when no installed copy loads: an unknown key, or a table, list or value
    where the skill declares another kind, is a finding (v7 also judges a value's type and a list's items)."""
    if isinstance(schema, dict):
        if not isinstance(override, dict):
            return [OverrideFinding(file, prefix, "type-mismatch", f"`{prefix}` must be a table")]
        if not schema:
            return []
        out: list[OverrideFinding] = []
        for key, value in override.items():
            child = f"{prefix}.{key}" if prefix else str(key)
            if key not in schema:
                out.append(OverrideFinding(file, child, "unknown-key", "the target skill does not declare it"))
            else:
                out.extend(_override_schema_findings(value, schema[key], file=file, prefix=child))
        return out
    if isinstance(schema, list) and not isinstance(override, list):
        return [OverrideFinding(file, prefix, "type-mismatch", f"`{prefix}` must be a list")]
    if not isinstance(schema, (dict, list)) and isinstance(override, (dict, list)):
        return [OverrideFinding(file, prefix, "type-mismatch", f"`{prefix}` must be a {type(schema).__name__}")]
    return []


def _team_overrides(repo: Path) -> list[tuple[str, Path]]:
    """``(skill name, file)`` of each tracked-shape override in ``_bmad/custom/`` (not ``.user``, not config/rules)."""
    custom = repo / _CUSTOM_RELATIVE_PATH
    if not custom.is_dir():
        return []
    out: list[tuple[str, Path]] = []
    for path in sorted(custom.glob("*.toml")):
        stem = path.name[: -len(".toml")]
        if stem.endswith(".user") or stem in _NOT_SKILL_LAYERS:
            continue
        out.append((stem, path))
    return out


def _target_skill_dir(bases: Sequence[Path], name: str) -> Path | None:
    for base in bases:
        candidate = base / name
        if (candidate / "SKILL.md").is_file():
            return candidate
    return None


def _records(bases: Sequence[Path], pattern: str) -> list[Path]:
    return sorted({path for base in bases for path in base.rglob(pattern) if path.is_file()})


def _preflight_from_tree(
    repo: Path, *, target_ref: str, rows: Sequence[ModuleSetRow], moved: Sequence[ModuleSetRow], tree: Path
) -> PreflightReport:
    notes: list[str] = []
    bases: list[Path] = []
    base_of: dict[str, Path] = {}
    for row in moved:
        base = tree / row.path
        if not base.is_dir():
            raise UpgradeError(
                f"the target tree {tree} has no {row.path}/: is it a checkout of {row.repo} at {target_ref}?"
            )
        bases.append(base)
        base_of[row.name] = base

    def shown(path: Path) -> str:
        return path.relative_to(tree).as_posix()

    installed = _installed_skill_names(repo, rows)
    row_of = {skill: row.name for row in rows for skill in row.skills}
    moved_names = {row.name for row in moved}
    # A name another row installs is that module's, and a name the target still ships is not retired by it.
    kept_elsewhere = {skill for row in rows if row.name not in moved_names for skill in row.skills}
    shipped = {p.name for base in bases for p in base.iterdir() if (p / "SKILL.md").is_file()}
    retired: list[RetiredSkillFinding] = []
    seen: set[str] = set()
    for record in _records(bases, "retired.toml"):
        data = _read_toml_file(record)
        if data is None:
            notes.append(f"{shown(record)} cannot be read, so its retired names are not judged")
            continue
        pairs: list[tuple[str, str | None]] = [
            (str(item["from"]), str(item["to"]) if isinstance(item.get("to"), str) else None)
            for item in data.get("renamed", []) or []
            if isinstance(item, dict) and isinstance(item.get("from"), str)
        ]
        pairs += [(name, None) for name in data.get("removed", []) or [] if isinstance(name, str)]
        for name, successor in pairs:
            if name in installed and name not in seen and name not in kept_elsewhere and name not in shipped:
                seen.add(name)
                retired.append(RetiredSkillFinding(name, successor, row_of.get(name, "-"), shown(record)))

    renames = {item.name: item.successor for item in retired if item.successor}
    overrides: list[OverrideFinding] = []
    rule, rule_source = _v7_override_rule(repo)
    if rule is None:
        notes.append(f"overrides are judged by steward's table rule only: {rule_source}")
    moved_skills = {skill for row in moved for skill in row.skills} | set(renames.values())
    for name, path in _team_overrides(repo):
        target_name = renames.get(name, name)
        if target_name not in moved_skills and name not in moved_skills:
            continue  # another row's skill: not this move's
        file = path.relative_to(repo).as_posix()
        skill_dir = _target_skill_dir(bases, target_name)
        if skill_dir is None:
            overrides.append(OverrideFinding(file, "", "no-skill", f"the target ships no skill {target_name}"))
            continue
        schema = _read_toml_file(skill_dir / "customize.toml")
        if schema is None:
            overrides.append(
                OverrideFinding(file, "", "no-customize", f"{shown(skill_dir)}/customize.toml is missing or unreadable")
            )
            continue
        data = _read_toml_file(path)
        if data is None:
            overrides.append(OverrideFinding(file, "", "invalid-toml", "the override cannot be read"))
            continue
        if rule is None:
            overrides.extend(_override_schema_findings(data, schema, file=file, prefix=""))
            continue
        errors: list[dict[str, str]] = []
        try:
            rule(data, schema, source=path, prefix="", errors=errors)
        except Exception as exc:  # the rule's own failure on this file: a finding, never a pass
            errors.append({"kind": "rule-failed", "key": "", "message": f"{rule_source} raised {exc!r}"})
        overrides.extend(
            OverrideFinding(file, str(error.get("key", "")), str(error.get("kind", "")), str(error.get("message", "")))
            for error in errors
        )

    answers_data = _read_toml_file(repo / _SETUP_ANSWERS_RELATIVE_PATH)
    if answers_data is None:
        notes.append(f"{_SETUP_ANSWERS_RELATIVE_PATH.as_posix()} is missing or unreadable: no question is answered")
        answers_data = {}
    answers = answers_data.get("modules", {}) if isinstance(answers_data.get("modules"), dict) else {}
    questions: list[QuestionFinding] = []
    target_records: dict[tuple[str, str, str], Path] = {}
    for record in _records(bases, "bmod.toml"):
        bmod = (_read_toml_file(record) or {}).get("bmod")
        if not isinstance(bmod, dict) or not isinstance(bmod.get("code"), str):
            continue
        code = bmod["code"]
        table = answers.get(code)
        answered: dict[str, Any] = table if isinstance(table, dict) else {}
        for question in bmod.get("config_questions", []) or []:
            key = question.get("key") if isinstance(question, dict) else None
            if isinstance(key, str) and key not in answered:
                questions.append(QuestionFinding(code, key, str(question.get("scope") or "team"), shown(record)))
    for record in _records(bases, "migration-*.toml"):
        migration = (_read_toml_file(record) or {}).get("migration")
        if isinstance(migration, dict) and all(
            isinstance(migration.get(key), str) for key in ("module", "from", "to", "title")
        ):
            target_records[(migration["module"], migration["from"], migration["to"])] = record
    installed_migrations: set[tuple[str, str, str]] = set()
    canonical = repo / skill_tree.CANONICAL
    if canonical.is_dir():
        for record in sorted(canonical.glob("*/migration-*.toml")):
            migration = (_read_toml_file(record) or {}).get("migration")
            if isinstance(migration, dict):
                installed_migrations.add(
                    (str(migration.get("module")), str(migration.get("from")), str(migration.get("to")))
                )
    migrations = [
        MigrationOffer(
            key[0], shown(record), key[1], key[2], str((_read_toml_file(record) or {})["migration"]["title"])
        )
        for key, record in sorted(target_records.items())
        if key not in installed_migrations
    ]

    added: list[tuple[str, str]] = []
    successors = set(renames.values())
    for row in moved:
        row_ships = sorted(p.name for p in base_of[row.name].iterdir() if (p / "SKILL.md").is_file())
        added.extend((row.name, name) for name in row_ships if name not in row.skills and name not in successors)
    if added:
        notes.append(
            "the target ships skills its rows do not name; the apply installs only the names the module set lists: "
            + ", ".join(f"{name} ({row})" for row, name in added)
        )
    return PreflightReport(
        target_ref=target_ref,
        repo_slug=moved[0].repo,
        rows=tuple(moved),
        retired=tuple(retired),
        overrides=tuple(overrides),
        questions=tuple(questions),
        migrations=tuple(migrations),
        added=tuple(added),
        notes=tuple(notes),
    )


def _tree_commit(tree: Path, rev: str) -> str | None:
    """The commit *rev* names in the checkout at *tree*, or ``None`` when git cannot say: *tree* is no checkout of its own
    (a folder inside another repository is not one), or holds no such rev. A local read; it never touches the network."""
    top = default_tool_runner(["git", "-C", str(tree), "rev-parse", "--show-toplevel"], tree, None)
    if top.returncode != 0 or Path(top.stdout.strip()).resolve() != tree.resolve():
        return None
    done = default_tool_runner(["git", "-C", str(tree), "rev-parse", "--verify", "-q", f"{rev}^{{commit}}"], tree, None)
    found = (done.stdout or "").strip()
    return found if done.returncode == 0 and found else None


def _refuse_a_tree_at_another_ref(tree: Path, ref: str) -> None:
    """Refuse a ``--target-tree`` that git can show is a checkout at another commit than *ref* names (DW-steward-165-1-8).

    A tree that is no checkout, or does not hold *ref* (one fetched by that ref carries no tag), cannot be judged and
    is read as given, as before."""
    head = _tree_commit(tree, "HEAD")
    wanted = _tree_commit(tree, ref)
    if head is not None and wanted is not None and head != wanted:
        raise UpgradeError(
            f"--target-tree {tree} is a checkout at {head[:12]}, not at {ref} ({wanted[:12]}): check out {ref} there, "
            "or leave --target-tree out so git fetches it"
        )


def build_preflight_report(
    *,
    repo: Path,
    target_ref: str | None,
    sources: Sequence[str] | None = None,
    target_tree: Path | None = None,
    runner: ToolRunner = default_tool_runner,
) -> PreflightReport:
    """CAP-9 on v7: report what moving the module set's rows to *target_ref* would change; writes nothing.

    The target's records are read from *target_tree*, a checkout of the rows' repository at the ref; without one, it is
    fetched by git into a temporary folder (``fetch_target_tree``) and removed after.
    """
    ref = refuse_branch_ref(repo, target_ref)
    _install_ids, rows = read_module_set(repo)
    moved = select_rows(rows, sources)
    if target_tree is not None:
        if not target_tree.is_dir():
            raise UpgradeError(f"--target-tree {target_tree} is not a folder")
        _refuse_a_tree_at_another_ref(target_tree, ref)
        return _preflight_from_tree(repo, target_ref=ref, rows=rows, moved=moved, tree=target_tree)
    with tempfile.TemporaryDirectory(prefix="steward-bmad-target-") as scratch:
        tree = fetch_target_tree(moved[0].repo, ref, Path(scratch) / "target", runner=runner)
        return _preflight_from_tree(repo, target_ref=ref, rows=rows, moved=moved, tree=tree)


def format_preflight(report: PreflightReport, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(report.to_dict(), indent=2, sort_keys=True)
    lines = [
        "steward upgrade bmad-core — pre-flight (report-only)",
        f"target:  {report.target_ref} ({report.repo_slug})",
        "rows:    " + ", ".join(f"{row.name} {row.ref}" for row in report.rows),
        "",
        f"## Skills a target retired.toml renames or removes [{len(report.retired)}]",
    ]
    lines += [
        f"- {item.kind}: {item.name}"
        + (f" -> {item.successor}" if item.successor else "")
        + f" (row {item.row}; {item.record})"
        for item in report.retired
    ] or ["(none)"]
    lines += ["", f"## Overrides that would stop rendering [{len(report.overrides)}]"]
    lines += [f"- {item.line()}" for item in report.overrides] or ["(none)"]
    lines += ["", f"## Setup questions with no tracked answer [{len(report.questions)}]"]
    lines += [f"- {item.line()}" for item in report.questions] or ["(none)"]
    lines += ["", f"## Migrations the target offers [{len(report.migrations)}]"]
    lines += [
        f"- {item.module}: {item.from_version} -> {item.to_version}: {item.title} ({item.record})"
        for item in report.migrations
    ] or ["(none)"]
    lines += ["", "## Notes"]
    lines += [f"- {note}" for note in report.notes] or ["(none)"]
    lines += [
        "",
        "apply:   refused until each question is answered and each override renders"
        if report.blocking
        else "apply:   nothing in this report stops it",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------- the apply (CAP-10, CAP-11, CAP-14, CAP-15)


@dataclass(frozen=True)
class ApplyStep:
    """One step the apply ran, in order; the first that is not ok is where it stopped."""

    name: str
    argv: tuple[str, ...]
    exit_code: int | None
    ok: bool
    detail: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "argv": list(self.argv)}


@dataclass(frozen=True)
class ApplyReport:
    """CAP-10 on v7: one apply's steps, where it stopped, and what it changed."""

    form: str
    target_ref: str | None
    branch: str
    snapshot_sha: str
    preflight: PreflightReport | None
    steps: tuple[ApplyStep, ...]
    stopped_at: str | None
    changed_paths: tuple[str, ...]
    zero_diff: bool
    custom_changes: tuple[str, ...]
    estate_scripts_changed: tuple[str, ...]
    skf_changed: tuple[str, ...]
    lock_findings: tuple[str, ...]
    skf_laid: tuple[str, ...]
    notes: tuple[str, ...] = ()

    @property
    def ok(self) -> bool:
        return (
            self.stopped_at is None
            and not self.zero_diff
            and not self.custom_changes
            and not self.estate_scripts_changed
            and not self.skf_changed
            and not self.lock_findings
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "form": self.form,
            "target_ref": self.target_ref,
            "branch": self.branch,
            "snapshot_sha": self.snapshot_sha,
            "preflight": self.preflight.to_dict() if self.preflight else None,
            "steps": [step.to_dict() for step in self.steps],
            "stopped_at": self.stopped_at,
            "changed_paths": list(self.changed_paths),
            "zero_diff": self.zero_diff,
            "trap_id": TRAP_SILENT_NOOP_APPLY if self.zero_diff else None,
            "custom_changes": list(self.custom_changes),
            "estate_scripts_changed": list(self.estate_scripts_changed),
            "skf_changed": list(self.skf_changed),
            "lock_findings": list(self.lock_findings),
            "skf_laid": list(self.skf_laid),
            "notes": list(self.notes),
            "ok": self.ok,
        }


def refuse_main(repo: Path) -> None:
    """Refuse an apply on ``main``: a move lands through a review branch, never on the trunk."""
    branch = _git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo, check=False).stdout.strip()
    if branch == "main":
        raise UpgradeError("refuse to apply on main: a BMAD move lands on a review branch through a pull request")


def _skills_env(repo: Path) -> dict[str, str]:
    """The caller's environment with the Skills CLI's telemetry off and the Guild environment's bin on PATH."""
    env = dict(os.environ)
    env["DO_NOT_TRACK"] = "1"
    env["DISABLE_TELEMETRY"] = "1"
    guild_bin = str(repo / _PIXI_LOCAL_RECIPES_BIN_RELATIVE_PATH)
    env["PATH"] = os.pathsep.join(part for part in (env.get("PATH", ""), guild_bin) if part)
    return env


def _estate_script_paths(repo: Path) -> list[str]:
    data = _read_toml_file(repo / _ESTATE_SCRIPTS_RELATIVE_PATH) or {}
    return [str(row["path"]) for row in data.get("script", []) or [] if isinstance(row, dict) and "path" in row]


def _read_bytes(path: Path) -> bytes | None:
    try:
        return path.read_bytes()
    except OSError:
        return None


def _toml_string(value: str) -> str:
    return json.dumps(value)


def write_module_set_row(
    repo: Path, name: str, *, ref: str | None = None, commit: str | None = None, skills: Sequence[str] | None = None
) -> bool:
    """Rewrite the ``ref``, ``commit`` or ``skills`` line of the row *name* in place; every other byte stays.

    Returns whether the file changed. Raises ``UpgradeError`` when the row or one of its lines is not found.
    """
    path = repo / _MODULE_SET_RELATIVE_PATH
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    starts = [index for index, line in enumerate(lines) if line.strip() == "[[source]]"]
    block: tuple[int, int] | None = None
    for position, start in enumerate(starts):
        end = starts[position + 1] if position + 1 < len(starts) else len(lines)
        for index in range(start + 1, end):
            if lines[index].strip().startswith("[") and not lines[index].strip().startswith("[[source]]"):
                end = index
                break
        if any(re.fullmatch(rf'name\s*=\s*"{re.escape(name)}"\s*', line.strip()) for line in lines[start:end]):
            block = (start, end)
            break
    if block is None:
        raise UpgradeError(f"{_MODULE_SET_RELATIVE_PATH.as_posix()} has no row named {name!r}")
    start, end = block
    out = list(lines)

    def replace_scalar(key: str, value: str) -> None:
        for index in range(start, end):
            if re.match(rf"\s*{key}\s*=", out[index]):
                out[index] = f"{key} = {_toml_string(value)}\n"
                return
        raise UpgradeError(f"the row {name!r} of {_MODULE_SET_RELATIVE_PATH.as_posix()} has no {key} line")

    if ref is not None:
        replace_scalar("ref", ref)
    if commit is not None:
        replace_scalar("commit", commit)
    if skills is not None:
        first = next((i for i in range(start, end) if re.match(r"\s*skills\s*=", out[i])), None)
        if first is None:
            raise UpgradeError(f"the row {name!r} of {_MODULE_SET_RELATIVE_PATH.as_posix()} has no skills line")
        last = first
        while "]" not in out[last] and last + 1 < end:
            last += 1
        quoted = [_toml_string(skill) for skill in skills]
        if last > first:
            text = "skills = [\n" + "".join(f"  {item},\n" for item in quoted) + "]\n"
        else:
            text = "skills = [" + ", ".join(quoted) + "]\n"
        out[first : last + 1] = [text]
    if out == lines:
        return False
    path.write_text("".join(out), encoding="utf-8")
    return True


def _custom_changes(
    before: Mapping[str, str], after: Mapping[str, str], renames: Mapping[str, str]
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    """``(changes that fail the apply, notes)``: an override setup moved for a skill the pre-flight named renamed,
    with its bytes kept, is the one change ``_bmad/custom/`` may take."""
    custom = _CUSTOM_RELATIVE_PATH.as_posix()
    moved: set[str] = set()
    notes: list[str] = []
    for old, new in renames.items():
        old_rel, new_rel = f"{custom}/{old}.toml", f"{custom}/{new}.toml"
        if (
            old_rel in before
            and old_rel not in after
            and new_rel not in before
            and after.get(new_rel) == before[old_rel]
        ):
            moved.update({old_rel, new_rel})
            notes.append(f"setup moved {old_rel} to {new_rel} for the renamed skill, bytes kept")
    _identical, differs, _reason = compare_custom_fingerprints(
        {k: v for k, v in before.items() if k not in moved}, {k: v for k, v in after.items() if k not in moved}
    )
    return differs, tuple(notes)


def _tree_changes(before: Mapping[str, str], after: Mapping[str, str]) -> tuple[str, ...]:
    return compare_custom_fingerprints(before, after)[1]


def default_skills_cli(repo: Path) -> Path:
    return repo / _SKILLS_CLI_RELATIVE_PATH


def apply_bmad_core_upgrade(
    *,
    repo: Path,
    form: str = "add",
    target_ref: str | None = None,
    sources: Sequence[str] | None = None,
    target_tree: Path | None = None,
    branch: str | None = None,
    skills_cli: Path | None = None,
    runner: ToolRunner | None = None,
) -> ApplyReport:
    """CAP-10 on v7, with CAP-11's gate: install at pinned refs on a review branch, set up, check, and hold the tree to
    the lock.

    Refuses, before any branch exists, a ref that is a branch name, a dirty tree, ``main``, a pre-flight that names a
    question with no tracked answer or an override that would stop rendering, a Skills CLI or node it cannot find, and,
    for the two forms that name agents (add and restore), a module set with no usable ``install_ids`` (STEWRD-REQ-81:
    the harness names are never passed in their place). The update form names no agent and reads no id. Then, on a
    new review branch:

    - ``add`` (``--target REF``): writes each moved row's ``ref`` and skill names into the module set, runs the Skills
      CLI's ``add <repo>/<path>#<ref> -s <skills> -a <install ids> -y`` per row and ``remove`` for each retired name the
      estate installs, takes away the folder, the harness links and the lock row the CLI leaves of such a name
      (STEWRD-CAP-209), and writes each row's ``commit`` from the lock;
    - ``restore``: the frozen form, ``install --frozen-lockfile -a <install ids>``;
    - ``update``: the update form, ``update -p -y``, which can move a skill to a ref no row names.

    Each form then runs the estate's setup step with the tracked answers and the override check (a halting render
    stops it), lays Skill Forge's folders from the conda package, stages the skill folders, the lock and the module
    set, and runs the lock check, which stops it on a finding.

    An apply whose installs change nothing is a refusal (``zero_diff``): what only the apply's own removal of a
    retired skill changed is no install's change. ``_bmad/custom/**`` may change only by a rename the pre-flight
    named; the scripts the estate's list names and ``_bmad/skf/**`` keep their bytes. The checkout stays on the
    review branch, uncommitted.
    """
    if form not in _APPLY_FORMS:
        raise UpgradeError(f"unknown apply form {form!r}; one of {', '.join(_APPLY_FORMS)}")
    if form == "add":
        ref: str | None = refuse_branch_ref(repo, target_ref)
    elif target_ref:
        raise UpgradeError(
            f"--target is the add form's; the {form} form installs what the lock and the module set name"
        )
    else:
        ref = None
    if form != "add":  # DW-steward-165-1-9: the flags that pick rows and a target are the add form's as well
        for flag, given in (("--source", sources), ("--target-tree", target_tree)):
            if given:
                raise UpgradeError(
                    f"{flag} is the add form's; the {form} form installs what the lock and the module set name"
                )
    assert_clean_tree(repo)
    refuse_main(repo)
    install_ids, rows = read_module_set(repo)
    if form != "update" and not install_ids:
        raise UpgradeError(
            f"{_MODULE_SET_RELATIVE_PATH.as_posix()} names no usable `install_ids` (a list of ids, none empty, "
            "none starting with a dash), the ids the Skills CLI is given: refuse to apply (the harness names are "
            "not passed in their place)"
        )
    cli = skills_cli or default_skills_cli(repo)
    env = _skills_env(repo)
    node = shutil.which("node", path=env["PATH"]) or "node"
    if runner is None:
        if not cli.is_file():
            raise UpgradeError(f"the Skills CLI {cli} is missing: install the locked bmad-method (pixi install)")
        if shutil.which("node", path=env["PATH"]) is None:
            raise UpgradeError("node is on neither PATH nor the Guild environment's bin: refuse to apply")
    run_tool: ToolRunner = runner or default_tool_runner

    preflight: PreflightReport | None = None
    moved: tuple[ModuleSetRow, ...] = ()
    if form == "add":
        moved = select_rows(rows, sources)
        preflight = build_preflight_report(
            repo=repo, target_ref=ref, sources=sources, target_tree=target_tree, runner=run_tool
        )
        if preflight.blocking:
            raise UpgradeError("refuse to apply before any review branch exists: " + "; ".join(preflight.blocking))

    custom_before = fingerprint_custom_tree(repo)
    skf_before = _fingerprint_tree(repo, repo / _SKF_RELATIVE_PATH)
    script_paths = _estate_script_paths(repo)
    scripts_before = {rel: _read_bytes(repo / rel) for rel in script_paths}
    review_branch = branch or default_apply_branch(ref or form)
    snapshot_sha = create_review_branch(repo, review_branch)

    steps: list[ApplyStep] = []
    notes: list[str] = []
    stopped: str | None = None
    own_removals: set[str] = set()  # what only the apply's own removal of a retired skill changed: no install

    def step(name: str, argv: Sequence[str], *, tool_env: Mapping[str, str] | None) -> bool:
        nonlocal stopped
        done = run_tool(argv, repo, tool_env)
        ok = done.returncode == 0
        steps.append(
            ApplyStep(
                name,
                tuple(str(part) for part in argv),
                done.returncode,
                ok,
                "" if ok else _last_line(done.stderr or done.stdout),
            )
        )
        if not ok:
            stopped = name
        return ok

    base = [node, str(cli)]
    if form == "add" and preflight is not None and ref is not None:
        for row in moved:
            write_module_set_row(repo, row.name, ref=ref, skills=preflight.skills_after(row))
        for row in moved:
            argv = [
                *base,
                "add",
                f"{row.repo}/{row.path}#{ref}",
                "-s",
                *preflight.skills_after(row),
                "-a",
                *install_ids,
                "-y",
            ]
            if not step(f"skills-cli add {row.name}", argv, tool_env=env):
                break
        retired = [item.name for item in preflight.retired if item.name in _lock_skills(repo)]
        if stopped is None and retired:
            step("skills-cli remove", [*base, "remove", *retired, "-a", *install_ids, "-y"], tool_env=env)
        if stopped is None:
            before_removal = set(list_changed_paths(repo))
            for name in retired:
                left = _remove_retired_skill(repo, name)
                notes.append(
                    f"retired skill {name} is removed"
                    + (f": the Skills CLI's remove left {', '.join(left)}, which the apply took away" if left else "")
                )
            own_removals = set(list_changed_paths(repo)) - before_removal
        if stopped is None:
            lock = _lock_skills(repo)
            for row in moved:
                commits = {str(lock[name].get("commit")) for name in preflight.skills_after(row) if name in lock}
                if len(commits) == 1:
                    write_module_set_row(repo, row.name, commit=commits.pop())
                else:
                    notes.append(
                        f"row {row.name}: the lock records {len(commits)} commits for its skills, so the module "
                        "set's commit is left as it was and the lock check judges it"
                    )
    elif form == "restore":
        step("skills-cli restore", [*base, "install", "--frozen-lockfile", "-a", *install_ids], tool_env=env)
    else:
        step("skills-cli update", [*base, "update", "-p", "-y"], tool_env=env)

    if stopped is None:
        step(
            "setup", [sys.executable, str(repo / _SETUP_STEP_RELATIVE_PATH), "--project-root", str(repo)], tool_env=None
        )
    if stopped is None:
        step(
            "override-check",
            [sys.executable, str(repo / _OVERRIDE_CHECK_RELATIVE_PATH), "--project-root", str(repo)],
            tool_env=None,
        )

    laid: tuple[str, ...] = ()
    lock_findings: tuple[str, ...] = ()
    if stopped is None:
        skill_forge = load_custom_modules({"custom_modules": [SKILL_FORGE_MODULE]})[0]
        laid, lay_notes = _lay_custom_module_skill_dirs(repo, skill_forge)
        verification, verify_notes = _verify_custom_module_skill_dirs(repo, skill_forge)
        notes.extend(lay_notes)
        notes.extend(verify_notes)
        detail = f"laid {', '.join(laid)}" if laid else "nothing to lay"
        if verification is None:
            detail += " (no packaged source in this checkout)"
        steps.append(ApplyStep("skill-forge", (), None, True, detail))
        staged = [p.as_posix() for p in (*_SKILL_ROOTS, _LOCK_RELATIVE_PATH, _MODULE_SET_RELATIVE_PATH)]
        _git("add", "-A", "--", *(p for p in staged if os.path.lexists(repo / p)), cwd=repo, check=False)
        try:
            lock_findings = tuple(finding.line() for finding in _layout_check(repo).check(repo))
        except Exception as exc:  # the check's CannotJudge, or a load failure: no verdict is a stop
            lock_findings = (f"skill-lock-check: cannot judge -- {exc}",)
        steps.append(
            ApplyStep(
                "lock-check",
                (),
                None,
                not lock_findings,
                "; ".join(lock_findings[:5]) or "the lock, the module set and the folders agree",
            )
        )
        if lock_findings:
            stopped = "lock-check"

    changed = tuple(path for path in list_changed_paths(repo) if path != _MODULE_SET_RELATIVE_PATH.as_posix())
    renames = preflight.renames() if preflight else {}
    custom_changes, custom_notes = _custom_changes(custom_before, fingerprint_custom_tree(repo), renames)
    notes.extend(custom_notes)
    scripts_changed = tuple(rel for rel in script_paths if _read_bytes(repo / rel) != scripts_before[rel])
    skf_changed = _tree_changes(skf_before, _fingerprint_tree(repo, repo / _SKF_RELATIVE_PATH))
    return ApplyReport(
        form=form,
        target_ref=ref,
        branch=review_branch,
        snapshot_sha=snapshot_sha,
        preflight=preflight,
        steps=tuple(steps),
        stopped_at=stopped,
        changed_paths=changed,
        zero_diff=not [path for path in changed if path not in own_removals],
        custom_changes=custom_changes,
        estate_scripts_changed=scripts_changed,
        skf_changed=skf_changed,
        lock_findings=lock_findings,
        skf_laid=laid,
        notes=tuple(notes),
    )


def format_apply(report: ApplyReport, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(report.to_dict(), indent=2, sort_keys=True)
    lines = [
        f"steward upgrade bmad-core — apply ({report.form} form)",
        f"target:   {report.target_ref or '(the lock and the module set as committed)'}",
        f"branch:   {report.branch} (from {report.snapshot_sha[:10]})",
        "steps:",
    ]
    for item in report.steps:
        exit_text = f" (exit {item.exit_code})" if item.exit_code is not None else ""
        shown = " ".join(item.argv)
        lines.append(f"  {'ok ' if item.ok else 'NOT'} {item.name}{exit_text}" + (f": {shown}" if shown else ""))
        if item.detail:
            lines.append(f"      {item.detail}")
    if report.stopped_at:
        lines.append(f"stopped:  at {report.stopped_at}")
    lines.extend(f"  {finding}" for finding in report.lock_findings)
    lines.append(
        f"changed:  {len(report.changed_paths)} path(s) beside the module set"
        + (
            f" — zero diff: the installs changed nothing (trap {TRAP_SILENT_NOOP_APPLY}), a refusal"
            if report.zero_diff
            else ""
        )
    )
    lines.append("_bmad/custom: " + ("; ".join(report.custom_changes) if report.custom_changes else "unchanged"))
    lines.append(
        "estate scripts: "
        + (", ".join(report.estate_scripts_changed) if report.estate_scripts_changed else "unchanged")
    )
    lines.append("_bmad/skf: " + ("; ".join(report.skf_changed) if report.skf_changed else "unchanged"))
    if report.notes:
        lines.append("notes:")
        lines.extend(f"  - {note}" for note in report.notes)
    ok_text = "ok — review the diff on the branch, commit it and land it through a pull request"
    not_ok_text = "NOT ok — the checkout is on the review branch with what the apply wrote; read the steps above"
    return "\n".join([*lines, f"verdict:  {ok_text if report.ok else not_ok_text}"])


# ---------------------------------------------------------------------------
# CAP-12 — pin fan-out report (report-only; foreign sites never edited)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PinSiteDef:
    """One enumerated pin site from the 2026-08-21 trap-5 inventory."""

    site_id: str
    package: str  # bmad-loop | bmad-method
    path: str
    kind: str
    foreign: bool


# Exact trap-5 site list the report must name (fixtures assert this set).
# Loop-home relays are dynamic (one row per home) under site_id prefix
# ``loop-home-relay:``.
KNOWN_PIN_SITES: tuple[PinSiteDef, ...] = (
    PinSiteDef(
        site_id="root-pixi-floor:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_ROOT_PIXI),
        kind="pixi_floor",
        foreign=False,
    ),
    PinSiteDef(
        site_id="root-pixi-floor:bmad-method",
        package="bmad-method",
        path=str(_PIN_ROOT_PIXI),
        kind="pixi_floor",
        foreign=False,
    ),
    PinSiteDef(
        site_id="marshal-pyproject:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_MARSHAL_PYPROJECT),
        kind="pyproject_dep",
        foreign=True,
    ),
    PinSiteDef(
        site_id="marshal-pixi:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_MARSHAL_PIXI),
        kind="pixi_run_dep",
        foreign=True,
    ),
    PinSiteDef(
        site_id="harness-version-range:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_HARNESS),
        kind="harness_constant",
        foreign=True,
    ),
    PinSiteDef(
        site_id="seed-manifest:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_SEED_MANIFEST),
        kind="seed_manifest",
        foreign=True,
    ),
    PinSiteDef(
        site_id="seed-manifest:bmad-method",
        package="bmad-method",
        path=str(_PIN_SEED_MANIFEST),
        kind="seed_manifest",
        foreign=True,
    ),
    PinSiteDef(
        site_id="drift-test-map:bmad-loop",
        package="bmad-loop",
        path=str(_PIN_DRIFT_TEST),
        kind="drift_test_map",
        foreign=True,
    ),
    PinSiteDef(
        site_id="drift-test-map:bmad-method",
        package="bmad-method",
        path=str(_PIN_DRIFT_TEST),
        kind="drift_test_map",
        foreign=True,
    ),
    # Story 165.1: on v7 the BMAD-METHOD rows' ref in the module set is what moves the skills; the apply writes it.
    PinSiteDef(
        site_id="module-set-ref:bmad-method",
        package="bmad-method",
        path=str(_MODULE_SET_RELATIVE_PATH),
        kind="module_set_ref",
        foreign=False,
    ),
)


@dataclass(frozen=True)
class PinSiteStatus:
    """Moved / not-moved status for one known pin site."""

    site_id: str
    path: str
    kind: str
    package: str
    foreign: bool
    current_value: str | None
    status: str  # moved | not_moved | missing | unknown | stale | current
    detail: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PinFanOutReport:
    """Report-only enumeration of pin sites for a version change."""

    package: str
    from_version: str
    to_version: str
    sites: tuple[PinSiteStatus, ...]
    trap_id: int = TRAP_PIN_FANOUT
    notes: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        return {
            "package": self.package,
            "from_version": self.from_version,
            "to_version": self.to_version,
            "trap_id": self.trap_id,
            "sites": [s.to_dict() for s in self.sites],
            "notes": list(self.notes),
        }


def _parse_version_tuple(version: str) -> tuple[int, int, int] | None:
    match = _VERSION_CORE_RE.search(version.strip())
    if not match:
        return None
    parts = match.group(1).split(".")
    try:
        return int(parts[0]), int(parts[1]), int(parts[2])
    except ValueError, IndexError:
        return None


def _pin_lower_bound(pin: str) -> str | None:
    match = _PIN_LOWER_RE.search(pin)
    return match.group(1) if match else None


def _classify_pin_value(current: str | None, *, from_version: str, to_version: str) -> tuple[str, str]:
    """Return ``(status, detail)`` for a version-floor pin string."""
    if current is None:
        return "missing", "pin site not found or unreadable"
    lower = _pin_lower_bound(current)
    if lower is None:
        return "unknown", f"could not parse lower bound from {current!r}"
    to_t = _parse_version_tuple(to_version)
    from_t = _parse_version_tuple(from_version)
    lower_t = _parse_version_tuple(lower)
    if to_t is None or lower_t is None:
        return "unknown", f"unparseable versions lower={lower!r} to={to_version!r}"
    if lower_t >= to_t:
        return "moved", f"lower bound {lower} reflects target {to_version}"
    if from_t is not None and lower_t == from_t:
        return "not_moved", f"still at from-version floor {lower}"
    return "not_moved", f"lower bound {lower} is behind target {to_version}"


def _read_pixi_dep(path: Path, package: str) -> str | None:
    if not path.is_file():
        return None
    try:
        import tomllib
    except ModuleNotFoundError:  # pragma: no cover
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, tomllib.TOMLDecodeError:
        return None

    # Root pixi: feature/dependency tables; package pixi: package.run-dependencies.
    candidates: list[Any] = []
    deps = data.get("dependencies")
    if isinstance(deps, dict) and package in deps:
        candidates.append(deps[package])
    pkg = data.get("package")
    if isinstance(pkg, dict):
        run_deps = pkg.get("run-dependencies")
        if isinstance(run_deps, dict) and package in run_deps:
            candidates.append(run_deps[package])
    for feature in (data.get("feature") or {}).values():
        if not isinstance(feature, dict):
            continue
        fdeps = feature.get("dependencies")
        if isinstance(fdeps, dict) and package in fdeps:
            candidates.append(fdeps[package])

    for raw in candidates:
        if isinstance(raw, str):
            return raw
        if isinstance(raw, dict) and "version" in raw:
            return str(raw["version"])
    return None


def _read_pyproject_dep(path: Path, package: str) -> str | None:
    if not path.is_file():
        return None
    try:
        import tomllib
    except ModuleNotFoundError:  # pragma: no cover
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, tomllib.TOMLDecodeError:
        return None
    reqs = (data.get("project") or {}).get("dependencies") or []
    if not isinstance(reqs, list):
        return None
    needle = package.lower()
    for req in reqs:
        if not isinstance(req, str):
            continue
        name, _, rest = req.partition(">")
        # Also split on ==, <, etc. when no >
        if name.lower().strip() == needle or req.lower().startswith(needle):
            # Return the specifier tail if present, else whole string.
            match = re.match(rf"^{re.escape(package)}\s*(.*)$", req, re.IGNORECASE)
            if match:
                spec = match.group(1).strip()
                return spec or req
            return req
    return None


def _read_harness_range(path: Path) -> str | None:
    if not path.is_file():
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    match = _HARNESS_RANGE_RE.search(text)
    return match.group(1) if match else None


def _read_seed_manifest_pin(path: Path, entry_id: str) -> str | None:
    if not path.is_file():
        return None
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except OSError, yaml.YAMLError:
        return None
    entries = data.get("entries") or data.get("artifacts") or []
    if not isinstance(entries, list):
        # Some manifests nest under a top-level key; fall back to scanning.
        for value in data.values() if isinstance(data, dict) else ():
            if isinstance(value, list):
                entries = value
                break
    for entry in entries if isinstance(entries, list) else ():
        if not isinstance(entry, dict):
            continue
        if str(entry.get("id", "")) == entry_id:
            pin = entry.get("pin")
            return str(pin) if pin is not None else None
    return None


def _read_drift_test_map_pin(path: Path, entry_id: str) -> str | None:
    if not path.is_file():
        return None
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return None
    for match in _DRIFT_MAP_ENTRY_RE.finditer(text):
        if match.group("id") == entry_id:
            return match.group("pin")
    return None


def _read_module_set_ref(path: Path) -> str | None:
    """The BMAD-METHOD rows' one ref, or every ref they name joined by ``, `` when they disagree."""
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, tomllib.TOMLDecodeError:
        return None
    refs = [
        str(row.get("ref"))
        for row in data.get("source", []) or []
        if isinstance(row, dict) and row.get("repo") == _BMAD_METHOD_REPO
    ]
    return ", ".join(dict.fromkeys(refs)) or None


def _classify_exact_ref(current: str | None, *, from_version: str, to_version: str) -> tuple[str, str]:
    """``(status, detail)`` for a ref pinned exactly (``v7.2.1``), not a floor."""
    if current is None:
        return "missing", "no BMAD-METHOD row, or the module set is unreadable"
    if "," in current:
        return "unknown", f"the BMAD-METHOD rows name more than one ref: {current}"
    found = _parse_version_tuple(current)
    to_t = _parse_version_tuple(to_version)
    if found is None or to_t is None:
        return "unknown", f"unparseable ref {current!r} or target {to_version!r}"
    if found == to_t:
        return "moved", f"ref {current} is the target {to_version}"
    if found == _parse_version_tuple(from_version):
        return "not_moved", f"still at the from-version ref {current}"
    return "not_moved", f"ref {current} is not the target {to_version}"


def _read_site_value(repo: Path, site: PinSiteDef) -> str | None:
    path = repo / site.path
    if site.kind == "module_set_ref":
        return _read_module_set_ref(path)
    if site.kind == "pixi_floor":
        return _read_pixi_dep(path, site.package)
    if site.kind == "pixi_run_dep":
        return _read_pixi_dep(path, site.package)
    if site.kind == "pyproject_dep":
        return _read_pyproject_dep(path, site.package)
    if site.kind == "harness_constant":
        return _read_harness_range(path)
    if site.kind == "seed_manifest":
        return _read_seed_manifest_pin(path, site.package)
    if site.kind == "drift_test_map":
        return _read_drift_test_map_pin(path, site.package)
    return None


def _packaged_hook_text(*, repo: Path | None = None) -> str | None:
    """Return the wheel's canonical hook relay text, if discoverable.

    Steward's own pixi env does not always install ``bmad-loop``; fall back to
    any ``bmad_loop.data`` copy under the repo's ``.pixi/envs/*/`` trees so
    loop-home rows can still classify as moved/not_moved.
    """
    try:
        return resources.files("bmad_loop.data").joinpath("bmad_loop_hook.py").read_text(encoding="utf-8")
    except OSError, ModuleNotFoundError, AttributeError, TypeError, ValueError:
        pass
    try:
        import bmad_loop

        data = Path(bmad_loop.__file__).resolve().parent / "data" / "bmad_loop_hook.py"
        if data.is_file():
            return data.read_text(encoding="utf-8")
    except ImportError, OSError, TypeError:
        pass
    if repo is not None:
        search_roots = [repo, *repo.resolve().parents]
        seen: set[Path] = set()
        for root in search_roots:
            if root in seen:
                continue
            seen.add(root)
            pattern = ".pixi/envs/*/lib/python*/site-packages/bmad_loop/data/bmad_loop_hook.py"
            matches = sorted(root.glob(pattern))
            for candidate in matches:
                try:
                    return candidate.read_text(encoding="utf-8")
                except OSError:
                    continue
            # Stop once we have walked past a checkout that already has pixi envs
            # but none contain bmad_loop — avoid scanning the entire filesystem.
            if (root / ".pixi" / "envs").is_dir() and root != repo:
                break
    return None


def _enumerate_loop_home_relays(
    *,
    package: str,
    loops_home: Path | None,
    from_version: str,
    to_version: str,
    repo: Path | None = None,
) -> list[PinSiteStatus]:
    """Report each loop-home hook relay (bmad-loop upgrades only)."""
    if package != "bmad-loop":
        return []
    home = loops_home if loops_home is not None else loop_home_root()
    if not home.is_dir():
        return [
            PinSiteStatus(
                site_id="loop-home-relay:(none)",
                path=str(home),
                kind="loop_home_relay",
                package=package,
                foreign=True,
                current_value=None,
                status="missing",
                detail=f"loops home not found: {home}",
            )
        ]
    packaged = _packaged_hook_text(repo=repo)
    rows: list[PinSiteStatus] = []
    for child in sorted(p for p in home.iterdir() if p.is_dir()):
        relay = child / _HOOK_SCRIPT_REL
        site_id = f"loop-home-relay:{child.name}"
        if not relay.is_file():
            rows.append(
                PinSiteStatus(
                    site_id=site_id,
                    path=str(relay),
                    kind="loop_home_relay",
                    package=package,
                    foreign=True,
                    current_value=None,
                    status="missing",
                    detail="hook relay missing — run bmad-loop init",
                )
            )
            continue
        try:
            installed = relay.read_text(encoding="utf-8")
        except OSError as exc:
            rows.append(
                PinSiteStatus(
                    site_id=site_id,
                    path=str(relay),
                    kind="loop_home_relay",
                    package=package,
                    foreign=True,
                    current_value=None,
                    status="unknown",
                    detail=f"unreadable: {exc}",
                )
            )
            continue
        if packaged is None:
            rows.append(
                PinSiteStatus(
                    site_id=site_id,
                    path=str(relay),
                    kind="loop_home_relay",
                    package=package,
                    foreign=True,
                    current_value="(present)",
                    status="unknown",
                    detail=(
                        f"relay present; packaged bmad_loop.data source "
                        f"unavailable to compare (from={from_version} to={to_version})"
                    ),
                )
            )
            continue
        if installed == packaged:
            rows.append(
                PinSiteStatus(
                    site_id=site_id,
                    path=str(relay),
                    kind="loop_home_relay",
                    package=package,
                    foreign=True,
                    current_value="(matches packaged wheel)",
                    status="moved",
                    detail="relay matches installed bmad-loop wheel (refreshed)",
                )
            )
        else:
            rows.append(
                PinSiteStatus(
                    site_id=site_id,
                    path=str(relay),
                    kind="loop_home_relay",
                    package=package,
                    foreign=True,
                    current_value="(diverges from packaged wheel)",
                    status="not_moved",
                    detail=("relay stale vs installed bmad-loop — run bmad-loop init (foreign; steward never edits)"),
                )
            )
    if not rows:
        rows.append(
            PinSiteStatus(
                site_id="loop-home-relay:(empty)",
                path=str(home),
                kind="loop_home_relay",
                package=package,
                foreign=True,
                current_value=None,
                status="missing",
                detail=f"no loop homes under {home}",
            )
        )
    return rows


def catalog_site_ids_for(package: str) -> tuple[str, ...]:
    """Static catalog ids for *package* (excludes dynamic loop-home rows)."""
    return tuple(s.site_id for s in KNOWN_PIN_SITES if s.package == package)


def build_pin_fan_out_report(
    *,
    repo: Path,
    package: str,
    from_version: str,
    to_version: str,
    loops_home: Path | None = None,
) -> PinFanOutReport:
    """Enumerate known pin sites with moved/not-moved — never edits anything."""
    if package not in {"bmad-loop", "bmad-method"}:
        raise UpgradeError(f"pin-fan-out package must be bmad-loop or bmad-method, got {package!r}")
    if not _VERSION_RE.match(from_version) or not _VERSION_RE.match(to_version):
        raise UpgradeError(f"pin-fan-out versions must be X.Y.Z (from={from_version!r} to={to_version!r})")

    notes: list[str] = [
        "CAP-12 report-only: foreign-station sites are never edited by steward",
        f"trap {TRAP_PIN_FANOUT}: pin fan-out (2026-08-21 failure-modes)",
    ]
    sites: list[PinSiteStatus] = []
    for site in KNOWN_PIN_SITES:
        if site.package != package:
            continue
        current = _read_site_value(repo, site)
        classify = _classify_exact_ref if site.kind == "module_set_ref" else _classify_pin_value
        status, detail = classify(current, from_version=from_version, to_version=to_version)
        if site.foreign and status == "not_moved":
            detail = f"{detail} (foreign; steward never edits)"
        sites.append(
            PinSiteStatus(
                site_id=site.site_id,
                path=site.path,
                kind=site.kind,
                package=site.package,
                foreign=site.foreign,
                current_value=current,
                status=status,
                detail=detail,
            )
        )

    sites.extend(
        _enumerate_loop_home_relays(
            package=package,
            loops_home=loops_home,
            from_version=from_version,
            to_version=to_version,
            repo=repo,
        )
    )

    return PinFanOutReport(
        package=package,
        from_version=from_version,
        to_version=to_version,
        sites=tuple(sites),
        notes=tuple(notes),
    )


def format_pin_fan_out(report: PinFanOutReport, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(report.to_dict(), indent=2, sort_keys=True)

    lines: list[str] = [
        "steward upgrade pin-fan-out — CAP-12 report-only",
        f"package: {report.package}",
        f"from:    {report.from_version}",
        f"to:      {report.to_version}",
        f"trap:    {report.trap_id}",
        "",
        "## Pin sites",
    ]
    if not report.sites:
        lines.append("(none)")
    for site in report.sites:
        foreign = " foreign" if site.foreign else ""
        value = site.current_value if site.current_value is not None else "(missing)"
        lines.append(f"- [{site.status}]{foreign} {site.site_id}: {value} — {site.detail}")
    if report.notes:
        lines.extend(["", "## Notes"])
        for note in report.notes:
            lines.append(f"- {note}")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# CAP-13 — post-apply prove-landed (single verdict)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class GateResult:
    """One gate in the CAP-13 prove-landed run.

    A loop home marshal reports parked is ``parked`` and not ``ok``: neither passed nor failed (Story 165.2).
    """

    name: str
    ok: bool
    detail: str
    exit_code: int | None = None
    warnings: int = 0
    mutated: bool = False  # True only for documented bmad-loop init relay refresh
    parked: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


# ---------------------------------------------------------------------------
# Story 15.4 — CAP-24 dual-path native-class advisory spot-checks (orbit CAP-13)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class NativePathClassDef:
    """One install-matrix class and its cited gate spot-check candidate."""

    class_id: str
    mode: str  # executable | check-by-doc
    argv: tuple[str, ...] | None
    citation: str


# Cited only from install-matrix.md Class → gate spot-check candidates.
NATIVE_PATH_SPOT_CHECK_CATALOG: tuple[NativePathClassDef, ...] = (
    NativePathClassDef(
        class_id="npm-cli",
        mode="executable",
        argv=("npx", "bmad-method", "--version"),
        citation="install-matrix.md Class → gate: npm CLI → npx bmad-method --version",
    ),
    NativePathClassDef(
        class_id="own-npx",
        mode="executable",
        argv=("npx", "bmad-module-skill-forge", "--help"),
        citation=("install-matrix.md Class → gate: own-npx → npx bmad-module-skill-forge --help"),
    ),
    NativePathClassDef(
        class_id="installer-selection",
        mode="executable",
        argv=("bmad-tea-install", "--help"),
        citation=("install-matrix.md Class → gate: installer-selection → TEA via bmad-tea-install (conda parity)"),
    ),
    NativePathClassDef(
        class_id="custom-source",
        mode="executable",
        # Matrix table: npx bmad-method install --custom-source <manticore URL>.
        # --help keeps the citation intact without mutating (dry-run surrogate).
        argv=(
            "npx",
            "bmad-method",
            "install",
            "--custom-source",
            _MANTICORE_CUSTOM_SOURCE_URL,
            "--help",
        ),
        citation=(
            "install-matrix.md Class → gate: custom-source → manticore dry-run "
            f"(--custom-source {_MANTICORE_CUSTOM_SOURCE_URL})"
        ),
    ),
    NativePathClassDef(
        class_id="plugin-marketplace",
        mode="executable",
        argv=("npx", "skills", "add", "--help"),
        citation=("install-matrix.md Class → gate: plugin-marketplace → labs npx skills add --help"),
    ),
    NativePathClassDef(
        class_id="uv-from-git",
        mode="executable",
        # `uv tool install` has no --dry-run (uv 0.12.10: "unexpected argument"),
        # and the real install resolves a git URL over the network — so the
        # executable probe is the command family itself; the native spec is
        # carried in the citation (and asserted against the matrix by tests).
        argv=("uv", "tool", "install", "--help"),
        citation=(
            "install-matrix.md Class → gate: uv-from-git → "
            "uv tool install --help (native: uv tool install "
            f'"{_BMAD_LOOP_UV_GIT_SPEC}" — network; not spot-checked)'
        ),
    ),
    NativePathClassDef(
        class_id="build-from-source",
        mode="check-by-doc",
        argv=None,
        citation=("install-matrix.md Class → gate: build-from-source → dashboards excluded (check-by-doc)"),
    ),
)


@dataclass(frozen=True)
class NativePathSpotCheck:
    """Advisory result for one native-method class spot-check."""

    class_id: str
    mode: str  # executable | check-by-doc | advisory
    ok: bool
    status: str  # ok | fail | warn | check-by-doc | missing-matrix
    detail: str
    argv: tuple[str, ...] | None = None
    exit_code: int | None = None
    advisory: bool = True  # spot-checks never hard-gate CAP-13

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        if self.argv is not None:
            payload["argv"] = list(self.argv)
        return payload


CommandRunner = Callable[[Sequence[str], Path], subprocess.CompletedProcess[str]]


_NATIVE_SPOT_CHECK_TIMEOUT_SEC = 60


def _default_command_runner(argv: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            list(argv),
            cwd=cwd,
            check=False,
            capture_output=True,
            text=True,
            timeout=_NATIVE_SPOT_CHECK_TIMEOUT_SEC,
        )
    except subprocess.TimeoutExpired as exc:
        return subprocess.CompletedProcess(
            list(argv),
            124,
            stdout=exc.stdout if isinstance(exc.stdout, str) else "",
            stderr=(
                (exc.stderr if isinstance(exc.stderr, str) else "")
                or f"timeout after {_NATIVE_SPOT_CHECK_TIMEOUT_SEC}s"
            ),
        )


def run_native_path_spot_checks(
    repo: Path,
    *,
    command_runner: CommandRunner | None = None,
    catalog: Sequence[NativePathClassDef] | None = None,
) -> tuple[NativePathSpotCheck, ...]:
    """Run ≥1 cited native command (or doc-check) per install-matrix class.

    Failures are advisory only — callers must not fold them into CAP-13
    ``verdict``. Commands are taken solely from
    ``NATIVE_PATH_SPOT_CHECK_CATALOG`` (install-matrix citations).
    """
    entries = tuple(catalog) if catalog is not None else NATIVE_PATH_SPOT_CHECK_CATALOG
    matrix_path = repo / _INSTALL_MATRIX_REL
    if not matrix_path.is_file():
        return (
            NativePathSpotCheck(
                class_id="(matrix)",
                mode="advisory",
                ok=False,
                status="missing-matrix",
                detail=f"missing citation source: {_INSTALL_MATRIX_REL}",
                argv=None,
                advisory=True,
            ),
        )

    try:
        matrix_text = matrix_path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return (
            NativePathSpotCheck(
                class_id="(matrix)",
                mode="advisory",
                ok=False,
                status="missing-matrix",
                detail=f"unreadable citation source {_INSTALL_MATRIX_REL}: {exc}",
                argv=None,
                advisory=True,
            ),
        )

    runner = command_runner or _default_command_runner
    results: list[NativePathSpotCheck] = []
    for entry in entries:
        if entry.mode == "check-by-doc":
            # Dashboards: no build subprocess; require matrix still documents
            # the check-by-doc / dashboards exclusion so doc-only is not a noop.
            cited = "check-by-doc" in matrix_text.lower() and "dashboard" in matrix_text.lower()
            results.append(
                NativePathSpotCheck(
                    class_id=entry.class_id,
                    mode="check-by-doc",
                    ok=cited,
                    status="check-by-doc" if cited else "warn",
                    detail=(
                        f"dashboards: check-by-doc only (no build subprocess); cited: {entry.citation}"
                        if cited
                        else (f"advisory warn: matrix lacks dashboards/check-by-doc citation — {entry.citation}")
                    ),
                    argv=None,
                    advisory=True,
                )
            )
            continue
        if entry.mode != "executable":
            results.append(
                NativePathSpotCheck(
                    class_id=entry.class_id,
                    mode=entry.mode,
                    ok=False,
                    status="warn",
                    detail=f"unknown mode {entry.mode!r} — not executed",
                    argv=entry.argv,
                    advisory=True,
                )
            )
            continue
        if not entry.argv:
            results.append(
                NativePathSpotCheck(
                    class_id=entry.class_id,
                    mode=entry.mode,
                    ok=False,
                    status="warn",
                    detail=(
                        f"class {entry.class_id!r} has no cited argv — "
                        "halt rather than invent (matrix citation required)"
                    ),
                    argv=None,
                    advisory=True,
                )
            )
            continue
        try:
            proc = runner(entry.argv, repo)
        except (OSError, UnicodeDecodeError, ValueError, TypeError) as exc:
            results.append(
                NativePathSpotCheck(
                    class_id=entry.class_id,
                    mode="executable",
                    ok=False,
                    status="fail",
                    detail=f"advisory: failed to launch {entry.argv[0]!r}: {exc}",
                    argv=entry.argv,
                    exit_code=None,
                    advisory=True,
                )
            )
            continue
        code = proc.returncode if proc.returncode is not None else -1
        ok = code == 0
        # On failure prefer stderr so real errors are not hidden by empty stdout.
        raw = (proc.stderr or proc.stdout or "") if not ok else (proc.stdout or proc.stderr or "")
        preview = raw.strip().splitlines()
        tail = " | ".join(preview[-2:])[:300] if preview else ""
        if ok:
            detail = f"advisory ok: {' '.join(entry.argv)}"
            if tail:
                detail += f" — {tail}"
            status = "ok"
        else:
            detail = f"advisory fail (exit {code}): {' '.join(entry.argv)}"
            if tail:
                detail += f" — {tail}"
            status = "fail"
        results.append(
            NativePathSpotCheck(
                class_id=entry.class_id,
                mode="executable",
                ok=ok,
                status=status,
                detail=detail,
                argv=entry.argv,
                exit_code=int(code),
                advisory=True,
            )
        )
    return tuple(results)


@dataclass(frozen=True)
class ProveLandedReport:
    """Single-verdict outcome of the post-apply verification gate."""

    verdict: str  # pass | fail
    gates: tuple[GateResult, ...]
    homes_ok: int
    homes_total: int
    trap_id: int = TRAP_LOOP_RELAY
    notes: tuple[str, ...] = ()
    # Story 15.4: advisory only — never drives verdict / DutyResult.ok.
    native_spot_checks: tuple[NativePathSpotCheck, ...] = ()
    # Story 165.2: the homes marshal reports parked, counted in homes_total and never in homes_ok.
    homes_parked: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "verdict": self.verdict,
            "gates": [g.to_dict() for g in self.gates],
            "homes_ok": self.homes_ok,
            "homes_parked": self.homes_parked,
            "homes_total": self.homes_total,
            "trap_id": self.trap_id,
            "notes": list(self.notes),
            "native_spot_checks": [s.to_dict() for s in self.native_spot_checks],
        }


GateRunner = Callable[[], GateResult]
LoopHomeRunner = Callable[[Path, bool], GateResult]


@dataclass(frozen=True)
class MarshalLoopHome:
    """One loop home as ``marshal homes`` lists it (Story 100.14), with the state marshal gives it (Story 165.2).

    ``home_state`` is the row's ``home_state`` (``"parked"`` while the loop homes are parked), ``None`` when the row
    carries none; ``home_state_reason`` is marshal's reason for it.
    """

    slug: str
    path: Path
    desynced: bool
    home_state: str | None = None
    home_state_reason: str = ""


LoopHomeLister = Callable[[], tuple[tuple[MarshalLoopHome, ...], str | None]]
MarshalCommandRunner = Callable[[Sequence[str], Path], subprocess.CompletedProcess[str]]


# The repo task that IS the drift verdict, which the session check reads (``session.py``, finding 2). Doctor owns it,
# so steward reads it from doctor's command by exit code -- the task runs ``python -m pyforge.doctor.sources
# bmad-drift``, whose exit is ``exit_code_for(factory.gather(...))`` -- and never imports ``pyforge.doctor`` (Story
# 123.2, STEWRD-CAP-182). The steward env does not ship doctor either: the 2026-09-06 prove-landed FAILed
# on that import alone (failure-modes trap 15). Since Story 165.2 the prove-landed gate no longer runs it: it judges
# the 6.x factory documents, and the v7 gate's rows are the lock, the overrides and the store.
_BMAD_DRIFT_TASK_ARGV: tuple[str, ...] = (
    "pixi",
    "run",
    "-e",
    "pyforge-guild",
    "bmad-drift-check",
)


def _run_bmad_drift_task(
    repo: Path,
    runner: CommandRunner | None = None,
) -> GateResult:
    """``bmad-drift-check``'s verdict: exit 0 pass, 1 findings, anything else could-not-run."""
    run = runner or _default_command_runner
    try:
        proc = run(_BMAD_DRIFT_TASK_ARGV, repo)
    except (OSError, subprocess.SubprocessError) as exc:
        return GateResult(
            name="bmad-drift-integrity",
            ok=False,
            detail=f"bmad-drift-check could-not-run: the pixi task failed to launch: {exc}",
        )
    tail = ((proc.stdout or "") + (proc.stderr or "")).strip().splitlines()
    preview = "; ".join(line.strip() for line in tail[-3:]) if tail else "(no output)"
    if proc.returncode == 0:
        return GateResult(
            name="bmad-drift-integrity",
            ok=True,
            detail="no HARD/FAIL integrity findings (via `pixi run -e pyforge-guild bmad-drift-check`)",
        )
    kind = "findings" if proc.returncode == 1 else "could-not-run"
    return GateResult(
        name="bmad-drift-integrity",
        ok=False,
        detail=f"bmad-drift-check {kind} (exit {proc.returncode}) via pixi task: {preview[:300]}",
    )


# Story 165.2 (STEWRD-CAP-196): the three rows the gate judges a v7 tree by, before its loop homes. Each
# is a check of this repository, called and never copied, so the gate and the check cannot disagree; a check that
# cannot judge fails its row, since no verdict is never a pass.
LOCK_ROW = "skill-lock-check"
OVERRIDE_ROW = "bmad-override-check"
STORE_ROW = "ticket-store"
_ROW_DETAIL_LIMIT = 400


def _row_lines(lines: Sequence[str]) -> str:
    """``line; line; …`` for a row's detail, at most five lines, cut to the row's limit."""
    text = "; ".join(lines[:5]) + (f"; and {len(lines) - 5} more" if len(lines) > 5 else "")
    return text if len(text) <= _ROW_DETAIL_LIMIT else text[: _ROW_DETAIL_LIMIT - 1].rstrip() + "…"


def run_skill_lock_check(repo: Path) -> GateResult:
    """CAP-191's row: the lock, the module set and the skill folders agree (``scripts/skill_lock_check.py``).

    The check is loaded from *repo* as the apply loads it, so its rules are the move's own.
    """
    try:
        findings = [finding.line() for finding in _layout_check(repo).check(repo)]
    except Exception as exc:  # the check's CannotJudge, or a load failure
        return GateResult(name=LOCK_ROW, ok=False, detail=f"could not judge: {exc}")
    if findings:
        return GateResult(name=LOCK_ROW, ok=False, detail=f"{len(findings)} finding(s): {_row_lines(findings)}")
    return GateResult(name=LOCK_ROW, ok=True, detail="the lock, the module set and the skill folders agree")


# The override check validates and renders each override, one child of its own apiece, so it is given what steward's own
# repository-script runs are (``preflight_ci._SCRIPT_TIMEOUT_S``): a hung check fails its row, and never the gate's wait.
_OVERRIDE_CHECK_TIMEOUT_S = 300.0


def run_override_check(repo: Path, *, process: ProcessPort | None = None) -> GateResult:
    """STEWRD-CAP-192's row: every override renders (``scripts/bmad_override_check.py``; exit 0 clean, 1 findings, 2
    could not run), run with this interpreter as the apply runs it, through ``pyforge.core.process`` with a timeout (a
    child that cannot be launched, or that does not end, is ``could not run`` naming why)."""
    argv = [sys.executable, str(repo / _OVERRIDE_CHECK_RELATIVE_PATH), "--project-root", str(repo)]
    try:
        done = (process or PosixProcess()).run(argv, cwd=repo, timeout_s=_OVERRIDE_CHECK_TIMEOUT_S)
    except ProcessError as exc:
        return GateResult(name=OVERRIDE_ROW, ok=False, detail=f"could not run: {exc}")
    lines = [line.strip() for line in (done.stdout or "").splitlines() if line.strip()]
    if done.returncode == 0:
        return GateResult(name=OVERRIDE_ROW, ok=True, detail=_last_line(done.stdout), exit_code=0)
    if done.returncode == 1:
        found = [line.removeprefix("FINDING ") for line in lines if line.startswith("FINDING ")]
        return GateResult(
            name=OVERRIDE_ROW,
            ok=False,
            detail=f"{len(found)} finding(s): {_row_lines(found)}" if found else _last_line(done.stdout),
            exit_code=1,
        )
    return GateResult(
        name=OVERRIDE_ROW,
        ok=False,
        detail=f"could not run (exit {done.returncode}): {_last_line(done.stdout or done.stderr)}",
        exit_code=int(done.returncode),
    )


def run_ticket_store_check(repo: Path, *, runner: ProcessPort | None = None) -> GateResult:
    """STEWRD-CAP-194's row: ``tickets.py status`` answers, with no problem, for the program and for each initiative.

    The program's status counts each initiative but does not carry an initiative's problems (a plan for no ticket, a
    status no ticket takes), so each initiative is asked too. A status that exits non-zero, a refusal of the store's
    layout and a listed problem each fail the row, naming the folder.
    """
    asked: list[tuple[str, Callable[[], dict[str, Any]]]] = [
        ("the program", functools.partial(ticket_tree.program_status, repo, runner=runner))
    ]
    asked += [
        (
            planning_store.initiative_dir(repo, name).name,
            functools.partial(ticket_tree.status, repo, name, runner=runner),
        )
        for name in planning_store.initiatives()
    ]
    problems: list[str] = []
    for where, ask in asked:
        try:
            payload = ask()
        except (ticket_tree.TicketTreeError, ticket_tree.TicketStoreRefused) as exc:
            problems.append(f"{where}: {exc}")
            continue
        problems.extend(f"{where}: {problem}" for problem in payload.get("problems") or [])
    if problems:
        return GateResult(name=STORE_ROW, ok=False, detail=f"{len(problems)} problem(s): {_row_lines(problems)}")
    return GateResult(
        name=STORE_ROW,
        ok=True,
        detail=f"tickets.py status answers with no problem: the program and its {len(asked) - 1} initiatives",
    )


def _list_loop_homes(loops_home: Path) -> list[Path]:
    """The folders under a loop-home root. ``estate realize`` reads them for its relay refresh.

    The gate of ``prove-landed`` no longer does (Story 100.14): it takes its homes from ``marshal homes``.
    """
    if not loops_home.is_dir():
        return []
    return sorted(p for p in loops_home.iterdir() if p.is_dir())


def _run_marshal_command(argv: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(list(argv), cwd=cwd, check=False, capture_output=True, text=True)


def _marshal_envelope(stdout: str | None) -> dict[str, Any] | None:
    """The JSON envelope a ``marshal … --format json`` run prints, or ``None`` when stdout is not one."""
    try:
        payload = json.loads(stdout or "")
    except json.JSONDecodeError:
        return None
    return payload if isinstance(payload, dict) else None


def _marshal_findings(envelope: Mapping[str, Any]) -> list[Mapping[str, Any]]:
    findings = envelope.get("findings")
    return [f for f in findings if isinstance(f, Mapping)] if isinstance(findings, list) else []


def _marshal_findings_text(findings: Sequence[Mapping[str, Any]], *, limit: int = 300) -> str:
    """``CODE: message; CODE: message`` for a gate's detail line, cut to *limit* characters."""
    text = "; ".join(f"{f.get('code') or '?'}: {str(f.get('message') or '').strip()}" for f in findings)
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _is_under(path: Path, root: Path) -> bool:
    try:
        return path.resolve().is_relative_to(root.resolve())
    except OSError:
        return False


def list_marshal_loop_homes(
    repo: Path,
    *,
    loops_home: Path | None = None,
    marshal_bin: str = "marshal",
    runner: MarshalCommandRunner | None = None,
) -> tuple[tuple[MarshalLoopHome, ...], str | None]:
    """The loop homes ``marshal homes`` lists, sorted by slug, and why none could be listed.

    Marshal owns the loop homes (Story 100.14): the gate takes them from
    marshal and no longer reads the folder itself. ``marshal homes`` lists
    every ``loop/*`` worktree of the repository wherever it lives and reads no
    root, so ``loops_home`` is applied here: given a root, only the listed
    homes under it are returned. Returns ``(homes, None)``, or ``((), reason)``
    when marshal could not be asked, its answer could not be read, or it lists
    no home under the root named.
    """
    run = runner or _run_marshal_command
    argv = [marshal_bin, "homes", "--format", "json"]
    try:
        proc = run(argv, repo)
    except OSError as exc:
        return (), f"marshal could not be run ({' '.join(argv)}): {exc}"
    envelope = _marshal_envelope(proc.stdout)
    if envelope is None:
        err = (proc.stderr or proc.stdout or "").strip()[:300]
        return (), f"marshal homes: output unreadable (exit {proc.returncode}): {err}"
    if proc.returncode != 0 or envelope.get("status") != "ok":
        said = _marshal_findings_text(_marshal_findings(envelope)) or f"status {envelope.get('status')!r}"
        return (), f"marshal homes did not list the homes (exit {proc.returncode}): {said}"
    data = envelope.get("data")
    rows = data.get("homes") if isinstance(data, Mapping) else None
    if not isinstance(rows, list) or not all(isinstance(row, Mapping) for row in rows):
        return (), "marshal homes: output unreadable (no data.homes list)"
    homes: list[MarshalLoopHome] = []
    for row in rows:
        slug, path = row.get("slug"), row.get("path")
        if not isinstance(slug, str) or not slug or not isinstance(path, str) or not path:
            return (), "marshal homes: output unreadable (a home without a slug or a path)"
        state = row.get("home_state")
        homes.append(
            MarshalLoopHome(
                slug=slug,
                path=Path(path),
                desynced=bool(row.get("desynced")),
                home_state=None if state is None else str(state),
                home_state_reason=str(row.get("home_state_reason") or ""),
            )
        )
    if loops_home is not None:
        listed = len(homes)
        homes = [home for home in homes if _is_under(home.path, loops_home)]
        if not homes:
            return (), f"marshal lists no loop home under {loops_home} (it lists {listed} elsewhere)"
    return tuple(sorted(homes, key=lambda home: home.slug)), None


def _not_a_check_of(home: MarshalLoopHome, envelope: Mapping[str, Any]) -> str | None:
    """Why a ``preflight --check`` answer is not a read-only check of *home*, or ``None`` when it is.

    ``marshal preflight`` resolves the home from the slug and its own loop-home
    root, so its answer is compared with the home ``marshal homes`` listed: a
    clean answer passes a home only when it is a check, of that home, for that
    project.
    """
    data = envelope.get("data")
    if not isinstance(data, Mapping) or data.get("check") is not True:
        return "marshal preflight did not run as a check (its answer carries no data.check), so it is not read as one"
    judged_slug = data.get("slug")
    if not isinstance(judged_slug, str) or not judged_slug:
        return "marshal preflight's answer names no project"
    if judged_slug != home.slug:
        return f"marshal preflight judged the project {judged_slug!r}, not {home.slug!r}"
    judged = data.get("home")
    if not isinstance(judged, str) or not judged:
        return "marshal preflight's answer names no home"
    if Path(judged).resolve() != home.path.resolve():
        return (
            f"marshal preflight judged {judged}, not {home.path}: the loop-home root marshal resolves "
            "is not the one this home is listed under"
        )
    return None


def _held_home_gate(home: MarshalLoopHome) -> GateResult | None:
    """The gate of a home in which nothing is run: desynced (failed), parked (neither passed nor failed, Story 165.2)
    or in a state this gate does not read (failed, by name); ``None`` for a home marshal is asked about."""
    name = f"loop-home:{home.slug}"
    if home.desynced:
        return GateResult(
            name=name,
            ok=False,
            detail=(
                "marshal homes reports this home desynced (its marker and its planning link name "
                "different projects) — not refreshed, and marshal preflight not asked"
            ),
        )
    if home.home_state is None:
        return None
    if home.home_state == _HOME_STATE_PARKED:
        return GateResult(
            name=name,
            ok=False,
            parked=True,
            detail=(
                "parked: marshal homes reports this home parked — not refreshed, and marshal preflight not asked; "
                "neither passed nor failed"
            ),
        )
    return GateResult(
        name=name,
        ok=False,
        detail=(
            f"marshal homes reports home_state {home.home_state!r}, a state this gate does not read — not refreshed, "
            "and marshal preflight not asked"
        ),
    )


def run_loop_home_gate(
    home: MarshalLoopHome,
    *,
    repo: Path,
    refresh_relays: bool,
    loop_bin: str = "bmad-loop",
    marshal_bin: str = "marshal",
    runner: MarshalCommandRunner | None = None,
) -> GateResult:
    """Ask marshal whether one loop home can run, after the optional relay refresh (Story 100.14).

    The relay refresh, ``bmad-loop init`` in the home, is the only documented
    mutation of a foreign station tree and is skipped with ``--no-init``. The
    verdict is marshal's own: ``marshal preflight <slug> --check``, which runs
    marshal's checks and writes nothing. Warnings alone do not fail a home,
    since marshal's verdict for them is ok; the gate counts them and says the
    home is not clean. A home marshal lists as desynced is failed without
    running anything in it, and an answer that is not a check of this home is
    never read as a pass. A home marshal lists as parked (Story 165.2) is
    counted as parked and nothing runs in it, the relay refresh included; a
    ``home_state`` the gate does not read fails the home by name.
    """
    name = f"loop-home:{home.slug}"
    run = runner or _run_marshal_command
    held = _held_home_gate(home)
    if held is not None:
        return held
    mutated = False
    if refresh_relays:
        init_argv = [loop_bin, "init", "--project", str(home.path)]
        try:
            init = run(init_argv, home.path)
        except OSError as exc:
            return GateResult(name=name, ok=False, detail=f"bmad-loop init could not be run: {exc}")
        mutated = True
        if init.returncode != 0:
            err = (init.stderr or init.stdout or "").strip()[:300]
            return GateResult(
                name=name,
                ok=False,
                detail=f"bmad-loop init failed (exit {init.returncode}): {err}",
                exit_code=int(init.returncode),
                mutated=True,
            )

    argv = [marshal_bin, "preflight", home.slug, "--check", "--format", "json"]
    try:
        proc = run(argv, repo)
    except OSError as exc:
        return GateResult(
            name=name,
            ok=False,
            detail=f"marshal preflight --check could not be run: {exc}",
            mutated=mutated,
        )
    envelope = _marshal_envelope(proc.stdout)
    if envelope is None:
        err = (proc.stderr or proc.stdout or "").strip()[:300]
        return GateResult(
            name=name,
            ok=False,
            detail=f"marshal preflight --check: output unreadable (exit {proc.returncode}): {err}",
            exit_code=int(proc.returncode),
            mutated=mutated,
        )
    findings = _marshal_findings(envelope)
    status = envelope.get("status")
    said = _marshal_findings_text(findings)
    if proc.returncode != 0 or status != "ok":
        return GateResult(
            name=name,
            ok=False,
            detail=(
                f"marshal preflight --check: not clean (exit {proc.returncode}, status {status!r}, "
                f"verdict {envelope.get('verdict')!r})" + (f" — {said}" if said else "")
            ),
            exit_code=int(proc.returncode),
            mutated=mutated,
        )
    verdict = envelope.get("verdict")
    if verdict not in ("clean", "warn"):
        # Marshal pairs status ``ok`` with these two verdicts alone; anything else is not read as a pass.
        return GateResult(
            name=name,
            ok=False,
            detail=f"marshal preflight --check: status 'ok' with verdict {verdict!r}, which marshal does not pair"
            + (f" — {said}" if said else ""),
            exit_code=int(proc.returncode),
            mutated=mutated,
        )
    mismatch = _not_a_check_of(home, envelope)
    if mismatch is not None:
        return GateResult(name=name, ok=False, detail=mismatch, exit_code=int(proc.returncode), mutated=mutated)
    # The verdict is marshal's. A finding's ``severity`` is presentational there and is never read here.
    if findings or verdict != "clean":
        detail = f"marshal preflight --check: ok with warnings (verdict {envelope.get('verdict')!r})" + (
            f" — {said}" if said else ""
        )
    else:
        detail = "marshal preflight --check: clean"
    return GateResult(
        name=name,
        ok=True,
        detail=detail,
        exit_code=int(proc.returncode),
        # A warn verdict with no finding listed still counts: the headline must not call that home clean.
        warnings=max(len(findings), int(verdict != "clean")),
        mutated=mutated,
    )


def _homes_tally(loop_gates: Sequence[GateResult]) -> str:
    """``8/8 clean``, or ``8/8 ok (2 with warnings)`` when a home passed with warnings: such a home is not clean.

    The homes judged are those not parked; the parked are counted after them (``0/0 clean, 8 parked``), never among
    the passed (Story 165.2).
    """
    judged = [g for g in loop_gates if not g.parked]
    parked = len(loop_gates) - len(judged)
    passed = sum(1 for g in judged if g.ok)
    warned = sum(1 for g in judged if g.ok and g.warnings)
    tally = f"{passed}/{len(judged)} ok ({warned} with warnings)" if warned else f"{passed}/{len(judged)} clean"
    return f"{tally}, {parked} parked" if parked else tally


def build_prove_landed_report(
    *,
    repo: Path,
    loops_home: Path | None = None,
    refresh_relays: bool = True,
    lock_runner: GateRunner | None = None,
    override_runner: GateRunner | None = None,
    store_runner: GateRunner | None = None,
    loop_home_runner: LoopHomeRunner | None = None,
    command_runner: CommandRunner | None = None,
    skip_native_spot_checks: bool = False,
    homes_lister: LoopHomeLister | None = None,
) -> ProveLandedReport:
    """Run CAP-13 gates and return a single pass/fail verdict.

    On v7 (Story 165.2, STEWRD-CAP-196) the rows are, in order: the lock check, the
    override check, the ticket store, then each loop home. Foreign-station
    trees are not edited beyond the documented ``bmad-loop init`` relay
    refresh when *refresh_relays* is True. The loop homes and the verdict on
    each come from marshal (Story 100.14): ``marshal homes`` lists them and
    ``marshal preflight <slug> --check`` judges each. A home marshal lists as
    parked is neither refreshed nor asked; it is counted as parked, and the
    verdict passes when every other row passes.

    Story 15.4: also runs advisory native-path spot-checks (install-matrix
    Class → gate candidates). Spot-check failures never flip *verdict*.
    """
    home_root = loops_home if loops_home is not None else loop_home_root()
    notes: list[str] = [
        "CAP-13 prove-landed on v7: single verdict over the lock check, the override check, the ticket store and the "
        "loop homes (marshal's own answer; a parked home is neither passed nor failed)",
        "foreign-tree mutation limited to documented bmad-loop init relay refresh",
        f"trap {TRAP_LOOP_RELAY}: loop-home hook relay stale (2026-08-21 failure-modes)",
    ]

    gates: list[GateResult] = []
    gates.append(lock_runner() if lock_runner is not None else run_skill_lock_check(repo))
    gates.append(override_runner() if override_runner is not None else run_override_check(repo))
    gates.append(store_runner() if store_runner is not None else run_ticket_store_check(repo))

    if homes_lister is not None:
        homes, homes_error = homes_lister()
    else:
        # A root named by the flag, else the one the resolver's override names: marshal's check resolves a home
        # under that root, so the homes judged, and refreshed, are the listed ones under it.
        selecting_root = loops_home if loops_home is not None else loop_home_root_override()
        homes, homes_error = list_marshal_loop_homes(repo, loops_home=selecting_root)
    if not homes:
        gates.append(
            GateResult(
                name="loop-homes",
                ok=False,
                detail=homes_error or f"marshal lists no loop home (loop-home root {home_root})",
            )
        )
        notes.append(
            f"worked-example target is {WORKED_EXAMPLE_LOOP_HOME_COUNT}/"
            f"{WORKED_EXAMPLE_LOOP_HOME_COUNT} homes clean; found 0"
        )
    else:
        for home in homes:
            held = _held_home_gate(home)
            if held is not None:
                gates.append(held)
            elif loop_home_runner is not None:
                gates.append(loop_home_runner(home.path, refresh_relays))
            else:
                gates.append(run_loop_home_gate(home, repo=repo, refresh_relays=refresh_relays))

    loop_gates = [g for g in gates if g.name.startswith("loop-home:")]
    homes_total = len(loop_gates)
    homes_ok = sum(1 for g in loop_gates if g.ok)
    homes_parked = sum(1 for g in loop_gates if g.parked)
    if homes_total:
        notes.append(
            f"loop homes: {_homes_tally(loop_gates)} "
            f"(worked example shape: {WORKED_EXAMPLE_LOOP_HOME_COUNT}/"
            f"{WORKED_EXAMPLE_LOOP_HOME_COUNT})"
        )
    if homes_parked:
        reason = next((home.home_state_reason for home in homes if home.home_state_reason), "")
        notes.append(
            f"loop homes parked: {homes_parked} of {homes_total}, by marshal homes' home_state; neither passed nor "
            "failed, and nothing ran in them" + (f" (marshal: {reason})" if reason else "")
        )
    mutated = [g.name for g in gates if g.mutated]
    if mutated:
        notes.append("relay refresh ran for: " + ", ".join(mutated))
    elif refresh_relays and homes_total > homes_parked:
        notes.append("refresh_relays requested but no loop-home gate recorded mutation")
    elif not refresh_relays:
        notes.append("--no-init: skipped relay refresh (marshal's read-only check only)")

    # Story 15.4 — advisory orbit only; never folded into verdict.
    if skip_native_spot_checks:
        native_spot_checks: tuple[NativePathSpotCheck, ...] = ()
        notes.append("native path spot-checks: skipped")
    else:
        native_spot_checks = run_native_path_spot_checks(repo, command_runner=command_runner)
        ok_n = sum(1 for s in native_spot_checks if s.ok)
        total_n = len(native_spot_checks)
        fail_n = total_n - ok_n
        if fail_n:
            notes.append(
                f"native path spot-checks: {ok_n}/{total_n} ok, {fail_n} advisory "
                "fail/warn (do not affect CAP-13 verdict)"
            )
        else:
            notes.append(f"native path spot-checks: {ok_n}/{total_n} ok (advisory; not a hard gate)")

    # Verdict follows Epic 14 hard gates only — never native spot-checks. A parked home neither passes nor fails it.
    verdict = "pass" if all(g.ok or g.parked for g in gates) else "fail"
    return ProveLandedReport(
        verdict=verdict,
        gates=tuple(gates),
        homes_ok=homes_ok,
        homes_total=homes_total,
        notes=tuple(notes),
        native_spot_checks=native_spot_checks,
        homes_parked=homes_parked,
    )


def format_prove_landed(report: ProveLandedReport, *, as_json: bool) -> str:
    if as_json:
        return json.dumps(report.to_dict(), indent=2, sort_keys=True)

    lines: list[str] = [
        "steward upgrade prove-landed — CAP-13 post-apply verification",
        f"verdict:  {report.verdict.upper()}",
        f"homes:    {_homes_tally([g for g in report.gates if g.name.startswith('loop-home:')])}",
        f"trap:     {report.trap_id}",
        "",
        "## Gates",
    ]
    for gate in report.gates:
        mark = "ok" if gate.ok else "parked" if gate.parked else "FAIL"
        mut = " (relay refresh)" if gate.mutated else ""
        lines.append(f"- [{mark}]{mut} {gate.name}: {gate.detail}")

    lines.extend(["", "## Native path spot-checks (advisory)"])
    if not report.native_spot_checks:
        lines.append("(none)")
    for spot in report.native_spot_checks:
        mark = "ok" if spot.ok else spot.status
        lines.append(f"- [{mark}] {spot.class_id} ({spot.mode}): {spot.detail}")

    if report.notes:
        lines.extend(["", "## Notes"])
        for note in report.notes:
            lines.append(f"- {note}")
    return "\n".join(lines) + "\n"


class UpgradeDuty:
    """``steward upgrade …`` — Epic 14 (14.1–14.5), its ``bmad-core`` verb on v7 since Story 165.1."""

    name = "upgrade"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        verb = getattr(ns, "upgrade_verb", None)
        if not verb:
            return DutyResult(
                ok=True,
                summary=(
                    "upgrade: available verbs are bmad-core "
                    "(report-only pre-flight of a move to a pinned ref; pass --apply to install it on a review "
                    "branch, or --apply --restore / --apply --update for the lock's two other forms), "
                    "pin-fan-out (CAP-12 report-only pin enumeration), "
                    "and prove-landed/verify (CAP-13 post-apply single-verdict gate)"
                ),
            )
        try:
            if verb == "bmad-core":
                return self._bmad_core(ns)
            if verb == "pin-fan-out":
                return self._pin_fan_out(ns)
            if verb == "prove-landed" or verb == "verify":
                return self._prove_landed(ns)
            return DutyResult(ok=False, summary=f"upgrade: unknown verb {verb!r}")
        except UpgradeError as exc:
            return DutyResult(ok=False, summary=f"upgrade: {exc}")
        except (OSError, yaml.YAMLError, subprocess.SubprocessError) as exc:
            return DutyResult(ok=False, summary=f"upgrade: {exc}")

    def _prove_landed(self, ns: argparse.Namespace) -> DutyResult:
        repo = Path(ns.repo_root) if getattr(ns, "repo_root", None) else repo_root()
        loops = Path(ns.loops_home) if getattr(ns, "loops_home", None) else None
        as_json = bool(getattr(ns, "json", False))
        refresh = not bool(getattr(ns, "no_init", False))
        report = build_prove_landed_report(
            repo=repo,
            loops_home=loops,
            refresh_relays=refresh,
            skip_native_spot_checks=bool(getattr(ns, "skip_native_spot_checks", False)),
        )
        return DutyResult(
            ok=report.verdict == "pass",
            summary=format_prove_landed(report, as_json=as_json),
            details={"report": report.to_dict(), "trap_id": TRAP_LOOP_RELAY},
        )

    def _pin_fan_out(self, ns: argparse.Namespace) -> DutyResult:
        package = getattr(ns, "pin_package", None)
        from_version = getattr(ns, "from_version", None)
        to_version = getattr(ns, "to_version", None)
        if not package or not from_version or not to_version:
            return DutyResult(
                ok=False,
                summary=("upgrade pin-fan-out: --package, --from, and --to are required"),
            )
        repo = Path(ns.repo_root) if getattr(ns, "repo_root", None) else repo_root()
        loops = Path(ns.loops_home) if getattr(ns, "loops_home", None) else None
        as_json = bool(getattr(ns, "json", False))
        report = build_pin_fan_out_report(
            repo=repo,
            package=package,
            from_version=from_version,
            to_version=to_version,
            loops_home=loops,
        )
        return DutyResult(
            ok=True,
            summary=format_pin_fan_out(report, as_json=as_json),
            details={"report": report.to_dict(), "trap_id": TRAP_PIN_FANOUT},
        )

    def _bmad_core(self, ns: argparse.Namespace) -> DutyResult:
        repo = Path(ns.repo_root) if getattr(ns, "repo_root", None) else repo_root()
        as_json = bool(getattr(ns, "json", False))
        target = getattr(ns, "target", None) or None
        sources = list(getattr(ns, "source", None) or []) or None
        target_tree = Path(ns.target_tree) if getattr(ns, "target_tree", None) else None
        restore = bool(getattr(ns, "restore", False))
        update = bool(getattr(ns, "update", False))
        if restore and update:
            return DutyResult(ok=False, summary="upgrade bmad-core: --restore and --update are two forms; pass one")
        if (restore or update) and not getattr(ns, "apply", False):
            return DutyResult(
                ok=False, summary="upgrade bmad-core: --restore and --update are apply forms; add --apply"
            )
        if not getattr(ns, "apply", False):
            report = build_preflight_report(repo=repo, target_ref=target, sources=sources, target_tree=target_tree)
            return DutyResult(
                ok=True,
                summary=format_preflight(report, as_json=as_json),
                details={"report": report.to_dict()},
            )
        apply_report = apply_bmad_core_upgrade(
            repo=repo,
            form="restore" if restore else "update" if update else "add",
            target_ref=target,
            sources=sources,
            target_tree=target_tree,
            branch=getattr(ns, "branch", None) or None,
            skills_cli=Path(ns.skills_cli) if getattr(ns, "skills_cli", None) else None,
        )
        return DutyResult(
            ok=apply_report.ok,
            summary=format_apply(apply_report, as_json=as_json),
            details={"apply": apply_report.to_dict()},
        )
