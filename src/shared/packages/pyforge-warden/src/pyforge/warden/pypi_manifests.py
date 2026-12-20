"""PyPI manifests delegated to osv-scanner's own parsers (Story 36.1, CAP-2).

CAP-2 says PyPI inputs reach the engines' native parsers rather than a parser of Warden's own.
Behind ``pyforge.warden.pypi_manifests`` discovery finds ``requirements.txt`` and the five PyPI
lockfiles osv-scanner 2.4.0 parses natively (``poetry.lock``, ``pdm.lock``, ``uv.lock``,
``Pipfile.lock``, ``pylock.toml``; its parser id is the file name), and this module hands each to
osv-scanner's own parser by path (``-L <kind>:<path>``). The run is parse-only: it points the
offline database at an empty directory, so osv-scanner lists every package it read
(``--all-packages``) and matches none. Those components then reach every axis through the
ordinary engine fan-out: the vulnerability axis through ``OsvEngine`` with its own database,
staleness, KEV and EPSS honesty; hygiene through deptry, which also reads a root
``requirements.txt`` natively; license and currency as for any PyPI component.

Like ``native_lockfiles.py`` this module lives outside ``extract/``: it runs an engine, through
``engines._engine_env`` (the package's one subprocess seam), and parses no lockfile itself.

A lockfile's versions are exact: every package osv-scanner lists becomes one PyPI component
(``identity_source=lock``; a package listed with no version is withheld ``no-version``).

``requirements.txt`` is a declaration, and osv-scanner 2.4.0 reads it loosely (measured
2026-11-29): a single ``>=``, ``~=`` or ``<=`` bound comes back as the package's version, and a
dotted name (``zope.interface``), a ``>`` bound and a URL requirement are dropped without a word.
So Warden reads the file's requirement lines with ``packaging``, under the exact-pin rule
``extract/pyproject.py`` applies (``_exact_pin``), only to judge what osv-scanner returned, never
to add a version of its own: a version is kept only where a line pins it exactly (``==`` or
``===``); every other package is withheld (``range-only`` or ``no-version``); and a line
osv-scanner dropped stays a visible, withheld component (CAP-3: never silently dropped).
``-r``/``--requirement`` includes inside the scan target are read the same way. ``-c``
constraints, index options and a local path (``-e .``, ``./pkg``) are not dependencies; a remote or
VCS requirement and a line that is no PEP 508 requirement are kept raw-malformed, as
``extract/pyproject.py`` keeps an invalid entry.

Nothing outside the scan target is read, by Warden or by osv-scanner (the story's "Never"). A
manifest that resolves outside the target (a symlink) is refused before either reads it. osv-scanner
2.4.0 follows a ``requirements.txt`` ``-r`` include itself (measured 2026-11-29 under ``strace``), so
before it runs Warden walks every include the file names, recursively, as pip reads them (``-r``,
``--requirement``, ``-c``, ``--constraint``; ``=`` or a space; relative to the including file; an
absolute path as is) and as osv-scanner reads them (lines split on ``\\n`` only, a ``" #"`` comment
dropped, every whitespace character left in the path removed, a leading ``=`` kept, the path joined
under the including file's directory and ``..`` cleaned lexically before the OS follows a symlink).
An include that resolves outside the target under either reading, symlinks resolved, refuses the
whole manifest as ``unparsable-manifest`` naming the include; the outside file is never opened and
osv-scanner never runs on that manifest. The lockfile parsers follow no path (a poetry ``directory``
or ``file`` source, a pdm ``path``, a uv ``directory``/``path``/``editable`` source, a Pipfile.lock
``path``/``file`` and a pylock.toml ``directory``/``archive``/``wheels`` path are listed, never
opened: measured the same day). osv-scanner also reads an ``osv-scanner.toml`` beside each file it
parses, which a symlink can point outside the target and whose ``PackageOverrides`` can drop a
package from the listing, so the parse run hands it an empty ``--config`` of Warden's own.
"""

from __future__ import annotations

import json
import os
import re
import stat
import tempfile
from dataclasses import dataclass
from pathlib import Path

from packaging.requirements import InvalidRequirement, Requirement
from packaging.version import InvalidVersion, Version

