"""The marshal-durability gather filter — Doctor's verdict on the Marshal's own row.

**Why this module exists, and why it is HERE rather than in ``pyforge.marshal``.**

Charter §6, ratified 2026-07-28: *"the Doctor holds the verdict on the Marshal's
conformance — the one station that would otherwise grade itself,"* and *"the Marshal
may not weaken, re-threshold or disable a check that judges the Marshal."*

On 2026-08-08 that clause stopped being abstract. A single ``sprint-ledger-sync`` run
destroyed **96 ``done`` markers across four stations** (herald 55, steward 19, doctor
14, scribe 8) by letting each station's stale, gitignored Tier-3 feed overwrite its
durable tracked twin. It printed success. Three guards were then built — a pre-write
refusal, ``--project`` blast-radius scoping, and a CI regression detector — and **all
three live in Marshal's own surface**. Marshal grading Marshal is precisely what §6
forbids.

**The independence rule, which is the entire point of this module:**

    This module reads the DURABLE ARTIFACTS — tracked ledgers and git history —
    and never imports ``pyforge.marshal``.

Contrast ``sources/warden.py``, which deliberately DOES import warden and wraps
warden's own ``--doctor`` self-check (AD-1). That is correct there: Doctor is relaying
an instrument's self-report about its own environment. It would be wrong here. A
durability verdict assembled from Marshal's own code would be Marshal's self-report
wearing Doctor's badge, and would fail exactly when Marshal's own machinery is what
broke — which is the only case that matters. Reading the artifacts directly means this
check keeps working when ``pyforge.marshal`` is absent, broken, or lying.

That independence is structural, not a policy anyone must remember: the check lives in
Doctor's package and depends on nothing Marshal ships, so a Marshal story physically
cannot re-threshold it. ``tests/unit/test_sources_marshal_independence.py`` pins it,
mirroring ``test_no_warden_import.py`` in the opposite direction.

**Degrades, never crashes** — the house rule for every Doctor source. A repo with no
ledgers, no git, or an unreadable tree yields a WARN Finding, never a traceback:
Doctor's whole purpose is to survive and report on a broken environment.

One known exception, recorded rather than quietly implied: ``gather``'s
WORKING-TREE read (``ledger.read_text``) catches ``OSError`` only, so a ledger
holding a non-UTF-8 byte on disk still raises ``UnicodeDecodeError``. Every git-side
read in this module is guarded (see ``_git``); this one line pre-dates Story 6.4 and
sits inside the shipped ``MARSHAL_DURABILITY`` check that 6.4's spec puts off-limits,
so the fix is recorded in ``deferred-work.md`` rather than taken here.
"""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Callable
from pathlib import Path

from pyforge.core.landing_evidence import (
    StoryKeyRef,
    classify_branch_name,
    classify_commit,
    parse_bmadloop_merge_subject,
    parse_github_pr_merge_subject,
    parse_recovery_commit_subject,
    parse_templated_merge_subject,
)
from pyforge.core.loop_home import loop_home_root
from pyforge.core.planning_store import PlanningStoreError

from ..bare_merge import DiffCache, attribute_bare_merge, known_story_keys
from ..cli_bridge import CliBridgeError, run_git
from ..models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from ..refs import MAIN
from ..rekey import load_rekey_maps, reverse_map
from . import store
from .feed_status import TERMINAL
from .ledger import epic_ids, plan_statuses_at

__all__ = ("gather", "gather_story_status")

#: Doctor Story 83.5 (DOCTOR-CAP-9 and DOCTOR-CAP-79): v7 has no sprint ledger and no Tier-3 feed of statuses.
#: ``gather`` compares each plan's status in the working tree with ``HEAD``'s, and ``gather_story_status`` audits
#: every entry whose plan reads ``done``. Both reach the plans through the store adapter (``sources/store.py``).
#: ``built`` is its own count, never a completion (operator ruling 2026-12-07 (aw)); ``dropped`` is terminal and
#: asks no landing evidence (ruling (af)).
_BUILT = "built"

# --- gather_story_status (Story 6.4, FR-15) -------------------------------
#
# Ported from scripts/story_status_check.py -- see that script's own module
# docstring for the full false-green defect and the three-route evidence
# rationale ("git is the sole authority for repository facts; the journal
# owns process facts"). Independence: `_harness_tasks` reads ONLY host
# filesystem state under `loop_root` (plain pathlib/json, never Marshal's
# code) and the two git calls below route through this module's own `_git`
# wrapper -- no second subprocess pathway.

NOT_LANDED = frozenset({"deferred", "escalated", "abandoned"})
# Same story-id prefix rule as ``sources/ledger.py`` (Story 41.2 / DW-FU-6-4-9).
_ID_PREFIX_RE = re.compile(r"^(?:\d+-\d+[a-z]?|[a-z]+\d+)-")
# Repo-default template (Story 50.4), shared with
# ``pyforge.core.landing_evidence`` conformance. Carries a ``{slug}`` token,
# so ``parse_templated_merge_subject`` self-scopes a subject rendered from it
# to the project that rendered it -- ``_project_merge_subject_template``
# below is the per-project override this module reads FIRST (Story 27.1);
# this constant is only the fallback for a project whose policy declares
# none.
_MERGE_SUBJECT_TEMPLATE = "Merge {slug}/{key} into main"
_TITLE_SLUG_RE = re.compile(r"[^a-z0-9]+")
_FEED_KEY_RE = re.compile(r"^(\d+)-(\d+)([a-z])?-")


