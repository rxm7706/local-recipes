"""Static Pages for the reset BMAD marketplace (Story 109.3, CAP-171).

Reads listing metadata in the index schema ``pyforge.bmad-marketplace/v1``
and writes a self-contained index plus one skill card per listing. A v1
``registry/estate.yaml`` document (``modules:``) is accepted as module
listings so the reviewed-listings file stays compatible.

This module does not change ``CatalogEngine.render`` or the committed
``.claude-plugin`` / ``.agents`` manifests. Regeneration is gated by
``pyforge.steward.marketplace_pages`` (dev on, staging and production off).
While the flag is off, ``write_site`` writes nothing.

The review of 2026-10-28 (the story spec's § Review) hardened the listing
rules: a slug grammar on ``scope``, ``slug`` and a module's ``name``;
install targets and ``docs.steps`` that cannot leave the skill folder;
``published`` a bool and ``name`` non-empty on every package; the lane
against the packages; the folder and its ``SKILL.md`` present; every folder
declared; unique ids, cards and plugin names; a kind-to-directory map; a
quoted ``verified_at``; every document rendered before the site directory
is touched, and the site written into a fresh tree. Loop 3 of that review
(rows 42-57) made containment the validator's (a symlinked parent, a FIFO),
the previous ``listings.json`` the inventory ``write_site`` may replace,
the fence and link grammar CommonMark-shaped, and the build line refused on
a tree that does not declare the flag.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import html
import json
import posixpath
import re
import shutil
import stat
import sys
import urllib.parse
from pathlib import Path
from typing import Any

import yaml
from pyforge.core import cutover_root, planning_store
from pyforge.core.atomic_write import atomic_write_text
from pyforge.core.flags import FlagConfigError, current_environment, load_overlays, overlays_path_for, read_boolean

from pyforge.steward.catalog import (
    CODEX_MANIFEST_RELATIVE,
    MARKETPLACE_NAME,
    MARKETPLACE_ROOT_RELATIVE,
    PUBLIC_MARKETPLACE_GIT_URL,
)
from pyforge.steward.pages import RELEASE_TAG
from pyforge.steward.root_layout import MARKETPLACE_OWNER
from pyforge.steward.skill_tree import CANONICAL, HARNESS_FOLDERS

SCHEMA_ID = "pyforge.bmad-marketplace/v1"
INDEX_VERSION = 1
FLAG_KEY = "pyforge.steward.marketplace_pages"
#: The build-environment line ``--flag-env`` prints, the one way the flag reaches the Pages build
#: (``docs-site/src/lib/flags.ts`` reads it; the mount and ``pages-check`` follow it).
FLAG_ENV = "PYFORGE_MARKETPLACE_PAGES"
KINDS = frozenset({"skill", "module", "agent", "bundle"})
#: The directory under the site root that holds each kind's cards.
KIND_DIRS: dict[str, str] = {"skill": "skills", "module": "modules", "agent": "agents", "bundle": "bundles"}
TRUST_TIERS = frozenset({"unverified", "community-reviewed", "bmad-certified"})
# bmp tier -> upstream trust_tier (prototypes/p2-index-schema.md).
TIER_TO_TRUST = {
    "bmad-certified": "bmad-certified",
    "estate-reviewed": "community-reviewed",
    "community": "unverified",
}
JOBS = frozenset({"find", "install", "create", "publish"})
LANES = frozenset({"instructions-only", "code-backed"})
#: Where a consumer's repository takes a skill: the real tree, and Claude Code's documented project skill folder;
#: both names come from ``skill_tree`` (Story 165.5).
_CLAUDE_TARGET = HARNESS_FOLDERS[0].as_posix()
INSTALL_TARGETS = (CANONICAL.as_posix(), _CLAUDE_TARGET)
#: ``scope``, ``slug``, a module's ``name`` and an install target's last part: lower-case, digits and hyphens.
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
#: ``verified_at``: a quoted ``YYYY-MM-DD`` string, or null.
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
#: The files a skill folder ships (the mount, the release zip and ``bmp install`` copy these and nothing else).
SKILL_FILES = ("SKILL.md", "steps.md", "listing.yaml")
#: The one subdirectory a skill folder ships, text files only.
REFERENCES_DIR = "references"
SHIPPED_TEXT_SUFFIXES = frozenset({".md", ".txt", ".yaml", ".yml", ".json"})
#: Caps on what a folder ships: one file, and the folder's total (the Pages artifact has a hard size cap).
MAX_SHIPPED_FILE_BYTES = 1_048_576
MAX_SHIPPED_FOLDER_BYTES = 4 * 1_048_576
#: Where a card links the documents the mount does not carry (loop 4, row 76): the repository's blob view of
#: ``main``; the mount rewrites the host to the deploying one (``docs-site/src/lib/marketplace.ts``).
REPOSITORY_BLOB_URL = PUBLIC_MARKETPLACE_GIT_URL.removesuffix(".git") + "/blob/main"
TOOL_MATRIX_RELATIVE = (
    planning_store.initiative_dir(Path(), "steward")
    / "design-thinking-bmad-marketplace-2026-10-20"
    / "tool-support-matrix.md"
).as_posix()
#: A ``related`` entry that names a skill listing, ``@<scope>/<slug>`` (matched whole, loop 5, row 83); the card
#: links it to the sibling skill card. Any other string under ``related`` is text on the card.
_RELATED_SKILL = re.compile(r"^@([a-z0-9][a-z0-9-]*)/([a-z0-9][a-z0-9-]*)$")


class MarketplaceIndexError(ValueError):
    """The index document or a listing row is not usable."""


class MarketplacePagesDisabled(RuntimeError):
    """``write_site`` was asked to run while the flag is off, or with no flag tree to read."""


def pages_enabled(*, flags_path: Path | str | None = None) -> bool:
    """Whether regeneration is allowed in the current environment."""
    return read_boolean(FLAG_KEY, False, flags_path=flags_path)


def _require_enabled(flags_path: Path | str | None, what: str) -> None:
    """Refuse, naming the cause: no flag tree at all (a call from outside the repository) or the flag off."""
    if cutover_root.resolve_flags_path(flags_path) is None:
        raise MarketplacePagesDisabled(
            f"{FLAG_KEY}: no flag tree found (set PYFORGE_FLAGS_PATH, pass flags_path, or run from the "
            f"repository root, whose src/platform/config/flags.json is the tree); the marketplace {what} was not written"
        )
    if not pages_enabled(flags_path=flags_path):
        raise MarketplacePagesDisabled(f"{FLAG_KEY} is off; the marketplace {what} was not written")


def listing_from_estate_module(row: dict[str, Any]) -> dict[str, Any]:
    """Map one ``registry/estate.yaml`` ``modules[]`` row onto an index listing.

    Field names match what ``EstateListingsSource`` already reads (``name``,
    ``description``, ``repository``, ``version``, ``trust_tier``, ``source``,
    ``install_hint``). ``kind`` is ``module``. No row is invented when
    ``modules`` is empty.
    """
    if not isinstance(row, dict):
        raise MarketplaceIndexError("an estate module row must be a mapping")
    name = row.get("name")
    if not isinstance(name, str) or not name:
        raise MarketplaceIndexError("an estate module row needs a name")
    if not SLUG.fullmatch(name):
        # matched whole and raw, as the index rows are (loop 4, row 77): "bmad\n" is not bmad
        raise MarketplaceIndexError(f"an estate module name must match {SLUG.pattern}, got {name!r}")
    trust = row.get("trust_tier") or "unverified"
    source = row.get("source") or "estate-listings"
    version = row.get("version")
    return {
        "id": f"module/{name}",
        "kind": "module",
        "scope": "module",
        "slug": name,
        "name": name,
        "title": str(row.get("display_name") or name),
        "description": str(row.get("description") or ""),
        "version": None if version is None else str(version),
        "trust_tier": str(trust),
        "source": str(source),
        "jobs": ["find", "install"],
        "path": None,
        "repository": row.get("repository"),
        "install_hint": row.get("install_hint"),
        "lane": "code-backed",
        "contribution_lane": "code-backed",
        "requires": {"packages": []},
    }


def _require_str(row: dict[str, Any], key: str, where: str) -> str:
    value = row.get(key)
    if not isinstance(value, str) or not value.strip():
        raise MarketplaceIndexError(f"{where}: {key} must be a non-empty string")
    return value.strip()


def _require_exact(row: dict[str, Any], key: str, where: str) -> str:
    """A non-empty string with no surrounding whitespace: ``id``, ``path``, ``kind``, ``trust_tier``, ``source``,
    ``name`` and a package's ``name`` flow raw into ``listings.json``, the folder lookup and the card, so a stripped
    comparison would admit ``" mason/environment"`` or ``" skill"`` (loop 3, row 53; loop 4, row 66)."""
    value = _require_str(row, key, where)
    if row.get(key) != value:
        raise MarketplaceIndexError(f"{where}: {key} {row.get(key)!r} carries surrounding whitespace")
    return value


def _require_slug(row: dict[str, Any], key: str, where: str) -> str:
    """The raw value must match ``SLUG`` whole: a stripped match would let ``" mason"`` flow into hrefs and zip names,
    and ``re.match`` against ``$`` would let ``"mason\\n"`` (a double-quoted YAML scalar) through (loop 3, row 57)."""
    value = row.get(key)
    if not isinstance(value, str) or not SLUG.fullmatch(value):
        raise MarketplaceIndexError(f"{where}: {key} {value!r} must match {SLUG.pattern}")
    return value


def validate_listing(row: dict[str, Any], *, root: Path | None = None) -> None:
    """Raise ``MarketplaceIndexError`` when a listing breaks the index schema.

    ``root`` is the marketplace directory; given, a skill's folder and its
    ``SKILL.md`` must exist there.
    """
    if not isinstance(row, dict):
        raise MarketplaceIndexError("a listing must be a mapping")
    ident = _require_exact(row, "id", "listing")
    kind = _require_exact(row, "kind", ident)
    if kind not in KINDS:
        raise MarketplaceIndexError(f"{ident}: kind {kind!r} is not one of {sorted(KINDS)}")
    trust = _require_exact(row, "trust_tier", ident)
    if trust not in TRUST_TIERS:
        raise MarketplaceIndexError(f"{ident}: trust_tier {trust!r} is not a v1 tier name")
    tier = row.get("tier")
    if tier is not None:
        if tier not in TIER_TO_TRUST:
            raise MarketplaceIndexError(f"{ident}: tier {tier!r} is not a bmp tier")
        expected_trust = TIER_TO_TRUST[str(tier)]
        if trust != expected_trust:
            raise MarketplaceIndexError(f"{ident}: tier {tier} maps to trust_tier {expected_trust}, got {trust}")
    _require_exact(row, "name", ident)
    _require_exact(row, "source", ident)
    jobs = row.get("jobs") or []
    if not isinstance(jobs, list) or any(not isinstance(item, str) for item in jobs):
        raise MarketplaceIndexError(f"{ident}: jobs must be a list of strings")
    unknown = sorted(set(jobs) - JOBS)
    if unknown:
        raise MarketplaceIndexError(f"{ident}: unknown jobs {unknown}")
    lane = row.get("lane")
    contribution = row.get("contribution_lane")
    if lane is not None and contribution is not None and lane != contribution:
        raise MarketplaceIndexError(f"{ident}: lane and contribution_lane differ")
    chosen = lane if lane is not None else contribution
    if chosen is not None and chosen not in LANES:
        raise MarketplaceIndexError(f"{ident}: lane {chosen!r} is not a known lane")
    if kind == "skill" and chosen is None:
        raise MarketplaceIndexError(f"{ident}: lane is required for a skill (instructions-only or code-backed)")
    packages = _validate_requires(row, ident)
    if kind == "skill" and chosen is not None:
        # A skill's lane is what its packages say (review 2026-10-28, row 3). A module's package is the module.
        if chosen == "code-backed" and not packages:
            raise MarketplaceIndexError(f"{ident}: lane code-backed requires at least one package under requires")
        if chosen == "instructions-only" and packages:
            raise MarketplaceIndexError(f"{ident}: lane instructions-only names a package under requires")
    _validate_install_targets(row, ident)
    _validate_verified_at(row, ident)
    if kind == "skill":
        scope = _require_slug(row, "scope", ident)
        slug = _require_slug(row, "slug", ident)
        path = _require_exact(row, "path", ident)
        expected = f"skills/{scope}/{slug}"
        if path != expected:
            raise MarketplaceIndexError(f"{ident}: path {path!r} must be {expected!r}")
        if ident != f"{scope}/{slug}":
            raise MarketplaceIndexError(f"{ident}: a skill's id must be {scope}/{slug}")
        if root is not None:
            folder = _contained_folder(root, path, ident)
            if not (folder / "SKILL.md").is_file():
                raise MarketplaceIndexError(f"{ident}: {path}/SKILL.md is missing")
            _validate_skill_folder(folder, ident)
            _validate_skill_name(folder / "SKILL.md", f"{scope}-{slug}", ident)
    else:
        for key in ("scope", "slug"):
            if row.get(key) is not None:
                _require_slug(row, key, ident)
        if row.get("slug") is None and not SLUG.fullmatch(str(row["name"])):
            raise MarketplaceIndexError(f"{ident}: name {row['name']!r} names the card; it must match {SLUG.pattern}")
        # A non-skill row's folder, when it names one, sits under its kind's directory (review loop 2, row 20).
        kind_path = row.get("path")
        if kind_path is not None:
            expected = f"{KIND_DIRS[kind]}/{row.get('slug') or row['name']}"
            if not isinstance(kind_path, str) or not _safe_relative(kind_path) or kind_path != expected:
                raise MarketplaceIndexError(f"{ident}: path {kind_path!r} must be {expected!r}")
            if root is not None:
                _contained_folder(root, kind_path, ident)
    _validate_docs(row, ident)
    _validate_related(row, ident)
    try:
        json.dumps(row)
    except TypeError as exc:
        raise MarketplaceIndexError(f"{ident}: a value is not JSON (an unquoted YAML date or time?): {exc}") from exc


def _validate_related(row: dict[str, Any], ident: str) -> None:
    """``related`` is a list of strings; an entry that starts with ``@`` is a whole ``@<scope>/<slug>`` reference
    (loop 5, row 84: an int raised a raw ``TypeError`` from the cross-reference, a bare string was iterated character
    by character, and ``@Warden/Scan`` or ``@warden/scan/extra`` passed as free text, so the rule held only for a
    reference spelled right). Whether the reference names a skill listing, and not this one, is ``_check_rows``'s.
    An entry is held whole like every other string field: not empty, no surrounding whitespace (``" @warden/scan"``
    passed the ``@`` test as text and rendered unlinked), and no entry twice (Story 109.8, ``DW-steward-109-3-1``)."""
    related = row.get("related")
    if related is None:
        return
    if not isinstance(related, list) or any(not isinstance(item, str) for item in related):
        raise MarketplaceIndexError(f"{ident}: related must be a list of strings")
    seen: set[str] = set()
    for item in related:
        if not item.strip():
            raise MarketplaceIndexError(f"{ident}: related {item!r} is empty")
        if item != item.strip():
            raise MarketplaceIndexError(f"{ident}: related {item!r} carries surrounding whitespace")
        if item in seen:
            raise MarketplaceIndexError(f"{ident}: related {item!r} appears twice")
        seen.add(item)
        if item.startswith("@") and not _RELATED_SKILL.fullmatch(item):
            raise MarketplaceIndexError(f"{ident}: related {item!r} must be @<scope>/<slug> ({SLUG.pattern} each)")


def _contained_folder(root: Path, relative: str, ident: str) -> Path:
    """The listing's folder under ``root``: a directory, not a symlink at any level, whose resolved path stays inside
    the resolved marketplace (loop 3, row 42: ``skills/linked -> /outside`` passed the leaf-only check, so both
    manifests were written for a folder outside the tree)."""
    folder = root / relative
    probe = root
    for part in relative.split("/"):
        probe = probe / part
        if probe.is_symlink():
            raise MarketplaceIndexError(
                f"{ident}: {probe.relative_to(root).as_posix()} is a symlink; folder {relative} is refused"
            )
    if not folder.is_dir():
        raise MarketplaceIndexError(f"{ident}: folder {relative} is not a directory in {root}")
    if not folder.resolve().is_relative_to(root.resolve()):
        raise MarketplaceIndexError(f"{ident}: folder {relative} resolves outside the marketplace")
    return folder


def _validate_requires(row: dict[str, Any], ident: str) -> list[dict[str, Any]]:
    """The package entries, each with a non-empty ``name`` and a bool ``published``."""
    requires = row.get("requires")
    if requires is None:
        return []
    if isinstance(requires, dict):
        packages = requires.get("packages", [])
        if not isinstance(packages, list):
            raise MarketplaceIndexError(f"{ident}: requires.packages must be a list")
        entries = packages
    elif isinstance(requires, list):
        for item in requires:
            if not isinstance(item, dict) or not isinstance(item.get("kind"), str):
                raise MarketplaceIndexError(f"{ident}: each requires entry needs a kind")
        entries = [item for item in requires if item.get("kind") == "package"]
    else:
        raise MarketplaceIndexError(f"{ident}: requires must be a list of kinds or a packages mapping")
    for item in entries:
        if not isinstance(item, dict):
            raise MarketplaceIndexError(f"{ident}: each requires package must be a mapping")
        _require_exact(item, "name", f"{ident} requires")
        if not isinstance(item.get("published"), bool):
            raise MarketplaceIndexError(f"{ident}: requires package {item['name']} needs published: true or false")
    return [item for item in entries if isinstance(item, dict)]


def _validate_install_targets(row: dict[str, Any], ident: str) -> None:
    install = row.get("install")
    if not isinstance(install, dict) or "targets" not in install:
        return
    targets = install.get("targets")
    if not isinstance(targets, list) or not targets:
        raise MarketplaceIndexError(f"{ident}: install.targets must be a non-empty list")
    for target in targets:
        if not isinstance(target, str) or not _allowed_install_target(target):
            raise MarketplaceIndexError(
                f"{ident}: install target {target!r} must be {' or '.join(INSTALL_TARGETS)}, "
                f"or one folder under either whose name matches {SLUG.pattern}"
            )


def _allowed_install_target(target: str) -> bool:
    """``.agents/skills``, ``.claude/skills``, or one folder under either; never absolute, never ``.`` or ``..``.

    Split on ``/`` rather than through ``PurePosixPath``, which drops ``.`` segments before they can be refused.
    """
    if not target or "\\" in target:
        return False
    parts = target.split("/")
    if any(part in ("", ".", "..") for part in parts):
        return False
    head = "/".join(parts[:2])
    if head not in INSTALL_TARGETS or len(parts) > 3:
        return False
    return len(parts) == 2 or SLUG.fullmatch(parts[2]) is not None


def _safe_relative(value: str) -> bool:
    """A relative POSIX path with no empty, ``.`` or ``..`` part, no backslash and no trailing slash."""
    if not value or "\\" in value:
        return False
    parts = value.split("/")
    return not any(part in ("", ".", "..") for part in parts)


def _validate_skill_folder(folder: Path, ident: str) -> None:
    """What a skill folder may hold (review loop 2, rows 23 and 38): ``SKILL.md``, ``steps.md``, ``listing.yaml``
    and text files under ``references/``; regular files only (no symlink, no FIFO), no dot entry, no other file; one file under
    :data:`MAX_SHIPPED_FILE_BYTES` and the folder under :data:`MAX_SHIPPED_FOLDER_BYTES`. The mount and the release
    zip ship exactly this set, so the folder a teammate copies from git is the same skill."""
    total = 0
    suffixes = ", ".join(sorted(SHIPPED_TEXT_SUFFIXES))
    for entry in sorted(folder.rglob("*")):
        rel = entry.relative_to(folder).as_posix()
        if entry.is_symlink():
            raise MarketplaceIndexError(f"{ident}: {rel} is a symlink; a skill folder ships regular files only")
        parts = rel.split("/")
        if any(part.startswith(".") for part in parts):
            raise MarketplaceIndexError(f"{ident}: {rel} is a dot entry; it does not ship")
        if entry.is_dir():
            if parts[0] != REFERENCES_DIR:
                raise MarketplaceIndexError(
                    f"{ident}: {rel}/ is not {REFERENCES_DIR}/; a skill folder holds "
                    f"{', '.join(SKILL_FILES)} and {REFERENCES_DIR}/"
                )
            continue
        if not entry.is_file():
            # a FIFO, a socket or a device node (loop 3, row 43): read_text would block or throw on it
            raise MarketplaceIndexError(f"{ident}: {rel} is not a regular file")
        if len(parts) == 1:
            if parts[0] not in SKILL_FILES:
                raise MarketplaceIndexError(f"{ident}: {rel} is not one of {', '.join(SKILL_FILES)}; it does not ship")
        elif parts[0] != REFERENCES_DIR:
            raise MarketplaceIndexError(f"{ident}: {rel} is outside {REFERENCES_DIR}/; it does not ship")
        elif entry.suffix.lower() not in SHIPPED_TEXT_SUFFIXES:
            raise MarketplaceIndexError(f"{ident}: {rel}: {REFERENCES_DIR}/ ships text files only ({suffixes})")
        size = entry.stat().st_size
        if size > MAX_SHIPPED_FILE_BYTES:
            raise MarketplaceIndexError(
                f"{ident}: {rel} is {size} bytes; one shipped file is at most {MAX_SHIPPED_FILE_BYTES}"
            )
        total += size
    if total > MAX_SHIPPED_FOLDER_BYTES:
        raise MarketplaceIndexError(f"{ident}: the folder ships {total} bytes; the cap is {MAX_SHIPPED_FOLDER_BYTES}")


def _validate_docs(row: dict[str, Any], ident: str) -> None:
    docs = row.get("docs")
    if docs is None:
        return
    if not isinstance(docs, dict):
        raise MarketplaceIndexError(f"{ident}: docs must be a mapping")
    steps = docs.get("steps")
    if steps is not None:
        if not isinstance(steps, str) or not _safe_relative(steps.strip()):
            raise MarketplaceIndexError(
                f"{ident}: docs.steps {steps!r} must be a relative path inside the skill folder (no .., no leading /)"
            )
        if not isinstance(row.get("path"), str) or not row.get("path"):
            raise MarketplaceIndexError(f"{ident}: docs.steps is declared but the listing has no path to read it under")
    card = docs.get("card")
    if card is not None:
        expected = _card_href(row)
        if card != expected:
            raise MarketplaceIndexError(f"{ident}: docs.card {card!r} must be {expected!r} (relative to the site root)")


def _validate_verified_at(row: dict[str, Any], ident: str) -> None:
    value = row.get("verified_at")
    if value is None:
        return
    if isinstance(value, (_dt.date, _dt.datetime)):
        raise MarketplaceIndexError(
            f"{ident}: verified_at must be a quoted YYYY-MM-DD string or null; an unquoted {value.isoformat()} is a YAML date"
        )
    if not isinstance(value, str) or not ISO_DATE.match(value):
        raise MarketplaceIndexError(f"{ident}: verified_at {value!r} must be a quoted YYYY-MM-DD string or null")
    try:
        _dt.date.fromisoformat(value)
    except ValueError as exc:
        raise MarketplaceIndexError(f"{ident}: verified_at {value!r} is not a calendar date") from exc


def _validate_skill_name(skill_md: Path, expected: str, ident: str) -> None:
    """The ``SKILL.md`` frontmatter ``name`` is the plugin name ``<scope>-<slug>``, compared raw: Claude Code lists a
    plugin's skill as ``<plugin>:<name>``, and the card prints ``<plugin>:<plugin>`` (Story 109.7,
    ``DW-steward-109-6-1``). Called after ``_validate_skill_folder``, so the file is a regular, contained file."""
    try:
        text = skill_md.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError) as exc:
        raise MarketplaceIndexError(
            f"{ident}: SKILL.md is not a readable UTF-8 text file ({exc}); its name must be {expected!r}"
        ) from exc
    if text.startswith("\ufeff"):
        raise MarketplaceIndexError(
            f"{ident}: SKILL.md starts with a byte-order mark; its frontmatter opens on line 1 and its name must be "
            f"{expected!r}"
        )
    lines = text.splitlines()
    end = next((i for i, line in enumerate(lines[1:], 1) if line.rstrip() == "---"), None)
    if not lines or lines[0].rstrip() != "---" or end is None:
        raise MarketplaceIndexError(f"{ident}: SKILL.md has no YAML frontmatter; its name must be {expected!r}")
    try:
        meta = yaml.safe_load("\n".join(lines[1:end]))
    except (yaml.YAMLError, RecursionError) as exc:
        raise MarketplaceIndexError(
            f"{ident}: SKILL.md frontmatter is not valid YAML ({exc}); its name must be {expected!r}"
        ) from exc
    name = meta.get("name") if isinstance(meta, dict) else None
    if name != expected:
        raise MarketplaceIndexError(f"{ident}: SKILL.md name {name!r} must be {expected!r}, the plugin name")


def _plugin_name(row: dict[str, Any]) -> str:
    return f"{row['scope']}-{row['slug']}"


def _check_rows(rows: list[dict[str, Any]]) -> None:
    """Across the listings: unique ids, unique cards and unique ``<scope>-<slug>`` plugin names; no plugin named like
    the site release's own asset (loop 4, row 60); every ``related`` ``@scope/slug`` names a listing (row 76)."""
    seen_ids: dict[str, int] = {}
    seen_cards: dict[str, str] = {}
    seen_plugins: dict[str, str] = {}
    for row in rows:
        ident = str(row["id"])
        if ident in seen_ids:
            raise MarketplaceIndexError(f"{ident}: duplicate id")
        seen_ids[ident] = 1
        href = _card_href(row)
        if href in seen_cards:
            raise MarketplaceIndexError(f"{ident}: card {href} is also {seen_cards[href]}'s")
        seen_cards[href] = ident
        if row.get("kind") == "skill":
            plugin = _plugin_name(row)
            if plugin == RELEASE_TAG:
                raise MarketplaceIndexError(
                    f"{ident}: plugin and zip name {plugin} is the site release's own asset ({RELEASE_TAG}.zip)"
                )
            if plugin in seen_plugins:
                raise MarketplaceIndexError(f"{ident}: plugin and zip name {plugin} is also {seen_plugins[plugin]}'s")
            seen_plugins[plugin] = ident
    # a reference names a skill row, whose card is skills/<scope>/<slug>.html, the href the card builds (loop 5, row
    # 83: @module/bmad passed against the module's id and linked a card no render produces)
    skills = {str(row["id"]) for row in rows if row.get("kind") == "skill"}
    for row in rows:
        for item in row.get("related") or []:
            match = _RELATED_SKILL.fullmatch(str(item))
            if match and f"{match.group(1)}/{match.group(2)}" not in skills:
                raise MarketplaceIndexError(f"{row['id']}: related {item} names no skill listing")
            if match and f"{match.group(1)}/{match.group(2)}" == str(row["id"]):
                # the card would link itself (Story 109.8, DW-steward-109-3-1)
                raise MarketplaceIndexError(f"{row['id']}: related {item} names this listing itself")


