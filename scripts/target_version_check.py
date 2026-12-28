#!/usr/bin/env python3
"""Every lint/type target and ``requires-python`` floor matches the interpreter
``pixi.toml`` pins -- the registry shape of ``pixi-version-check`` applied to
ruff / mypy targets and project floors (steward Story 66.1 / 93.1 / 95.1 / 124.3 / 148.1 / 148.3,
STEWRD-CAP-153).

Reads the estate Python ``pixi.toml`` declares, ``[feature.interpreter.dependencies] python = "X.Y.Z.*"`` (steward
Story 148.1), then holds every copy of it:

- ``pixi.toml`` itself: no other feature and no ``[dependencies]`` names ``python``, except the operator lab's
  ``lab-interpreter`` feature, and every environment other than ``local-recipes`` lists the ``interpreter`` feature
  (Story 148.1). ``local-recipes`` lists ``lab-interpreter`` when that feature is declared, so the lab can stay on
  its own Python while the estate moves;
- ``pixi.lock``: every estate environment, on every platform, resolves exactly ``X.Y.Z`` (Story 148.1), and so do its
  ``libpython``, ``cpython`` and ``python-gil`` and the host environment pixi-build solves for each station package
  (Story 149.1). ``local-recipes`` locks the lab Python when ``lab-interpreter`` is declared;
- ``.github/workflows`` and ``.github/actions``: Python is set up only through ``./.github/actions/setup-estate-python``,
  which reads the declaration, never by another ``actions/setup-python`` step; and no step starts a ``python``
  command before its job has an interpreter from that action, an activated pixi environment or a container
  (Story 148.3). The recipe lanes' ``setup-miniconda`` ``python-version`` is the Python a recipe is built for, a
  per-build choice, and is not the estate's;

- ten ``src/shared/packages/pyforge-*/pyproject.toml``: ``[tool.ruff]
  target-version``, ``[tool.mypy] python_version``, and ``[project]
  requires-python`` lower bound;
- nine ``src/shared/packages/django-*/pyproject.toml``: ``[tool.ruff]
  target-version`` and ``requires-python`` lower bound (no mypy required);
- ``src/platform/pyproject.toml``: ``[tool.ruff] target-version`` and
  ``[tool.mypy] python_version`` (no ``[project]`` table);
Then, against the declared ``X.Y`` (the minor version):

- every ``src/shared/packages/pyforge-*/pixi.toml``: ``[package.host-dependencies] python`` is exactly
  ``X.Y.Z.*`` (Story 149.1), and the ``python`` lower bound
  of ``[package.host-dependencies]`` and of ``[package.run-dependencies]`` (the
  floor ``pixi-build-python`` builds and installs each package against; Story
  124.3, decision D6). A drift names the file.

And the platform's other two runtimes, the same way (Stories 149.2 and 149.3): ``[feature.node.dependencies]
nodejs = "X.Y.Z.*"`` is the estate nodejs declaration, every environment that locks nodejs lists the ``node``
feature (or, for ``local-recipes``, ``lab-node`` when that feature is declared) and locks that version,
``docs-site/.nvmrc`` and ``docs-site/package.json``'s ``engines.node`` name the estate nodejs,
and no workflow uses ``actions/setup-node``; every environment that locks pixi locks the ``requires-pixi``
version, the one ``pixi-version-check`` holds every pin site to.

Expected values are derived from the pin, never hard-coded here.

EXIT  0 clean · 1 drift · 2 could-not-run
"""
from __future__ import annotations

# Registry declaration -- see scripts/detectors.py. Tracked files only.
DETECTOR = {"scope": "repo"}

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGES_DIR = ROOT / "src" / "shared" / "packages"
PLATFORM_PYPROJECT = ROOT / "src" / "platform" / "pyproject.toml"
_PY_RE = re.compile(r"(\d+)\.(\d+)")
_REQ_RE = re.compile(r">=?(\d+)\.(\d+)")


