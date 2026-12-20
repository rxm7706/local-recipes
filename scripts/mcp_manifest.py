"""Generator: render every harness's MCP configuration from the one manifest (steward Story 168.1, STEWRD-CAP-202;
operator rulings 2026-12-19 (ek), principle P1, and (es)).

``.agents/mcp/servers.toml`` lists each MCP server once: its name, command, arguments, environment and the harnesses
that may read it. This script renders the file each harness reads, in the fields that harness documents:

=================  =============================  ===============================  ==========================
harness            file                           readers (harness profiles)       tracked
=================  =============================  ===============================  ==========================
``cursor``         ``.cursor/mcp.json``           cursor                           yes
``antigravity``    ``.agents/mcp_config.json``    antigravity                      yes
``claude-code``    ``.mcp.json``                  claude, copilot, devin           never; written per clone
``vscode``         ``.vscode/mcp.json``           copilot                          held
``gemini``         ``.gemini/settings.json``      gemini                           held (its ``mcpServers``)
=================  =============================  ===============================  ==========================

It writes a tracked file only where steward Story 158.1's rule admits it (rulings D10, D29 and D40): a configuration is
tracked only when every harness profile that reads it carries ``hook_live_verified`` with evidence naming a denied
``conda_forge_server`` submission call, never as an empty server list and never with a per-tool filter. Each other
target is reported ``held``, naming the Story whose live proof would admit it. Claude Code's ``.mcp.json`` is rendered
per clone by ``--write-local`` (which ``steward setup`` runs) and stays untracked, since the Copilot CLI and Devin read
it too and their deny hooks are not yet live-verified (ruling (es)). ``marshal init`` renders a loop home's own
untracked ``.mcp.json``, so ``--write-local`` refreshes only a file it rendered itself (the digest of its last render is
recorded beside it, in ``.mcp.json.sha256``, ignored like it) and keeps any other unless ``--force`` is given.

No generated file names ``gemini_server`` (ruling (et): the Gemini MCP server retires, and under ruling (er) no outside
model session starts without the operator's explicit ask); the manifest refuses a value that does.

The script writes only the files above, imports nothing from ``pyforge`` and nothing outside the standard library, so
``pyforge-ci`` runs it. It is a repository script, not a registered detector; ``tests/scripts/test_mcp_manifest.py`` and
steward's ``test_tracked_mcp_configs.py`` hold it.

Usage::

    python scripts/mcp_manifest.py                 # check: exit 0 clean, 1 drift, 2 could not run
    python scripts/mcp_manifest.py --write         # render each tracked file the rule admits
    python scripts/mcp_manifest.py --write-local   # render this clone's untracked .mcp.json (written when absent, refreshed when it is this script's own render)
    python scripts/mcp_manifest.py --write-local --force   # replace a .mcp.json this script did not render

Drift (exit 1) is a rendered file that is missing, differs from its render or is untracked, a file tracked while its
readers are not all recorded or while held, and a Gemini settings file that holds ``mcpServers``; each line names the
path and the fix. Could-not-run (exit 2) is a manifest that is missing or illegal, a harness profile that cannot be
read, a link or directory where a rendered file belongs, an admitted file with no server to list, or a git listing that
fails inside a work tree.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

MANIFEST = ".agents/mcp/servers.toml"
PROFILES = "src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles"
SCHEMA_VERSION = 1

#: The record steward Story 158.1's meta-test (``test_tracked_mcp_configs.py``) requires of a reader before a file is tracked.
RECORD_SERVER = "conda_forge_server"
RECORD_RULE = "outward-mcp-submission"

#: Ruling (et): a server whose tools send a prompt to another vendor's model is named by no generated file.
OUTSIDE_MODEL_SERVER = "gemini_server"

EXIT_CLEAN = 0
EXIT_DRIFT = 1
EXIT_COULD_NOT_RUN = 2

#: The Story whose live proof would record each harness profile's MCP deny hook (``None``: no Story yet).
RECORDING_STORY: dict[str, str | None] = {
    "claude": "158.1",
    "cursor": "158.7",
    "antigravity": "158.2",
    "copilot": "158.4",
    "devin": "158.5",
    "gemini": None,
}


@dataclass(frozen=True)
class Target:
    """One file a harness reads its MCP servers from."""

    harness: str  #: the id a manifest server lists in ``harnesses``
    path: str
    readers: tuple[str, ...]  #: the harness profiles that read ``path``
    servers_key: str  #: the JSON key holding the server table
    typed: bool  #: whether the harness documents a ``type`` field on a server
    tracked: bool  #: whether this Story ever tracks a render of it (the rule still has to admit it)
    shared: bool = False  #: the entry lives in a file that holds other settings


TARGETS: tuple[Target, ...] = (
    Target("cursor", ".cursor/mcp.json", ("cursor",), "mcpServers", typed=True, tracked=True),
    Target("antigravity", ".agents/mcp_config.json", ("antigravity",), "mcpServers", typed=False, tracked=True),
    Target("claude-code", ".mcp.json", ("claude", "copilot", "devin"), "mcpServers", typed=True, tracked=False),
    Target("vscode", ".vscode/mcp.json", ("copilot",), "servers", typed=True, tracked=False),
    Target("gemini", ".gemini/settings.json", ("gemini",), "mcpServers", typed=False, tracked=False, shared=True),
)
HARNESSES = frozenset(t.harness for t in TARGETS)
LOCAL_TARGET = next(t for t in TARGETS if t.harness == "claude-code")

_SERVER_KEYS = frozenset({"command", "args", "env", "harnesses"})
_HOME_MARKERS = ("/home/", "/Users/", "$HOME", "${HOME}")


class ManifestError(ValueError):
    """The manifest is missing, is not legal, or cannot render a legal file."""


@dataclass(frozen=True)
class Server:
    name: str
    command: str
    args: tuple[str, ...]
    env: dict[str, str]
    harnesses: frozenset[str]


@dataclass(frozen=True)
class Manifest:
    servers: dict[str, Server] = field(default_factory=dict)


def _names_the_outside_model_server(value: str) -> bool:
    """``value`` names ``gemini_server`` in any case, with or without ``-``, ``_`` or spaces between the words (the hook
    reads a server name in lower case with ``-`` as ``_``). Any other outside-model server is the hook's to deny
    (ruling (er)), not this generator's."""
    return OUTSIDE_MODEL_SERVER.replace("_", "") in re.sub(r"[-_\s]+", "", value.casefold())