def _project_merge_subject_template(target: Path, project_slug: str) -> str:
    """``project_slug``'s own ``merge_subject_template``, read directly from
    its tracked ``marshal-policy.toml`` as TOML -- never through
    ``pyforge.marshal`` (this module's independence rule, see the module
    docstring). Degrades to the repo default when the policy file is
    absent, unreadable, not valid TOML, or does not declare the key --
    "degrades, never crashes," and Story 27.1's own "policy declares no
    template -> default honoured" row. Duplicated in
    ``sources/ledger.py`` rather than shared via a cross-import, mirroring
    this module's own ``_git`` precedent of small,
    per-file self-contained helpers over sibling-module coupling.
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


# GitHub PR-merge subject shape retained only to extract the ``branch`` token
# for ``land/<station>-<epic>-<seq>`` / ``bmad-loop/<run>/<key>`` recovery
# landings whose merge commit subject does not carry a station-prefixed
# branch segment -- ``pyforge.core.landing_evidence.parse_github_pr_merge_
# subject`` handles the ordinary ``<station>/<key>-<desc>``/``dispatch/
# <project_slug>/<key>`` case inside the shared grammar; this module cannot
# import that private regex (module independence rule, see this file's own
# docstring), so it is duplicated here exactly as ``pyforge.marshal.core.
# promotion._classify_merge_subject`` already does for the identical reason
# (verified live 2026-08-28: doctor's story-status Routes 2/3 were missing
# this fallback entirely, producing a false-positive FAIL finding for every one of 25
# genuinely-landed stories audited that session -- marshal's own port of
# the same grammar already had it).
_GITHUB_MERGE_SUBJECT_RE = re.compile(r"^Merge pull request #\d+ from \S+?/(?P<branch>\S+)$")


def _feed_key_to_ref(key: str) -> StoryKeyRef | None:
    if not _ID_PREFIX_RE.match(key):
        return None
    match = _FEED_KEY_RE.match(key)
    if match is None:
        return None
    return StoryKeyRef(
        epic=int(match.group(1)),
        seq=int(match.group(2)),
        suffix=match.group(3) or "",
    )


_ALIAS_ID_RE = re.compile(r"^([a-z]+\d+)-")


def _alias_story_id(key: str) -> str | None:
    """The ``a1`` of a legacy alias-form key (``a1-scaffold-the-kedro``), else ``None``.

    Same prefix rule as ``sources/ledger.py``'s ``_ID_PREFIX_RE`` (Story 41.2 /
    DW-FU-6-4-9): a key the numeric ``StoryKeyRef`` grammar cannot spell is still a
    story id, so Route 3 evaluates it by this token instead of skipping it."""
    match = _ALIAS_ID_RE.match(key)
    return match.group(1) if match else None


def _loose_alias_match(
    subjects: tuple[tuple[str, str], ...] | list[tuple[str, str]],
    *,
    station: str,
    alias_id: str,
) -> bool:
    """Does any subject name this station AND the alias id as their own tokens?

    The alias twin of ``_loose_subject_key_match``: the same last-resort,
    advisory-only co-occurrence test, with the legacy id (``a1``) standing where
    the numeric ``<epic>.<seq>`` pair would."""
    station_re = re.compile(rf"\b{re.escape(station)}\b", re.IGNORECASE)
    alias_re = re.compile(rf"(?<![0-9A-Za-z]){re.escape(alias_id)}(?![0-9A-Za-z])", re.IGNORECASE)
    return any(station_re.search(subject) and alias_re.search(subject) for _sha, subject in subjects)


def _entry_key(entry: store.EntryTicket) -> str:
    """The key a ``done`` entry is audited under (doctor Story 83.5): its ``v6_key``, the key its harness record, its
    merge subject and a fold's re-key map name, else ``<epic>-<id>-<title slug>``, the v6 key's shape."""
    if entry.v6_key:
        return entry.v6_key
    slug = _TITLE_SLUG_RE.sub("-", str(entry.table.get("title", "")).lower()).strip("-") or "story"
    return f"{entry.epic.id}-{entry.id}-{slug}"


def _loose_subject_key_match(
    subjects: tuple[tuple[str, str], ...] | list[tuple[str, str]],
    *,
    station: str,
    key_ref: StoryKeyRef,
) -> bool:
    """Best-effort, LAST-RESORT landing check: does any commit subject
    mention this station AND this exact numeric key together, in any
    phrasing at all?

    The strict grammar (`_keys_from_merge_subjects`/`_keys_from_main_
    commits`) requires an anchored shape; real hand-authored landing
    commits vary far more than any fixed set of regexes can enumerate
    (``"<station>: promote story <e>.<s> to done..."``,
    ``"<station>: reconcile ... for Story <e>.<s>, ..."``,
    ``"land <station> <e>.<s>+<e2>.<s2> (N stories): ..."``, etc. -- all
    confirmed live 2026-08-28 as real landing commits for stories this
    detector still flagged after the branch-name fallback above). This
    route is deliberately loose (no anchor, no leading-token requirement)
    but still requires BOTH the station name and the EXACT epic.seq pair
    as their own tokens (never a digit substring of a longer number) --
    scoped ONLY to this advisory detector (never wired into
    ``pyforge.core.landing_evidence``, so it cannot loosen any
    safety-critical marshal gating decision that shares the strict
    grammar)."""
    station_re = re.compile(rf"\b{re.escape(station)}\b", re.IGNORECASE)
    epic, seq, suffix = key_ref.epic, key_ref.seq, key_ref.suffix
    # A trailing-letter guard, not just the digit one: without it, a bare
    # "11.1" in a commit subject would equally satisfy a search for the
    # SUFFIXED sibling key "11-1a" (split-story convention, StoryKeyRef.
    # suffix), and a search for plain "11-1" would equally accept a subject
    # that actually names "11.1a" -- two genuinely different stories.
    key_re = re.compile(rf"(?<!\d){epic}[.\-]{seq}{re.escape(suffix)}(?![\da-zA-Z])")
    for item in subjects:
        subject = item[1] if isinstance(item, tuple) else item
        if station_re.search(subject) and key_re.search(subject):
            return True
    return False


def _branch_name_fallback_key(subject: str, project_slug: str) -> StoryKeyRef | None:
    """A GitHub PR merge subject whose branch is ``land/<station>-<epic>-<seq>``
    or a bare ``bmad-loop/<run>/<key>`` -- shapes ``parse_github_pr_merge_
    subject`` does not recognize (it scopes on ``<station>/``/``dispatch/
    <project_slug>/`` branch prefixes only). Mirrors ``pyforge.marshal.core.
    promotion._classify_merge_subject``'s own fallback."""
    match = _GITHUB_MERGE_SUBJECT_RE.match(subject)
    if match is None:
        return None
    branch_match = classify_branch_name(match.group("branch"), project_slug=project_slug)
    return branch_match.key if branch_match is not None else None