INTERPRETER_FEATURE = "interpreter"
NODE_FEATURE = "node"
LAB_ENV = "local-recipes"
LAB_INTERPRETER_FEATURE = "lab-interpreter"
LAB_NODE_FEATURE = "lab-node"
_REQUIRES_PIXI_RE = re.compile(r"^>=(\d+\.\d+\.\d+)$")
ESTATE_PYTHON_ACTION = "./.github/actions/setup-estate-python"
_DECLARED_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)\.\*$")
_LOCK_ENV_RE = re.compile(r"^  ([A-Za-z0-9_-]+):$")
_LOCK_PLATFORM_RE = re.compile(r"^      ([A-Za-z0-9_-]+):$")
_LOCK_PYTHON_RE = re.compile(r"/python-(\d+\.\d+\.\d+)-[^/]*\.(?:conda|tar\.bz2)$")
_LOCK_FAMILY_RE = re.compile(r"/(libpython|cpython|python-gil)-(\d+\.\d+\.\d+)-[^/]*\.(?:conda|tar\.bz2)$")
_LOCK_SOURCE_RE = re.compile(r"^- conda_source: (\S+)")
_JOB_RE = re.compile(r"^  ([A-Za-z0-9_-]+):\s*$")
_RUNS_PYTHON_RE = re.compile(r"^(?:python3?)(?:\s|$)")


def _env_features(body: object) -> list[str]:
    if isinstance(body, list):
        return body
    if isinstance(body, dict):
        features = body.get("features", [])
        return features if isinstance(features, list) else []
    return []


def _declared_python_in(data: dict, feature_name: str) -> str | None:
    feature = data.get("feature", {}).get(feature_name, {})
    spec = _python_spec(feature.get("dependencies") if isinstance(feature, dict) else None)
    m = _DECLARED_RE.match(spec or "")
    return ".".join(m.groups()) if m else None


def declared_python(data: dict) -> str | None:
    """``X.Y.Z`` from ``[feature.interpreter.dependencies] python = "X.Y.Z.*"``, or ``None``."""
    return _declared_python_in(data, INTERPRETER_FEATURE)


def declared_lab_python(data: dict) -> str | None:
    """``X.Y.Z`` from the lab interpreter, when that feature is declared."""
    return _declared_python_in(data, LAB_INTERPRETER_FEATURE)


def expected_python(data: dict, env: str, estate: str) -> str:
    lab = declared_lab_python(data)
    if env == LAB_ENV and lab:
        return lab
    return estate


def interpreter_minor() -> tuple[int, int] | None:
    data = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    version = declared_python(data)
    if version is None:
        return None
    major, minor, _ = version.split(".")
    return int(major), int(minor)


def _want_targets(minor: tuple[int, int]) -> tuple[str, str]:
    return f"py{minor[0]}{minor[1]}", f"{minor[0]}.{minor[1]}"


def _requires_python_floor(data: dict, minor: tuple[int, int]) -> list[str]:
    project = data.get("project")
    if not isinstance(project, dict):
        return []
    req = project.get("requires-python")
    want_floor = f">={minor[0]}.{minor[1]}"
    if req is None:
        return ["missing [project] requires-python"]
    req_s = str(req)
    m = _REQ_RE.search(req_s)
    if not m:
        return [f"[project] requires-python = {req_s!r} has no parseable lower bound"]
    got = (int(m.group(1)), int(m.group(2)))
    if got != minor:
        return [f"[project] requires-python = {req_s!r}, interpreter floor is {want_floor}"]
    return []