from .inventory import Component, Provenance, PypiIdentity, canonical_name, derive_purl
from .models import (
    CveMatchLevel,
    Ecosystem,
    ErrorKind,
    ErrorRecord,
    ExtractionMode,
    IdentitySource,
    ScannedManifest,
    WithholdReason,
)

PYPI_MANIFESTS_FLAG = "pyforge.warden.pypi_manifests"

REQUIREMENTS_TXT_KIND = "requirements.txt"
POETRY_LOCK_KIND = "poetry.lock"
PDM_LOCK_KIND = "pdm.lock"
UV_LOCK_KIND = "uv.lock"
PIPFILE_LOCK_KIND = "Pipfile.lock"
PYLOCK_TOML_KIND = "pylock.toml"

# Locked closures: a scan that parsed one claims ``locked-closure`` resolution depth.
PYPI_LOCKFILE_KINDS: tuple[str, ...] = (
    POETRY_LOCK_KIND,
    PDM_LOCK_KIND,
    UV_LOCK_KIND,
    PIPFILE_LOCK_KIND,
    PYLOCK_TOML_KIND,
)
# Checked in this order after the fixed kinds while the flag is on.
PYPI_MANIFEST_KINDS: tuple[str, ...] = (REQUIREMENTS_TXT_KIND, *PYPI_LOCKFILE_KINDS)

_OWNER = "pypi-manifests"
_REQUIREMENTS_SECTION = "requirements"
_LOCKFILE_SECTION = "lockfile"
# NFR-S5: the requirement lines read to judge osv-scanner's output are bounded.
_MAX_REQUIREMENTS_BYTES = 1_000_000
_MAX_INCLUDE_DEPTH = 8
_COMMENT = re.compile(r"(?:^|\s)#.*$")
_PER_REQUIREMENT_OPTIONS = re.compile(r"\s+-")
_INCLUDE = re.compile(r"^(?:-r\s*|--requirement(?:\s*=\s*|\s+))(?P<path>\S+)$")
_EDITABLE = re.compile(r"^(?:-e\s*|--editable(?:\s*=\s*|\s+))(?P<target>\S+)$")
_REMOTE_PREFIXES = ("git+", "hg+", "svn+", "bzr+")
_LOCAL_PREFIXES = (".", "/", "file:")
# The include guard's reading is a superset of pip's and osv-scanner 2.4.0's (module docstring).
_INCLUDE_SHORT_OPTIONS = ("-r", "-c")
_INCLUDE_LONG_OPTIONS = ("requirement", "constraint")  # optparse also takes a unique abbreviation
_LONG_OPTION = re.compile(r"--(?P<name>[A-Za-z-]+)")
_QUOTES = "'\""
# Go's ``unicode.IsSpace``: what osv-scanner may strip from an include path.
_GO_SPACE = re.compile("[\t\n\v\f\r \x85\xa0  -     　]+")
_SHOWN_LINE_CHARS = 120


@dataclass(frozen=True)
class _Line:
    """One requirement line, read only to judge what osv-scanner returned for it."""

    name: str
    identity: str
    pin: str | None
    ranged: bool
    marked: bool


@dataclass(frozen=True)
class _RequirementsRead:
    lines: tuple[_Line, ...]
    raw: tuple[str, ...]


@dataclass(frozen=True)
class PypiManifestParse:
    """One PyPI manifest's parse: its components, or the typed errors that kept it from parsing."""

    components: tuple[Component, ...]
    errors: tuple[ErrorRecord, ...]


def is_pypi_manifest_kind(kind: str) -> bool:
    return kind in PYPI_MANIFEST_KINDS


def _logical_lines(text: str, *, newline_only: bool = False) -> list[str]:
    """pip's line continuation: a line ending in a backslash joins the next.

    pip splits lines as ``str.splitlines`` does; osv-scanner splits on ``\\n`` alone
    (``newline_only``), so a form feed stays inside its line."""
    physical_lines = [line.removesuffix("\r") for line in text.split("\n")] if newline_only else text.splitlines()
    lines: list[str] = []
    pending = ""
    for physical in physical_lines:
        if physical.endswith("\\"):
            pending += physical[:-1] + " "
            continue
        lines.append(pending + physical)
        pending = ""
    if pending:
        lines.append(pending)
    return lines


def _is_remote(target: str) -> bool:
    return "://" in target or target.startswith(_REMOTE_PREFIXES)


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
    except ValueError, OSError:
        return False
    return True


