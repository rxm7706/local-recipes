"""pyforge.scribe.catalog — the derived BMAD-estate catalog (SCRIBE-CAP-32, Stories 24.1 and 44.3).

Renders ``docs/reference/bmad-estate-llms-full.md`` from live in-tree sources so
that a session reads ONE current picture of the BMAD Method this repo runs on:

  installed modules          each module's record (`bmod.toml` with `[bmod]`) beside the skills in
                             `.agents/skills/`, and the tracked `skills-lock.json` (each locked skill's
                             source, ref and content hash); Skill Forge's own record of its install
                             (`_bmad/_config/skf-manifest.yaml`) for the skills it lays outside the lock
  skills by owner            the `SKILL.md` frontmatter of each skill folder git lists under
                             `.agents/skills/`, the one real tree; a skill's module is the one its own
                             record names
  phases and sequence        each module skill's own record, `[skill.help]` `phase` and `after`
  the bmad-suite roster      `recipes/bmad-suite/suite-members.yaml` joined with steward's
                             adoption register (§ 1 members, § 2 skill routing)
  pins                       every `bmad-*` / `mybmad-*` dependency key in `pixi.toml`
  the marshal harness range  `HARNESS_VERSION_RANGE_TEXT` in `harness_bmadloop.py`, read as text
  the release cadence        the numbered step titles in `release-cadence.md`

A module's record reads as bmad-method 7.3.0 reads it: its `skills` key is optional, and a
record with no `skills` key is a module whose one skill is the folder that holds the record
(upstream's `member_names`). A record folder that is not one of its module's skills is the
module's record, never a skill. A record that names no version, or a `skills` key that is not
a list of names, stops the catalog (exit 2): it never guesses a module.

The catalog DERIVES, never decides (register AD-2): a verdict, a wielder, a
provisioning path or a hazard appears only as read from the register, and a
version that disagrees between the register, `pixi.toml`, the local recipe and
the lock is rendered as a disagreement naming its sources -- never resolved here.

Offline by construction: no registry or network call; steward's
``suite pipeline-truth --json`` is an optional input. No ``pyforge.<station>``
internals are imported to read a constant -- the marshal range is a regex over
the file, the records are read with ``tomllib`` and the lock with ``json``, Skill
Forge's record and the roster are line-based readers over their fixed shapes (no
YAML dependency), the register is a markdown-table reader.

Drift detection is structured, not byte-exact (OQ-CAP-32-1): each section's
derived facts are digested into a header line
``<!-- bmad-estate-digest: <section>=<sha256[:12]> -->``; ``check()`` re-derives
the facts and names the sections whose digest moved, with their source paths,
so a prose tweak in the template never reds a clone and a moved fact always does.
The optional pipeline-truth section renders but carries no digest: an offline
check cannot re-derive it (Story 25.2). ``write()`` keeps the committed
``Generated:`` date when nothing else moved, so a no-op write changes no byte.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import tomllib
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from datetime import date
from pathlib import Path

from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.errors import PyforgeError
from pyforge.core.planning_store import initiative_dir

CATALOG_RELPATH = Path("docs") / "reference" / "bmad-estate-llms-full.md"
REGENERATE_COMMAND = "pixi run -e pyforge-guild scribe catalog bmad-estate --write"
DETECTOR_NAME = "bmad-estate-check"

# The one real skill tree (steward Story 164.9): every skill is a real folder here, and each
# module's record (`bmod.toml`) sits in a skill folder of it.
SKILLS_RELPATH = Path(".agents") / "skills"
RECORD_NAME = "bmod.toml"
LOCK_RELPATH = Path("skills-lock.json")
SKF_RECORD_RELPATH = Path("_bmad") / "_config" / "skf-manifest.yaml"
SUITE_MEMBERS_RELPATH = Path("recipes") / "bmad-suite" / "suite-members.yaml"
RECIPES_RELPATH = Path("recipes")
PIXI_RELPATH = Path("pixi.toml")
# Steward Story 165.11 (STEWRD-CAP-197): the register and the cadence are companions of steward's Spec, which the
# fold left in the steward initiative. The block keeps the module's line count: scribe's compiled Skill Forge skill
# cites this module by line.
REGISTER_RELPATH = (
    initiative_dir(Path(), "steward")  # the store's one resolver
    / "pyforge-steward"  # the folder the fold gave steward's companions
    / "adoption-register.md"
)
CADENCE_RELPATH = REGISTER_RELPATH.with_name("release-cadence.md")
HARNESS_RELPATH = (
    Path("src")
    / "shared"
    / "packages"
    / "pyforge-marshal"
    / "src"
    / "pyforge"
    / "marshal"
    / "adapters"
    / "harness_bmadloop.py"
)
SKILL_MD_GLOB = f"{SKILLS_RELPATH.as_posix()}/*/SKILL.md"
RECORDS_GLOB = f"{SKILLS_RELPATH.as_posix()}/*/{RECORD_NAME}"

# What a skill is, read from the tree: a module's (its own record names the module, or the
# module's `skills` list does), a locked source's with no module record, Skill Forge's (its own
# record of its install lists it), or the estate's own (tracked in no lock).
KIND_MODULE = "module"
KIND_LOCKED = "locked"
KIND_SKILL_FORGE = "skill-forge"
KIND_ESTATE = "estate"
# Where a module skill's membership is read from.
MEMBERSHIP_LISTED = "the `skills` list"
MEMBERSHIP_RECORD_FOLDER = "the record's own folder"
MEMBERSHIP_OWN_RECORD = "its own record only"

_DIGEST_RE = re.compile(r"^<!-- bmad-estate-digest: ([a-z_-]+)=([0-9a-f]{12}) -->$", re.MULTILINE)
_GENERATED_RE = re.compile(r"^> Generated: (\d{4}-\d{2}-\d{2})\. ", re.MULTILINE)
_FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.DOTALL)
_HARNESS_RANGE_RE = re.compile(r'^HARNESS_VERSION_RANGE_TEXT\s*=\s*"([^"]+)"', re.MULTILINE)
_CADENCE_STEP_RE = re.compile(r"^(\d+)\.\s+\*\*(.+?)\*\*", re.MULTILINE)
_MEMBER_CELL_RE = re.compile(r"`([^`]+)`\s*(.*)")
_FLOOR_RE = re.compile(r">=\s*([0-9][^,\s]*)")
_GITHUB_URL_RE = re.compile(r"^https?://github\.com/([^/#?\s]+)/([^/#?\s]+?)(?:\.git)?(?:[/#?].*)?$")
_TAG_VERSION_RE = re.compile(r"^v(\d.*)$")


class CatalogSourceError(PyforgeError, RuntimeError):
    """A source the catalog derives from cannot be read (exit 2, never a false green)."""


@dataclass(frozen=True)
class LockEntry:
    name: str
    source: str
    ref: str
    commit: str
    content_hash: str


@dataclass(frozen=True)
class Module:
    code: str
    version: str
    record: str
    update_source: str
    listed: tuple[str, ...] | None
    members: tuple[str, ...]
    refs: tuple[str, ...]


@dataclass(frozen=True)
class LockedSource:
    source: str
    refs: tuple[str, ...]
    skills: tuple[str, ...]


@dataclass(frozen=True)
class Skill:
    name: str
    kind: str
    owner: str
    membership: str
    description: str
    path: str
    source: str
    ref: str
    content_hash: str


@dataclass(frozen=True)
class PhaseRow:
    skill: str
    module: str
    phase: str
    after: tuple[str, ...]


@dataclass(frozen=True)
class Member:
    name: str
    description: str
    notes: str
    deprecated: bool
    urls: tuple[str, ...] = ()


@dataclass(frozen=True)
class RegisterRow:
    member: str
    version: str
    install_class: str
    wired: str
    verdict: str
    wielder: str
    provisioning: str
    hazards: str
    story: str


@dataclass(frozen=True)
class RoutingRow:
    skills: str
    member: str
    station: str
    story: str


@dataclass(frozen=True)
class Disagreement:
    member: str
    versions: dict[str, str]


@dataclass
class Estate:
    """Every derived fact, grouped by the section that renders it."""

    modules: list[Module] = field(default_factory=list)
    records_set_aside: list[str] = field(default_factory=list)
    locked_sources: list[LockedSource] = field(default_factory=list)
    locked_not_in_tree: list[str] = field(default_factory=list)
    skf_version: str = ""
    skf_installed_at: str = ""
    skills: list[Skill] = field(default_factory=list)
    skill_dirs_without_skill_md: list[str] = field(default_factory=list)
    phase_rows: list[PhaseRow] = field(default_factory=list)
    members: list[Member] = field(default_factory=list)
    register: dict[str, RegisterRow] = field(default_factory=dict)
    routing: list[RoutingRow] = field(default_factory=list)
    pins: dict[str, dict[str, str]] = field(default_factory=dict)
    recipe_versions: dict[str, str] = field(default_factory=dict)
    lock_versions: dict[str, str] = field(default_factory=dict)
    disagreements: list[Disagreement] = field(default_factory=list)
    harness_range: str = ""
    cadence_steps: list[str] = field(default_factory=list)
    pipeline_truth: dict[str, dict[str, str]] = field(default_factory=dict)

    def section_facts(self) -> dict[str, object]:
        """The digestable facts per section -- prose stays out on purpose.

        ``pipeline_truth`` stays out too (Story 25.2): it is optional input an offline
        check cannot re-derive, so a digest of it would red whichever invocation lacks it.
        """
        return {
            "installed": {
                "modules": [asdict(m) for m in self.modules],
                "records_set_aside": list(self.records_set_aside),
                "locked_sources": [asdict(s) for s in self.locked_sources],
                "locked_not_in_tree": list(self.locked_not_in_tree),
                "skf": {"version": self.skf_version, "installed_at": self.skf_installed_at},
            },
            "skills": {
                "skills": [asdict(s) for s in self.skills],
                "no_skill_md": list(self.skill_dirs_without_skill_md),
            },
            "phases": {"rows": [asdict(r) for r in self.phase_rows]},
            "suite": {
                "members": [asdict(m) for m in self.members],
                "register": {k: asdict(v) for k, v in sorted(self.register.items())},
                "routing": [asdict(r) for r in self.routing],
                "recipes": self.recipe_versions,
                "lock": self.lock_versions,
                "disagreements": [asdict(d) for d in self.disagreements],
            },
            "pins": self.pins,
            "harness": {"range": self.harness_range},
            "cadence": {"steps": self.cadence_steps},
        }


# --------------------------------------------------------------------------
# Readers -- each names its source path in the error it raises.
# --------------------------------------------------------------------------


def _read_text(root: Path, rel: Path) -> str:
    path = root / rel
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        raise CatalogSourceError(f"cannot read {rel}: {exc.__class__.__name__}: {exc}") from exc


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        inner = value[1:-1]
        return inner.replace("''", "'") if value[0] == "'" else inner
    return value


def _frontmatter(text: str) -> dict[str, str]:
    """A flat reader for `key: value` frontmatter; a block scalar (`|`, `>`)
    yields its first non-empty continuation line."""
    match = _FRONTMATTER_RE.match(text)
    if match is None:
        return {}
    lines = match.group(1).splitlines()
    out: dict[str, str] = {}
    for index, line in enumerate(lines):
        if not line or line[0] in " \t#":
            continue
        key, sep, value = line.partition(":")
        if not sep:
            continue
        value = value.strip()
        if value in ("|", ">", "|-", ">-", "|+", ">+", ""):
            # A block scalar: every indented continuation line, joined with a space.
            parts: list[str] = []
            for cont in lines[index + 1 :]:
                if cont and cont[0] not in " \t":
                    break
                if cont.strip():
                    parts.append(cont.strip())
            value = " ".join(parts)
        out[key.strip()] = _unquote(value)
    return out


def _str(value: object) -> str:
    return value if isinstance(value, str) else ""


def read_lock(root: Path) -> dict[str, LockEntry]:
    """Each locked skill's source, ref, commit and content hash, from the tracked `skills-lock.json`."""
    try:
        data = json.loads(_read_text(root, LOCK_RELPATH))
    except ValueError as exc:
        raise CatalogSourceError(f"{LOCK_RELPATH} is not valid JSON: {exc}") from exc
    skills = data.get("skills") if isinstance(data, dict) else None
    if not isinstance(skills, dict):
        raise CatalogSourceError(f"{LOCK_RELPATH} carries no `skills` object")
    lock: dict[str, LockEntry] = {}
    for name, entry in sorted(skills.items()):
        if not isinstance(entry, dict):
            raise CatalogSourceError(f"{LOCK_RELPATH} entry `{name}` is not an object")
        source = _str(entry.get("source"))
        if not source:
            raise CatalogSourceError(f"{LOCK_RELPATH} entry `{name}` names no source")
        lock[name] = LockEntry(
            name=name,
            source=source,
            ref=_str(entry.get("ref")),
            commit=_str(entry.get("commit")),
            content_hash=_str(entry.get("computedHash")),
        )
    return lock


