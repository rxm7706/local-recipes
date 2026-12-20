"""Story 46.3 / SCRIBE-CAP-41 -- every team-memory record is held to the tree and to an enforcement line.

Operator ruling 2026-12-19 (ek), principles P2 and P4: every rule names what enforces it, and a record's cited paths
exist. This guard reads every live record under ``.agents/memory/`` (``feedback/``, ``project/`` and ``reference/``,
its description and its text; never ``archive/.claude/memory/``, never a hub, never ``MEMORY.md``) and names, for each
fault, the record and the cause:

* **A cited path that is gone.** A path is *cited* when a backticked span or a fenced line holds it, or a link targets
  it, and its first segment is a top-level entry of the tree (a ``:line`` suffix, however repeated or written
  ``:L12``, a ``#anchor``, a ``::test`` suffix and a trailing ``'s`` are cut first). A token holding a placeholder
  (``<name>``, ``*``, ``{``, ``$``) or a ``..`` is not a path. A path
  that does not exist is a finding, unless ``.gitignore`` covers it (a build folder, a runtime stub, a Tier-3 link:
  git neither tracks nor ships it, so no checkout can show it), or the closed list of
  ``test_team_memory_retired_names.py`` names it in a span that test reads: a record's description and a non-project
  record's *How to apply*. A retired name there is that test's to judge, with its own kept list, and a second verdict
  on the same text would only say it twice; a retired-named path in a *Why* paragraph, the lead paragraph or a project
  record's body is read by neither test unless this one judges it, so it is judged by existence like any other. This
  module reads that test's list and its *How to apply* reader through its own loader and copies none of it.
* **An enforcement line that is missing or wrong.** A ``feedback`` record carries exactly one line
  ``Enforcement: <tier> — <enforcer>``. The tier is ``detector`` (a detector ``scripts/detectors.py`` registers by its
  name, its doctor-source name or its pixi task, or the path of an existing ``test_*.py`` or ``*_check.py`` file inside
  the repository), ``hook`` (an id
  in ``docs/governance/guild-roster.json`` ``session_denials``) or ``prose`` (nothing but the record enforces it).
  Several enforcers are separated by commas, and every one must resolve. A ``project`` or ``reference`` record needs
  no line, but one that carries a line is judged the same way.

The kept list, ``data/team_memory_currency_kept.toml``, names each record the check lets through, with its reason: a
record that predates the tier rule and has no line yet (``holds = "enforcement"``), and a record kept as written that
cites a path the tree no longer has (``holds = "path"``, with the paths it ``cites``). It only shrinks: a row whose
record no longer needs it, or whose file is gone, is a finding too, and ``KEPT_ROW_LIMIT`` is the list's own bound.
A wrong line (two lines, a tier that is not one of three, an enforcer that does not resolve) is never kept: a record
that has a line must have a right one.

The module reads the repository's ``.agents/memory/``, so it is marked ``live_tree``; the repository root is resolved
only inside the live tests. Planted fixture trees prove each fault, beside a clean twin.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib
from collections.abc import Callable, Collection, Iterator, Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path, PurePosixPath
from types import ModuleType

import pytest

from pyforge.scribe.models import CAPTURE_TYPES, CaptureRecord, CaptureType, parse_capture_file

pytestmark = pytest.mark.live_tree

HERE = Path(__file__).resolve().parent
DATA_FILE = HERE / "data" / "team_memory_currency_kept.toml"
#: The module whose closed list of retired names this guard reads; it is loaded by path, never copied.
RETIRED_NAMES_TEST = HERE / "test_team_memory_retired_names.py"

TIERS = ("detector", "hook", "prose")
HOLDS = ("enforcement", "path")
#: The kept list's bound is the list: the number of rows it held when Story 46.3 landed. Lower it with the list; the
#: bound test fails when the list is shorter than its bound, so the list cannot grow back to a bound it left.
KEPT_ROW_LIMIT = 274
#: What the live reader must have found to judge anything: a wrong memory path, a registry the loader could not read
#: or a roster with no denials would otherwise judge nothing and pass.
RECORD_FLOOR = 200
DETECTOR_FLOOR = 20
DENIAL_FLOOR = 10

#: A finding's kind: the cited path, the missing line (the only kind the kept list lets through for a ``feedback``
#: record that predates the rule), or a line that is present and wrong (never kept).
PATH, NO_LINE, BAD_LINE = "path", "no-line", "bad-line"

_SPAN = re.compile(r"`([^`\n]+)`")
_LINK = re.compile(r"\[[^\]\n]*\]\(([^)\s]+)\)")
_FENCE = re.compile(r"^\s*```")
#: A token that is a pattern, a command word or a value, not one path: a placeholder, a glob, an assignment, a list.
_NOT_A_PATH = re.compile(r"[<>*?{}$\[\]\\|=@,~]|\.\.|…|://")
_LINE_SUFFIX = re.compile(r"(?::L?\d+(?:-L?\d+)?)+$")
_POSSESSIVE = ("'s", "\u2019s")
_LEAD = "\"'`(["
_TRAIL = "\"'`),.;:!?]"
_ENFORCEMENT = "Enforcement:"
_ENFORCEMENT_LINE = re.compile(r"^Enforcement: (?P<tier>\S+) — (?P<enforcer>\S.*)$")
_LINE_SHAPE = "Enforcement: <detector|hook|prose> — <enforcer>"
_ENFORCER_FILE = re.compile(r"test_[^/]*\.py|[^/]*_check\.py")


@dataclass(frozen=True)
class Finding:
    """One fault of one record: its path under ``.agents/memory/``, its kind, the path cited, and the words."""

    record: str
    kind: str
    cited: str
    text: str

    def __str__(self) -> str:
        return f"{self.record} {self.text}"


@dataclass(frozen=True)
class Kept:
    """One row of the kept list: a record, what it holds, the paths it cites (a ``path`` row), and why it is kept."""

    path: str
    holds: str
    cites: tuple[str, ...]
    reason: str


@dataclass(frozen=True)
class Registry:
    """What an enforcer names must be in: the detectors ``scripts/detectors.py`` registers and the session denials."""

    detectors: frozenset[str]
    denials: frozenset[str]


# ---------------------------------------------------------------- the rule


def _tokens(text: str) -> Iterator[str]:
    """Each whitespace-separated word of a backticked span or a fenced line, and each link target."""
    fenced = False
    for line in text.splitlines():
        if _FENCE.match(line):
            fenced = not fenced
        elif fenced:
            yield from line.split()
        else:
            for span in _SPAN.findall(line):
                yield from span.split()
            yield from _LINK.findall(line)


def _as_path(token: str) -> str | None:
    """The repository-relative path a token names, or ``None`` when it names none, or holds a placeholder."""
    token = token.lstrip(_LEAD).rstrip(_TRAIL).removesuffix(_POSSESSIVE[0]).removesuffix(_POSSESSIVE[1])
    token = _LINE_SUFFIX.sub("", token.split("#", 1)[0].split("::", 1)[0]).rstrip(_TRAIL)
    if not token or _NOT_A_PATH.search(token):
        return None
    token = token.removeprefix("./").rstrip("/")
    return token if "/" in token else None


def cited_paths(text: str, top_level: Collection[str]) -> list[str]:
    """Every repository path ``text`` cites, once each, in the order it first appears."""
    found: list[str] = []
    for token in _tokens(text):
        path = _as_path(token)
        if path is not None and path.split("/", 1)[0] in top_level and path not in found:
            found.append(path)
    return found


def _exists(root: Path, path: str) -> bool:
    try:
        return (root / path).exists()
    except OSError:  # a name too long for the file system names nothing that exists
        return False


#: The variables that point git at a repository: a hook sets them, and a command run for another folder must not read them.
_GIT_LOCATION = ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY")


def _git_env() -> dict[str, str]:
    return {name: value for name, value in os.environ.items() if name not in _GIT_LOCATION}


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str] | None:
    try:
        return subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=False, timeout=60, env=_git_env()
        )
    except OSError, subprocess.SubprocessError:
        return None


def _ignore_rule(root: Path, path: str) -> str | None:
    """The ``.gitignore`` rule that covers ``path``, tracked or not (``check-ignore --no-index``), or ``None``.

    A path that does not exist could be a folder, and a rule that ends in ``/`` (``node_modules/``) covers folders
    alone, so the path is asked twice: as written and with a trailing slash.
    """
    for candidate in (path, f"{path}/"):
        done = _git(root, "check-ignore", "--no-index", "-v", "--", candidate)
        if done is not None and done.returncode == 0 and done.stdout.strip():
            rule = done.stdout.split("\t", 1)[0].split(":", 2)[-1]
            if not rule.startswith("!"):
                return rule
    return None


def _holds_tracked_file(root: Path, path: str) -> bool:
    """Does the nearest folder of ``path`` that exists hold a tracked file? The root does, and so does a git failure."""
    folder = PurePosixPath(path).parent
    while folder != PurePosixPath(".") and not (root / folder).is_dir():
        folder = folder.parent
    if folder == PurePosixPath("."):
        return True
    done = _git(root, "ls-files", "--cached", "-z", "--", f"{folder}/")
    return done is None or done.returncode != 0 or bool(done.stdout)


#: The roots of local state that may sit beside tracked files, each a folder the checkout's tools fill and git ignores,
#: and each named for a cite the live tree makes. A gone path git ignores at or below one is no stale cite.
#: ``.pixi``: pixi's environments and build caches (``.pixi/build``, ``.pixi/meta-v0``); ``.pixi/config.toml`` is tracked,
#: and the rule ``.pixi/`` names no place, so this root is what keeps those two cites skipped.
#: ``.steward``: the steward station's run journals (``.steward/preflight-runs.jsonl``, ``.steward/preflight-skips.log``);
#: its inventories are tracked, and each journal has its own rule today.
#: ``docs-site/node_modules``: npm's install, which ``docs-site/node_modules/`` ignores as a folder, whether or not it is there.
LOCAL_STATE = (".pixi", ".steward", "docs-site/node_modules")


def _names_a_place(rule: str) -> bool:
    """Does an ignore rule name one place in the tree, as ``docs-site/node_modules/`` or ``conf/**/*credentials*`` do?

    A rule that holds a ``/`` besides a trailing one is anchored or path-specific, unless it begins with ``**/`` (that is
    a name at any depth: ``**/[Pp]ackages/*``) or ends with ``/*`` or ``/**`` (the contents of a folder, with the files
    git tracks there re-included or forced: ``.vscode/*``, ``/.agents/*``).
    """
    body = rule.rstrip("/")
    return "/" in body and not body.startswith("**/") and not body.endswith(("/*", "/**"))


def git_ignored(root: Path, local_state: Sequence[str] = LOCAL_STATE) -> Callable[[str], bool]:
    """A predicate: may a gone path be left unjudged because ``.gitignore`` covers it?

    Not every ignored path is a path that no checkout can show. The repository's own ``.gitignore`` ignores any folder
    named ``work/``, ``build/`` or ``lib/`` and any ``*.spec`` file, at every depth, and the contents of ``.vscode/``,
    ``.agents/`` and ``.cursor/`` beside the files it tracks there, so a stale path under ``docs/``, ``scripts/`` or
    ``.cursor/`` that one of those rules happens to cover would pass unjudged. A covered path is skipped in three cases:

    * it is at or below a root of ``local_state`` (``LOCAL_STATE``, each root named with its reason): local state that
      sits beside tracked files, which no name rule can tell from an authored folder such as ``.cursor/``;
    * the rule that covers it names one place (``_names_a_place``): ``.steward/preflight-runs.jsonl``, the Tier-3 link,
      the atlas package's credentials stub, an anchored ``/local-only/``; or
    * the nearest folder of it that exists holds no tracked file: a build or cache folder (the one case that reads the
      disk, so it can differ between a checkout that has the folder and one that has not).

    Anything else, a name rule at depth or a folder's contents beside tracked files, skips nothing.
    """

    def ignored(path: str) -> bool:
        rule = _ignore_rule(root, path)
        if rule is None:
            return False
        if any(path == base or path.startswith(f"{base}/") for base in local_state) or _names_a_place(rule):
            return True
        return not _holds_tracked_file(root, path)

    return ignored


def _resolve_detector(item: str, root: Path, registry: Registry) -> bool:
    """A name ``scripts/detectors.py`` registers, or the path of a ``test_*.py`` or ``*_check.py`` file inside ``root``."""
    if "/" in item or item.endswith(".py"):
        file = (root / item).resolve()
        return (
            file.is_relative_to(root.resolve()) and _ENFORCER_FILE.fullmatch(file.name) is not None and file.is_file()
        )
    return item in registry.detectors


def _enforcement_findings(rel: str, kind: str, text: str, root: Path, registry: Registry) -> list[Finding]:
    """The faults of a record's ``Enforcement:`` line; a ``feedback`` record must carry exactly one."""
    lines = [line for line in text.splitlines() if line.startswith(_ENFORCEMENT)]
    if not lines:
        if kind != "feedback":
            return []
        message = f"has no `{_ENFORCEMENT}` line; a feedback record ends with `{_LINE_SHAPE}`"
        return [Finding(rel, NO_LINE, "", message)]
    if len(lines) > 1:
        return [Finding(rel, BAD_LINE, "", f"has {len(lines)} `{_ENFORCEMENT}` lines; it must have exactly one")]
    parsed = _ENFORCEMENT_LINE.match(lines[0])
    if parsed is None:
        return [
            Finding(rel, BAD_LINE, "", f"has an `{_ENFORCEMENT}` line that does not read `{_LINE_SHAPE}`: {lines[0]!r}")
        ]
    tier, enforcer = parsed["tier"], parsed["enforcer"]
    if tier not in TIERS:
        return [
            Finding(rel, BAD_LINE, "", f"names the enforcement tier `{tier}`, which is not one of {', '.join(TIERS)}")
        ]
    items = [item.strip() for item in enforcer.split(",")]
    if tier == "detector":
        return [
            Finding(
                rel,
                BAD_LINE,
                "",
                f"names the detector `{item}`, which scripts/detectors.py does not register and which is no test_*.py or *_check.py file "
                "inside the repository",
            )
            for item in items
            if not _resolve_detector(item, root, registry)
        ]
    if tier == "hook":
        return [
            Finding(
                rel,
                BAD_LINE,
                "",
                f"names the session denial `{item}`, which docs/governance/guild-roster.json does not list under "
                "session_denials",
            )
            for item in items
            if item not in registry.denials
        ]
    return []


def record_findings(
    root: Path,
    memory: Path,
    registry: Registry,
    retired: Sequence[re.Pattern[str]],
    ignored: Callable[[str], bool],
) -> tuple[list[Finding], int]:
    """Every fault of every live record under ``memory``, and how many records were read."""
    top_level = {entry.name for entry in root.iterdir() if entry.name != ".git"}
    findings: list[Finding] = []
    read = 0
    for kind in CAPTURE_TYPES:
        for path in sorted((memory / kind).glob("*.md")):
            rel = f"{kind}/{path.name}"
            try:
                record = parse_capture_file(path)
            except ValueError as exc:
                findings.append(Finding(rel, BAD_LINE, "", f"could not be read, so its text was not judged: {exc}"))
                continue
            read += 1
            retired_judged = set(cited_paths(retired_names_text(kind, record), top_level))
            for cited in cited_paths(f"{record.description}\n{record.text}", top_level):
                if _exists(root, cited) or ignored(cited):
                    continue
                if cited in retired_judged and any(pattern.search(cited) for pattern in retired):
                    continue  # a retired name in a span the retired-names test reads is that test's to judge
                findings.append(Finding(rel, PATH, cited, f"cites `{cited}`, which does not exist in the tree"))
            findings += _enforcement_findings(rel, kind, record.text, root, registry)
    return findings, read


# ---------------------------------------------------------------- the kept list


def load_kept(data_file: Path) -> list[Kept]:
    """The kept list from the data file."""
    data = tomllib.loads(data_file.read_text(encoding="utf-8"))
    return [
        Kept(row["path"], row.get("holds", ""), tuple(row.get("cites", [])), row.get("reason", ""))
        for row in data.get("kept", [])
    ]


def _kept_row_findings(kept: Sequence[Kept]) -> tuple[dict[tuple[str, str], Kept], list[str]]:
    rows: dict[tuple[str, str], Kept] = {}
    findings: list[str] = []
    for row in kept:
        key = (row.path, row.holds)
        if key in rows:
            findings.append(f"kept row {row.path} ({row.holds}) is listed twice")
        rows[key] = row
        if not row.reason.strip():
            findings.append(f"kept row {row.path} ({row.holds}) gives no reason")
        if row.holds not in HOLDS:
            findings.append(f"kept row {row.path} holds {row.holds!r}, not one of {', '.join(HOLDS)}")
        elif row.holds == "path" and not row.cites:
            findings.append(f"kept row {row.path} holds a path and cites none")
        elif row.holds == "enforcement" and row.cites:
            findings.append(f"kept row {row.path} holds the missing line and must cite no path")
    return rows, findings


def kept_findings(memory: Path, findings: Sequence[Finding], kept: Sequence[Kept]) -> list[str]:
    """What the kept list does not hold, as one line each, and every kept row that holds nothing now."""
    rows, report = _kept_row_findings(kept)
    used: dict[tuple[str, str], set[str]] = {}
    for finding in findings:
        if finding.kind == NO_LINE:
            row = rows.get((finding.record, "enforcement"))
            held = row is not None
        elif finding.kind == PATH:
            row = rows.get((finding.record, "path"))
            held = row is not None and finding.cited in row.cites
        else:
            row, held = None, False
        if held and row is not None:
            used.setdefault((row.path, row.holds), set()).add(finding.cited)
        else:
            report.append(str(finding))
    for key, row in rows.items():
        if not (memory / row.path).is_file():
            report.append(f"kept row {row.path} ({row.holds}): the file no longer exists; remove the row")
        elif key not in used:
            report.append(f"kept row {row.path} ({row.holds}): the record no longer needs it; remove the row")
        else:
            report += [
                f"kept row {row.path} cites `{cited}`, which the record no longer cites as missing; remove it"
                for cited in row.cites
                if cited not in used[key]
            ]
    return report


# ---------------------------------------------------------------- the readers of the live tree


def _load_module(name: str, path: Path) -> ModuleType:
    """A module loaded from its file, kept in ``sys.modules`` so a dataclass in it resolves its own annotations."""
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None, f"cannot load {path}"
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


@cache
def retired_module() -> ModuleType:
    """The retired-names test, loaded by path: its loader, its matcher and its *How to apply* reader are read, not copied."""
    return _load_module("_team_memory_retired_names_reader", RETIRED_NAMES_TEST)


@cache
def retired_patterns() -> tuple[re.Pattern[str], ...]:
    """The closed list of retired names, each as the retired-names test matches it, read through that test's loader."""
    module = retired_module()
    retired, _ = module.load(module.DATA_FILE)
    return tuple(entry.pattern() for entry in retired)


def retired_names_text(kind: str, record: CaptureRecord) -> str:
    """The text of a record the retired-names test judges: its description, and a non-project record's *How to apply*.

    That test reads nothing else of a record (a *Why* paragraph, the lead paragraph and a project record's body stay as
    written), so a gone path a retired name matches is its to judge only in these spans; anywhere else this check
    judges it by existence like every other path.
    """
    text = record.description
    if kind != "project":
        text += "\n" + retired_module().how_to_apply(record.text)
    return text


@cache
def read_registry(root: Path) -> Registry:
    """The detectors ``scripts/detectors.py`` registers and the roster's session denials, read from ``root``."""
    detectors = _load_module("_team_memory_detectors_reader", root / "scripts" / "detectors.py")
    found, _ = detectors.discover()
    names = {row["name"] for row in found} | {row["task"] for row in found if row["task"]}
    for name, task in getattr(detectors, "_DOCTOR_SOURCE_TASKS", ()):
        names |= {name, task}
    roster = json.loads((root / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))
    return Registry(frozenset(names), frozenset(row["id"] for row in roster["session_denials"]))


def read_floor_findings(registry: Registry, records: int) -> list[str]:
    """One line for each part the live reader must have found more of than it did."""
    findings: list[str] = []
    if records < RECORD_FLOOR:
        findings.append(f"the reader judged {records} record(s), fewer than the {RECORD_FLOOR} it must judge")
    if len(registry.detectors) < DETECTOR_FLOOR:
        findings.append(
            f"scripts/detectors.py registered {len(registry.detectors)} name(s), fewer than {DETECTOR_FLOOR}"
        )
    if len(registry.denials) < DENIAL_FLOOR:
        findings.append(f"the roster lists {len(registry.denials)} session denial(s), fewer than {DENIAL_FLOOR}")
    return findings


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".agents" / "memory").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .agents/memory)")


def live_findings(root: Path) -> list[str]:
    """Every fault of the live team memory the kept list does not hold, floors included."""
    memory = root / ".agents" / "memory"
    registry = read_registry(root)
    found, records = record_findings(root, memory, registry, retired_patterns(), git_ignored(root))
    return kept_findings(memory, found, load_kept(DATA_FILE)) + read_floor_findings(registry, records)


def test_live_team_memory_is_current() -> None:
    findings = live_findings(_repo_root())
    assert not findings, "live team memory cites a gone path or carries no enforcement line:\n" + "\n".join(findings)


# ---------------------------------------------------------------- the data file


def test_the_kept_list_stays_within_its_bound() -> None:
    kept = load_kept(DATA_FILE)
    assert len(kept) <= KEPT_ROW_LIMIT, (
        f"the kept list holds {len(kept)} rows; Story 46.3 bounds it at {KEPT_ROW_LIMIT}"
    )
    assert len(kept) >= KEPT_ROW_LIMIT, (
        f"the kept list holds {len(kept)} rows and its bound {KEPT_ROW_LIMIT}: lower the bound with the list, so the "
        "list cannot grow back to a bound it left"
    )


def test_each_kept_row_names_a_record_and_a_reason() -> None:
    kept = load_kept(DATA_FILE)
    _, findings = _kept_row_findings(kept)
    assert not findings, "\n".join(findings)
    assert all(row.path.split("/", 1)[0] in CAPTURE_TYPES for row in kept)


def test_the_live_registry_and_closed_list_are_read() -> None:
    root = _repo_root()
    registry = read_registry(root)
    assert {"spec-surface", "flag_gate_check", "hunk-survival"} <= registry.detectors
    assert {"git-push-to-main", "gh-pr-merge-squash"} <= registry.denials
    assert any(pattern.search("SPEC.md") for pattern in retired_patterns())


def test_gitignore_covers_the_tier_3_link_and_a_folder_rule_and_not_a_tracked_script() -> None:
    ignored = git_ignored(_repo_root())
    assert ignored("_bmad-output/implementation-artifacts")
    assert ignored("docs-site/node_modules"), (
        "a rule that ends in / covers a folder that is not there to be asked as one"
    )
    assert not ignored("scripts/detectors.py")


@pytest.mark.parametrize(
    "path",
    [
        "docs/work/x.md",
        "docs/build/x.md",
        "scripts/lib/x.py",
        "docs/gone.spec",
        ".cursor/rules/gone.mdc",
        ".cursor/hooks/gone.json",
        ".vscode/gone.json",
        ".agents/rules/gone.md",
        "docs/packages/x.md",
    ],
)
def test_a_generic_or_contents_rule_does_not_hide_a_gone_path_beside_tracked_files(path: str) -> None:
    """The repository's own .gitignore ignores any work/, build/ or lib/ folder, any *.spec file and any packages/ folder
    at every depth, and it ignores the contents of .vscode/, .agents/ and .cursor/ beside the files it tracks there."""
    assert not git_ignored(_repo_root())(path)


@pytest.mark.parametrize(
    "path",
    [
        ".steward/preflight-runs.jsonl",
        ".steward/preflight-skips.log",
        "docs-site/node_modules",
        ".pixi/build",
        ".pixi/meta-v0",
        "_bmad-output/implementation-artifacts",
        "src/shared/packages/pyforge-atlas/conf/local/credentials.yml",
    ],
)
def test_a_rule_for_one_place_or_a_local_state_root_hides_a_path_there(path: str) -> None:
    assert git_ignored(_repo_root())(path)


def _scratch_repo(root: Path) -> None:
    """A git repository at ``root``: generic folder rules, a path-specific rule and an anchored one."""
    env = _git_env()
    (root / ".gitignore").write_text(
        "work/\nbuild/\nlib/\n*.spec\n/local-only/\ndocs/generated/\n.cache/\n.local/\nkeepsome/*\n**/pkg/*\n",
        encoding="utf-8",
    )
    paths = ("docs/keep.md", "scripts/keep.py", "docs/work/tracked.md", ".cache/seed", ".local/config.toml")
    for path in (*paths, "keepsome/a.md"):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("x\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True, env=env)
    subprocess.run(["git", "add", ".gitignore", "docs/keep.md", "scripts/keep.py"], cwd=root, check=True, env=env)
    forced = ["add", "-f", "docs/work/tracked.md", ".local/config.toml", "keepsome/a.md"]
    subprocess.run(["git", *forced], cwd=root, check=True, env=env)


@pytest.mark.parametrize(
    ("path", "hidden"),
    [
        ("docs/build/x.md", False),
        ("scripts/lib/x.py", False),
        ("docs/gone.spec", False),
        ("docs/work/x.md", False),
        ("docs/nothing.md", False),
        ("local-only/x.md", True),
        ("docs/generated/x.md", True),
        (".cache/y", True),
        (".cache/deep/y", True),
        (".local/cache/y", False),
        ("keepsome/gone.md", False),
        ("docs/pkg/x.md", False),
    ],
    ids=[
        "generic-build-beside-tracked",
        "generic-lib-beside-tracked",
        "generic-file-glob",
        "generic-work-folder-that-holds-a-tracked-file",
        "no-rule",
        "anchored-rule",
        "path-specific-rule",
        "generic-folder-that-holds-no-tracked-file",
        "below-a-generic-folder-that-holds-none",
        "generic-rule-for-a-root-level-folder-that-holds-a-tracked-file",
        "contents-rule-beside-a-tracked-file",
        "rule-that-begins-with-two-stars",
    ],
)
def test_an_ignored_path_is_skipped_only_by_a_rule_for_its_place_or_in_an_untracked_folder(
    path: str, hidden: bool, tmp_path: Path
) -> None:
    _scratch_repo(tmp_path)
    assert git_ignored(tmp_path)(path) is hidden


@pytest.mark.parametrize(
    ("path", "hidden"),
    [(".local/cache/y", True), ("docs/work/x.md", False), (".localx/y", False)],
    ids=["below-a-named-root", "beside-tracked-files", "a-longer-name"],
)
def test_a_named_local_state_root_skips_an_ignored_path_below_it(path: str, hidden: bool, tmp_path: Path) -> None:
    _scratch_repo(tmp_path)
    assert git_ignored(tmp_path, local_state=(".local",))(path) is hidden


# ---------------------------------------------------------------- how a path is cited


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("see `docs/a.md` first", ["docs/a.md"]),
        ("run `python scripts/x.py --flag docs/b.md`", ["scripts/x.py", "docs/b.md"]),
        ("see `docs/a.md:12` and `docs/a.md:3-9`", ["docs/a.md"]),
        ("see `docs/a.md#section` and `tests/t.py::test_x`", ["docs/a.md", "tests/t.py"]),
        ("see [the page](docs/a.md) and [web](https://example.com/docs/a.md)", ["docs/a.md"]),
        ("see `./docs/a.md`, `docs/dir/` and `(docs/c.md)`.", ["docs/a.md", "docs/dir", "docs/c.md"]),
        ("```\npython scripts/x.py docs/a.md\n```\nafter `docs/z.md`", ["scripts/x.py", "docs/a.md", "docs/z.md"]),
        ("see docs/a.md with no backtick", []),
        ("see `docs/<name>.md`, `docs/*.md`, `docs/{a,b}.md` and `$ROOT/docs/a.md`", []),
        ("see `docs/../a.md` and `~tmp/docs/a.md` and `/docs/a.md`", []),
        ("see `elsewhere/a.md`, `README.md` and `docs`", []),
        ("run `pixi run -e pyforge-guild lint-types`", []),
        ("see `--out=docs/a.md` and `docs/a.md,docs/b.md`", []),
        ("see `docs/a.md:12:3`, `docs/a.md:L12` and `docs/a.md:L12-L20`", ["docs/a.md"]),
        ("see `docs/a.md's` rule and `docs/b.md\u2019s` rule", ["docs/a.md", "docs/b.md"]),
    ],
    ids=[
        "backticked",
        "words-of-a-command",
        "line-suffix",
        "anchor-and-test-suffix",
        "link-target",
        "trims-the-edges",
        "fenced-line",
        "unbackticked",
        "placeholders",
        "parent-or-home",
        "not-top-level-or-one-segment",
        "no-path-in-a-command",
        "assignment-and-list",
        "repeated-and-l-line-suffixes",
        "possessive",
    ],
)
def test_a_path_is_cited_by_its_edges(text: str, expected: list[str]) -> None:
    assert cited_paths(text, {"docs", "scripts", "tests", "README.md"}) == expected


# ---------------------------------------------------------------- fixture trees


REGISTRY = Registry(
    detectors=frozenset({"spec-surface", "flag_gate_check", "capability-ledger-check"}),
    denials=frozenset({"git-push-to-main", "gh-pr-merge-squash"}),
)
_CLEAN: dict[CaptureType, str] = {"feedback": "a-rule", "project": "a-decision", "reference": "a-fact"}
_PROSE = "Enforcement: prose — this record"


def _ignored(path: str) -> bool:
    return path.startswith("scratch/")


def _record(
    kind: CaptureType, slug: str, body: str | None = None, line: str | None = None, description: str | None = None
) -> str:
    """A record; a ``feedback`` one ends with the prose line unless ``line`` says otherwise ('' for none)."""
    text = (
        body
        if body is not None
        else f"The {slug} rule.\n\n**Why:** it held on its date.\n\n**How to apply:** follow it."
    )
    tail = line if line is not None else (_PROSE if kind == "feedback" else "")
    if tail:
        text = f"{text}\n\n{tail}"
    record = CaptureRecord(type=kind, name=slug, description=description or f"The {slug} rule.", text=text)
    return record.to_frontmatter() + "\n" + text + "\n"


def _rewrite(
    root: Path,
    kind: CaptureType,
    slug: str,
    body: str | None = None,
    line: str | None = None,
    description: str | None = None,
) -> None:
    (root / ".agents" / "memory" / kind / f"{slug}.md").write_text(
        _record(kind, slug, body, line, description), "utf-8"
    )


def _plant_clean_tree(root: Path) -> Path:
    for folder in ("docs", "scripts", "tests", "scratch"):
        (root / folder).mkdir()
    (root / "docs" / "real.md").write_text("A real page.\n", encoding="utf-8")
    (root / "tests" / "test_real.py").write_text("def test_real() -> None: ...\n", encoding="utf-8")
    (root / "scripts" / "real_check.py").write_text("DETECTOR = None\n", encoding="utf-8")
    memory = root / ".agents" / "memory"
    for kind, slug in _CLEAN.items():
        (memory / kind).mkdir(parents=True)
        (memory / kind / f"{slug}.md").write_text(_record(kind, slug), encoding="utf-8")
    return memory


def _findings(root: Path, kept: Sequence[Kept] = (), retired: Sequence[re.Pattern[str]] | None = None) -> list[str]:
    memory = root / ".agents" / "memory"
    patterns = retired_patterns() if retired is None else retired
    found, _ = record_findings(root, memory, REGISTRY, patterns, _ignored)
    return kept_findings(memory, found, kept)


def _body(cites: str) -> str:
    return f"The a-rule rule.\n\n**Why:** it held.\n\n**How to apply:** {cites}"


def _plant_missing_path(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", body=_body("read `docs/gone.md` first."))
    return ["feedback/a-rule.md cites `docs/gone.md`, which does not exist in the tree"]


def _plant_missing_path_in_why(root: Path) -> list[str]:
    _rewrite(
        root,
        "feedback",
        "a-rule",
        body="The rule.\n\n**Why:** on a date `tests/test_gone.py` failed.\n\n**How to apply:** go on.",
    )
    return ["feedback/a-rule.md cites `tests/test_gone.py`, which does not exist in the tree"]


def _plant_missing_path_with_a_line(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", body=_body("see `scripts/gone.py:40-52` and `scripts/gone.py:7`."))
    return ["feedback/a-rule.md cites `scripts/gone.py`, which does not exist in the tree"]


def _plant_missing_path_in_a_link(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", body=_body("see [the page](docs/gone.md)."))
    return ["feedback/a-rule.md cites `docs/gone.md`, which does not exist in the tree"]


def _plant_missing_path_in_a_fence(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", body="The rule.\n\n```\npython scripts/gone.py\n```")
    return ["feedback/a-rule.md cites `scripts/gone.py`, which does not exist in the tree"]


def _plant_missing_path_in_a_description(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", description="Run `scripts/gone.py` before a push")
    return ["feedback/a-rule.md cites `scripts/gone.py`, which does not exist in the tree"]


def _plant_missing_path_in_a_project_record(root: Path) -> list[str]:
    _rewrite(root, "project", "a-decision", body="Decided on a date: the page `docs/gone.md` moves.")
    return ["project/a-decision.md cites `docs/gone.md`, which does not exist in the tree"]


def _plant_missing_path_in_a_reference_record(root: Path) -> list[str]:
    _rewrite(root, "reference", "a-fact", body="The fact lives in `docs/gone.md`.")
    return ["reference/a-fact.md cites `docs/gone.md`, which does not exist in the tree"]


def _plant_no_line(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="")
    return [
        "feedback/a-rule.md has no `Enforcement:` line; a feedback record ends with `Enforcement: <detector|hook|prose> — <enforcer>`"
    ]


def _plant_a_line_that_is_not_at_the_start_of_a_line(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", body="The rule: `Enforcement: prose — this record` is how it ends.", line="")
    return ["feedback/a-rule.md has no `Enforcement:` line"]


def _plant_two_lines(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line=f"{_PROSE}\nEnforcement: detector — spec-surface")
    return ["feedback/a-rule.md has 2 `Enforcement:` lines; it must have exactly one"]


def _plant_a_tier_that_is_not_one_of_three(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: advisory — a human")
    return ["feedback/a-rule.md names the enforcement tier `advisory`, which is not one of detector, hook, prose"]


def _plant_a_line_with_no_enforcer(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: prose")
    return [
        "feedback/a-rule.md has an `Enforcement:` line that does not read `Enforcement: <detector|hook|prose> — <enforcer>`"
    ]


def _plant_a_hyphen_for_the_dash(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: prose - this record")
    return ["feedback/a-rule.md has an `Enforcement:` line that does not read"]


def _plant_an_unregistered_detector(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: detector — no-such-check")
    return ["feedback/a-rule.md names the detector `no-such-check`, which scripts/detectors.py does not register"]


def _plant_a_missing_test_file(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: detector — tests/test_gone.py")
    return ["feedback/a-rule.md names the detector `tests/test_gone.py`, which scripts/detectors.py does not register"]


def _plant_one_unresolved_among_several(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: detector — spec-surface, no-such-check, tests/test_real.py")
    return ["feedback/a-rule.md names the detector `no-such-check`"]


def _plant_an_unknown_session_denial(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: hook — no-such-denial")
    return [
        "feedback/a-rule.md names the session denial `no-such-denial`, which docs/governance/guild-roster.json does not list"
    ]


def _plant_a_wrong_line_on_a_project_record(root: Path) -> list[str]:
    _rewrite(root, "project", "a-decision", line="Enforcement: hook — no-such-denial")
    return ["project/a-decision.md names the session denial `no-such-denial`"]


def _plant_two_lines_on_a_reference_record(root: Path) -> list[str]:
    _rewrite(root, "reference", "a-fact", line=f"{_PROSE}\n{_PROSE}")
    return ["reference/a-fact.md has 2 `Enforcement:` lines; it must have exactly one"]


def _plant_a_retired_name_in_a_why_paragraph(root: Path) -> list[str]:
    _rewrite(
        root,
        "feedback",
        "a-rule",
        body="The rule.\n\n**Why:** on a date `docs/SPEC.md` rendered.\n\n**How to apply:** go on.",
    )
    return ["feedback/a-rule.md cites `docs/SPEC.md`, which does not exist in the tree"]


def _plant_a_retired_name_in_the_lead_paragraph(root: Path) -> list[str]:
    _rewrite(
        root, "feedback", "a-rule", body="Read `docs/SPEC.md` first.\n\n**Why:** it held.\n\n**How to apply:** go on."
    )
    return ["feedback/a-rule.md cites `docs/SPEC.md`, which does not exist in the tree"]


def _plant_a_retired_name_in_a_project_body(root: Path) -> list[str]:
    body = "Decided on a date: the page `docs/SPEC.md` moves.\n\n**How to apply:** read `docs/SPEC.md`."
    _rewrite(root, "project", "a-decision", body=body)
    return ["project/a-decision.md cites `docs/SPEC.md`, which does not exist in the tree"]


def _plant_a_detector_that_is_no_test_or_check_file(root: Path) -> list[str]:
    _rewrite(root, "feedback", "a-rule", line="Enforcement: detector — docs/real.md")
    return ["feedback/a-rule.md names the detector `docs/real.md`, which scripts/detectors.py does not register"]


def _outside_test_file(root: Path) -> Path:
    outside = root.parent / f"{root.name}-outside"
    outside.mkdir()
    (outside / "test_outside.py").write_text("def test_outside() -> None: ...\n", encoding="utf-8")
    return outside / "test_outside.py"


def _plant_a_detector_file_outside_the_repository(root: Path) -> list[str]:
    cited = _outside_test_file(root)
    _rewrite(root, "feedback", "a-rule", line=f"Enforcement: detector — {cited}")
    return [f"feedback/a-rule.md names the detector `{cited}`, which scripts/detectors.py does not register"]


def _plant_a_detector_file_that_climbs_out_of_the_repository(root: Path) -> list[str]:
    cited = f"../{_outside_test_file(root).parent.name}/test_outside.py"
    _rewrite(root, "feedback", "a-rule", line=f"Enforcement: detector — {cited}")
    return [f"feedback/a-rule.md names the detector `{cited}`, which scripts/detectors.py does not register"]


def _plant_an_unreadable_record(root: Path) -> list[str]:
    flat = '---\nname: "flat"\ndescription: "A flat type record."\ntype: project\n---\n\nThe flat body.\n'
    (root / ".agents" / "memory" / "project" / "flat.md").write_text(flat, encoding="utf-8")
    return ["project/flat.md could not be read, so its text was not judged"]


_PLANTS: dict[str, Callable[[Path], list[str]]] = {
    "missing-path": _plant_missing_path,
    "missing-path-in-a-why-paragraph": _plant_missing_path_in_why,
    "missing-path-with-a-line-suffix": _plant_missing_path_with_a_line,
    "missing-path-in-a-link": _plant_missing_path_in_a_link,
    "missing-path-in-a-fence": _plant_missing_path_in_a_fence,
    "missing-path-in-a-description": _plant_missing_path_in_a_description,
    "missing-path-in-a-project-record": _plant_missing_path_in_a_project_record,
    "missing-path-in-a-reference-record": _plant_missing_path_in_a_reference_record,
    "no-line": _plant_no_line,
    "line-not-at-the-start-of-a-line": _plant_a_line_that_is_not_at_the_start_of_a_line,
    "two-lines": _plant_two_lines,
    "tier-not-one-of-three": _plant_a_tier_that_is_not_one_of_three,
    "line-with-no-enforcer": _plant_a_line_with_no_enforcer,
    "hyphen-for-the-dash": _plant_a_hyphen_for_the_dash,
    "unregistered-detector": _plant_an_unregistered_detector,
    "missing-test-file": _plant_a_missing_test_file,
    "one-unresolved-among-several": _plant_one_unresolved_among_several,
    "unknown-session-denial": _plant_an_unknown_session_denial,
    "wrong-line-on-a-project-record": _plant_a_wrong_line_on_a_project_record,
    "two-lines-on-a-reference-record": _plant_two_lines_on_a_reference_record,
    "unreadable-record": _plant_an_unreadable_record,
    "detector-file-that-is-no-test-or-check": _plant_a_detector_that_is_no_test_or_check_file,
    "detector-file-outside-the-repository": _plant_a_detector_file_outside_the_repository,
    "detector-file-that-climbs-out": _plant_a_detector_file_that_climbs_out_of_the_repository,
    "retired-name-in-a-why-paragraph": _plant_a_retired_name_in_a_why_paragraph,
    "retired-name-in-the-lead-paragraph": _plant_a_retired_name_in_the_lead_paragraph,
    "retired-name-in-a-project-body": _plant_a_retired_name_in_a_project_body,
}


def test_the_clean_fixture_tree_has_no_findings(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    assert _findings(tmp_path) == []


@pytest.mark.parametrize("plant", list(_PLANTS.values()), ids=list(_PLANTS))
def test_a_planted_fault_is_named(plant: Callable[[Path], list[str]], tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    expected = plant(tmp_path)
    findings = _findings(tmp_path)
    assert len(findings) == len(expected), findings
    for line, prefix in zip(sorted(findings), sorted(expected), strict=True):
        assert line.startswith(prefix), findings


@pytest.mark.parametrize(
    ("body", "line"),
    [
        (_body("read `docs/real.md:3` and `tests/test_real.py::test_real`."), _PROSE),
        (_body("read `docs/<name>.md`, `docs/*.md` and `scripts/{a,b}.py`."), _PROSE),
        (_body("read `elsewhere/x.md`, `docs`, `README.md` and `$ROOT/docs/gone.md`."), _PROSE),
        (_body("read `scratch/gone.txt`, a folder `.gitignore` covers."), _PROSE),
        (_body("read docs/gone.md with no backtick."), _PROSE),
        (_body("go on."), "Enforcement: detector — spec-surface"),
        (_body("go on."), "Enforcement: detector — spec-surface, flag_gate_check, capability-ledger-check"),
        (_body("go on."), "Enforcement: detector — tests/test_real.py"),
        (_body("go on."), "Enforcement: detector — scripts/real_check.py, tests/test_real.py"),
        (_body("go on."), "Enforcement: hook — git-push-to-main, gh-pr-merge-squash"),
        (_body("go on."), "Enforcement: prose — the operator's own judgment, nothing else"),
    ],
    ids=[
        "existing-path-with-suffixes",
        "placeholders-and-globs",
        "not-a-top-level-path",
        "ignored-path",
        "unbackticked-path",
        "registered-detector",
        "three-registered-detectors",
        "existing-test-file",
        "existing-check-script",
        "two-session-denials",
        "prose-with-words",
    ],
)
def test_a_current_record_is_clean(body: str, line: str, tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _rewrite(tmp_path, "feedback", "a-rule", body=body, line=line)
    assert _findings(tmp_path) == []


def test_a_project_and_a_reference_record_need_no_line(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    for kind, slug in (("project", "a-decision"), ("reference", "a-fact")):
        assert _PROSE not in (tmp_path / ".agents" / "memory" / kind / f"{slug}.md").read_text(encoding="utf-8")
    assert _findings(tmp_path) == []


@pytest.mark.parametrize(
    ("kind", "description", "body"),
    [
        ("feedback", None, _body("read `docs/SPEC.md`.")),
        ("feedback", "Read `docs/SPEC.md` first", None),
        ("project", "Decided to move `docs/SPEC.md`", None),
    ],
    ids=["how-to-apply", "feedback-description", "project-description"],
)
def test_a_retired_name_in_a_span_the_retired_names_test_judges_is_its_to_judge(
    kind: CaptureType, description: str | None, body: str | None, tmp_path: Path
) -> None:
    _plant_clean_tree(tmp_path)
    slug = _CLEAN[kind]
    _rewrite(tmp_path, kind, slug, body=body, description=description)
    assert _findings(tmp_path) == []
    twin = _findings(tmp_path, retired=())
    assert twin == [f"{kind}/{slug}.md cites `docs/SPEC.md`, which does not exist in the tree"]


@pytest.mark.parametrize("former_home", [".claude", ".agents"])
def test_a_folder_the_archive_holds_is_never_read(tmp_path: Path, former_home: str) -> None:
    """``.claude`` is the folder before scribe Story 46.5, ``.agents`` the prune destination since."""
    _plant_clean_tree(tmp_path)
    archive = tmp_path / "archive" / former_home / "memory" / "feedback"
    archive.mkdir(parents=True)
    (archive / "old.md").write_text(_record("feedback", "old", body="Read `docs/gone.md`.", line=""), "utf-8")
    assert _findings(tmp_path) == []


# ---------------------------------------------------------------- the kept list only shrinks


def _enforcement_row(path: str = "feedback/a-rule.md") -> Kept:
    return Kept(path, "enforcement", (), "predates the tier rule")


def _path_row(*cites: str) -> Kept:
    return Kept("feedback/a-rule.md", "path", cites, "kept as written")


def test_a_kept_row_holds_the_missing_line(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _plant_no_line(tmp_path)
    assert _findings(tmp_path, [_enforcement_row()]) == []


def test_a_kept_row_holds_the_paths_it_cites(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _rewrite(tmp_path, "feedback", "a-rule", body=_body("read `docs/gone.md` and `docs/also-gone.md`."))
    assert _findings(tmp_path, [_path_row("docs/gone.md", "docs/also-gone.md")]) == []


def test_a_kept_record_that_gains_a_gone_path_is_named(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _rewrite(tmp_path, "feedback", "a-rule", body=_body("read `docs/gone.md` and `docs/also-gone.md`."))
    findings = _findings(tmp_path, [_path_row("docs/gone.md")])
    assert findings == ["feedback/a-rule.md cites `docs/also-gone.md`, which does not exist in the tree"]


def test_a_kept_row_never_holds_a_wrong_line(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _plant_a_tier_that_is_not_one_of_three(tmp_path)
    findings = _findings(tmp_path, [_enforcement_row()])
    assert len(findings) == 2, findings
    assert findings[0].startswith("feedback/a-rule.md names the enforcement tier `advisory`")
    assert findings[1] == "kept row feedback/a-rule.md (enforcement): the record no longer needs it; remove the row"


def test_a_kept_row_whose_record_gained_its_line_fails(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    findings = _findings(tmp_path, [_enforcement_row()])
    assert findings == ["kept row feedback/a-rule.md (enforcement): the record no longer needs it; remove the row"]


def test_a_kept_row_for_a_record_that_needs_no_line_fails(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    findings = _findings(tmp_path, [_enforcement_row("project/a-decision.md")])
    assert findings == ["kept row project/a-decision.md (enforcement): the record no longer needs it; remove the row"]


def test_a_kept_path_row_whose_record_cites_it_no_more_fails(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    findings = _findings(tmp_path, [_path_row("docs/gone.md")])
    assert findings == ["kept row feedback/a-rule.md (path): the record no longer needs it; remove the row"]


def test_a_kept_path_row_that_cites_one_path_too_many_fails(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    _plant_missing_path(tmp_path)
    findings = _findings(tmp_path, [_path_row("docs/gone.md", "docs/fixed.md")])
    assert len(findings) == 1 and findings[0].startswith("kept row feedback/a-rule.md cites `docs/fixed.md`"), findings


def test_a_kept_row_whose_file_is_gone_fails(tmp_path: Path) -> None:
    _plant_clean_tree(tmp_path)
    findings = _findings(tmp_path, [_enforcement_row("feedback/moved.md")])
    assert findings == ["kept row feedback/moved.md (enforcement): the file no longer exists; remove the row"]


@pytest.mark.parametrize(
    ("rows", "expected"),
    [
        ([_enforcement_row(), _enforcement_row()], "kept row feedback/a-rule.md (enforcement) is listed twice"),
        (
            [Kept("feedback/a-rule.md", "enforcement", (), "  ")],
            "kept row feedback/a-rule.md (enforcement) gives no reason",
        ),
        (
            [Kept("feedback/a-rule.md", "age", (), "old")],
            "kept row feedback/a-rule.md holds 'age', not one of enforcement, path",
        ),
        ([Kept("feedback/a-rule.md", "path", (), "old")], "kept row feedback/a-rule.md holds a path and cites none"),
        (
            [Kept("feedback/a-rule.md", "enforcement", ("docs/a.md",), "old")],
            "kept row feedback/a-rule.md holds the missing line and must cite no path",
        ),
    ],
    ids=["listed-twice", "no-reason", "unknown-holds", "path-row-without-a-cite", "line-row-with-a-cite"],
)
def test_a_malformed_kept_row_is_named(rows: list[Kept], expected: str) -> None:
    _, findings = _kept_row_findings(rows)
    assert expected in findings


def test_the_data_file_reads_each_field(tmp_path: Path) -> None:
    data = tmp_path / "kept.toml"
    data.write_text(
        '[[kept]]\npath = "feedback/a.md"\nholds = "enforcement"\nreason = "old"\n\n'
        '[[kept]]\npath = "reference/b.md"\nholds = "path"\ncites = ["_bmad/x.yaml"]\nreason = "held"\n',
        encoding="utf-8",
    )
    assert load_kept(data) == [
        Kept("feedback/a.md", "enforcement", (), "old"),
        Kept("reference/b.md", "path", ("_bmad/x.yaml",), "held"),
    ]


def test_the_read_floors_name_an_empty_reader() -> None:
    assert len(read_floor_findings(Registry(frozenset(), frozenset()), 0)) == 3
    full = Registry(frozenset(f"d{n}" for n in range(DETECTOR_FLOOR)), frozenset(f"h{n}" for n in range(DENIAL_FLOOR)))
    assert read_floor_findings(full, RECORD_FLOOR) == []
