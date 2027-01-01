#!/usr/bin/env python3
"""
Regenerate ``recipes/bmad-suite/recipe.yaml`` run requirements from the suite
manifest. The floors come from one of three sources:

- upstream (no mode flag): each member's ``cfe-upstream-registry`` latest
  (github / npm / pypi) — never npm-first for GitHub-canonical packages. A
  member ``docs/governance/pin-policy.yaml`` holds is not looked up: it keeps
  the higher of its suite floor and its locked version. No member's floor
  goes down: a suite floor above the answer stands.
- ``--journal <estate-refresh.json>``: the moves of an estate refresh (no
  network); a member that did not move keeps its floor, or rises to its own
  member recipe's version when that is higher.
- ``--lock-diff <git ref>``: a member whose locked version in ``pixi.lock``
  differs from ``git show <ref>:pixi.lock`` moved to the version locked now
  (no network); the journal mode's floor rule then applies.

A member's locked version is the highest version of the package that any
environment of ``pixi.lock`` holds. In every mode, a member the pin policy holds
is never floored past the higher of its suite floor and its locked version
(its suite floor alone when the lock does not hold it). A pin policy or a lock
that is present but unreadable or of the wrong shape stops the run.

In every mode, a member the pin policy holds with ``hold: cap`` is written with
that cap beside its floor (``bmad-method >=6.12.4,<7``), so an install of the
suite stays under the cap the estate runs under. A cap row with no cap, two
different caps for one member, a cap that is not one upper bound, or a floor
the cap excludes stops the run.

Rewrites the GENERATED block and bumps the metapackage CalVer stamp when any
floor or cap changes.

Usage:
    python bmad_suite_metapackage.py
    python bmad_suite_metapackage.py --dry-run
    python bmad_suite_metapackage.py --lock-diff "$(git merge-base origin/main HEAD)" --dry-run
    python bmad_suite_metapackage.py --repo-root /path/to/local-recipes
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required") from exc

try:
    from packaging.version import Version as PkgVersion
except ImportError:
    PkgVersion = None  # type: ignore[assignment,misc]

_SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_SCRIPTS_DIR))

try:
    from github_version_checker import get_latest_github_release  # type: ignore[import-not-found]
except ImportError:
    get_latest_github_release = None  # type: ignore[assignment,misc]

_GENERATED_BEGIN = "# GENERATED-BEGIN: suite-run-requirements"
_GENERATED_END = "# GENERATED-END: suite-run-requirements"
_FETCH_TIMEOUT = 15
_LOCK_FILE = "pixi.lock"
_PIN_POLICY = "docs/governance/pin-policy.yaml"
_CONDA_ARCHIVE_SUFFIXES = (".conda", ".tar.bz2")

# A member its upstream builds for some platforms only, with the recipe condition its
# run line sits under. None since 2027-01-01 (steward Story 249.1).
_PLATFORM_SELECTORS: dict[str, str] = {}


@dataclass(frozen=True)
class ManifestMember:
    name: str
    deprecated: bool = False
    notes: str = ""
    description: str = ""
    urls: tuple[str, ...] = ()


@dataclass(frozen=True)
class MemberPin:
    name: str
    floor: str
    registry: str
    upstream: str | None
    source: str
    description: str = ""
    urls: tuple[str, ...] = ()


def _repo_root(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit.resolve()
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "recipes" / "bmad-suite" / "suite-members.yaml").is_file():
            return parent
    raise SystemExit("Could not locate repo root (pass --repo-root)")


def _load_manifest(root: Path) -> list[ManifestMember]:
    manifest_path = root / "recipes" / "bmad-suite" / "suite-members.yaml"
    data = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
    members = data.get("members") or []
    parsed: list[ManifestMember] = []
    for entry in members:
        if isinstance(entry, dict) and entry.get("name"):
            parsed.append(
                ManifestMember(
                    name=str(entry["name"]),
                    deprecated=bool(entry.get("deprecated")),
                    notes=str(entry.get("notes") or ""),
                    description=str(entry.get("description") or ""),
                    urls=tuple(str(u) for u in (entry.get("urls") or [])),
                )
            )
        elif isinstance(entry, str):
            parsed.append(ManifestMember(name=entry))
    if not parsed:
        raise SystemExit(f"No members in {manifest_path}")
    return parsed


def _read_member_recipe(root: Path, name: str) -> dict[str, Any]:
    path = root / "recipes" / name / "recipe.yaml"
    if not path.is_file():
        raise FileNotFoundError(path)
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _member_floor(recipe: dict[str, Any]) -> str:
    context = recipe.get("context") or {}
    version = context.get("version")
    if version is None:
        raise ValueError("missing context.version")
    return str(version).strip().strip('"')


def _member_registry(recipe: dict[str, Any]) -> str:
    extra = recipe.get("extra") or {}
    reg = extra.get("cfe-upstream-registry")
    return str(reg).strip().lower() if reg else ""


def _member_upstream_name(recipe: dict[str, Any], package: str) -> str:
    extra = recipe.get("extra") or {}
    name = extra.get("cfe-upstream-name")
    return str(name).strip() if name else package


def _fetch_json(url: str) -> Any:
    with urlopen(url, timeout=_FETCH_TIMEOUT) as resp:
        return json.loads(resp.read().decode())


def _fetch_pypi_latest(package: str) -> str | None:
    try:
        body = _fetch_json(f"https://pypi.org/pypi/{package}/json")
        return str(body["info"]["version"])
    except (HTTPError, URLError, KeyError, TypeError, ValueError):
        return None


def _fetch_npm_latest(package: str) -> str | None:
    try:
        body = _fetch_json(f"https://registry.npmjs.org/{package}/latest")
        return str(body["version"])
    except (HTTPError, URLError, KeyError, TypeError, ValueError):
        return None


def _fetch_github_latest(owner_repo: str) -> str | None:
    if get_latest_github_release is None:
        return None
    if "/" not in owner_repo:
        return None
    owner, repo = owner_repo.split("/", 1)
    try:
        latest = get_latest_github_release(owner, repo)
        return str(latest["version"])
    except (RuntimeError, KeyError, TypeError):
        return None


def _version_max(a: str, b: str) -> str:
    if PkgVersion is not None:
        try:
            return str(max(PkgVersion(a), PkgVersion(b)))
        except Exception:
            pass
    return a if a >= b else b


def _version_above(a: str, b: str) -> bool:
    """True when version ``a`` is strictly higher than ``b``."""
    if PkgVersion is not None:
        try:
            return bool(PkgVersion(a) > PkgVersion(b))
        except Exception:
            pass
    return a > b


def _load_journal_moves(journal_path: Path) -> dict[str, str]:
    """Highest ``to`` per package where ``from`` != ``to`` (estate refresh journal)."""
    raw = json.loads(journal_path.read_text(encoding="utf-8"))
    best: dict[str, str] = {}
    for entry in raw.get("moves") or []:
        if not isinstance(entry, dict):
            continue
        pkg = str(entry.get("package") or "").strip()
        if not pkg:
            continue
        fr = entry.get("from")
        to = entry.get("to")
        if fr is None or to is None or str(fr) == str(to):
            continue
        moved_to = str(to).strip()
        prev = best.get(pkg)
        if prev is None:
            best[pkg] = moved_to
        else:
            best[pkg] = _version_max(moved_to, prev)
    return best


def _batch_floor(
    *,
    recipe_version: str,
    suite_floor: str | None,
    moved_to: str | None,
) -> tuple[str, str]:
    if moved_to is not None:
        floor = _version_max(moved_to, suite_floor) if suite_floor is not None else moved_to
        return floor, "batch-move"
    if suite_floor is None:
        return recipe_version, "member-recipe"
    if PkgVersion is not None:
        try:
            if PkgVersion(suite_floor) >= PkgVersion(recipe_version):
                return suite_floor, "suite-floor"
        except Exception:
            pass
    elif suite_floor >= recipe_version:
        return suite_floor, "suite-floor"
    return recipe_version, "member-recipe"


def _conda_name_version(url: str) -> tuple[str, str] | None:
    """``(name, version)`` from a conda archive URL, ``<name>-<version>-<build>.conda``."""
    filename = url.rsplit("/", 1)[-1]
    for suffix in _CONDA_ARCHIVE_SUFFIXES:
        if filename.endswith(suffix):
            # Neither a version nor a build string holds a dash; a name may.
            parts = filename[: -len(suffix)].rsplit("-", 2)
            return (parts[0], parts[1]) if len(parts) == 3 else None
    return None


def _read_utf8(path: Path) -> str:
    """The file's text, or the script's own exit when it cannot be read as UTF-8."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise SystemExit(f"Could not read {path}: {exc}") from exc


