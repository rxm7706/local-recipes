"""Steward's machine-bootstrap duty helpers (Epic 17, Story 17.1).

``steward init`` reports whether this machine is ready for a kind of work, one
profile at a time; its checks are rows of ``docs/governance/machine-readiness.yaml``
and ``machine.py`` runs them (Story 135.1, STEWRD-CAP-183). The
duty stays here; ``gather_prereqs`` is the default profile's software rows
(pixi, git, gh), which ``validate-fast`` and ``initrepo`` gate on: a container
engine is the ``container`` profile's, never a prerequisite of desktop work.
Pixi's floor is read from the same ``requires-pixi`` pin that
``scripts/pixi_version_registry.py`` treats as master (AD-1: derive, never
hand-pin a second floor).

``steward shell-init`` emits idempotent shell setup (PATH, env, bash
completions) to stdout for ``eval "$(steward shell-init)"``.

Story 17.2 adds ``setup`` (clone + pixi install + hooks, and since Story 168.1 the clone's untracked ``.mcp.json``) and ``initrepo``
(onboard a checkout to ``validate-fast`` green). ``validate-fast`` is the
composed gate: prereqs + ``provision --verify`` + ``steward --version``.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .interfaces import DutyResult
from .provision import check_environment_sync, materialize_environment
from .root_layout import BOOTSTRAP_DEFAULT_URL

_BMAD_LOOP_WORKTREE_RELATIVE_PATH = Path("scripts/bmad-loop-worktree")
_PIXI_TOML_RELATIVE_PATH = Path("pixi.toml")
_PRE_COMMIT_CONFIG_RELATIVE_PATH = Path(
    ".pre-commit-config.yaml"
)  # the canonical dotfile; the dotless name never matched anything (fixed 2026-09-20, Story 66.2)
_PYFORGE_TOML_RELATIVE_PATH = Path("pyforge.toml")
_DEFAULT_REPO_URL = BOOTSTRAP_DEFAULT_URL
# Story 63.6 (STEWRD-CAP-152): the default a bare clone bootstraps is the
# Guild env -- the bare minimum every harness gets at runtime. `cfe` (the recipe factory,
# steward Story 159.2) is an explicit `--env cfe` for recipe work, never the default.
_DEFAULT_PIXI_ENV = "pyforge-guild"
_REQUIRES_PIXI_RE = re.compile(r'requires-pixi = ">=([^"]+)"')
_SHELL_INIT_MARKER = "# pyforge-steward shell-init"
_VERSION_RE = re.compile(r"(\d+\.\d+\.\d+)")

# The prerequisites, and their remedies, of a checkout that carries no machine-readiness data file (``initrepo`` and
# ``validate-fast`` take any pixi project with ``--repo``). Where the data file loads, both come from its
# default-profile software rows (``prereq_names``, ``prereq_remedies``), so a tool has one remedy whichever verb
# prints it; tests/meta/test_machine_readiness_data.py holds the tool list equal to those rows.
_PREREQ_ORDER: tuple[str, ...] = ("pixi", "git", "gh")

_REMEDIES: dict[str, dict[str, str]] = {
    "pixi": {
        "missing": "install-pixi: curl -fsSL https://pixi.sh/install.sh | sh",
        "below-floor": "upgrade-pixi: pixi self-update (or reinstall from https://pixi.sh)",
    },
    "git": {
        "missing": "install-git: install git via your OS package manager (e.g. apt install git)",
    },
    "gh": {
        "missing": "install-gh: https://github.com/cli/cli#installation (or apt/snap install gh)",
    },
}


@dataclass(frozen=True)
class PrereqResult:
    """One prereq row — always carries a remedy name when ``ok`` is False."""

    name: str
    ok: bool
    found: str | None
    required: str | None
    remedy: str | None

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "ok": self.ok,
            "found": self.found,
            "required": self.required,
            "remedy": self.remedy,
        }


def repo_root() -> Path:
    """Walk up to the local-recipes checkout root."""
    here = Path(__file__).resolve()
    for ancestor in here.parents:
        if (ancestor / _BMAD_LOOP_WORKTREE_RELATIVE_PATH).is_file():
            return ancestor
    raise RuntimeError(
        f"bootstrap.py: could not locate {_BMAD_LOOP_WORKTREE_RELATIVE_PATH} "
        f"by walking up from {here} — this module must live inside a "
        "local-recipes checkout."
    )


def pixi_floor_version(*, root: Path | None = None) -> str:
    """Floor from ``pixi.toml``'s ``requires-pixi`` — same source as the registry."""
    pixi_toml = (root or repo_root()) / _PIXI_TOML_RELATIVE_PATH
    text = pixi_toml.read_text(encoding="utf-8")
    match = _REQUIRES_PIXI_RE.search(text)
    if not match:
        raise RuntimeError("pixi.toml requires-pixi not found — cannot determine pixi floor")
    return match.group(1)