def findings_for_pyforge(pyproject: Path, minor: tuple[int, int]) -> list[str]:
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    tool = data.get("tool", {})
    out: list[str] = []
    want_ruff, want_mypy = _want_targets(minor)
    ruff = tool.get("ruff")
    if not isinstance(ruff, dict):
        out.append("no [tool.ruff] section")
    elif ruff.get("target-version") != want_ruff:
        out.append(f"[tool.ruff] target-version = {ruff.get('target-version')!r}, interpreter is {want_ruff}")
    mypy = tool.get("mypy")
    if not isinstance(mypy, dict):
        out.append("no [tool.mypy] section")
    elif str(mypy.get("python_version")) != want_mypy:
        out.append(f"[tool.mypy] python_version = {mypy.get('python_version')!r}, interpreter is {want_mypy}")
    out.extend(_requires_python_floor(data, minor))
    return out


def findings_for_django(pyproject: Path, minor: tuple[int, int]) -> list[str]:
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    tool = data.get("tool", {})
    out: list[str] = []
    want_ruff, _ = _want_targets(minor)
    ruff = tool.get("ruff")
    if not isinstance(ruff, dict):
        out.append("no [tool.ruff] section")
    elif ruff.get("target-version") != want_ruff:
        out.append(f"[tool.ruff] target-version = {ruff.get('target-version')!r}, interpreter is {want_ruff}")
    out.extend(_requires_python_floor(data, minor))
    return out


def _python_spec(table: object) -> str | None:
    """The ``python`` entry of a pixi dependency table, as a spec string (``None`` when absent)."""
    if not isinstance(table, dict) or "python" not in table:
        return None
    entry = table["python"]
    if isinstance(entry, dict):
        entry = entry.get("version")
    return None if entry is None else str(entry)


def findings_for_package_manifest(
    pixi_toml: Path, minor: tuple[int, int], version: str | None = None
) -> list[str]:
    """A package ``pixi.toml``'s host and run ``python`` against the interpreter: the run floor is its minor
    version (Story 124.3), and the build host runs exactly the declared version (Story 149.1)."""
    data = tomllib.loads(pixi_toml.read_text(encoding="utf-8"))
    package = data.get("package", {})
    want_floor = f">={minor[0]}.{minor[1]}"
    out: list[str] = []
    for table in ("host-dependencies", "run-dependencies"):
        spec = _python_spec(package.get(table) if isinstance(package, dict) else None)
        if spec is None:
            out.append(f"[package.{table}] has no python")
            continue
        if table == "host-dependencies" and version is not None:
            if spec != f"{version}.*":
                out.append(
                    f"[package.host-dependencies] python = {spec!r}; the build host runs the estate's "
                    f"{version}.* (pixi.toml's [feature.{INTERPRETER_FEATURE}.dependencies])"
                )
            continue
        m = _REQ_RE.search(spec)
        if not m:
            out.append(f"[package.{table}] python = {spec!r} has no parseable lower bound")
        elif (int(m.group(1)), int(m.group(2))) != minor:
            out.append(f"[package.{table}] python = {spec!r}, interpreter floor is {want_floor}")
    return out


def findings_for_platform(pyproject: Path, minor: tuple[int, int]) -> list[str]:
    data = tomllib.loads(pyproject.read_text(encoding="utf-8"))
    tool = data.get("tool", {})
    out: list[str] = []
    want_ruff, want_mypy = _want_targets(minor)
    ruff = tool.get("ruff")
    if not isinstance(ruff, dict):
        out.append("no [tool.ruff] section")
    elif ruff.get("target-version") != want_ruff:
        out.append(f"[tool.ruff] target-version = {ruff.get('target-version')!r}, interpreter is {want_ruff}")
    mypy = tool.get("mypy")
    if not isinstance(mypy, dict):
        out.append("no [tool.mypy] section")
    elif str(mypy.get("python_version")) != want_mypy:
        out.append(f"[tool.mypy] python_version = {mypy.get('python_version')!r}, interpreter is {want_mypy}")
    return out


# Backward-compatible alias for tests/scripts/test_lint_types_gate.py
findings_for = findings_for_pyforge