def _include_lines(text: str) -> set[str]:
    """Every line that may be an include: split as pip and as osv-scanner split, with its comment and
    without."""
    lines: set[str] = set()
    for logical in (*_logical_lines(text), *_logical_lines(text, newline_only=True)):
        for line in (logical, _COMMENT.sub("", logical)):
            stripped = line.strip()
            if stripped.startswith("-"):
                lines.add(stripped)
    return lines


def _include_targets(line: str) -> set[str]:
    """Every path an include line can name, as pip reads it and as osv-scanner 2.4.0 reads it."""
    if line.startswith(_INCLUDE_SHORT_OPTIONS):
        rest = line[2:]
    else:
        option = _LONG_OPTION.match(line)
        if option is None or not any(name.startswith(option["name"]) for name in _INCLUDE_LONG_OPTIONS):
            return set()
        rest = line[option.end() :]
    words = rest.split()
    spellings = {rest.strip(), "".join(words), _GO_SPACE.sub("", rest), *words}
    targets: set[str] = set()
    for spelling in spellings:
        for variant in (spelling, spelling.lstrip("="), spelling.strip(_QUOTES), spelling.lstrip("=").strip(_QUOTES)):
            if variant:
                targets.add(variant)
    return targets


def _shown(path: str, root: Path) -> str:
    """A path as the report names it: target-relative, never the host's absolute layout."""
    return Path(os.path.relpath(path, root)).as_posix()


def _walk_includes(top: str, root: Path, shown: str, *, lexical: bool) -> None:
    """Refuse an include, at any depth below ``top``, that resolves outside ``root`` under one reading.

    ``lexical`` is osv-scanner's join (``..`` cleaned before the OS follows a symlink; an absolute path
    stays under the including file's directory); otherwise pip's (the OS resolves the joined path, an
    absolute path as is). A file is opened only once its path resolves inside ``root``; a missing or
    unreadable include is skipped, since neither reader can open it either."""
    from .extract import UnparsableManifestError

    pending: list[tuple[str, str, int]] = [(top, shown, 0)]
    seen: set[tuple[str, str]] = set()
    while pending:
        current, current_shown, depth = pending.pop()
        # Lexically a path names its file and directory; through the OS, their resolved forms do.
        key = (current, "") if lexical else (os.path.realpath(os.path.dirname(current)), os.path.realpath(current))
        if key in seen:
            continue
        seen.add(key)
        if depth > _MAX_INCLUDE_DEPTH:
            raise UnparsableManifestError(
                f"includes nest deeper than {_MAX_INCLUDE_DEPTH} levels at {current_shown}; "
                "that they stay inside the scan target cannot be checked"
            )
        try:
            if not stat.S_ISREG(os.stat(current).st_mode):
                raise UnparsableManifestError(f"include {current_shown} is not a regular file")
            with open(current, "rb") as handle:
                data = handle.read(_MAX_REQUIREMENTS_BYTES + 1)
        except OSError:
            continue
        if len(data) > _MAX_REQUIREMENTS_BYTES:
            raise UnparsableManifestError(
                f"{current_shown} exceeds the {_MAX_REQUIREMENTS_BYTES}-byte size cap (NFR-S5); "
                "that its includes stay inside the scan target cannot be checked"
            )
        directory = os.path.dirname(current)
        for line in sorted(_include_lines(data.decode("utf-8", errors="surrogateescape"))):
            for include in sorted(_include_targets(line)):
                child = os.path.normpath(f"{directory}/{include}") if lexical else os.path.join(directory, include)
                if not _inside(Path(child), root):
                    raise UnparsableManifestError(
                        f"include {line[:_SHOWN_LINE_CHARS]!r} in {current_shown} leaves the scan target; "
                        "neither Warden nor osv-scanner read it"
                    )
                pending.append((child, _shown(child, root), depth + 1))


def _check_includes(path: Path, root: Path, shown: str) -> None:
    """Refuse (``UnparsableManifestError``) a requirements file any of whose includes, followed the way
    osv-scanner or pip follows them, resolves outside ``root``; read nothing outside it."""
    _walk_includes(os.path.normpath(path), root, shown, lexical=True)
    _walk_includes(str(path), root, shown, lexical=False)