def _parse_version_tuple(version: str) -> tuple[int, ...]:
    cleaned = version.strip().lstrip("v").split("-", 1)[0]
    parts: list[int] = []
    for segment in cleaned.split("."):
        if not segment:
            continue
        digits = "".join(ch for ch in segment if ch.isdigit())
        if digits:
            parts.append(int(digits))
    if not parts:
        raise ValueError(f"unparseable version: {version!r}")
    return tuple(parts)


def _version_gte(found: str, floor: str) -> bool:
    return _parse_version_tuple(found) >= _parse_version_tuple(floor)


def _first_version(text: str) -> str | None:
    match = _VERSION_RE.search(text)
    return match.group(1) if match else None


def _tool_version(name: str, path: str) -> str | None:
    try:
        proc = subprocess.run(
            [path, "--version"],
            check=True,
            capture_output=True,
            text=True,
        )
    except OSError, subprocess.CalledProcessError:
        return None
    return _first_version(proc.stdout) or _first_version(proc.stderr)


def _missing_remedy(name: str, remedies: dict[str, dict[str, str]]) -> str:
    """The named remedy of a missing tool; one the table lacks points at the verb that prints its row's remedy."""
    known = remedies.get(name)
    return known["missing"] if known else f"install-{name}: run `steward init` for the remedy of the {name} check"


def check_prereq(name: str, *, pixi_floor: str, remedies: dict[str, dict[str, str]] | None = None) -> PrereqResult:
    """Check one prereq and attach a named remedy on failure (from ``remedies``, else the code table)."""
    remedies = _REMEDIES if remedies is None else remedies
    path = shutil.which(name)
    if path is None:
        return PrereqResult(
            name=name,
            ok=False,
            found=None,
            required=pixi_floor if name == "pixi" else None,
            remedy=_missing_remedy(name, remedies),
        )

    version = _tool_version(name, path)
    if version is None:
        return PrereqResult(
            name=name,
            ok=False,
            found=path,
            required=pixi_floor if name == "pixi" else None,
            remedy=_missing_remedy(name, remedies),
        )

    if name == "pixi":
        ok = _version_gte(version, pixi_floor)
        return PrereqResult(
            name=name,
            ok=ok,
            found=version,
            required=pixi_floor,
            remedy=None if ok else (remedies.get("pixi") or _REMEDIES["pixi"])["below-floor"],
        )

    return PrereqResult(
        name=name,
        ok=True,
        found=version,
        required=None,
        remedy=None,
    )


def _prereq_rows(root: Path) -> tuple[tuple[str, dict[str, Any]], ...]:
    """The data file's default-profile software tools with their rows' remedies; empty when it does not load."""
    # Imported here: ``machine`` imports this module for the version helpers.
    from . import machine

    try:
        return machine.desktop_software_rows(root)
    except machine.DataFileError:
        return ()