def _dependency_tables(name: str, table: dict) -> list[tuple[str, object]]:
    """A feature's (or the default feature's) dependency tables, its per-target ones included."""
    out: list[tuple[str, object]] = [(f"[{name}dependencies]", table.get("dependencies"))]
    targets = table.get("target")
    if isinstance(targets, dict):
        for target, body in targets.items():
            if isinstance(body, dict):
                out.append((f"[{name}target.{target}.dependencies]", body.get("dependencies")))
    return out


def findings_for_workspace(data: dict) -> list[str]:
    """``python`` is declared in the interpreter feature, and every estate environment takes it (Story 148.1)."""
    out: list[str] = []
    lab = declared_lab_python(data)
    allowed = {INTERPRETER_FEATURE}
    if LAB_INTERPRETER_FEATURE in data.get("feature", {}):
        allowed.add(LAB_INTERPRETER_FEATURE)
        if lab is None:
            out.append(
                f'pixi.toml has no python = "X.Y.Z.*" under [feature.{LAB_INTERPRETER_FEATURE}.dependencies]'
            )
    tables = _dependency_tables("", data)
    for feature, body in data.get("feature", {}).items():
        if feature not in allowed and isinstance(body, dict):
            tables.extend(_dependency_tables(f"feature.{feature}.", body))
    for label, table in tables:
        if _python_spec(table) is not None:
            extra = f" or [feature.{LAB_INTERPRETER_FEATURE}.dependencies]" if LAB_INTERPRETER_FEATURE in allowed else ""
            out.append(f"{label} declares python; only [feature.{INTERPRETER_FEATURE}.dependencies]{extra} may")
    for env, body in data.get("environments", {}).items():
        features = _env_features(body)
        if env == LAB_ENV and lab:
            if LAB_INTERPRETER_FEATURE not in features:
                out.append(f"environment {env!r} does not list the {LAB_INTERPRETER_FEATURE!r} feature")
            if INTERPRETER_FEATURE in features:
                out.append(f"environment {env!r} lists the {INTERPRETER_FEATURE!r} feature beside {LAB_INTERPRETER_FEATURE!r}")
            continue
        if INTERPRETER_FEATURE not in features:
            out.append(f"environment {env!r} does not list the {INTERPRETER_FEATURE!r} feature")
        if LAB_INTERPRETER_FEATURE in features:
            out.append(f"environment {env!r} lists the {LAB_INTERPRETER_FEATURE!r} feature")
    return out


def lock_pythons(lock_text: str) -> dict[tuple[str, str], str]:
    """``(environment, platform) -> python version`` from ``pixi.lock``'s environments section."""
    out: dict[tuple[str, str], str] = {}
    env = platform = None
    inside = False
    for line in lock_text.splitlines():
        if line.startswith("environments:"):
            inside = True
            continue
        if line.startswith("packages:"):
            break
        if not inside:
            continue
        if m := _LOCK_ENV_RE.match(line):
            env, platform = m.group(1), None
        elif m := _LOCK_PLATFORM_RE.match(line):
            platform = m.group(1)
        elif env and platform and (m := _LOCK_PYTHON_RE.search(line.strip())):
            out[(env, platform)] = m.group(1)
    return out


def findings_for_lock(
    lock_text: str, version: str, environments: list[str], data: dict | None = None
) -> list[str]:
    """Every environment resolves the declared python on every platform it locks (Story 148.1)."""
    workspace = data or {}
    resolved = lock_pythons(lock_text)
    out = []
    for (env, platform), got in sorted(resolved.items()):
        want = expected_python(workspace, env, version)
        if got != want:
            out.append(f"{env} on {platform} resolves python {got}, pixi.toml declares {want}")
    locked = {env for env, _ in resolved}
    out.extend(f"environment {env!r} has no python in pixi.lock" for env in environments if env not in locked)
    for (env, platform), package, got in lock_python_family(lock_text):
        want = expected_python(workspace, env, version)
        if got != want:
            feature = LAB_INTERPRETER_FEATURE if env == LAB_ENV and declared_lab_python(workspace) else INTERPRETER_FEATURE
            out.append(
                f"{env} on {platform} locks {package} {got}, not {want}: lock once with "
                f'{package} = "{want}.*" in [feature.{feature}.dependencies], then once without it'
            )
    for record, got in sorted(lock_build_hosts(lock_text).items()):
        if got != version:
            out.append(f"the build host of {record} runs python {got}, pixi.toml declares {version}")
    return out