def _lock_mapping(value: Any, what: str, origin: str) -> dict[Any, Any]:
    """``value`` as a mapping (an absent or null one is empty), or the script's own exit."""
    if value is None:
        return {}
    if not isinstance(value, dict):
        raise SystemExit(f"{origin}: {what} is not a mapping")
    return value


def _locked_versions(lock_text: str, names: set[str], *, origin: str = _LOCK_FILE) -> dict[str, str]:
    """Highest version of each named package that any environment of a ``pixi.lock`` holds.

    Reads the ``conda:`` entries under ``environments.<env>.packages.<platform>``.
    A suite member is a conda package, so every other entry kind is passed over.
    """
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)  # the estate's lock is about 4 MB
    try:
        data = yaml.load(lock_text, Loader=loader)  # noqa: S506 -- a safe loader
    except yaml.YAMLError as exc:
        raise SystemExit(f"Could not parse {origin}: {exc}") from exc
    if not isinstance(data, dict):
        raise SystemExit(f"{origin} is not a mapping")
    best: dict[str, str] = {}
    for env_name, env in _lock_mapping(data.get("environments"), "environments", origin).items():
        env_map = _lock_mapping(env, f"environment {env_name!r}", origin)
        packages = _lock_mapping(env_map.get("packages"), f"the packages of environment {env_name!r}", origin)
        for platform, entries in packages.items():
            if entries is None:
                continue
            if not isinstance(entries, list):
                raise SystemExit(f"{origin}: the {platform!r} packages of environment {env_name!r} are not a list")
            for entry in entries:
                url = entry.get("conda") if isinstance(entry, dict) else None
                parsed = _conda_name_version(url) if isinstance(url, str) else None
                if parsed is None or parsed[0] not in names:
                    continue
                name, version = parsed
                best[name] = _version_max(version, best[name]) if name in best else version
    return best


