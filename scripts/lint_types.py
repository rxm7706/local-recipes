#!/usr/bin/env python3
"""The ten ``pyforge-*`` and nine ``django-*`` portal packages' ruff gate, plus
``pyforge-*`` mypy (steward Story 66.1 / 93.1, ``spec-pyforge-steward`` CAP-153), and
``src/platform``'s ruff gate (steward Story 153.1).

    python scripts/lint_types.py ruff            # ruff check   src + tests, per package
    python scripts/lint_types.py ruff-format     # ruff format --check
    python scripts/lint_types.py ruff-format --fix
    python scripts/lint_types.py mypy            # mypy -p pyforge.<station>, cwd = the package,
                                                 # one cache per environment

Why a runner and not three shell lines: each package carries its OWN
``[tool.ruff]`` / ``[tool.mypy]`` in its ``pyproject.toml`` (py314 targets for
``pyforge-*``; ``py314`` for ``django-*``; mypy strict for ``pyforge-core``; the
2026-09-20 mypy baseline disabled per module, per error code -- never
``ignore_errors``), and ruff/mypy only read the config nearest the files they
are given when run from inside that package. The CI lane
(``.github/workflows/lint-types.yml``) and the ``pr-preflight`` leg call the
pixi tasks that call this script verbatim, so local and runner cannot diverge.

Each environment keeps its own mypy cache (steward Story 106.1, ``spec-pyforge-steward``
CAP-159). ``pr-preflight`` runs the ``mypy`` task in ``pyforge-guild`` and in
``pyforge-foundry-full`` at the same time (atlas Story 31.1), and CI's ``lint-types`` job
runs both in one checkout. The two environments resolve third-party imports differently,
so with mypy's default ``.mypy_cache`` each run rewrote the other's entries. The ``mypy``
verb passes ``--cache-dir <package>/.mypy_cache/<environment>``: the environment is
``PIXI_ENVIRONMENT_NAME``, else the basename of ``CONDA_PREFIX``, else of ``sys.prefix``.
The path stays under ``.mypy_cache/``, which ``.gitignore`` and the tree walkers already
skip. A command-line ``--cache-dir`` outranks ``MYPY_CACHE_DIR`` and the config file, so
neither can put two environments back on one cache. Every line printed while the tools run
is flushed first, so in a piped log (CI, the preflight) it sits beside the tool output it
describes rather than after all of it.

Django packages not yet clean for a verb are listed in ``NOT_YET_CLEAN``; that
map only shrinks as each station's fix story lands (Story 93.1).

The ruff verbs also cover the repository's own scripts in ``_bmad/scripts/`` (steward Story 93.2): every
``*.py`` there that the BMAD installer's ``_bmad/_config/files-manifest.csv`` does not list, today the TEA
generator ``bmad_tea_playwright.py``. The installer's own scripts are left alone: an upgrade rewrites them to the
hashes the manifest records. They are checked with ``pyforge-marshal``'s ``[tool.ruff]``, the rules all ten
``pyforge-*`` packages share; the TEA generator's tests live in that package. A manifest that cannot be read is a
could-not-run (2), never a silent skip.

The ruff verbs also cover ``src/platform`` (steward Story 153.1, CAP-153 amended 2026-11-29). They run
Platform CI's own two steps, ``ruff check .`` and ``ruff format --check .``, from inside ``src/platform``, so ruff reads
that tree's own ``[tool.ruff]`` (ruff's 88-column default, its rule set and per-file ignores), never the pyforge
packages' rules. A ``src/platform/pyproject.toml`` with no ``[tool.ruff]`` table is a could-not-run (2): ruff would
otherwise walk up to another configuration. Nothing here imports ``src/platform``. Its mypy, Django system checks and
policy suite stay with Platform CI (``.github/workflows/platform-ci.yml``, the ``checks`` job) and its local twin
(``platform-ci-local-test``, a ``pr-preflight`` lane): their stubs live in the platform environments.

EXIT  0 clean · 1 findings (the tool's own non-zero) · 2 could-not-run
"""
from __future__ import annotations

