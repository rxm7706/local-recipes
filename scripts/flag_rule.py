"""The flag rule's machine form (doctor Story 34.1, FTFLAG-CAP-1).

Every story of `type: feature` minted on or after the rule date (2026-09-28), and every
Story of `type: story` minted under BMAD v7 from 2026-12-24 (doctor Story 89.2), carries
either a `flag:` block (six fields: key, provider, default, scope, fallback, cleanup; the key
is `pyforge.<station>.<capability>`, doctor Story 34.7) or a `flag-exempt:` value from the
closed list in docs/governance/guild-roster.json. This module
is the pure reader of that rule. It judges nothing: no finding, no exit code, no `sys.exit`.
Story 34.2's gate turns a verdict into a finding, and the two named errors below into exit 2.

    classify(path)        -> Classification("flag" | "exempt" | "neither", reasons)
    is_post_rule(path)    -> True when the story is absent from the rule-date baseline
    in_scope(spec)        -> True when the story's build type is `feature` (Q1)
    in_v7_scope(kind, ..) -> True for a Story minted under BMAD v7 that the baseline's v7 list does not hold
    read_frontmatter(path) -> (mapping, "") or (None, why), for a caller that reads a story once

Since the move to BMAD v7 (doctor Story 83.6) a story is read from its build plan, or from its story file while it
has no plan; the gate lists both through Doctor's store adapter. A plan's `type` is its build type; a story file's
`type` names the ticket's kind (`story`), so the build type its v6 story spec declared is read from `v6_type`.

BMAD v7 writes no build type: a Story file says `story`, `spike` or `bug`, and a result file has no type (doctor
Story 89.2). So a Story of v7 is judged by its kind and by when it was minted, which is read from the baseline too:
`v7_stories` lists, as `<initiative>:<epic id>.<entry id>`, the v7 Stories in the tree of the commit `v7_sha`.

The exemption list is read from the roster at call time; this file holds no copy of it, and
a unit test fails one. The baseline (docs/governance/flag-rule-baseline.json) is stamped by
scripts/flag_rule_baseline.py, never by hand. The shape of a block is written once, in
docs/reference/story-spec-flag-block.md.

Lives outside every `pyforge.<station>` package (Charter section 6): stdlib and PyYAML only,
and no station import.
"""

from __future__ import annotations

import copy
import functools
import json
import os
import re
from collections.abc import Collection, Mapping, Sequence
from datetime import date
from pathlib import Path
from typing import Any, NamedTuple

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
ROSTER_REL = Path("docs/governance/guild-roster.json")
BASELINE_REL = Path("docs/governance/flag-rule-baseline.json")
TREE_REL = Path("src/platform/config/flags.json")
OVERLAYS_REL = Path("src/platform/config/flag-overlays.json")

ENVIRONMENTS = ("dev", "staging", "production")
METADATA_FIELDS = ("owner", "story", "created", "on_everywhere", "cleanup_by")
CLEANUP_DAYS = 90  # spec-feature-flag-governance Q4; steward Story 76.2
_DISABLED_STATE = "DISABLED"
_DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

FLAG = "flag"
EXEMPT = "exempt"
NEITHER = "neither"

# The six fields of a `flag:` block, in the order the reference page lists them.
FLAG_FIELDS = ("key", "provider", "default", "scope", "fallback", "cleanup")

# Doctor Story 83.6: a story file's `type` is its ticket's kind; the build type its v6 story spec declared is kept here.
V6_TYPE_FIELD = "v6_type"

# Doctor Story 89.2: the ticket kinds BMAD v7 writes (`tickets.py`'s `LEAF_TYPES`), the two that need no key
# (FTFLAG-CAP-1), and the baseline's list of the v7 Stories minted before the rule reached v7.
V7_KINDS = ("story", "spike", "bug")
V7_KINDS_OUT_OF_SCOPE = frozenset({"spike", "bug"})
V7_STORIES_FIELD = "v7_stories"


class FlagRuleError(Exception):
    """Base of the two named errors Story 34.2 turns into exit 2."""


class RosterUnreadable(FlagRuleError):
    """docs/governance/guild-roster.json is missing, not JSON, or has no `flag_exemptions` list."""


class BaselineUnreadable(FlagRuleError):
    """docs/governance/flag-rule-baseline.json is missing, not JSON, or has no `specs` list, or its `v7_stories` is
    no list of strings."""