def listings_from_document(document: dict[str, Any], *, root: Path | None = None) -> list[dict[str, Any]]:
    """Listings from an index document or from ``registry/estate.yaml``."""
    if not isinstance(document, dict):
        raise MarketplaceIndexError("the index must be a mapping")
    if "listings" in document:
        schema = document.get("schema")
        if schema != SCHEMA_ID:
            raise MarketplaceIndexError(f"schema must be {SCHEMA_ID}, got {schema!r}")
        version = document.get("index_version", INDEX_VERSION)
        if version != INDEX_VERSION:
            raise MarketplaceIndexError(f"index_version must be {INDEX_VERSION}, got {version!r}")
        rows = document.get("listings")
        if not isinstance(rows, list):
            raise MarketplaceIndexError("listings must be a list")
    elif "modules" in document:
        modules = document.get("modules")
        if modules is None:
            modules = []
        if not isinstance(modules, list):
            raise MarketplaceIndexError("modules must be a list")
        rows = [listing_from_estate_module(row) for row in modules]
    else:
        raise MarketplaceIndexError("document needs listings or modules")
    for row in rows:
        validate_listing(row, root=root)
    _check_rows(rows)
    return sorted(rows, key=lambda row: str(row["id"]))


def _load_yaml(path: Path) -> Any:
    """``yaml.safe_load`` of ``path``, a listing error (not a raw ``yaml.YAMLError``) when it does not parse, and
    (loop 5, row 86) when it is not UTF-8 text or cannot be read. A path that exists but is not a regular file (a
    FIFO, which blocked the read forever; a directory; a symlink) is refused before any read (loop 6, row 98)."""
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise MarketplaceIndexError(f"{path}: not a regular file; a listing is read from a regular file only")
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError) as exc:
        raise MarketplaceIndexError(f"{path}: not a readable UTF-8 text file ({exc})") from exc
    try:
        return yaml.safe_load(text)
    except (yaml.YAMLError, RecursionError) as exc:  # a deeply nested document is named too (Story 109.7)
        raise MarketplaceIndexError(f"{path}: not valid YAML ({exc})") from exc