def read_skf(root: Path) -> tuple[str, str, frozenset[str]]:
    """Skill Forge's version, install time and the skills its own record of the install lists.

    A line reader over the installer's fixed shape: the top-level scalars, and every list item
    of the form `<skf_folder>/<skill>/SKILL.md` (the record names its own folder).
    """
    text = _read_text(root, SKF_RECORD_RELPATH)
    top: dict[str, str] = {}
    items: list[str] = []
    for raw in text.splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        if not raw[0].isspace():
            key, sep, value = raw.partition(":")
            if sep and value.strip():
                top[key.strip()] = _unquote(value)
            continue
        stripped = raw.strip()
        if stripped.startswith("- "):
            items.append(_unquote(stripped[2:]))
    folder = top.get("skf_folder", "").strip().rstrip("/")
    skills: set[str] = set()
    if folder:
        for item in items:
            parts = item.removeprefix(folder + "/").split("/") if item.startswith(folder + "/") else []
            if len(parts) == 2 and parts[1] == "SKILL.md":
                skills.add(parts[0])
    return top.get("version", ""), top.get("installed_at", ""), frozenset(skills)


def _git_listed_skill_dirs(root: Path) -> set[str] | None:
    """First-level directory names of the skill tree that git does not ignore.

    Returns ``None`` when ``root`` is not a work tree, git is missing, or the
    call fails -- never raises. An empty set means git listed no files there.
    """
    if not (root / ".git").exists():
        return None
    git_bin = shutil.which("git")
    if git_bin is None:
        return None
    argv = [
        git_bin,
        "-C",
        str(root),
        "ls-files",
        "--cached",
        "--others",
        "--exclude-standard",
        "-z",
        "--",
        SKILLS_RELPATH.as_posix(),
    ]
    try:
        completed = subprocess.run(argv, capture_output=True, timeout=30, check=False)
    except OSError, subprocess.TimeoutExpired:
        return None
    if completed.returncode != 0:
        return None
    names: set[str] = set()
    for raw in completed.stdout.split(b"\0"):
        if not raw:
            continue
        try:
            relative = Path(raw.decode("utf-8", errors="replace")).relative_to(SKILLS_RELPATH)
        except ValueError:
            continue
        if relative.parts:
            names.add(relative.parts[0])
    return names


