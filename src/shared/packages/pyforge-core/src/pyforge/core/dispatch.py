"""pyforge.core.dispatch -- unified ``pyforge <station> <noun> <verb>``
front door (Story 22.1, FR-13, canopy AD-14).

Dispatch only: map the station token to that distribution's primary console
script and forward the remaining argv through ``PosixProcess``. Station
duty logic stays in the station packages.

The child is the station's own CLI, so it runs as that CLI would (steward Story
133.4): it inherits this process's stdin, stdout and stderr, and its script is
the one beside the running interpreter when there is one, before ``PATH``.

A roster station that is not installed here runs in its own environment when
that environment is installed in the same pixi workspace (marshal Story 71.2,
CORE-CAP-18): ``pixi run --as-is`` changes no environment and no lock, ``-x``
runs the ``pyforge`` executable and never a pixi task of that name, and the
child's exit code is the front door's. Otherwise the refusal of CORE-CAP-11.
"""

from __future__ import annotations

import os
import shutil
import sys
import tomllib
from collections.abc import Mapping, Sequence
from importlib.metadata import PackageNotFoundError, distribution, distributions
from pathlib import Path

from pyforge.core import roster
from pyforge.core.errors import PyforgeError
from pyforge.core.flags import UnknownEnvironmentError, kill_switch_on
from pyforge.core.process import PosixProcess, ProcessError, ProcessPort

EXIT_USAGE = 2
EXIT_NOT_FOUND = 127

SKIP_DISTRIBUTIONS = frozenset({"pyforge-core", "pyforge-testing-kit"})

# Stations whose CLI cannot be AST-introspected. Values are tracked story
# spec stems under each owning station's planning-artifacts/specs/. A station
# with neither verbs nor an entry here is a silent skip -- CI must fail.
PREPARATORY_UNINTROSPECTABLE: dict[str, str] = {
    # Atlas story 24.3 (ledger key 24-3-…); was mistyped as 25-3 and broke
    # pip-install's parity-matrix gate when the prep-spec path 404'd.
    "atlas": "spec-24-3-atlas-s-mcp-tools-pass-the-cli-tool-parity-gate",
}

# Bare-noun aliases (marshal Story 46.1, MARSHL-CAP-192): a
# token that is NOT a station but names a noun one station owns. The noun is
# forwarded, not consumed, so ``pyforge context bootstrap`` runs
# ``marshal context bootstrap``. Consulted only after the token failed to
# resolve as a real station -- a station of the same name always wins.
NOUN_ALIASES: dict[str, str] = {
    "context": "marshal",
}


# marshal Story 110.1 (FTFLAG-CAP-7): the kill switch for CAP-11, spelled literally.
FRONT_DOOR_ENVIRONMENT_FLAG_KEY = "pyforge.marshal.front_door_environment"

# marshal Story 71.2 (CORE-CAP-18): the kill switch for the re-run, spelled literally.
FRONT_DOOR_RERUN_FLAG_KEY = "pyforge.marshal.front_door_rerun"

#: Set on a re-run's child, whose own front door then refuses instead of re-running again.
RERUN_GUARD_ENV = "PYFORGE_FRONT_DOOR_RERUN"


class DispatchError(PyforgeError):
    """Unknown station token or missing primary console script."""


class NotInstalledError(DispatchError):
    """A roster station that is not installed in this environment (CORE-CAP-11)."""

    def __init__(self, station: str) -> None:
        super().__init__(_not_installed_message(station))
        self.station = station


def station_token_from_dist_name(dist_name: str) -> str:
    name = dist_name.lower()
    if name.startswith("pyforge-"):
        return name[len("pyforge-") :]
    return name


def primary_console_script(dist_name: str, scripts: Mapping[str, str]) -> str | None:
    """Pick the station console script, never a sibling ``*-mcp`` extra."""
    token = station_token_from_dist_name(dist_name)
    if token in scripts:
        return token
    if dist_name in scripts:
        return dist_name
    for name in sorted(scripts):
        if not name.endswith("-mcp"):
            return name
    return None


def scripts_from_pyproject(path: Path) -> dict[str, str]:
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    project = data.get("project") or {}
    raw = project.get("scripts") or {}
    return {str(k): str(v) for k, v in raw.items()}