def load_listings(path: Path, *, root: Path | None = None) -> list[dict[str, Any]]:
    """Load listings from ``path`` (index schema or estate registry)."""
    document = _load_yaml(path)
    if document is None:
        document = {}
    return listings_from_document(document, root=root)


def _card_href(row: dict[str, Any]) -> str:
    """The card's path relative to the site root: ``skills/<scope>/<slug>.html`` for a skill, ``<kind dir>/<slug>.html`` otherwise."""
    kind = str(row.get("kind") or "")
    directory = KIND_DIRS.get(kind)
    if directory is None:
        raise MarketplaceIndexError(f"{row.get('id')}: kind {kind!r} has no card directory")
    slug = str(row.get("slug") or row.get("name") or "")
    if kind == "skill":
        return f"{directory}/{row.get('scope')}/{slug}.html"
    return f"{directory}/{slug}.html"


def _package_entries(row: dict[str, Any]) -> list[dict[str, Any]]:
    """Package requires, whether the row uses P2's list or ``{packages: [...]}``."""
    requires = row.get("requires")
    if isinstance(requires, dict):
        packages = requires.get("packages") or []
        return [item for item in packages if isinstance(item, dict)]
    if isinstance(requires, list):
        return [item for item in requires if isinstance(item, dict) and item.get("kind", "package") == "package"]
    return []


def _requires_notes(row: dict[str, Any]) -> list[str]:
    notes: list[str] = []
    for package in _package_entries(row):
        name = str(package.get("name") or "")
        if package.get("published") is False and name:
            detail = str(package.get("note") or "not on PyPI or conda-forge")
            notes.append(f"{name}: {detail}")
    return notes


def _listing_lane(row: dict[str, Any]) -> str | None:
    lane = row.get("lane", row.get("contribution_lane"))
    return None if lane is None else str(lane)


def _install_targets(row: dict[str, Any]) -> tuple[str, ...]:
    install = row.get("install")
    if isinstance(install, dict) and isinstance(install.get("targets"), list) and install["targets"]:
        return tuple(str(item) for item in install["targets"])
    return INSTALL_TARGETS


def _verified_text(row: dict[str, Any]) -> str:
    value = row.get("verified_at")
    return f"Verified {value}" if isinstance(value, str) and value else "Never verified"


def _steps_text(row: dict[str, Any], steps_root: Path | None) -> str | None:
    """Read ``docs.steps``, a path inside the skill folder (P2: a bare filename next to ``SKILL.md``).

    The candidate is resolved and must stay under the skill folder; a
    traversing or absolute ``docs.steps`` is refused before anything is
    written (review 2026-10-28, row 1). A declared file that is missing is a
    listing error too.
    """
    if steps_root is None:
        return None
    docs = row.get("docs")
    if not isinstance(docs, dict):
        return None
    relative = docs.get("steps")
    if not isinstance(relative, str) or not relative.strip():
        return None
    relative = relative.strip()
    skill_path = row.get("path")
    if not isinstance(skill_path, str) or not skill_path:
        raise MarketplaceIndexError(f"{row['id']}: docs.steps is declared but the listing has no path to read it under")
    if not _safe_relative(relative) or not _safe_relative(skill_path):
        raise MarketplaceIndexError(f"{row['id']}: docs.steps {relative!r} must stay inside {skill_path}")
    folder = (steps_root / skill_path).resolve()
    if not folder.is_relative_to(steps_root.resolve()):
        raise MarketplaceIndexError(f"{row['id']}: path {skill_path!r} resolves outside the marketplace")
    candidate = (folder / relative).resolve()
    if not candidate.is_relative_to(folder):
        raise MarketplaceIndexError(f"{row['id']}: docs.steps {relative!r} resolves outside {skill_path}")
    if not candidate.is_file():
        raise MarketplaceIndexError(f"{row['id']}: docs.steps {relative!r} is not a file under {skill_path}")
    return candidate.read_text(encoding="utf-8")