def prereq_names(root: Path) -> tuple[str, ...]:
    """The tools ``gather_prereqs`` checks: the data file's default-profile software rows, else ``_PREREQ_ORDER``.

    The fallback serves a checkout with no data file of its own (or one that does not load): ``steward init`` is the
    verb that refuses on a broken data file, and a gate over another pixi project must still name its prerequisites.
    """
    return tuple(name for name, _remedy in _prereq_rows(root)) or _PREREQ_ORDER


def _remedies_of(rows: tuple[tuple[str, dict[str, Any]], ...]) -> dict[str, dict[str, str]]:
    remedies: dict[str, dict[str, str]] = {}
    for name, remedy in rows:
        command = str(remedy["command"])
        remedies[name] = {
            "missing": f"install-{name}: {command}",
            "below-floor": f"upgrade-{name}: {remedy.get('note') or command}",
        }
    return remedies


def prereq_remedies(root: Path) -> dict[str, dict[str, str]]:
    """Each prerequisite's named remedies: its desktop row's ``remedy`` (the command; below a floor, the row's note,
    which names the upgrade), so ``validate-fast`` and ``initrepo`` print what ``steward init`` prints. A checkout
    with no data file of its own falls back to the code table ``_REMEDIES``."""
    return _remedies_of(_prereq_rows(root)) or _REMEDIES


def gather_prereqs(*, root: Path | None = None) -> tuple[PrereqResult, ...]:
    floor = pixi_floor_version(root=root)
    rows = _prereq_rows(root or repo_root())
    names = tuple(name for name, _remedy in rows) or _PREREQ_ORDER
    remedies = _remedies_of(rows) or _REMEDIES
    return tuple(check_prereq(name, pixi_floor=floor, remedies=remedies) for name in names)


def shell_init_script(*, root: Path | None = None) -> str:
    """Idempotent shell snippet — safe to eval repeatedly."""
    # Story 126.3: the completion's words are the parser's own duty tuple, read when the script is emitted, so a duty
    # added to the parser reaches the completion with no second list to edit (the hand-written list had 13 of 31).
    # Imported here because `cli` resolves this module's duties lazily; a module-level import would tie the two.
    from . import cli

    repo = root or repo_root()
    pixi_bin = Path.home() / ".pixi" / "bin"
    duties = " ".join(cli.DUTIES)
    lines = [
        _SHELL_INIT_MARKER,
        f'export PYFORGE_REPO_ROOT="{repo}"',
        f'export PATH="{pixi_bin}:$PATH"',
        'if [ -n "${BASH_VERSION:-}" ]; then',
        "  _pyforge_steward_complete() {",
        '    local cur="${COMP_WORDS[COMP_CWORD]}"',
        f'    COMPREPLY=( $(compgen -W "{duties}" -- "$cur") )',
        "  }",
        "  complete -o default -F _pyforge_steward_complete steward 2>/dev/null || true",
        "fi",
    ]
    return "\n".join(lines)


def shell_init_payload(*, root: Path | None = None) -> dict[str, object]:
    repo = root or repo_root()
    pixi_bin = str(Path.home() / ".pixi" / "bin")
    script = shell_init_script(root=repo)
    return {
        "path_prepend": [pixi_bin],
        "env": {
            "PYFORGE_REPO_ROOT": str(repo),
            "PATH": f"{pixi_bin}:{os.environ.get('PATH', '')}",
        },
        "completions": "bash",
        "script": script,
    }


def format_shell_init(*, as_json: bool, root: Path | None = None) -> str:
    if as_json:
        return json.dumps(shell_init_payload(root=root), indent=2)
    return shell_init_script(root=root)


class InitDuty:
    """``steward init`` -- one readiness verdict per chosen profile, each failing check with its remedy."""

    name = "init"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        from . import machine

        return machine.run_init(ns)