def _not_relative(value: str) -> bool:
    return value.startswith(("/", "~")) or any(marker in value for marker in _HOME_MARKERS)


def _strings(server: str, key: str, value: object) -> tuple[str, ...]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ManifestError(f"server {server}: {key} is not a list of strings")
    return tuple(value)


def parse_manifest(text: str) -> Manifest:
    """The manifest in ``text``; ``ManifestError`` names what makes it illegal."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as exc:
        raise ManifestError(f"{MANIFEST} is not valid TOML: {exc}") from exc
    if data.get("schema_version") != SCHEMA_VERSION:
        raise ManifestError(f"{MANIFEST} schema_version is {data.get('schema_version')!r}, not {SCHEMA_VERSION}")
    table = data.get("servers")
    if not isinstance(table, dict) or not table:
        raise ManifestError(f"{MANIFEST} lists no server: it needs a [servers.<name>] table")
    servers: dict[str, Server] = {}
    for name, raw in table.items():
        if not isinstance(raw, dict):
            raise ManifestError(f"server {name} is not a table")
        unknown = sorted(set(raw) - _SERVER_KEYS)
        if unknown:
            raise ManifestError(f"server {name} uses keys the manifest does not define: {unknown}")
        command = raw.get("command")
        if not isinstance(command, str) or not command:
            raise ManifestError(f"server {name}: command is missing or not a string")
        args = _strings(name, "args", raw.get("args", []))
        env_raw = raw.get("env", {})
        if not isinstance(env_raw, dict) or not all(isinstance(v, str) for v in env_raw.values()):
            raise ManifestError(f"server {name}: env is not a table of strings")
        harnesses = _strings(name, "harnesses", raw.get("harnesses"))
        if not harnesses:
            raise ManifestError(f"server {name}: harnesses lists no harness")
        unknown_harnesses = sorted(set(harnesses) - HARNESSES)
        if unknown_harnesses:
            raise ManifestError(f"server {name}: harnesses names {unknown_harnesses}; known: {sorted(HARNESSES)}")
        values = [name, command, *args, *env_raw.values()]
        for value in values:
            if _names_the_outside_model_server(value):
                raise ManifestError(f"server {name}: {value!r} names {OUTSIDE_MODEL_SERVER} (rulings (er) and (et))")
        for value in (command, *args, *env_raw.values()):
            if _not_relative(value):
                raise ManifestError(f"server {name}: {value!r} is not repo-relative (D40)")
        servers[name] = Server(name, command, args, dict(env_raw), frozenset(harnesses))
    return Manifest(servers)


def _entry(server: Server, target: Target) -> dict[str, object]:
    entry: dict[str, object] = {}
    if target.typed:
        entry["type"] = "stdio"
    entry["command"] = server.command
    entry["args"] = list(server.args)
    if server.env:
        entry["env"] = dict(server.env)
    return entry


def render(manifest: Manifest, target: Target) -> str:
    """The text of ``target``'s file: each server the manifest lists for that harness, in the fields it documents."""
    servers = {
        name: _entry(server, target) for name, server in manifest.servers.items() if target.harness in server.harnesses
    }
    if not servers:
        raise ManifestError(
            f"{target.path} would be an empty stand-in: no manifest server lists {target.harness} (D40)"
        )
    return json.dumps({target.servers_key: servers}, indent=2) + "\n"