# ------------------------------------------------------------------------------------------ markdown

#: A fence opens with three or more backticks or tildes (matched after the line's indent is taken off, so a fence
#: under a list item or indented four spaces still opens); the info string's first word, cut at the first ``,`` or
#: ``{``, is the language (``bash title=x``, ``python,linenos`` and ``bash{.cls}`` are still bash and python fences;
#: ``{r}`` has none); a backtick fence's info string holds no backtick (loop 3, row 46).
_FENCE = re.compile(r"^(`{3,}|~{3,})[ \t]*(\S*)(.*)$")
_HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
_BULLET = re.compile(r"^( *)[-*]\s+(.*)$")
#: An ordered marker is one or two digits (loop 3, row 47: ``2026. The year`` is a paragraph, not a list).
_ORDERED = re.compile(r"^( *)(\d{1,2})[.)]\s+(.*)$")
_CODE_SPAN = re.compile(r"(`[^`]+`)")
_STRONG = re.compile(r"\*\*([^*]+)\*\*")
#: ``[text](url)``; a preceding ``!`` (an image) leaves the whole thing literal.
_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")


def _link_href(url: str, link_base: str | None) -> str | None:
    """The ``href`` for a markdown target, or ``None`` when it stays literal text (loop 3, row 47).

    ``http(s)`` targets pass through. A relative target (no scheme, not ``/``-rooted, not protocol-relative, no
    ``..`` or empty segment, decoded or not; a leading ``./`` dropped) is prefixed with ``link_base`` so a card
    beside the mounted skill folder points into it; with ``link_base`` ``None`` (a card whose folder the mount does
    not carry, loop 4, row 58) a relative target stays literal. A fragment-only target passes through. Any other
    scheme, ``//host``, ``/rooted`` and a traversing path stay literal.
    """
    if url.startswith("#"):
        return url
    head = url.split("/", 1)[0]
    scheme = url.split(":", 1)[0].lower() if ":" in head else ""
    if scheme:
        return url if scheme in ("http", "https") and url.lower().startswith(f"{scheme}://") else None
    if url.startswith("/") or link_base is None:
        return None
    while url.startswith("./"):  # a leading ./ names the same folder (loop 4, row 61)
        url = url[2:]
    if ":" in url.split("/", 1)[0]:
        # loop 5, row 81: the strip ran after the scheme test, so ./javascript:x lost its ./ and became a
        # javascript: href; a stripped target whose first segment holds a colon is a scheme, never a file
        return None
    path = url.split("#", 1)[0].split("?", 1)[0]
    # the rule holds for the decoded path too: %2e%2e is .. to the browser (row 61)
    if not path or not _safe_relative(path) or not _safe_relative(urllib.parse.unquote(path)):
        return None
    return f"{link_base}{url}"


def _inline(text: str, link_base: str | None = None) -> str:
    """Escaped text with ``code`` spans, ``**strong**`` and ``[text](url)`` links; nothing else is markup.

    Links are substituted before ``**strong**`` and held as placeholders while it runs, so a ``**`` inside a
    destination stays in the ``href`` and an unbalanced one leaves no open ``<strong>`` (Story 109.8,
    ``DW-steward-109-3-6``); a strong span around a link still wraps it, and a link's own text still takes strong.
    U+0000 is the placeholder's delimiter; ``render_markdown``, the one caller, has replaced it with U+FFFD already
    (CommonMark's rule; review loop 2, row 12)."""
    anchors: list[str] = []

    def link(match: re.Match[str]) -> str:
        target = match.group(2)
        if target.startswith("&lt;"):
            # a CommonMark <destination>, escaped already (loop 5, row 93): whole-bracketed with no bracket inside,
            # else literal text (loop 6, row 107). A destination that does not start with `<` is a plain one, where
            # CommonMark admits `<` and `>` (loop 7, row 117: `?q=<a>` was left literal)
            inner = target[4:-4] if len(target) >= 8 and target.endswith("&gt;") else None
            if inner is None or "&lt;" in inner or "&gt;" in inner:
                return match.group(0)
            target = inner
        href = _link_href(target, link_base)
        if href is None:
            return match.group(0)
        label = _STRONG.sub(r"<strong>\1</strong>", match.group(1))
        anchors.append(f'<a href="{href}">{label}</a>')
        return f"\x00{len(anchors) - 1}\x00"

    rendered: list[str] = []
    # re.split with one group alternates text and code span; the odd parts are the spans (a bare "``" in text is
    # text, loop 3's non-fence case)
    for index, part in enumerate(_CODE_SPAN.split(html.escape(text))):
        if index % 2:
            rendered.append(f"<code>{part[1:-1]}</code>")
        else:
            held = _STRONG.sub(r"<strong>\1</strong>", _LINK.sub(link, part))
            rendered.append(re.sub(r"\x00(\d+)\x00", lambda found: anchors[int(found.group(1))], held))
    return "".join(rendered)


def _expand_leading(line: str) -> str:
    """``line`` with the tabs of its leading whitespace expanded to four-column stops; the rest is untouched."""
    rest = line.lstrip(" \t")
    return line[: len(line) - len(rest)].expandtabs(4) + rest


def _dedent_columns(line: str, columns: int) -> str:
    """``line`` with ``columns`` columns of leading whitespace removed, a tab reaching the next four-column stop; a
    tab that crosses the boundary leaves its remaining columns as spaces (CommonMark's rule)."""
    column = index = 0
    while index < len(line) and column < columns and line[index] in " \t":
        column += 1 if line[index] == " " else 4 - column % 4
        index += 1
    return " " * max(column - columns, 0) + line[index:]


def _opens(line: str) -> tuple[str, str, int] | None:
    """``(marker, language, indent)`` when ``line`` opens a fence, else ``None``."""
    stripped = line.lstrip()
    fence = _FENCE.match(stripped)
    if not fence:
        return None
    marker, info, tail = fence.group(1), fence.group(2), fence.group(3)
    if marker[0] == "`" and "`" in info + tail:
        return None
    language = re.split(r"[,{]", info, maxsplit=1)[0]
    return marker, language, len(line) - len(stripped)


def _closes(line: str, marker: str, indent: int) -> bool:
    """A closing fence: the opening marker's character, at least as long, nothing else, indented at most three
    spaces past the opening fence (loop 3, row 46: a deeper-indented backtick line is code, not the close)."""
    stripped = line.strip()
    leading = len(line) - len(line.lstrip(" "))
    return (
        leading <= indent + 3
        and stripped.startswith(marker[0])
        and set(stripped) == {marker[0]}
        and len(stripped) >= len(marker)
    )


#: One list item: ordered?, the marker's number (1 for a bullet), text, nested items ``(ordered?, number, text)``.
_Item = tuple[bool, int, str, list[tuple[bool, int, str]]]


def _list_html(ordered: bool, start: int, rows: list[str]) -> str:
    tag = "ol" if ordered else "ul"
    attribute = f' start="{start}"' if ordered and start != 1 else ""
    return f"<{tag}{attribute}>" + "".join(rows) + f"</{tag}>"


def render_markdown(
    text: str, *, heading_offset: int = 1, link_base: str | None = None, skip_leading_h1: bool = False
) -> str:
    """A deterministic minimal renderer for ``steps.md`` (review 2026-10-28, row 5; loop 2, row 25; loop 3, rows
    46, 47 and 55).

    Recognised: ATX headings (demoted by ``heading_offset`` levels, so the
    card keeps its one ``h1``; with ``skip_leading_h1`` the text's first line,
    when it is a ``#`` heading, is dropped), fenced code blocks (backtick or
    tilde, an info string, any indent, closed by a fence of the same marker
    indented at most three spaces past the opening), ``-``/``*`` bullet and
    ``1.`` ordered lists (one level of nesting, by indent or by a marker
    before a top-level item's text as in ``- - x``, each level with its own
    tag and an ``<ol>`` carrying ``start`` when its first marker is not 1;
    past that one level a marker stays text, and an item indented deeper
    than the nested one joins the nested list; an indented following line
    continues the item; a fence inside a list closes the list),
    blank-line-separated paragraphs, inline ``code`` spans, ``**strong**``
    and ``[text](url)`` links to ``http(s)`` or
    relative targets, the relative ones prefixed with ``link_base`` (the
    default ``None`` leaves a relative target literal, loop 5, row 81).
    Everything is HTML-escaped first; raw HTML, images, ``//host`` and
    ``/rooted`` links stay literal text. Pure: the same text renders the
    same bytes.
    """
    # U+0000 is _inline's placeholder delimiter; CommonMark renders it as U+FFFD everywhere, a fence and its info
    # string included (Story 109.8, review loop 1, row 10)
    text = text.replace("\x00", "\ufffd")
    # a leading tab counts as four columns, so a tab-indented close, nested item or fence behaves like a
    # space-indented one (loop 4, row 68); a tab inside a line, in a fence body or a code span, is emitted as it is
    # (loop 5, row 82: expanding every tab rewrote a Makefile fence)
    raws = text.splitlines()
    lines = [_expand_leading(line) for line in raws]
    if skip_leading_h1:
        first = next((i for i, line in enumerate(lines) if line.strip()), None)
        # the leading title is any level-1 ATX heading, indented or tab-separated, even an empty one (row 67)
        if first is not None and re.fullmatch(r"#(\s+.*)?", lines[first].strip()):
            lines, raws = lines[first + 1 :], raws[first + 1 :]
    out: list[str] = []
    paragraph: list[str] = []
    items: list[_Item] = []

    def inline(part: str) -> str:
        return _inline(part, link_base)

    def flush_paragraph() -> None:
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    def flush_list() -> None:
        if not items:
            return
        rows = []
        for _ordered, _number, item, nested in items:
            inner = ""
            # consecutive nested items of one kind form one list; a change of marker starts another (row 68)
            run: list[tuple[bool, int, str]] = []
            for child in nested:
                if run and run[0][0] != child[0]:
                    inner += _list_html(run[0][0], run[0][1], [f"<li>{inline(text)}</li>" for _, _, text in run])
                    run = []
                run.append(child)
            if run:
                inner += _list_html(run[0][0], run[0][1], [f"<li>{inline(text)}</li>" for _, _, text in run])
            rows.append(f"<li>{inline(item)}{inner}</li>")
        out.append(_list_html(items[0][0], items[0][1], rows))
        items.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        opened = _opens(line)
        if opened:
            flush_paragraph()
            flush_list()
            marker, language, indent = opened  # a fence under a list item: its lines lose that indent
            code: list[str] = []
            index += 1
            while index < len(lines) and not _closes(lines[index], marker, indent):
                body, raw = lines[index], raws[index]
                code.append(_dedent_columns(raw, indent) if body[:indent].strip() == "" else raw.lstrip())
                index += 1
            index += 1  # the closing fence, or the end of the text
            attribute = f' class="language-{html.escape(language, quote=True)}"' if language else ""
            out.append(f"<pre><code{attribute}>{html.escape(chr(10).join(code))}\n</code></pre>")
            continue
        heading = _HEADING.match(line)
        if heading:
            flush_paragraph()
            flush_list()
            level = min(len(heading.group(1)) + heading_offset, 6)
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
            index += 1
            continue
        bullet, numbered = _BULLET.match(line), _ORDERED.match(line)
        if bullet or numbered:
            flush_paragraph()
            ordered = numbered is not None
            if numbered:
                indent, number, body = len(numbered.group(1)), int(numbered.group(2)), numbered.group(3).strip()
            else:
                assert bullet is not None
                indent, number, body = len(bullet.group(1)), 1, bullet.group(2).strip()
            inner = body
            while nested_marker := (_BULLET.match(inner) or _ORDERED.match(inner)):
                inner = nested_marker.group(nested_marker.re.groups).strip()  # loop 5, row 93: `- - ```bash`
            if _opens(inner):
                # an item whose text is a fence opener is a fence at the text's column (row 68): re-read the line
                # as one, so its closer closes it instead of opening a block that swallows the rest
                # the opener's column in four-column stops (loop 6, row 99: `-\t```sh` counted the tab as one)
                prefix = line.rstrip()[: -len(inner)]
                lines[index] = " " * len(prefix.expandtabs(4)) + inner
                continue
            if items and indent >= 2:
                # past the one nesting level a marker before the text stays text (Story 109.8)
                items[-1][3].append((ordered, number, body))
            else:
                if items and items[0][0] != ordered:
                    flush_list()
                # a marker before a top-level item's text opens its nested list, as CommonMark nests `- - x`
                # (Story 109.8, DW-steward-109-3-3: the inner marker was item text)
                inner_marker = _BULLET.match(body) or _ORDERED.match(body)
                if inner_marker:
                    inner_ordered = inner_marker.re is _ORDERED
                    inner_number = int(inner_marker.group(2)) if inner_ordered else 1
                    inner_text = inner_marker.group(inner_marker.re.groups)
                    items.append((ordered, number, "", [(inner_ordered, inner_number, inner_text)]))
                else:
                    items.append((ordered, number, body, []))
            index += 1
            continue
        if items and line.startswith("  ") and line.strip():
            ordered, number, body, nested = items[-1]
            if nested:
                child_ordered, child_number, child = nested[-1]
                nested[-1] = (child_ordered, child_number, f"{child} {line.strip()}")
            else:
                items[-1] = (ordered, number, f"{body} {line.strip()}", nested)
            index += 1
            continue
        if not line.strip():
            flush_paragraph()
            flush_list()
            index += 1
            continue
        flush_list()
        paragraph.append(line.strip())
        index += 1
    flush_paragraph()
    flush_list()
    return "\n".join(out)


