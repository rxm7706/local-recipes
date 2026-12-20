"""A machine's harness settings against the repository's policy (Story 168.2, STEWRD-CAP-203).

Per-machine harness settings drift from AGENTS.md: an allowlist that permits ``git push origin main``, a local file that
permits ``pkill -f``, a harness that adds a commit trailer AGENTS.md forbids, a harness that does not trust the checkout
and so loads none of its hooks. The policy file ``docs/governance/machine-baseline.toml`` lists what the repository forbids
a machine to allow and what each machine needs; this module reads it and each harness's settings files, and answers
three questions as data (operator rulings 2026-12-19 (ek), principle P6, (eq) and (eu)):

* ``machine-allows``: which allow entries permit a command the policy forbids, each by name with its source;
* ``machine-guards``: which guards the machine lacks (the git hooks, a harness's folder trust for the checkout, a
  harness's own commit attribution switched off), each with the operator's step;
* ``machine-only-denials``: which denials a machine holds that the checked-in settings lack, as candidates for the
  repository.

``steward session check`` reports the three as advisory rows that never change its exit code. ``steward setup`` installs
the guards the policy marks ``install = true`` (only a documented setting: Claude Code's ``attribution``), prints each
write, and writes nothing under ``--dry-run``. Folder trust is only ever reported, with the operator's step: setup never
switches a security prompt off and never writes a harness's own trust state (ruling (eu)).

Both sit behind the flag :data:`FLAG_KEY`. Reading is the rule: the check and the dry run write nothing, a settings file
that cannot be read is named and never printed, and an entry that looks like a credential is redacted before it is shown.
Paths in the policy are relative to the home folder or the checkout and are resolved here, at run time.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import stat
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.errors import PyforgeError
from pyforge.core.flags import read_boolean
from pyforge.core.process import PosixProcess, ProcessError

FLAG_KEY = "pyforge.steward.machine_baseline"
POLICY_RELATIVE_PATH = Path("docs/governance/machine-baseline.toml")
ROW_ALLOWS = "machine-allows"
ROW_GUARDS = "machine-guards"
ROW_DENIALS = "machine-only-denials"
ROW_NAMES: tuple[str, ...] = (ROW_ALLOWS, ROW_GUARDS, ROW_DENIALS)

_LAYERS = ("user", "project", "local")
_FILE_FORMATS = ("claude-settings", "agy-settings", "cursor-cli-config", "codex-rules")
_TRUST_FORMATS = ("claude-projects", "trusted-workspaces")
_ATTRIBUTION_FORMATS = ("claude-attribution", "cursor-attribution")
_GUARD_IDS = ("git-hooks", "folder-trust", "attribution-off")
_SOURCE_KINDS = ("session-denial", "agents-md", "team-memory", "settings-deny")
_MATCH_KINDS = ("prefix", "word")
_ENTRY_LIMIT = 160
#: What Claude Code's documented ``attribution`` object holds when both the commit trailer and the pull-request text are off.
_CLAUDE_ATTRIBUTION_OFF: dict[str, Any] = {"commit": "", "pr": "", "sessionUrl": False}


def baseline_enabled() -> bool:
    """The flag ``pyforge.steward.machine_baseline``: off, the session check keeps its eight rows and setup its steps."""
    return read_boolean(FLAG_KEY, default=False)


class PolicyError(PyforgeError, ValueError):
    """The policy file cannot be read or holds a row this module does not know."""


@dataclass(frozen=True)
class SettingsFile:
    harness: str
    name: str
    layer: str
    path: str
    fmt: str


@dataclass(frozen=True)
class ForbiddenAllow:
    id: str
    command: tuple[str, ...]
    match: str
    source: str
    why: str


@dataclass(frozen=True)
class Guard:
    id: str
    harness: str = ""
    name: str = ""
    path: str = ""
    fmt: str = ""
    install: bool = False
    create: bool = False
    operator_step: str = ""
    doc: str = ""


@dataclass(frozen=True)
class Policy:
    files: tuple[SettingsFile, ...]
    forbidden: tuple[ForbiddenAllow, ...]
    guards: tuple[Guard, ...]


def _text(table: dict[str, Any], key: str, where: str, *, choices: tuple[str, ...] = ()) -> str:
    value = table.get(key)
    if not isinstance(value, str) or not value.strip():
        raise PolicyError(f"{where}: `{key}` must be a non-empty string")
    if choices and value not in choices:
        raise PolicyError(f"{where}: `{key}` is {value!r}, not one of {', '.join(choices)}")
    return value


def _rows(data: dict[str, Any], key: str) -> list[dict[str, Any]]:
    rows = data.get(key, [])
    if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
        raise PolicyError(f"`{key}` must be an array of tables")
    return rows


def _guard_of(row: dict[str, Any], where: str) -> Guard:
    guard_id = _text(row, "id", where, choices=_GUARD_IDS)
    if guard_id == "git-hooks":
        return Guard(id=guard_id)
    formats = _TRUST_FORMATS if guard_id == "folder-trust" else _ATTRIBUTION_FORMATS
    install = row.get("install", False)
    create = row.get("create", False)
    if not isinstance(install, bool) or not isinstance(create, bool):
        raise PolicyError(f"{where}: `install` and `create` must be booleans")
    fmt = _text(row, "format", where, choices=formats)
    if install and fmt != "claude-attribution":
        raise PolicyError(f"{where}: only a documented setting is installed, and `{fmt}` has none")
    return Guard(
        id=guard_id,
        harness=_text(row, "harness", where),
        name=_text(row, "name", where),
        path=_text(row, "path", where),
        fmt=fmt,
        install=install,
        create=create,
        operator_step=_text(row, "operator_step", where),
        doc=str(row.get("doc", "")),
    )


def load_policy(root: Path) -> Policy | None:
    """The policy of the checkout at ``root``; ``None`` when it holds no policy file; a :class:`PolicyError` when the
    file does not read or holds a row this module does not know."""
    path = root / POLICY_RELATIVE_PATH
    if not path.is_file():
        return None
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as exc:
        raise PolicyError(f"{POLICY_RELATIVE_PATH.as_posix()} cannot be read: {exc}") from exc
    files = tuple(
        SettingsFile(
            harness=_text(row, "harness", f"file #{n}"),
            name=_text(row, "name", f"file #{n}"),
            layer=_text(row, "layer", f"file #{n}", choices=_LAYERS),
            path=_text(row, "path", f"file #{n}"),
            fmt=_text(row, "format", f"file #{n}", choices=_FILE_FORMATS),
        )
        for n, row in enumerate(_rows(data, "file"), 1)
    )
    forbidden = tuple(
        ForbiddenAllow(
            id=_text(row, "id", f"forbidden_allow #{n}"),
            command=tuple(shlex.split(_text(row, "command", f"forbidden_allow #{n}"))),
            match=str(row.get("match", "prefix")),
            source=_text(row, "source", f"forbidden_allow #{n}"),
            why=_text(row, "why", f"forbidden_allow #{n}"),
        )
        for n, row in enumerate(_rows(data, "forbidden_allow"), 1)
    )
    for rule in forbidden:
        if rule.match not in _MATCH_KINDS:
            raise PolicyError(
                f"forbidden_allow {rule.id}: `match` is {rule.match!r}, not one of {', '.join(_MATCH_KINDS)}"
            )
        if rule.source.partition(":")[0] not in _SOURCE_KINDS or not rule.source.partition(":")[2]:
            raise PolicyError(f"forbidden_allow {rule.id}: `source` must be <{'|'.join(_SOURCE_KINDS)}>:<reference>")
    guards = tuple(_guard_of(row, f"guard #{n}") for n, row in enumerate(_rows(data, "guard"), 1))
    return Policy(files=files, forbidden=forbidden, guards=guards)


# ---- reading a harness's settings --------------------------------------------------------------------------------


@dataclass
class _Read:
    """One settings file as read: only the lists and keys the check uses; nothing else of the file is kept."""

    spec: SettingsFile
    label: str
    allow: list[str] = field(default_factory=list)
    deny: list[str] = field(default_factory=list)
    soft_deny: list[str] = field(default_factory=list)
    attribution: Any = None
    has_attribution: bool = False
    include_co_authored_by: Any = None


def _strings(value: object) -> list[str]:
    return [item for item in value if isinstance(item, str)] if isinstance(value, list) else []


def _locations(spec: SettingsFile, root: Path, home: Path, checkouts: list[str]) -> list[tuple[Path, str]]:
    """Each place a harness reads this settings file from, with the label a report prints for it (never an absolute path).

    The user layer is under the home folder, the project layer in the checkout. The local layer is the checkout's own file
    and, in a worktree, the main checkout's: Claude Code keeps ``.claude/settings.local.json`` at the main checkout's root
    (resolved through a worktree), still reads one left in the starting directory, and combines the rules of both. The main
    checkout's file comes first, because it applies when both set the same single-value key. ``checkouts`` is
    :func:`_checkout_roots` of ``root``, so a file reached twice is read once."""
    if spec.layer == "user":
        return [(home / spec.path, f"~/{spec.path}")]
    own = root / spec.path
    if spec.layer == "project":
        return [(own, spec.path)]
    places = [(own, spec.path)]
    seen = {own.resolve()}
    for checkout in checkouts:
        path = Path(checkout) / spec.path
        if path.resolve() not in seen:
            seen.add(path.resolve())
            places.insert(0, (path, f"{spec.path} (main checkout)"))
    return places


_CODEX_RULE_RE = re.compile(
    r'prefix_rule\(\s*pattern\s*=\s*\[(?P<words>[^\[\]]*)\]\s*,\s*decision\s*=\s*"(?P<decision>\w+)"'
)
_QUOTED_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')


def _read_one(spec: SettingsFile, path: Path, label: str) -> _Read | None:
    """The file's allow and deny entries, or ``None`` when it is absent. A file that cannot be read raises ``ValueError``
    naming the file and the kind of failure, never its text."""
    if not path.is_file():
        return None
    read = _Read(spec=spec, label=label)
    try:
        text = path.read_text(encoding="utf-8")
        if spec.fmt == "codex-rules":
            for rule in _CODEX_RULE_RE.finditer(text):
                entry = " ".join(_QUOTED_RE.findall(rule["words"]))
                if rule["decision"] == "allow":
                    read.allow.append(entry)
                elif rule["decision"] == "forbidden":
                    read.deny.append(entry)
            return read
        data = json.loads(text)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"{read.label} cannot be read ({type(exc).__name__})") from exc
    if not isinstance(data, dict):
        raise ValueError(f"{read.label} cannot be read (not a JSON object)")
    perms = data.get("permissions")
    perms = perms if isinstance(perms, dict) else {}
    read.allow, read.deny = _strings(perms.get("allow")), _strings(perms.get("deny"))
    if spec.fmt == "claude-settings":
        auto = data.get("autoMode")
        read.soft_deny = [
            s for s in _strings(auto.get("soft_deny") if isinstance(auto, dict) else None) if s != "$defaults"
        ]
        read.has_attribution = "attribution" in data
        read.attribution = data.get("attribution")
        read.include_co_authored_by = data.get("includeCoAuthoredBy")
    elif spec.fmt == "cursor-cli-config":
        read.has_attribution = "attribution" in data
        read.attribution = data.get("attribution")
    return read


def _read_all(policy: Policy, root: Path, home: Path) -> tuple[list[_Read], list[str]]:
    reads: list[_Read] = []
    unreadable: list[str] = []
    checkouts = _checkout_roots(root) if any(spec.layer == "local" for spec in policy.files) else []
    for spec in policy.files:
        for path, label in _locations(spec, root, home, checkouts):
            try:
                read = _read_one(spec, path, label)
            except ValueError as exc:
                unreadable.append(str(exc))
                continue
            if read is not None:
                reads.append(read)
    return reads, unreadable


# ---- an allow entry's command ----------------------------------------------------------------------------------------

_WRAPPER_RE = re.compile(r"^\s*(?:Bash|command|Shell)\((?P<body>.*)\)\s*$", re.DOTALL)
_ENV_WORD_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")


def entry_words(entry: str, *, wrapped: bool = True) -> list[str]:
    """The command words an allow or deny entry names, after its wrapper (``Bash(...)``, ``command(...)``,
    ``Shell(...)``), any leading ``VAR=value`` words and a trailing wildcard (``*`` or ``:*``). An entry of another
    kind (a tool name, a ``WebFetch(...)`` rule) names no command: ``[]``."""
    match = _WRAPPER_RE.match(entry)
    if match is None and wrapped:
        return []
    body = match["body"] if match else entry
    try:
        words = shlex.split(body)
    except ValueError:
        words = body.split()
    while words and _ENV_WORD_RE.match(words[0]):
        words.pop(0)
    if words and words[-1].endswith(":*"):
        words[-1] = words[-1][:-2]
    while words and words[-1] == "*":
        words.pop()
    return words


_SUDO_OPTIONS_WITH_A_VALUE = ("-u", "-g", "--user", "--group")
_GIT_OPTIONS_WITH_A_VALUE = ("-C", "-c")


def _command_run(words: list[str]) -> list[str]:
    """The command an entry runs, once the words that do not change what it runs are taken off: a leading ``sudo`` and
    its options, git's ``-C <dir>`` and ``-c <key=value>``, and ``gh api``'s ``--method`` spelling of ``-X``."""
    words = list(words)
    if words[:1] == ["sudo"]:
        del words[0]
        while words and words[0].startswith("-"):
            del words[: 2 if words[0] in _SUDO_OPTIONS_WITH_A_VALUE else 1]
    if words[:1] == ["git"]:
        rest = words[1:]
        while len(rest) >= 2 and rest[0] in _GIT_OPTIONS_WITH_A_VALUE:
            del rest[:2]
        words = ["git", *rest]
    if words[:2] == ["gh", "api"]:
        spelled: list[str] = []
        for word in words:
            if word.startswith("--method="):
                spelled += ["-X", word.partition("=")[2]]
            else:
                spelled.append("-X" if word == "--method" else word)
        words = spelled
    return words


def _forbids(rule: ForbiddenAllow, words: list[str]) -> bool:
    command = list(rule.command)
    if rule.match == "word":
        return any(word == command[0] or word.endswith(f"/{command[0]}") for word in words)
    words = _command_run(words)
    return bool(words) and words[: len(command)] == command


def _shown(entry: str) -> str:
    """An entry as printed: credential shapes redacted and a long entry cut."""
    try:
        from .keys import redact_secret_shapes  # noqa: PLC0415 -- the one redaction table, loaded only to print

        entry = redact_secret_shapes(entry)
    except ImportError:
        entry = "<entry withheld: the redaction table did not load>"
    entry = " ".join(entry.split())
    return entry if len(entry) <= _ENTRY_LIMIT else f"{entry[: _ENTRY_LIMIT - 3]}..."


def _allow_items(policy: Policy, reads: list[_Read]) -> list[str]:
    items: list[str] = []
    for read in reads:
        wrapped = read.spec.fmt != "codex-rules"
        for entry in read.allow:
            words = entry_words(entry, wrapped=wrapped)
            items += [
                f"{read.spec.name} {read.label}: {_shown(entry)} -- `{' '.join(rule.command)}` is forbidden: "
                f"{rule.why} ({rule.source})"
                for rule in policy.forbidden
                if _forbids(rule, words)
            ]
    return items


# ---- denials -----------------------------------------------------------------------------------------------------------


def _denial_key(entry: str, *, wrapped: bool) -> str:
    words = entry_words(entry, wrapped=wrapped)
    return " ".join(words) if words else " ".join(entry.split()).lower()


def _denial_items(reads: list[_Read]) -> list[str]:
    repo = {
        _denial_key(entry, wrapped=True)
        for read in reads
        if read.spec.layer == "project"
        for entry in (*read.deny, *read.soft_deny)
    }
    items: list[str] = []
    for read in reads:
        if read.spec.layer == "project":
            continue
        wrapped = read.spec.fmt != "codex-rules"
        for entry in (*read.deny, *read.soft_deny):
            if _denial_key(entry, wrapped=wrapped) not in repo:
                items.append(f"{read.spec.name} {read.label}: {_shown(entry)}")
    return items


# ---- guards ------------------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class _GuardItem:
    guard: str
    harness: str
    text: str
    install: bool = False


def _checkout_roots(root: Path) -> list[str]:
    """The paths Claude Code may key this checkout's trust on: the checkout, and the main checkout of a worktree (its
    documented rule: in a worktree it uses the main checkout's root)."""
    roots = [root, root.resolve()]
    try:
        done = PosixProcess().run(
            ["git", "-C", str(root), "rev-parse", "--path-format=absolute", "--git-common-dir"],
            cwd=root,
            timeout_s=20,
        )
    except ProcessError:
        return list(dict.fromkeys(str(path) for path in roots))
    common = Path(done.stdout.strip()) if done.returncode == 0 and done.stdout.strip() else None
    if common is not None and common.name == ".git":
        roots.append(common.parent)
    return list(dict.fromkeys(str(path) for path in roots))


