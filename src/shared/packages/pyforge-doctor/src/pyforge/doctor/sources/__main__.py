"""Story 6.9: one thin, target-less CLI dispatcher for Doctor's ported
sources -- ``python -m pyforge.doctor.sources <name> [--json] [--groundtruth]``.
The ten Story 6.9 originally dispatched, plus every genuinely NEW
(non-ported) member a later story has added since (``due-for-verification``,
``bmad-method-version-drift``, ...) -- see ``DISPATCH`` below for the
current, exhaustive roster; the member COUNT is deliberately not written
down in prose here, mirroring ``sources/__init__.py``'s own REGISTRY
docstring rationale (a number here would only ever be a second source of
truth that goes stale the next time a story appends an entry -- it already
did once).

WHY THIS EXISTS. Stories 6.4-6.8 ported ten ``scripts/*_check.py`` (plus
``docs/dashboard/check_layout.py``) verdicts into library ``gather(target)``
filters, but none of them ever gained a CLI entrypoint, and none is wired
into ``__main__.py``'s ``check``/``monitor``/``diagnose`` verb dispatch
(deliberately -- see ``sources/__init__.py``'s own docstring; that axis
system serves Doctor's OWN self-check, a closed category set unrelated to
these Marshal-artifact verdicts). Story 6.9 retires the eleven pixi
tasks that used to invoke the origin scripts directly; this module is what
those tasks invoke instead, one source at a time.

NO --target/--path ARGUMENT, ON PURPOSE. Every origin script judged the repo
it physically lived inside, resolved via its own ``Path(__file__)`` (e.g.
``scripts/*_check.py``'s ``ROOT = Path(__file__).resolve().parent.parent``).
This module cannot mirror that literally: once ``pyforge-doctor`` is built
and installed as a conda package (which is how every pixi task that will
invoke this module gets it), ``__file__`` resolves somewhere under
``.pixi/envs/<env>/lib/python3.14/site-packages/...`` -- a path with no
fixed, portable relationship to whichever checkout is running it. The
equivalent that actually holds is the CURRENT WORKING DIRECTORY: pixi runs
every task from the workspace root unless the task sets its own ``cwd``
(none of the eleven re-pointed here do), and ``doctor check``'s own ``path``
positional already defaults the identical way (``nargs="?", default="."``).
So ``target = Path(".")`` below -- always the repo this was invoked from,
achieved by CWD rather than by ``__file__``, which is what "always judges
the repo it runs in" means for a module that ships as a built package.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import sys
from collections.abc import Callable
from pathlib import Path

from pyforge.core.cli_output import align_json_options

from ..models import Finding, Source
from ..refs import ORIGIN_MAIN
from ..verdict import EXIT_SIGINT, exit_code_for
from . import (
    bmad_config,
    bmad_method,
    board,
    burn_down_audit,
    capability_effect,
    capability_ledger,
    chain,
    ci_pause_drift,
    deck_currency,
    deps,
    docs_currency,
    docs_map_hygiene,
    docs_shelf,
    factory,
    frontmatter_duplicate_keys,
    frozen_path,
    general_docs_consistency,
    home_path_citations,
    hunk_survival,
    hygiene,
    id_mint_collision,
    ledger,
    live_proof_surfaces,
    marshal,
    one_chain,
    pages_liveness,
    platform_policy,
    policy_enforcers,
    sibling_dreams,
    spec_lint,
    status_body_consistency,
    ticket_trace,
    writer_lock,
)

__all__ = ("main", "DISPATCH")

# One entry per retiring `scripts/*_check.py` (+ `docs/dashboard/check_layout.py`)
# origin -- the ten Sources these eleven pixi tasks address (bmad-drift is
# reached by two tasks: plain, and `--groundtruth`). Deliberately NOT every
# `sources.REGISTRY` member: most of those (warden-doctor, staleness-report,
# env-hygiene, ...) never had a `scripts/*_check.py` twin and are out of this
# story's surface. PUBLIC (no leading underscore) and imported directly by
# `scripts/detectors.py`'s own real-run-path threading, so that file's
# "which 10 sources does this cover" never becomes a second, driftable list.
DISPATCH: dict[str, Callable[[Path], tuple[Finding, ...]]] = {
    Source.LEDGER_REGRESSION.value: ledger.gather,
    Source.LEDGER_DIRECTION.value: ledger.gather_direction,
    Source.STORY_STATUS.value: marshal.gather_story_status,
    Source.CHAIN_COMPLETENESS.value: board.gather_chain_completeness,
    Source.DASHBOARD_DRIFT.value: board.gather_dashboard_drift,
    Source.CHECK_LAYOUT.value: board.gather_check_layout,
    Source.DREAM_CHAIN.value: chain.gather_dream_chain,
    Source.SPEC_SURFACE.value: chain.gather_spec_surface,
    Source.DEFERRED_WORK.value: chain.gather_deferred_work,
    Source.FORWARD_DEPENDENCY.value: deps.gather_forward_dependency,
    Source.BMAD_DRIFT.value: factory.gather,
    # Story 11.1 (Epic 11/CAP-1) -- the first genuinely NEW (non-ported)
    # DISPATCH member: no retiring `scripts/*_check.py` origin, same
    # `Callable[[Path], tuple[Finding, ...]]` shape as every ported entry
    # above (Design Notes).
    Source.DUE_FOR_VERIFICATION.value: chain.gather_due_for_verification,
    # Story 10.1 (Epic 10/CAP-1) -- another genuinely NEW (non-ported)
    # DISPATCH member, same shape as DUE_FOR_VERIFICATION above.
    Source.BMAD_METHOD_VERSION_DRIFT.value: bmad_method.gather,
    # Story 16.1 (Epic 16/CAP-1) -- sibling Dream title drift; fail-open,
    # warn-only; fleet-picture ATTENTION probes this DISPATCH name.
    Source.SIBLING_DREAMS_DRIFT.value: sibling_dreams.gather,
    # Story 45.1 (Epic 45 / CAP-89) -- CI pause drift/stuck/overdue from
    # steward ``ci status --json``; fleet-picture ATTENTION probes this name.
    Source.CI_PAUSE_DRIFT.value: ci_pause_drift.gather,
    # Story 48.2 (Epic 48 / CAP-91) -- the Pages root's last-modified against
    # the latest published-input commit; fleet-picture ATTENTION probes this name.
    Source.PAGES_LIVENESS.value: pages_liveness.gather,
    # Story 74.1 (DOCTOR-CAP-101) -- herald's outputs against the
    # tree, judged by Doctor's checkout copy of scripts/deck_currency.py;
    # fleet-picture ATTENTION probes this name. Not in detectors-ci.
    Source.DECK_CURRENCY.value: deck_currency.gather,
    # Story 83.11 (DOCTOR-CAP-105, DOCTOR-CAP-106) -- v7's ticket trace (Doctor's checkout) and the specification
    # linter (Doctor's package, Story 87.1) over each initiative; gates since Stories 84.3 and 84.4
    # (DOCTOR-CAP-107): a FAIL on any gap or finding, a row of detectors-ci and a blocking step.
    Source.TICKET_TRACE.value: ticket_trace.gather,
    Source.SPEC_LINT.value: spec_lint.gather,
    # Story 86.2 (DOCTOR-CAP-111) -- no tracked document cites a file in a home directory or an agent's private
    # memory; repo-scope, tracked files only, offline; a detectors-ci row.
    Source.HOME_PATH_CITATIONS.value: home_path_citations.gather,
    # Retro action item 3 (retro-pyforge-steward-2026-09-04.md, 2026-09-05)
    # -- another genuinely NEW (non-ported) DISPATCH member, same shape as
    # DUE_FOR_VERIFICATION/SIBLING_DREAMS_DRIFT above.
    Source.PLATFORM_POLICY_SUITE.value: platform_policy.gather,
    # Story 20.2 (Epic 20) -- another genuinely NEW (non-ported) DISPATCH
    # member, same shape as PLATFORM_POLICY_SUITE/SIBLING_DREAMS_DRIFT above.
    Source.BMAD_RENDER_CONFIG_AMBIGUITY.value: bmad_config.gather,
    # Story 20.3 (Epic 20) -- another genuinely NEW (non-ported) DISPATCH
    # member, same shape as BMAD_RENDER_CONFIG_AMBIGUITY above.
    Source.FROZEN_PATH_CHANGED.value: frozen_path.gather,
    # Story 21.11 (Epic 21) -- capability-effect beside story-status in
    # detectors; same shape as FROZEN_PATH_CHANGED above.
    Source.CAPABILITY_EFFECT.value: capability_effect.gather,
    # Story 21.16 (Epic 21) -- status-body-consistency beside capability-effect
    # in detectors; same shape as CAPABILITY_EFFECT above.
    Source.STATUS_BODY_CONSISTENCY.value: status_body_consistency.gather,
    # Story 22.3 (Epic 22) -- general-docs-consistency beside status-body-
    # consistency in detectors; same shape as STATUS_BODY_CONSISTENCY above.
    Source.GENERAL_DOCS_CONSISTENCY.value: general_docs_consistency.gather,
    # Story 55.2 -- extract detector vs capability-ledger.yaml.
    Source.CAPABILITY_LEDGER.value: capability_ledger.gather,
    # Doctor Epic 25 (CHNSTN-CAP-2 / CHNSTN-CAP-5): both
    # repo-scope, offline, deterministic -- in detectors-ci from day one.
    Source.CHAIN_SPRAWL.value: one_chain.gather_chain_sprawl,
    Source.FR_WITHOUT_CAP.value: one_chain.gather_fr_without_cap,
    # Story 36.1 (CHNSTN-CAP-11): a fold is complete
    # before its file moves -- same shape, repo-scope, offline.
    Source.FOLD_COMPLETE.value: one_chain.gather_fold_complete,
    # Story 30.1 (DOCTOR-CAP-83): docs/MAP.md vs the four
    # Diátaxis quadrants -- missing link FAIL, unmapped page FAIL (promoted
    # by Story 30.2).
    Source.DOCS_MAP_HYGIENE.value: docs_map_hygiene.gather,
    # Story 30.2 (DOCTOR-CAP-84): docs/map.yaml vs its render
    # (docs/MAP.md's generated Page registry section), authored-page
    # staleness, and skill-dir hygiene -- same shape as DOCS_MAP_HYGIENE
    # above, warn-only, fail-open.
    Source.DOCS_CURRENCY.value: docs_currency.gather,
    # Story 23.7 (Epic 23/DOCTOR-CAP-54) -- leftover-shelf
    # occupancy vs the docs/MAP.md allow-list; same shape as
    # GENERAL_DOCS_CONSISTENCY above.
    Source.DOCS_SHELF_OCCUPANCY.value: docs_shelf.gather,
    # Story 26.1 (DOCTOR-CAP-77) -- a touched surface
    # catalogued in live-proof-surfaces.md gets an advisory finding naming
    # it; same shape as DOCS_SHELF_OCCUPANCY above.
    Source.LIVE_PROOF_SURFACE.value: live_proof_surfaces.gather,
    # Story 38.3 (DOCTOR-CAP-42 / DOCTOR-CAP-43; DW-OPS-2026-10-01-1) --
    # the fleet hygiene sweep, registered since Story 9.2 but never run.
    # Its FINDINGS are WARN or the single OK, so `exit_code_for` is 0. But
    # `hygiene.gather` has no top-level exception net (DW-FU-9-2): a raise
    # escaping it (an unreadable `_bmad-output/projects`) is NOT degraded to a
    # WARN, so the CLI dies with a traceback and `scripts/detectors.py` reads
    # the row `unknown`, never green.
    Source.BMAD_OUTPUT_HYGIENE.value: hygiene.gather,
    # Story 41.1 (DW-FU-21-6-2) -- the three dreams-hygiene classes, until
    # now reachable ONLY as `dream-chain --dreams`, which is why nothing in
    # `scripts/detectors.py` could run them: that file threads DISPATCH
    # NAMES, not flags. A DISPATCH name of its own is what puts them in
    # `detectors-ci`. `--dreams` keeps working and keeps calling the same
    # gather; it is now a second door onto this entry, not the only one.
    Source.DREAMS_HYGIENE.value: chain.gather_dreams_hygiene,
    # Story 42.1 (CAP-81 / CAP-86) -- duplicate frontmatter keys in tracked
    # story specs; same shape as DOCS_MAP_HYGIENE above.
    Source.FRONTMATTER_DUPLICATE_KEYS.value: frontmatter_duplicate_keys.gather,
    # Story 56.5 (DOCTOR-CAP-100) -- the branch half of the
    # chain-write guard: a chain path changed off the writer; same shape as
    # FROZEN_PATH_CHANGED above, repo-scope, offline.
    Source.WRITER_LOCK.value: writer_lock.gather,
    # Story 77.2 (DOCTOR-CAP-102) -- a resolved row's fix survives
    # the branch, and a test-only row touches only tests; repo-scope, plain git,
    # offline, over the same merge-base range as LEDGER_REGRESSION.
    Source.HUNK_SURVIVAL.value: hunk_survival.gather,
    # Story 78.3 (DOCTOR-CAP-103) -- a burn-down story reads done
    # only with its independent audit written; repo-scope, tracked files only.
    Source.BURN_DOWN_AUDIT.value: burn_down_audit.gather,
    # Story 86.1 (DOCTOR-CAP-110) -- an id this branch adds that another branch holds with different text; repo-scope,
    # plain git, offline, over the merge base of origin/main and HEAD and the tips of the other branches. A detectors-ci
    # row and a blocking step.
    Source.ID_MINT_COLLISION.value: id_mint_collision.gather,
    # Story 86.3 (DOCTOR-CAP-112) -- each AGENTS.md Policy bullet names its enforcer; repo-scope, files of the tree only,
    # offline; a detectors-ci row.
    Source.POLICY_ENFORCERS.value: policy_enforcers.gather,
}

#: The sources that read a revision range: ``--base`` and ``--head`` are theirs.
_BASE_SOURCES = (Source.LEDGER_REGRESSION.value, Source.LEDGER_DIRECTION.value, Source.HUNK_SURVIVAL.value)
_HEAD_SOURCES = (Source.LEDGER_REGRESSION.value, Source.HUNK_SURVIVAL.value)
_FAIL_UNEVALUABLE_SOURCES = (
    Source.HUNK_SURVIVAL.value,
    Source.TICKET_TRACE.value,
    Source.SPEC_LINT.value,
    Source.ID_MINT_COLLISION.value,
)
#: The source that reads branches newer than a window: ``--window-days`` is its flag.
_WINDOW_SOURCES = (Source.ID_MINT_COLLISION.value,)

# `--groundtruth` is bmad-drift-only -- it prints `factory.ground_truth`'s six
# live-fact keys (the `bmad-groundtruth` pixi task's replacement), not a
# Finding gather. No other source has an equivalent ground-truth export.
_GROUNDTRUTH_SOURCE = Source.BMAD_DRIFT.value
_DREAMS_HYGIENE_SOURCE = Source.DREAM_CHAIN.value  # --dreams flag host
_LAYERS_AUDIT_SOURCE = Source.CHAIN_COMPLETENESS.value  # --layers flag host


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m pyforge.doctor.sources",
        description=(
            "Run one ported Doctor source against the repo this is invoked "
            "from (no --target/path argument -- see module docstring)."
        ),
    )
    parser.add_argument(
        "source",
        choices=sorted(DISPATCH),
        help="the Source to gather (argparse rejects any other name, exit 2)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="emit the gathered findings as a JSON array (Finding.to_json_dict())",
    )
    parser.add_argument(
        "--groundtruth",
        action="store_true",
        help=(
            f"print {_GROUNDTRUTH_SOURCE!r}'s live ground-truth facts as "
            "JSON instead of gathering findings -- valid only for that one "
            "source (the bmad-groundtruth pixi task's replacement)"
        ),
    )
    parser.add_argument(
        "--dreams",
        action="store_true",
        help=(
            f"valid only for source {_DREAMS_HYGIENE_SOURCE!r}: run the "
            "Dream-tier hygiene mode (frontmatter validity, README table "
            "sync, realization-log presence) instead of INV-0..3 chain "
            "completeness. Story 17-2 / FR-147 — CLI spelling chosen over "
            "folding into --inv."
        ),
    )
    parser.add_argument(
        "--layers",
        action="store_true",
        help=(
            f"valid only for source {_LAYERS_AUDIT_SOURCE!r}: run the "
            "per-project CAP-3 chain audit (layer presence + coherence + "
            "staleness + orphan-freedom checkpoints), seeded from "
            "scripts/fleet_scan.py. Requires --project. "
            "Stories 17-3 + 21-1 / FR-150 + FR-192 CAP-3."
        ),
    )
    parser.add_argument(
        "--project",
        metavar="SLUG",
        default=None,
        help=("BMAD project slug for --layers (e.g. pyforge-marshal). Required with --layers; ignored otherwise."),
    )
    parser.add_argument(
        "--base",
        metavar="REV",
        default=None,
        help=f"base revision for {' / '.join(repr(s) for s in _BASE_SOURCES)} (default {ORIGIN_MAIN!r})",
    )
    parser.add_argument(
        "--head",
        metavar="REV",
        default=None,
        help=f"head revision for {' / '.join(repr(s) for s in _HEAD_SOURCES)} only (default HEAD)",
    )
    parser.add_argument(
        "--window-days",
        metavar="N",
        type=int,
        default=None,
        help=(
            f"valid only for {' / '.join(repr(s) for s in _WINDOW_SOURCES)}: read the other branches whose tip is "
            f"newer than N days (default {id_mint_collision.DEFAULT_WINDOW_DAYS}; at least 1) -- Story 86.1"
        ),
    )
    parser.add_argument(
        "--fail-unevaluable",
        action="store_true",
        help=(
            f"valid only for {' / '.join(repr(s) for s in _FAIL_UNEVALUABLE_SOURCES)}: a source that cannot read its "
            "input, or a gather that raised, is one FAIL, not a WARN -- the blocking steps' flag (Stories 78.2, 84.3, 84.4)"
        ),
    )
    parser.add_argument(
        "--inv",
        metavar="INV",
        nargs="*",
        default=None,
        help=(
            f"filter to invariant id(s) for {Source.DREAM_CHAIN.value!r} or "
            f"{Source.CHAIN_COMPLETENESS.value!r} findings (e.g. INV-0 INV-1)"
        ),
    )
    align_json_options(parser)  # --format json is --json here too (Story 65.1)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.source == "ledger-regression":
        try:
            from pyforge.core.gate_flags import skip_script_if_off
        except ImportError:
            skip_script_if_off = None  # type: ignore[assignment]
        if skip_script_if_off is not None:
            skipped = skip_script_if_off("ledger-regression")
            if skipped is not None:
                return skipped

    if args.groundtruth and args.source != _GROUNDTRUTH_SOURCE:
        parser.error(f"argument --groundtruth: only valid for source {_GROUNDTRUTH_SOURCE!r}, got {args.source!r}")

    if args.dreams and args.source != _DREAMS_HYGIENE_SOURCE:
        parser.error(f"argument --dreams: only valid for source {_DREAMS_HYGIENE_SOURCE!r}, got {args.source!r}")

    if args.layers and args.source != _LAYERS_AUDIT_SOURCE:
        parser.error(f"argument --layers: only valid for source {_LAYERS_AUDIT_SOURCE!r}, got {args.source!r}")

    if args.layers and not args.project:
        parser.error("argument --layers: requires --project SLUG")

    if args.project and not args.layers:
        parser.error("argument --project: only valid together with --layers")

    if args.base and args.source not in _BASE_SOURCES:
        parser.error(
            f"argument --base: only valid for {', '.join(repr(s) for s in _BASE_SOURCES)}, got {args.source!r}"
        )
    if args.head and args.source not in _HEAD_SOURCES:
        parser.error(
            f"argument --head: only valid for {', '.join(repr(s) for s in _HEAD_SOURCES)}, got {args.source!r}"
        )
    if args.window_days is not None and args.source not in _WINDOW_SOURCES:
        parser.error(
            f"argument --window-days: only valid for {', '.join(repr(s) for s in _WINDOW_SOURCES)}, got {args.source!r}"
        )
    if args.window_days is not None and args.window_days < 1:
        parser.error(f"argument --window-days: must be at least 1, got {args.window_days}")
    if args.fail_unevaluable and args.source not in _FAIL_UNEVALUABLE_SOURCES:
        parser.error(
            f"argument --fail-unevaluable: only valid for {', '.join(repr(s) for s in _FAIL_UNEVALUABLE_SOURCES)}, "
            f"got {args.source!r}"
        )
    if args.inv is not None and args.source not in (Source.DREAM_CHAIN.value, Source.CHAIN_COMPLETENESS.value):
        parser.error(
            f"argument --inv: only valid for {Source.DREAM_CHAIN.value!r} or "
            f"{Source.CHAIN_COMPLETENESS.value!r}, got {args.source!r}"
        )

    if args.groundtruth and args.dreams:
        parser.error("argument --dreams: not valid together with --groundtruth")

    if args.layers and (args.dreams or args.groundtruth):
        parser.error("argument --layers: not valid together with --dreams or --groundtruth")

    target = Path(".")

    if args.groundtruth:
        try:
            gt = factory.ground_truth(target)
        except Exception as exc:
            # Most DISPATCH entries are wrapped by `gather()`'s own
            # degrade_on_exception (`bmad-output-hygiene` is the exception:
            # no top-level net, DW-FU-9-2). This call goes straight through
            # -- a bad-but-present pixi.toml/CHANGELOG.md/SKILL.md raises
            # rather than degrading. Never a raw traceback here.
            print(f"could not gather ground truth: {exc}", file=sys.stderr)
            return 2
        print(json.dumps(gt, indent=2, sort_keys=True))
        return 0

    if args.dreams:
        findings = chain.gather_dreams_hygiene(target)
    elif args.layers:
        findings = board.gather_chain_layers_audit(target, args.project)
    elif args.source == Source.LEDGER_REGRESSION.value and (args.base is not None or args.head is not None):
        findings = ledger.gather(
            target,
            base=args.base or ORIGIN_MAIN,
            head=args.head or "HEAD",
        )
    elif args.source == Source.HUNK_SURVIVAL.value and (
        args.base is not None or args.head is not None or args.fail_unevaluable
    ):
        # The blocking Detectors step passes --fail-unevaluable with no --base/--head (doctor Story 78.2).
        findings = hunk_survival.gather(
            target,
            base=args.base or ORIGIN_MAIN,
            head=args.head or "HEAD",
            unevaluable_fails=args.fail_unevaluable,
        )
    elif args.source == Source.ID_MINT_COLLISION.value and (args.window_days is not None or args.fail_unevaluable):
        findings = id_mint_collision.gather(
            target,
            window_days=args.window_days or id_mint_collision.DEFAULT_WINDOW_DAYS,
            unevaluable_fails=args.fail_unevaluable,
        )
    elif args.fail_unevaluable:  # the two ticket gates: hunk-survival and id-mint-collision took the branches above
        gates = {Source.TICKET_TRACE.value: ticket_trace.gather, Source.SPEC_LINT.value: spec_lint.gather}
        findings = gates[args.source](target, unevaluable_fails=True)
    elif args.source == Source.LEDGER_DIRECTION.value and args.base is not None:
        if args.head is not None:
            parser.error(f"argument --head: not valid for {Source.LEDGER_DIRECTION.value!r}")
        findings = ledger.gather_direction(target, base_ref=args.base)
    else:
        findings = DISPATCH[args.source](target)

    if args.inv is not None:
        allowed = set(args.inv)
        findings = tuple(f for f in findings if f.evidence.get("inv") in allowed)

    if args.json:
        print(json.dumps([finding.to_json_dict() for finding in findings], indent=2))
    else:
        for finding in findings:
            print(f"[{finding.source.value}] {finding.check}: {finding.status.value} -- {finding.message}")

    return exit_code_for(findings)


if __name__ == "__main__":
    # check-layout drives a real browser and can hang; the retired
    # docs/dashboard/check_layout.py had this same suppress-and-130
    # handling directly in its own __main__ block.
    with contextlib.suppress(KeyboardInterrupt):
        sys.exit(main())
    sys.exit(EXIT_SIGINT)