def lock_python_family(lock_text: str) -> list[tuple[tuple[str, str], str, str]]:
    """``((environment, platform), package, version)`` for libpython, cpython and python-gil in the environments."""
    out: list[tuple[tuple[str, str], str, str]] = []
    env = platform = None
    inside = False
    for line in lock_text.splitlines():
        if line.startswith("environments:"):
            inside = True
            continue
        if line.startswith("packages:"):
            break
        if not inside:
            continue
        if m := _LOCK_ENV_RE.match(line):
            env, platform = m.group(1), None
        elif m := _LOCK_PLATFORM_RE.match(line):
            platform = m.group(1)
        elif env and platform and (m := _LOCK_FAMILY_RE.search(line.strip())):
            out.append(((env, platform), m.group(1), m.group(2)))
    return out


def lock_build_hosts(lock_text: str) -> dict[str, str]:
    """``station package build record -> python version`` of its host environment (pixi-build's source records)."""
    out: dict[str, str] = {}
    _, _, packages = lock_text.partition("\npackages:")
    record = None
    for line in packages.splitlines():
        if m := _LOCK_SOURCE_RE.match(line):
            record = m.group(1)
        elif line.startswith("- "):
            record = None
        elif record and (m := _LOCK_PYTHON_RE.search(line.strip())):
            out[record] = m.group(1)
    return out


def _steps(lines: list[str], start: int) -> list[list[str]]:
    """The step items of the ``steps:`` list that begins after ``lines[start]``."""
    steps: list[list[str]] = []
    item_indent = None
    for line in lines[start + 1 :]:
        if not line.strip() or line.lstrip().startswith("#"):
            if steps:
                steps[-1].append(line)
            continue
        indent = len(line) - len(line.lstrip())
        if item_indent is None and line.lstrip().startswith("- "):
            item_indent = indent
        if item_indent is None or indent < item_indent:
            break
        if indent == item_indent and line.lstrip().startswith("- "):
            steps.append([line])
        elif steps:
            steps[-1].append(line)
    return steps


def _run_lines(step: list[str]) -> list[str]:
    """The commands of a step's ``run:``, one per line, comments and blanks dropped."""
    text = [line.strip() for line in step]
    for i, line in enumerate(text):
        key = line.removeprefix("- ")
        if key.startswith("run:"):
            body = key[4:].strip()
            lines = text[i + 1 :] if body in ("|", ">", "|-", ">-", "") else [body]
            commands: list[str] = []
            continued = False
            for line in lines:
                if line and not line.startswith("#") and not continued:
                    commands.append(line)
                continued = line.endswith("\\")
            return commands
    return []


def _activating_actions(actions_dir: Path) -> set[str]:
    """Local composite actions that leave an interpreter on PATH for the steps after them."""
    out: set[str] = set()
    for action in sorted(actions_dir.glob("*/action.yml")):
        text = action.read_text(encoding="utf-8")
        if "activate-environment:" in text or "actions/setup-python@" in text:
            out.add(f"./.github/actions/{action.parent.name}")
    return out


