"""The ledger-regression gather filter -- Doctor's verdict that no commit
un-finishes a story in its plan's status (Story 6.4, FR-15).

**Why this module exists, and why it is HERE rather than in ``pyforge.marshal``.**

Charter §6, ratified 2026-07-28: *"the Doctor holds the verdict on the Marshal's
conformance — the one station that would otherwise grade itself,"* and *"the Marshal
may not weaken, re-threshold or disable a check that judges the Marshal."* This module
is the second of the ledger's own guards to move onto Doctor's side of that line,
porting ``scripts/ledger_regression_check.py``'s read-only judgement verbatim in
behavior (see that script's own module docstring for the full 2026-08-08 incident this
guards against: a single sync run destroying 96 ``done`` markers across four stations).

**How this relates to ``sources/marshal.py``'s own ``gather`` (``Source.
MARSHAL_DURABILITY``), the first guard to move.** Both answer "did a `done` key
un-finish," but over different spans, and both are needed: ``MARSHAL_DURABILITY``
compares the WORKING TREE against ``HEAD`` — a local, immediate guard that catches
an uncommitted regression before it is ever pushed. This module compares two
COMMITTED REVISIONS (``base``..``head``, default ``origin/main``..``HEAD``) — the
outermost of three guards ``ledger_regression_check.py``'s own docstring describes
(pre-write refusal, ``--project`` scoping, this), designed to run in CI against a
whole revision range, including regressions that already landed on a branch. Neither
supersedes the other; a regression could in principle be caught by only one
depending on when it is measured.

The pair does NOT currently agree on the "I cannot see any plan at all" case:
the sibling reports WARN (``check="ledger-inventory"``), this module reports OK.
That divergence is recorded in ``deferred-work.md`` rather than resolved here —
named in this paragraph because this paragraph exists precisely so a maintainer
comparing the two guards is not surprised by them.

**A ``done`` key that is absent at ``head`` is moved, retired, or regressed.**

* *Moved*: the Story lives on under another key. A fold's re-key map (``rekey-<date>.md`` beside the initiative's
  ticket, ``rekey.py``) names the old key and the new one. Without a map, a key whose id prefix alone changed and a
  key that reads ``done`` in another initiative's plans at ``head`` are read as the same Story. A plan that is
  judged under its path, and that git records under another path at ``head`` (its rename detection, over plans and
  result files only), is the same plan: it passes where that path reads ``done``, as ``ledger-key-moved``, and is a
  regression where it does not.
* *Retired*: the Story is removed because what it delivered is gone from the tree, and the range lists its key in a
  retirement map (``retired-<YYYY-MM-DD>.md`` beside the initiative's ticket, ``retirement.py``). Only a map that is
  new in the range counts: tracked at ``head`` and not at ``base``. Each key retired is named, with its map, in a
  ``done-key-retired`` warning, so a retirement passes and is never silent. A line that retires nothing fails as
  ``retire-map-dangling``: its key did not read ``done`` at ``base``, or is still at ``head``, or names a plan whose
  file is still tracked at ``head``, or lives on under another key, or is named by a re-key line of the same range
  (a Story cannot be both moved and gone). So does a map that lists no key. A map with a line that is not one key
  fails as ``retire-map-malformed``; one git cannot read retires nothing and warns as ``retire-map-unreadable``.
* *Regressed*: everything else. It fails, as ``done-key-regressed`` or ``ledger-deleted``. There is no other way
  past this check: retire by rule, re-key what lives.

**The independence rule, which is the entire point of this module:**

    This module reads the DURABLE ARTIFACTS — tracked plans at two revisions,
    through git — and never imports ``pyforge.marshal`` (or
    any other station package).

Mirrors ``sources/marshal.py``'s own independence rationale exactly: a regression
verdict assembled from Marshal's own code would be Marshal's self-report wearing
Doctor's badge, and would fail in exactly the case that matters — when Marshal's own
machinery is what broke. Reading the two revisions' committed blobs directly means
this check keeps working when ``pyforge.marshal`` is absent, broken, or lying.
``tests/unit/test_sources_ledger_independence.py`` pins it, mirroring
``test_sources_marshal_independence.py``.

**Degrades, never crashes** — the house rule for every Doctor source. An unresolvable
``base`` ref, or ``base``/``head`` naming the same commit with no parent to fall back
to, yields a WARN Finding rather than the original script's ``exit 2``/raised error —
this is a library function, not a CLI, so it never prints or exits.
"""

from __future__ import annotations

import re
import tomllib
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from pyforge.core.landing_evidence import parse_templated_merge_subject
from pyforge.core.planning_store import PlanningStoreError

from ..bare_merge import DiffCache, attribute_bare_merge, known_story_keys
from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..refs import MAIN, ORIGIN_MAIN, display_ref
from ..rekey import RekeyMap, parse_rekey
from ..retirement import parse_retirement
from . import store
from .story_status import TERMINAL, is_epic_aggregate_key

__all__ = ("gather", "gather_direction")

#: Doctor Story 83.5 (DOCTOR-CAP-9, DOCTOR-CAP-78 and DOCTOR-CAP-79): v7 has no sprint ledger. A story's status is its
#: plan's frontmatter, so both checks here read the plans of the nine initiatives through the store adapter
#: (``sources/store.py``): ``gather`` reads each tracked plan's ``status`` at two revisions (one ``git grep`` each),
#: ``gather_direction`` reads each entry's status in the working tree and the plans at ``base_ref``. A station's
#: ``marshal-policy.toml``, a fold's ``rekey-<date>.md`` maps and the retirement maps (``retired-<date>.md``) sit
#: beside the initiative's ticket, and the adapter
#: hands their paths; this module builds no store path. ``built`` is not ``done`` (operator ruling 2026-12-07 (aw));
#: ``dropped`` is terminal and asks no landing evidence (ruling (af)).
#: Repo-default template (Story 50.4) -- carries a ``{slug}`` token, so
#: ``parse_templated_merge_subject`` self-scopes a subject rendered from it
#: to the project that rendered it, even when that project declares no
#: override (Story 27.1's own "policy declares no template -> default
#: honoured" row). Kept identical to ``sources/marshal.py``'s own constant.
_MERGE_SUBJECT_TEMPLATE = "Merge {slug}/{key} into main"
#: A fold PR's re-key map (doctor Story 25.3 /
#: CHNSTN-CAP-3(g)), beside the initiative's ticket since the move (Story 83.5). Considered
#: ONLY when present at ``head`` and absent at ``base`` -- i.e. shipped by the range
#: under judgement. Once merged it is in both revisions and becomes inert
#: provenance, so a dangling old key (which by then no longer exists anywhere) can
#: never fire forever.
#: ``dropped`` is terminal (operator ruling 2026-12-07 (af)): a plan that reads it asks no landing evidence.
_DROPPED = "dropped"

# A story key is `<id>-<kebab-title>`, where `<id>` is either the canonical
# `<epic>-<num>[suffix]` or a legacy alias (`a1`, `b10`). The TAIL is what
# survives a convention migration, so it is what identifies a story across one.
_ID_PREFIX_RE = re.compile(r"^(?:\d+-\d+[a-z]?|[a-z]+\d+)-")


def _tail(key: str) -> str:
    """``2-1-scaffold-the-kedro`` and ``a1-scaffold-the-kedro`` share a tail."""
    return _ID_PREFIX_RE.sub("", key, count=1)


def _git(target: Path, *args: str) -> str | None:
    """``git`` stdout, or None on any failure.

    Routes through ``cli_bridge.run_git`` — AD-5 makes that module the SOLE
    subprocess site in the package, enforced by
    ``tests/meta/test_cli_bridge_sole_subprocess.py``. Mirrors
    ``sources/marshal.py``'s own ``_git`` wrapper.

    Never raises: an unresolvable ref, a non-repo target, and a failed command
    are all "cannot evaluate", which this module reports as a WARN Finding
    rather than crashing on.

    ``UnicodeDecodeError`` is caught alongside ``CliBridgeError`` because
    ``run_git`` decodes with ``text=True`` and catches only ``TimeoutExpired``/
    ``OSError`` -- so a committed ledger blob holding a non-UTF-8 byte raises
    straight through ``git show`` and out of ``gather()``, breaking the spec's
    "degrade to a WARN/OK Finding on any unreadable/missing input, never raise"
    boundary (verified: a `\\xe9` byte in a tracked ledger raised out of
    ``gather``). The one-catch fix for EVERY ``run_git`` caller belongs in
    ``cli_bridge`` itself and stays recorded in ``deferred-work.md``; this
    local guard keeps THIS module's own documented contract true meanwhile.

    Not raising is only half the contract, though: ``None`` here means "could
    not evaluate", and every caller must keep that distinct from the ordinary
    absence it would otherwise look identical to. ``_check`` does that by
    consulting the ``ls-tree`` listings before interpreting a ``git show``
    failure — see its own docstring.
    """
    try:
        return run_git(target, list(args))
    except CliBridgeError, UnicodeDecodeError:
        return None