def read_skills(root: Path) -> tuple[dict[str, Path], list[str]]:
    """Each skill folder git lists in the one real tree, with its `SKILL.md`; and the folders with none.

    A versioned skill's `SKILL.md` is its `active/*/SKILL.md`. Outside a git work tree every
    folder on disk is read.
    """
    skills_dir = root / SKILLS_RELPATH
    if not skills_dir.is_dir():
        raise CatalogSourceError(f"{SKILLS_RELPATH} is not a directory")
    folders: dict[str, Path] = {}
    missing: list[str] = []
    allowed = _git_listed_skill_dirs(root)
    for entry in sorted(skills_dir.iterdir(), key=lambda p: p.name):
        if not entry.is_dir():
            continue
        if allowed is not None and entry.name not in allowed:
            continue
        skill_md = entry / "SKILL.md"
        if not skill_md.is_file():
            nested = sorted((entry / "active").glob("*/SKILL.md")) if (entry / "active").is_dir() else []
            if not nested:
                missing.append(entry.name)
                continue
            skill_md = nested[0]
        folders[entry.name] = skill_md
    return folders, missing


def read_records(root: Path, folders: list[str]) -> dict[str, dict[str, object]]:
    """The `bmod.toml` of each listed folder that holds one, read with `tomllib`."""
    records: dict[str, dict[str, object]] = {}
    for folder in sorted(folders):
        rel = SKILLS_RELPATH / folder / RECORD_NAME
        if not (root / rel).is_file():
            continue
        try:
            records[folder] = tomllib.loads(_read_text(root, rel))
        except tomllib.TOMLDecodeError as exc:
            raise CatalogSourceError(f"{rel.as_posix()} is not valid TOML: {exc}") from exc
    return records


def read_installed(records: dict[str, dict[str, object]], lock: dict[str, LockEntry]) -> tuple[list[Module], list[str]]:
    """Each record with a `[bmod]` table, read as bmad-method 7.3.0 reads it; and the records it sets aside.

    `code` and `version` are required; `skills` is optional, and with no `skills` key a record
    that also holds `[skill]` is a module whose one skill is its own folder (`member_names`).
    Two records of one code: the first by folder name is the module's, as upstream's discovery
    keeps it, and the other is returned as set aside.
    """
    modules: dict[str, Module] = {}
    set_aside: list[str] = []
    for folder, record in sorted(records.items()):
        table = record.get("bmod")
        if table is None:
            continue
        rel = (SKILLS_RELPATH / folder / RECORD_NAME).as_posix()
        if not isinstance(table, dict):
            raise CatalogSourceError(f"{rel} [bmod] is not a table")
        code = _str(table.get("code")).strip()
        if not code:
            raise CatalogSourceError(f"{rel} carries no [bmod] code")
        version = _str(table.get("version")).strip()
        if not version:
            raise CatalogSourceError(f"{rel} carries no [bmod] version")
        raw_skills = table.get("skills")
        listed: tuple[str, ...] | None = None
        if raw_skills is not None:
            if not isinstance(raw_skills, list) or not all(isinstance(s, str) and s for s in raw_skills):
                raise CatalogSourceError(f"{rel} [bmod] skills is not a list of skill names")
            listed = tuple(raw_skills)
        if listed is not None:
            members = listed
        else:
            members = (folder,) if isinstance(record.get("skill"), dict) else ()
        if code in modules:
            set_aside.append(folder)
            continue
        refs = tuple(sorted({lock[n].ref for n in (folder, *members) if n in lock and lock[n].ref}))
        modules.setdefault(
            code,
            Module(
                code=code,
                version=version,
                record=folder,
                update_source=_str(table.get("update_source")),
                listed=listed,
                members=members,
                refs=refs,
            ),
        )
    return [modules[code] for code in sorted(modules)], set_aside