def _state_file(path: Path, label: str, unreadable: list[str]) -> dict[str, Any] | None:
    """A harness's state file (its folder-trust grants), or ``None`` when it is absent or cannot be read: a file that
    cannot be read is named in ``unreadable`` (its kind of failure, never its text)."""
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        unreadable.append(f"{label} cannot be read ({type(exc).__name__})")
        return None
    if not isinstance(data, dict):
        unreadable.append(f"{label} cannot be read (not a JSON object)")
        return None
    return data


def _is_trusted(guard: Guard, state: dict[str, Any], root: Path) -> bool:
    if guard.fmt == "claude-projects":
        projects = state.get("projects")
        projects = projects if isinstance(projects, dict) else {}
        return any(
            isinstance(projects.get(path), dict) and projects[path].get("hasTrustDialogAccepted") is True
            for path in _checkout_roots(root)
        )
    # A listed workspace trusts what is under it, by its own path: no rule of the harness's is documented that trusts a
    # worktree through its main checkout, and a fresh worktree ran without the project's hooks on that assumption.
    candidates = [root, root.resolve()]
    listed = [
        os.path.realpath(os.path.expanduser(entry))
        for entry in _strings(state.get("trustedWorkspaces"))
        if entry.strip()
    ]
    return any(os.path.commonpath([entry, os.path.realpath(path)]) == entry for entry in listed for path in candidates)