def _project_merge_subject_template(target: Path, project_slug: str) -> str:
    """``project_slug``'s own ``merge_subject_template``, read directly from
    its tracked ``marshal-policy.toml`` as TOML -- never through
    ``pyforge.marshal`` (this module's independence rule). Degrades to the
    repo default when the policy file is absent, unreadable, not
    valid TOML, or does not declare the key -- "degrades, never crashes,"
    and Story 27.1's own "policy declares no template -> default
    honoured" row.
    """
    try:
        path = store.marshal_policy(target, project_slug)
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError, UnicodeDecodeError, tomllib.TOMLDecodeError, PlanningStoreError:
        return _MERGE_SUBJECT_TEMPLATE
    value = data.get("merge_subject_template")
    if isinstance(value, str) and value.count("{key}") == 1:
        return value
    return _MERGE_SUBJECT_TEMPLATE


def _tracked(target: Path, rev: str) -> list[str]:
    """Every path tracked at ``rev``. NUL-split with quotePath off (Story 41.2 / DW-FU-20-3)."""
    listing = _git(target, "-c", "core.quotePath=false", "ls-tree", "-r", "-z", "--name-only", rev) or ""
    return listing.split("\0")


def _rekey_paths(target: Path, rev: str, tracked: Sequence[str] | None = None) -> list[tuple[str, str]]:
    """``(project, path)`` for each re-key map tracked at ``rev`` beside an initiative's ticket, by path. ``tracked``
    hands in the paths of ``rev`` when the caller has listed them (``_tracked``)."""
    found = store.tracked_rekey_maps(target, _tracked(target, rev) if tracked is None else tracked)
    return sorted((store.project_slug(name), path) for name, paths in found.items() for path in paths)


def _git_grep(target: Path, argv: list[str]) -> str | None:
    """``git grep`` stdout, ``""`` when nothing matched (its exit 1), or ``None`` on any failure."""
    try:
        return run_git(target, argv, ok_exit_codes=frozenset({0, 1}))
    except CliBridgeError, UnicodeDecodeError:
        return None


def epic_ids(target: Path) -> dict[str, dict[str, str]]:
    """Each initiative's epic ids by their folder's name, as the working tree's ``tickets.toml`` lists them; an
    initiative whose breakdown cannot be read has none (its plans then key by path)."""
    out: dict[str, dict[str, str]] = {}
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable:
        return out
    for name in names:
        try:
            out[name] = {epic.slug: epic.id for epic in store.epics(target, name)}
        except store.StoreUnavailable:
            out[name] = {}
    return out


def plan_key(plan: store.PlanAtRevision, ids: dict[str, str]) -> str:
    """The key a plan is judged under (doctor Story 83.5): its ``story`` (the Story's ``<epic>-<seq>-<slug>`` key),
    else ``<epic id>-<ticket>``, else its path. That key is what merge subjects, harness records and re-key maps
    name, and what Story 41.2's rename continuity reads."""
    if plan.story:
        return plan.story
    epic = ids.get(plan.epic_slug)
    if epic is not None and plan.ticket:
        return f"{epic}-{plan.ticket}"
    return plan.path


def plan_statuses_at(
    target: Path, rev: str | None, ids: dict[str, dict[str, str]] | None = None
) -> dict[str, dict[str, tuple[str, str]]] | None:
    """``{initiative: {key: (status, path)}}`` for every plan and every result file (doctor Story 88.1) ``rev`` holds
    (the working tree's, untracked ones among them, with ``rev`` ``None``) whose frontmatter carries a ``status``, read
    by one ``git grep`` (doctor Story 83.5); ``None`` when git cannot read ``rev``. ``ids`` are the epic ids
    ``plan_key`` reads (``epic_ids``), read from the working tree when not given."""
    output = _git_grep(target, store.plan_grep_argv(target, rev))
    if output is None:
        return None
    ids = epic_ids(target) if ids is None else ids
    out: dict[str, dict[str, tuple[str, str]]] = {}
    for name, plans in store.plans_at_revision(target, rev, output).items():
        rows = out.setdefault(name, {})
        for plan in plans:
            if plan.status:
                rows.setdefault(plan_key(plan, ids.get(name, {})), (plan.status, plan.path))
    return out


def _new_rekey_maps(
    target: Path, base: str, head: str, tracked: Mapping[str, Sequence[str]] | None = None
) -> tuple[dict[str, dict[str, str]], list[dict]]:
    """``{project: forward_mapping}`` from maps shipped in ``base..head``,
    plus a finding dict for every map that is not clean (malformed line,
    duplicate old key, two old keys colliding on one new key). ``tracked``
    hands in each revision's paths when the caller has listed them."""
    listed = tracked or {}
    base_maps = {path for _project, path in _rekey_paths(target, base, listed.get(base))}
    maps: dict[str, dict[str, str]] = {}
    problems: list[dict] = []
    for project, path in _rekey_paths(target, head, listed.get(head)):
        if path in base_maps:
            continue
        text = _git(target, "show", f"{head}:{path}")
        if text is None:
            problems.append(
                {
                    "kind": "rekey-map-unreadable",
                    "warn": True,
                    "project": project,
                    "path": path,
                    "detail": f"re-key map {path} is tracked at {head} but unreadable",
                }
            )
            continue
        parsed: RekeyMap = parse_rekey(text)
        if not parsed.clean:
            bad = [f"line {no}: {txt.strip()!r}" for no, txt in parsed.malformed]
            bad += [f"line {no}: duplicate old key {old!r}" for no, old in parsed.duplicates]
            bad += [f"collision on new key {k!r}" for k in parsed.collisions]
            problems.append(
                {
                    "kind": "rekey-map-malformed",
                    "project": project,
                    "path": path,
                    "count": len(bad),
                    "keys": bad,
                    "detail": f"re-key map has {len(bad)} unusable line(s): {'; '.join(bad[:5])}",
                }
            )
        maps.setdefault(project, {}).update(parsed.mapping)
    return maps, problems


def _new_retirement_maps(
    target: Path, base: str, head: str, tracked: Mapping[str, Sequence[str]]
) -> tuple[dict[str, dict[str, tuple[str, ...]]], list[dict]]:
    """``{initiative: {map path: the keys it lists}}`` from the retirement maps shipped in ``base..head``: tracked at
    ``head`` and not at ``base``, as ``_new_rekey_maps`` reads a re-key map, so a merged map is inert. Plus a finding
    dict for every map that is not clean (a line that is not one key; a key listed twice, in one map or in two of one
    initiative) and for one git cannot read. A map's clean lines still count: its finding fails the range either way."""
    base_maps = {path for paths in store.tracked_retirement_maps(target, tracked[base]).values() for path in paths}
    maps: dict[str, dict[str, tuple[str, ...]]] = {}
    problems: list[dict] = []
    for initiative, paths in sorted(store.tracked_retirement_maps(target, tracked[head]).items()):
        project = store.project_slug(initiative)
        listed: dict[str, str] = {}
        for path in paths:
            if path in base_maps:
                continue
            text = _git(target, "show", f"{head}:{path}")
            if text is None:
                problems.append(
                    {
                        "kind": "retire-map-unreadable",
                        "warn": True,
                        "project": project,
                        "path": path,
                        "detail": f"retirement map {path} is tracked at {head} but unreadable",
                    }
                )
                continue
            parsed = parse_retirement(text)
            bad = [f"line {no}: {txt.strip()!r}" for no, txt in parsed.malformed]
            bad += [f"line {no}: duplicate key {key!r}" for no, key in parsed.duplicates]
            bad += [f"duplicate key {key!r}, also in {listed[key]}" for key in parsed.keys if key in listed]
            if bad:
                problems.append(
                    {
                        "kind": "retire-map-malformed",
                        "project": project,
                        "path": path,
                        "count": len(bad),
                        "keys": bad,
                        "detail": f"retirement map has {len(bad)} unusable line(s): {'; '.join(bad[:5])}",
                    }
                )
            for key in parsed.keys:
                listed.setdefault(key, path)
            maps.setdefault(initiative, {})[path] = parsed.keys
    return maps, problems