import argparse
import csv
import os
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Mapping
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGES_DIR = ROOT / "src" / "shared" / "packages"
#: Steward Story 93.2: the repository's own scripts beside the BMAD installer's, and the manifest that names the
#: installer's; the TEA generator's package holds the [tool.ruff] they are checked with.
BMAD_DIR = ROOT / "_bmad"
BMAD_MANIFEST = BMAD_DIR / "_config" / "files-manifest.csv"
BMAD_SCRIPTS_LABEL = "_bmad/scripts"
BMAD_SCRIPTS_RUFF_CONFIG = PACKAGES_DIR / "pyforge-marshal" / "pyproject.toml"

#: Steward Story 153.1: the platform tree the ruff verbs also check, from inside it, with its own [tool.ruff].
PLATFORM_DIR = ROOT / "src" / "platform"
PLATFORM_LABEL = "src/platform"

# Seeded from measurement on Story 93.1's base (2026-10-11). Only shrinks — each
# station's fix story removes its own entry; never re-add a package or verb.
NOT_YET_CLEAN_CEILING: dict[str, frozenset[str]] = {}

# Live map — only shrinks; fix stories remove entries here and in NOT_YET_CLEAN_CEILING together.
NOT_YET_CLEAN: dict[str, frozenset[str]] = {
    name: frozenset(verbs) for name, verbs in NOT_YET_CLEAN_CEILING.items()
}

RUFF_VERBS = frozenset({"ruff", "ruff-format"})


def _packages_dir(packages_dir: Path | None) -> Path:
    return PACKAGES_DIR if packages_dir is None else packages_dir


def pyforge_packages(packages_dir: Path | None = None) -> list[Path]:
    root = _packages_dir(packages_dir)
    return sorted(p for p in root.glob("pyforge-*") if (p / "pyproject.toml").is_file())


def django_packages(packages_dir: Path | None = None) -> list[Path]:
    root = _packages_dir(packages_dir)
    return sorted(p for p in root.glob("django-*") if (p / "pyproject.toml").is_file())


def packages() -> list[Path]:
    """Backward-compatible alias: the ten ``pyforge-*`` packages only."""
    return pyforge_packages()


def mypy_cache_env(environ: Mapping[str, str] | None = None) -> str:
    """The environment a mypy run's cache is keyed on (Story 106.1).

    ``PIXI_ENVIRONMENT_NAME`` (``pixi run -e <env>`` sets it, over any inherited value), else
    the basename of ``CONDA_PREFIX``, else the basename of ``sys.prefix``.
    """
    env = os.environ if environ is None else environ
    name = env.get("PIXI_ENVIRONMENT_NAME", "").strip()
    if not name:
        name = Path(env.get("CONDA_PREFIX", "").strip()).name
    return name or Path(sys.prefix).name


def mypy_cache_dir(pkg: Path, environ: Mapping[str, str] | None = None) -> Path:
    """``<package>/.mypy_cache/<environment>``: one mypy cache per package per environment."""
    return pkg / ".mypy_cache" / mypy_cache_env(environ)


def bmad_scripts(bmad_dir: Path | None = None) -> list[Path]:
    """The repository's own ``*.py`` files in ``_bmad/scripts/``: those the installer's manifest does not list.

    Raises ``OSError`` or ``KeyError`` when the manifest cannot be read, so the caller reports could-not-run.
    """
    root = BMAD_DIR if bmad_dir is None else bmad_dir
    with (root / "_config" / "files-manifest.csv").open(encoding="utf-8", newline="") as handle:
        installer = {row["path"] for row in csv.DictReader(handle)}
    return sorted(p for p in (root / "scripts").glob("*.py") if p.relative_to(root).as_posix() not in installer)