# --------------------------------------------------------------------------------------------- pages


#: The one block of a page's stylesheet that names a colour or a face (Story 130.2): each ``--pf-*`` property is a
#: site theme variable (Starlight's ``--sl-*``, ``docs-site/src/styles/theme.css``) with that file's light value as
#: its fallback, so a page under the site's header wears the theme the reader chose and a page opened alone from a
#: file reads light. ``(property, site variable, light fallback, dark fallback)``; a face has no dark value.
_THEME: tuple[tuple[str, str, str, str | None], ...] = (
    ("--pf-bg", "--sl-color-black", "#f1f3ef", "#12161a"),
    ("--pf-text", "--sl-color-white", "#1a2024", "#e7ebe6"),
    ("--pf-muted", "--sl-color-gray-2", "#3a444a", "#b7c0ba"),
    ("--pf-line", "--sl-color-gray-5", "#d3d8cf", "#2b3238"),
    ("--pf-surface", "--sl-color-gray-6", "#e7eae4", "#191e22"),
    ("--pf-link", "--sl-color-text-accent", "#7d4b0d", "#dd9a3f"),
    ("--pf-font", "--sl-font", '"IBM Plex Sans",system-ui,-apple-system,sans-serif', None),
    ("--pf-font-mono", "--sl-font-mono", '"IBM Plex Mono",ui-monospace,"SF Mono",Consolas,monospace', None),
    ("--pf-font-heading", "--sl-font-heading", '"Big Shoulders Display","IBM Plex Sans",sans-serif', None),
)


def _theme_block() -> str:
    """The fallback block: the light values under ``:root``, then the dark ones for a reader whose system is dark
    and whose page has no site theme above it. No rule after this block names a colour or a face."""
    light = ";".join(f"{name}:var({site},{light})" for name, site, light, _ in _THEME)
    dark = ";".join(f"{name}:var({site},{dark})" for name, site, _, dark in _THEME if dark is not None)
    return f":root{{{light}}}\n@media (prefers-color-scheme:dark){{:root{{{dark}}}}}\n"


#: Every rule under the fallback block reads ``--pf-*`` only. The text column and its gutter sit on ``main``, so a
#: header the site gives the page at assembly (herald Story 53.1) spans the body; long commands wrap or scroll, so
#: a page fits a 375 px screen.
_RULES = (
    "body{margin:0;font-family:var(--pf-font);line-height:1.5;color:var(--pf-text);background:var(--pf-bg)}\n"
    "main{box-sizing:border-box;max-width:46rem;margin:0 auto;padding:1.5rem 1rem 3rem;overflow-wrap:anywhere}\n"
    "h1,h2,h3{font-family:var(--pf-font-heading);line-height:1.2}\n"
    "a{color:var(--pf-link)}\n"
    "code{font-family:var(--pf-font-mono);font-size:.92em}\n"
    "pre{background:var(--pf-surface);border:1px solid var(--pf-line);padding:.75rem;overflow-x:auto}\n"
    "pre code{overflow-wrap:normal}\n"
    "article{border-top:1px solid var(--pf-line);padding-top:1rem;margin-top:1rem}\n"
    ".meta{display:flex;flex-wrap:wrap;gap:.4rem;list-style:none;margin:.5rem 0;padding:0;"
    "color:var(--pf-muted);font-size:.9rem}\n"
    ".meta li{border:1px solid var(--pf-line);border-radius:1rem;padding:.05rem .6rem}\n"
    ".note{color:var(--pf-muted);font-size:.95rem}\n"
)

#: The index page's description, in its ``<meta name="description">`` and its opening paragraph.
INDEX_DESCRIPTION = (
    "Skills, modules, and agents. Find, install, create, and publish. "
    "Listings are generated from the index. Nothing here is a live install button."
)

#: What a reader sees for each machine value (Story 130.2); the value itself stays in the item's ``data-*``
#: attribute and in ``listings.json``.
_KIND_WORDS = {"skill": "Skill", "module": "Module", "agent": "Agent", "bundle": "Bundle"}
_TRUST_WORDS = {
    "unverified": "Not yet reviewed",
    "community-reviewed": "Reviewed by the community",
    "bmad-certified": "Certified by BMAD",
}
_TIER_WORDS = {
    "community": "Community contribution",
    "estate-reviewed": "Estate contribution",
    "bmad-certified": "BMAD contribution",
}
_LANE_WORDS = {"instructions-only": "Instructions only", "code-backed": "Runs code"}


def _meta_item(key: str, value: str, words: str) -> str:
    """One labelled item of a listing's metadata: the words a reader follows, the machine value in ``data-<key>``."""
    return f'<li data-{key}="{html.escape(value)}">{html.escape(words)}</li>'


def _meta_list(items: list[str]) -> str:
    return '<ul class="meta">' + "".join(items) + "</ul>"


def _kind_item(row: dict[str, Any]) -> str:
    kind = str(row["kind"])
    return _meta_item("kind", kind, _KIND_WORDS.get(kind, kind))


def _trust_item(row: dict[str, Any]) -> str:
    trust = str(row["trust_tier"])
    return _meta_item("trust", trust, _TRUST_WORDS.get(trust, trust))


def _lane_item(lane: str) -> str:
    return _meta_item("lane", lane, _LANE_WORDS.get(lane, lane))


def _verified_item(row: dict[str, Any]) -> str:
    value = row.get("verified_at")
    return _meta_item("verified-at", value if isinstance(value, str) else "", _verified_text(row))


def _page(title: str, body: str, *, description: str) -> str:
    """One self-contained page. ``description`` is the page's ``<meta name="description">``: the listing's own
    summary on a card, the marketplace's on the index; whitespace is folded so it stays one line."""
    safe_title = html.escape(title)
    summary = html.escape(" ".join(description.split()) or title)
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{safe_title}</title>\n"
        f'<meta name="description" content="{summary}">\n'
        "<style>\n"
        f"{_theme_block()}{_RULES}"
        "</style>\n"
        "</head>\n"
        "<body>\n"
        "<main>\n"
        f"{body}\n"
        "</main>\n"
        "</body>\n"
        "</html>\n"
    )