def _retire(
    project: str, path: str, maps: Mapping[str, tuple[str, ...]], gone: Sequence[str], why: Callable[[str], str]
) -> tuple[set[str], list[dict]]:
    """Judge an initiative's new retirement maps against ``gone``: the keys that read ``done`` at the base, that the
    head holds no more, and that nothing else accounts for. A key of ``gone`` that a map lists is retired; the keys
    retired are returned with one ``done-key-retired`` warning that names each of them and its map, so a retirement is
    never silent. Every other line retires nothing: it is dangling, for the reason ``why`` gives, and so is a map that
    lists no key. A dangling line fails the range (``retire-map-dangling``)."""
    lines: dict[str, str] = {}
    for map_path, keys in maps.items():
        for key in keys:
            lines.setdefault(key, map_path)
    retired = [key for key in gone if key in lines]
    dangling = [
        {"line": key, "why": why(key), "map": map_path} for key, map_path in lines.items() if key not in retired
    ]
    dangling += [
        {"line": "", "why": "the map lists no key", "map": map_path} for map_path, keys in maps.items() if not keys
    ]
    findings: list[dict] = []
    if retired:
        by = sorted({lines[key] for key in retired})
        findings.append(
            {
                "kind": "done-key-retired",
                "warn": True,
                "project": project,
                "path": path,
                "count": len(retired),
                "keys": retired,
                "maps": by,
                "detail": f"{len(retired)} `done` plan(s) retired by {', '.join(by)}: {', '.join(retired)}",
            }
        )
    if dangling:
        findings.append(
            {
                "kind": "retire-map-dangling",
                "project": project,
                "path": path,
                "count": len(dangling),
                "keys": [line["line"] for line in dangling if line["line"]],
                "transitions": dangling,
                "detail": (
                    f"{len(dangling)} retirement line(s) retire nothing: "
                    + "; ".join(f"{line['map']}: {line['why']}" for line in dangling[:5])
                ),
            }
        )
    return set(retired), findings


def _renamed_plans(target: Path, base: str, head: str) -> Mapping[str, str]:
    """``{path at base: path at head}`` for each plan ``head`` holds under another path than ``base`` does, as git
    pairs them (``store.plan_rename_argv``); none when git cannot say, so the plan is then judged as absent."""
    return store.renamed_plans(_git(target, *store.plan_rename_argv(target, base, head)) or "")


def _repo_top(target: Path) -> Path | None:
    top = _git(target, "rev-parse", "--show-toplevel")
    if top is None:
        return None
    return Path(top.strip()).resolve()


def _initiative_paths(target: Path) -> dict[str, str]:
    """Each initiative's folder relative to the root, by its short name: the ``path`` a finding names."""
    return {name: rel for rel, name in store.initiative_prefixes(target).items()}