def _keys_from_merge_subjects(
    target: Path,
    commits: tuple[tuple[str, str], ...],
    *,
    project_slug: str,
    diff_cache: DiffCache,
    unreadable_diff_shas: list[tuple[str, str]] | None = None,
) -> frozenset[StoryKeyRef]:
    """Merge-shaped subjects on any ref (route 2) -- excludes story-direct.

    The templated shape (tried first) uses ``project_slug``'s own override
    when its policy declares one (Story 27.1), else the ``{slug}``-scoped
    repo default (Story 50.4) -- either way ``parse_templated_merge_subject``
    self-scopes the read to ``project_slug``, so a sibling station's landing
    rendered from the textually identical default template still refuses.

    Story 27.5 (CAP-80 amended): once every scoped shape above misses, the
    pyforge-marshal:AD-24 bare legacy form (``Merge {key} into main``) is tried once more --
    attributed to ``project_slug`` only when ``sha``'s first-parent diff
    touches this station's own paths AND this station's own tracked ledger
    already knows the extracted key (``bare_merge.attribute_bare_merge``,
    shared verbatim with ``sources/ledger.py::_merged_ids_for_project``).
    Replaces Story 27.3's reverted ledger-membership-alone gate, which
    reopened the cross-station collision whenever two stations share a
    numeric key -- the common case under one shared grammar.

    Before Story 50.4 the repo default was the bare, station-blind
    ``Merge {key} into main``, so a project with NO override of its own had
    the templated parser skipped entirely (trying it against that default
    matched every OTHER station's bare-form merge too -- this module's own
    pre-27.5 defect: unconditional and unscoped). The ``{slug}`` default
    removes that ambiguity at the source, so the parser now runs for every
    project; a bare legacy subject can never match a ``{slug}`` template and
    so always reaches the corroborated fallback below. ``commits`` therefore
    carries the sha alongside each subject (routed from ``git log
    --format=%H%x00%s``), unlike this function's pre-27.5 subject-only
    shape.
    """
    template = _project_merge_subject_template(target, project_slug)
    known_keys = known_story_keys(target, project_slug)
    keys: set[StoryKeyRef] = set()
    for sha, subject in commits:
        parsers: list[Callable[[str], StoryKeyRef | None]] = []
        parsers.append(lambda s: parse_templated_merge_subject(s, template, project_slug))
        parsers.extend(
            (
                lambda s: parse_github_pr_merge_subject(s, project_slug),
                lambda s: parse_bmadloop_merge_subject(s, project_slug),
                lambda s: parse_recovery_commit_subject(s, project_slug),
                lambda s: _branch_name_fallback_key(s, project_slug),
            )
        )
        for parser in parsers:
            key = parser(subject)
            if key is not None:
                keys.add(key)
                break
        else:
            attribution = attribute_bare_merge(
                subject,
                sha,
                target=target,
                project_slug=project_slug,
                known_keys=known_keys,
                cache=diff_cache,
            )
            if attribution.key is not None:
                keys.add(attribution.key)
            elif attribution.diff_unreadable_sha is not None and unreadable_diff_shas is not None:
                unreadable_diff_shas.append((project_slug, attribution.diff_unreadable_sha))
    return frozenset(keys)


def _keys_from_main_commits(
    target: Path,
    commits: list[tuple[str, str]],
    *,
    project_slug: str,
    diff_cache: DiffCache,
    unreadable_diff_shas: list[tuple[str, str]] | None = None,
) -> frozenset[StoryKeyRef]:
    template = _project_merge_subject_template(target, project_slug)
    known_keys = known_story_keys(target, project_slug)
    keys: set[StoryKeyRef] = set()
    for sha, subject in commits:
        match = classify_commit(
            sha,
            subject,
            template=template,
            project_slug=project_slug,
        )
        # Every shape `classify_commit` recognizes is trusted unconditionally:
        # the templated shape is self-scoped by `{slug}` (Story 50.4), so a
        # project with no override of its own can no longer match a sibling's
        # subject through the repo default it was handed (the pre-50.4 guard
        # that lived here -- see `_keys_from_merge_subjects`'s own docstring).
        if match is not None:
            keys.add(match.key)
            continue
        fallback = _branch_name_fallback_key(subject, project_slug)
        if fallback is not None:
            keys.add(fallback)
            continue
        # Story 27.5 (CAP-80 amended): same corroborated bare-form fallback
        # as `_keys_from_merge_subjects` above, tried once the strict
        # grammar and the branch-name fallback both miss -- see that
        # function's own docstring for the full rationale.
        attribution = attribute_bare_merge(
            subject,
            sha,
            target=target,
            project_slug=project_slug,
            known_keys=known_keys,
            cache=diff_cache,
        )
        if attribution.key is not None:
            keys.add(attribution.key)
        elif attribution.diff_unreadable_sha is not None and unreadable_diff_shas is not None:
            unreadable_diff_shas.append((project_slug, attribution.diff_unreadable_sha))
    return frozenset(keys)