def _skill_table(record: dict[str, object] | None) -> dict[str, object] | None:
    table = record.get("skill") if record else None
    return table if isinstance(table, dict) else None


def classify(
    root: Path,
    folders: dict[str, Path],
    records: dict[str, dict[str, object]],
    modules: list[Module],
    lock: dict[str, LockEntry],
    skf_skills: frozenset[str],
) -> list[Skill]:
    """Each skill of the tree with its owner and its lock entry.

    A folder whose record holds `[bmod]` is a module's record, and a skill only when it is one of
    that module's own skills (the record's own folder of a single-skill module).
    """
    by_record = {module.record: module for module in modules}
    listed_by: dict[str, Module] = {}
    for module in modules:
        for name in module.listed or ():
            listed_by.setdefault(name, module)
    skills: list[Skill] = []
    for name, skill_md in sorted(folders.items()):
        own_module = by_record.get(name)
        record = records.get(name)
        if record is not None and "bmod" in record and (own_module is None or name not in own_module.members):
            continue  # a module's record folder: the module's record, never a skill
        skill_table = _skill_table(record)
        named = _str(skill_table.get("bmod")) if skill_table else ""
        owning = own_module or by_record.get(named) or listed_by.get(name)
        entry = lock.get(name)
        if owning is not None:
            kind, owner = KIND_MODULE, owning.code
            if owning.listed is not None and name in owning.listed:
                membership = MEMBERSHIP_LISTED
            elif owning.record == name:
                membership = MEMBERSHIP_RECORD_FOLDER
            else:
                membership = MEMBERSHIP_OWN_RECORD
        elif named:
            kind, owner, membership = KIND_MODULE, named, MEMBERSHIP_OWN_RECORD
        elif entry is not None:
            kind, owner, membership = KIND_LOCKED, entry.source, ""
        elif name in skf_skills:
            kind, owner, membership = KIND_SKILL_FORGE, "", ""
        else:
            kind, owner, membership = KIND_ESTATE, "", ""
        meta = _frontmatter(skill_md.read_text(encoding="utf-8", errors="replace"))
        skills.append(
            Skill(
                name=name,
                kind=kind,
                owner=owner,
                membership=membership,
                description=" ".join(meta.get("description", "").split()),
                path=skill_md.relative_to(root).as_posix(),
                source=entry.source if entry else "",
                ref=entry.ref if entry else "",
                content_hash=entry.content_hash if entry else "",
            )
        )
    return skills


def read_help(records: dict[str, dict[str, object]], skills: list[Skill]) -> list[PhaseRow]:
    """Each module skill's phase and sequence, from the `[skill.help]` table of its own record."""
    rows: list[PhaseRow] = []
    for skill in skills:
        skill_table = _skill_table(records.get(skill.name))
        if skill.kind != KIND_MODULE or skill_table is None:
            continue
        help_table = skill_table.get("help")
        help_table = help_table if isinstance(help_table, dict) else {}
        after = help_table.get("after")
        rows.append(
            PhaseRow(
                skill=skill.name,
                module=skill.owner,
                phase=_str(help_table.get("phase")),
                after=tuple(a for a in after if isinstance(a, str)) if isinstance(after, list) else (),
            )
        )
    return sorted(rows, key=lambda row: (row.module, row.skill))


def read_members(root: Path) -> list[Member]:
    text = _read_text(root, SUITE_MEMBERS_RELPATH)
    raw_members: list[tuple[dict[str, str], list[str]]] = []
    in_urls = False
    for raw in text.splitlines():
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- name:"):
            raw_members.append(({"name": _unquote(stripped.partition(":")[2])}, []))
            in_urls = False
            continue
        if not raw_members:
            continue
        # A member's url list items sit deeper than its own four-space scalar fields.
        if raw.startswith("      ") and stripped.startswith("- "):
            if in_urls:
                raw_members[-1][1].append(_unquote(stripped[2:]))
            continue
        if not raw.startswith("    ") or raw.startswith("      ") or stripped.startswith("- "):
            continue
        key, _, value = stripped.partition(":")
        in_urls = key == "urls"
        if key in ("description", "notes", "deprecated"):
            raw_members[-1][0][key] = _unquote(value)
    members = [
        Member(
            name=fields["name"],
            description=fields.get("description", ""),
            notes=fields.get("notes", ""),
            deprecated=fields.get("deprecated", "").lower() == "true",
            urls=tuple(urls),
        )
        for fields, urls in raw_members
        if fields.get("name")
    ]
    if not members:
        raise CatalogSourceError(f"{SUITE_MEMBERS_RELPATH} lists no members")
    return members


def _version_of_ref(ref: str) -> str:
    """A release tag `v1.2.3` reads as the version `1.2.3`; any other ref is quoted as it stands."""
    match = _TAG_VERSION_RE.match(ref)
    return match.group(1) if match else ref


def read_lock_versions(members: list[Member], lock: dict[str, LockEntry]) -> dict[str, str]:
    """The version each member's lock entries pin, joined by the member's GitHub URL and the lock's source."""
    by_source: dict[str, set[str]] = {}
    for entry in lock.values():
        if entry.ref:
            by_source.setdefault(entry.source.casefold(), set()).add(_version_of_ref(entry.ref))
    out: dict[str, str] = {}
    for member in members:
        repos = set()
        for url in member.urls:
            match = _GITHUB_URL_RE.match(url)
            if match:
                repos.add(f"{match.group(1)}/{match.group(2)}".casefold())
        versions = set().union(*(by_source.get(repo, set()) for repo in repos)) if repos else set()
        if versions:
            out[member.name] = " / ".join(sorted(versions))
    return out