def findings_for_workflow(path: Path, rel: str, activating: set[str]) -> list[str]:
    """Python in a workflow or action comes from the declaration (Story 148.3)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    for number, line in enumerate(lines, 1):
        stripped = line.strip().removeprefix("- ")
        if stripped.startswith("uses: actions/setup-node@"):
            out.append(
                f"{rel}:{number} sets nodejs up with actions/setup-node; the estate's nodejs comes from its pixi "
                f"environment ([feature.{NODE_FEATURE}.dependencies])"
            )
        if stripped.startswith("uses: actions/setup-python@"):
            out.append(f"{rel}:{number} sets Python up with actions/setup-python; use {ESTATE_PYTHON_ACTION}")
    if path.name == "action.yml":
        return out
    job = None
    container = False
    for index, line in enumerate(lines):
        if m := _JOB_RE.match(line):
            job, container = m.group(1), False
        elif job and line.startswith("    container:"):
            container = True
        elif job and line.strip() == "steps:":
            ready = container
            for step in _steps(lines, index):
                text = "\n".join(step)
                uses = [s.strip().removeprefix("- ").removeprefix("uses:").strip() for s in step
                        if s.strip().removeprefix("- ").startswith("uses:")]
                if any(u in activating or u == ESTATE_PYTHON_ACTION for u in uses) or (
                    any(u.startswith("prefix-dev/setup-pixi@") for u in uses) and "activate-environment:" in text
                ):
                    ready = True
                if ready or "docker " in text:
                    continue
                if any(_RUNS_PYTHON_RE.match(c) for c in _run_lines(step)):
                    out.append(f"{rel}: job {job!r} runs python before it sets up the estate's Python")
    return out


def _declared_node_in(data: dict, feature_name: str) -> str | None:
    feature = data.get("feature", {}).get(feature_name, {})
    deps = feature.get("dependencies") if isinstance(feature, dict) else None
    spec = deps.get("nodejs") if isinstance(deps, dict) else None
    m = _DECLARED_RE.match(str(spec) if spec is not None else "")
    return ".".join(m.groups()) if m else None


def declared_node(data: dict) -> str | None:
    """``X.Y.Z`` from ``[feature.node.dependencies] nodejs = "X.Y.Z.*"``, or ``None`` (Story 149.2)."""
    return _declared_node_in(data, NODE_FEATURE)


def declared_lab_node(data: dict) -> str | None:
    """``X.Y.Z`` from the lab node feature, when that feature is declared."""
    return _declared_node_in(data, LAB_NODE_FEATURE)


def expected_node(data: dict, env: str, estate: str) -> str:
    lab = declared_lab_node(data)
    if env == LAB_ENV and lab:
        return lab
    return estate


def declared_pixi(data: dict) -> str | None:
    """``X.Y.Z`` from ``[workspace] requires-pixi = ">=X.Y.Z"``, the pixi every pin site holds (Story 149.3)."""
    m = _REQUIRES_PIXI_RE.match(str(data.get("workspace", {}).get("requires-pixi", "")))
    return m.group(1) if m else None


def lock_versions(lock_text: str, package: str) -> dict[tuple[str, str], str]:
    """``(environment, platform) -> version`` of one conda package in ``pixi.lock``'s environments section."""
    pattern = re.compile(r"/" + re.escape(package) + r"-(\d+\.\d+\.\d+)-[^/]*\.(?:conda|tar\.bz2)$")
    out: dict[tuple[str, str], str] = {}
    env = platform = None
    inside = False
    for line in lock_text.splitlines():
        if line.startswith("environments:"):
            inside = True
            continue
        if line.startswith("packages:"):
            break
        if not inside:
            continue
        if m := _LOCK_ENV_RE.match(line):
            env, platform = m.group(1), None
        elif m := _LOCK_PLATFORM_RE.match(line):
            platform = m.group(1)
        elif env and platform and (m := pattern.search(line.strip())):
            out[(env, platform)] = m.group(1)
    return out