def _check(
    target: Path,
    base: str,
    head: str,
    read: tuple[dict[str, dict[str, tuple[str, str]]] | None, dict[str, dict[str, tuple[str, str]]] | None]
    | None = None,
) -> tuple[list[dict], int]:
    """Port of the script's own ``check(base, head)``, over plans (doctor Story 83.5) -- see
    ``scripts/ledger_regression_check.py`` for the full rename-continuity rationale (a renamed-but-still-``done``
    key, id prefix changed but kebab tail surviving, is continuity, not regression).

    Each initiative's plans at a revision stand where a project's ledger stood: one status per key (``plan_key``),
    read by one ``git grep`` per revision. ``done`` to anything else is the regression, ``built`` among them (a
    ``built`` plan is not ``done``, ruling (aw)); ``built`` to ``done`` is forward; a plan that was not ``done`` and
    moves to ``dropped`` is no finding. An initiative whose plans were all deleted while one read ``done`` is
    ``ledger-deleted``.

    A ``done`` key that is absent at ``head`` is a retirement, not a regression, when a retirement map of its
    initiative that is new in the range lists it (``_new_retirement_maps``, ``_retire``): it is reported as a
    ``done-key-retired`` warning. A retirement never applies to a key a re-key map of the same range names on either
    side, nor to a plan whose file is still tracked at ``head``; a line that retires nothing is
    ``retire-map-dangling``.

    A ``done`` plan keyed by its path (``plan_key``'s last form) that git records under another path at ``head`` is
    the same plan (``_renamed_plans``): ``ledger-key-moved`` where that path reads ``done``, a regression to the
    status it reads where it does not, and never a retirement.

    Returns the findings AND how many initiatives were actually COMPARED (both revisions hold plans of it): "clean"
    and "found nothing to look at" are the same empty finding list, and the count keeps the second visible.
    ``read`` hands in the two revisions' plans when the caller has already read them (``gather`` does)."""
    findings: list[dict] = []
    if read is None:
        ids = epic_ids(target)
        read = (plan_statuses_at(target, base, ids), plan_statuses_at(target, head, ids))
    base_by, head_by = read
    if base_by is None or head_by is None:
        findings.append(
            {
                "kind": "ledger-unreadable",
                "warn": True,
                "project": "(repo)",
                "path": "",
                "detail": (
                    f"git grep failed while reading the plans at "
                    f"{display_ref(base) if base_by is None else head} — "
                    f"ledger regression cannot be evaluated"
                ),
            }
        )
        return findings, 0
    folders = _initiative_paths(target)
    tracked = {rev: _tracked(target, rev) for rev in (base, head)}
    head_tracked = set(tracked[head])
    head_statuses = {plan: status for rows in head_by.values() for status, plan in rows.values()}
    renamed: Mapping[str, str] | None = None  # read once, and only when a plan keyed by its path is absent
    rekey_maps, rekey_problems = _new_rekey_maps(target, base, head, tracked)
    findings.extend(rekey_problems)
    retirements, retirement_problems = _new_retirement_maps(target, base, head, tracked)
    findings.extend(retirement_problems)
    compared = 0
    for initiative in sorted(set(base_by) | set(head_by) | set(retirements)):
        project = store.project_slug(initiative)
        path = folders.get(initiative, initiative)
        before = {key: status for key, (status, _plan) in base_by.get(initiative, {}).items()}
        plans = {key: plan for key, (_status, plan) in base_by.get(initiative, {}).items()}
        after = {key: status for key, (status, _plan) in head_by.get(initiative, {}).items()}
        # Doctor Story 83.5: a plan carries a story's status and no epic's, so a map line that moves an
        # `epic-N` key moves no plan; it is left out, never read as dangling.
        mapping = {
            old: new
            for old, new in (rekey_maps.get(project) or {}).items()
            if not (is_epic_aggregate_key(old) or is_epic_aggregate_key(new))
        }
        # A Story cannot be both moved and gone: no key a re-key line of this range names is retired.
        rekeyed = set(mapping) | set(mapping.values())
        retirement_maps = retirements.get(initiative, {})
        moved: dict[str, str] = {}  # a plan keyed by its path, to the path git records it under at head

        def why_not_retired(key: str) -> str:
            """Why a retirement line retires nothing. It reads ``before`` and ``plans`` as they stand when
            ``_retire`` calls it: under their new keys once a re-key map is applied below."""
            if key in rekeyed:
                return f"a re-key map of this range moves {key}"
            if key not in before:
                return f"{key} not in {display_ref(base)}"
            if before[key] not in TERMINAL:
                return f"{key} reads `{before[key]}` in {display_ref(base)}, not `done`"
            if key in after:
                return f"{key} still in {head}"
            if plans[key] in head_tracked:
                return f"plan {plans[key]} still in {head}"
            if key in moved:
                return f"plan {key} is {moved[key]} in {head}"
            return f"{key} is still `done` in {head} under another key or path"

        if initiative not in base_by:
            # absent at base, i.e. a new initiative — nothing to regress, and nothing a map could retire
            findings.extend(_retire(project, path, retirement_maps, (), why_not_retired)[1])
            continue
        if initiative not in head_by:
            done = sorted(k for k, v in before.items() if v in TERMINAL)
            gone = [k for k in done if k not in rekeyed and plans[k] not in head_tracked]
            retired, retirement_findings = _retire(project, path, retirement_maps, gone, why_not_retired)
            findings.extend(retirement_findings)
            done = [k for k in done if k not in retired]
            if done:
                findings.append(
                    {
                        "kind": "ledger-deleted",
                        "project": project,
                        "path": path,
                        "count": len(done),
                        "keys": done,
                        "plans": [plans[k] for k in done],
                        "detail": f"every plan deleted while {len(done)} read `done`",
                    }
                )
            continue

        compared += 1

        # Story 25.3: a fold PR renumbers every key and ships the map. Apply it
        # to the BASE side before comparing, so a `done` row whose key moved
        # per the map is judged under its new name. The map moves keys and
        # only keys -- a status flip through it is still caught below. A map
        # line pointing at a key that exists on neither side, or whose old key
        # survives at head, is dangling: it claims a move that did not happen,
        # and is a FAIL in its own right.
        if mapping:
            dangling = []
            for old, new in sorted(mapping.items()):
                if old not in before:
                    dangling.append({"line": f"{old} -> {new}", "why": f"{old} not in {display_ref(base)}"})
                elif new not in after:
                    dangling.append({"line": f"{old} -> {new}", "why": f"{new} not in {head}"})
                elif old in after and old not in mapping.values():
                    # A re-key moves a key; one whose old key survives at head copied it, and
                    # applying it would hide the surviving row from this check (Story 41.5).
                    # A surviving old key that is another line's target is a renumbering
                    # chain (`epic-13 -> epic-12`, `epic-12 -> epic-11`), not a copy; an
                    # identity line is its own target, so it never reads as one either.
                    dangling.append({"line": f"{old} -> {new}", "why": f"{old} still in {head}"})
            if dangling:
                findings.append(
                    {
                        "kind": "rekey-map-dangling",
                        "project": project,
                        "path": path,
                        "count": len(dangling),
                        "keys": [d["line"] for d in dangling],
                        "transitions": dangling,
                        "detail": f"{len(dangling)} re-key line(s) move no key: a side is missing, or the old key survives",
                    }
                )
            before = {mapping.get(k, k): v for k, v in before.items()}
            plans = {mapping.get(k, k): v for k, v in plans.items()}

        surviving_tails = {_tail(k) for k, v in after.items() if v in TERMINAL}
        lost = []
        absent: list[str] = []  # the `done` keys the head holds no more and no continuity rule accounts for
        for key, old in sorted(before.items()):
            if old not in TERMINAL:
                continue
            new = after.get(key)
            if new is None:
                # DW-FU-6-4-6: a `done` key that is `done` in ANOTHER initiative at head and was
                # not `done` there at base moved; it is not gone.
                moved_elsewhere = any(
                    other != initiative
                    and statuses.get(key, ("", ""))[0] in TERMINAL
                    and base_by.get(other, {}).get(key, ("", ""))[0] not in TERMINAL
                    for other, statuses in head_by.items()
                )
                if moved_elsewhere:
                    findings.append(
                        {
                            "kind": "ledger-key-moved",
                            "project": project,
                            "path": path,
                            "detail": (f"story key {key!r} moved to another initiative's plans — not a regression"),
                            "keys": [key],
                        }
                    )
                    continue
                tail = _tail(key)
                if tail in surviving_tails:
                    survivors = {k for k, v in after.items() if v in TERMINAL and _tail(k) == tail}
                    base_same_tail = {k for k, v in before.items() if v in TERMINAL and _tail(k) == tail}
                    # DW-FU-6-4-5: a coincidentally new `done` key with the same
                    # tail must not mask a deletion unless this is the one-key
                    # rename case (exactly one done key on each side, same tail).
                    if any(s in before for s in survivors) or (len(survivors) == 1 and base_same_tail == {key}):
                        continue  # renamed, still done — continuity, not regression
                if plans[key] == key:
                    # A plan judged under its path: where git records the file under another path at
                    # head, it is the same plan, and its status is the one that path holds.
                    if renamed is None:
                        renamed = _renamed_plans(target, base, head)
                    at = renamed.get(key)
                    if at is not None:
                        moved[key] = at
                    if at is not None and head_statuses.get(at) in TERMINAL:
                        findings.append(
                            {
                                "kind": "ledger-key-moved",
                                "project": project,
                                "path": path,
                                "detail": f"plan {key!r} is {at!r} in {head}, still `done` — not a regression",
                                "keys": [key],
                            }
                        )
                        continue
                    if at is not None:
                        lost.append((key, old, head_statuses.get(at, "<absent>")))
                        continue
                absent.append(key)
                lost.append((key, old, "<absent>"))
            elif new not in TERMINAL:
                lost.append((key, old, new))
        # A key a new retirement map lists is retired, not lost: a warning, never a failure.
        gone = [k for k in absent if k not in rekeyed and plans[k] not in head_tracked]
        retired, retirement_findings = _retire(project, path, retirement_maps, gone, why_not_retired)
        findings.extend(retirement_findings)
        lost = [row for row in lost if row[0] not in retired]
        if lost:
            findings.append(
                {
                    "kind": "done-key-regressed",
                    "project": project,
                    "path": path,
                    "count": len(lost),
                    "keys": [k for k, _o, _n in lost],
                    "plans": [plans[k] for k, _o, _n in lost if k in plans],
                    "transitions": [{"key": k, "from": o, "to": n} for k, o, n in lost],
                    "detail": f"{len(lost)} plan(s) moved out of `done`",
                }
            )
    return findings, compared