def _table_rows(text: str, heading_prefix: str) -> list[list[str]]:
    """Cells of every data row in the first markdown table under a `## ` heading."""
    rows: list[list[str]] = []
    in_section = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_section = line[3:].startswith(heading_prefix)
            continue
        if not in_section or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or cells[0].startswith("---") or cells[0] in ("#", "Skill"):
            continue
        rows.append(cells)
    return rows


def read_register(root: Path) -> tuple[dict[str, RegisterRow], list[RoutingRow]]:
    text = _read_text(root, REGISTER_RELPATH)
    register: dict[str, RegisterRow] = {}
    for cells in _table_rows(text, "1."):
        if len(cells) < 9 or not cells[0].isdigit():
            continue
        match = _MEMBER_CELL_RE.search(cells[1])
        if match is None:
            continue
        register[match.group(1)] = RegisterRow(
            member=match.group(1),
            version=match.group(2).strip(),
            install_class=cells[2],
            wired=cells[3],
            verdict=cells[4],
            wielder=cells[5],
            provisioning=cells[6],
            hazards=cells[7],
            story=cells[8],
        )
    routing = [
        RoutingRow(skills=cells[0], member=cells[1], station=cells[2], story=cells[4])
        for cells in _table_rows(text, "2.")
        if len(cells) >= 5
    ]
    if not register:
        raise CatalogSourceError(f"{REGISTER_RELPATH} § 1 carries no member rows")
    return register, routing


def _walk_pins(node: object, path: tuple[str, ...], out: dict[str, dict[str, str]]) -> None:
    if not isinstance(node, dict):
        return
    for key, value in node.items():
        in_dependency_table = bool(path) and path[-1].endswith("dependencies")
        if in_dependency_table and isinstance(key, str) and (key.startswith("bmad-") or key.startswith("mybmad")):
            spec: str | None = None
            if isinstance(value, str):
                spec = value
            elif isinstance(value, dict) and isinstance(value.get("version"), str):
                spec = str(value["version"])
            if spec is not None:
                out.setdefault(key, {})[".".join(path) or "<root>"] = spec
                continue
        if isinstance(value, dict):
            _walk_pins(value, (*path, str(key)), out)


def read_pins(root: Path) -> dict[str, dict[str, str]]:
    try:
        data = tomllib.loads(_read_text(root, PIXI_RELPATH))
    except tomllib.TOMLDecodeError as exc:
        raise CatalogSourceError(f"{PIXI_RELPATH} is not valid TOML: {exc}") from exc
    pins: dict[str, dict[str, str]] = {}
    _walk_pins(data, (), pins)
    return {name: dict(sorted(tables.items())) for name, tables in sorted(pins.items())}


def read_recipe_versions(root: Path, names: list[str]) -> dict[str, str]:
    versions: dict[str, str] = {}
    for name in names:
        recipe = root / RECIPES_RELPATH / name / "recipe.yaml"
        if not recipe.is_file():
            continue
        for line in recipe.read_text(encoding="utf-8", errors="replace").splitlines():
            stripped = line.strip()
            if stripped.startswith("version:"):
                versions[name] = _unquote(stripped.partition(":")[2])
                break
    return versions


def read_harness_range(root: Path) -> str:
    match = _HARNESS_RANGE_RE.search(_read_text(root, HARNESS_RELPATH))
    if match is None:
        raise CatalogSourceError(f"{HARNESS_RELPATH} carries no HARNESS_VERSION_RANGE_TEXT assignment")
    return match.group(1)


def read_cadence_steps(root: Path) -> list[str]:
    steps = [f"{n}. {title}" for n, title in _CADENCE_STEP_RE.findall(_read_text(root, CADENCE_RELPATH))]
    if not steps:
        raise CatalogSourceError(f"{CADENCE_RELPATH} carries no numbered step titles")
    return steps