class ShellInitDuty:
    """``steward shell-init`` — emit PATH/completions/env for eval."""

    name = "shell-init"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        try:
            summary = format_shell_init(as_json=ns.json)
        except RuntimeError as exc:
            message = f"shell-init: {exc}"
            if ns.json:
                return DutyResult(ok=False, summary=json.dumps({"ok": False, "error": message}, indent=2))
            return DutyResult(ok=False, summary=message)
        return DutyResult(ok=True, summary=summary)


@dataclass(frozen=True)
class SetupStep:
    """One idempotent bootstrap step — always carries a remedy on failure."""

    name: str
    ok: bool
    detail: str
    remedy: str | None = None

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "ok": self.ok,
            "detail": self.detail,
            "remedy": self.remedy,
        }


def _run_git_clone(url: str, dest: Path) -> None:
    subprocess.run(
        ["git", "clone", "--branch", "main", url, str(dest)],
        check=True,
        capture_output=True,
        text=True,
    )


def _run_pre_commit_install(*, root: Path, env: str) -> None:
    subprocess.run(
        ["pixi", "run", "-e", env, "pre-commit", "install"],
        cwd=str(root),
        check=True,
        capture_output=True,
        text=True,
    )


def _run_steward_version(*, root: Path, env: str) -> str:
    proc = subprocess.run(
        ["pixi", "run", "-e", env, "steward", "--version"],
        cwd=str(root),
        check=True,
        capture_output=True,
        text=True,
    )
    return (proc.stdout or proc.stderr).strip()


def setup_steps(
    *,
    dest: Path,
    url: str | None,
    env: str,
) -> tuple[SetupStep, ...]:
    """Clone (when missing), pixi-install, and wire hooks — idempotent."""
    steps: list[SetupStep] = []

    if not dest.exists():
        if url is None:
            steps.append(
                SetupStep(
                    name="clone",
                    ok=False,
                    detail=f"destination {dest} does not exist",
                    remedy=("clone-repo: pass --url <git-url> and --dest <path> or create the checkout first"),
                )
            )
            return tuple(steps)
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            _run_git_clone(url, dest)
            steps.append(SetupStep(name="clone", ok=True, detail=str(dest)))
        except subprocess.CalledProcessError as exc:
            tail = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1]
            steps.append(
                SetupStep(
                    name="clone",
                    ok=False,
                    detail=tail,
                    remedy=f"clone-repo: fix git access and retry `git clone {url} {dest}`",
                )
            )
            return tuple(steps)
    else:
        steps.append(SetupStep(name="clone", ok=True, detail=f"skipped — {dest} exists"))

    if not (dest / _PIXI_TOML_RELATIVE_PATH).is_file():
        steps.append(
            SetupStep(
                name="pixi-install",
                ok=False,
                detail=f"missing {dest / _PIXI_TOML_RELATIVE_PATH}",
                remedy="pixi-install: checkout must contain pixi.toml",
            )
        )
        return tuple(steps)

    try:
        materialize_environment(env, cwd=dest)
        steps.append(SetupStep(name="pixi-install", ok=True, detail=f"pixi install -e {env}"))
    except subprocess.CalledProcessError as exc:
        tail = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1]
        steps.append(
            SetupStep(
                name="pixi-install",
                ok=False,
                detail=tail,
                remedy=f"pixi-install: from {dest} run `pixi install -e {env}`",
            )
        )
        return tuple(steps)

    hooks_path = dest / _PRE_COMMIT_CONFIG_RELATIVE_PATH
    if hooks_path.is_file():
        try:
            _run_pre_commit_install(root=dest, env=env)
            steps.append(SetupStep(name="hooks", ok=True, detail="pre-commit install"))
        except subprocess.CalledProcessError as exc:
            tail = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1]
            steps.append(
                SetupStep(
                    name="hooks",
                    ok=False,
                    detail=tail,
                    remedy=(f"hooks: from {dest} run `pixi run -e {env} pre-commit install`"),
                )
            )
    else:
        steps.append(
            SetupStep(
                name="hooks",
                ok=True,
                detail=f"skipped — no {_PRE_COMMIT_CONFIG_RELATIVE_PATH}",
            )
        )

    return (*steps, _mcp_config_step(dest, env))