def _claude_attribution_off(layers: list[_Read]) -> bool:
    """Whether Claude Code adds neither a commit trailer nor pull-request text, by the documented rules: the highest
    layer (local, then project, then user) that sets a part decides it; ``false`` sets both parts off; the deprecated
    ``includeCoAuthoredBy: false`` counts only while neither part is set anywhere."""
    commit: Any = None
    pr: Any = None
    legacy: Any = None
    for read in layers:
        value = read.attribution
        if read.has_attribution and value is False:
            commit, pr = ("" if commit is None else commit), ("" if pr is None else pr)
        elif isinstance(value, dict):
            commit = value["commit"] if commit is None and isinstance(value.get("commit"), str) else commit
            pr = value["pr"] if pr is None and isinstance(value.get("pr"), str) else pr
        if legacy is None and isinstance(read.include_co_authored_by, bool):
            legacy = read.include_co_authored_by
    part_set = commit is not None or pr is not None
    commit_off = commit == "" if commit is not None else (not part_set and legacy is False)
    pr_off = pr == "" if pr is not None else (not part_set and legacy is False)
    return commit_off and pr_off


def _cursor_attribution_off(read: _Read | None) -> bool:
    value = read.attribution if read is not None else None
    return (
        isinstance(value, dict)
        and value.get("attributeCommitsToAgent") is False
        and value.get("attributePRsToAgent") is False
    )