def read_pipeline_truth(path: Path) -> dict[str, dict[str, str]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise CatalogSourceError(f"cannot read pipeline-truth JSON {path}: {exc}") from exc
    packages = data.get("packages", data) if isinstance(data, dict) else data
    out: dict[str, dict[str, str]] = {}
    for pkg in packages if isinstance(packages, list) else []:
        if not isinstance(pkg, dict) or "name" not in pkg:
            continue
        stages: dict[str, str] = {}
        for stage in ("recipe", "channel", "installed", "wired", "upstream_npm", "upstream_github"):
            probe = pkg.get(stage)
            if isinstance(probe, dict):
                stages[stage] = str(probe.get("value", ""))
        stages["drifts"] = ", ".join(str(d) for d in pkg.get("drifts", []))
        out[str(pkg["name"])] = stages
    return out


def _floor(spec: str) -> str:
    match = _FLOOR_RE.search(spec)
    return match.group(1) if match else spec.strip()


def find_disagreements(estate: Estate) -> list[Disagreement]:
    out: list[Disagreement] = []
    for member in estate.members:
        if member.deprecated:
            continue
        versions: dict[str, str] = {}
        row = estate.register.get(member.name)
        if row is not None and row.version:
            versions[REGISTER_RELPATH.as_posix()] = row.version
        floors = {_floor(spec) for spec in estate.pins.get(member.name, {}).values()}
        if floors:
            versions[PIXI_RELPATH.as_posix()] = " / ".join(sorted(floors))
        recipe = estate.recipe_versions.get(member.name)
        if recipe:
            versions[f"recipes/{member.name}/recipe.yaml"] = recipe
        locked = estate.lock_versions.get(member.name)
        if locked:
            versions[LOCK_RELPATH.as_posix()] = locked
        distinct = {v for v in versions.values()}
        if len(distinct) > 1:
            out.append(Disagreement(member=member.name, versions=versions))
    return out


def _locked_sources(skills: list[Skill]) -> list[LockedSource]:
    grouped: dict[str, list[Skill]] = {}
    for skill in skills:
        if skill.kind == KIND_LOCKED:
            grouped.setdefault(skill.owner, []).append(skill)
    return [
        LockedSource(
            source=source,
            refs=tuple(sorted({s.ref for s in grouped[source] if s.ref})),
            skills=tuple(s.name for s in grouped[source]),
        )
        for source in sorted(grouped)
    ]


def derive(root: Path, *, pipeline_truth: Path | None = None) -> Estate:
    """Read every source and assemble the facts; raises CatalogSourceError when one cannot be read."""
    root = root.resolve()
    estate = Estate()
    lock = read_lock(root)
    estate.skf_version, estate.skf_installed_at, skf_skills = read_skf(root)
    folders, estate.skill_dirs_without_skill_md = read_skills(root)
    records = read_records(root, [*folders, *estate.skill_dirs_without_skill_md])
    estate.modules, estate.records_set_aside = read_installed(records, lock)
    estate.skills = classify(root, folders, records, estate.modules, lock, skf_skills)
    estate.phase_rows = read_help(records, estate.skills)
    estate.locked_sources = _locked_sources(estate.skills)
    in_tree = set(folders) | set(estate.skill_dirs_without_skill_md)
    estate.locked_not_in_tree = sorted(name for name in lock if name not in in_tree)
    estate.members = read_members(root)
    estate.register, estate.routing = read_register(root)
    estate.pins = read_pins(root)
    estate.recipe_versions = read_recipe_versions(root, [m.name for m in estate.members])
    estate.lock_versions = read_lock_versions(estate.members, lock)
    estate.harness_range = read_harness_range(root)
    estate.cadence_steps = read_cadence_steps(root)
    if pipeline_truth is not None:
        estate.pipeline_truth = read_pipeline_truth(pipeline_truth)
    estate.disagreements = find_disagreements(estate)
    return estate


# --------------------------------------------------------------------------
# Rendering and the structured check.
# --------------------------------------------------------------------------


def digests(estate: Estate) -> dict[str, str]:
    return {
        section: hashlib.sha256(json.dumps(facts, sort_keys=True, default=str).encode("utf-8")).hexdigest()[:12]
        for section, facts in estate.section_facts().items()
    }


SECTION_SOURCES: dict[str, tuple[str, ...]] = {
    "installed": (LOCK_RELPATH.as_posix(), RECORDS_GLOB, SKF_RECORD_RELPATH.as_posix()),
    "skills": (SKILL_MD_GLOB, RECORDS_GLOB, LOCK_RELPATH.as_posix(), SKF_RECORD_RELPATH.as_posix()),
    "phases": (RECORDS_GLOB,),
    "suite": (
        SUITE_MEMBERS_RELPATH.as_posix(),
        REGISTER_RELPATH.as_posix(),
        "recipes/<member>/recipe.yaml",
        LOCK_RELPATH.as_posix(),
    ),
    "pins": (PIXI_RELPATH.as_posix(),),
    "harness": (HARNESS_RELPATH.as_posix(),),
    "cadence": (CADENCE_RELPATH.as_posix(),),
}


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip() or "—"


def _code(value: str) -> str:
    return f"`{value}`" if value else "—"


def _codes(values: tuple[str, ...]) -> str:
    return ", ".join(f"`{v}`" for v in values) or "—"


def render(estate: Estate, *, today: date | None = None) -> str:
    today = today or date.today()
    lines: list[str] = []
    add = lines.append
    add("# local-recipes — the BMAD estate, derived (bmad-estate-llms-full.md)")
    add("")
    add("> Purpose: one current picture of the BMAD Method this repository runs on — the installed")
    add("> modules and locked skill sources, every skill under the module or source that owns it, the")
    add("> bmad-suite roster with its wielding station and provisioning path, the pins, the")
    add("> marshal↔bmad-loop harness range and the release cadence — so a session never acts on a")
    add("> retired skill name or a hand-carried version.")
    add(">")
    add("> **Generated, never hand-written** (SCRIBE-CAP-32). Every fact below is")
    add("> read from the source named beside it; a verdict, wielder or hazard is only ever quoted")
    add("> from steward's adoption register (AD-2), and a version the sources disagree on is shown")
    add("> as a disagreement, never resolved here.")
    add(">")
    add(f"> Generated: {today.isoformat()}. Regenerate: `{REGENERATE_COMMAND}`.")
    add(f"> Drift detector: `pixi run -e pyforge-guild {DETECTOR_NAME}` (structured: a section reds when")
    add("> its derived facts move, prose is exempt).")
    add("")
    for section, digest in digests(estate).items():
        add(f"<!-- bmad-estate-digest: {section}={digest} -->")
    add("")
    _render_installed(estate, add)
    _render_skills(estate, add)
    _render_phases(estate, add)
    _render_suite(estate, add)
    _render_rest(estate, add)
    return "\n".join(lines)


def _render_installed(estate: Estate, add: Callable[[str], None]) -> None:
    skf_count = sum(1 for s in estate.skills if s.kind == KIND_SKILL_FORGE)
    add("## 1. Installed modules and locked sources")
    add("")
    add(f"Source: `{LOCK_RELPATH.as_posix()}` (each locked skill's source, ref and content hash),")
    add(f"`{RECORDS_GLOB}` (each module's record: `[bmod]` `code`, `version` and `skills`) and")
    add(f"`{SKF_RECORD_RELPATH.as_posix()}` (Skill Forge's own record of its install).")
    add("")
    add(
        f"- **Skill Forge (skf):** `{estate.skf_version or '—'}`, installed {estate.skf_installed_at or '—'}; "
        f"its {skf_count} skills are laid from its conda package, which `pixi.lock` pins, and "
        f"`{LOCK_RELPATH.as_posix()}` holds none of them."
    )
    add("")
    add("A record with no `skills` key is a module whose one skill is the folder that holds the record, and a")
    add("record folder that is not one of its module's skills is the module's record, never a skill (as")
    add("bmad-method 7.3.0 reads a record).")
    add("")
    add("| Module | Version | Record | Lock ref | Update source | Skills |")
    add("|---|---|---|---|---|---|")
    for module in estate.modules:
        count = str(sum(name in {skill.name for skill in estate.skills} for name in module.members))
        if module.listed is None and module.members:
            count += " (the record's own folder)"
        add(
            f"| `{module.code}` | {_cell(module.version)} | `{module.record}` | {_codes(module.refs)} "
            f"| {_cell(module.update_source)} | {count} |"
        )
    add("")
    if estate.records_set_aside:
        add(
            "A second record of a module already read (the first by folder name is the module's, as upstream "
            "keeps it): " + ", ".join(f"`{n}`" for n in estate.records_set_aside) + "."
        )
        add("")
    add("| Locked source, with no module record | Ref | Skills |")
    add("|---|---|---|")
    for locked in estate.locked_sources:
        add(f"| `{locked.source}` | {_codes(locked.refs)} | {len(locked.skills)} |")
    add("")
    if estate.locked_not_in_tree:
        add("In the lock, not in the tree: " + ", ".join(f"`{n}`" for n in estate.locked_not_in_tree) + ".")
    else:
        add("In the lock, not in the tree: none.")
    add("")


def _render_skills(estate: Estate, add: Callable[[str], None]) -> None:
    add("## 2. Skills by owner")
    add("")
    add(f"Source: every git-listed, not-ignored `{SKILL_MD_GLOB}` (frontmatter `description`), the one")
    add(f"real tree; each skill's own `{RECORD_NAME}` names its module; `{LOCK_RELPATH.as_posix()}` gives a")
    add(f"locked skill its ref and content hash; `{SKF_RECORD_RELPATH.as_posix()}` names Skill Forge's.")
    add(f"{len(estate.skills)} skills, each listed once.")
    add("")
    add(f"A skill `{LOCK_RELPATH.as_posix()}` does not hold has no ref: Skill Forge's are laid from its conda")
    add("package, which `pixi.lock` pins, and the estate's own are tracked in no lock.")
    add("")
    versions = {module.code: module.version for module in estate.modules}
    by_module: dict[str, list[Skill]] = {}
    by_source: dict[str, list[Skill]] = {}
    skill_forge: list[Skill] = []
    estate_own: list[Skill] = []
    for skill in estate.skills:
        if skill.kind == KIND_MODULE:
            by_module.setdefault(skill.owner, []).append(skill)
        elif skill.kind == KIND_LOCKED:
            by_source.setdefault(skill.owner, []).append(skill)
        elif skill.kind == KIND_SKILL_FORGE:
            skill_forge.append(skill)
        else:
            estate_own.append(skill)
    for code in sorted(by_module):
        members = by_module[code]
        if code in versions:
            add(f"### Module `{code}` {versions[code]} ({len(members)})")
        else:
            add(f"### Named by its own record to `{code}`, a module record the tree does not hold ({len(members)})")
        add("")
        add("| Skill | From | Ref | Hash | Description |")
        add("|---|---|---|---|---|")
        for skill in members:
            add(
                f"| `{skill.name}` | {_cell(skill.membership)} | {_code(skill.ref)} "
                f"| {_code(skill.content_hash[:12])} | {_cell(skill.description[:220])} |"
            )
        add("")
    for source in sorted(by_source):
        members = by_source[source]
        add(f"### Locked, with no module record: `{source}` ({len(members)})")
        add("")
        add("| Skill | Ref | Hash | Description |")
        add("|---|---|---|---|")
        for skill in members:
            add(
                f"| `{skill.name}` | {_code(skill.ref)} | {_code(skill.content_hash[:12])} "
                f"| {_cell(skill.description[:220])} |"
            )
        add("")
    for heading, members in (
        ("Skill Forge's, outside the lock", skill_forge),
        ("The estate's own, tracked in no lock", estate_own),
    ):
        if not members:
            continue
        add(f"### {heading} ({len(members)})")
        add("")
        add("| Skill | Description |")
        add("|---|---|")
        for skill in members:
            add(f"| `{skill.name}` | {_cell(skill.description[:220])} |")
        add("")
    if estate.skill_dirs_without_skill_md:
        add(
            f"Directories under `{SKILLS_RELPATH.as_posix()}/` with no `SKILL.md` (not skills): "
            + ", ".join(f"`{d}`" for d in estate.skill_dirs_without_skill_md)
            + "."
        )
        add("")


def _render_phases(estate: Estate, add: Callable[[str], None]) -> None:
    add("## 3. BMAD phases and sequence")
    add("")
    add(f"Source: each module skill's own `{SKILLS_RELPATH.as_posix()}/<skill>/{RECORD_NAME}`")
    add("(`[skill.help]` `phase`, and `after` for the sequence).")
    add("")
    add("| Skill | Module | Phase | After |")
    add("|---|---|---|---|")
    for row in estate.phase_rows:
        add(f"| `{row.skill}` | `{row.module}` | {_cell(row.phase)} | {_codes(row.after)} |")
    add("")


def _render_suite(estate: Estate, add: Callable[[str], None]) -> None:
    active = [m for m in estate.members if not m.deprecated]
    deprecated = [m for m in estate.members if m.deprecated]
    add("## 4. The bmad-suite roster")
    add("")
    add(f"Source: `{SUITE_MEMBERS_RELPATH.as_posix()}` (the population) joined with")
    add(f"`{REGISTER_RELPATH.as_posix()}` § 1 (verdict, wielder, provisioning path, hazards — quoted,")
    add(f"never re-decided) and each member's `recipes/<member>/recipe.yaml`. {len(active)} active members.")
    add("")
    add(
        "| Member | Register version | Install class | Verdict | Wielder | Provisioning path | Hazards | Local recipe |"
    )
    add("|---|---|---|---|---|---|---|---|")
    for member in active:
        reg = estate.register.get(member.name)
        recipe = estate.recipe_versions.get(member.name, "")
        if reg is None:
            add(f"| `{member.name}` | — | — | *(no register row)* | — | — | — | {_cell(recipe)} |")
            continue
        add(
            f"| `{member.name}` | {_cell(reg.version)} | {_cell(reg.install_class)} | {_cell(reg.verdict)} "
            f"| {_cell(reg.wielder)} | {_cell(reg.provisioning)} | {_cell(reg.hazards)} | {_cell(recipe)} |"
        )
    add("")
    if deprecated:
        add(
            "Deprecated catalog rows (kept for drift completeness, never a metapackage run-dep): "
            + ", ".join(f"`{m.name}`" for m in deprecated)
            + "."
        )
        add("")
    add("### Sources disagree")
    add("")
    add(
        f"The register version, the `pixi.toml` floor, the local recipe and the ref `{LOCK_RELPATH.as_posix()}` "
        "pins for the member's repository (a release tag read as its version)."
    )
    add("")
    if estate.disagreements:
        width = max(4, *(len(item.versions) for item in estate.disagreements))
        add("| Member | " + " | ".join("Source" for _ in range(width)) + " |")
        add("|---|" + "---|" * width)
        for item in estate.disagreements:
            cells = [f"`{src}` → {ver}" for src, ver in item.versions.items()]
            while len(cells) < width:
                cells.append("—")
            add(f"| `{item.member}` | " + " | ".join(_cell(c) for c in cells) + " |")
        add("")
        add("Rendered as read; the reconcile is steward's (a deferred-work row), never this generator's.")
    else:
        add("None: every active member's register version, `pixi.toml` floor, local recipe and lock ref agree.")
    add("")
    add("### Skill routing (register § 2 — one wielding station per adopted skill)")
    add("")
    add("| Skill(s) | Source member | Wielding station | Story |")
    add("|---|---|---|---|")
    for route in estate.routing:
        add(f"| {_cell(route.skills)} | {_cell(route.member)} | {_cell(route.station)} | {_cell(route.story)} |")
    add("")


def _render_rest(estate: Estate, add: Callable[[str], None]) -> None:
    # 5 pins
    add("## 5. Pins (`bmad-*` in `pixi.toml`)")
    add("")
    add(f"Source: `{PIXI_RELPATH.as_posix()}` — every dependency table that names a `bmad-*` / `mybmad-*` key.")
    add("")
    add("| Package | Table | Spec |")
    add("|---|---|---|")
    for name, tables in estate.pins.items():
        for table, spec in tables.items():
            add(f"| `{name}` | `{table}` | `{spec}` |")
    add("")
    # 6 harness
    add("## 6. Marshal ↔ bmad-loop harness")
    add("")
    add(f"Source: `{HARNESS_RELPATH.as_posix()}` (`HARNESS_VERSION_RANGE_TEXT`, read as text).")
    add("")
    add(f"- Supported bmad-loop range: `{estate.harness_range}`.")
    add("- Marshal wraps bmad-loop through that one module (import-linter enforced); `.bmad-loop/policy.toml`")
    add("  is a derived, gitignored artifact rendered from Marshal's policy fold, never hand-edited.")
    add("")
    # 7 cadence
    add("## 7. The release cadence")
    add("")
    add(f"Source: `{CADENCE_RELPATH.as_posix()}` (the numbered step titles; owner → verb).")
    add("")
    for step in estate.cadence_steps:
        add(f"- {step}")
    add("")
    # 8 pipeline truth
    add("## 8. Pipeline truth (optional input)")
    add("")
    if estate.pipeline_truth:
        add("Source: the `steward suite pipeline-truth --json` file passed with `--pipeline-truth`.")
        add("")
        add("| Member | Recipe | Channel | Installed | Wired | Upstream npm | Upstream GitHub | Drifts |")
        add("|---|---|---|---|---|---|---|---|")
        for name, stages in sorted(estate.pipeline_truth.items()):
            add(
                f"| `{name}` | {_cell(stages.get('recipe', ''))} | {_cell(stages.get('channel', ''))} "
                f"| {_cell(stages.get('installed', ''))} | {_cell(stages.get('wired', ''))} "
                f"| {_cell(stages.get('upstream_npm', ''))} | {_cell(stages.get('upstream_github', ''))} "
                f"| {_cell(stages.get('drifts', ''))} |"
            )
    else:
        add("Not rendered: pass `--pipeline-truth <file>` (the output of `steward suite pipeline-truth --json`)")
        add("to add the six-stage columns. The generator itself makes no network call.")
    add("")


def _generated_date(text: str) -> date | None:
    """The ``Generated:`` date a rendered catalog carries, or None when it has none that parses."""
    match = _GENERATED_RE.search(text)
    if match is None:
        return None
    try:
        return date.fromisoformat(match.group(1))
    except ValueError:
        return None


def write(
    root: Path, *, output: Path | None = None, pipeline_truth: Path | None = None, today: date | None = None
) -> Path:
    """Render the catalog into ``output`` (default: the committed path) and return the path.

    Byte-stable (Story 25.2): when a render stamped with the file's own ``Generated:`` date
    matches it, the file is left untouched. Any other render (a moved source, a template-prose
    change) is stamped with ``today`` (default ``date.today()``).
    """
    estate = derive(root, pipeline_truth=pipeline_truth)
    target = output if output is not None else root / CATALOG_RELPATH
    try:
        committed: str | None = target.read_text(encoding="utf-8")
    except OSError, ValueError:
        committed = None
    if committed is not None:
        stamped = _generated_date(committed)
        if stamped is not None and render(estate, today=stamped) == committed:
            return target
    atomic_write_text(target, render(estate, today=today))
    return target


def recorded_digests(text: str) -> dict[str, str]:
    return {section: digest for section, digest in _DIGEST_RE.findall(text)}


def check(root: Path, *, catalog: Path | None = None, pipeline_truth: Path | None = None) -> list[str]:
    """Return one finding per drifted section (empty means current); raises CatalogSourceError."""
    estate = derive(root, pipeline_truth=pipeline_truth)
    target = catalog if catalog is not None else root / CATALOG_RELPATH
    if not target.is_file():
        return [f"catalog missing: {target} — run `{REGENERATE_COMMAND}`"]
    recorded = recorded_digests(target.read_text(encoding="utf-8"))
    findings: list[str] = []
    for section, digest in digests(estate).items():
        if recorded.get(section) != digest:
            sources = ", ".join(SECTION_SOURCES.get(section, ()))
            findings.append(f"section `{section}` drifted (sources: {sources}) — run `{REGENERATE_COMMAND}`")
    return findings