def format_setup_report(steps: tuple[SetupStep, ...], *, as_json: bool) -> str:
    all_ok = all(step.ok for step in steps)
    if as_json:
        return json.dumps({"ok": all_ok, "steps": [s.to_dict() for s in steps]}, indent=2)
    lines = ["steward setup: bootstrap sequence"]
    for step in steps:
        prefix = "ok  " if step.ok else "FAIL"
        lines.append(f"  {prefix} {step.name}: {step.detail}")
        if not step.ok and step.remedy:
            lines.append(f"       remedy: {step.remedy}")
    lines.append("steward setup: PASS" if all_ok else "steward setup: FAIL")
    return "\n".join(lines)


def scaffold_pyforge_toml(*, root: Path) -> bool:
    """Write a minimal ``pyforge.toml`` when absent — returns True if created."""
    target = root / _PYFORGE_TOML_RELATIVE_PATH
    if target.exists():
        return False
    target.write_text(
        f'# scaffolded by steward initrepo — extend as the repo\'s conventions grow\n[project]\nname = "{root.name}"\n',
        encoding="utf-8",
    )
    return True


@dataclass(frozen=True)
class ValidateFastStep:
    name: str
    ok: bool
    detail: str
    remedy: str | None = None

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "ok": self.ok,
            "detail": self.detail,
            "remedy": self.remedy,
        }


def validate_fast_steps(*, root: Path, env: str) -> tuple[ValidateFastStep, ...]:
    """Fast green gate: prereqs, env sync, steward CLI smoke."""
    steps: list[ValidateFastStep] = []

    prereqs = gather_prereqs(root=root)
    prereqs_ok = all(row.ok for row in prereqs)
    if prereqs_ok:
        steps.append(ValidateFastStep(name="prereqs", ok=True, detail="init prereqs satisfied"))
    else:
        failed = [row for row in prereqs if not row.ok]
        remedy = failed[0].remedy or "init: run `steward init` and apply remedies"
        steps.append(
            ValidateFastStep(
                name="prereqs",
                ok=False,
                detail=", ".join(f"{row.name}" for row in failed),
                remedy=remedy,
            )
        )
        return tuple(steps)

    env_yaml = root / "environment.yaml"
    if env_yaml.is_file():
        try:
            in_sync, diff = check_environment_sync(cwd=root)
        except (FileNotFoundError, subprocess.CalledProcessError) as exc:
            steps.append(
                ValidateFastStep(
                    name="env-sync",
                    ok=False,
                    detail=str(exc),
                    remedy=("env-sync: run `pixi workspace export conda-environment -e build > environment.yaml`"),
                )
            )
            return tuple(steps)
        if in_sync:
            steps.append(ValidateFastStep(name="env-sync", ok=True, detail="environment.yaml in sync"))
        else:
            steps.append(
                ValidateFastStep(
                    name="env-sync",
                    ok=False,
                    detail="environment.yaml drift",
                    remedy=("env-sync: run `pixi workspace export conda-environment -e build > environment.yaml`"),
                )
            )
            return tuple(steps)
    else:
        steps.append(
            ValidateFastStep(
                name="env-sync",
                ok=True,
                detail="skipped — no environment.yaml",
            )
        )

    try:
        version_line = _run_steward_version(root=root, env=env)
        steps.append(ValidateFastStep(name="steward-cli", ok=True, detail=version_line))
    except subprocess.CalledProcessError as exc:
        tail = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1]
        steps.append(
            ValidateFastStep(
                name="steward-cli",
                ok=False,
                detail=tail,
                remedy=f"steward-cli: from {root} run `pixi run -e {env} steward --version`",
            )
        )

    return tuple(steps)