def render_skill_card(row: dict[str, Any], *, steps_text: str | None = None) -> str:
    """One self-contained skill card.

    Order (the review of 2026-10-28, row 5; loop 2, row 26; loop 5, row 94;
    Story 109.8): the header meta lines carry the lane, the verified date and
    the jobs, then what it is, Install (with the versioned sources as one
    paragraph after the rolling pre-release), Unpublished packages, Steps
    (``steps.md`` rendered with :func:`render_markdown`), Related,
    Contribute. The paper prototype's sample commands are not rendered.
    """
    validate_listing(row)
    title = str(row.get("title") or row.get("display_name") or row["name"])
    tier = row.get("tier")
    href = _card_href(row)
    up = "../" * href.count("/")
    jobs = [str(job) for job in row.get("jobs") or []]
    lane = _listing_lane(row)
    version = row.get("version")
    # Each value prints as words an outside reader follows, the machine value in the item's data-* attribute (Story
    # 130.2); the lane is listing metadata, so it sits in the header beside the kind (Story 109.8, DW-steward-109-3-4)
    first = [
        _kind_item(row),
        _meta_item("name", str(row["name"]), str(row["name"])),
        _meta_item("version", str(version or ""), f"Version {version}" if version else "No version yet"),
    ]
    if lane:
        first.append(_lane_item(lane))
    second = []
    if tier:
        second.append(_meta_item("tier", str(tier), _TIER_WORDS.get(str(tier), str(tier))))
    second += [
        _trust_item(row),
        _meta_item("source", str(row["source"]), f"Source: {row['source']}"),
        _verified_item(row),
    ]
    if jobs:
        second.append(_meta_item("jobs", " ".join(jobs), "Use it to: " + ", ".join(jobs)))
    bits = [
        f'<p><a href="{up}index.html">Marketplace</a></p>',
        f"<h1>{html.escape(title)}</h1>",
        _meta_list(first),
        _meta_list(second),
    ]
    if tier == "community":
        bits.append(
            '<p class="note">No one has reviewed this listing yet. A community contribution stays '
            "&quot;Not yet reviewed&quot; until a repository code owner promotes it.</p>"
        )
    description = str(row.get("description") or row.get("summary") or "")
    if description:
        bits.append(f"<p>{html.escape(description)}</p>")
    owners = row.get("owners") or []
    if isinstance(owners, list) and owners:
        bits.append("<p>Owners: " + ", ".join(html.escape(str(owner)) for owner in owners) + "</p>")
    if row.get("kind") == "skill":
        targets = ", ".join(f"<code>{html.escape(target)}</code>" for target in _install_targets(row))
        plugin = html.escape(_plugin_name(row))
        bits.append("<h2>Install</h2>")
        bits.append(
            f"<p>Copy the folder <code>{html.escape(str(row['path']))}</code> into {targets}. "
            f"Claude Code's documented project skill path is <code>{_CLAUDE_TARGET}/</code>, and Round 0 "
            f"(Claude Code 2.1.311, 2026-10-29) found it does not read <code>{CANONICAL.as_posix()}/</code>. "
            f"Devin's is <code>{CANONICAL.as_posix()}/</code>; the "
            f'<a href="{REPOSITORY_BLOB_URL}/{TOOL_MATRIX_RELATIVE}">tool matrix</a> does not list '
            f"<code>{_CLAUDE_TARGET}/</code> for Devin. "
            "<code>bmp install</code> is not built; this page is not an install button.</p>"
        )
        bits.append(
            f"<p>The rolling <code>{html.escape(RELEASE_TAG)}</code> pre-release carries <code>{plugin}.zip</code> "
            f"with <code>{plugin}.zip.sha256</code> beside it while the marketplace flag is on for that deploy. "
            f"The zip holds the <code>{plugin}/</code> folder with "
            + ", ".join(f"<code>{name}</code>" for name in SKILL_FILES)
            + f" and <code>{REFERENCES_DIR}/</code> when the skill has one. Check and unpack it where both files "
            f"were downloaded: <code>sha256sum -c {plugin}.zip.sha256 &amp;&amp; unzip {plugin}.zip -d {_CLAUDE_TARGET}/</code>, "
            f"and the same with <code>-d {CANONICAL.as_posix()}/</code>.</p>"
        )
        bits.append(_sources_html(row))  # what the pre-release above is not (Story 109.8)
        # Round 0's Claude Code leg (2026-10-29) ran this plugin install on @warden/scan only; Codex's row has not
        # run (Story 109.6).
        bits.append(
            "<p>For Claude Code, a plugin install exposes the skill "
            f'(<a href="{REPOSITORY_BLOB_URL}/{MARKETPLACE_ROOT_RELATIVE}/MANUAL-CHECKLIST.md">Round 0</a>, '
            "2026-10-29, run on <code>@warden/scan</code> with the <code>claude plugin</code> CLI at local scope, "
            "not in an interactive session): "
            f"<code>/plugin marketplace add &lt;checkout&gt;/{MARKETPLACE_ROOT_RELATIVE}</code>, then "
            f"<code>/plugin install {plugin}@{MARKETPLACE_NAME}</code>, lists it as <code>{plugin}:{plugin}</code>. "
            "Use the plugin or the folder copy in one project, not both; with both, the skill is likely listed twice "
            "(not tested). For Codex, "
            "<code>.agents/plugins/marketplace.json</code> stays a discovery pointer until its Round 0 row runs, "
            "and the folder copy above is the install.</p>"
        )
    hint = row.get("install_hint")
    if hint:
        bits.append(f"<p>Install hint: {html.escape(str(hint))}</p>")
    notes = _requires_notes(row)
    if notes:
        items = "".join(f"<li>{html.escape(note)}</li>" for note in notes)
        bits.append(f"<h2>Unpublished packages</h2><ul>{items}</ul>")
    if steps_text:
        bits.append("<h2>Steps</h2>")
        # The runbook's own ``#`` (its title, the card's h1 already names the skill) is skipped and the rest demoted
        # one level, so its steps are ``<h3>`` under this one ``<h2>`` (loop 3, row 55); a relative link on a skill's
        # runbook points into the mounted folder beside this card (row 47); the mount ships no other kind's folder,
        # so a module's or agent's relative links stay literal (loop 4, row 58).
        base = f"{row['slug']}/" if row.get("kind") == "skill" else None
        bits.append(render_markdown(steps_text, heading_offset=1, link_base=base, skip_leading_h1=True))
    elif row.get("kind") == "skill":
        bits.append("<h2>Steps</h2><p>This card has no <code>steps.md</code> to render.</p>")
    related = row.get("related") or []
    if isinstance(related, list) and related:
        # a related skill is the sibling card at a known path (loop 4, row 76); anything else stays text
        rendered: list[str] = []
        for item in related:
            match = _RELATED_SKILL.fullmatch(str(item))
            if match:
                target = posixpath.relpath(
                    f"{KIND_DIRS['skill']}/{match.group(1)}/{match.group(2)}.html", posixpath.dirname(href)
                )
                rendered.append(f'<li><a href="{target}">{html.escape(str(item))}</a></li>')
            else:
                rendered.append(f"<li>{html.escape(str(item))}</li>")
        bits.append("<h2>Related</h2><ul>" + "".join(rendered) + "</ul>")
    if lane:
        # The lanes are defined once, in the marketplace README (loop 3, row 55); the header names this listing's and
        # this section links the definition (loop 4, row 76).
        bits.append(
            "<h2>Contribute</h2><p>A pull request is the publish path; the lanes are defined in the marketplace "
            f'<a href="{REPOSITORY_BLOB_URL}/{MARKETPLACE_ROOT_RELATIVE}/README.md">README</a>.</p>'
        )
    return _page(title, "\n".join(bits), description=description)


def _sources_html(row: dict[str, Any]) -> str:
    """The versioned sources, a GitHub release of the listing and Artifactory conda/pip, without inventing URLs: one
    paragraph under Install, after the rolling pre-release it is not (Story 109.7; Story 109.8,
    ``DW-steward-109-3-4``: a second list under its own heading read as another unpublished list). While the release is
    not published the paragraph says what the pre-release is, so the card gives one answer."""
    sources = row.get("sources")
    release = "a versioned GitHub release of this listing"
    published: list[str] = []
    unpublished: list[str] = []
    if isinstance(sources, dict):
        github = sources.get("github")
        if isinstance(github, dict):
            (published if github.get("published") is True else unpublished).append(release)
        artifactory = sources.get("artifactory")
        if isinstance(artifactory, dict):
            for channel in ("conda", "pip"):
                entry = artifactory.get(channel)
                if isinstance(entry, dict):
                    (published if entry.get("published") is True else unpublished).append(f"Artifactory {channel}")
    if not published and not unpublished:
        return f"<p>Versioned sources: {release} or Artifactory, once the listing is published.</p>"
    parts = []
    if published:
        parts.append("published: " + ", ".join(published))
    if unpublished:
        parts.append("not published: " + ", ".join(unpublished))
    text = f"<p>Versioned sources, {'; '.join(parts)}."
    if release in unpublished:
        text += (
            f" The rolling <code>{html.escape(RELEASE_TAG)}</code> pre-release above moves with every deploy and is "
            "not a versioned release of this listing."
        )
    return text + "</p>"


def render_index(rows: list[dict[str, Any]]) -> str:
    """The marketplace index page."""
    for row in rows:
        validate_listing(row)
    _check_rows(rows)
    parts = [
        "<h1>BMAD marketplace</h1>",
        f"<p>{html.escape(INDEX_DESCRIPTION)}</p>",
    ]
    if not rows:
        parts.append("<p>No listings yet.</p>")
    for row in rows:
        title = html.escape(str(row.get("title") or row["name"]))
        href = html.escape(_card_href(row))
        lane = _listing_lane(row)
        items = [_kind_item(row), _trust_item(row), *([_lane_item(lane)] if lane else []), _verified_item(row)]
        parts.append(
            "<article>"
            f'<h2><a href="{href}">{title}</a></h2>'
            f"{_meta_list(items)}"
            f"<p>{html.escape(str(row.get('description') or ''))}</p>"
            "</article>"
        )
    return _page("BMAD marketplace", "\n".join(parts), description=INDEX_DESCRIPTION)


def render_listings_json(rows: list[dict[str, Any]]) -> str:
    """Machine-readable copy of the same listings the pages show."""
    for row in rows:
        validate_listing(row)
    _check_rows(rows)
    payload = {"schema": SCHEMA_ID, "listings": rows}
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def _skill_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    skills = []
    for row in rows:
        validate_listing(row)
        if row.get("kind") == "skill" and row.get("scope") and row.get("slug"):
            skills.append(row)
    _check_rows(rows)
    return skills


def _marketplace_document(rows: list[dict[str, Any]], source_for: Any) -> str:
    """Claude ``marketplace.json``. ``name`` matches the ``extraKnownMarketplaces`` key."""
    plugins = []
    for row in _skill_rows(rows):
        plugins.append(
            {
                "name": _plugin_name(row),
                "description": str(row.get("description") or ""),
                "version": str(row.get("version") or ""),
                "source": source_for(row),
            }
        )
    document = {
        "name": MARKETPLACE_NAME,
        "owner": {"name": MARKETPLACE_OWNER},
        "metadata": {
            "description": ("BMAD skills, modules, and agents hosted in this monorepo at docs/foundry/marketplace/.")
        },
        "plugins": plugins,
    }
    return json.dumps(document, indent=2) + "\n"


def render_relative_marketplace(rows: list[dict[str, Any]]) -> str:
    """Marketplace file for a ``github`` or ``git`` marketplace source.

    Plugin entries are relative paths, which resolve from the marketplace
    root (the directory that contains ``.claude-plugin/``).
    """

    def source_for(row: dict[str, Any]) -> str:
        return f"./skills/{row['scope']}/{row['slug']}"

    return _marketplace_document(rows, source_for)


def render_url_marketplace(
    rows: list[dict[str, Any]],
    *,
    git_url: str = PUBLIC_MARKETPLACE_GIT_URL,
) -> str:
    """Marketplace file served over HTTP.

    A ``url`` marketplace source downloads only this file, so a relative
    plugin path cannot resolve. Each plugin uses ``git-subdir`` (a plugin
    source: ``url``, ``path``; ``ref`` omitted). ``git-subdir`` is not a
    marketplace source.
    """

    def source_for(row: dict[str, Any]) -> dict[str, str]:
        return {
            "source": "git-subdir",
            "url": git_url,
            "path": f"{MARKETPLACE_ROOT_RELATIVE}/skills/{row['scope']}/{row['slug']}",
        }

    return _marketplace_document(rows, source_for)


def render_codex_marketplace(rows: list[dict[str, Any]]) -> str:
    """Codex's ``.agents/plugins/marketplace.json`` for the marketplace directory (review loop 2, row 21).

    The shape ``CatalogEngine.manifests`` writes for the v1 catalog: ``name``, ``interface.displayName`` and one
    ``local`` plugin per skill, so ``codex plugin marketplace add <marketplace dir>`` reaches the three listings.
    """
    plugins = [
        {
            "name": _plugin_name(row),
            "source": {"source": "local", "path": f"./skills/{row['scope']}/{row['slug']}"},
            "policy": {"installation": "AVAILABLE"},
            "category": "skill",
        }
        for row in _skill_rows(rows)
    ]
    document = {"name": MARKETPLACE_NAME, "interface": {"displayName": "BMAD marketplace"}, "plugins": plugins}
    return json.dumps(document, indent=2) + "\n"