def gather(target: Path, *, base: str = ORIGIN_MAIN, head: str = "HEAD") -> tuple[Finding, ...]:
    """Judge whether any commit between ``base`` and ``head`` un-finished a
    story in a tracked sprint ledger — the library form of
    ``scripts/ledger_regression_check.py``'s own ``main()``, minus the
    print/exit CLI surface: every branch that script maps to ``exit 2``
    ("UNDETERMINED") here becomes one WARN ``Finding`` instead, and every
    regression becomes a FAIL ``Finding`` rather than a printed report.

    ``base``/``head`` default to the script's own defaults (``origin/main``/
    ``"HEAD"``), the base by its full refname ``refs/remotes/origin/main``
    (Story 31.1: a local branch or tag named ``origin/main`` would otherwise
    stand in for the remote); findings and evidence name it as people read it
    (``display_ref``). Preserves the script's same-commit
    fallback: if ``base`` and ``head`` resolve to the same commit (the shape
    CI takes on a ``push: branches: [main]`` event), this compares against
    ``head``'s first parent instead — the honest question for a push is
    "what did this change?", not "compare a revision to itself" (which would
    report clean forever).

    Story 27.1: when ``base`` and ``head`` name DIFFERENT commits (the
    PR-shaped case), the comparison is against ``merge-base(base, head)``,
    not ``base``'s own tip. ``base`` (typically ``origin/main``) can advance
    past the point this ``head`` branch forked from — an unrelated commit
    landing on ``base`` in the meantime (e.g. an unattended dispatch
    promoting a sibling story to ``done``) then reads as something ``head``
    "un-finished," even though ``head`` never touched it (herald PR #1465,
    2026-09-18, 18:17Z). Comparing against the honest common ancestor
    instead means only what ``head`` itself changed relative to the fork
    point is judged. A merge-base that fails to resolve (e.g. unrelated
    histories) degrades to a WARN rather than silently reverting to the
    bug this exists to fix.

    ``head`` is probed exactly like ``base``: a ``head`` that does not resolve
    is one WARN naming it, never a ``ledger-deleted`` FAIL for every ledger the
    base held (DW-FU-6-4-3).
    """
    shown = display_ref(base)
    if _git(target, "rev-parse", "--verify", "--quiet", base) is None:
        # Both statuses are WARN, but the MESSAGE has to name the real cause:
        # "no such ref" sends an operator hunting for a ref problem, when the
        # actual state may be "this isn't a git repository at all." Probed only
        # on the failure path, so the healthy case pays nothing extra. Mirrors
        # the dedicated probe `sources/marshal.py`'s own gather() already runs.
        if _git(target, "rev-parse", "--git-dir") is None:
            message = f"git is unavailable or {target} is not a repository — ledger regression cannot be evaluated"
        else:
            message = f"base revision {shown!r} not resolvable — ledger regression cannot be evaluated"
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-regression",
                status=DoctorStatus.WARN,
                message=message,
                evidence={"base": shown, "head": head, "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    # `head` gets the same probe `base` just did. Without it an unresolvable
    # `head` leaves `head_sha` empty, neither comparison branch below runs, and
    # `_check` lists NO ledgers at `head` -- so every `done` key the base ledger
    # held reads as `ledger-deleted`, a FAIL for a ref that never resolved
    # (DW-FU-6-4-3). `base` was already known good above, so a failure here is
    # `head`'s alone.
    if _git(target, "rev-parse", "--verify", "--quiet", head) is None:
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-regression",
                status=DoctorStatus.WARN,
                message=f"head revision {head!r} not resolvable — ledger regression cannot be evaluated",
                evidence={"base": shown, "head": head, "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    base_sha = (_git(target, "rev-parse", base) or "").strip()
    head_sha = (_git(target, "rev-parse", head) or "").strip()
    effective_base = base
    merge_base_sha: str | None = None
    if base_sha and base_sha == head_sha:
        parent = (_git(target, "rev-parse", "--verify", "--quiet", f"{head}^") or "").strip()
        if not parent:
            return (
                Finding(
                    source=Source.LEDGER_REGRESSION,
                    check="ledger-regression",
                    status=DoctorStatus.WARN,
                    message=(f"{shown!r} and {head!r} are the same commit and it has no parent — nothing to compare"),
                    # `target` is carried on BOTH cannot-evaluate WARNs, not
                    # just the unresolvable-base one: same source, same check,
                    # same status, so a consumer reading evidence["target"]
                    # must not KeyError depending on which of the two fired.
                    evidence={"base": shown, "head": head, "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
                ),
            )
        effective_base = parent
    elif base_sha and head_sha:
        # PR-shaped: `base` and `head` name different commits. The honest
        # comparison point is their common ancestor, not `base`'s own
        # (possibly since-advanced) tip -- see the docstring's Story 27.1
        # paragraph. A repo with no common ancestor between the two (e.g.
        # unrelated histories) cannot be judged; that degrades to a WARN
        # like every other cannot-evaluate branch in this function, rather
        # than silently comparing against `base`'s tip (the bug this exists
        # to fix).
        merge_base_sha = (_git(target, "merge-base", base, head) or "").strip()
        if not merge_base_sha:
            return (
                Finding(
                    source=Source.LEDGER_REGRESSION,
                    check="ledger-regression",
                    status=DoctorStatus.WARN,
                    message=(
                        f"no common ancestor between {shown!r} and {head!r} — ledger regression cannot be evaluated"
                    ),
                    evidence={"base": shown, "head": head, "target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
                ),
            )
        if merge_base_sha != base_sha:
            effective_base = merge_base_sha

    # The original script PRINTED a "comparing against {head}^ instead" note
    # when it substituted. A library has no stdout to say that on, so the
    # substitution is carried in evidence instead: without it a `--json`
    # consumer that asked for base="origin/main" gets a 40-char sha back with
    # no way to tell "you asked for this" from "we quietly swapped it."
    # `merge_base` names the PR-shaped substitution specifically (Story
    # 27.1); `base_substituted` still names the pre-existing same-commit
    # push fallback above -- two different reasons a substitution happened,
    # two distinct evidence shapes, so a consumer can tell which one fired.
    substituted = effective_base != base
    shown_base = display_ref(effective_base)
    range_evidence: dict[str, object] = {"base": shown_base, "head": head}
    if substituted:
        range_evidence["base_requested"] = shown
        if merge_base_sha is not None and effective_base == merge_base_sha:
            range_evidence["merge_base"] = merge_base_sha
        else:
            range_evidence["base_substituted"] = True

    repo_top = _repo_top(target)
    if repo_top is not None and target.resolve() != repo_top:
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-regression",
                status=DoctorStatus.WARN,
                message=(
                    f"target {target!s} is not the repository root ({repo_top}) — "
                    f"ledger regression cannot be evaluated from a subdirectory"
                ),
                evidence={**range_evidence, "target": str(target), "repo_top": str(repo_top)},
            ),
        )

    ids = epic_ids(target)
    base_invent = plan_statuses_at(target, effective_base, ids)
    head_invent = plan_statuses_at(target, head, ids)
    if base_invent is None or head_invent is None:
        # A plan whose frontmatter will not decode fails the one grep: a cannot-evaluate, never a verdict, and
        # never a remedy (a `git checkout <base>` could discard the head's plans over a cosmetic edit).
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-unreadable",
                status=DoctorStatus.WARN,
                message=(
                    "git grep could not read the tracked plans at "
                    f"{shown_base if base_invent is None else head} (git failed, or a plan's frontmatter is not "
                    "UTF-8) — ledger regression cannot be evaluated"
                ),
                evidence={**range_evidence, "target": str(target), "ledgers_compared": 0},
            ),
        )
    if not base_invent and not head_invent:
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-inventory",
                status=DoctorStatus.WARN,
                message=(
                    "no tracked plan found at either revision — "
                    "ledger regression cannot be evaluated over an empty inventory"
                ),
                evidence={**range_evidence, "target": str(target), "ledgers": 0},
            ),
        )

    raw_findings, ledgers_compared = _check(target, effective_base, head, (base_invent, head_invent))
    range_evidence["ledgers_compared"] = ledgers_compared

    if not raw_findings:
        return (
            Finding(
                source=Source.LEDGER_REGRESSION,
                check="ledger-regression",
                status=DoctorStatus.OK,
                message=(f"no tracked plan un-finishes a story between {shown_base} and {head}"),
                evidence=dict(range_evidence),
            ),
        )

    findings: list[Finding] = []
    for item in raw_findings:
        if item.get("kind") == "ledger-key-moved":
            findings.append(
                Finding(
                    source=Source.LEDGER_REGRESSION,
                    check="ledger-key-moved",
                    status=DoctorStatus.OK,
                    message=f"{item['project']}: {item['detail']}",
                    evidence={
                        "project": item["project"],
                        "path": item["path"],
                        "keys": item.get("keys", []),
                        **range_evidence,
                    },
                )
            )
            continue
        # A ledger whose blob would not decode is a cannot-evaluate, not a
        # verdict: WARN, and NO `remedy` — the FAIL branch's remedy is a
        # `git checkout <base> -- <path>`, which would discard the head ledger
        # over what may be a purely cosmetic edit. A retirement (`done-key-retired`)
        # is a WARN too, and has no remedy either: the plans it names left by rule.
        if item.get("warn"):
            findings.append(
                Finding(
                    source=Source.LEDGER_REGRESSION,
                    check=item["kind"],
                    status=DoctorStatus.WARN,
                    message=f"{item['project']}: {item['detail']}",
                    evidence={
                        "project": item["project"],
                        "path": item["path"],
                        # A retirement names every key it retired and each map that lists one, in full.
                        **{name: item[name] for name in ("count", "keys", "maps") if name in item},
                        **range_evidence,
                    },
                )
            )
            continue
        findings.append(
            Finding(
                source=Source.LEDGER_REGRESSION,
                check=item["kind"],
                status=DoctorStatus.FAIL,
                message=f"{item['project']}: {item['detail']}",
                evidence={
                    "project": item["project"],
                    "path": item["path"],
                    "count": item["count"],
                    # The original script's own [:12] truncates a TERMINAL
                    # print for a human to scroll; this evidence field is
                    # structured JSON for an automated `--json` consumer, not
                    # scrolled, so a slightly higher bound is used here --
                    # still bounded (never unbounded), just not required to
                    # match a print-width choice that doesn't apply to this
                    # shape.
                    #
                    # For the same reason `keys` is BARE story keys under both
                    # `check` kinds. It previously held pre-formatted
                    # "<key> (<old> -> <new>)" strings for done-key-regressed
                    # and bare keys for ledger-deleted -- one field name, two
                    # shapes, forcing the JSON consumer this comment invokes to
                    # re-parse a display string to recover the transition. The
                    # transition now travels beside it, already structured.
                    "keys": item["keys"][:20],
                    **({"transitions": item["transitions"][:20]} if "transitions" in item else {}),
                    **({"plans": item["plans"][:20]} if item.get("plans") else {}),
                    **range_evidence,
                    # The remedy is a command handed to git, so it names the full ref (Story 31.1
                    # review 1): `origin/main` there restored a local shadow's blob, not the base's.
                    # It restores the plans that left `done` and nothing else: a FAIL that names no plan (a
                    # bad re-key map) has none to restore, and its `path` is an initiative's whole folder
                    # (or a map the base never held), so it hands out no command.
                    **(
                        {"remedy": f"git checkout {effective_base} -- {' '.join(item['plans'])}"}
                        if item.get("plans")
                        else {}
                    ),
                },
            )
        )
    return tuple(findings)