def format_validate_fast_report(steps: tuple[ValidateFastStep, ...], *, as_json: bool) -> str:
    all_ok = all(step.ok for step in steps)
    if as_json:
        return json.dumps({"ok": all_ok, "steps": [s.to_dict() for s in steps]}, indent=2)
    lines = ["steward validate-fast: gate report"]
    for step in steps:
        prefix = "ok  " if step.ok else "FAIL"
        lines.append(f"  {prefix} {step.name}: {step.detail}")
        if not step.ok and step.remedy:
            lines.append(f"       remedy: {step.remedy}")
    lines.append("steward validate-fast: PASS" if all_ok else "steward validate-fast: FAIL")
    return "\n".join(lines)


def initrepo_steps(*, root: Path, env: str) -> tuple[SetupStep | ValidateFastStep, ...]:
    """Onboard a checkout: scaffold when needed, materialize env, validate-fast."""
    steps: list[SetupStep | ValidateFastStep] = []

    if not (root / _PIXI_TOML_RELATIVE_PATH).is_file():
        steps.append(
            SetupStep(
                name="pixi-project",
                ok=False,
                detail=f"missing {root / _PIXI_TOML_RELATIVE_PATH}",
                remedy="initrepo: path must be a pixi project root",
            )
        )
        return tuple(steps)
    steps.append(SetupStep(name="pixi-project", ok=True, detail=str(root / _PIXI_TOML_RELATIVE_PATH)))

    if scaffold_pyforge_toml(root=root):
        steps.append(SetupStep(name="scaffold", ok=True, detail=f"wrote {_PYFORGE_TOML_RELATIVE_PATH}"))
    else:
        steps.append(SetupStep(name="scaffold", ok=True, detail=f"skipped — {_PYFORGE_TOML_RELATIVE_PATH} exists"))

    try:
        materialize_environment(env, cwd=root)
        steps.append(SetupStep(name="pixi-install", ok=True, detail=f"pixi install -e {env}"))
    except subprocess.CalledProcessError as exc:
        tail = (exc.stderr or exc.stdout or str(exc)).strip().splitlines()[-1]
        steps.append(
            SetupStep(
                name="pixi-install",
                ok=False,
                detail=tail,
                remedy=f"pixi-install: from {root} run `pixi install -e {env}`",
            )
        )
        return tuple(steps)

    steps.extend(validate_fast_steps(root=root, env=env))
    return tuple(steps)


def format_initrepo_report(
    steps: tuple[SetupStep | ValidateFastStep, ...],
    *,
    as_json: bool,
) -> str:
    all_ok = all(step.ok for step in steps)
    if as_json:
        return json.dumps(
            {"ok": all_ok, "steps": [step.to_dict() for step in steps]},
            indent=2,
        )
    lines = ["steward initrepo: onboard report"]
    for step in steps:
        prefix = "ok  " if step.ok else "FAIL"
        lines.append(f"  {prefix} {step.name}: {step.detail}")
        if not step.ok and step.remedy:
            lines.append(f"       remedy: {step.remedy}")
    lines.append("steward initrepo: PASS" if all_ok else "steward initrepo: FAIL")
    return "\n".join(lines)


class SetupDuty:
    """``steward setup`` — clone, pixi install, hooks, this clone's ``.mcp.json``, the machine baseline (flagged)."""

    name = "setup"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        dest = Path(ns.dest).expanduser().resolve() if ns.dest else repo_root()
        url = ns.url or _DEFAULT_REPO_URL
        env = ns.env or _DEFAULT_PIXI_ENV
        steps = _setup_with_baseline(dest, None if dest.exists() else url, env, bool(getattr(ns, "dry_run", False)))
        all_ok = all(step.ok for step in steps)
        return DutyResult(
            ok=all_ok,
            summary=format_setup_report(steps, as_json=ns.json),
            details={"steps": [s.to_dict() for s in steps]},
        )