def _skill_folders(marketplace: Path) -> list[Path]:
    """Every ``skills/<scope>/<slug>/`` directory, sorted; a symlink at any of the three levels is refused before
    anything under it is read (loop 4, row 64: ``is_dir()`` follows links, so ``listing.yaml`` was parsed from
    outside the tree before the validator could refuse the folder).

    Between the folders every entry is somebody's (Story 109.8, ``DW-steward-109-3-2``): ``skills`` is a directory
    when it exists, a scope or slug directory's name matches ``SLUG`` whole (``Bad Scope`` and ``.git`` passed empty),
    and a scope directory holds at least one skill folder."""
    skills = marketplace / "skills"
    if skills.is_symlink():
        raise MarketplaceIndexError("skills is a symlink; a skill folder is never reached through a link")
    if not skills.exists():
        return []
    if not skills.is_dir():
        raise MarketplaceIndexError("skills is not a directory; skill folders sit under a skills/ directory")
    folders: list[Path] = []
    for scope in _entries(skills, "skills"):
        if scope.is_symlink():
            raise MarketplaceIndexError(
                f"skills/{scope.name} is a symlink; a skill folder is never reached through a link"
            )
        if not scope.is_dir():
            # loop 5, row 90: a stray between the folders was nobody's (the validator sees inside a folder, the
            # mount skips what is not a folder); only scope directories sit under skills/
            raise MarketplaceIndexError(f"skills/{scope.name} is not a directory; only skill folders sit under skills/")
        if not SLUG.fullmatch(scope.name):
            raise MarketplaceIndexError(f"skills/{scope.name} is not a scope name; it must match {SLUG.pattern}")
        slugs = _entries(scope, f"skills/{scope.name}")
        if not slugs:
            raise MarketplaceIndexError(f"skills/{scope.name} is an empty scope directory; it holds no skill folder")
        for slug in slugs:
            if slug.is_symlink():
                raise MarketplaceIndexError(
                    f"skills/{scope.name}/{slug.name} is a symlink; a skill folder is never reached through a link"
                )
            if not slug.is_dir():
                raise MarketplaceIndexError(
                    f"skills/{scope.name}/{slug.name} is not a directory; only skill folders sit under skills/{scope.name}/"
                )
            if not SLUG.fullmatch(slug.name):
                raise MarketplaceIndexError(
                    f"skills/{scope.name}/{slug.name} is not a slug name; it must match {SLUG.pattern}"
                )
            folders.append(slug)
    return folders


def _entries(directory: Path, relative: str) -> list[Path]:
    """``directory``'s entries, sorted; an unreadable directory is a listing error naming it, not a raw
    ``PermissionError`` (Story 109.8, review loop 1, row 8)."""
    try:
        return sorted(directory.iterdir())
    except OSError as exc:
        raise MarketplaceIndexError(f"{relative} cannot be read ({exc.strerror or exc})") from exc


def listings_from_skill_folders(marketplace: Path) -> list[dict[str, Any]]:
    """Read each ``skills/<scope>/<slug>/listing.yaml`` and validate it.

    ``index.yaml`` is the committed concatenation of these files until
    ``bmp index build`` exists. A skill folder with no ``listing.yaml`` is a
    listing error, not a silent omission (review 2026-10-28, row 3).
    """
    rows: list[dict[str, Any]] = []
    for folder in _skill_folders(marketplace):
        relative = folder.relative_to(marketplace).as_posix()
        path = folder / "listing.yaml"
        if not path.is_file():
            raise MarketplaceIndexError(f"{relative}: a skill folder with no listing.yaml")
        row = _load_yaml(path)
        if not isinstance(row, dict):
            raise MarketplaceIndexError(f"{path}: listing must be a mapping")
        validate_listing(row, root=marketplace)
        if row.get("path") != relative:
            raise MarketplaceIndexError(f"{path}: path {row.get('path')!r} is not this folder ({relative})")
        rows.append(row)
    _check_rows(rows)
    return sorted(rows, key=lambda row: str(row["id"]))


def _check_folders_declared(rows: list[dict[str, Any]], marketplace: Path) -> None:
    """Every ``skills/<scope>/<slug>/`` folder is a row of the index (the converse is ``validate_listing``'s)."""
    declared = {str(row.get("path")) for row in rows if row.get("kind") == "skill"}
    for folder in _skill_folders(marketplace):
        relative = folder.relative_to(marketplace).as_posix()
        if relative not in declared:
            raise MarketplaceIndexError(f"{relative}: a skill folder the index does not declare")


def render_site(
    rows: list[dict[str, Any]],
    *,
    steps_root: Path | None = None,
) -> dict[str, str]:
    """Every document of the site, ``{relative path: text}``, in write order; nothing is written.

    A listing error raises before any document is produced, so a refused
    render leaves no site directory behind.
    """
    for row in rows:
        validate_listing(row, root=steps_root)
    _check_rows(rows)
    documents: dict[str, str] = {
        "index.html": render_index(rows),
        "listings.json": render_listings_json(rows),
        "marketplace.json": render_url_marketplace(rows),
    }
    for row in rows:
        documents[_card_href(row)] = render_skill_card(row, steps_text=_steps_text(row, steps_root))
    return documents


def _generated_site_inventory(site_dir: Path) -> set[str] | None:
    """The files a tree this module wrote may hold, read from its ``listings.json`` (review loop 2, row 22; loop 3,
    row 45): the three documents plus one card per listing of that file. ``None`` when there is no such file, it is
    not JSON, or its schema is not this module's."""
    listings = site_dir / "listings.json"
    if listings.is_symlink() or not listings.is_file():
        return None
    try:
        payload = json.loads(listings.read_text(encoding="utf-8"))
    except OSError, ValueError:
        return None
    if (
        not isinstance(payload, dict)
        or payload.get("schema") != SCHEMA_ID
        or not isinstance(payload.get("listings"), list)
    ):
        return None
    inventory = {"index.html", "listings.json", "marketplace.json"}
    for row in payload["listings"]:
        if not isinstance(row, dict) or not isinstance(row.get("kind"), str) or row["kind"] not in KIND_DIRS:
            return None
        # the marker's rows are held to the slug grammar (loop 4, row 62): a crafted scope of "x/y" would otherwise
        # account for any card-shaped file under a kind directory
        leaf = row.get("slug") if row.get("slug") is not None else row.get("name")
        if not isinstance(leaf, str) or not SLUG.fullmatch(leaf):
            return None
        if row["kind"] == "skill" and (not isinstance(row.get("scope"), str) or not SLUG.fullmatch(row["scope"])):
            return None
        inventory.add(_card_href(row))
    return inventory


def _check_generated_site(site_dir: Path) -> None:
    """Refuse to replace ``site_dir`` unless every entry in it is one a render of its own ``listings.json`` produces:
    the marker alone is not ownership (loop 3, row 45: ``precious.txt`` beside a marker was deleted)."""
    inventory = _generated_site_inventory(site_dir)
    if inventory is None:
        raise MarketplaceIndexError(
            f"site directory {site_dir} is not a generated site (no listings.json with schema {SCHEMA_ID}); "
            "refusing to replace it"
        )
    # a directory is one of ours only when an inventory path sits under it (row 62: an empty stray directory was
    # removed silently)
    ancestors = {
        "/".join(posixpath.dirname(item).split("/")[: n + 1]) for item in inventory for n in range(item.count("/"))
    }
    foreign = sorted(
        path.relative_to(site_dir).as_posix() + ("/" if path.is_dir() and not path.is_symlink() else "")
        for path in site_dir.rglob("*")
        if path.is_symlink()
        or (path.is_dir() and path.relative_to(site_dir).as_posix() not in ancestors)
        or (not path.is_dir() and path.relative_to(site_dir).as_posix() not in inventory)
    )
    if foreign:
        raise MarketplaceIndexError(
            f"site directory {site_dir} holds files no render of its listings.json produces "
            f"({', '.join(foreign)}); refusing to replace it"
        )


def write_site(
    rows: list[dict[str, Any]],
    site_dir: Path,
    *,
    flags_path: Path | str | None = None,
    steps_root: Path | None = None,
) -> list[Path]:
    """Write ``index.html``, ``listings.json``, ``marketplace.json`` and one card per listing.

    Refuses, and writes nothing, while ``pyforge.steward.marketplace_pages``
    is off or no flag tree is found. ``flags_path`` is for tests; production
    reads the estate tree. Every document is rendered first; then
    ``site_dir`` is replaced by a fresh tree, so a card whose listing was
    dropped or renamed does not survive (review 2026-10-28, row 4). A
    non-empty ``site_dir`` is replaced only when every file in it is one its
    own ``listings.json`` accounts for (loop 2, row 22; loop 3, row 45).
    """
    _require_enabled(flags_path, "pages")
    documents = render_site(rows, steps_root=steps_root)
    if steps_root is not None and steps_root.resolve().is_relative_to(site_dir.resolve()):
        raise MarketplaceIndexError(f"site directory {site_dir} would replace the listings under {steps_root}")
    if site_dir.is_symlink():
        raise MarketplaceIndexError(f"site directory {site_dir} is a symlink; refusing to replace it")
    if site_dir.exists():
        if not site_dir.is_dir():
            raise MarketplaceIndexError(f"site directory {site_dir} is not a directory")
        if any(site_dir.iterdir()):
            _check_generated_site(site_dir)
        shutil.rmtree(site_dir)
    site_dir.mkdir(parents=True)
    written: list[Path] = []
    for relative, text in documents.items():
        target = site_dir / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        written.append(target)
    return written


def write_site_from_index(
    index_path: Path,
    site_dir: Path,
    *,
    flags_path: Path | str | None = None,
) -> list[Path]:
    """Load ``index_path`` and write the site next to it.

    The index's directory is the marketplace root: each skill row's folder
    and ``SKILL.md`` must exist there, and every ``skills/<scope>/<slug>/``
    folder there must be a row. ``site/marketplace.json`` is the Pages URL
    form. The git marketplace file (``.claude-plugin/marketplace.json``) is
    written by ``write_plugin_manifest`` so a render into a temporary site
    does not touch the index's directory.
    """
    root = index_path.parent
    rows = load_listings(index_path, root=root)
    _check_folders_declared(rows, root)
    return write_site(rows, site_dir, flags_path=flags_path, steps_root=root)