def has_ruff_table(pkg: Path) -> bool:
    data = tomllib.loads((pkg / "pyproject.toml").read_text(encoding="utf-8"))
    return "ruff" in data.get("tool", {})


def platform_ruff_argv(verb: str, *, fix: bool = False) -> list[str]:
    """Platform CI's own ruff step for ``verb`` (the ``checks`` job's ``ruff check .`` / ``ruff format --check .``)."""
    if verb == "ruff":
        return ["ruff", "check", "."]
    return ["ruff", "format", *([] if fix else ["--check"]), "."]


def platform_problem(platform_dir: Path | None = None) -> str | None:
    """Why the platform leg cannot run, or ``None``: its ``pyproject.toml`` must exist and carry ``[tool.ruff]``."""
    root = PLATFORM_DIR if platform_dir is None else platform_dir
    pyproject = root / "pyproject.toml"
    try:
        if has_ruff_table(root):
            return None
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return f"cannot read {pyproject}: {exc}"
    return f"{pyproject} carries no [tool.ruff] table"


def run_platform(verb: str, *, fix: bool = False, platform_dir: Path | None = None) -> int:
    """Run Platform CI's ruff step for ``verb`` with ``src/platform`` (or ``platform_dir``) as the working directory,
    so ruff reads that tree's own configuration. Returns ruff's exit code."""
    root = PLATFORM_DIR if platform_dir is None else platform_dir
    return _run(platform_ruff_argv(verb, fix=fix), cwd=root)


def _validate_not_yet_clean(django: list[Path]) -> str | None:
    live = {p.name for p in django}
    for name, verbs in NOT_YET_CLEAN.items():
        if not name.startswith("django-"):
            return f"NOT_YET_CLEAN entry `{name}` is not a django-* package name"
        if name.startswith("pyforge-"):
            return f"NOT_YET_CLEAN entry `{name}` must not name a pyforge-* package"
        if name not in live:
            return f"NOT_YET_CLEAN entry `{name}` is not a live django-* package under {PACKAGES_DIR}"
        for verb in verbs:
            if verb not in RUFF_VERBS:
                return f"NOT_YET_CLEAN entry `{name}` names unknown verb `{verb}`"
    return None


def _run(argv: list[str], *, cwd: Path) -> int:
    proc = subprocess.run(argv, check=False, cwd=cwd)
    return proc.returncode


def _listed_for(pkg_name: str, verb: str) -> bool:
    return verb in NOT_YET_CLEAN.get(pkg_name, frozenset())


def _status_line(verb: str, pkg_name: str, rc: int, *, missing_table: bool = False) -> str:
    listed = _listed_for(pkg_name, verb)
    if missing_table:
        detail = "missing [tool.ruff] table"
    elif listed and rc == 0:
        detail = "clean — remove NOT_YET_CLEAN entry"
    elif listed and rc == 1:
        detail = "not yet clean (listed)"
    elif rc == 0:
        detail = "ok"
    else:
        detail = f"exit {rc}"
    return f"[lint-types] {verb:<11} {pkg_name:<20} {detail}"