def script_map_from_packages_root(packages_root: Path) -> dict[str, str]:
    """Build station-token → primary script from sibling ``pyproject.toml``."""
    mapping: dict[str, str] = {}
    for child in sorted(packages_root.iterdir()):
        if not child.is_dir() or not child.name.startswith("pyforge-"):
            continue
        if child.name in SKIP_DISTRIBUTIONS:
            continue
        pyproject = child / "pyproject.toml"
        if not pyproject.is_file():
            continue
        scripts = scripts_from_pyproject(pyproject)
        primary = primary_console_script(child.name, scripts)
        if primary is None:
            continue
        mapping[station_token_from_dist_name(child.name)] = primary
    return mapping


def script_map_from_installed() -> dict[str, str]:
    mapping: dict[str, str] = {}
    for dist in distributions():
        name = (dist.metadata["Name"] or "").lower()
        if not name.startswith("pyforge-") or name in SKIP_DISTRIBUTIONS:
            continue
        scripts = {ep.name: ep.value for ep in dist.entry_points if ep.group == "console_scripts"}
        primary = primary_console_script(name, scripts)
        if primary is None:
            continue
        mapping[station_token_from_dist_name(name)] = primary
    return mapping


def _missing_roster_stations(mapping: Mapping[str, str]) -> list[str]:
    return [name for name in roster.STATIONS if name not in mapping]


def _not_installed_message(station: str) -> str:
    env = roster.long_form(station)
    return (
        f"station {station!r} is not installed in this environment; "
        f"it runs in -e {env}: pixi run -e {env} pyforge {station} <noun> <verb>"
    )


def _not_installed_help_suffix(mapping: Mapping[str, str]) -> str:
    missing = _missing_roster_stations(mapping)
    if not missing:
        return ""
    parts = [f"{name} (-e {roster.long_form(name)})" for name in sorted(missing)]
    return f"\nnot installed here: {', '.join(parts)}"


def resolve_script_map(
    script_map: Mapping[str, str] | None = None,
    *,
    packages_root: Path | None = None,
) -> dict[str, str]:
    if script_map is not None:
        return dict(script_map)
    if packages_root is not None:
        return script_map_from_packages_root(packages_root)
    installed = script_map_from_installed()
    if installed:
        return installed
    # Editable/source checkouts may not expose sibling dists; fall back to
    # the packages tree next to this leaf so local `pyforge` still maps.
    # The tree lists every station, so only one whose script sits beside
    # the running interpreter is installed here (marshal bug 71.3).
    inferred = Path(__file__).resolve().parents[4]
    if inferred.name == "packages":
        tree = script_map_from_packages_root(inferred)
        return {station: script for station, script in tree.items() if _carried_here(script)}
    return {}


def dispatch_argv(
    argv: Sequence[str],
    *,
    script_map: Mapping[str, str] | None = None,
    packages_root: Path | None = None,
) -> list[str]:
    """Translate ``pyforge <station> <rest…>`` into ``<script> <rest…>``."""
    mapping = resolve_script_map(script_map, packages_root=packages_root)
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        known = ", ".join(sorted(mapping)) or "(none installed)"
        suffix = _not_installed_help_suffix(mapping)
        raise DispatchError(f"usage: pyforge <station> <noun> <verb> [args...]\nstations: {known}{suffix}")
    station = argv[1]
    if station.startswith("-"):
        raise DispatchError(f"unknown option {station!r}; usage: pyforge <station> <noun> <verb>")
    primary = _resolve_primary(station, mapping)
    if primary is not None:
        return [primary, *list(argv[2:])]
    owner = NOUN_ALIASES.get(station)
    if owner is not None:
        aliased = _resolve_primary(owner, mapping)
        if aliased is not None:
            return [aliased, *list(argv[1:])]
    # marshal Story 110.1 (FTFLAG-CAP-7; CORE-CAP-11): the kill switch for
    # the environment-naming refusal. OFF reads an uninstalled roster station as unknown, as before CAP-11.
    if station in roster.STATIONS and kill_switch_on(FRONT_DOOR_ENVIRONMENT_FLAG_KEY):
        raise NotInstalledError(station)
    known = ", ".join(sorted(mapping)) or "(none installed)"
    raise DispatchError(f"unknown station {station!r}; known: {known}")