def _git(target: Path, *args: str, timeout: float | None = None) -> str | None:
    """``git`` stdout, or None on any failure.

    Routes through ``cli_bridge.run_git`` — AD-5 makes that module the SOLE
    subprocess site in the package, enforced by
    ``tests/meta/test_cli_bridge_sole_subprocess.py``. The first cut of this module
    called ``subprocess`` directly and that meta-test caught it.

    ``timeout=None`` means "whatever ``run_git``'s own default is" -- the kwarg is
    genuinely not forwarded in that case, rather than restating the default as a
    literal here (which would silently pin the old value if ``run_git``'s default
    ever moved). ``gather_story_status``'s ``git log`` calls pass ``timeout=60.0``
    to match ``scripts/story_status_check.py``'s own ``sh()`` helper exactly;
    every other call site in this module is unaffected.

    Never raises: a missing binary, a non-repo target and a failed command are all
    "cannot evaluate", which this module reports as a WARN Finding rather than
    crashing on — the house rule for every Doctor source. ``UnicodeDecodeError``
    is caught alongside ``CliBridgeError`` because ``run_git`` decodes with
    ``text=True`` and catches only ``TimeoutExpired``/``OSError``, so non-UTF-8
    git output would otherwise raise straight out of the gather (see
    ``sources/ledger.py``'s own ``_git`` for the verified repro; the shared fix
    in ``cli_bridge`` stays recorded in ``deferred-work.md``).
    """
    kwargs = {} if timeout is None else {"timeout": timeout}
    try:
        return run_git(target, list(args), **kwargs)
    except CliBridgeError, UnicodeDecodeError:
        return None


def _parse_sha_subject_lines(raw: str) -> list[tuple[str, str]]:
    """``git log --format=%H%x00%s`` stdout -> ``(sha, subject)`` pairs.

    Shared by both Route 2's (``--all``) and Route 3's (``main``) fetches --
    identical NUL-delimited shape, so the split logic lives once.
    """
    out: list[tuple[str, str]] = []
    for line in raw.splitlines():
        if not line:
            continue
        sha, _, subject = line.partition("\0")
        if sha and subject:
            out.append((sha, subject))
    return out


def gather(target: Path) -> tuple[Finding, ...]:
    """Judge the Marshal's durability guarantees from the durable record alone.

    Two questions, both answered without asking Marshal (doctor Story 83.5: over the plans, not a sprint ledger):

    1. **Does the tracked record still hold every completion it once held?**
       Compares each plan's committed status (``HEAD``) with its working-tree status, one ``git grep`` each. A
       story that finished must not un-finish; the only sanctioned way is an explicit commit that says so, which
       this reports rather than silently accepts. A ``built`` plan is not finished (ruling (aw)): ``done`` to
       ``built`` is a regression, and the OK row counts ``built`` plans on their own, never among completions.
    2. **Is the durable record present at all?** An initiative whose plans are on disk but none committed has no
       durable completions — CI cannot see them, and a clone cannot either.
    """
    findings: list[Finding] = []
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        names = ()
        reason = str(exc)
    else:
        reason = "no initiative holds a plan"

    if _git(target, "rev-parse", "--git-dir") is None:
        return (
            Finding(
                source=Source.MARSHAL_DURABILITY,
                check="marshal-durability-git",
                status=DoctorStatus.WARN,
                message=(
                    f"git is unavailable or {target} is not a repository — "
                    f"regression of the plans' statuses cannot be evaluated"
                ),
                evidence={"target": str(target), "ledgers": len(names)},
            ),
        )

    ids = epic_ids(target)
    working = plan_statuses_at(target, None, ids) if names else {}
    committed = plan_statuses_at(target, "HEAD", ids) if names else {}
    if working is None or committed is None:
        return (
            Finding(
                source=Source.MARSHAL_DURABILITY,
                check="ledger-unreadable",
                status=DoctorStatus.WARN,
                message=(
                    f"git grep could not read the plans of {target} (git failed, or a plan's frontmatter is not "
                    "UTF-8) — regression cannot be evaluated"
                ),
                evidence={"target": str(target), "ledgers": len(names)},
            ),
        )
    held = sorted(name for name in names if working.get(name) or committed.get(name))
    if not held:
        return (
            Finding(
                source=Source.MARSHAL_DURABILITY,
                check="ledger-inventory",
                status=DoctorStatus.WARN,
                message=(
                    f"no plan found in the planning store ({reason}) "
                    f"— Marshal's durability guarantee cannot be evaluated here"
                ),
                evidence={"target": str(target), "ledgers": 0},
            ),
        )

    total_lost = 0
    completions = 0
    built = 0
    folders = {name: rel for rel, name in store.initiative_prefixes(target).items()}
    for name in held:
        project = store.project_slug(name)
        rel = folders.get(name, name)
        after = {key: status for key, (status, _plan) in working.get(name, {}).items()}
        completions += sum(1 for status in after.values() if status in TERMINAL)
        built += sum(1 for status in after.values() if status == _BUILT)
        if name not in committed:
            findings.append(
                Finding(
                    source=Source.MARSHAL_DURABILITY,
                    check="ledger-untracked",
                    status=DoctorStatus.WARN,
                    message=(
                        f"{project}: plans exist on disk but none is committed — "
                        f"CI and every fresh clone are blind to its completions"
                    ),
                    evidence={"project": project, "path": rel},
                )
            )
            continue
        before = {key: status for key, (status, _plan) in committed[name].items()}
        plans = {key: plan for key, (_status, plan) in committed[name].items()}
        lost = [(k, v) for k, v in sorted(before.items()) if v in TERMINAL and after.get(k) not in TERMINAL]
        if lost:
            total_lost += len(lost)
            findings.append(
                Finding(
                    source=Source.MARSHAL_DURABILITY,
                    check="marshal-durability-regression",
                    status=DoctorStatus.FAIL,
                    message=(
                        f"{project}: {len(lost)} plan(s) un-finished relative to the "
                        f"committed plans — a completion that was durable is not any more"
                    ),
                    evidence={
                        "project": project,
                        "path": rel,
                        "count": len(lost),
                        "keys": [k for k, _ in lost[:20]],
                        "remedy": "git checkout HEAD -- " + " ".join(plans[k] for k, _ in lost[:20]),
                    },
                )
            )

    if not findings:
        findings.append(
            Finding(
                source=Source.MARSHAL_DURABILITY,
                check="marshal-durability-regression",
                status=DoctorStatus.OK,
                message=(
                    f"the plans of {len(held)} initiative(s) hold every completion they held at HEAD — no story "
                    f"un-finished ({completions} completion(s); {built} built, not counted among them)"
                ),
                evidence={"ledgers": len(held), "regressed": 0, "completions": completions, "built": built},
            )
        )
    elif total_lost:
        findings.append(
            Finding(
                source=Source.MARSHAL_DURABILITY,
                check="marshal-durability-total",
                status=DoctorStatus.FAIL,
                message=(
                    f"{total_lost} completion(s) lost across "
                    f"{sum(1 for f in findings if f.check == 'marshal-durability-regression')} initiative(s)"
                ),
                evidence={"lost": total_lost, "ledgers": len(held)},
            )
        )
    return tuple(findings)