class TreeUnreadable(FlagRuleError):
    """``src/platform/config/flags.json`` is missing, not JSON, or has no ``flags`` mapping."""


class OverlaysUnreadable(FlagRuleError):
    """``src/platform/config/flag-overlays.json`` is present but not JSON or not shaped by environment."""


class Classification(NamedTuple):
    verdict: str  # FLAG | EXEMPT | NEITHER
    reasons: tuple[
        str, ...
    ]  # empty unless the verdict is NEITHER; one entry per defect


def lexical_tail(path: Path, base: Path) -> tuple[str, ...] | None:
    """The parts of ``path`` below ``base`` (``()`` when they are equal), or None when ``base`` is neither ``path`` nor
    one of its parents: ``path.relative_to(base).parts``, decided lexically as ``PurePath.relative_to`` decides it.

    ``relative_to`` tests ``base`` against each of ``path``'s parents in turn, building every one of them; this
    compares ``base`` once with the path made of ``path``'s first ``len(base.parts)`` parts, under the same path
    equality (doctor Story 70.1: the flag inventory asks it of every path a story's ``Surface:`` names).
    """
    if path.is_absolute() != base.is_absolute():
        return None  # as relative_to: an absolute path is never below a relative base, nor the reverse
    parts, n = path.parts, len(base.parts)
    if len(parts) < n or path.with_segments(*parts[:n]) != base:
        return None
    return parts[n:]


def repo_relative(path: str | os.PathLike[str], repo_root: Path | None = None) -> str:
    """The repo-relative posix form of `path` (the form git and the baseline use).

    A relative path is taken as already repo-relative. An absolute one under the repo root is
    relativised; anything else is returned as given, which the baseline will not contain.
    """
    root = Path(repo_root) if repo_root is not None else REPO_ROOT
    p = Path(path)
    if not p.is_absolute():
        return Path(os.path.normpath(p)).as_posix()
    tail = lexical_tail(Path(os.path.normpath(p)), root)
    if tail is not None:
        return "/".join(tail) or "."
    # Resolved only when the lexical form is not under the root: two `resolve()` calls per path were most of the
    # flag inventory's run, which asks this of every path a Surface names (doctor Story 70.1).
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return p.as_posix()


def _read_json(rel: Path, repo_root: Path | None, error: type[FlagRuleError]) -> Any:
    path = (Path(repo_root) if repo_root is not None else REPO_ROOT) / rel
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (
        OSError,
        ValueError,
    ) as exc:  # ValueError covers JSON and UTF-8 decode errors
        raise error(f"cannot read {rel.as_posix()}: {exc}") from exc


def load_exemptions(repo_root: Path | None = None) -> tuple[str, ...]:
    """The closed exemption list, read from the roster now (never cached, never copied)."""
    data = _read_json(ROSTER_REL, repo_root, RosterUnreadable)
    values = data.get("flag_exemptions") if isinstance(data, dict) else None
    if (
        not isinstance(values, list)
        or not values
        or not all(isinstance(v, str) for v in values)
    ):
        raise RosterUnreadable(
            f"{ROSTER_REL.as_posix()} carries no `flag_exemptions` list of strings"
        )
    return tuple(values)


RETIRED_EXEMPTIONS_FIELD = "flag_exemptions_retired"
RETIRED_EXEMPTION_STORIES_FIELD = "retired_exemption_stories"
MULTI_KEY_FLAGS_FLAG = "pyforge.doctor.multi_key_flags"


def load_retired_exemptions(repo_root: Path | None = None) -> tuple[str, ...]:
    """The exemption values a new Story may no longer take (Story 96.2).

    Read from the flag-rule baseline: the roster file is operator-owned, and a Story that already
    carried one of these values stays on the closed list. A baseline with no list retires none.
    """
    values = read_baseline(repo_root).get(RETIRED_EXEMPTIONS_FIELD, [])
    if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
        raise BaselineUnreadable(
            f"{BASELINE_REL.as_posix()} `{RETIRED_EXEMPTIONS_FIELD}` is not a list of strings"
        )
    return tuple(values)


def load_retired_exemption_stories(repo_root: Path | None = None) -> frozenset[str]:
    """Story paths that already carried a retired exemption when Story 96.2 stamped the list."""
    listed = read_baseline(repo_root).get(RETIRED_EXEMPTION_STORIES_FIELD, [])
    if not isinstance(listed, list) or not all(isinstance(rel, str) for rel in listed):
        raise BaselineUnreadable(
            f"{BASELINE_REL.as_posix()} `{RETIRED_EXEMPTION_STORIES_FIELD}` is not a list of strings"
        )
    return frozenset(listed)