def _attribution_installed(guard: Guard, home: Path) -> bool:
    path = home / guard.path
    return path.is_file() or (guard.create and path.parent.is_dir())


def _attribution_is_off(guard: Guard, reads: list[_Read]) -> bool:
    mine = [
        read
        for read in reads
        if read.spec.fmt == ("claude-settings" if guard.fmt == "claude-attribution" else "cursor-cli-config")
    ]
    if guard.fmt == "claude-attribution":
        order = {"local": 0, "project": 1, "user": 2}
        return _claude_attribution_off(sorted(mine, key=lambda read: order[read.spec.layer]))
    return _cursor_attribution_off(mine[0] if mine else None)


def _git_hooks_item(root: Path) -> _GuardItem | None:
    """The git hooks guard when the hook set is not installed. Setup installs it (its ``hooks`` step, ``pre-commit
    install``) when the checkout holds the hook config, so then it is an ``install`` item and a dry run, which says it
    would run that step, does not list it again as a guard setup does not install."""
    from .bootstrap import _PRE_COMMIT_CONFIG_RELATIVE_PATH  # noqa: PLC0415 -- bootstrap imports this module lazily
    from .session import _git_hooks_finding  # noqa: PLC0415 -- session imports this module for its rows

    finding = _git_hooks_finding(root)
    if finding.ok:
        return None
    return _GuardItem(
        "git-hooks",
        "git",
        f"git hooks: {finding.detail} -- run `{finding.remedy}`",
        install=(root / _PRE_COMMIT_CONFIG_RELATIVE_PATH).is_file(),
    )