def _read_requirements(path: Path, root: Path, *, depth: int = 0, seen: set[Path] | None = None) -> _RequirementsRead:
    """The requirement lines of ``path`` and of the ``-r`` includes it names inside ``root``.

    The top file's own read failure propagates (``OSError``, ``UnparsableManifestError``); an
    include Warden cannot read is skipped, which leaves its packages unconfirmed, so withheld."""
    # Function-local: ``extract`` imports ``discovery``, which imports this module.
    from .extract import UnparsableManifestError
    from .extract.pyproject import _exact_pin

    seen = set() if seen is None else seen
    resolved = path.resolve()
    if resolved in seen or depth > _MAX_INCLUDE_DEPTH:
        return _RequirementsRead(lines=(), raw=())
    seen.add(resolved)
    data = path.read_bytes()
    if len(data) > _MAX_REQUIREMENTS_BYTES:
        raise UnparsableManifestError(f"exceeds the {_MAX_REQUIREMENTS_BYTES}-byte size cap (NFR-S5)")
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise UnparsableManifestError(f"not UTF-8 ({exc.reason})") from exc
    lines: list[_Line] = []
    raw: list[str] = []
    for logical in _logical_lines(text):
        line = _COMMENT.sub("", logical).strip()
        if not line:
            continue
        if line.startswith("-"):
            include = _INCLUDE.match(line)
            if include is not None:
                child = path.parent / include["path"]
                if _inside(child, root):
                    try:
                        nested = _read_requirements(child, root, depth=depth + 1, seen=seen)
                    except OSError, UnparsableManifestError:
                        continue
                    lines.extend(nested.lines)
                    raw.extend(nested.raw)
                continue
            editable = _EDITABLE.match(line)
            if editable is not None and _is_remote(editable["target"]):
                raw.append(line)
            continue
        requirement_text = _PER_REQUIREMENT_OPTIONS.split(line, maxsplit=1)[0].strip()
        try:
            requirement = Requirement(requirement_text)
        except InvalidRequirement:
            if not requirement_text.startswith(_LOCAL_PREFIXES):
                raw.append(requirement_text)
            continue
        if requirement.url is not None:
            raw.append(requirement_text)
            continue
        pin = _exact_pin(requirement)
        lines.append(
            _Line(
                name=requirement.name,
                identity=canonical_name(Ecosystem.PYPI, requirement.name),
                pin=pin,
                ranged=pin is None and len(requirement.specifier) > 0,
                marked=requirement.marker is not None,
            )
        )
    return _RequirementsRead(lines=tuple(lines), raw=tuple(raw))


def _same_version(pin: str, version: str) -> bool:
    if pin == version:
        return True
    try:
        return Version(pin) == Version(version)
    except InvalidVersion:
        return False


def _withhold_reason(lines: list[_Line]) -> WithholdReason:
    return WithholdReason.RANGE_ONLY if any(line.ranged for line in lines) else WithholdReason.NO_VERSION


def _component(
    name: str,
    version: str | None,
    *,
    identity_source: IdentitySource,
    provenance: tuple[Provenance, ...],
    reason: WithholdReason = WithholdReason.NO_VERSION,
    marked: bool = False,
) -> Component:
    identity = canonical_name(Ecosystem.PYPI, name)
    mode = ExtractionMode.UNION_MARKED if marked else ExtractionMode.PARSED
    return Component(
        name=name,
        version=version,
        ecosystem=Ecosystem.PYPI,
        pypi_identity=PypiIdentity(name=identity, version=version),
        identity_source=identity_source,
        mapping_confidence=None,
        cve_match_level=CveMatchLevel.EXACT if version else CveMatchLevel.NAME_ONLY,
        extraction_mode=mode,
        purl=derive_purl(Ecosystem.PYPI, name, version),
        provenance=provenance,
        hygiene_covered=True,
        vuln_matchable=version is not None,
        license_covered=True,
        currency_covered=True,
        indeterminate_reason=None if version else reason,
    )