def multi_key_flags_enabled(
    flags: Mapping[str, Any], overlays: Mapping[str, Any]
) -> bool:
    """True when :data:`MULTI_KEY_FLAGS_FLAG` renders ON in every environment (Story 96.2).

    When the switch is OFF or absent from the tree, a Story declares one flag key.
    """
    entry = flags.get(MULTI_KEY_FLAGS_FLAG)
    if not isinstance(entry, dict):
        return False
    return all(renders_on(MULTI_KEY_FLAGS_FLAG, entry, overlays, env) for env in ENVIRONMENTS)


def read_baseline(repo_root: Path | None = None) -> dict[str, Any]:
    """The whole baseline document (`ruling_sha`, `rule_date`, `specs`, ...)."""
    data = _read_json(BASELINE_REL, repo_root, BaselineUnreadable)
    specs = data.get("specs") if isinstance(data, dict) else None
    if not isinstance(specs, list) or not all(isinstance(s, str) for s in specs):
        raise BaselineUnreadable(
            f"{BASELINE_REL.as_posix()} carries no `specs` list of strings"
        )
    return data


def load_baseline(repo_root: Path | None = None) -> frozenset[str]:
    """The pre-rule population: the plan or story file of every story whose v6 story spec existed at the ruling SHA."""
    return frozenset(read_baseline(repo_root)["specs"])


def load_v7_baseline(repo_root: Path | None = None) -> frozenset[str]:
    """The v7 Stories minted before the rule reached BMAD v7, each as `<initiative>:<epic id>.<entry id>` (doctor
    Story 89.2). A baseline without the list holds none, so every v7 Story is in scope."""
    listed = read_baseline(repo_root).get(V7_STORIES_FIELD, [])
    if not isinstance(listed, list) or not all(isinstance(ref, str) for ref in listed):
        raise BaselineUnreadable(f"{BASELINE_REL.as_posix()} `{V7_STORIES_FIELD}` is not a list of strings")
    return frozenset(listed)


def is_post_rule(
    path: str | os.PathLike[str],
    *,
    baseline: Collection[str] | None = None,
    repo_root: Path | None = None,
) -> bool:
    """A story is post-rule exactly when its plan or story file is absent from the baseline.

    The story's own `created:` string is never read: it is a date the story declares about
    itself, and stories minted before the Spec reached `ready` carry the rule date too.

    The baseline holds plans and story files only (stamped once from the v6 baseline, doctor
    Story 83.6), so any other path is reported post-rule; callers ask it of the gate's subjects.
    """
    known = baseline if baseline is not None else load_baseline(repo_root)
    return repo_relative(path, repo_root) not in known