def _guard_items(policy: Policy, reads: list[_Read], root: Path, home: Path, unreadable: list[str]) -> list[_GuardItem]:
    items: list[_GuardItem] = []
    for guard in policy.guards:
        if guard.id == "git-hooks":
            item = _git_hooks_item(root)
            if item is not None:
                items.append(item)
        elif guard.id == "folder-trust":
            state = _state_file(home / guard.path, f"~/{guard.path}", unreadable)
            if state is not None and not _is_trusted(guard, state, root):
                items.append(
                    _GuardItem(
                        guard.id,
                        guard.harness,
                        f"folder trust ({guard.name}): this checkout is not trusted, so the harness runs none of "
                        f"its hooks -- operator step: {guard.operator_step}",
                    )
                )
        elif _attribution_installed(guard, home) and not _attribution_is_off(guard, reads):
            how = "run `steward setup`" if guard.install else f"operator step: {guard.operator_step}"
            items.append(
                _GuardItem(
                    guard.id,
                    guard.harness,
                    f"attribution ({guard.name}): the harness adds its own commit and pull-request attribution -- {how}",
                    install=guard.install,
                )
            )
    return items


# ---- the three rows ------------------------------------------------------------------------------------------------------


@dataclass(frozen=True)
class BaselineRow:
    """One report row: ``items`` is empty when the machine departs from the policy nowhere the row looks."""

    name: str
    detail: str
    items: tuple[str, ...] = ()
    remedy: str | None = None
    ok: bool = True