def _raw_component(text: str, provenance: tuple[Provenance, ...]) -> Component:
    """Kept, marked, withheld -- never dropped (``extract/pyproject.py``'s invalid-entry shape)."""
    return Component(
        name=text,
        version=None,
        ecosystem=Ecosystem.PYPI,
        pypi_identity=None,
        identity_source=IdentitySource.NONE,
        mapping_confidence=None,
        cve_match_level=CveMatchLevel.NONE,
        extraction_mode=ExtractionMode.RAW_MALFORMED,
        purl=derive_purl(Ecosystem.PYPI, text, None),
        provenance=provenance,
        hygiene_covered=False,
        vuln_matchable=False,
        license_covered=True,
        currency_covered=True,
        indeterminate_reason=WithholdReason.NO_VERSION,
    )


def osv_packages(document: object) -> list[tuple[str, str]]:
    """``(name, version)`` for every package osv-scanner's JSON lists; ``""`` when it gave no version."""
    packages: list[tuple[str, str]] = []
    results = document.get("results") if isinstance(document, dict) else None
    for result in results if isinstance(results, list) else ():
        entries = result.get("packages") if isinstance(result, dict) else None
        for entry in entries if isinstance(entries, list) else ():
            package = entry.get("package") if isinstance(entry, dict) else None
            if not isinstance(package, dict):
                continue
            name, version = package.get("name"), package.get("version")
            if isinstance(name, str) and name:
                packages.append((name, version if isinstance(version, str) else ""))
    return packages


def editable_project_root_names(lock_path: Path) -> set[str]:
    """uv.lock package names whose ``source.editable`` is the project root (``.``).

    osv-scanner lists that package as a dependency. The lockfile itself is inside the
    scan target; the editable path is not opened (DW-warden-36-1-2).
    """
    import tomllib

    try:
        document = tomllib.loads(lock_path.read_text(encoding="utf-8"))
    except OSError, UnicodeError, tomllib.TOMLDecodeError:
        return set()
    packages = document.get("package")
    if not isinstance(packages, list):
        return set()
    names: set[str] = set()
    for package in packages:
        if not isinstance(package, dict):
            continue
        source = package.get("source")
        name = package.get("name")
        if not isinstance(source, dict) or not isinstance(name, str) or not name:
            continue
        editable = source.get("editable")
        if isinstance(editable, str) and os.path.normpath(editable) == ".":
            names.add(canonical_name(Ecosystem.PYPI, name))
    return names


def lockfile_components(packages: list[tuple[str, str]], manifest_path: str) -> tuple[Component, ...]:
    provenance = (Provenance(manifest=manifest_path, section=_LOCKFILE_SECTION),)
    built: dict[tuple[str, str], Component] = {}
    for name, version in packages:
        key = (canonical_name(Ecosystem.PYPI, name), version)
        built.setdefault(
            key, _component(name, version or None, identity_source=IdentitySource.LOCK, provenance=provenance)
        )
    return tuple(built[key] for key in sorted(built))


def requirements_components(
    packages: list[tuple[str, str]], read: _RequirementsRead, manifest_path: str
) -> tuple[Component, ...]:
    """osv-scanner's packages, each version kept only where a line pins it exactly; every line it
    dropped kept visible and withheld; every raw line kept raw-malformed."""
    provenance = (Provenance(manifest=manifest_path, section=_REQUIREMENTS_SECTION),)
    by_identity: dict[str, list[_Line]] = {}
    for line in read.lines:
        by_identity.setdefault(line.identity, []).append(line)
    built: dict[tuple[str, str], Component] = {}
    for name, version in packages:
        identity = canonical_name(Ecosystem.PYPI, name)
        lines = by_identity.get(identity, [])
        confirmed = next(
            (line for line in lines if version and line.pin is not None and _same_version(line.pin, version)), None
        )
        if confirmed is not None:
            component = _component(
                confirmed.name,
                version,
                identity_source=IdentitySource.NATIVE,
                provenance=provenance,
                marked=confirmed.marked,
            )
        else:
            component = _component(
                lines[0].name if lines else name,
                None,
                identity_source=IdentitySource.NATIVE,
                provenance=provenance,
                reason=_withhold_reason(lines),
                marked=any(line.marked for line in lines),
            )
        built.setdefault((identity, component.version or ""), component)
    reported = {identity for identity, _version in built}
    for identity, lines in by_identity.items():
        if identity not in reported:
            built[(identity, "")] = _component(
                lines[0].name,
                None,
                identity_source=IdentitySource.NATIVE,
                provenance=provenance,
                reason=_withhold_reason(lines),
                marked=any(line.marked for line in lines),
            )
    raws = {text: _raw_component(text, provenance) for text in read.raw}
    return tuple(built[key] for key in sorted(built)) + tuple(raws[text] for text in sorted(raws))