# --- gather_direction (Story 15.2 / marshal FR-137, FR-138) ---------------
#
# Standalone check: the plans' statuses vs. git merge history, WITH DIRECTION.
# Never reads a Tier-3 file (FR-138). Independence:
# never imports ``pyforge.marshal`` — merge-subject patterns are restated
# here so Doctor keeps judging Marshal without Marshal's own code. Story
# 27.1 adds the templated-merge-subject shape, station-scoped via each
# project's own tracked ``marshal-policy.toml`` (read as TOML by
# ``_project_merge_subject_template``, never through ``pyforge.marshal``).

_GITHUB_MERGE_SUBJECT_RE = re.compile(r"^Merge pull request #\d+ from \S+?/(?P<branch>\S+)$")
_BMADLOOP_MERGE_SUBJECT_RE = re.compile(r"^Merge bmad-loop/\S+/(?P<key_slug>\S+) into (?P<target>\S+) \(bmad-loop\)$")
_STORY_ID_RE = re.compile(r"^(\d+)-(\d+[a-z]?)(?:-.*)?$")
_STORY_DOT_RE = re.compile(r"^(\d+)\.(\d+[a-z]?)$")

DIRECTION_LANDED_UNPROMOTED = "landed-but-unpromoted"
DIRECTION_DONE_UNMERGED = "done-but-unmerged"


def _story_id(token: str) -> str | None:
    """Normalize a ledger key or merge-segment to ``<epic>-<seq>``."""
    token = token.strip()
    m = _STORY_ID_RE.match(token)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    m = _STORY_DOT_RE.match(token)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    return None


def _merged_ids_for_project(
    target: Path,
    commits: list[tuple[str, str]],
    project_slug: str,
    *,
    diff_cache: DiffCache,
    unreadable_diff_shas: list[str] | None = None,
    named_by: dict[str, set[str]] | None = None,
    listed: Sequence[store.EntryTicket] | None = None,
) -> set[str]:
    """Story ids durably named in ``commits`` for ``project_slug``.

    ``named_by``, when given, records which commit shas named each id (Story 27.6:
    the rekey translation is per naming commit, dated against each map).

    Covers GitHub PR-merge, bmad-loop native, and templated merge subjects.
    The first two are scoped to the station short name / ``loop/<slug>``
    target. The templated shape is attempted unconditionally: since
    ``merge_subject_template`` is ``{slug}``-scoped fleet-wide by default
    (Story 50.4), ``parse_templated_merge_subject`` self-scopes internally —
    a subject rendered by ``project_slug``'s own template parses, and a
    sibling's subject rendered from a DIFFERENT slug's template segment
    (even one that resolves to the textually identical default template)
    refuses. ``Merge pyforge-atlas/13-5 into main`` counts for atlas; a
    sibling's own ``Merge pyforge-herald/13-5 into main`` does not, even
    though both projects share the same unset-override template string.

    Before Story 50.4, this templated shape was DELIBERATELY skipped
    whenever a project's resolved template equalled the (then station-blind)
    repo default, to avoid the live 2026-09-18 incident where wiring it in
    unconditionally turned 3 findings into 306 fleet-wide, because most
    stations shared the identical, contentless template and any one of them
    could match any other's subject. Story 50.4's slug-scoping is what
    removes that ambiguity at the source, so the guard that used to carry it
    is gone — see MARSHL-CAP-247.

    Story 27.5 (CAP-80 amended): once the scoped template, GitHub PR-merge,
    and bmad-loop shapes above all miss, the bare legacy form
    (``Merge {key} into main``, no station token -- which can never match a
    ``{slug}`` template) is tried once more — attributed to ``project_slug``
    only when ``sha``'s first-parent diff touches this station's own paths
    AND this station's own tracked ledger already knows the extracted key
    (``bare_merge.attribute_bare_merge``, shared verbatim with
    ``sources/marshal.py``'s ``_keys_from_merge_subjects``/``_keys_from_
    main_commits``). Replaces Story 27.3's reverted ledger-membership-alone
    gate, which reopened the cross-station collision whenever two stations
    share a numeric key — the common case under one shared grammar. A
    sibling's own bare-form merge touches only the SIBLING's paths, so it
    still attributes to nothing here.
    """
    station = project_slug.removeprefix("pyforge-")
    template = _project_merge_subject_template(target, project_slug)
    known_keys = known_story_keys(target, project_slug, listed)
    out: set[str] = set()

    def _record(sid: str, sha: str) -> None:
        out.add(sid)
        if named_by is not None:
            named_by.setdefault(sid, set()).add(sha)

    for sha, subject in commits:
        templated = parse_templated_merge_subject(subject, template, project_slug)
        if templated is not None:
            _record(templated.hyphen_form(), sha)
            continue
        gh = _GITHUB_MERGE_SUBJECT_RE.match(subject)
        if gh is not None:
            branch = gh.group("branch")
            if station and branch.startswith(f"{station}/"):
                segment = branch.rsplit("/", 1)[-1]
                sid = _story_id(segment)
                if sid:
                    _record(sid, sha)
            continue
        bl = _BMADLOOP_MERGE_SUBJECT_RE.match(subject)
        if bl is not None and bl.group("target") == f"loop/{project_slug}":
            sid = _story_id(bl.group("key_slug"))
            if sid:
                _record(sid, sha)
            continue
        attribution = attribute_bare_merge(
            subject,
            sha,
            target=target,
            project_slug=project_slug,
            known_keys=known_keys,
            cache=diff_cache,
        )
        if attribution.key is not None:
            _record(attribution.key.hyphen_form(), sha)
        elif attribution.diff_unreadable_sha is not None and unreadable_diff_shas is not None:
            unreadable_diff_shas.append(attribution.diff_unreadable_sha)
    return out


def _base_done_ids(base_plans: dict[str, tuple[str, str]] | None) -> set[str] | None:
    """Story ids whose plan already reads ``done`` **as committed at ``base_ref``** — or ``None`` when the
    initiative holds no plan there (doctor Story 83.5: the plans at ``base_ref`` stand where the ledger at
    ``base_ref`` stood).

    This is the authoritative answer to "did this key's promotion land?",
    and it is why ``done-but-unmerged`` is no longer decided by merge-subject
    naming alone. A merge subject only names a story when the branch happened
    to be shaped ``<station>/<epic>-<seq>-…``; the fleet also lands work in
    batched ``chore/``, ``docs/``, ``dispatch/`` and ``maintenance/`` PRs
    whose subjects carry no story key at all. Judged on subjects alone, every
    key promoted by such a PR reads as never-merged: the check reported **383
    of 724 done stories** that way, all of them false, while the ledger at
    ``main`` said ``done`` for all 917 of them.

    ``None`` (no plan at ``base_ref``) is deliberately distinct from an empty set (plans there, none done): an
    initiative added on this branch has no base evidence either way, so the caller falls back to merge subjects
    rather than accusing every key in it.
    """
    if base_plans is None:
        return None
    out: set[str] = set()
    for key, (status, _plan) in base_plans.items():
        sid = _story_id(key)
        if sid is not None and status in TERMINAL:
            out.add(sid)
    return out


@dataclass(frozen=True)
class _DatedSidMap:
    """One re-key map at the ``<epic>-<seq>`` grain, with the committer time of
    the commit that added it at the ref (``None`` when git cannot say)."""

    path: str
    arrived: int | None
    mapping: dict[str, str]


def _map_arrival(target: Path, rev: str, path: str) -> int | None:
    """Committer time of the oldest commit that added ``path`` on ``rev``'s
    first-parent line, following renames, or ``None`` when git cannot say.
    ``None`` keeps the map for every merge; an earlier side-branch time would
    narrow it."""
    out = _git(target, "log", "--first-parent", "--follow", "--diff-filter=A", "--format=%ct", rev, "--", path)
    stamps = [token for token in (out or "").split() if token.isdigit()]
    return int(stamps[-1]) if stamps else None