# --- what the 158.1 rule admits ---------------------------------------------------------------------------------


def recorded_profiles(root: Path) -> dict[str, bool]:
    """Each harness profile's standing: whether it carries a live-verified MCP denial of ``conda_forge_server``."""
    standing: dict[str, bool] = {}
    for profile in sorted({p for t in TARGETS for p in t.readers}):
        path = root / PROFILES / f"{profile}.toml"
        if not path.is_file():
            standing[profile] = False
            continue
        try:
            data = tomllib.loads(path.read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError) as exc:
            raise ManifestError(f"{PROFILES}/{profile}.toml cannot be read: {exc}") from exc
        evidence = str(data.get("hook_live_verified_evidence") or "")
        standing[profile] = (
            bool(data.get("hook_live_verified")) and RECORD_SERVER in evidence and RECORD_RULE in evidence
        )
    return standing


def _unrecorded(target: Target, standing: dict[str, bool]) -> list[str]:
    return [p for p in target.readers if not standing.get(p)]


def _unproven(profiles: list[str]) -> str:
    """The profiles whose MCP deny hook is not live-verified, each with the Story that would record it."""
    parts = [
        f"{p}'s MCP deny hook ({'Story ' + RECORDING_STORY[p] if RECORDING_STORY.get(p) else 'no Story yet'})"
        for p in profiles
    ]
    return " and ".join(parts)


def held_line(target: Target, standing: dict[str, bool]) -> str:
    """The report line of a target this Story holds back, naming the Story whose live proof would admit it."""
    label = f"{target.path} (mcpServers)" if target.shared else target.path
    missing = _unrecorded(target, standing)
    if target is LOCAL_TARGET:
        prefix = "never tracked here, rendered per clone by --write-local"
    else:
        prefix = "not rendered into the tree"
    if missing:
        why = f"{prefix}; tracking waits on live proof of {_unproven(missing)}"
    else:
        why = f"{prefix}; every reader's MCP deny hook is recorded, so tracking it is a later Story's decision"
    return f"mcp-manifest: {label} held -- {why}"


# --- git ---------------------------------------------------------------------------------------------------------


class ListingError(RuntimeError):
    """``git ls-files`` failed inside a work tree, so which files git tracks is unknown."""


def _tracked(root: Path) -> set[str] | None:
    """The target paths git tracks, or ``None`` outside a work tree."""
    probe = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=False
    )
    if probe.returncode != 0 or Path(probe.stdout.strip()).resolve() != root.resolve():
        return None
    listing = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "--", *(t.path for t in TARGETS)],
        capture_output=True,
        text=True,
        check=False,
    )
    if listing.returncode != 0:
        raise ListingError(f"git ls-files failed in {root}: {listing.stderr.strip()}")
    return {path for path in listing.stdout.split("\0") if path}


# --- check and write ----------------------------------------------------------------------------------------------


def _read_text(path: Path, rel: str) -> str:
    """``path``'s text, or ``ManifestError`` naming ``rel``: a file that is not UTF-8 or cannot be opened is a reason the
    generator could not run (exit 2), never a traceback, whose exit status 1 reads as drift."""
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise ManifestError(f"{rel} cannot be read: {exc}") from exc


def _blocked(root: Path, target: Target) -> bool:
    """A link or a directory sits where the rendered file belongs."""
    path = root / target.path
    return path.is_symlink() or (path.exists() and not path.is_file())