def _published_story_tasks(slug: str) -> dict[str, dict] | None:
    """Published-plane task records when reachable; None triggers filesystem fallback."""
    try:
        from pyforge.core.published_loop import fetch_story_tasks
    except ImportError:
        return None
    try:
        return fetch_story_tasks(slug)
    except Exception:  # noqa: BLE001 -- degrade to loop-home fallback
        return None


def _harness_tasks(
    loop_root: Path | None,
    slug: str,
    *,
    skipped: set[str] | None = None,
    unreadable: list[str] | None = None,
) -> dict[str, dict]:
    """Most-advanced run record per story key, across every run of a station.

    Two optional out-parameters record what was DROPPED, because a dropped
    record is indistinguishable downstream from "this story has no run record
    at all" -- the detector's SILENT branch -- so without them the
    corrupt-harness case (the exact state a broken loop run leaves behind)
    turns a potential false-green into a clean pass with nothing to show for
    it. They are separate because they support different claims:

    * ``skipped`` collects the story KEYS whose entry was malformed. The caller
      intersects it with the keys it actually audited, so the count it reports
      is precisely "audited stories whose record was unusable".
    * ``unreadable`` collects the ``state.json`` PATHS that could not be read or
      parsed at all -- a truncated file, the likeliest corruption a killed loop
      run leaves, has no keys to attribute, so it can only be counted as a
      file. Counting it nowhere was the gap: the whole-file branch was the one
      the counter was written for and the one it missed.

    Both are optional so the plain two-arg call keeps working unchanged.
    ``loop_root=None`` means the harness root could not be determined at all
    (see ``gather_story_status``) and yields no records rather than raising.

    'Most advanced' = prefer a record carrying a ``commit_sha``, since a
    later run can re-drive a story an earlier run deferred. Port of
    ``scripts/story_status_check.py``'s own ``harness_tasks`` -- reads ONLY
    host filesystem state (``pathlib``/``json``, no git, no subprocess), and
    a missing or corrupt ``state.json`` is silently skipped rather than
    raising, mirroring the script's own broad try/except-and-continue.
    """
    published = _published_story_tasks(slug)
    if published is not None:
        return published
    out: dict[str, dict] = {}
    if loop_root is None:
        return out
    home = loop_root / f"pyforge-{slug}"
    # CAP-4: loop-home FILE read -- story-status fallback when published plane is unreachable
    for state in sorted(home.glob(".bmad-loop/runs/*/state.json")):
        # Only the READ+PARSE is guarded by try/except: an unreadable file or
        # invalid JSON makes the whole record unusable, so that file is skipped
        # whole. A WARN Finding would misattribute a per-run read failure to the
        # story-status verdict itself, so this degrades silently instead
        # (mirrors the source script's own try/except-and-continue).
        try:
            payload = json.loads(state.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001 -- corrupt/unreadable run record
            if unreadable is not None:
                unreadable.append(str(state))
            continue

        # SHAPE guards are per-entry and OUTSIDE the try, deliberately. Folding
        # the loop into the try above looks equivalent but is not, twice over:
        # (a) `prev is None or task.get(...)` short-circuits on a key's FIRST
        # sighting, so a non-dict task value is stored without `.get` ever being
        # evaluated -- it then detonates in `gather_story_status`'s own
        # `task.get("commit_sha")` instead, where nothing catches it (the exact
        # AttributeError this guard exists to prevent); and (b) an exception
        # mid-iteration would discard every remaining entry in that file, so one
        # malformed record would silently un-audit its healthy neighbours. Both
        # violate this module's "degrades, never crashes" rule. `isinstance` is
        # the honest guard: skip exactly the malformed entry, keep the rest.
        tasks = payload.get("tasks") if isinstance(payload, dict) else None
        if not isinstance(tasks, dict):
            if unreadable is not None:
                unreadable.append(str(state))
            continue
        for key, task in tasks.items():
            if not isinstance(task, dict):
                if skipped is not None:
                    skipped.add(key)
                continue  # malformed entry -- skip it, keep its neighbours
            prev = out.get(key)
            if prev is None or (task.get("commit_sha") and not prev.get("commit_sha")):
                out[key] = task
    return out


def gather_story_status(target: Path, *, loop_root: Path | None = None) -> tuple[Finding, ...]:
    """Judge whether every story whose plan reads ``done`` is backed by real landing evidence -- the library form of
    ``scripts/story_status_check.py``'s own ``main()``, minus the print/exit
    CLI surface.

    A ``done`` story is confirmed landed if any of three routes holds: the
    harness recorded a ``commit_sha`` for it; a merge commit on any ref matches
    the shared landing-evidence grammar (FR-191 / Story 20.9); or a commit on
    ``main`` matches the same grammar (recovery subjects, story-direct commits,
    pre-convention allowlist, and the other sanctioned shapes). It is reported
    ONLY when none of those hold AND the harness positively says the story is
    ``deferred``/``escalated``/``abandoned`` -- a story with no run record at
    all (hand-implemented, pre-loop) stays silent, since absence of evidence
    is not evidence of absence.

    ``loop_root`` defaults to ``pyforge.core.loop_home.loop_home_root()`` (marshal
    Story 136.1), the root every loop-home reader resolves: ``BMAD_LOOP_HOME_ROOT``,
    else the home directory's loop homes. ``Path.home()`` itself RAISES
    ``RuntimeError`` when ``HOME`` is unset and the uid has no passwd entry
    (the ordinary rootless-container shape), which would escape this gather
    before any Finding could be built, so it degrades to "no harness records
    visible" instead. Doctor Story 83.5: the stories audited are the entries
    whose plan reads ``done`` (the Tier-3 feeds before it); a tree with no
    planning store returns one cannot-evaluate WARN
    (``story-status-unevaluable``, evidence ``{"audited": 0, "unevaluable":
    True}``) rather than crashing -- never an OK over nothing
    (DOCTOR-CAP-93, spec-pyforge-doctor:AD-15). That WARN
    supersedes the ``{"audited": 0}`` OK an earlier story spec's I/O matrix
    pinned for the no-feeds row (Story 56.4); the exit code stays 0.

    Feeds present but git unusable is the one case that must NOT fall through:
    two of the three evidence routes are git queries, so an ungathered answer
    would read as "no evidence found" and convict a genuinely-landed story.
    That case returns a single WARN instead — cannot-evaluate is never a FAIL.

    Premise note (2026-08-22, text-only — marshal Story 25.5): BMAD 6.11's
    build-auto finalize writes ``done`` only at TRUE finalize (post-review),
    no longer at dev completion, so the dev-marks-done window this detector
    was built to contain has shrunk on 6.11-era runs. It has not closed —
    pre-6.11 feeds, interrupted runs, and any non-finalize writer keep the
    premise live — so detector behavior and containment are unchanged.
    """
    if loop_root is None:
        try:
            # CAP-4: loop-home FILE read -- default harness root when published plane unavailable
            loop_root = loop_home_root()
        except RuntimeError:
            loop_root = None  # no resolvable home -- no harness records to read

    # Doctor Story 83.5: the subjects are the entries whose plan reads `done`, read through the store adapter;
    # a `built` plan is not done and a `dropped` one asks no landing evidence (rulings (aw) and (af)).
    feeds: list[tuple[str, list[str] | None]] = []
    reason = "the program holds no initiative folder"
    try:
        names = store.initiatives(target)
    except store.StoreUnavailable as exc:
        names = ()
        reason = str(exc)
    for name in names:
        try:
            listed = store.entries(target, name, joins=False)
        except store.StoreUnavailable:
            feeds.append((name, None))
            continue
        if listed:
            feeds.append((name, list(dict.fromkeys(_entry_key(e) for e in listed if e.status in TERMINAL))))
    if not feeds:
        # Story 56.4 (DOCTOR-CAP-93): no plan means no
        # subject -- one cannot-evaluate WARN, never a vacuous `audited=0` OK.
        return (
            Finding(
                source=Source.STORY_STATUS,
                check="story-status-unevaluable",
                status=DoctorStatus.WARN,
                message=(
                    "no planning store with a ticket here "
                    f"({reason if not names else 'no initiative holds an entry'}) — "
                    "landing evidence cannot be evaluated"
                ),
                evidence={"audited": 0, UNEVALUABLE_EVIDENCE_KEY: True},
            ),
        )
    # Story 25.3 (CHNSTN-CAP-3(g)): a station fold
    # renumbers every story key and ships planning-artifacts/rekey-<date>.md.
    # Landing evidence (harness record, merge subject, main commit) was
    # written under the OLD spelling, so a renumbered `done` story is
    # confirmed by evidence under any earlier spelling the maps record.
    # Tracked maps are durable provenance: read every one, always.
    rekey_maps = load_rekey_maps(target)

    # Two of the three landing-evidence routes are git queries. With git absent
    # or `target` not a repository, both fail closed -- and a story would fall
    # through to the `phase in NOT_LANDED` test and be ACCUSED of being a false
    # green on the strength of evidence that was never actually gathered. That
    # is the one outcome this detector must never produce, so "cannot evaluate"
    # is reported as WARN instead, mirroring the probe `gather()` above already
    # runs for exactly the same reason. Feeds exist here: the no-feeds case
    # already returned its one cannot-evaluate WARN above.
    if _git(target, "rev-parse", "--git-dir") is None:
        return (
            Finding(
                source=Source.STORY_STATUS,
                check="story-status",
                status=DoctorStatus.WARN,
                message=(
                    f"{len(feeds)} initiative(s) hold tickets but git is unavailable "
                    f"or {target} is not a repository — landing evidence cannot "
                    f"be checked"
                ),
                evidence={"target": str(target), "feeds": len(feeds), "audited": 0},
            ),
        )

    # Routes 2 and 3 ask git questions whose answers are identical for every
    # key in every feed. Computed once, lazily -- a full history walk per
    # candidate key would be O(keys x history) shell-outs against Doctor's
    # NFR-4 wall-clock budget.
    all_ref_commits: tuple[tuple[str, str], ...] | None = None
    all_ref_subjects_unavailable = False
    main_commits: list[tuple[str, str]] | None = None
    main_commits_unavailable = False
    # Story 27.5: the bare-form fallback's `git diff` per merge sha, shared
    # across EVERY key/route this run audits (a given sha's touched station
    # paths do not depend on which key or project is asking) -- see
    # ``bare_merge.DiffCache``'s own docstring.
    diff_cache: DiffCache = {}
    # (project_slug, sha) pairs -- carries the project so the standalone WARN
    # Finding below can name it, mirroring ``sources/ledger.py``'s own
    # per-sha WARN Finding shape.
    unreadable_diff_shas: list[tuple[str, str]] = []

    false_greens: list[dict] = []
    audited = 0
    no_record = 0
    unreadable_records = 0
    inconclusive = 0
    unverified = 0
    unreadable_run_files: list[str] = []
    unreadable_feeds = 0
    for name, done_keys in feeds:
        slug = name.removeprefix("pyforge-")
        # Per-station, not shared across feeds: story keys are only unique
        # WITHIN a station, so a global set would let one station's malformed
        # `1-1-foo` be charged to another station's healthy `1-1-foo`.
        station_skipped: set[str] = set()
        tasks = _harness_tasks(loop_root, slug, skipped=station_skipped, unreadable=unreadable_run_files)
        earlier_spellings = reverse_map(rekey_maps.get(store.project_slug(slug), []))
        if done_keys is None:
            # An initiative whose tickets cannot be read drops a whole station from the audit. The OK Finding must
            # not then read as a confident green over a station it never opened, so the caveat below names it.
            # (Escalating to WARN and putting the count in `evidence` would change the OK Finding's evidence shape,
            # which the spec's I/O matrix pins -- that decision stays recorded in `deferred-work.md`.)
            unreadable_feeds += 1
            continue

        for key in done_keys:
            audited += 1
            aliases = (key, *earlier_spellings.get(key, ()))
            task = next((tasks[a] for a in aliases if a in tasks), None)
            if task is None:
                # Two different absences, and the caveat must not merge them: a
                # story whose record was DROPPED as malformed was not "never
                # recorded", it was recorded and unreadable.
                if key in station_skipped:
                    unreadable_records += 1
                else:
                    no_record += 1  # pre-loop or hand-implemented. Stay silent.
                continue
            if task.get("commit_sha"):
                continue  # harness recorded a commit

            key_ref = _feed_key_to_ref(key)
            key_refs = tuple(r for r in (_feed_key_to_ref(a) for a in aliases) if r is not None)
            alias_id = _alias_story_id(key) if key_ref is None else None
            project_slug = store.project_slug(slug)

            # Route 2: commit subjects on any ref, via shared landing-evidence
            # grammar (replaces the private ``/{key} into`` grep dialect).
            # Story 27.5: carries the sha alongside each subject (was
            # subject-only pre-27.5) -- the bare-form fallback needs it.
            if all_ref_commits is None and not all_ref_subjects_unavailable:
                raw = _git(
                    target,
                    "log",
                    "--format=%H%x00%s",
                    "--all",
                    timeout=60.0,
                )
                if raw is None:
                    all_ref_subjects_unavailable = True
                else:
                    all_ref_commits = tuple(_parse_sha_subject_lines(raw))
            if all_ref_subjects_unavailable:
                inconclusive += 1
                continue
            if key_refs and all_ref_commits is not None:
                merged_keys = _keys_from_merge_subjects(
                    target,
                    all_ref_commits,
                    project_slug=project_slug,
                    diff_cache=diff_cache,
                    unreadable_diff_shas=unreadable_diff_shas,
                )
                if any(r in merged_keys for r in key_refs):
                    continue  # merge evidence found (under any spelling)

            # Route 3: commits reachable from ``main``, via the same grammar
            # (replaces the private ``<slug>`` + ``story <e>.<s>`` subject
            # needle dialect). ``main`` by its full refname (Story 31.1): a
            # tag named ``main`` would otherwise stand in for the branch.
            if key_refs or alias_id is not None:
                if main_commits is None and not main_commits_unavailable:
                    raw = _git(
                        target,
                        "log",
                        "--format=%H%x00%s",
                        MAIN,
                        timeout=60.0,
                    )
                    if raw is None:
                        main_commits_unavailable = True
                    else:
                        main_commits = _parse_sha_subject_lines(raw)
                if main_commits_unavailable:
                    inconclusive += 1
                    continue
                if main_commits is not None:
                    main_keys = _keys_from_main_commits(
                        target,
                        main_commits,
                        project_slug=project_slug,
                        diff_cache=diff_cache,
                        unreadable_diff_shas=unreadable_diff_shas,
                    )
                    if any(r in main_keys for r in key_refs):
                        continue  # hand-landed or recovery; grammar recognized

                # Route 4: loose station+key co-occurrence, last resort (see
                # `_loose_subject_key_match`'s own docstring for why the
                # strict grammar above still misses real hand-authored
                # landings). Checked against both subject pools already
                # fetched above -- no new git call.
                if any(
                    (
                        all_ref_commits is not None
                        and _loose_subject_key_match(
                            all_ref_commits,
                            station=slug,
                            key_ref=r,
                        )
                    )
                    or (
                        main_commits is not None
                        and _loose_subject_key_match(
                            main_commits,
                            station=slug,
                            key_ref=r,
                        )
                    )
                    for r in key_refs
                ) or (
                    alias_id is not None
                    and any(
                        pool is not None and _loose_alias_match(pool, station=slug, alias_id=alias_id)
                        for pool in (all_ref_commits, main_commits)
                    )
                ):
                    continue  # station+key co-occurrence found

            phase = task.get("phase", "")
            # `phase in NOT_LANDED` HASHES `phase`, so a JSON record giving it a
            # list or dict value raised TypeError straight out of the gather --
            # the container guard in `_harness_tasks` validates the task dict,
            # never the values inside it.
            if isinstance(phase, str) and phase in NOT_LANDED:
                false_greens.append(
                    {
                        "slug": slug,
                        "key": key,
                        "phase": phase,
                        "defer_reason": task.get("defer_reason") or "",
                    }
                )
            else:
                # A record exists, no landing evidence was found, and the
                # harness does not say the story failed either. Not an
                # accusation -- but not a verified landing, so it must not be
                # counted into the green's silent majority.
                unverified += 1

    # Findings are constructed AFTER the loop, not appended during it, so
    # every one -- FAIL or OK -- carries the FINAL `audited` total in its
    # evidence: an automated `--json` consumer reading a FAIL finding must
    # be able to tell "3 of 50 audited" from "3 of 3 audited" without a
    # separate summary finding.
    #
    # The unverified-population caveats below ride on the OK Finding only. A
    # FAIL is a specific accusation about one named story, not a claim about
    # the audit's completeness, so it needs no qualifier -- and widening the
    # FAIL evidence to carry them would put the same counts in two shapes.
    #
    # Story 27.5: a bare-form merge subject's `git diff` query failing is its
    # OWN standalone WARN Finding (mirrors `sources/ledger.py::gather_
    # direction`'s per-sha `bare-merge-diff-unreadable` WARN) -- built here,
    # BEFORE the `false_greens` branch, so it surfaces unconditionally. A
    # version of this that only rode on the OK-message caveat dropped it
    # silently whenever the same run also had an unrelated false-green FAIL.
    diff_warn_findings = tuple(
        Finding(
            source=Source.STORY_STATUS,
            check="bare-merge-diff-unreadable",
            status=DoctorStatus.WARN,
            message=(
                f"{project}: first-parent diff for {sha} could not be read "
                "— a bare legacy-form merge subject naming a key this "
                "project's ledger knows could not be attributed"
            ),
            evidence={"project": project, "sha": sha},
        )
        for project, sha in sorted(set(unreadable_diff_shas))
    )

    if false_greens:
        return diff_warn_findings + tuple(
            Finding(
                source=Source.STORY_STATUS,
                check="story-status",
                status=DoctorStatus.FAIL,
                message=(
                    f"{fg['slug']}/{fg['key']}: its plan reads `done`, "
                    f"but the harness says {fg['phase']!r} with no commit and no "
                    f"merge commit anywhere" + (f" — {fg['defer_reason']}" if fg["defer_reason"] else "")
                ),
                evidence={**fg, "audited": audited},
            )
            for fg in false_greens
        )

    # The source script printed a flat "OK: every `done` story is backed by a
    # merge commit or a recorded commit sha." and offered `--verbose` to show
    # the `(no run record -- hand-landed or pre-loop)` rows behind it. The port
    # inherited the claim and dropped the surface that qualified it, so the
    # message asserted landing evidence for stories it deliberately never
    # checked: measured live against this repo, 19 of 27 audited keys had NO run
    # record at all and were passed on the silent branch. What this gather
    # actually establishes is the weaker (and true) "nothing CONTRADICTS its
    # landing evidence", so that is what it now says, with the breakdown that
    # was previously only reachable via --verbose folded into the message.
    #
    # The breakdown lives in the message rather than in `evidence` on purpose:
    # the spec's I/O matrix pinned this Finding's evidence to exactly
    # `{"audited": <n>}` (its no-feeds row is now the cannot-evaluate WARN
    # above, Story 56.4), so widening the shape here would be a spec
    # deviation. Enriching it stays recorded in `deferred-work.md` for the
    # story that owns the contract.
    # Every clause names a population the audit did NOT verify, and each is
    # counted exactly once against `audited` (or, for the two input-level
    # clauses, reported as inputs rather than as stories) -- an earlier form
    # could print "1 audited, 3 run record(s) unreadable" by charging records
    # for keys no feed ever listed.
    detail = f"{audited} audited"
    if no_record:
        detail += f", {no_record} with no run record (unchecked)"
    if unreadable_records:
        detail += f", {unreadable_records} with an unreadable run record"
    if inconclusive:
        detail += f", {inconclusive} whose git landing evidence could not be queried"
    if unverified:
        detail += f", {unverified} with no landing evidence and no harness verdict"
    if unreadable_run_files:
        detail += f", {len(unreadable_run_files)} run record file(s) unreadable"
    if unreadable_feeds:
        detail += f", {unreadable_feeds} initiative(s) whose tickets are unreadable"
    # Story 27.5: `unreadable_diff_shas` is surfaced above as its own
    # standalone WARN Finding per sha (`diff_warn_findings`), not folded
    # into this OK message's detail string -- one shape, not two.
    return diff_warn_findings + (
        Finding(
            source=Source.STORY_STATUS,
            check="story-status",
            status=DoctorStatus.OK,
            message=f"no `done` story contradicts its landing evidence ({detail})",
            evidence={"audited": audited},
        ),
    )
