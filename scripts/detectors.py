#!/usr/bin/env python3
"""The detector registry — derived from the filesystem, never hand-listed.

WHY THIS EXISTS. On 2026-07-31 this repo had **three** registries of its own
detectors and no two agreed:

    8 scripts on disk · 7 pixi tasks · 3 rows on the dashboard · 0 in CI

`dream_chain_check` — the newest — was missing from two of the three, and
`check_layout` from all of them. That is the shape a hand-written list always
takes: it omits exactly the newest thing, because adding a detector and
remembering every place that names it are separate acts and only the first is
forced. `scripts/fleet_scan.py` already derives a task's *command* from
`pixi.toml` "DERIVED, never declared twice" — but the list of detectors above it
was typed by hand, and that was the bug.

So: discover detectors by scanning, and **fail on the registry's own gaps**. A
script that declares itself a detector but has no pixi task (no task whose
command runs the script's path, `_runs_detector`) is a finding; a
script that looks like a detector but declares nothing is a finding. The
registry cannot silently omit a detector, which is the only property that makes
it worth having.

SCOPE, declared by each detector rather than inferred here:

    DETECTOR = {"scope": "repo"}      reads tracked files only — runs anywhere
    DETECTOR = {"scope": "runtime"}   reads host state (Tier-3 sprint feeds,
                                      tmux, ~/.bmad-loops) — cannot run in CI

The split is not an inconvenience to route around. It is the factory's missing
observation plane showing up as a deployment constraint: the runtime detectors
are precisely the ones with nowhere to run, which is the gap
archive/docs/dreams/fidelity-enforcement.md exists to close.

EXIT CODES, and the rule that governs them:

    0   every selected detector ran and passed, or measured nothing
    1   at least one reported findings
    2   at least one COULD NOT RUN, and none reported findings

These are the `detectors` domain of `docs/governance/guild-roster.json`'s
`exit_code_domains` (STEWRD-CAP-184), which this file reads. A
doctor source's 2 is FAIL; here 2 is could-not-run.

2 is not a softer 0. A detector that cannot run reports **unknown, never green**
(fidelity-enforcement, invariant 3) — the dashboard's status strip has behaved
this way since it was built ("the strip never claims green it did not measure"),
and this promotes it to a rule binding every consumer of the registry.

A Doctor row that ran but measured nothing — its findings hold no FAIL and are
all gather failures (`pyforge.doctor.models.is_gather_failure`) — reads
**unmeasured, never pass** (spec-pyforge-doctor:AD-15, DOCTOR-CAP-93), and the text
summary counts it. It exits 0: a warning the merge bar does not fail on
(operator ruling of 2026-11-10). An empty result still reads pass, because a
source returns nothing only after it measured.

A Doctor row named in `_ADVISORY_SOURCES` that FAILs reads **advisory** with
the count of its FAIL findings: its findings are printed and counted, and it
exits 0. The operator ruled when a source is advisory and when it starts failing
a run (ruling (ci) of 2026-12-17, extending ruling (au) of 2026-12-07, for
`chain-completeness`): the Story that brings its count to zero removes its entry.
A source that cannot run still reads unknown; advisory softens a FAIL only.

Declarations are read with `ast`, never by importing: a detector's module body
may open files, spawn a browser, or shell out, and discovery must be free of
side effects.

DOCTOR-PORTED SOURCES (Story 6.9). Ten detectors that used to be
`scripts/*_check.py` files (`--list` still shows a diagnostic
`_doctor_sources()` catalog of every `sources.REGISTRY` entry) are now
`pyforge.doctor.sources` library gathers with no file left to AST-scan --
`discover()` above is permanently blind to them. `main()`'s real run path
threads them in separately (`_run_doctor_sources`), in-process, merged into
the SAME `results` list and the SAME exit-code aggregation a scanned
detector's row feeds. `pyforge.doctor` unimportable in the active
environment is no longer an "expected, uncounted absence" the way it was
while the origin scripts still existed as a fallback -- it is now the ONLY
source of truth for those ten, so it degrades to ten **unknown, never
green** rows here too, exactly like a detector `discover()` cannot run.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import pathlib
import re
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _exit_domain() -> dict[str, int]:
    """The aggregator's exit codes, read from the declaration every verdict module reads
    (`docs/governance/guild-roster.json` `exit_code_domains.detectors`; steward Story 137.1,
    STEWRD-CAP-184). An unreadable declaration means nothing ran, so it leaves
    with could-not-run -- the one number this file spells, because the file that names it is
    the thing that could not be read."""
    try:
        roster = json.loads((ROOT / "docs" / "governance" / "guild-roster.json").read_text(encoding="utf-8"))
        domains = roster["exit_code_domains"]
        codes = {name: int(domains["detectors"][name]) for name in ("pass", "findings", "could-not-run")}
        # A doctor source's own `ok` code, which a ported Doctor row is compared against.
        codes["doctor-ok"] = int(domains["doctor"]["ok"])
        return codes
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"detectors: the exit-code declaration could not be read -- {exc}", file=sys.stderr)
        raise SystemExit(2) from None


_EXIT = _exit_domain()
EXIT_PASS, EXIT_FINDINGS, EXIT_COULD_NOT_RUN = _EXIT["pass"], _EXIT["findings"], _EXIT["could-not-run"]
DOCTOR_EXIT_OK = _EXIT["doctor-ok"]

# Where detectors may live, and what they are named. Two roots because the
# dashboard's layout gate belongs beside the page it measures, not in scripts/.
SEARCH = (
    (ROOT / "scripts", "*_check.py"),
    (ROOT / "docs" / "dashboard", "check_*.py"),
)

SCOPES = ("repo", "runtime")

#: Story 246.1: these detectors no longer run while pyforge.steward.narrowed_gates is ON.
_NARROWED_OFF = frozenset(
    {
        "platform_ci_test_requirements_check",
        "cap_citation_check",
        "older_skill_name_check",
    }
)


def _narrowed_gates_on() -> bool:
    """Read the shipped flag with the stdlib, so detectors-ci needs no station import."""
    path = ROOT / "src" / "platform" / "config" / "flags.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        flag = payload["flags"]["pyforge.steward.narrowed_gates"]
    except (OSError, ValueError, KeyError, TypeError):
        return False
    if flag.get("state") == "DISABLED":
        return False
    variant = flag.get("defaultVariant", "off")
    value = flag.get("variants", {}).get(variant)
    return bool(value) if isinstance(value, bool) else False


_FLAGS_REL = pathlib.Path("src") / "platform" / "config" / "flags.json"
_OVERLAYS_REL = pathlib.Path("src") / "platform" / "config" / "flag-overlays.json"
_ORIGIN_MAIN = "refs/remotes/origin/main"


def _git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def _git(repo: pathlib.Path, *args: str) -> str | None:
    try:
        done = subprocess.run(
            ["git", *args],
            cwd=repo,
            env=_git_env(),
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if done.returncode != 0:
        return None
    return done.stdout


def _source_ref(repo: pathlib.Path) -> str:
    """The commit or full ref skip listing takes switches from.

    Story 241.3 / doctor 96.4: CI and a local detectors run both read
    ``origin/main`` (the pull request's base in CI), so a branch cannot turn a
    detector off only in its own working tree.
    """
    if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":
        base = (os.environ.get("GITHUB_BASE_SHA") or "").strip()
        if base and _git(repo, "rev-parse", "-q", "--verify", f"{base}^{{commit}}"):
            return base
        base_ref = (os.environ.get("GITHUB_BASE_REF") or "main").strip() or "main"
        remote = f"refs/remotes/origin/{base_ref}"
        if _git(repo, "rev-parse", "-q", "--verify", f"{remote}^{{commit}}"):
            return remote
    return _ORIGIN_MAIN


def _show(repo: pathlib.Path, ref: str, rel: pathlib.Path) -> str | None:
    return _git(repo, "show", f"{ref}:{rel.as_posix()}")


def _flag_environment() -> str:
    raw = os.environ.get("PYFORGE_ENVIRONMENT")
    return raw if raw in {"dev", "staging", "production"} else "dev"


def _compose_overlays(payload: dict, overlays: object) -> dict:
    if not isinstance(overlays, dict):
        return payload
    named = overlays.get(_flag_environment())
    flags = payload.get("flags")
    if not isinstance(named, dict) or not isinstance(flags, dict):
        return payload
    composed = json.loads(json.dumps(payload))
    composed_flags = composed["flags"]
    for key, variant in named.items():
        entry = composed_flags.get(key)
        if isinstance(entry, dict) and isinstance(variant, str):
            entry["defaultVariant"] = variant
    return composed


def _flags_at_source() -> dict | None:
    """Flags tree at the skip-listing source ref. ``None`` means unreadable."""
    ref = _source_ref(ROOT)
    text = _show(ROOT, ref, _FLAGS_REL)
    if text is None:
        return None
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        return None
    if not isinstance(payload, dict):
        return None
    overlays_text = _show(ROOT, ref, _OVERLAYS_REL)
    if overlays_text is not None:
        try:
            payload = _compose_overlays(payload, json.loads(overlays_text))
        except json.JSONDecodeError:
            pass
    return payload


def _detector_enabled(name: str) -> bool:
    """True when this detector's gate switch is on. A missing key reads on.

    Story 241.3: a detector whose switch is ``off`` is listed as skipped and is
    not run. The key is ``pyforge.<owner>.gate.<name>``, with hyphens in
    ``name`` read as underscores. The switch is read from ``origin/main`` (the
    pull request's base in CI), the same source as the sweep switch, so a pull
    request cannot skip a detector only on the branch.
    """
    payload = _flags_at_source()
    if payload is None:
        return True
    flags = payload.get("flags")
    if not isinstance(flags, dict):
        return True
    wanted = {f".gate.{name}", f".gate.{name.replace('-', '_')}"}
    for key, flag in flags.items():
        if not isinstance(key, str) or not any(key.endswith(suffix) for suffix in wanted):
            continue
        if not isinstance(flag, dict):
            return True
        if flag.get("state") == "DISABLED":
            return True
        variant = flag.get("defaultVariant", "on")
        value = flag.get("variants", {}).get(variant)
        return not (value is False or variant == "off")
    return True

# Sentinel for `_declared_scope`: a file matches the `*_check.py`/`check_*.py`
# glob but explicitly opts out via `DETECTOR = None` -- a residual mutation-only
# script (Story 6.9 reduced `spec_surface_check.py`/`bmad_drift_check.py` this
# way) that keeps its historical name for doc/CLI continuity but was never a
# detector and should not trip the "looks like one but declares nothing"
# registry gap below.
_NOT_A_DETECTOR = object()


def _declared_scope(path: pathlib.Path) -> str | None | object:
    """Read `DETECTOR = {...}` from a module without importing it.

    Returns a scope string, `None` (no/invalid `DETECTOR` -- a registry gap),
    or `_NOT_A_DETECTOR` (`DETECTOR = None` -- an explicit, intentional opt-out).
    """
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, SyntaxError):
        return None
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(isinstance(t, ast.Name) and t.id == "DETECTOR" for t in node.targets):
            continue
        try:
            value = ast.literal_eval(node.value)
        except ValueError:
            return None
        if value is None:
            return _NOT_A_DETECTOR
        if isinstance(value, dict):
            scope = value.get("scope")
            return scope if scope in SCOPES else None
        return None
    return None


def _pixi_tasks() -> dict[str, str]:
    try:
        import tomllib
    except ModuleNotFoundError:                      # pragma: no cover
        import tomli as tomllib                      # type: ignore
    cfg = tomllib.loads((ROOT / "pixi.toml").read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    for feat in cfg.get("feature", {}).values():
        for name, spec in (feat.get("tasks") or {}).items():
            cmd = spec.get("cmd") if isinstance(spec, dict) else spec
            if isinstance(cmd, str):
                out[name] = cmd
    return out


def _runs_detector(cmd: str, rel: str) -> bool:
    """True when a task's ``cmd`` runs the detector at ``rel`` (repo-relative).

    The path, optionally ``./``-prefixed, must be one shell word of the
    command: before it, the start of the command, whitespace, a quote, a
    backtick or ``(``; after it, the end, whitespace, a quote, a backtick or
    one of ``; & | ) < >``.

    Doctor Story 49.1 (DW-doctor-103-3-1): this was ``path.name in cmd``, so
    a task listing ``tests/scripts/test_flag_gate_check.py`` became
    ``flag_gate_check``'s task, and a detector that had lost its own task
    still read as tasked. The path, not the bare file name, so a same-named
    file in another directory is not the detector either.
    """
    word = rf"(?<![^\s\"'`(])(?:\./)?{re.escape(rel)}(?![^\s\"'`;&|)<>])"
    return re.search(word, cmd) is not None


def discover() -> tuple[list[dict], list[str]]:
    """Return (detectors, registry_findings). Findings are gaps in the registry itself."""
    tasks = _pixi_tasks()
    detectors: list[dict] = []
    findings: list[str] = []

    paths_to_scan: list[pathlib.Path] = []
    for directory, pattern in SEARCH:
        paths_to_scan.extend(sorted(directory.glob(pattern)))
    # Story 99.1: ci_surface_gates.py is the checker but not *_check.py named.
    extra_ci_surface = ROOT / "scripts" / "ci_surface_gates.py"
    if extra_ci_surface.is_file():
        paths_to_scan.append(extra_ci_surface)

    seen: set[pathlib.Path] = set()
    for path in paths_to_scan:
        if path in seen:
            continue
        seen.add(path)
        rel = path.relative_to(ROOT).as_posix()
        scope = _declared_scope(path)
        if scope is _NOT_A_DETECTOR:
            continue
        if path.stem in _NARROWED_OFF and _narrowed_gates_on():
            continue
        if scope is None:
            findings.append(
                f"{rel}: looks like a detector but declares no valid "
                f'DETECTOR = {{"scope": "repo"|"runtime"}} — it would be invisible '
                f"to CI, the board and the loop")
            continue
        task = next((t for t, c in tasks.items()
                     if _runs_detector(c, rel) and "--json" not in c), None)
        if task is None:
            findings.append(
                f"{rel}: declares scope={scope} but has no pixi task — "
                f"nothing can invoke it by name")
        detectors.append({"path": rel, "name": path.stem, "scope": scope, "task": task})
    return detectors, findings


def _doctor_sources() -> tuple[bool, list[dict]]:
    """Doctor-owned sources, declared not scanned -- feeds `--list` ONLY.

    A source can live inside `pyforge.doctor`'s own package (e.g.
    `marshal-durability`) with no `scripts/*_check.py` file to AST-scan --
    `discover()` above is blind to it by construction. This reads Doctor's
    own `sources.REGISTRY` (Story 6.2) directly instead of scanning for it.

    Returns `(available, rows)`. `available` is False -- and `rows` is `[]`
    -- when `pyforge.doctor` isn't importable in the active environment
    (Doctor is a dedicated lean package, not installed in every environment
    that runs this script). That is DELIBERATELY not the same discipline as
    `discover()`'s "unknown, never green" handling of a detector it cannot
    run: a Doctor-owned source's absence here is a normal, expected outcome,
    not a detector failing to execute, so it is never a registry finding and
    never a crash -- but the caller still needs `available` to tell "the
    package is here and reports zero" apart from "the package isn't here."

    Story 6.9: this relaxed discipline stays correct for THIS function
    because `--list` is a diagnostic catalog view, never a verdict -- but it
    is no longer the whole story. `_run_doctor_sources` below is the real
    run path's OWN, separate helper, and it deliberately does NOT relax:
    post-retirement, the ten `scripts/*_check.py` origins are gone, so an
    unimportable `pyforge.doctor` there means ten verdicts have no source of
    truth at all, and that MUST read as "unknown," exactly like a scanned
    detector `discover()` cannot run -- never a silently empty registry.
    """
    try:
        from pyforge.doctor.sources import list_sources
    except ImportError:
        return False, []
    return True, [reg.to_json_dict() for reg in list_sources()]


# Story 6.9: the ten retiring `scripts/*_check.py` (+ `docs/dashboard/
# check_layout.py`) origins, each now a `pyforge.doctor.sources.__main__.
# DISPATCH` entry -- paired here with the pixi task name that invokes it, so
# a result row looks like a scanned detector's own `{"task": ...}` field.
# The dispatch mapping itself is NOT re-declared here (imported from
# `DISPATCH` at call time below) -- only the pixi-task-name pairing, which
# has no other home, is.
_DOCTOR_SOURCE_TASKS: tuple[tuple[str, str], ...] = (
    ("ledger-regression", "ledger-regression-check"),
    # Wired 2026-09-08, after the false-positive class that kept it out was
    # fixed. Judged on merge subjects alone it reported 383 done-but-unmerged
    # findings -- 53% of every done story in the fleet -- because batched
    # `chore/`/`docs/`/`dispatch/` PRs name no story in their merge subject.
    # `_base_done_ids` now consults the plans as committed at the base ref
    # (the ledger at the base ref until doctor Story 83.5 moved it to plans);
    # the live count is 0 and the FAIL half (landed-but-unpromoted) is what
    # actually gates. Offline and deterministic, like its neighbours here.
    ("ledger-direction", "ledger-direction-check"),
    ("story-status", "story-status-check"),
    # Story 21.11 (Epic 21): capability-effect beside story-status in one
    # detectors run -- offline, deterministic, no budget concerns.
    ("capability-effect", "capability-effect-check"),
    # Story 21.16 (Epic 21): status-body-consistency beside capability-effect
    # in one detectors run -- offline, deterministic, no budget concerns.
    ("status-body-consistency", "status-body-consistency-check"),
    ("chain-completeness", "chain-completeness-check"),
    ("dashboard-drift", "retired-console-check"),
    ("check-layout", "dashboard-layout-check"),
    ("dream-chain", "dream-chain-check"),
    ("spec-surface", "spec-surface-check"),
    ("deferred-work", "deferred-work-check"),
    ("forward-dependency", "forward-dependency-check"),
    ("bmad-drift", "bmad-drift-check"),
    # Retro action item 3 (retro-pyforge-steward-2026-09-04.md, 2026-09-05):
    # genuinely NEW (not a retiring scripts/*_check.py origin), added here
    # like the original ten -- offline, deterministic, no budget concerns
    # (unlike bmad-method-version-drift/sibling-dreams-drift/due-for-
    # verification, which stay opt-in-only and are deliberately absent from
    # this tuple).
    ("platform-policy-suite", "platform-policy-suite-check"),
    # Story 20.2 (Epic 20): another genuinely NEW (not a retiring
    # scripts/*_check.py origin) entry, added here like platform-policy-suite
    # above -- offline, deterministic, no budget concerns (unlike
    # bmad-method-version-drift/sibling-dreams-drift/due-for-verification,
    # which stay opt-in-only and are deliberately absent from this tuple).
    ("bmad-render-config-ambiguity", "bmad-render-config-ambiguity-check"),
    # Story 20.3 (Epic 20): another genuinely NEW (not a retiring
    # scripts/*_check.py origin) entry, added here like bmad-render-config-
    # ambiguity above -- offline, deterministic, no budget concerns.
    ("frozen-path-changed", "frozen-path-changed-check"),
    # Story 22.3 (Epic 22 / spec-general-docs-consistency CAP-3): human-facing
    # documentation identity contradictions beside the other repo-scope sources.
    ("general-docs-consistency", "general-docs-consistency-check"),
    # Story 55.2 (CAPBLT-CAP-2): CAP extract vs capability-ledger.yaml.
    ("capability-ledger", "capability-ledger-check"),
    # Doctor Epic 25 (CHNSTN-CAP-2 / CHNSTN-CAP-5, guild outcome
    # / doctor mechanism): the sprawl gate and the FR<-CAP check. Both
    # offline, deterministic, baselined from a dated snapshot so a folded and
    # an unfolded station both pass (eventual consistency).
    ("chain-sprawl", "chain-sprawl-check"),
    ("fr-without-cap", "fr-without-cap-check"),
    # Story 36.1 (CHNSTN-CAP-11): a fold is complete
    # before its file moves -- offline, deterministic, read-only.
    ("fold-complete", "fold-complete-check"),
    # Story 30.1 (DOCTOR-CAP-83): docs/MAP.md vs the four
    # Diátaxis quadrants -- missing link FAIL, unmapped page WARN.
    ("docs-map-hygiene", "docs-map-hygiene-check"),
    # Story 23.7 (Epic 23 / DOCTOR-CAP-54): leftover-shelf
    # occupancy vs the docs/MAP.md allow-list, beside its sibling repo-scope
    # sources -- offline, deterministic, no budget concerns.
    ("docs-shelf-occupancy", "docs-shelf-occupancy-check"),
    # Story 26.1 (DOCTOR-CAP-77): a touched surface catalogued
    # in live-proof-surfaces.md gets an advisory finding naming it -- reads
    # only the tracked catalog + a git diff, offline, deterministic.
    ("live-proof-surface", "live-proof-surface-check"),
    # Story 30.2 (DOCTOR-CAP-84): docs/map.yaml vs its render
    # (docs/MAP.md), authored-page staleness, skill-dir hygiene -- offline,
    # deterministic, beside docs-map-hygiene above.
    ("docs-currency", "docs-currency-check"),
    # Story 38.3 (DOCTOR-CAP-42 / DOCTOR-CAP-43; DW-OPS-2026-10-01-1):
    # the fleet hygiene sweep, registered since Story 9.2 but never run.
    # Its findings are WARN or OK, so they read `pass` here, never `FINDINGS`.
    # `hygiene.gather` has no top-level exception net (DW-FU-9-2), so a raise
    # escaping it reads `unknown` (rc 2), not pass. Offline apart from one
    # `git grep` per candidate.
    ("bmad-output-hygiene", "bmad-output-hygiene-check"),
    # Story 41.1 (DOCTOR-CAP-43; DW-FU-21-6-2): the three
    # dreams-hygiene classes, registered since Epic 21 but never run here --
    # they had no DISPATCH name of their own (only `dream-chain --dreams`),
    # and this tuple threads names, not flags. Every finding is WARN (137
    # live at this commit), so the row reads `pass`, never `FINDINGS`: the
    # same warn-only shape Story 38.3 used to wire the hygiene sweep beside
    # its siblings without a live-volume red. Offline, deterministic.
    ("dreams-hygiene", "dreams-hygiene-check"),
    # Story 42.1 (CAP-81 / CAP-86): duplicate frontmatter keys in tracked
    # story specs -- offline, deterministic, beside dreams-hygiene above.
    ("frontmatter-duplicate-keys", "frontmatter-duplicate-keys-check"),
    # Story 56.5 (DOCTOR-CAP-100): the branch half of the
    # chain-write guard (CUTOVR-CAP-8) -- a chain path
    # changed on a checkout that is not the writer is a FAIL. Offline: the
    # roster, the merge base and the flag tree at it, all read from git.
    # The `writer-lock-check` pixi task is steward Story 124.1's.
    ("writer-lock", "writer-lock-check"),
    # doctor Story 77.2 (DOCTOR-CAP-102): each deferred-work row
    # resolved on the branch keeps its fix at HEAD, and a test-only row's
    # commit touches tests only. Offline: plain git over the merge-base range.
    # steward Story 155.1 re-runs it as a blocking step of the Detectors job.
    ("hunk-survival", "hunk-survival-check"),
    # doctor Story 78.3 (DOCTOR-CAP-103): a burn-down story reads
    # done only with its independent audit written (an ## Audit table with a
    # complete row). Offline: tracked story specs only. Its own blocking step
    # re-runs it in the Detectors job.
    ("burn-down-audit", "burn-down-audit-check"),
    # doctor Stories 84.3 and 84.4 (DOCTOR-CAP-107, DOCTOR-REQ-40): v7's ticket trace and
    # specification linter over each initiative, FAIL on any gap or finding once the rewrite of converted history has
    # brought the count to zero. Neither is in `_ADVISORY_SOURCES`: nothing is exempted or baselined. Offline: the
    # tracked planning store, read by Doctor's checkout copy of the two scripts. Each has its own blocking step too.
    ("ticket-trace", "ticket-trace-check"),
    ("spec-lint", "spec-lint-check"),
    # doctor Story 86.2 (DOCTOR-CAP-111): no tracked document cites a file in a home directory or in an agent's
    # private memory (operator ruling 2026-12-19 (ek), principle P4). Offline: tracked files and the git index only.
    ("home-path-citations", "home-path-citations-check"),
    # doctor Story 86.1 (DOCTOR-CAP-110; operator ruling (ek) of 2026-12-19, principle P5): an id this branch adds that
    # another branch's tip holds with different text FAILs, so two sessions that mint one capability id on two branches
    # are told before a merge. Not in `_ADVISORY_SOURCES`. Offline: plain git over the merge base and the other tips;
    # the Detectors job fetches the remote's branch heads first and re-runs it as a blocking step with
    # `--fail-unevaluable`.
    ("id-mint-collision", "id-mint-collision-check"),
    # doctor Story 86.3 (DOCTOR-CAP-112; operator ruling 2026-12-19 (ek), principle P2): each bullet of AGENTS.md's
    # `## Policy` section has a row in docs/governance/policy-enforcers.toml naming its hook, detector or test, or saying
    # in writing that none exists; a bullet with no row, a row whose bullet is gone and an enforcer that does not exist
    # FAIL. Offline: files of the tree only.
    ("policy-enforcers", "policy-enforcers-check"),
)

#: The `_DOCTOR_SOURCE_TASKS` rows that run advisory, each with the condition that ends it. A row named here that
#: FAILs reads `advisory`: every finding is printed and the FAIL findings are counted, and the run's exit code is
#: unchanged. Operator ruling (ci) of 2026-12-17, 'Advisory until Epic 84 (Recommended)', put chain-completeness here
#: until its count of FAIL findings reached zero. The count is zero on the live tree (DOCTOR-CAP-108, Story 84.7), so
#: its entry is removed and a FAIL fails the run again. The set is empty now.
_ADVISORY_SOURCES: dict[str, str] = {}


def _run_doctor_sources(scope: str, *, jobs: int = 1, submit=None) -> list[dict]:
    """Run the ported Doctor sources for real -- the counterpart to
    `run_one` above, but in-process (a library `gather(target)` call, never
    a subprocess: there is no script left to shell out to) rather than
    AST-discovered-then-subprocess-run.

    `pyforge.doctor` unimportable -> synthesize one `status="unknown"` row per source,
    never silently return `[]`. Once the origin scripts retire, this is the
    ONLY place these verdicts are measured -- `discover()` above no
    longer finds them (their files are gone), so a `main()` that skipped
    this branch on ImportError would discover zero detectors here and
    return exit 0, the exact "false green from standing somewhere the
    failure cannot occur" this package's own `unpushed_work_check.py`
    docstring warns about. `unknown` participates in `main()`'s existing
    `1` (findings) / `2` (unknown) exit aggregation unchanged -- it is
    merged into the same `results` list a scanned detector's row lands in.

    A per-source gather that raises escaping `degrade_on_exception`'s own
    net (a defect in Doctor itself, not a "cannot evaluate this artifact"
    WARN) is treated the same as the whole package being unimportable for
    THAT one row: `status="unknown"`, never a silently dropped source --
    the others still run.

    A source that ran but measured nothing -- its findings hold no FAIL and
    every one is a gather failure (`models.is_gather_failure`: a cannot-
    evaluate WARN, a `degrade_on_exception` WARN, the atlas sentinel) -- reads
    `status="unmeasured"` with rc 0, never `pass` (spec-pyforge-doctor:AD-15).
    An empty result reads `pass`: a source returns nothing only after it
    measured.
    """
    try:
        from pyforge.doctor.sources import scope_for
        from pyforge.doctor.sources.__main__ import DISPATCH
        from pyforge.doctor.models import Source, is_gather_failure
        from pyforge.doctor.verdict import exit_code_for
    except ImportError as exc:
        return [
            {"path": f"pyforge.doctor.sources:{name}", "name": name,
             "scope": "?", "task": task, "rc": EXIT_COULD_NOT_RUN, "status": "unknown",
             "secs": 0.0,
             "summary": f"pyforge.doctor is not importable here — {exc}",
             "output": ""}
            for name, task in _DOCTOR_SOURCE_TASKS
        ]

    selected = [
        (name, task, scope_for(Source(name)))
        for name, task in _DOCTOR_SOURCE_TASKS
        if scope in ("all", scope_for(Source(name)))
    ]
    skipped_sources = [row for row in selected if not _detector_enabled(row[0])]
    selected = [row for row in selected if _detector_enabled(row[0])]
    skipped_rows = [
        {
            "path": f"pyforge.doctor.sources:{name}",
            "name": name,
            "scope": source_scope,
            "task": task,
            "rc": 0,
            "status": "skipped",
            "secs": 0.0,
            "summary": "switch off",
            "output": "",
        }
        for name, task, source_scope in skipped_sources
    ]
    if jobs <= 1 or len(selected) <= 1:
        return skipped_rows + [
            _doctor_source_row(name, task, source_scope) for name, task, source_scope in selected
        ]
    # Story 66.1: each source is gathered in a worker process while the script detectors run (a gather is CPU-bound
    # Python, so a thread would wait on the interpreter lock). ``submit`` comes from the caller's pool, which holds
    # the one job limit; a worker that dies leaves its row ``unknown``, never missing and never a pass.
    assert submit is not None  # noqa: S101 -- main() passes it whenever jobs > 1
    futures = [(name, task, source_scope, submit(_doctor_source_row, name, task, source_scope))
               for name, task, source_scope in selected]
    rows: list[dict] = []
    for name, task, source_scope, future in futures:
        try:
            rows.append(future.result())
        except Exception as exc:  # noqa: BLE001 -- a broken worker is that source's row, not the run's crash
            summary = f"{name}: its worker process failed -- {exc.__class__.__name__}: {exc}"
            rows.append({
                "path": f"pyforge.doctor.sources:{name}", "name": name,
                "scope": source_scope, "task": task, "rc": EXIT_COULD_NOT_RUN, "status": "unknown",
                "secs": 0.0, "summary": summary, "output": summary,
            })
    return skipped_rows + rows


def _doctor_source_row(name: str, task: str, source_scope: str) -> dict:
    """Gather one ported Doctor source and return its row (Story 66.1: a top-level function, so a worker process can
    run it). The verdict rules are those `_run_doctor_sources` documents; the caller has already proved
    `pyforge.doctor` importable."""
    from pyforge.doctor.sources.__main__ import DISPATCH
    from pyforge.doctor.models import DoctorStatus, is_gather_failure
    from pyforge.doctor.verdict import exit_code_for

    started = time.monotonic()
    advisory: dict = {}
    try:
        findings = DISPATCH[name](ROOT)
        rc = EXIT_FINDINGS if exit_code_for(findings) != DOCTOR_EXIT_OK else EXIT_PASS
        lines = [f"[{f.source.value}] {f.check}: {f.status.value} -- {f.message}"
                 for f in findings]
        summary = lines[-1][:200] if lines else "no findings"
        if rc != EXIT_PASS and name in _ADVISORY_SOURCES:
            # Ruling (ci): the FAILs are printed and counted, and fail no run until their count is zero.
            count = sum(1 for f in findings if f.status is DoctorStatus.FAIL)
            rc, status = EXIT_PASS, "advisory"
            advisory = {"advisory": _ADVISORY_SOURCES[name], "count": count}
            summary = f"{count} FAIL finding(s) counted, {_ADVISORY_SOURCES[name]}"[:200]
        elif rc != EXIT_PASS:
            status = "FINDINGS"
        elif findings and all(is_gather_failure(f) for f in findings):
            status = "unmeasured"
        else:
            status = "pass"
        output = "\n".join(lines)
    except Exception as exc:  # noqa: BLE001 -- a defect in the source
        # itself (escaping its own degrade_on_exception net) must not
        # take the other sources down with it, and must not read
        # as a silent pass -- unknown, same as the import-failure path.
        rc, status = EXIT_COULD_NOT_RUN, "unknown"
        summary = f"{name} raised {exc.__class__.__name__}: {exc}"
        output = summary
    return {
        "path": f"pyforge.doctor.sources:{name}", "name": name,
        "scope": source_scope, "task": task, "rc": rc, "status": status,
        "secs": round(time.monotonic() - started, 1),
        "summary": summary, "output": output, **advisory,
    }


def _structured_findings_from_output(name: str, out: str) -> list[dict]:
    """Parse machine-readable findings a detector embeds in its stdout.

    Story 28.7 (index freshness): ``index_freshness_check`` emits a final
    ``{"_findings": [...]}`` JSON line when run with ``--json``. Marshal's
    ``check`` front door surfaces those as named ``MRS-IDXF-*`` advisories
    instead of a generic ``MRS-CHECK-002`` wrapper."""
    if name != "index_freshness_check":
        return []
    for line in reversed(out.strip().splitlines()):
        line = line.strip()
        if not line.startswith("{") or "_findings" not in line:
            continue
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        raw = payload.get("_findings") if isinstance(payload, dict) else None
        if not isinstance(raw, list):
            return []
        structured: list[dict] = []
        for entry in raw:
            if not isinstance(entry, dict):
                continue
            code = entry.get("code")
            message = entry.get("message")
            if isinstance(code, str) and isinstance(message, str):
                home = entry.get("home")
                if isinstance(home, str) and home:
                    message = f"[{home}] {message}"
                structured.append({"code": code, "message": message})
        return structured
    return []


def _logical_core_count() -> int:
    try:
        return len(os.sched_getaffinity(0))
    except (AttributeError, NotImplementedError):
        return os.cpu_count() or 1


def _parse_jobs(value: str) -> int:
    if value == "auto":
        return max(1, _logical_core_count())
    try:
        n = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"invalid jobs value {value!r} (use a positive integer or 'auto')"
        ) from exc
    if n < 1:
        raise argparse.ArgumentTypeError("jobs must be at least 1")
    return n


def _run_script_detectors(selected: list[dict], timeout: int, jobs: int) -> list[dict]:
    """Run AST-discovered script detectors; preserve selection order in results."""
    if jobs <= 1 or len(selected) <= 1:
        return [run_one(d, timeout) for d in selected]
    results: list[dict | None] = [None] * len(selected)
    with ThreadPoolExecutor(max_workers=min(jobs, len(selected))) as pool:
        futures = {pool.submit(run_one, det, timeout): idx for idx, det in enumerate(selected)}
        for fut in futures:
            results[futures[fut]] = fut.result()
    return results  # type: ignore[list-item]


def _run_detectors_and_sources(selected: list[dict], timeout: int, jobs: int, scope: str) -> list[dict]:
    """The script detectors' rows, then the doctor sources' rows, each list in its selection order.

    With ``jobs`` at one, each runs in turn, as before Story 66.1. Above one they run side by side under the one
    limit: a script detector is a subprocess a pool thread waits on, and a doctor source is a gather in a worker
    process a pool thread waits on, so the thread pool's ``jobs`` workers bound both kinds together. Before that
    story the sources were gathered one after another once the script pool had drained, and the run took its
    longest script detector plus every source in a row (84 s where the longest member takes 42 s).
    """
    if jobs <= 1:
        return _run_script_detectors(selected, timeout, jobs) + _run_doctor_sources(scope)
    script_results: list[dict | None] = [None] * len(selected)
    with ProcessPoolExecutor(max_workers=jobs) as workers, ThreadPoolExecutor(max_workers=jobs) as pool:

        def submit(fn, *args):
            return pool.submit(lambda: workers.submit(fn, *args).result())

        script_futures = {pool.submit(run_one, det, timeout): idx for idx, det in enumerate(selected)}
        source_rows = _run_doctor_sources(scope, jobs=jobs, submit=submit)
        for fut, idx in script_futures.items():
            script_results[idx] = fut.result()
    return script_results + source_rows  # type: ignore[operator]


def run_one(det: dict, timeout: int) -> dict:
    started = time.monotonic()
    argv = [sys.executable, str(ROOT / det["path"])]
    # Story 28.7: only this detector currently ships structured findings;
    # pass --json so its `_findings` envelope is parseable. Other detectors
    # are unchanged (many do not accept unknown flags).
    if det["name"] == "index_freshness_check":
        argv.append("--json")
    try:
        proc = subprocess.run(
            argv, cwd=ROOT, capture_output=True, text=True, timeout=timeout)
        rc, out = proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        rc, out = EXIT_COULD_NOT_RUN, f"UNKNOWN: exceeded {timeout}s"
    status = {EXIT_PASS: "pass", EXIT_FINDINGS: "FINDINGS"}.get(rc, "unknown")
    tail = [ln for ln in out.strip().splitlines() if ln.strip()]
    structured_findings = _structured_findings_from_output(det["name"], out)
    return {
        **det,
        "rc": rc,
        "status": status,
        "secs": round(time.monotonic() - started, 1),
        "summary": tail[-1][:200] if tail else "",
        "output": out,
        "structured_findings": structured_findings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--scope", choices=(*SCOPES, "all"), default="all",
                    help="repo = CI-safe subset; runtime = host-state detectors")
    ap.add_argument("--list", action="store_true", help="show the registry and exit")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument(
        "--jobs",
        type=_parse_jobs,
        default=1,
        metavar="N",
        help="parallel script-detector subprocesses (default 1; 'auto' = logical CPU count)",
    )
    args = ap.parse_args()

    detectors, registry_findings = discover()
    selected = [d for d in detectors if args.scope in ("all", d["scope"])]

    if args.list:
        doctor_sources_available, doctor_sources = _doctor_sources()
        if args.json:
            print(json.dumps({
                "detectors": detectors,
                "registry": registry_findings,
                "doctor_sources_available": doctor_sources_available,
                "doctor_sources": doctor_sources,
            }, indent=1))
        else:
            for d in detectors:
                print(f"  {d['scope']:7} {d['name']:22} task={d['task'] or '(NONE)'}")
            for f in registry_findings:
                print(f"  ✗ registry: {f}")
            print("\n  doctor sources (declared, not scanned):")
            if not doctor_sources_available:
                print("    (unavailable -- pyforge.doctor is not importable "
                      "in this environment)")
            for s in doctor_sources:
                print(f"  {s['scope']:7} {s['source']:22} "
                      f"subject={s['subject_station']:<8} owner={s['owning_station']}")
        return EXIT_FINDINGS if registry_findings else EXIT_PASS

    # Story 6.9: the ported Doctor sources run for real here too, merged
    # into the SAME results/exit-code aggregation a scanned detector's row
    # feeds -- discover() above is blind to them (their `scripts/*_check.py`
    # origins are gone once retired; nothing left on disk to AST-scan), so
    # without this the registry would silently discover fewer detectors
    # rather than reporting them as unknown.
    skipped = [d for d in selected if not _detector_enabled(d["name"])]
    selected = [d for d in selected if _detector_enabled(d["name"])]
    results = _run_detectors_and_sources(selected, args.timeout, args.jobs, args.scope)
    for detector in skipped:
        results.append(
            {
                "name": detector["name"],
                "path": detector["path"],
                "status": "skipped",
                "rc": 0,
                "secs": 0.0,
                "summary": "switch off",
                "output": "",
            }
        )

    if args.json:
        for r in results:
            r.pop("output", None)
            # Preserve structured_findings for marshal check's front door.
            if not r.get("structured_findings"):
                r.pop("structured_findings", None)
        print(json.dumps({"registry": registry_findings, "results": results}, indent=1))
    else:
        print(f"detectors — scope={args.scope}, {len(results)} selected\n")
        for r in results:
            mark = {
                "pass": "✔",
                "FINDINGS": "✗",
                "unknown": "?",
                "unmeasured": "○",
                "advisory": "△",
                "skipped": "–",
            }[r["status"]]
            print(f"  {mark} {r['name']:22} {r['status']:10} {r['secs']:5.1f}s  {r['summary']}")
        for f in registry_findings:
            print(f"\n  ✗ registry: {f}")
        # spec-pyforge-doctor:AD-15: a row that measured nothing is counted, never
        # folded into the passes -- a warning the merge bar does not fail on.
        unmeasured = [r["name"] for r in results if r["status"] == "unmeasured"]
        if unmeasured:
            print(f"\n  ○ {len(unmeasured)} measured nothing (unmeasured, exit unchanged): "
                  f"{', '.join(unmeasured)}")
        # Ruling (ci): an advisory row's count is recorded on this line, beside its findings below.
        advisory = [r for r in results if r["status"] == "advisory"]
        if advisory:
            counted = ", ".join(f"{r['name']} {r['count']}" for r in advisory)
            print(f"\n  △ {len(advisory)} advisory (FAIL findings counted, exit unchanged): {counted}")
        bad = [r for r in results if r["status"] in ("FINDINGS", "advisory")]
        if bad:
            print("\n" + "=" * 72)
            for r in bad:
                note = f" -- {r['advisory']}" if r["status"] == "advisory" else ""
                print(f"\n--- {r['name']} ({r['path']}){note} ---\n{r['output'].rstrip()}")

    # Registry gaps are findings in their own right: a detector nothing can
    # invoke is the same defect class as a rule nothing enforces.
    if registry_findings or any(r["status"] == "FINDINGS" for r in results):
        return EXIT_FINDINGS
    if any(r["status"] == "unknown" for r in results):
        return EXIT_COULD_NOT_RUN
    return EXIT_PASS


if __name__ == "__main__":
    sys.exit(main())