def _translate_sid(sid: str, when: int | None, maps: Sequence[_DatedSidMap]) -> str:
    """``sid`` as the current ledger names it: each map, in arrival order,
    renames it once, and only when the naming commit predates that map. An
    unknown time on either side keeps the map (Story 27.2's translation)."""
    for dated in maps:
        if dated.arrived is None or when is None or when < dated.arrived:
            sid = dated.mapping.get(sid, sid)
    return sid


def _rekey_sid_maps(target: Path, rev: str) -> tuple[dict[str, list[_DatedSidMap]], list[Finding]]:
    """Per-project re-key maps tracked at ``rev``, each ``{old_story_id:
    new_story_id}`` with its arrival time, in arrival order (Story 27.2 /
    spec-27-2-ledger-direction-reads-the-stations-rekey-map; dated by Story 27.6).

    Story 27.6: a map renames only the merges that predate it, one hop per map.
    Applying every map to every merge read atlas's new Story 25.2 (landed
    2026-10-05) as the old 25-2 its 2026-09-17 fold re-keyed to 24-2, and walking
    entries to a fixed point carried a shift map's ``13-1 -> 12-1`` on through
    ``12-1 -> 11-1``.

    ``gather_direction`` compares at the ``<epic>-<seq>`` grain (``_story_id``
    ), never the full ledger key — a templated merge subject's ``{key}``
    placeholder captures no slug at all (see
    ``pyforge.core.landing_evidence.parse_templated_merge_subject``), so this
    reduces each map line's OLD and NEW side to that same grain rather than
    matching full keys. This is what lets a merge that names a station's OLD
    number (e.g. atlas's ``13-5`` before ``rekey-2026-09-17.md`` renumbered it
    to ``12-5``) still resolve to the CURRENT ledger's key before the
    landed-vs-done comparison, instead of reading as a phantom
    ``landed-but-unpromoted`` row forever.

    Reuses ``_rekey_paths``/``parse_rekey`` — the same discovery and grammar
    ``gather()`` already has — rather than re-implementing either. Unlike
    ``gather()``'s own ``_new_rekey_maps``, there is no base/head range here
    (``gather_direction`` has only one ref): every map CURRENTLY tracked at
    ``rev`` is in scope, not merely one freshly shipped by a range.

    An unreadable or malformed map degrades to a WARN ``Finding`` naming the
    file — never a silent pass, never a crash — under one check name,
    ``rekey-map-unreadable``, covering both "the blob would not read" and
    "the blob read but its grammar is broken." ``gather()``'s sibling
    reports the malformed case as a FAIL instead; here there is no landed
    range to hold accountable for it, only a degraded input to a comparison
    that has other evidence (a merge subject, or the base-ref ledger) to
    fall back on.
    """
    maps: dict[str, list[_DatedSidMap]] = {}
    problems: list[Finding] = []
    # Doctor Story 83.5: the entries are read from the working tree, so a map the head holds and ``rev`` does not
    # (a fold not yet merged, or every map while ``rev`` predates the planning store) is read at ``HEAD`` too.
    at_rev = [(rev, project, path) for project, path in _rekey_paths(target, rev)]
    seen = {path for _rev, _project, path in at_rev}
    at_head = [("HEAD", project, path) for project, path in _rekey_paths(target, "HEAD") if path not in seen]
    for where, project, path in (*at_rev, *at_head):
        text = _git(target, "show", f"{where}:{path}")
        if text is None:
            problems.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="rekey-map-unreadable",
                    status=DoctorStatus.WARN,
                    message=(
                        f"{project}: re-key map {path} is tracked at {display_ref(where)} "
                        "but unreadable — landed-key translation for this "
                        "project may be incomplete"
                    ),
                    evidence={"project": project, "path": path},
                )
            )
            continue
        parsed: RekeyMap = parse_rekey(text)
        if not parsed.clean:
            bad = [f"line {no}: {txt.strip()!r}" for no, txt in parsed.malformed]
            bad += [f"line {no}: duplicate old key {old!r}" for no, old in parsed.duplicates]
            bad += [f"collision on new key {k!r}" for k in parsed.collisions]
            problems.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="rekey-map-unreadable",
                    status=DoctorStatus.WARN,
                    message=(
                        f"{project}: re-key map {path} has {len(bad)} "
                        f"unusable line(s): {'; '.join(bad[:5])} — "
                        "landed-key translation for this project may be "
                        "incomplete"
                    ),
                    evidence={"project": project, "path": path, "count": len(bad)},
                )
            )
        mapping: dict[str, str] = {}
        for old, new in parsed.mapping.items():
            old_sid = _story_id(old)
            new_sid = _story_id(new)
            if old_sid and new_sid:
                mapping[old_sid] = new_sid
        maps.setdefault(project, []).append(_DatedSidMap(path, _map_arrival(target, where, path), mapping))

    # A station can ship a SECOND rekey map that renumbers an already renumbered
    # sid (13-5 -> 12-5, then 12-5 -> 11-5). `_translate_sid` applies the maps in
    # this order, so a merge older than both still reaches the current key.
    for dated_maps in maps.values():
        dated_maps.sort(key=lambda dated: (dated.arrived is None, dated.arrived or 0, dated.path))
    return maps, problems