_ALLOW_REMEDY = "remove the allow from that file by hand: steward reads a user-level file and never edits one"
_GUARD_REMEDY = "`steward setup` installs what it can by a documented setting; folder trust stays the operator's step"
_DENIAL_REMEDY = "decide whether each belongs in the repository (a session_denials row or the checked-in settings)"


def _not_evaluated(why: str) -> tuple[BaselineRow, ...]:
    return tuple(BaselineRow(name=name, detail=f"not evaluated: {why}", ok=False) for name in ROW_NAMES)


def baseline_rows(root: Path, home: Path | None = None) -> tuple[BaselineRow, ...]:
    """The three rows for the checkout at ``root`` and the home folder (this process's, by default). Never raises for a
    file it cannot read: the file is named, and a row it would have changed says so."""
    try:
        home = home or Path.home()
        policy = load_policy(root)
    except (PolicyError, RuntimeError) as exc:
        return _not_evaluated(str(exc))
    if policy is None:
        return _not_evaluated(f"this checkout holds no {POLICY_RELATIVE_PATH.as_posix()}")
    reads, unreadable = _read_all(policy, root, home)
    allows, denials = _allow_items(policy, reads), _denial_items(reads)
    guards = [item.text for item in _guard_items(policy, reads, root, home, unreadable)]
    note = f"; {len(unreadable)} file(s) cannot be read: {'; '.join(unreadable)}" if unreadable else ""
    return (
        BaselineRow(
            ROW_ALLOWS,
            f"{len(allows)} allow(s) permit what the repository forbids{note}"
            if allows
            else f"no allow permits what the repository forbids ({len(reads)} settings file(s) read){note}",
            tuple(allows),
            _ALLOW_REMEDY if allows else None,
            ok=not allows,
        ),
        BaselineRow(
            ROW_GUARDS,
            f"{len(guards)} guard(s) missing on this machine{note}" if guards else f"no guard is missing{note}",
            tuple(guards),
            _GUARD_REMEDY if guards else None,
            ok=not guards,
        ),
        BaselineRow(
            ROW_DENIALS,
            f"{len(denials)} denial(s) are held on this machine and not in the checked-in settings{note}"
            if denials
            else f"no denial is held only on this machine{note}",
            tuple(denials),
            _DENIAL_REMEDY if denials else None,
            ok=not denials,
        ),
    )