def findings_for_runtimes(data: dict, lock_text: str, root: Path) -> list[str]:
    """One nodejs and one pixi across the platform, as one Python is (Stories 149.2 and 149.3)."""
    out: list[str] = []
    node = declared_node(data)
    if node is None:
        out.append(f'pixi.toml has no nodejs = "X.Y.Z.*" under [feature.{NODE_FEATURE}.dependencies]')
    else:
        lab_node = declared_lab_node(data)
        allowed_node = {NODE_FEATURE}
        if LAB_NODE_FEATURE in data.get("feature", {}):
            allowed_node.add(LAB_NODE_FEATURE)
            if lab_node is None:
                out.append(f'pixi.toml has no nodejs = "X.Y.Z.*" under [feature.{LAB_NODE_FEATURE}.dependencies]')
        tables = _dependency_tables("", data)
        for feature, body in data.get("feature", {}).items():
            if feature not in allowed_node and isinstance(body, dict):
                tables.extend(_dependency_tables(f"feature.{feature}.", body))
        for label, table in tables:
            if isinstance(table, dict) and "nodejs" in table:
                extra = f" or [feature.{LAB_NODE_FEATURE}.dependencies]" if LAB_NODE_FEATURE in allowed_node else ""
                out.append(f"pixi.toml: {label} declares nodejs; only [feature.{NODE_FEATURE}.dependencies]{extra} may")
        locked = lock_versions(lock_text, "nodejs")
        out.extend(
            f"pixi.lock: {env} on {platform} resolves nodejs {got}, pixi.toml declares {expected_node(data, env, node)}"
            for (env, platform), got in sorted(locked.items())
            if got != expected_node(data, env, node)
        )
        environments = data.get("environments", {})
        for env in sorted({env for env, _ in locked}):
            features = _env_features(environments.get(env))
            if env == LAB_ENV and lab_node:
                if LAB_NODE_FEATURE not in features:
                    out.append(
                        f"pixi.toml: environment {env!r} locks nodejs but does not list the {LAB_NODE_FEATURE!r} feature"
                    )
                if NODE_FEATURE in features:
                    out.append(
                        f"pixi.toml: environment {env!r} lists the {NODE_FEATURE!r} feature beside {LAB_NODE_FEATURE!r}"
                    )
                continue
            if NODE_FEATURE not in features:
                out.append(f"pixi.toml: environment {env!r} locks nodejs but does not list the {NODE_FEATURE!r} feature")
            if LAB_NODE_FEATURE in features:
                out.append(f"pixi.toml: environment {env!r} lists the {LAB_NODE_FEATURE!r} feature")
        nvmrc = root / "docs-site" / ".nvmrc"
        if nvmrc.is_file() and nvmrc.read_text(encoding="utf-8").strip() != node:
            out.append(f"docs-site/.nvmrc names {nvmrc.read_text(encoding='utf-8').strip()!r}, pixi.toml declares {node}")
        package_json = root / "docs-site" / "package.json"
        if package_json.is_file():
            engines = json.loads(package_json.read_text(encoding="utf-8")).get("engines", {})
            if engines.get("node") != node:
                out.append(f"docs-site/package.json engines.node is {engines.get('node')!r}, pixi.toml declares {node}")
    pixi = declared_pixi(data)
    if pixi is None:
        out.append('pixi.toml has no [workspace] requires-pixi = ">=X.Y.Z"')
    else:
        out.extend(
            f"pixi.lock: {env} on {platform} resolves pixi {got}, requires-pixi is {pixi}"
            for (env, platform), got in sorted(lock_versions(lock_text, "pixi").items())
            if got != pixi
        )
    return out