def _unparsable(message: str) -> PypiManifestParse:
    return PypiManifestParse(
        components=(), errors=(ErrorRecord(kind=ErrorKind.UNPARSABLE_MANIFEST, owner=_OWNER, message=message),)
    )


def parse_pypi_manifest(target: Path, manifest: ScannedManifest) -> PypiManifestParse:
    """Hand one discovered PyPI manifest to osv-scanner's own parser (subprocess owned by ``engines``)."""
    from .engines import (
        _OSV_SCANNER_VERSION_PATTERN,
        OSV_SCANNER_VERSION_RANGE,
        OSV_TIMEOUT_SECONDS,
        _check_engine_version,
        _engine_env,
    )
    from .extract import UnparsableManifestError

    path = (target / manifest.path).absolute()
    if not _inside(path, target):
        return _unparsable(
            f"unparsable manifest {manifest.path}: it resolves outside the scan target (a symlink); it was not read"
        )
    read: _RequirementsRead | None = None
    if manifest.kind == REQUIREMENTS_TXT_KIND:
        try:
            _check_includes(path, target, manifest.path)
            read = _read_requirements(path, target)
        except UnparsableManifestError as exc:
            return _unparsable(f"unparsable manifest {manifest.path}: {exc}")
        except OSError as exc:
            return _unparsable(f"unreadable manifest {manifest.path}: {exc.__class__.__name__}")
    version_error = _check_engine_version(
        owner="osv-scanner",
        argv=["osv-scanner", "--version"],
        version_pattern=_OSV_SCANNER_VERSION_PATTERN,
        expected=OSV_SCANNER_VERSION_RANGE,
        cwd=target,
    )
    if version_error is not None:
        return PypiManifestParse(components=(), errors=(version_error,))
    # Parse-only: an empty offline database, so osv-scanner lists what it read and matches nothing,
    # and an empty config of Warden's own, so it reads no osv-scanner.toml of the target's.
    with tempfile.TemporaryDirectory(prefix="pdos-osv-parse-") as scratch:
        no_database = Path(scratch) / "db"
        no_database.mkdir()
        no_config = Path(scratch) / "osv-scanner.toml"
        no_config.touch()
        text, error, exit_code = _engine_env(
            lambda output_path: [
                "osv-scanner",
                "scan",
                "--offline",
                "--no-resolve",
                "--all-packages",
                "--config",
                str(no_config),
                "--format",
                "json",
                "--output-file",
                output_path,
                "-L",
                f"{manifest.kind}:{path}",
            ],
            owner="osv-scanner",
            cwd=target,
            timeout=OSV_TIMEOUT_SECONDS,
            extra_env={"OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY": str(no_database)},
        )
    if error is not None:
        return PypiManifestParse(components=(), errors=(error,))
    if exit_code == 128:  # osv-scanner read the file and found no package in it
        packages: list[tuple[str, str]] = []
    elif exit_code in (0, 1, 127):
        try:
            document = json.loads(text) if text and text.strip() else None
        except json.JSONDecodeError:
            document = None
        if not isinstance(document, dict) or not isinstance(document.get("results"), list):
            return _unparsable(
                f"unparsable manifest {manifest.path}: osv-scanner's {manifest.kind} parser could not read it",
            )
        packages = osv_packages(document)
    else:
        return PypiManifestParse(
            components=(),
            errors=(
                ErrorRecord(
                    kind=ErrorKind.ENGINE_EXECUTION_FAILED,
                    owner="osv-scanner",
                    message=f"osv-scanner exited with unexpected code {exit_code} parsing {manifest.path!r}",
                ),
            ),
        )
    if manifest.kind == UV_LOCK_KIND:
        dropped = editable_project_root_names(path)
        if dropped:
            packages = [
                (name, version) for name, version in packages if canonical_name(Ecosystem.PYPI, name) not in dropped
            ]
    if read is not None:
        return PypiManifestParse(components=requirements_components(packages, read, manifest.path), errors=())
    return PypiManifestParse(components=lockfile_components(packages, manifest.path), errors=())