# ---- what `steward setup` installs ---------------------------------------------------------------------------------------


@dataclass(frozen=True)
class BaselineWrite:
    """One baseline action, or the reason there was none: ``target`` is the file as ``~/...`` and never an absolute path."""

    harness: str
    target: str
    detail: str
    ok: bool = True
    remedy: str | None = None


def _indent_of(text: str) -> str | int:
    match = re.search(r'^([ \t]+)"', text, re.MULTILINE)
    if match is None:
        return 2
    return "\t" if match[1].startswith("\t") else len(match[1])


def _write_claude_attribution_off(path: Path) -> None:
    """Set Claude Code's documented ``attribution`` object off in the user's settings file: every other key stays, the
    file's indent and final newline stay, a symbolic link is written through, and the write is atomic."""
    real = path.resolve()
    if real.is_file():
        text = real.read_text(encoding="utf-8")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            raise ValueError("it is not valid JSON, so it was left as it was") from exc
        if not isinstance(data, dict):
            raise ValueError("it is not a JSON object, so it was left as it was")
        mode = stat.S_IMODE(real.stat().st_mode)
    else:
        text, data, mode = "", {}, None
    current = data.get("attribution")
    data["attribution"] = {**(current if isinstance(current, dict) else {}), **_CLAUDE_ATTRIBUTION_OFF}
    out = json.dumps(data, indent=_indent_of(text), ensure_ascii=False)
    atomic_write_text(real, out + ("\n" if text.endswith("\n") or not text else ""), mode=mode)


def install_baseline(
    root: Path, home: Path | None = None, *, dry_run: bool = False
) -> tuple[tuple[BaselineWrite, ...], tuple[str, ...]]:
    """What ``steward setup`` does for the baseline: the writes (or, under ``dry_run``, what each would write), and the
    guards still missing afterwards that setup does not install (folder trust, an undocumented attribution key).

    Only a guard the policy marks ``install = true`` is written, only where the harness is set up on this machine, and
    only while its attribution is on. Under ``dry_run`` nothing is written and no file is changed."""
    try:
        home = home or Path.home()
        policy = load_policy(root)
    except (PolicyError, RuntimeError) as exc:
        return (BaselineWrite("baseline", "", f"not installed: {exc}", ok=False),), ()
    if policy is None:
        return (), ()
    writes: list[BaselineWrite] = []
    for guard in (g for g in policy.guards if g.id == "attribution-off" and g.install):
        label = f"~/{guard.path}"
        if not _attribution_installed(guard, home):
            continue
        reads, _ = _read_all(policy, root, home)
        if _attribution_is_off(guard, reads):
            writes.append(BaselineWrite(guard.harness, label, f"{guard.name}: attribution is already off"))
        elif dry_run:
            writes.append(BaselineWrite(guard.harness, label, f"{guard.name}: would switch attribution off in {label}"))
        else:
            try:
                _write_claude_attribution_off(home / guard.path)
            except (OSError, ValueError) as exc:
                writes.append(
                    BaselineWrite(
                        guard.harness,
                        label,
                        f"{guard.name}: could not switch attribution off in {label}: {exc}",
                        ok=False,
                        remedy=f"operator step: {guard.operator_step}",
                    )
                )
            else:
                writes.append(
                    BaselineWrite(
                        guard.harness,
                        label,
                        f"{guard.name}: switched attribution off in {label} (documented: {guard.doc})",
                    )
                )
    reads, _ = _read_all(policy, root, home)
    remaining = tuple(
        item.text for item in _guard_items(policy, reads, root, home, []) if not (dry_run and item.install)
    )
    return tuple(writes), remaining