def _resolve_primary(station: str, mapping: Mapping[str, str]) -> str | None:
    """The station's primary console script, or ``None`` when it is unknown."""
    primary = mapping.get(station)
    if primary is not None:
        return primary
    # Installed metadata can miss a checkout-only station; try the named dist
    # before declaring unknown.
    try:
        dist = distribution(f"pyforge-{station}")
    except PackageNotFoundError:
        return None
    scripts = {ep.name: ep.value for ep in dist.entry_points if ep.group == "console_scripts"}
    return primary_console_script(f"pyforge-{station}", scripts)


def _beside_interpreter(script: str) -> str:
    """``script`` as the file of that name beside the running interpreter, when there is one.

    A bare name resolves off ``PATH``, which finds nothing when the environment is not activated and can find
    another environment's script of the same name. A name that already carries a directory is left alone.
    """
    if not sys.executable or Path(script).name != script:
        return script
    candidate = Path(sys.executable).parent / script
    return str(candidate) if candidate.is_file() else script


def _carried_here(script: str) -> bool:
    """True when the console script ``script`` is a file beside the running interpreter."""
    return _beside_interpreter(script) != script


def rerun_argv(station: str, rest: Sequence[str], environ: Mapping[str, str] | None = None) -> list[str] | None:
    """``pixi run --as-is -x … -e <env> pyforge <station> <rest…>``, or ``None`` when the station cannot run there.

    It runs there only inside a pixi workspace (the variables ``pixi run`` sets in ``environ``, default
    ``os.environ``), only when the station's environment is already installed in it, and only when this process is not
    itself a re-run.
    """
    env_vars = os.environ if environ is None else environ
    if env_vars.get(RERUN_GUARD_ENV):
        return None
    root = env_vars.get("PIXI_WORKSPACE_ROOT") or env_vars.get("PIXI_PROJECT_ROOT")
    manifest = env_vars.get("PIXI_WORKSPACE_MANIFEST") or env_vars.get("PIXI_PROJECT_MANIFEST")
    if not root or not manifest or not Path(manifest).is_file():
        return None
    env = roster.long_form(station)
    if not (Path(root) / ".pixi" / "envs" / env / "conda-meta").is_dir():
        return None
    pixi = env_vars.get("PIXI_EXE") or shutil.which("pixi", path=env_vars.get("PATH"))
    if not pixi:
        return None
    return [pixi, "run", "--as-is", "-x", "--manifest-path", manifest, "-e", env, "pyforge", station, *rest]


def main(
    argv: Sequence[str] | None = None,
    *,
    process: ProcessPort | None = None,
    script_map: Mapping[str, str] | None = None,
    packages_root: Path | None = None,
    cwd: Path | None = None,
    environ: Mapping[str, str] | None = None,
) -> int:
    args = list(sys.argv if argv is None else argv)
    workdir = cwd if cwd is not None else Path.cwd()
    child_env: dict[str, str] | None = None
    try:
        child = dispatch_argv(args, script_map=script_map, packages_root=packages_root)
    except NotInstalledError as exc:
        rerun = rerun_argv(exc.station, args[2:], environ) if kill_switch_on(FRONT_DOOR_RERUN_FLAG_KEY) else None
        if rerun is None:
            print(str(exc), file=sys.stderr)
            return EXIT_USAGE
        print(
            f"pyforge: {exc.station} is not installed here; running it in -e {roster.long_form(exc.station)}",
            file=sys.stderr,
        )
        child = rerun
        child_env = {**(os.environ if environ is None else environ), RERUN_GUARD_ENV: "1"}
    except DispatchError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_USAGE
    except UnknownEnvironmentError as exc:
        # A bad PYFORGE_ENVIRONMENT, met reading the front-door kill switch: one line, never a traceback.
        print(str(exc), file=sys.stderr)
        return EXIT_USAGE
    if child_env is None:
        child[0] = _beside_interpreter(child[0])
    try:
        if process is None:
            # The child's output is not captured: flush ours first so the two stay in order.
            sys.stdout.flush()
            sys.stderr.flush()
            result = PosixProcess().run(child, cwd=workdir, inherit_stdio=True, env=child_env)
        else:
            result = process.run(child, cwd=workdir)
    except ProcessError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_NOT_FOUND
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