def _contained_dest(root: Path, dest: Path, what: str) -> None:
    """A manifest is written only where no symlink inside the marketplace stands on its way and every directory on
    its way is a directory (loop 4, row 65: ``root/.agents -> /elsewhere`` took the Codex manifest outside the tree
    while the returned path was the in-tree one; loop 6, row 97: a file on the way raised a raw ``FileExistsError``).

    The destination is walked as spelled, made absolute but not normalised (loop 7, row 114): the walk is inside the
    tree from the first prefix that resolves inside the resolved root, whatever spelling reaches it (an alias of the
    root or of a directory in it), and a ``..`` is followed as the OS follows it. So ``root/linkdir/../x`` is refused
    at ``linkdir`` when that is a symlink, an index spelled ``a/link/../index.yaml`` writes beside the index it read,
    and a destination that never enters the tree, or leaves it by ``..``, is the caller's."""
    root_real = Path(root).resolve()
    parts = Path(dest).absolute().parts
    current = Path(parts[0])
    inside = current.resolve().is_relative_to(root_real)
    last = len(parts) - 1
    for index, part in enumerate(parts[1:], start=1):
        candidate = current / part
        if inside and part != "..":
            where = (current.resolve() / part).relative_to(root_real).as_posix()
            if candidate.is_symlink():
                raise MarketplaceIndexError(f"{what}: {where} is a symlink; refusing to write through it")
            if index < last and candidate.exists() and not candidate.is_dir():
                raise MarketplaceIndexError(f"{what}: {where} is not a directory; refusing to write under it")
        current = candidate
        inside = current.resolve().is_relative_to(root_real)


def _write_manifest(root: Path, dest: Path, text: str, what: str) -> Path:
    """Write ``text`` to ``dest`` inside the marketplace ``root`` (Story 109.8, ``DW-steward-109-3-5`` and ``-10``).

    The way is ``_contained_dest``'s. An existing destination that is not a regular file (a FIFO, whose open blocked
    forever; a directory; the root itself; a device such as ``/dev/null``) is refused by name before anything is
    opened. The write is ``pyforge.core.atomic_write.atomic_write_text``, the one atomic-write primitive
    (CORE-CAP-2): a fresh ``mkstemp`` file beside the destination, moved over it with ``os.replace`` and removed if
    anything fails, so a hard link's other name keeps its bytes and a reader never sees half a manifest. The
    directory is handed to it resolved, because ``mkstemp`` reads ``..`` lexically and an index read through
    ``link/..`` writes beside the index it read (loop 7, row 114). The file keeps an existing destination's mode bits,
    else ``0o644``. An ``OSError`` on the way (an unwritable directory, a file where a directory is spelled) is a
    listing error naming the destination. The temporary name adds 14 bytes to the destination's, so a destination
    name within 14 bytes of the filesystem's limit is refused that way too.

    A destination that never enters the tree, including an outside alias of an in-tree symlink, is the caller's, as
    ``_contained_dest`` says; because the name is replaced, a symlink there as the last component is replaced by the
    new file rather than written through (review loop 1, row 6)."""
    _contained_dest(root, dest, what)
    if dest.exists() and not dest.is_file():
        raise MarketplaceIndexError(f"{what}: {dest} exists and is not a regular file; refusing to write over it")
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        mode = stat.S_IMODE(dest.stat().st_mode) if dest.is_file() else 0o644
        atomic_write_text(dest.parent.resolve() / dest.name, text, mode=mode)
    except OSError as exc:
        raise MarketplaceIndexError(f"{what}: cannot write {dest} ({exc})") from exc
    return dest


def write_plugin_manifest(
    index_path: Path,
    dest: Path,
    *,
    flags_path: Path | str | None = None,
) -> Path:
    """Write the relative-path ``marketplace.json`` a ``github`` or ``git`` source reads."""
    _require_enabled(flags_path, "manifest")
    rows = load_listings(index_path, root=index_path.parent)
    _check_folders_declared(rows, index_path.parent)
    text = render_relative_marketplace(rows)
    return _write_manifest(index_path.parent, dest, text, "manifest")


def write_codex_manifest(
    index_path: Path,
    dest: Path,
    *,
    flags_path: Path | str | None = None,
) -> Path:
    """Write Codex's ``.agents/plugins/marketplace.json`` (``CODEX_MANIFEST_RELATIVE``) for the marketplace directory."""
    _require_enabled(flags_path, "Codex manifest")
    rows = load_listings(index_path, root=index_path.parent)
    _check_folders_declared(rows, index_path.parent)
    text = render_codex_marketplace(rows)
    return _write_manifest(index_path.parent, dest, text, "Codex manifest")


def write_plugin_manifests(index_path: Path, *, flags_path: Path | str | None = None) -> list[Path]:
    """Both manifests beside the index: ``.claude-plugin/marketplace.json`` and ``.agents/plugins/marketplace.json``."""
    root = index_path.parent
    return [
        write_plugin_manifest(index_path, root / ".claude-plugin" / "marketplace.json", flags_path=flags_path),
        write_codex_manifest(index_path, root / CODEX_MANIFEST_RELATIVE, flags_path=flags_path),
    ]


def main(argv: list[str] | None = None) -> int:
    """``python -m pyforge.steward.marketplace_pages --flag-env`` prints ``PYFORGE_MARKETPLACE_PAGES=1|0``.

    The Pages workflow appends the line to ``$GITHUB_ENV`` beside herald's ``pages_env`` lines, in the Guild env
    at the repository root, so the flag is read from the estate tree for the environment the deploy resolves
    (``dev``: ``pages.yml`` sets no ``PYFORGE_ENVIRONMENT``). The one verb; nothing else is a duty.
    """
    parser = argparse.ArgumentParser(
        prog="python -m pyforge.steward.marketplace_pages",
        description=f"print {FLAG_ENV}=1|0 for the Pages build environment",
    )
    parser.add_argument("--flag-env", action="store_true", help=f"print {FLAG_ENV}=1|0 and exit")
    args = parser.parse_args(argv)
    if not args.flag_env:
        parser.error("--flag-env is the one verb")
    tree = cutover_root.resolve_flags_path(None)
    if tree is None:
        # Off plus no mount is a valid pages-check state, so a silent 0 would drop /marketplace/ from a deploy
        # with a green workflow (review loop 2, row 37).
        sys.stderr.write(
            f"{FLAG_KEY}: no flag tree found (set PYFORGE_FLAGS_PATH or run from the repository root, whose "
            "src/platform/config/flags.json is the tree); refusing to print a build line\n"
        )
        return 2
    # The same silent 0 through read_boolean's WARN-and-default on a tree that resolves but is unreadable, not
    # JSON or missing the key (loop 3, row 53): the key must be declared before a line is printed.
    try:
        document = json.loads(Path(tree).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        sys.stderr.write(
            f"{FLAG_KEY}: {tree} is not a readable JSON flag tree ({exc}); refusing to print a build line\n"
        )
        return 2
    flags = document.get("flags") if isinstance(document, dict) else None
    if not isinstance(flags, dict) or FLAG_KEY not in flags:
        sys.stderr.write(f"{FLAG_KEY}: {tree} declares no such flag; refusing to print a build line\n")
        return 2
    # A declared entry read_boolean would still default on (loop 4, row 63): not a mapping, no variants mapping,
    # a defaultVariant naming no bool, no metadata object (check_metadata raises on that one). Every variant must
    # be a bool, not only the default one (loop 5, row 87: the overlay selects the variant the build reads).
    entry = flags[FLAG_KEY]
    variants = entry.get("variants") if isinstance(entry, dict) else None
    chosen = entry.get("defaultVariant") if isinstance(entry, dict) else None
    if (
        not isinstance(entry, dict)
        or not isinstance(variants, dict)
        or not variants
        or not all(isinstance(value, bool) for value in variants.values())
        or not isinstance(chosen, str)
        or chosen not in variants
        or not isinstance(entry.get("metadata"), dict)
    ):
        sys.stderr.write(
            f"{FLAG_KEY}: {tree} declares the flag with a shape the reader would default on (it needs a variants "
            "mapping of bools, a defaultVariant naming one of them and a metadata object); refusing to print a "
            "build line\n"
        )
        return 2
    overlays_path = overlays_path_for(tree)
    if overlays_path is None:
        # The environment's value lives in the overlay (dev is on there and nowhere else); a tree with no overlay
        # file beside it reads the base default and prints 0 with exit 0 (row 87).
        sys.stderr.write(
            f"{FLAG_KEY}: no flag-overlays.json beside {tree} (the build line's value is the overlay's); refusing "
            "to print a build line\n"
        )
        return 2
    state = entry.get("state")
    if state not in ("ENABLED", "DISABLED"):
        # loop 7, row 113: the flag reader's OpenFeature file provider refuses any other state (or none), then reads
        # its default, off
        sys.stderr.write(
            f"{FLAG_KEY}: {tree} gives the flag state {state!r}; the flag reader accepts ENABLED or DISABLED only; "
            "refusing to print a build line\n"
        )
        return 2
    named_variant: object = None  # a killed flag reads off whatever its overlay names
    if state == "ENABLED":
        # loop 6, row 101: an overlay file with no value for the flag under this environment ({} or {"dev": {}})
        # read the base default and printed 0 with exit 0; a killed flag keeps its tree default, so it needs none
        try:
            environment = current_environment()
            named = load_overlays(overlays_path).get(environment)
        except FlagConfigError as exc:
            sys.stderr.write(f"{FLAG_KEY}: {exc}; refusing to print a build line\n")
            return 2
        if not isinstance(named, dict) or FLAG_KEY not in named:
            sys.stderr.write(
                f"{FLAG_KEY}: {overlays_path} names no value for the flag under {environment} (the build line's "
                "value is the overlay's); refusing to print a build line\n"
            )
            return 2
        named_variant = named[FLAG_KEY]
    try:
        enabled = pages_enabled()
    except FlagConfigError as exc:  # an overlay or metadata the reader refuses: never a defaulted line
        sys.stderr.write(f"{FLAG_KEY}: {exc}; refusing to print a build line\n")
        return 2
    # the overlay value is read only after the reader has validated it (loop 8, row 123: a list or object value
    # raised a raw TypeError here before the reader could refuse it by name)
    expected = False if state == "DISABLED" else variants.get(named_variant) if isinstance(named_variant, str) else None
    if enabled is not expected and "targeting" in entry:
        # a targeting rule picks the variant the reader returns, and the compose above does not evaluate it; the
        # reader may also have fallen back to its default when its provider refused the tree, so the refusal names
        # both causes rather than one that may not have happened (Story 109.8, DW-steward-109-3-10; review loop 1)
        sys.stderr.write(
            f"{FLAG_KEY}: {tree} gives the flag a targeting rule; the flag reader read {enabled} where the tree and "
            f"its overlay compose {expected}, either because the rule selected that variant or because the reader "
            "fell back to its default when its provider refused the tree; the build line does not evaluate "
            "targeting; refusing to print a build line\n"
        )
        return 2
    if enabled is not expected:
        # loop 7, row 113: the reader falls back to its default when its file provider refuses the tree (any flag's
        # unknown key or state), so a value that differs from what the tree and the overlay compose is never printed
        sys.stderr.write(
            f"{FLAG_KEY}: the flag reader read {enabled} where {tree} and its overlay compose {expected}; the reader "
            "fell back to its default; refusing to print a build line\n"
        )
        return 2
    sys.stdout.write(f"{FLAG_ENV}={'1' if enabled else '0'}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