def _locked_now(root: Path, names: set[str]) -> dict[str, str] | None:
    """``_locked_versions`` of the working tree's lock, or None when there is no lock."""
    lock_path = root / _LOCK_FILE
    if not lock_path.is_file():
        return None
    return _locked_versions(_read_utf8(lock_path), names)


def _git_stdout(root: Path, *args: str) -> str | None:
    """stdout of ``git -C <root> <args>``, or None when git exits non-zero."""
    try:
        done = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
    except OSError as exc:
        raise SystemExit(f"--lock-diff needs git: {exc}") from exc
    return done.stdout if done.returncode == 0 else None


def _lock_text_at_ref(root: Path, ref: str) -> str:
    """``pixi.lock`` as the commit ``ref`` names holds it."""
    commit = ""
    if not ref.startswith("-"):  # never hand git a ref it would read as an option
        commit = (_git_stdout(root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}") or "").strip()
    if not commit:
        raise SystemExit(f"--lock-diff: {ref!r} names no commit in {root}")
    # `./`: the lock beside the repo root, which may sit below the git toplevel.
    try:
        text = _git_stdout(root, "show", f"{commit}:./{_LOCK_FILE}")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"--lock-diff: {_LOCK_FILE} at commit {commit[:12]} ({ref}) is not UTF-8: {exc}") from exc
    if text is None:
        raise SystemExit(f"--lock-diff: commit {commit[:12]} ({ref}) holds no {_LOCK_FILE}")
    return text