class InitRepoDuty:
    """``steward initrepo`` — onboard a repo to validate-fast green."""

    name = "initrepo"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        root = Path(ns.repo).expanduser().resolve() if ns.repo else repo_root()
        env = ns.env or _DEFAULT_PIXI_ENV
        steps = initrepo_steps(root=root, env=env)
        all_ok = all(step.ok for step in steps)
        return DutyResult(
            ok=all_ok,
            summary=format_initrepo_report(steps, as_json=ns.json),
            details={"steps": [step.to_dict() for step in steps]},
        )


class ValidateFastDuty:
    """``steward validate-fast`` — composed fast green gate (Story 17.2)."""

    name = "validate-fast"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        root = Path(ns.repo).expanduser().resolve() if ns.repo else repo_root()
        env = ns.env or _DEFAULT_PIXI_ENV
        steps = validate_fast_steps(root=root, env=env)
        all_ok = all(step.ok for step in steps)
        return DutyResult(
            ok=all_ok,
            summary=format_validate_fast_report(steps, as_json=ns.json),
            details={"steps": [s.to_dict() for s in steps]},
        )


# Story 168.1 (STEWRD-CAP-202; ruling 2026-12-19 (es)): the clone's untracked ``.mcp.json``. These sit at the end of the
# module so that no line a compiled station skill cites moves (the skill's provenance map anchors this file's
# definitions by line); ``setup_steps`` ends with a step for them.
# The generator that renders every harness's MCP file from the one manifest runs as a script, never imported: it is a
# repository script, not station code.
_MCP_MANIFEST_RELATIVE_PATH = Path("scripts/mcp_manifest.py")


def _run_mcp_manifest_write_local(*, root: Path, env: str) -> subprocess.CompletedProcess[str]:
    """Render this clone's untracked ``.mcp.json`` (Claude Code's file, never tracked: rulings D10, D29 and D40).

    ``check=False``: the generator's exit 1 is drift in a tracked file, not a failure to write."""
    return subprocess.run(
        ["pixi", "run", "-e", env, "python", str(_MCP_MANIFEST_RELATIVE_PATH), "--write-local"],
        cwd=str(root),
        check=False,
        capture_output=True,
        text=True,
    )


def _mcp_config_step(dest: Path, env: str) -> SetupStep:
    """Render the clone's ``.mcp.json`` from the one manifest; a missing generator is a skip, a failed run a step."""
    if not (dest / _MCP_MANIFEST_RELATIVE_PATH).is_file():
        return SetupStep(name="mcp-config", ok=True, detail=f"skipped — no {_MCP_MANIFEST_RELATIVE_PATH}")
    done = _run_mcp_manifest_write_local(root=dest, env=env)
    lines = [line.strip() for line in (done.stdout or "").splitlines()]
    # Exit 1 is the generator's drift report only when it printed one of its own lines; `pixi run` in an environment that
    # does not exist exits 1 too, and nothing was rendered then.
    reported = any(line.startswith("mcp-manifest:") for line in lines)
    if done.returncode not in (0, 1) or (done.returncode == 1 and not reported):
        tail = ((done.stderr or done.stdout or "").strip().splitlines() or [f"exit {done.returncode}"])[-1]
        return SetupStep(
            name="mcp-config",
            ok=False,
            detail=tail,
            remedy=f"mcp-config: from {dest} run `pixi run -e {env} python {_MCP_MANIFEST_RELATIVE_PATH} --write-local`",
        )
    if any(line.startswith("kept: ") for line in lines):
        detail = ".mcp.json kept: it differs from the render and is not an unedited render of the generator (--force replaces it)"
    elif any(line.startswith("wrote: ") for line in lines):
        detail = ".mcp.json wrote from .agents/mcp/servers.toml"
    else:
        detail = ".mcp.json already current"
    if done.returncode == 1:
        detail += f"; the check reports drift in a tracked MCP file: run python {_MCP_MANIFEST_RELATIVE_PATH}"
    return SetupStep(name="mcp-config", ok=True, detail=detail)