def gather_direction(target: Path, *, base_ref: str = MAIN) -> tuple[Finding, ...]:
    """Judge the plans' statuses vs. git merge-history drift WITH DIRECTION
    (Story 15.2 / FR-137 / FR-138; over plans since doctor Story 83.5).

    Per initiative that holds entries (each entry's status is its plan's, read through the store adapter):

    * ``landed-but-unpromoted`` — a story id appears in ``main``'s merge
      subjects for this station, under its ``ledger_key`` or its ticket ref, but its plan does not read ``done``
      (FAIL): the landing's plan mark failed (MRS-DISP-071) or has not run yet (an open plan-mark intent,
      MRS-DEPLOY-021). A plan that reads ``built`` is not ``done`` (ruling (aw)); one that reads ``dropped`` asks no
      landing evidence (ruling (af)).
    * ``done-but-unmerged`` — a plan that reads ``done`` is **not** ``done`` among
      the plans as committed at ``base_ref``, and no merge subject names it
      (WARN). The base-ref half is what makes this survivable: judged on
      merge subjects alone it fired on 383 of 724 done stories, every one of
      them landed by a batched PR whose subject named no story.

    Never opens a Tier-3 feed. Degrades
    to WARN when git is unavailable; OK when every plan agrees with git. A
    target with no planning store is one
    cannot-evaluate WARN (``evidence["unevaluable"] is True``), never an OK
    over nothing (DOCTOR-CAP-93, spec-pyforge-doctor:AD-15).

    Story 27.2: before the ``landed-but-unpromoted``/``done-but-unmerged``
    comparison, every merge-derived story id is translated through the
    station's own ``rekey-*.md`` map(s), if any (``_rekey_sid_maps``) — the
    same reader ``gather()`` already applies. Without it, a station that
    renumbered its stories (a fold PR) reads its own merges, which still
    name the pre-fold number, as ``landed-but-unpromoted`` forever. Story
    27.6: only merges committed before a map reached ``base_ref`` are
    translated by it, one hop per map, maps in arrival order.
    """
    if _git(target, "rev-parse", "--git-dir") is None:
        return (
            Finding(
                source=Source.LEDGER_DIRECTION,
                check="ledger-direction",
                status=DoctorStatus.WARN,
                message=(
                    f"git is unavailable or {target} is not a repository — ledger-vs-git direction cannot be checked"
                ),
                evidence={"target": str(target), UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    # Story 27.5: carries the sha alongside each subject (was subject-only
    # pre-27.5) -- the bare-form fallback in `_merged_ids_for_project` needs
    # it to run `git diff --name-only <sha>^1 <sha>`.
    # Story 31.1: `base_ref` defaults to `refs/heads/main` -- a tag named `main` would otherwise
    # stand in for the branch; findings name it as people read it.
    shown = display_ref(base_ref)
    commits_raw = _git(target, "log", "--format=%H%x00%ct%x00%s", base_ref)
    if commits_raw is None:
        return (
            Finding(
                source=Source.LEDGER_DIRECTION,
                check="ledger-direction",
                status=DoctorStatus.WARN,
                message=(f"cannot read {shown!r} commit subjects — ledger-vs-git direction cannot be checked"),
                evidence={"target": str(target), "base_ref": shown, UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )
    commits: list[tuple[str, str]] = []
    commit_time: dict[str, int] = {}
    for line in commits_raw.splitlines():
        if not line:
            continue
        sha, _, rest = line.partition("\0")
        stamp, _, subject = rest.partition("\0")
        if sha and subject:
            commits.append((sha, subject))
            if stamp.isdigit():
                commit_time[sha] = int(stamp)
    # Shared across every project audited below -- a given sha's touched
    # station paths do not depend on which project is asking (see
    # ``bare_merge.DiffCache``'s own docstring).
    diff_cache: DiffCache = {}

    rekey_maps, rekey_problems = _rekey_sid_maps(target, base_ref)
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        return (
            *rekey_problems,
            Finding(
                source=Source.LEDGER_DIRECTION,
                check="ledger-direction-unevaluable",
                status=DoctorStatus.WARN,
                message=f"no planning store found — ledger-vs-git direction cannot be evaluated here ({exc})",
                evidence={"audited": 0, UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )

    findings: list[Finding] = []
    audited = 0
    findings.extend(rekey_problems)
    folders = _initiative_paths(target)
    ids = epic_ids(target)
    base_plans = plan_statuses_at(target, base_ref, ids) or {}
    # The entries come without their files (no plan's frontmatter is parsed); a finding names its plan from one
    # working-tree grep, read only when a finding needs it.
    working: dict[str, dict[str, tuple[str, str]]] = {}

    def plan_of(initiative: str, entry: store.EntryTicket | None) -> str | None:
        if entry is None:
            return None
        if not working:
            working.update(plan_statuses_at(target, None, ids) or {})
        held = working.get(initiative, {})
        for key in (entry.ledger_key, f"{entry.epic.id}-{entry.id}"):
            if key and key in held:
                return held[key][1]
        return None

    for initiative in names:
        project = store.project_slug(initiative)
        try:
            listed = store.entries(target, initiative, joins=False)
        except store.StoreUnavailable as exc:
            findings.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="ledger-direction",
                    status=DoctorStatus.WARN,
                    message=(f"{project}: the planning store cannot be read ({exc}) — direction status unknown"),
                    evidence={"project": project, "path": folders.get(initiative, initiative)},
                )
            )
            continue
        if not listed:
            continue

        audited += 1
        settled_ids: set[str] = set()
        raw_by_id: dict[str, str] = {}
        entry_by_id: dict[str, store.EntryTicket] = {}
        # A done entry is landed when a merge or the plans at base_ref name it under any of its ids: its Story key's
        # or its ticket's (doctor Story 83.5).
        done_entries: list[tuple[str, frozenset[str]]] = []
        for entry in listed:
            sids = frozenset(sid for sid in (_story_id(t) for t in (entry.ledger_key, entry.ref) if t) if sid)
            if entry.status in TERMINAL and sids:
                done_entries.append((min(sids, key=lambda sid: (sid != _story_id(entry.ledger_key or ""), sid)), sids))
            for token in (entry.ledger_key, entry.ref):
                sid = _story_id(token) if token else None
                if sid is None:
                    continue
                raw_by_id.setdefault(sid, entry.ledger_key or entry.ref)
                entry_by_id.setdefault(sid, entry)
                if entry.status in TERMINAL or entry.status == _DROPPED:
                    settled_ids.add(sid)

        unreadable_diff_shas: list[str] = []
        named_by: dict[str, set[str]] = {}
        merged_ids = _merged_ids_for_project(
            target,
            commits,
            project,
            diff_cache=diff_cache,
            unreadable_diff_shas=unreadable_diff_shas,
            named_by=named_by,
            listed=listed,
        )
        for sha in sorted(set(unreadable_diff_shas)):
            # Story 27.5: the bare-form fallback's `git diff` failed for
            # this sha -- "cannot evaluate", never a silent non-match and
            # never a crash. Named individually (project + sha), mirroring
            # this function's existing per-item WARN Findings (e.g.
            # `ledger-unreadable`, `rekey-map-unreadable`) rather than
            # folded into a caveat string.
            findings.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="bare-merge-diff-unreadable",
                    status=DoctorStatus.WARN,
                    message=(
                        f"{project}: first-parent diff for {sha} could not "
                        "be read — a bare legacy-form merge subject naming "
                        "a key this project's ledger knows could not be "
                        "attributed"
                    ),
                    evidence={"project": project, "sha": sha},
                )
            )
        # Story 27.2: a merge subject names the OLD story id when the
        # station has since renumbered (a fold PR's rekey-*.md). Translate
        # through the station's own map before comparing, so a merge that
        # still names the pre-fold number resolves to what the CURRENT
        # ledger actually calls it, instead of reading as a phantom
        # landed-but-unpromoted row forever. Story 27.6: only a merge older
        # than the map is renamed by it, so a NEW story that reuses an old
        # number keeps its own.
        dated_maps = rekey_maps.get(project)
        if dated_maps:
            merged_ids = {
                _translate_sid(sid, commit_time.get(sha), dated_maps)
                for sid in merged_ids
                for sha in named_by.get(sid) or {""}
            }

        for sid in sorted(merged_ids - settled_ids):
            # A merged key no ticket carries, or whose plan does not read done, is landed-but-unpromoted: the
            # landing's one write of `done` (marshal Story 139.6's plan mark) failed or has not run yet.
            entry = entry_by_id.get(sid)
            status = entry.status if entry is not None else None
            plan = plan_of(initiative, entry)
            findings.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="ledger-direction",
                    status=DoctorStatus.FAIL,
                    message=(
                        f"{project}/{raw_by_id.get(sid, sid)}: "
                        f"{DIRECTION_LANDED_UNPROMOTED} — merge history names this story, but "
                        + (f"its plan reads {status!r}, not done" if entry is not None else "no ticket carries it")
                        + ": the landing's plan mark failed (MRS-DISP-071) or has not run yet "
                        "(an open plan-mark intent, MRS-DEPLOY-021)"
                    ),
                    evidence={
                        "project": project,
                        "story_id": sid,
                        "key": raw_by_id.get(sid, sid),
                        "direction": DIRECTION_LANDED_UNPROMOTED,
                        "plan_status": status,
                        "plan": plan,
                        "path": plan or folders.get(initiative, initiative),
                    },
                )
            )

        # A key counts as landed on either evidence: its plan at base_ref
        # already says done, or a merge subject names it. The first is
        # authoritative and covers batched PRs; the second still catches a
        # story landed by a scoped PR whose plan mark has not been
        # published to base_ref yet.
        base_done = _base_done_ids(base_plans.get(initiative))
        landed_ids = merged_ids | (base_done or set())
        base_evidence = "absent-at-base" if base_done is None else "plans-at-base"

        for sid in sorted(first for first, sids in done_entries if not sids & landed_ids):
            entry = entry_by_id[sid]
            plan = plan_of(initiative, entry)
            findings.append(
                Finding(
                    source=Source.LEDGER_DIRECTION,
                    check="ledger-direction",
                    status=DoctorStatus.WARN,
                    message=(
                        f"{project}/{raw_by_id.get(sid, sid)}: "
                        f"{DIRECTION_DONE_UNMERGED} — its plan reads "
                        f"done, but no plan at {shown!r} does and "
                        "no scoped merge subject names it"
                    ),
                    evidence={
                        "project": project,
                        "story_id": sid,
                        "key": raw_by_id.get(sid, sid),
                        "direction": DIRECTION_DONE_UNMERGED,
                        "plan": plan,
                        "path": plan or folders.get(initiative, initiative),
                        "base_ref": shown,
                        "base_evidence": base_evidence,
                    },
                )
            )

    if findings:
        return tuple(findings)
    return (
        Finding(
            source=Source.LEDGER_DIRECTION,
            check="ledger-direction",
            status=DoctorStatus.OK,
            message=(f"tracked plans agree with {shown!r} merge history ({audited} initiative(s) audited)"),
            evidence={"audited": audited, "base_ref": shown},
        ),
    )