def _load_lock_moves(
    root: Path, ref: str, names: set[str]
) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """``(moves, locked now, locked at ref)`` for the named packages.

    A package whose locked version differs between the two locks moved to the
    version locked now. One the lock does not hold, now or at ``ref``, did not move.
    """
    now = _locked_now(root, names)
    if now is None:
        raise SystemExit(f"--lock-diff: no {_LOCK_FILE} in {root}")
    before = _locked_versions(_lock_text_at_ref(root, ref), names, origin=f"{_LOCK_FILE} at {ref}")
    moves = {name: version for name, version in now.items() if name in before and before[name] != version}
    return moves, now, before


def _held_packages(root: Path) -> set[str]:
    """Every package a ``holds:`` row of the pin policy names, whatever the row's ``hold`` kind.

    A policy file that is absent holds nothing, and so does one with no
    ``holds`` rows. One that is present but cannot be read, is not a mapping,
    or whose ``holds`` is not a list of mappings that each name a package, is
    the script's own exit: a hold must never read as "nothing is held".
    """
    path = root / _PIN_POLICY
    if not (path.exists() or path.is_symlink()):
        return set()
    try:
        data = yaml.safe_load(_read_utf8(path))
    except yaml.YAMLError as exc:
        raise SystemExit(f"Could not parse {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise SystemExit(f"{path} is not a mapping")
    holds = data.get("holds")
    if holds is None:
        return set()
    if not isinstance(holds, list):
        raise SystemExit(f"{path}: holds is not a list")
    packages: set[str] = set()
    for index, row in enumerate(holds):
        if not isinstance(row, dict):
            raise SystemExit(f"{path}: holds row {index} is not a mapping")
        package = row.get("package")
        if not isinstance(package, str) or not package.strip():
            raise SystemExit(f"{path}: holds row {index} names no package")
        packages.add(package.strip())
    return packages


_UPPER_BOUND = re.compile(r"<=?\d[\w.]*")


def _same_cap(a: str, b: str) -> bool:
    """Two spellings of one bound (``<7`` and ``<7.0``) are one cap; ``<7`` and ``<=7`` are two."""
    if a.startswith("<=") != b.startswith("<="):
        return False
    bound_a, bound_b = a.lstrip("<="), b.lstrip("<=")
    return not _version_above(bound_a, bound_b) and not _version_above(bound_b, bound_a)


def _held_caps(root: Path, names: set[str]) -> dict[str, str]:
    """The cap the pin policy gives each of ``names``: ``{member: "<7"}``.

    Only a row with ``hold: cap`` gives one, whatever features it names. The cap
    is written into a run requirement beside the member's floor, so it must be
    one upper bound (``<N`` or ``<=N``) and a member's rows must agree on it
    (two spellings of one bound agree, and the first is written); anything else
    is the script's own exit. ``_held_packages`` runs first and
    refuses a policy that is not a list of rows, so a shape it accepts is read
    here without a second message.
    """
    path = root / _PIN_POLICY
    if not (path.exists() or path.is_symlink()):
        return {}
    data = yaml.safe_load(_read_utf8(path))
    holds = data.get("holds") if isinstance(data, dict) else None
    caps: dict[str, str] = {}
    for row in holds if isinstance(holds, list) else []:
        if not isinstance(row, dict) or row.get("hold") != "cap":
            continue
        package = str(row.get("package") or "").strip()
        if package not in names:
            continue
        cap = row.get("cap")
        if not isinstance(cap, str) or not cap.strip():
            raise SystemExit(f"{path}: the cap hold on {package} names no cap")
        cap = "".join(cap.split())
        if not _UPPER_BOUND.fullmatch(cap):
            raise SystemExit(f"{path}: the cap {cap!r} on {package} is not one upper bound (<N or <=N)")
        if not _same_cap(caps.setdefault(package, cap), cap):
            raise SystemExit(f"{path}: {package} is capped twice, {caps[package]} and {cap}")
    return caps


def _held_floor(*, recipe_version: str, suite_floor: str | None, locked: str | None) -> str:
    """A held member keeps the higher of its suite floor and its locked version.

    Never an upstream release. With only one of the two, that one. With neither
    (a held member new to the suite and absent from the lock) the member
    recipe's own version is the floor.
    """
    if suite_floor is None or locked is None:
        return suite_floor or locked or recipe_version
    return _version_max(suite_floor, locked)


def _fallback_from_source(source: str, registry: str, *, offline: bool) -> bool:
    if offline:
        return False
    if source in ("recipe-floor", "npm-fallback", "github-fallback"):
        return True
    return registry == "pypi" and source == "npm"


def _prefer_floor(floor: str, candidate: str | None) -> tuple[str, str]:
    """Never pin below the member recipe's declared floor; prefer the higher release."""
    if candidate is None:
        return floor, "recipe-floor"
    if PkgVersion is not None:
        try:
            if PkgVersion(candidate) < PkgVersion(floor):
                return floor, "recipe-floor"
        except Exception:
            pass
    return candidate, "resolved"


def _resolve_upstream(
    package: str, recipe: dict[str, Any], *, offline: bool
) -> tuple[str, str, bool]:
    registry = _member_registry(recipe)
    upstream_name = _member_upstream_name(recipe, package)
    floor = _member_floor(recipe)

    if offline:
        return floor, "offline", False

    resolved: str | None = None
    source = "recipe-floor"

    if registry == "github":
        resolved = _fetch_github_latest(upstream_name)
        source = "github" if resolved else "recipe-floor"
    elif registry == "pypi":
        resolved = _fetch_pypi_latest(upstream_name)
        if resolved is None:
            resolved = _fetch_npm_latest(package)
            source = "npm" if resolved else "recipe-floor"
        else:
            source = "pypi"
    elif registry == "npm":
        resolved = _fetch_npm_latest(upstream_name)
        source = "npm" if resolved else "recipe-floor"
    else:
        resolved = _fetch_npm_latest(package)
        if resolved:
            source = "npm-fallback"
        else:
            resolved = _fetch_github_latest(upstream_name)
            source = "github-fallback" if resolved else "recipe-floor"

    final, src = _prefer_floor(floor, resolved)
    if final == floor and source != "recipe-floor":
        source = f"{source}+floor"
    elif final == floor:
        source = "recipe-floor"
    fallback = _fallback_from_source(source, registry, offline=offline)
    return final, source, fallback


def _calver_stamp(when: date | None = None) -> str:
    today = when or date.today()
    return f"{today.year}.{today.month}.{today.day}"


def _run_spec(name: str, floor: str, cap: str) -> str:
    """One run requirement: ``<name> >=<floor>``, with ``,<cap>`` when the pin policy caps the member.

    A floor the cap excludes would be a requirement nothing satisfies, so it is
    the script's own exit.
    """
    if not cap:
        return f"{name} >={floor}"
    inclusive = cap.startswith("<=")
    bound = cap[2:] if inclusive else cap[1:]
    excluded = _version_above(floor, bound) if inclusive else not _version_above(bound, floor)
    if excluded:
        raise SystemExit(f"{name}: the floor {floor} is not under the cap {cap} of {_PIN_POLICY}")
    return f"{name} >={floor},{cap}"


def _member_comment(pin: MemberPin) -> str:
    """The trailing `# <description> # <url> # <url>` for one member, or "".

    Sourced from suite-members.yaml so it survives regeneration — a comment
    hand-added to the GENERATED block is wiped on the next run.
    """
    parts = [pin.description.strip()] if pin.description.strip() else []
    parts.extend(u.strip() for u in pin.urls if u.strip())
    return "  # " + " # ".join(parts) if parts else ""


def _format_run_lines(pins: list[MemberPin], caps: dict[str, str] | None = None) -> list[str]:
    # Align every trailing comment to one column: the widest emitted dep line
    # plus a two-space gutter. Selector-nested members are indented deeper but
    # share the same absolute column, so the block reads as one table.
    rendered: list[tuple[str, MemberPin | None]] = []
    for pin in pins:
        spec = _run_spec(pin.name, pin.floor, (caps or {}).get(pin.name, ""))
        selector = _PLATFORM_SELECTORS.get(pin.name)
        if selector:
            rendered.append((f"    - if: {selector}", None))
            rendered.append(("      then:", None))
            rendered.append((f"        - {spec}", pin))
        else:
            rendered.append((f"    - {spec}", pin))

    width = max(
        (len(text) for text, pin in rendered if pin is not None and _member_comment(pin)),
        default=0,
    )

    lines: list[str] = []
    for text, pin in rendered:
        comment = _member_comment(pin) if pin is not None else ""
        lines.append(f"{text.ljust(width)}{comment}" if comment else text)
    return lines


def _parse_existing_pins(text: str) -> dict[str, str]:
    inside = False
    pins: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if _GENERATED_BEGIN in raw:
            inside = True
            continue
        if _GENERATED_END in raw:
            break
        if not inside:
            continue
        m = re.match(r"-\s+([\w-]+)\s+>=(\s*)([^\s,]+)", line)
        if m:
            pins[m.group(1)] = m.group(3)
    return pins


def _rewrite_recipe(
    recipe_path: Path,
    *,
    run_lines: list[str],
    version: str,
) -> tuple[str, str]:
    text = recipe_path.read_text(encoding="utf-8")
    block = "\n".join(
        [
            "  run:",
            *run_lines,
        ]
    )
    # Capture the BEGIN marker LINE only (`[^\n]*` keeps its trailing
    # "do not edit by hand" note); the old body is consumed by `.*?` and
    # dropped. Keeping `.*?` inside the group made `\1` re-emit the stale
    # block, so each run APPENDED a second `run:` key under `requirements:`
    # instead of replacing the first.
    pattern = re.compile(
        rf"({_re_escape(_GENERATED_BEGIN)}[^\n]*)\n.*?{_re_escape(_GENERATED_END)}",
        re.DOTALL,
    )
    if not pattern.search(text):
        raise SystemExit(f"GENERATED markers not found in {recipe_path}")
    new_text = pattern.sub(
        rf"\1\n{block}\n  {_GENERATED_END.lstrip()}",
        text,
        count=1,
    )
    # `[^\S\n]` (blank-but-not-newline) rather than `\s`: a bare `\s*$` under
    # MULTILINE swallows the newline(s) AFTER the match, silently deleting the
    # blank line that separates `context:` from `package:`.
    ver_pattern = re.compile(
        r'(^[^\S\n]*version:[^\S\n]*")[\d.]+(")[^\S\n]*$',
        re.MULTILINE,
    )
    new_text, n = ver_pattern.subn(rf"\g<1>{version}\g<2>", new_text, count=1)
    if n != 1:
        raise SystemExit(f"Could not update context.version in {recipe_path}")
    return text, new_text


def _re_escape(text: str) -> str:
    return re.escape(text)


def _parse_existing_caps(text: str) -> dict[str, str]:
    """``{member: cap}`` for each line of the generated block that carries a cap beside its floor."""
    start, end = text.find(_GENERATED_BEGIN), text.find(_GENERATED_END)
    block = text[start:end] if 0 <= start < end else ""
    return {m.group(1): m.group(2) for m in re.finditer(r"^\s*-\s+([\w-]+)\s+>=\s*[^\s,]+,(\S+)", block, re.M)}


def generate(
    root: Path,
    *,
    dry_run: bool = False,
    offline: bool = False,
    journal: Path | None = None,
    lock_diff: str | None = None,
    as_json: bool = False,
) -> tuple[list[MemberPin], list[ManifestMember], dict[str, Any] | None]:
    if lock_diff is not None:
        beside = [flag for flag, given in (("--journal", journal is not None), ("--offline", offline)) if given]
        if beside:
            raise SystemExit(
                f"--lock-diff takes its moves from the lock alone; it cannot be combined with {' or '.join(beside)}"
            )
    members = _load_manifest(root)
    deprecated = [m for m in members if m.deprecated]
    active = {m.name for m in members if not m.deprecated}
    held = _held_packages(root) & active
    caps = _held_caps(root, active)
    # One source of moves per run: a journal, the lock, or (upstream mode) none.
    batch_moves: dict[str, str] = {}
    locked: dict[str, str] = {}
    locked_before: dict[str, str] = {}
    if journal is not None:
        batch_moves = _load_journal_moves(journal)
        if held:  # the journal mode reads the lock only to hold a held member to it
            locked = _locked_now(root, active) or {}
    elif lock_diff is not None:
        batch_moves, locked, locked_before = _load_lock_moves(root, lock_diff, active)
    else:
        locked = _locked_now(root, active) or {}

    recipe_path = root / "recipes" / "bmad-suite" / "recipe.yaml"
    old_text = recipe_path.read_text(encoding="utf-8")
    old_pins = _parse_existing_pins(old_text)
    old_caps = _parse_existing_caps(old_text)
    version_before = re.search(r'version:\s*"([^"]+)"', old_text).group(1)  # type: ignore[union-attr]

    pins: list[MemberPin] = []
    member_rows: list[dict[str, Any]] = []
    for member in members:
        if member.deprecated:
            continue
        name = member.name
        recipe = _read_member_recipe(root, name)
        recipe_version = _member_floor(recipe)
        registry = _member_registry(recipe)
        floor_before = old_pins.get(name)
        moved_to = batch_moves.get(name)
        fallback = False
        if journal is not None or lock_diff is not None:
            floor, source = _batch_floor(
                recipe_version=recipe_version,
                suite_floor=floor_before,
                moved_to=moved_to,
            )
            if lock_diff is not None and source == "batch-move":
                source = "lock-move"
            upstream: str | None = floor
        elif name in held:
            floor = _held_floor(
                recipe_version=recipe_version,
                suite_floor=floor_before,
                locked=locked.get(name),
            )
            source = "held"
            upstream = None
        else:
            floor, source, fallback = _resolve_upstream(name, recipe, offline=offline)
            upstream = floor if source not in ("recipe-floor", "offline") else None
            if floor_before is not None and _version_above(floor_before, floor):
                # A floor only ever rises: the suite floor stands over a lower answer.
                # `fallback` still says whether the member's registry answered.
                floor, source, upstream = floor_before, "suite-floor", None
        if name in held and (floor_before is not None or name in locked):
            # Whatever the mode computed, a member the pin policy holds is never floored
            # past the higher of its suite floor and its locked version: its suite floor
            # alone when the lock does not hold it. With neither there is nothing to
            # hold it at, and the mode's own floor stands.
            ceiling = _held_floor(
                recipe_version=recipe_version,
                suite_floor=floor_before,
                locked=locked.get(name),
            )
            if _version_above(floor, ceiling):
                floor, source, upstream = ceiling, "held", None
        pins.append(
            MemberPin(
                name=name,
                floor=floor,
                registry=registry,
                upstream=upstream,
                source=source,
                description=member.description,
                urls=member.urls,
            )
        )
        if as_json:
            row: dict[str, Any] = {
                "name": name,
                "registry": registry,
                "recipe_version": recipe_version,
                "moved_to": moved_to,
                "floor_before": floor_before,
                "floor": floor,
                "source": source,
                "fallback": fallback,
            }
            # The journal mode's row is the eight keys above and stays so (estate
            # reconcile journals it); the other two modes add what they read.
            if lock_diff is not None:
                row["locked"] = locked.get(name)
                row["locked_before"] = locked_before.get(name)
            elif journal is None:
                row["held"] = name in held
                row["locked"] = locked.get(name)
            member_rows.append(row)

    new_pin_map = {p.name: p.floor for p in pins}
    bump_version = new_pin_map != old_pins or caps != old_caps
    version = _calver_stamp() if bump_version else version_before

    run_lines = _format_run_lines(pins, caps)
    before, after = _rewrite_recipe(recipe_path, run_lines=run_lines, version=version)
    written = not dry_run and after != before
    if written:
        recipe_path.write_text(after, encoding="utf-8")

    report: dict[str, Any] | None = None
    if as_json:
        report = {
            "version_before": version_before,
            "version": version,
            "written": written,
            "members": member_rows,
        }
        print(json.dumps(report, indent=2))
    else:
        print("bmad-suite metapackage refresh")
        print("=" * 60)
        if lock_diff is not None:
            print(f"moves: {_LOCK_FILE} at {lock_diff} -> {_LOCK_FILE} now")
        print("active (recipe.yaml run deps):")
        for pin in pins:
            old = old_pins.get(pin.name, "—")
            changed = " *" if old != pin.floor else ""
            print(
                f"  {pin.name:42} {old:>16} -> {pin.floor:<16} "
                f"[{pin.source}]{changed}"
            )
        held_rows = [pin for pin in pins if pin.source == "held"]
        if held_rows:
            print(
                f"\nheld by {_PIN_POLICY} (the higher of the suite floor and the lock; "
                "never an upstream release):"
            )
            for pin in held_rows:
                print(f"  {pin.name:42} lock {locked.get(pin.name, '—')}")
        if caps:
            print(f"\ncapped by {_PIN_POLICY} (written beside the floor):")
            for pin in pins:
                if pin.name in caps:
                    changed = " *" if old_caps.get(pin.name) != caps[pin.name] else ""
                    print(f"  {pin.name:42} {caps[pin.name]}{changed}")
        if deprecated:
            print("\ndeprecated (manifest only — skipped in recipe.yaml):")
            for member in deprecated:
                note = f" — {member.notes}" if member.notes else ""
                print(f"  {member.name}{note}")
        print(f"\nmetapackage version: {version}")
        if dry_run:
            print("\n(dry-run — recipe.yaml not written)")
        elif written:
            print(f"\nWrote {recipe_path}")
        else:
            print("\nNo changes.")
    return pins, deprecated, report


def main() -> None:
    parser = argparse.ArgumentParser(description="Regenerate recipes/bmad-suite/recipe.yaml pins.")
    parser.add_argument("--repo-root", type=Path, default=None, help="Repo root (auto-detected)")
    parser.add_argument("--dry-run", action="store_true", help="Print summary without writing")
    parser.add_argument(
        "--offline",
        action="store_true",
        help=(
            "Use each member recipe's context.version (no network); a suite floor above it "
            "stands, and a held member keeps its floor as without this flag"
        ),
    )
    parser.add_argument(
        "--journal",
        type=Path,
        default=None,
        help=(
            "Estate refresh journal: batch mode (no upstream lookups); a member the journal "
            "does not move keeps its floor, or rises to its own member recipe's version when "
            "that is higher"
        ),
    )
    parser.add_argument(
        "--lock-diff",
        metavar="REF",
        default=None,
        help=(
            "Lock mode (no network): a member whose locked version in pixi.lock differs from "
            "`git show REF:pixi.lock` moves to the version locked now; a member that did not "
            "move keeps its floor, or rises to its own member recipe's version when that is "
            "higher. A member's locked version is the highest any environment of the lock "
            "holds. Not with --journal or --offline"
        ),
    )
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit machine-readable report")
    args = parser.parse_args()
    root = _repo_root(args.repo_root)
    if args.journal is not None and args.offline:
        raise SystemExit("--journal and --offline are mutually exclusive")
    generate(
        root,
        dry_run=args.dry_run,
        offline=args.offline,
        journal=args.journal,
        lock_diff=args.lock_diff,
        as_json=args.as_json,
    )


if __name__ == "__main__":
    main()