def load_manifest(root: Path) -> Manifest:
    path = root / MANIFEST
    if not path.is_file():
        raise ManifestError(f"{MANIFEST} is missing; every harness's MCP configuration is rendered from it")
    try:
        return parse_manifest(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ManifestError(f"{MANIFEST} cannot be read: {exc}") from exc


def _admitted(target: Target, standing: dict[str, bool]) -> bool:
    return target.tracked and not _unrecorded(target, standing)


def check(root: Path, *, require_tracked: bool = True) -> tuple[list[str], list[str], list[str]]:
    """``(drift, held, errors)``: a line per drifted path with its fix, per held target, per could-not-run cause.

    ``require_tracked=False`` (what ``--write`` reports after writing) judges the files on disk only; the ``git add``
    each still needs is then a reminder, not drift."""
    try:
        manifest = load_manifest(root)
        standing = recorded_profiles(root)
        tracked_now = _tracked(root)
        tracked = tracked_now if require_tracked else None
        if any(_blocked(root, t) for t in TARGETS if t.tracked):
            blocked = next(t for t in TARGETS if t.tracked and _blocked(root, t))
            raise ManifestError(
                f"{blocked.path}: a link or directory sits where the rendered file belongs; move it aside"
            )
        renders = {t.path: render(manifest, t) for t in TARGETS if _admitted(t, standing)}
        currents = {
            t.path: _read_text(root / t.path, t.path)
            for t in TARGETS
            if _admitted(t, standing) and (root / t.path).is_file()
        }
    except (ManifestError, ListingError) as exc:
        return [], [], [str(exc)]
    drift: list[str] = []
    held: list[str] = []
    for target in TARGETS:
        add = f"git add -f {target.path}"
        is_tracked = tracked_now is not None and target.path in tracked_now
        if _admitted(target, standing):
            file = root / target.path
            if not file.is_file():
                drift.append(f"{target.path}: missing; run --write, then {add}")
            elif currents[target.path] != renders[target.path]:
                drift.append(f"{target.path}: differs from the render of {MANIFEST}; run --write, then {add}")
            elif tracked is not None and target.path not in tracked:
                drift.append(f"{target.path}: not tracked as a file; run {add}")
            continue
        held.append(held_line(target, standing))
        if target.shared:
            settings = root / target.path
            try:
                holds = settings.is_file() and target.servers_key in (
                    json.loads(settings.read_text(encoding="utf-8")) or {}
                )
            except (OSError, ValueError, AttributeError) as exc:
                return [], [], [f"{target.path} cannot be read as a JSON object: {exc}"]
            if holds:
                drift.append(f"{target.path}: holds an {target.servers_key} entry while held; remove it")
        elif is_tracked:
            if target.tracked:
                missing = ", ".join(_unrecorded(target, standing))
                drift.append(
                    f"{target.path}: tracked before every reader is recorded ({missing}); run git rm --cached {target.path}"
                )
            else:
                drift.append(f"{target.path}: tracked while held; run git rm --cached {target.path}")
    return drift, held, []


def _replace(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    scratch = path.with_name(f".{path.name}.mcp-manifest-tmp")
    scratch.write_text(text, encoding="utf-8")
    os.replace(scratch, path)


def write(root: Path) -> list[str]:
    """Render each tracked file the rule admits when it differs; return the paths changed.

    Refuses (raises ``ManifestError``, before any write) a manifest that cannot render or a link or directory where a
    rendered file belongs."""
    manifest = load_manifest(root)
    standing = recorded_profiles(root)
    targets = [t for t in TARGETS if _admitted(t, standing)]
    for target in targets:
        if _blocked(root, target):
            raise ManifestError(
                f"{target.path}: a link or directory sits where the rendered file belongs; move it aside"
            )
    renders = {t.path: render(manifest, t) for t in targets}
    changed: list[str] = []
    for target in targets:
        file = root / target.path
        if file.is_file() and _read_text(file, target.path) == renders[target.path]:
            continue
        _replace(file, renders[target.path])
        changed.append(target.path)
    return changed


#: Beside ``.mcp.json``, untracked and ignored like it: the sha256 of the text of the last render this script wrote
#: there. A file whose digest still equals it is that render, untouched since, so it is the script's to refresh when the
#: manifest moves; any other file, one with no record included, is somebody's own (a loop home's, an operator's).
LOCAL_SIGNATURE = ".mcp.json.sha256"


def _digest(text: str) -> str:
    import hashlib  # beside its one use

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _recorded(root: Path) -> str | None:
    """The digest recorded for the last render of ``.mcp.json``, or ``None`` when none is readable."""
    try:
        return (root / LOCAL_SIGNATURE).read_text(encoding="utf-8").strip() or None
    except OSError, UnicodeDecodeError:
        return None


def _render_local(root: Path, text: str) -> list[str]:
    """Write ``.mcp.json`` and the record of its digest; the paths written."""
    _replace(root / LOCAL_TARGET.path, text)
    _replace(root / LOCAL_SIGNATURE, _digest(text) + "\n")
    return [LOCAL_TARGET.path]


def write_local(root: Path, *, force: bool) -> tuple[list[str], list[str]]:
    """Render this clone's untracked ``.mcp.json``: ``(wrote, kept)``.

    A file this script rendered earlier and nobody has touched (its digest is the one recorded beside it) is refreshed
    when the manifest has moved on; a file it has no record of rendering, or one edited since, is kept unless
    ``force``: a loop home's ``marshal init`` renders its own, and an operator's hand edit is theirs."""
    manifest = load_manifest(root)
    text = render(manifest, LOCAL_TARGET)
    file = root / LOCAL_TARGET.path
    if file.is_symlink():
        # A link someone made by hand is theirs, as a file this script did not render is: kept, and `--force` replaces
        # the link itself, never what it points at.
        if not force:
            return [], [LOCAL_TARGET.path]
        return _render_local(root, text), []
    if _blocked(root, LOCAL_TARGET):
        raise ManifestError(
            f"{LOCAL_TARGET.path}: a link or directory sits where the rendered file belongs; move it aside"
        )
    if file.is_file():
        try:
            current: str | None = file.read_text(encoding="utf-8")
        except OSError, UnicodeDecodeError:
            current = None  # not text this script wrote: kept like any other file it did not render
        if current == text:
            if _recorded(root) != _digest(text):
                _replace(root / LOCAL_SIGNATURE, _digest(text) + "\n")
            return [], []
        if not force and (current is None or _recorded(root) != _digest(current)):
            return [], [LOCAL_TARGET.path]
    return _render_local(root, text), []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--write", action="store_true", help="render each tracked file the 158.1 rule admits")
    parser.add_argument(
        "--write-local",
        action="store_true",
        help="render this clone's untracked .mcp.json for Claude Code (refreshes a render this script wrote and nobody "
        "edited; keeps any other file, unless --force)",
    )
    parser.add_argument(
        "--force", action="store_true", help="with --write-local: replace a .mcp.json this script did not render"
    )
    parser.add_argument(
        "--root", type=Path, default=None, help="repository root (default: this script's parent's parent)"
    )
    args = parser.parse_args(argv)
    if args.force and not args.write_local:
        print("mcp-manifest: could not run: --force goes with --write-local", file=sys.stderr)
        return EXIT_COULD_NOT_RUN
    root = (args.root or Path(__file__).resolve().parent.parent).resolve()

    if args.write or args.write_local:
        # A run that could not run writes nothing and reports nothing as written: the check that ends every run is made
        # first, so an unreadable file or a bad manifest stops it before the first render, not after.
        try:
            _drift, _held, blockers = check(root, require_tracked=False)
        except (ManifestError, OSError, ValueError) as exc:
            blockers = [str(exc)]
        if blockers:
            for line in blockers:
                print(f"mcp-manifest: could not run: {line}", file=sys.stderr)
            return EXIT_COULD_NOT_RUN

    changed: list[str] = []
    try:
        if args.write:
            changed = write(root)
            for rel in changed:
                print(f"wrote: {rel}")
            print(f"mcp-manifest: {len(changed)} path(s) changed")
            if changed:
                print(f"next: git add -f {' '.join(changed)}")
        if args.write_local:
            wrote, kept = write_local(root, force=args.force)
            for rel in wrote:
                print(f"wrote: {rel}")
            for rel in kept:
                print(
                    f"kept: {rel} differs from the render and is not an unedited render of this script (--force replaces it)"
                )
    except (ManifestError, OSError) as exc:
        print(f"mcp-manifest: could not run: {exc}", file=sys.stderr)
        return EXIT_COULD_NOT_RUN

    try:
        drift, held, errors = check(root, require_tracked=not args.write)
    except (ManifestError, OSError, ValueError) as exc:
        drift, held, errors = [], [], [str(exc)]
    for line in errors:
        print(f"mcp-manifest: could not run: {line}", file=sys.stderr)
    if errors:
        return EXIT_COULD_NOT_RUN
    for line in held:
        print(line)
    for line in drift:
        print(f"mcp-manifest: {line}")
    if drift:
        return EXIT_DRIFT
    print("mcp-manifest: clean")
    return EXIT_CLEAN


if __name__ == "__main__":
    sys.exit(main())