def _frontmatter(path: Path) -> tuple[dict[str, Any] | None, str]:
    """(mapping, "") for a readable frontmatter, else (None, why). Never raises."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return None, f"cannot read the spec: {exc}"
    lines = text.removeprefix("\ufeff").splitlines()
    if not lines or lines[0].rstrip() != "---":
        return None, "no frontmatter"
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip() == "---"), None)
    if end is None:
        return None, "no frontmatter (the opening `---` fence is never closed)"
    data, why = _parse_frontmatter_block("\n".join(lines[1:end]))
    # Each caller gets its own copy, so one that changes its mapping cannot change another's.
    return (copy.deepcopy(data), "") if data is not None else (None, why)


@functools.lru_cache(maxsize=8192)
def _parse_frontmatter_block(block: str) -> tuple[dict[str, Any] | None, str]:
    """The frontmatter block's mapping, or (None, why), parsed once per distinct text (doctor Story 70.1).

    The flag gate's three readers and the inventory each read every story spec's frontmatter, so one run parsed
    each block four times; the result is a function of the text alone, so it is kept by the text.
    """
    try:
        data = yaml.safe_load(block)
    except (yaml.YAMLError, ValueError, OverflowError) as exc:
        # ValueError/OverflowError: safe_load builds dates eagerly, so `created: 2026-02-30` raises.
        return (
            None,
            f"frontmatter is not valid YAML: {next(iter(str(exc).splitlines()), type(exc).__name__)}",
        )
    if data is None:
        return None, "frontmatter is empty"
    if not isinstance(data, dict):
        return None, "frontmatter is not a mapping"
    return data, ""


def read_frontmatter(
    path: str | os.PathLike[str], *, repo_root: Path | None = None
) -> tuple[dict[str, Any] | None, str]:
    """(mapping, "") for a readable story-spec frontmatter, else (None, why). Never raises.

    The public reader Story 34.2's gate uses, so it reads each spec once and hands the mapping to
    `classify_frontmatter` and `in_scope`. A relative `path` is taken as repo-relative, as in `classify`.
    """
    return _frontmatter(_absolute(path, repo_root))


def _blank(value: Any) -> bool:
    # Not `not value`: YAML reads an unquoted `off` as False, and `default: off` is a value.
    if isinstance(value, str):
        return not value.strip()
    return value is None or (isinstance(value, (dict, list)) and not value)


def _classify_block(block: Any) -> Classification:
    if not isinstance(block, Mapping):
        return Classification(
            NEITHER,
            (f"`flag:` is not a mapping of its six fields ({', '.join(FLAG_FIELDS)})",),
        )
    reasons = []
    for field in FLAG_FIELDS:
        if field not in block:
            reasons.append(f"`flag:` block is missing `{field}`")
        elif _blank(block[field]):
            reasons.append(f"`flag:` block field `{field}` is empty")
    keys = flag_keys(block)
    raw_key = block.get("key")
    if isinstance(raw_key, list) and any(not isinstance(item, str) or not item.strip() for item in raw_key):
        reasons.append("`flag:` block field `key` holds a value that is not a flag key")
    for key in keys:
        if not _has_station_prefix(key):
            # doctor Story 34.7: the block's key is `pyforge.<station>.<capability>` (the block page's shape). A key
            # with no station segment has no owner once it leaves the tree, so its `done` spec could never be retired.
            reasons.append(
                f"`flag:` block key `{key}` has no `pyforge.<station>.` prefix"
            )
    if isinstance(raw_key, str) and raw_key.strip() and not keys:
        reasons.append("`flag:` block field `key` is empty")
    return Classification(NEITHER if reasons else FLAG, tuple(reasons))


def flag_keys(block: Mapping[str, Any] | Any) -> tuple[str, ...]:
    """Every flag key a ``flag:`` block declares: one string, or a list of strings (Story 96.2)."""
    if not isinstance(block, Mapping):
        return ()
    raw = block.get("key")
    if isinstance(raw, str) and raw.strip():
        return (raw.strip(),)
    if isinstance(raw, list):
        return tuple(item.strip() for item in raw if isinstance(item, str) and item.strip())
    return ()


def _has_station_prefix(key: str) -> bool:
    parts = key.split(".")
    return (
        len(parts) >= 3 and parts[0] == "pyforge" and bool(parts[1]) and all(parts[2:])
    )


def _classify_exempt(value: Any, exemptions: Sequence[str]) -> Classification:
    if _blank(value):
        return Classification(
            NEITHER,
            (
                "`flag-exempt:` is empty; it takes one value from the roster's closed list",
            ),
        )
    if value not in exemptions:
        return Classification(
            NEITHER,
            (
                f"`flag-exempt: {value}` is not on the roster's closed list ({', '.join(exemptions)})",
            ),
        )
    return Classification(EXEMPT, ())


def classify_frontmatter(
    frontmatter: Mapping[str, Any], exemptions: Sequence[str]
) -> Classification:
    """The verdict for an already-parsed frontmatter mapping and a given exemption list."""
    has_flag = "flag" in frontmatter
    has_exempt = "flag-exempt" in frontmatter
    if has_flag and has_exempt:
        return Classification(
            NEITHER,
            (
                "carries both a `flag:` block and a `flag-exempt:` value; a spec declares exactly one",
            ),
        )
    if has_flag:
        return _classify_block(frontmatter["flag"])
    if has_exempt:
        return _classify_exempt(frontmatter["flag-exempt"], exemptions)
    return Classification(
        NEITHER, ("carries neither a `flag:` block nor a `flag-exempt:` value",)
    )


def _absolute(path: str | os.PathLike[str], repo_root: Path | None) -> Path:
    p = Path(path)
    return (
        p
        if p.is_absolute()
        else (Path(repo_root) if repo_root is not None else REPO_ROOT) / p
    )


def classify(
    path: str | os.PathLike[str],
    *,
    exemptions: Sequence[str] | None = None,
    repo_root: Path | None = None,
) -> Classification:
    """Read one story spec's frontmatter and return `flag`, `exempt` or `neither` with reasons.

    A spec with no, unclosed, empty or malformed frontmatter is `neither` (never a raise).
    Raises RosterUnreadable when the exemption list cannot be read. Pass `exemptions` to
    classify many specs against one read of the roster.
    """
    allowed = (
        tuple(exemptions) if exemptions is not None else load_exemptions(repo_root)
    )
    frontmatter, why = _frontmatter(_absolute(path, repo_root))
    if frontmatter is None:
        return Classification(NEITHER, (why,))
    return classify_frontmatter(frontmatter, allowed)


def in_scope(
    spec: Mapping[str, Any] | str | os.PathLike[str], *, repo_root: Path | None = None
) -> bool:
    """True when the story's build type is `feature` (Q1: `fix`, `chore` and `docs` need no flag).

    `spec` is a plan's or story file's path, or its already-parsed frontmatter mapping. The build
    type is `v6_type` when the file carries one (a converted story file, doctor Story 83.6), else
    `type`.
    """
    if isinstance(spec, Mapping):
        frontmatter: Mapping[str, Any] | None = spec
    else:
        frontmatter, _ = _frontmatter(_absolute(spec, repo_root))
    if frontmatter is None:
        return False
    build_type = frontmatter.get(V6_TYPE_FIELD) or frontmatter.get("type", "")
    return str(build_type).strip() == "feature"


def in_v7_scope(kind: str, *, ref: str, from_v6: bool, listed: Collection[str]) -> bool:
    """True for a Story minted under BMAD v7 from 2026-12-24 (FTFLAG-CAP-1; doctor Story 89.2).

    ``kind`` is the ticket's `type`, ``ref`` its `<initiative>:<epic id>.<entry id>`, ``from_v6`` whether the ticket
    came from a v6 story spec, and ``listed`` the baseline's v7 list (``load_v7_baseline``). A kind other than `spike`
    and `bug` is read as a Story, so a ticket whose kind is missing or misspelt is judged and not passed over.
    ``from_v6`` is the entry's `v6_key`: `tickets.py` never writes the field, and the gate trusts it.
    """
    return not from_v6 and kind not in V7_KINDS_OUT_OF_SCOPE and ref not in listed


# --- the one tree (Stories 76.1 / 76.2; Story 34.3 reads through here, never a second reader) ---


def load_flags(repo_root: Path | None = None) -> dict[str, Any]:
    """The ``flags`` mapping of the one tree. Raises :class:`TreeUnreadable`."""
    root = Path(repo_root) if repo_root is not None else REPO_ROOT
    path = root / TREE_REL
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise TreeUnreadable(f"cannot read {TREE_REL.as_posix()}: {exc}") from exc
    flags = data.get("flags") if isinstance(data, dict) else None
    if not isinstance(flags, dict):
        raise TreeUnreadable(f"{TREE_REL.as_posix()} carries no `flags` mapping")
    return flags


def load_overlays(repo_root: Path | None = None) -> dict[str, Any]:
    """The overlay document when ``flag-overlays.json`` exists beside the tree, else ``{}``.

    Raises :class:`OverlaysUnreadable` when the file is present but unusable (Story 34.3 matrix row).
    """
    root = Path(repo_root) if repo_root is not None else REPO_ROOT
    path = root / OVERLAYS_REL
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise OverlaysUnreadable(
            f"cannot read {OVERLAYS_REL.as_posix()}: {exc}"
        ) from exc
    if not isinstance(payload, dict):
        raise OverlaysUnreadable(
            f"{OVERLAYS_REL.as_posix()} is not an object keyed by environment"
        )
    for name, entries in payload.items():
        if not isinstance(entries, dict):
            raise OverlaysUnreadable(
                f"{OVERLAYS_REL.as_posix()} overlay {name!r} is not an object mapping keys to variant names"
            )
    return payload


def _is_disabled(entry: object) -> bool:
    state = entry.get("state") if isinstance(entry, dict) else None
    return isinstance(state, str) and state.upper() == _DISABLED_STATE


def rendered_variant(
    key: str, entry: Mapping[str, Any], overlays: Mapping[str, Any], environment: str
) -> object:
    """The variant name ``environment`` renders for ``key`` (steward 76.1 / ``pyforge.core.flags``)."""
    named = overlays.get(environment)
    if not _is_disabled(entry) and isinstance(named, dict) and key in named:
        return named[key]
    return entry.get("defaultVariant")


def renders_on(
    key: str, entry: Mapping[str, Any], overlays: Mapping[str, Any], environment: str
) -> bool:
    """True when ``environment`` renders ``key`` as a boolean-true variant."""
    variant = rendered_variant(key, entry, overlays, environment)
    variants = entry.get("variants")
    return (
        isinstance(variant, str)
        and isinstance(variants, dict)
        and variants.get(variant) is True
    )


def parse_run_date(raw: str | None) -> date:
    """Parse an injectable run date (``YYYY-MM-DD``); today when ``raw`` is None."""
    if raw is None or not str(raw).strip():
        return date.today()
    text = str(raw).strip()
    if not _DATE_PATTERN.fullmatch(text):
        raise FlagRuleError(f"run date {text!r} is not YYYY-MM-DD")
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise FlagRuleError(f"run date {text!r} is not a valid calendar date") from exc


def parse_metadata_date(value: str) -> date | None:
    """``value`` as a date, or None for ``""``."""
    if value == "":
        return None
    if _DATE_PATTERN.fullmatch(value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return None
    return None


def normalize_declared_default(value: Any) -> str:
    """One comparable label for a spec ``flag.default`` entry (YAML may use ``off``/``on`` or booleans)."""
    if value is True:
        return "on"
    if value is False:
        return "off"
    if isinstance(value, str):
        return value.strip().lower()
    return str(value)


def declared_default_for_env(block: Mapping[str, Any], environment: str) -> str | None:
    """The spec's declared default for ``environment``, or None when the block carries no mapping."""
    default = block.get("default")
    if not isinstance(default, Mapping):
        return None
    if environment not in default:
        return None
    return normalize_declared_default(default[environment])