def main() -> int:
    workspace = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    version = declared_python(workspace)
    minor = interpreter_minor()
    if version is None or minor is None:
        print(
            f"[target-version] could-not-run -- pixi.toml has no python = \"X.Y.Z.*\" under "
            f"[feature.{INTERPRETER_FEATURE}.dependencies]"
        )
        return 2
    environments = list(workspace.get("environments", {}))
    if not environments:
        print("[target-version] could-not-run -- pixi.toml has no [environments]")
        return 2
    lock = ROOT / "pixi.lock"
    if not lock.is_file():
        print("[target-version] could-not-run -- pixi.lock is missing")
        return 2
    github = ROOT / ".github"
    workflow_files = sorted((github / "workflows").glob("*.yml")) + sorted((github / "actions").glob("*/action.yml"))
    estate_action = github / "actions" / "setup-estate-python" / "action.yml"
    if not estate_action.is_file():
        print(f"[target-version] could-not-run -- {ESTATE_PYTHON_ACTION}/action.yml is missing")
        return 2
    pyforge_pkgs = sorted(p for p in PACKAGES_DIR.glob("pyforge-*") if (p / "pyproject.toml").is_file())
    django_pkgs = sorted(p for p in PACKAGES_DIR.glob("django-*") if (p / "pyproject.toml").is_file())
    if len(pyforge_pkgs) < 10:
        print(f"[target-version] could-not-run -- expected ten pyforge-* packages, found {len(pyforge_pkgs)}")
        return 2
    if len(django_pkgs) < 9:
        print(f"[target-version] could-not-run -- expected nine django-* packages, found {len(django_pkgs)}")
        return 2
    if not PLATFORM_PYPROJECT.is_file():
        print("[target-version] could-not-run -- src/platform/pyproject.toml is missing")
        return 2
    pyforge_manifests = sorted(PACKAGES_DIR.glob("pyforge-*/pixi.toml"))
    if len(pyforge_manifests) < 10:
        print(
            f"[target-version] could-not-run -- expected ten pyforge-* package pixi.toml files, "
            f"found {len(pyforge_manifests)}"
        )
        return 2

    total = 0
    for pkg in pyforge_pkgs:
        for f in findings_for_pyforge(pkg / "pyproject.toml", minor):
            print(f"[target-version] drift -- {pkg.name}: {f}")
            total += 1
    for pkg in django_pkgs:
        for f in findings_for_django(pkg / "pyproject.toml", minor):
            print(f"[target-version] drift -- {pkg.name}: {f}")
            total += 1
    for f in findings_for_platform(PLATFORM_PYPROJECT, minor):
        print(f"[target-version] drift -- src/platform: {f}")
        total += 1
    for manifest in pyforge_manifests:
        for f in findings_for_package_manifest(manifest, minor, version):
            print(f"[target-version] drift -- {manifest.relative_to(ROOT).as_posix()}: {f}")
            total += 1
    for f in findings_for_workspace(workspace):
        print(f"[target-version] drift -- pixi.toml: {f}")
        total += 1
    for f in findings_for_lock(lock.read_text(encoding="utf-8"), version, environments, workspace):
        print(f"[target-version] drift -- pixi.lock: {f}")
        total += 1
    for f in findings_for_runtimes(workspace, lock.read_text(encoding="utf-8"), ROOT):
        print(f"[target-version] drift -- {f}")
        total += 1
    activating = _activating_actions(github / "actions")
    for path in workflow_files:
        if path == estate_action:
            continue
        for f in findings_for_workflow(path, activating=activating, rel=path.relative_to(ROOT).as_posix()):
            print(f"[target-version] drift -- {f}")
            total += 1

    if total:
        print(
            f"[target-version] {total} finding(s) across "
            f"{len(pyforge_pkgs)} pyforge-*, {len(django_pkgs)} django-*, src/platform and "
            f"{len(pyforge_manifests)} package pixi.toml files, pixi.toml, pixi.lock and the workflows; "
            f"python {version}"
        )
        return 1
    print(
        f"[target-version] ok -- python {version} is declared once for the estate and every one of {len(environments)} "
        f"environments locks its declared Python, as it does nodejs {declared_node(workspace)} and pixi {declared_pixi(workspace)}; "
        f"{len(workflow_files)} workflow and action files set Python up only through "
        f"{ESTATE_PYTHON_ACTION}; {len(pyforge_pkgs)} pyforge-*, {len(django_pkgs)} django-*, "
        f"and src/platform target py{minor[0]}{minor[1]} / {minor[0]}.{minor[1]}, and "
        f"{len(pyforge_manifests)} package pixi.toml files hold python >={minor[0]}.{minor[1]}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