# Story 168.2 (STEWRD-CAP-203; operator rulings 2026-12-19 (ek) principle P6, (eq) and (eu)): the machine baseline and
# ``steward setup --dry-run``. At the end of the module for the reason the block above is: no line a compiled station
# skill cites moves. Behind the flag ``pyforge.steward.machine_baseline`` setup also switches Claude Code's own commit and
# pull-request attribution off in the user's settings (a documented setting; the git hooks are its own ``hooks`` step) and
# reports what it does not install, folder trust above all, with the operator's step: setup never switches a security
# prompt off. With the flag off, ``--dry-run`` lists today's steps and the baseline does not run.


def _machine_baseline_steps(dest: Path, *, dry_run: bool) -> tuple[SetupStep, ...]:
    """The baseline as setup steps: one per write, then one that lists the guards setup does not install."""
    from .machine_baseline import install_baseline  # noqa: PLC0415 -- lazy: the flag may be off

    try:
        home = Path.home()
    except RuntimeError:
        return (SetupStep(name="machine-baseline", ok=True, detail="skipped — this process has no home folder"),)
    writes, remaining = install_baseline(dest, home, dry_run=dry_run)
    steps = [
        SetupStep(name=f"baseline-{write.harness}", ok=write.ok, detail=write.detail, remedy=write.remedy)
        for write in writes
    ]
    if remaining:
        listed = "\n       - ".join(remaining)
        steps.append(
            SetupStep(
                name="baseline-guards",
                ok=True,
                detail=f"{len(remaining)} guard(s) setup does not install; see `steward session check`\n       - {listed}",
            )
        )
    return tuple(steps) or (SetupStep(name="machine-baseline", ok=True, detail="nothing to install on this machine"),)


def _setup_dry_run(dest: Path, url: str | None, env: str, *, baseline: bool) -> tuple[SetupStep, ...]:
    """What ``setup`` would do, run as nothing: no clone, install or write, and the baseline's own dry run."""
    steps = [SetupStep(name="dry-run", ok=True, detail="nothing below is run or written")]
    steps.append(
        SetupStep(name="clone", ok=True, detail=f"would skip — {dest} exists")
        if dest.exists()
        else SetupStep(name="clone", ok=True, detail=f"would clone {url} into {dest}")
    )
    steps.append(SetupStep(name="pixi-install", ok=True, detail=f"would run pixi install -e {env}"))
    hooks = (
        "would run pre-commit install"
        if (dest / _PRE_COMMIT_CONFIG_RELATIVE_PATH).is_file()
        else f"would skip — no {_PRE_COMMIT_CONFIG_RELATIVE_PATH}"
    )
    steps.append(SetupStep(name="hooks", ok=True, detail=hooks))
    manifest = (
        f"would run {_MCP_MANIFEST_RELATIVE_PATH} --write-local"
        if (dest / _MCP_MANIFEST_RELATIVE_PATH).is_file()
        else f"would skip — no {_MCP_MANIFEST_RELATIVE_PATH}"
    )
    steps.append(SetupStep(name="mcp-config", ok=True, detail=manifest))
    if baseline and dest.is_dir():
        steps.extend(_machine_baseline_steps(dest, dry_run=True))
    return tuple(steps)


def _setup_with_baseline(dest: Path, url: str | None, env: str, dry_run: bool) -> tuple[SetupStep, ...]:
    """``setup_steps``, then the machine baseline while its flag is on; under ``dry_run`` nothing runs at all."""
    from .machine_baseline import baseline_enabled  # noqa: PLC0415 -- lazy: the flag may be off

    on = baseline_enabled()
    if dry_run:
        return _setup_dry_run(dest, url, env, baseline=on)
    steps = setup_steps(dest=dest, url=url, env=env)
    return (*steps, *_machine_baseline_steps(dest, dry_run=False)) if on and dest.is_dir() else steps