def tree_default_for_env(
    key: str, entry: Mapping[str, Any], overlays: Mapping[str, Any], environment: str
) -> str:
    """The tree's effective default label for ``environment`` (variant name, lowercased when bool-like)."""
    variant = rendered_variant(key, entry, overlays, environment)
    if not isinstance(variant, str):
        return str(variant)
    variants = entry.get("variants")
    if (
        isinstance(variants, dict)
        and variant in variants
        and isinstance(variants[variant], bool)
    ):
        return "on" if variants[variant] else "off"
    return variant


# DOCTOR-CAP-124 (Story 96.1): the permanent flag class — no 90-day clock, no default-env mismatch.
PERMANENT_CLASS_FLAG = "pyforge.doctor.permanent_flags"
METADATA_CLEANUP_PERMANENT = "permanent"


STORY_CLEANUP_PERMANENT = "permanent, no cleanup clock (decision 1 of 2026-12-29)"


def is_permanent_story_cleanup(value: Any) -> bool:
    """True when a story ``flag.cleanup`` declares the permanent class (decision 1 of 2026-12-29).

    The documented value matches, as does a cleanup whose first token is exactly ``permanent``
    followed by a comma or the end of the string. A cleanup that merely starts with those letters
    (``permanently-later``) is not the permanent class.
    """
    if not isinstance(value, str):
        return False
    text = value.strip()
    if text.lower() == STORY_CLEANUP_PERMANENT:
        return True
    lowered = text.lower()
    return lowered == "permanent" or lowered.startswith("permanent,")


def is_permanent_tree_flag(entry: object) -> bool:
    """True when a tree flag's ``metadata.cleanup_by`` marks the permanent class."""
    if not isinstance(entry, dict):
        return False
    metadata = entry.get("metadata")
    if not isinstance(metadata, dict):
        return False
    return metadata.get("cleanup_by") == METADATA_CLEANUP_PERMANENT


def permanent_class_enabled(
    flags: Mapping[str, Any], overlays: Mapping[str, Any]
) -> bool:
    """True when :data:`PERMANENT_CLASS_FLAG` renders ON in every environment (Story 96.1).

    When the switch is OFF or absent from the tree, every flag keeps the 90-day clock.
    """
    entry = flags.get(PERMANENT_CLASS_FLAG)
    if not isinstance(entry, dict):
        return False
    return all(renders_on(PERMANENT_CLASS_FLAG, entry, overlays, env) for env in ENVIRONMENTS)