def _record_worst(worst: int, pkg_name: str, verb: str, rc: int, *, missing_table: bool = False) -> int:
    if missing_table:
        return max(worst, 1)
    listed = _listed_for(pkg_name, verb)
    if listed:
        if rc == 0:
            return max(worst, 1)
        if rc == 1 or missing_table:
            return worst
        return max(worst, 1)
    if rc != 0 or missing_table:
        return max(worst, 1)
    return worst


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("verb", choices=["ruff", "ruff-format", "mypy"])
    parser.add_argument("--fix", action="store_true", help="ruff-format only: rewrite in place")
    args = parser.parse_args(argv)

    tool = "ruff" if args.verb.startswith("ruff") else "mypy"
    if shutil.which(tool) is None:
        print(f"[lint-types] could-not-run -- `{tool}` is not on PATH (run from `-e pyforge-guild`)")
        return 2

    pyforge = pyforge_packages()
    if len(pyforge) < 10:
        print(f"[lint-types] could-not-run -- expected ten pyforge-* packages under {PACKAGES_DIR}, found {len(pyforge)}")
        return 2

    if args.verb in RUFF_VERBS:
        django = django_packages()
        if len(django) < 9:
            print(f"[lint-types] could-not-run -- expected nine django-* packages under {PACKAGES_DIR}, found {len(django)}")
            return 2
        err = _validate_not_yet_clean(django)
        if err:
            print(f"[lint-types] could-not-run -- {err}")
            return 2
        err = platform_problem()
        if err:
            print(f"[lint-types] could-not-run -- {err}")
            return 2
        pkgs = sorted(pyforge + django, key=lambda p: p.name)
    else:
        pkgs = pyforge

    if args.verb == "mypy":
        print(f"[lint-types] mypy cache  <package>/.mypy_cache/{mypy_cache_env()}/", flush=True)

    worst = 0
    for pkg in pkgs:
        pkg_name = pkg.name
        trees = [d for d in ("src", "tests") if (pkg / d).is_dir()]
        is_django = pkg_name.startswith("django-")

        if args.verb in RUFF_VERBS and is_django and not has_ruff_table(pkg):
            print(_status_line(args.verb, pkg_name, 1, missing_table=True), flush=True)
            worst = _record_worst(worst, pkg_name, args.verb, 1, missing_table=True)
            continue

        if args.verb == "ruff-format" and args.fix and _listed_for(pkg_name, "ruff-format"):
            print(f"[lint-types] ruff-format {pkg_name:<20} skipped (listed for ruff-format)", flush=True)
            continue

        if args.verb == "ruff":
            rc = _run(["ruff", "check", *trees], cwd=pkg)
        elif args.verb == "ruff-format":
            rc = _run(["ruff", "format", *([] if args.fix else ["--check"]), *trees], cwd=pkg)
        else:
            import_name = next(
                d.name for d in (pkg / "src" / "pyforge").iterdir() if d.is_dir() and not d.name.startswith("_")
            )
            rc = _run(
                ["mypy", "--cache-dir", str(mypy_cache_dir(pkg)), "-p", f"pyforge.{import_name}"],
                cwd=pkg,
            )

        print(_status_line(args.verb, pkg_name, rc), flush=True)
        worst = _record_worst(worst, pkg_name, args.verb, rc)

    if args.verb in RUFF_VERBS:
        # Steward Story 93.2: the repository's own scripts in _bmad/scripts/, with the shared pyforge-* rules.
        try:
            scripts = bmad_scripts()
        except (OSError, KeyError) as exc:
            print(f"[lint-types] could-not-run -- cannot read {BMAD_MANIFEST.relative_to(ROOT)}: {exc}")
            return 2
        if scripts:
            files = [str(p.relative_to(ROOT)) for p in scripts]
            config = ["--config", str(BMAD_SCRIPTS_RUFF_CONFIG)]
            if args.verb == "ruff":
                rc = _run(["ruff", "check", *config, *files], cwd=ROOT)
            else:
                rc = _run(["ruff", "format", *config, *([] if args.fix else ["--check"]), *files], cwd=ROOT)
            print(_status_line(args.verb, BMAD_SCRIPTS_LABEL, rc), flush=True)
            worst = _record_worst(worst, BMAD_SCRIPTS_LABEL, args.verb, rc)
        # Steward Story 153.1: src/platform, with its own [tool.ruff], as Platform CI's `checks` job runs it.
        rc = run_platform(args.verb, fix=args.fix)
        print(_status_line(args.verb, PLATFORM_LABEL, rc), flush=True)
        worst = _record_worst(worst, PLATFORM_LABEL, args.verb, rc)
    return worst


if __name__ == "__main__":
    sys.exit(main())
