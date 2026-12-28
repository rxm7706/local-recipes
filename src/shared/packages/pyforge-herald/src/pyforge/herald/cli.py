"""The argparse CLI dispatcher (Story 1.1's skeleton; Epic 6 -- Stories
6.1/6.2/6.3/6.5 -- extends it with the ``progress``/``success``/``notice``
Moment subcommands, shared global flags, the operator-role write gate, and
inline help).

``deck``'s verbs derive, check, publish and export decks from their tracked
sources under ``presentations/``. The Claude Design verbs (``seed``,
``pull``, ``status``, ``watch`` and ``push``) retired on 2026-11-28 with the
Design bridge: standalone Claude Design closes on 2026-12-14, and the
repository is the only source of every deck (herald Story 67.3).
``progress``/``success``/``notice`` are all real as of Epics
8/9/10: each is local-storage-backed (``progress.py``/``claims.py``/
``notices.py``, all scaled down from the epics doc's live-database/
webhook/cron design per the 2026-08-08 scope decision -- see
``archive/docs/dreams/herald-moments-2-4-live-backend.md``), with an explicit CLI
command as the primary, operator-run record-creation path. Epic 13 (Story
13.4) added a second, HMAC-verified path -- ``webhook.py``'s
``on-ship``/``on-pr-close`` ASGI3 handlers, calling straight through to
the same ``progress.upsert``/``claims.create`` these CLI verbs call --
but that module has no subcommand here: it is mounted directly into an
ASGI host by whatever deploys it (Story 13.6), not dispatched through
this argparse tree.

**Dispatcher (Story 6.1, AD-11).** One ``herald`` entry point; every
subcommand routes through ``_route``. Exit-code shape, reconciled with
``errors.py``'s existing map rather than inventing a parallel one:

* ``0`` -- success, or ``--help``/``--version`` (argparse's own exit).
* ``1`` -- a usage problem short of "which subcommand" (no command given at
  all), or any ``HeraldError`` ``dispatch`` catches whose type
  ``errors.exit_code_for`` has not mapped to a more specific code (that
  covers Story 6.2's ``InvalidDateRangeError`` and Story 6.3's
  ``OperatorAuthorizationError`` -- both fall through the existing map's
  default, unchanged).
* ``2`` -- an ``argparse``-detected usage error: unknown subcommand,
  unknown flag, missing required positional. 100% ``argparse``'s own exit
  (never rewritten here) -- only ``_HeraldArgumentParser.error``'s human-
  readable *text* is customized, per Story 6.5's "names the problem,
  suggests --help" AC.
* ``130`` -- ``KeyboardInterrupt`` during a subcommand's own operation (the
  implementation notes' interrupt convention; ``errors.py`` has no entry
  for it because a ``KeyboardInterrupt`` is never a ``HeraldError``).

``dispatch`` (Story 1.4) remains AD-6's sole ``HeraldError`` catch point;
every write subcommand's ``operation`` closure below routes through it,
so a write-gate refusal
(``OperatorAuthorizationError``) or a bad ``--date-range``
(``InvalidDateRangeError``) gets the identical one-stderr-line/exit-code
treatment as any other ``HeraldError`` -- no parallel error-reporting path
was added for Epic 6.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import re
import sys
from collections.abc import Callable
from dataclasses import asdict
from datetime import UTC, date, datetime
from pathlib import Path

from pyforge.core.cli_output import align_json_options
from pyforge.core.flags import FlagOff, disabled_help, require

from . import (
    __version__,
    auth,
    claims,
    currency,
    deck_publish,
    deck_qa,
    deck_store,
    errors,
    history,
    notices,
    pptx_native,
    pptx_pipeline,
    progress,
    published,
    refresh,
    scheduler,
    sync_all,
)
from .claims import CLAIM_STATUSES

TOOL_NAME = "herald"

TOP_LEVEL_COMMANDS = ("deck", "progress", "success", "notice", "scheduler")
"""Every top-level subcommand this dispatcher knows, in help/error-message
order. Extending this tuple is the whole of what Story 6.1's "Moment 5"
extensibility promise (AD-20) asks of a future subcommand's wiring here."""

_UNRECOGNIZED_RE = re.compile(r"unrecognized arguments: (\S+)")
_INVALID_CHOICE_RE = re.compile(r"invalid choice: '([^']*)' \(choose from (.+)\)")


class _HeraldArgumentParser(argparse.ArgumentParser):
    """``argparse.ArgumentParser`` with one hook: every usage-error message
    is reworded to this CLI's own wording (Story 6.1's "unknown command
    'x'"/Story 6.2's "unknown flag '--x'"/Story 6.5's "suggests --help"
    ACs) before the same ``exit(2)`` ``argparse`` already performs.

    Exit codes are never touched here -- only the text. Because
    ``add_subparsers`` sets ``parser_class=type(self)`` (stdlib behavior),
    building the top-level parser as this class makes every subparser --
    ``deck``, ``deck qa``, ``progress``, ``success``, ``success
    publish``, ``notice``, ``notice author`` -- inherit the same wording
    with no per-parser wiring."""

    def error(self, message: str) -> None:
        self.print_usage(sys.stderr)
        print(f"{self.prog}: error: {_reword_usage_error(message)}", file=sys.stderr)
        print("See --help for available options.", file=sys.stderr)
        self.exit(2)


def _reword_usage_error(message: str) -> str:
    """``argparse``'s own usage-error text, reworded to this CLI's
    conventions. Falls back to the original message unchanged for any
    shape this function does not specifically recognize -- a message this
    function cannot improve is still a real usage error, not a bug to hide.

    The invalid-choice branch reads its "valid subcommands" list straight
    out of argparse's own ``(choose from ...)`` clause rather than
    hardcoding ``TOP_LEVEL_COMMANDS`` -- this hook fires for *every*
    subparsers level this CLI has (``herald <bogus>`` at the top, but also
    ``herald deck <bogus>``, ``herald success <bogus>``, ...), and only
    argparse itself knows which choices applied at whichever level raised.
    A hardcoded top-level list would have been silently wrong for every
    nested level."""
    match = _UNRECOGNIZED_RE.search(message)
    if match is not None:
        return f"unknown flag {match.group(1)!r}"
    match = _INVALID_CHOICE_RE.search(message)
    if match is not None:
        value, choices = match.groups()
        return f"unknown command {value!r}; valid subcommands: {choices}"
    return message


def _global_flags_parent() -> argparse.ArgumentParser:
    """Story 6.2's shared ``--json``/``--date-range``/``--station`` flags,
    as a ``parents=[...]`` template -- defined once, attached to every
    Moment subcommand (``progress``/``success``/``notice``) below, so a
    future Moment 5 subcommand reuses it rather than redeclaring the three
    flags by hand."""
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--json",
        "-j",
        action="store_true",
        help="machine-readable JSON output (no colorization)",
    )
    parent.add_argument(
        "--date-range",
        metavar="<start>..<end>",
        default=None,
        help="filter to a date range, e.g. 2026-08-01..2026-08-31 (YYYY-MM-DD)",
    )
    parent.add_argument(
        "--station",
        "-s",
        default=None,
        help="filter to one station, e.g. warden",
    )
    return parent


def _global_flags_parent_for_nested_subparser() -> argparse.ArgumentParser:
    """The same three flags as ``_global_flags_parent``, but with
    ``default=argparse.SUPPRESS`` -- for a SECOND-level subparser nested
    under a first-level one that already carries ``parents=[_global_flags_parent()]``
    (``notice list`` under ``notice``, both wanting ``--json`` et al).

    Regression: attaching a plain (non-suppressed) copy of these flags to
    ``notice list`` made ``herald notice list --json`` work, but broke
    ``herald notice --json list`` -- argparse's nested-subparsers action
    parses each level into its OWN fresh sub-namespace before merging it
    into the outer one, so ``list``'s own unset ``--json`` (default
    ``False``) silently overwrote the value `notice`'s own parser had
    already set to ``True``. With ``SUPPRESS``, an unset flag at the
    ``list`` level is simply absent from that merge instead of clobbering
    the outer value with a stale default -- verified against all three
    orderings (flag before the subcommand, after it, and absent)."""
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--json",
        "-j",
        action="store_true",
        default=argparse.SUPPRESS,
        help="machine-readable JSON output (no colorization)",
    )
    parent.add_argument(
        "--date-range",
        metavar="<start>..<end>",
        default=argparse.SUPPRESS,
        help="filter to a date range, e.g. 2026-08-01..2026-08-31 (YYYY-MM-DD)",
    )
    parent.add_argument(
        "--station",
        "-s",
        default=argparse.SUPPRESS,
        help="filter to one station, e.g. warden",
    )
    return parent


def _json_flag_for_nested_subparser() -> argparse.ArgumentParser:
    """``--json`` alone, suppressed as in ``_global_flags_parent_for_nested_subparser``, for a verb under
    ``success`` or ``notice`` (steward Story 22.8): the verb's own ``--json`` and its group's both ask for JSON."""
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--json",
        "-j",
        action="store_true",
        default=argparse.SUPPRESS,
        help="machine-readable JSON output (no colorization)",
    )
    return parent


def _prompts_to_stderr(as_json: bool) -> contextlib.AbstractContextManager[object]:
    """Under JSON a prompt, and its retry line, goes to stderr, so stdout holds the one object."""
    return contextlib.redirect_stdout(sys.stderr) if as_json else contextlib.nullcontext()


def _build_parser() -> _HeraldArgumentParser:
    parser = _HeraldArgumentParser(
        prog=TOOL_NAME,
        description=(
            "Herald's CLI -- derives, checks, publishes and exports the "
            "decks tracked under presentations/; also the Herald Moments 2-4 "
            "CLI (progress/success/notice)."
        ),
        epilog=(
            "examples:\n"
            "  herald deck sync-all --dry-run\n"
            "  herald progress --json\n"
            "  herald progress --station warden "
            "--date-range 2026-08-01..2026-08-31\n"
            "  herald success publish claim-123\n"
            "  herald scheduler run\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=False, metavar="command")
    deck = subparsers.add_parser("deck", help="manage decks")
    deck_subparsers = deck.add_subparsers(dest="deck_command", required=True)
    _publish_help = disabled_help(
        "publish each current export of a deck to object storage (CAP-54)",
        deck_publish.DECK_PUBLISH_FLAG,
    )
    publish = deck_subparsers.add_parser("publish", help=_publish_help, description=_publish_help)
    publish.add_argument("slug", help="deck slug, e.g. pyforge-herald")
    publish.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    publish.add_argument(
        "--dry-run",
        action="store_true",
        help="print what would upload; write nothing to the store",
    )
    publish.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    _exports_help = disabled_help(
        "read a deck's published export records from the store (CAP-54)",
        deck_publish.DECK_PUBLISH_FLAG,
    )
    exports = deck_subparsers.add_parser("exports", help=_exports_help, description=_exports_help)
    exports.add_argument("slug", help="deck slug, e.g. pyforge-herald")
    exports.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    exports.add_argument(
        "--json",
        "-j",
        action="store_true",
        help="machine-readable JSON output (required today)",
    )
    sync_all_parser = deck_subparsers.add_parser(
        "sync-all",
        help=(
            "refresh -> derive, in order, for every deck under presentations/ or one --slug, "
            "only where an input hash moved (CAP-36, CAP-66)"
        ),
    )
    sync_all_parser.add_argument(
        "--slug",
        default=None,
        help="sync only this deck, e.g. pyforge-warden (default: every deck)",
    )
    sync_all_parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    sync_all_parser.add_argument(
        "--dry-run",
        action="store_true",
        help="list the decks a run would sync (per deck: would-sync, or would-sync (facts)) without writing anything",
    )
    sync_all_parser.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    qa = deck_subparsers.add_parser(
        "qa",
        help="run visual-QA gates against a deck and print the report, JSON (Story 14.1)",
    )
    qa.add_argument("slug", help="deck slug, e.g. pyforge-warden")
    qa.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    qa.add_argument("--json", "-j", action="store_true", help="the same one JSON report the text prints")
    _hand_merge_help = disabled_help(
        "list what changed on each published artifact since its recorded version, given the "
        "files an operator session fetched; the refresh run's first step (CAP-66)",
        refresh.DECK_REFRESH_FLAG,
    )
    hand_merge = deck_subparsers.add_parser("hand-merge", help=_hand_merge_help, description=_hand_merge_help)
    hand_merge.add_argument("slug", help="deck slug, e.g. pyforge-herald")
    hand_merge.add_argument(
        "--fetched",
        type=Path,
        default=None,
        help="directory holding each fetched artifact as <name><source suffix>, and <name>.version",
    )
    hand_merge.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    hand_merge.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    _record_publish_help = disabled_help(
        "record a deck source the operator published as a Claude artifact: its url and version id, "
        "in presentations/<slug>/published.json (CAP-66)",
        refresh.DECK_REFRESH_FLAG,
    )
    record_publish = deck_subparsers.add_parser(
        "record-publish", help=_record_publish_help, description=_record_publish_help
    )
    record_publish.add_argument("slug", help="deck slug, e.g. pyforge-herald")
    record_publish.add_argument("--artifact", required=True, help="the artifact's name in the deck, e.g. poster")
    record_publish.add_argument("--source", type=Path, required=True, help="the deck source that was published")
    record_publish.add_argument("--url", required=True, help="the artifact's plain https://claude.ai/<path> link")
    record_publish.add_argument("--version", required=True, help="the version id the publish created")
    record_publish.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    record_publish.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    currency_help = (
        "judge every deck and herald docs page for structural drift; runs scripts/deck_currency.py "
        "and exits with its code (CAP-66)"
    )
    currency_parser = deck_subparsers.add_parser("currency", help=currency_help, description=currency_help)
    currency_parser.add_argument(
        "--deck",
        action="append",
        default=None,
        metavar="SLUG",
        help="judge only this deck (repeatable; herald-docs names herald's docs pages)",
    )
    currency_parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="the tree to judge (default: the checkout at or above the working directory)",
    )
    currency_parser.add_argument(
        "--json",
        "-j",
        action="store_true",
        help="print the check's one JSON report",
    )
    _history_help = disabled_help(
        "list every version git holds of a deck's outputs, or write them as they were at one commit (CAP-67)",
        history.DECK_HISTORY_FLAG,
    )
    history_parser = deck_subparsers.add_parser("history", help=_history_help, description=_history_help)
    history_parser.add_argument("slug", help="deck slug, e.g. pyforge-genesis")
    history_parser.add_argument(
        "--kind",
        choices=history.KIND_CHOICES,
        default=history.ALL,
        help="the outputs to list or write (default: all)",
    )
    history_parser.add_argument(
        "--at",
        default=None,
        metavar="COMMIT",
        help="write the outputs as they were at this commit (with --out)",
    )
    history_parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="directory --at writes into, keeping file names; never inside presentations/",
    )
    history_parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    history_parser.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    pptx_spec = deck_subparsers.add_parser(
        "pptx-spec",
        help=("parse a .pptx/.potx template into spec.json -- layouts + placeholders (Story 15.1, CAP-41)"),
    )
    pptx_spec.add_argument(
        "--template",
        type=Path,
        default=None,
        help="template path (default: PyForge's bundled default template)",
    )
    pptx_spec.add_argument(
        "-o",
        "--out",
        dest="out_path",
        type=Path,
        default=None,
        help="write spec.json here (default: print to stdout)",
    )
    pptx_spec.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    pptx_fill = deck_subparsers.add_parser(
        "pptx-fill",
        help=(
            "fill a content_plan.json into a .pptx/.potx template, "
            "producing a genuinely editable deck (Story 15.1, CAP-41)"
        ),
    )
    pptx_fill.add_argument("content_plan", type=Path, help="content_plan.json path")
    pptx_fill.add_argument(
        "--template",
        type=Path,
        default=None,
        help="template path (default: PyForge's bundled default template)",
    )
    pptx_fill.add_argument(
        "-o",
        "--out",
        dest="out_path",
        type=Path,
        required=True,
        help="output .pptx path",
    )
    pptx_fill.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    _pptx_native_help = disabled_help(
        "export the deck's current Marp source as a native editable .pptx (CAP-57)",
        pptx_native.DECK_EXPORT_NATIVE_FLAG,
    )
    pptx_native_parser = deck_subparsers.add_parser(
        "pptx-native",
        help=_pptx_native_help,
        description=_pptx_native_help,
    )
    pptx_native_parser.add_argument("slug", help="deck slug, e.g. pyforge-herald")
    pptx_native_parser.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing presentations/<slug>/ (default: cwd)",
    )
    pptx_native_parser.add_argument("--json", "-j", action="store_true", help="machine-readable JSON output")
    # Story 50.3: the deck group's help lists its verbs from the parser, so it cannot fall behind a new verb.
    deck_verbs = "/".join(deck_subparsers.choices)
    for choice in subparsers._choices_actions:
        if choice.dest == "deck":
            choice.help = f"manage decks ({deck_verbs})"

    global_flags = _global_flags_parent()

    progress_parser = subparsers.add_parser(
        "progress",
        parents=[global_flags],
        help="show or record progress (Moment 2)",
        description=(
            "Show progress records, or record one after a ship. Listing "
            "(no <station>, or --list) is read-only; --update writes and "
            "requires the operator role (AD-16)."
        ),
        epilog=(
            "examples:\n"
            "  herald progress\n"
            "  herald progress warden\n"
            "  herald progress warden --update --shipped 'Harness Policy' "
            "--compute-hours 3.5 --token-spend 42000 --wall-clock-hours 6\n"
            "  herald progress --list --station warden "
            "--date-range 2026-08-01..2026-08-31\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    progress_parser.add_argument(
        "station_arg",
        nargs="?",
        default=None,
        metavar="station",
        help="station to show (or, with --update, record progress for)",
    )
    progress_parser.add_argument(
        "--update",
        action="store_true",
        help="record today's progress for <station> (requires operator role)",
    )
    progress_parser.add_argument(
        "--list",
        action="store_true",
        help="list progress records (default when no <station> is given)",
    )
    progress_parser.add_argument(
        "--shipped",
        action="append",
        dest="shipped",
        metavar="<capability>",
        default=None,
        help="a shipped capability (repeatable; --update only)",
    )
    progress_parser.add_argument(
        "--compute-hours",
        type=float,
        default=None,
        help="compute hours (--update only)",
    )
    progress_parser.add_argument("--token-spend", type=int, default=None, help="token spend (--update only)")
    progress_parser.add_argument(
        "--wall-clock-hours",
        type=float,
        default=None,
        help="wall-clock hours (--update only)",
    )
    progress_parser.add_argument(
        "--unblock-narrative",
        default=None,
        help="unblock narrative (--update only; prompted interactively if omitted)",
    )

    success = subparsers.add_parser(
        "success",
        parents=[global_flags],
        help="manage success claims (Moment 3; publish requires operator role)",
        description=(
            "List, review, or publish success claims. Listing/review is "
            "read-only; create/publish/validate write local storage, and "
            "publish requires the operator role (AD-16)."
        ),
        epilog=(
            "examples:\n"
            "  herald success create warden --evidence-test-results "
            "https://example/tests\n"
            "  herald success review claim-123\n"
            "  herald success publish claim-123 --thesis 'Shipped X'\n"
            "  herald success list --status draft\n"
            "  herald success get claim-123\n"
            "  herald success validate claim-123\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    success.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing .herald/herald.db (default: cwd)",
    )
    success_subparsers = success.add_subparsers(dest="success_command", required=False, metavar="success_command")
    verb_json = _json_flag_for_nested_subparser()
    success_create = success_subparsers.add_parser(
        "create",
        parents=[verb_json],
        help=(
            "create a draft success claim from CLI flags (Story 9.2 -- "
            "scaled down from a CI webhook to an operator-run command)"
        ),
    )
    success_create.add_argument("project_name", help="the project name, e.g. 'Marshal S-1.10'")
    success_create.add_argument(
        "--shipped-date",
        metavar="YYYY-MM-DD",
        default=None,
        help="shipped date (default: today)",
    )
    success_create.add_argument(
        "--evidence-test-results",
        metavar="<url>",
        default=None,
        help="evidence link: test results",
    )
    success_create.add_argument(
        "--evidence-metrics",
        metavar="<url>",
        default=None,
        help="evidence link: metrics",
    )
    success_create.add_argument(
        "--evidence-adoption",
        metavar="<url>",
        default=None,
        help="evidence link: adoption signal",
    )
    success_create.add_argument(
        "--evidence-notice",
        metavar="<component>",
        default=None,
        help=(
            "evidence link: an operations notice's component name "
            "(Story 11.3 cross-Moment backlink; must already exist)"
        ),
    )
    success_review = success_subparsers.add_parser(
        "review", parents=[verb_json], help="show a draft claim's evidence before publishing"
    )
    success_review.add_argument("claim_id", help="the claim id to review")
    publish = success_subparsers.add_parser(
        "publish", parents=[verb_json], help="publish a success claim (requires operator role)"
    )
    publish.add_argument("claim_id", help="the claim id to publish")
    publish.add_argument(
        "--thesis",
        default=None,
        help="the published thesis text (required if the claim has none yet)",
    )
    success_list = success_subparsers.add_parser(
        "list", parents=[verb_json], help="list success claims (same as `herald success` with no subcommand)"
    )
    success_list.add_argument(
        "--status",
        choices=CLAIM_STATUSES,
        default=None,
        help="filter to one status (default: every status)",
    )
    success_get = success_subparsers.add_parser("get", parents=[verb_json], help="show full detail for one claim")
    success_get.add_argument("claim_id", help="the claim id")
    success_validate = success_subparsers.add_parser(
        "validate",
        parents=[verb_json],
        help=(
            "re-check evidence links for one claim or every claim (Story "
            "9.5 -- scaled down from a weekly cron to an operator-run check)"
        ),
    )
    success_validate.add_argument("claim_id", nargs="?", default=None, help="the claim id (omit with --all)")
    success_validate.add_argument("--all", action="store_true", help="re-validate every claim's evidence links")

    notice = subparsers.add_parser(
        "notice",
        parents=[global_flags],
        help="manage operational notices (Moment 4; author/publish/close/archive require operator role)",
        description=(
            "List, author, publish, close, or archive operational notices. "
            "Listing and `get` are read-only; author/publish/close/archive "
            "require the operator role (AD-16)."
        ),
        epilog=(
            "examples:\n"
            "  herald notice\n"
            "  herald notice list --category deprecation\n"
            "  herald notice author --type deprecation --component auth-api-v1 "
            '--what "..." --why "..." --migration "..." --deadline 2026-09-01\n'
            "  herald notice publish auth-api-v1\n"
            "  herald notice get auth-api-v1\n"
            '  herald notice close auth-api-v1 --reason "migration complete"\n'
            "  herald notice archive --rename old-name new-name\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    notice_subparsers = notice.add_subparsers(dest="notice_command", required=False, metavar="notice_command")

    notice_list = notice_subparsers.add_parser(
        "list",
        parents=[_global_flags_parent_for_nested_subparser()],
        help="list operational notices (read-only)",
    )
    notice_list.add_argument(
        "--category",
        choices=notices.NOTICE_TYPES,
        default=None,
        help="filter to one notice type",
    )
    notice_list.add_argument(
        "--status",
        choices=(*notices.NOTICE_STATUSES, "all"),
        default=None,
        help="filter to one lifecycle status (default: published + closed, no drafts)",
    )

    author = notice_subparsers.add_parser(
        "author", parents=[verb_json], help="author (or re-author a draft) notice (requires operator role)"
    )
    author.add_argument("--type", dest="notice_type", choices=notices.NOTICE_TYPES, default=None)
    author.add_argument("--component", default=None, help="the notice's component name")
    author.add_argument("--what", default=None)
    author.add_argument("--why", default=None)
    author.add_argument("--migration", default=None)
    author.add_argument("--deadline", default=None, help="YYYY-MM-DD (optional)")
    author.add_argument(
        "--reason-link",
        dest="reason_link",
        default=None,
        help="evidence URL (optional)",
    )
    author.add_argument(
        "--publish",
        action="store_true",
        help="publish immediately instead of leaving it a draft",
    )

    notice_publish = notice_subparsers.add_parser(
        "publish", parents=[verb_json], help="publish a draft notice (requires operator role)"
    )
    notice_publish.add_argument("component", help="the notice's component name")

    notice_get = notice_subparsers.add_parser(
        "get", parents=[verb_json], help="show one notice's full detail, following any rename redirect"
    )
    notice_get.add_argument("component", help="the notice's component name")

    notice_close = notice_subparsers.add_parser(
        "close", parents=[verb_json], help="close a published notice (requires operator role)"
    )
    notice_close.add_argument("component", help="the notice's component name")
    notice_close.add_argument("--reason", default=None, help="why it was closed (optional)")

    notice_archive = notice_subparsers.add_parser(
        "archive",
        parents=[verb_json],
        help="archive bookkeeping: record a rename redirect (requires operator role)",
    )
    notice_archive.add_argument(
        "--rename",
        nargs=2,
        metavar=("OLD", "NEW"),
        required=True,
        help="redirect OLD component's lookups to NEW (NEW must already have a notice)",
    )

    scheduler_parser = subparsers.add_parser(
        "scheduler",
        help="run the scheduled evidence-revalidation + progress-snapshot jobs (Story 13.5)",
        description=(
            "Compose evidence revalidation (`success validate --all`'s own "
            "call) and the progress snapshot export into one operator/"
            "cron-facing entry point. Both jobs run unconditionally on "
            "every invocation -- the ~weekly evidence-staleness window is "
            "enforced by the trigger's cadence (a cron entry), not by "
            "this command. Never requires the operator role: neither job "
            "creates or modifies claim/progress content, only refreshes "
            "derived state."
        ),
        epilog=("examples:\n  herald scheduler run\n  herald scheduler run --repo-root . --json\n"),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    scheduler_subparsers = scheduler_parser.add_subparsers(dest="scheduler_command", required=True)
    scheduler_run = scheduler_subparsers.add_parser(
        "run",
        help=("run both scheduled jobs once: revalidate every claim's evidence, then rewrite the progress snapshot"),
    )
    scheduler_run.add_argument(
        "--repo-root",
        type=Path,
        default=None,
        help="repo root containing .herald/herald.db (default: cwd)",
    )
    scheduler_run.add_argument(
        "--out-dir",
        type=Path,
        default=None,
        help=("directory to write progress.json into (default: <repo-root>/web/public)"),
    )
    scheduler_run.add_argument(
        "--json",
        "-j",
        action="store_true",
        help="machine-readable JSON output (no colorization)",
    )

    align_json_options(parser)  # every verb that takes --json also takes --format json, and the reverse (Story 144.1)
    return parser


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    parser = _build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        # argparse exits itself: --version/--help -> 0, usage error -> 2
        # (never 0). Surface its code as a return value -- a caught
        # variable, never an exit literal. A non-int code (argparse never
        # produces one under this parser config) falls back to 1 rather
        # than an int() crash.
        if exc.code is None:
            return 0
        if isinstance(exc.code, int):
            return exc.code
        return 1
    if args.command is None:
        # Not an argparse usage error (the top-level subparsers group is
        # deliberately not `required=True`, unlike `deck`'s own nested
        # group) -- Story 6.1's AC calls for exit 1 here, not argparse's 2.
        parser.print_usage(sys.stderr)
        print(
            f"{TOOL_NAME}: error: no command given; valid subcommands: {', '.join(TOP_LEVEL_COMMANDS)}",
            file=sys.stderr,
        )
        return 1
    try:
        return _route(args)
    except KeyboardInterrupt:
        return 130


def _route(args: argparse.Namespace) -> int:
    if args.command == "deck" and args.deck_command == "publish":
        return _run_deck_publish(args)
    if args.command == "deck" and args.deck_command == "exports":
        return _run_deck_exports(args)
    if args.command == "deck" and args.deck_command == "sync-all":
        return _run_deck_sync_all(args)
    if args.command == "deck" and args.deck_command == "qa":
        return _run_deck_qa(args)
    if args.command == "deck" and args.deck_command == "currency":
        return _run_deck_currency(args)
    if args.command == "deck" and args.deck_command == "history":
        return _run_deck_history(args)
    if args.command == "deck" and args.deck_command == "hand-merge":
        return _run_deck_hand_merge(args)
    if args.command == "deck" and args.deck_command == "record-publish":
        return _run_deck_record_publish(args)
    if args.command == "deck" and args.deck_command == "pptx-spec":
        return _run_deck_pptx_spec(args)
    if args.command == "deck" and args.deck_command == "pptx-fill":
        return _run_deck_pptx_fill(args)
    if args.command == "deck" and args.deck_command == "pptx-native":
        return _run_deck_pptx_native(args)
    if args.command == "progress":
        return _run_progress(args)
    if args.command == "success":
        success_command = getattr(args, "success_command", None)
        if success_command == "create":
            return _run_success_create(args)
        if success_command == "review":
            return _run_success_review(args)
        if success_command == "publish":
            return _run_success_publish(args)
        if success_command == "get":
            return _run_success_get(args)
        if success_command == "validate":
            return _run_success_validate(args)
        return _run_success_list(args)
    if args.command == "notice":
        notice_command = getattr(args, "notice_command", None)
        if notice_command == "author":
            return _run_notice_author(args)
        if notice_command == "publish":
            return _run_notice_publish(args)
        if notice_command == "get":
            return _run_notice_get(args)
        if notice_command == "close":
            return _run_notice_close(args)
        if notice_command == "archive":
            return _run_notice_archive(args)
        return _run_notice_list(args)
    if args.command == "scheduler" and args.scheduler_command == "run":
        return _run_scheduler_run(args)
    return 0


def _flag_off(exc: FlagOff, as_json: bool) -> int:
    """A flag-off refusal is exit 2 on stderr; under JSON it is the one object ``dispatch`` prints for an error."""
    if as_json:
        print(json.dumps({"tool": TOOL_NAME, "error": type(exc).__name__, "message": str(exc)}), file=sys.stderr)
    else:
        print(f"{TOOL_NAME}: {exc}", file=sys.stderr)
    return 2


def _deck_publish_flag_or_exit(as_json: bool) -> int | None:
    try:
        require(deck_publish.DECK_PUBLISH_FLAG)
    except FlagOff as exc:
        return _flag_off(exc, as_json)
    return None


def _run_deck_publish(args: argparse.Namespace) -> int:
    blocked = _deck_publish_flag_or_exit(args.json)
    if blocked is not None:
        return blocked
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        try:
            store = deck_store.open_deck_store()
        except deck_store.DeckStoreConfigurationError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        from pyforge.core.flags import read_boolean

        from pyforge.herald import twins as herald_twins
        from pyforge.herald.twins import TwinOriginError

        include_twins = read_boolean(herald_twins.DECK_VIEWER_FLAG, default=False)
        try:
            report = deck_publish.publish_deck(
                args.slug,
                repo_root=repo_root,
                store=store,
                dry_run=args.dry_run,
                include_twins=include_twins,
            )
        except TwinOriginError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        except FileNotFoundError as exc:
            raise errors.DeckUsageError(str(exc)) from exc
        except OSError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        except RuntimeError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        if args.json:
            payload = {
                "slug": args.slug,
                "dry_run": args.dry_run,
                "uploads": report.uploads,
                "skipped_objects": report.skipped_objects,
                "manifest_written": report.manifest_written,
            }
            print(json.dumps(payload))
            return
        verb = "would upload" if args.dry_run else "uploaded"
        manifest_note = (
            "manifest would change"
            if args.dry_run and report.manifest_written
            else "manifest updated"
            if report.manifest_written
            else "manifest unchanged"
        )
        print(
            f"publish {args.slug}: {report.uploads} object(s) {verb}, "
            f"{report.skipped_objects} unchanged; {manifest_note}"
        )

    return dispatch(operation, json_output=args.json)


def _run_deck_exports(args: argparse.Namespace) -> int:
    blocked = _deck_publish_flag_or_exit(args.json)
    if blocked is not None:
        return blocked
    if not args.json:
        print(f"{TOOL_NAME}: deck exports requires --json", file=sys.stderr)
        return 2
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()
    _ = repo_root  # reserved for a future repo-relative manifest check

    def operation() -> None:
        try:
            store = deck_store.open_deck_store()
        except deck_store.DeckStoreConfigurationError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        try:
            text = deck_publish.exports_as_json(args.slug, store=store)
        except FileNotFoundError as exc:
            # Story 54.1: an unknown slug is the usage error (exit 2) it is
            # on `deck publish`, not a plain `HeraldError` (exit 1).
            raise errors.DeckUsageError(str(exc)) from exc
        except OSError as exc:
            raise errors.DeckPublishError(str(exc)) from exc
        print(text, end="")

    return dispatch(operation, json_output=args.json)


def _run_deck_sync_all(args: argparse.Namespace) -> int:
    """``herald deck sync-all [--slug SLUG] [--dry-run]`` (Story 23.6,
    CAP-36 as amended 2026-11-28, CAP-66): refresh -> derive, in order, for
    every deck under ``presentations/`` (or just ``--slug``), deriving only
    where an input hash moved, printing one report line per deck and one
    ``published:`` line per artifact its ``published.json`` records.

    A single deck's own failure (a broken subprocess call, an unreadable
    export) is isolated into that deck's own report line rather than
    aborting the run (``sync_all``'s own module docstring) -- this command
    reports the fleet, it does not gate it, mirroring ``scheduler run``'s
    advisory exit-0 convention. Only an unknown ``--slug`` raises and
    reaches ``dispatch``'s usual non-zero exit."""
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        report = sync_all.sync_all(slug=args.slug, repo_root=repo_root, dry_run=args.dry_run)
        if args.json:
            decks = [
                {
                    "slug": deck.slug,
                    "labels": list(deck.labels()),
                    "published": [{"name": a.name, "version": a.version, "url": a.url} for a in deck.published],
                    "error": deck.error,
                }
                for deck in report.decks
            ]
            print(json.dumps({"decks": decks}))
            return
        if not report.decks:
            print("no decks found under presentations/")
            return
        for deck in report.decks:
            print(f"{deck.slug}: {', '.join(deck.labels())}")
            for artifact in deck.published:
                print(f"  published: {artifact.name} version {artifact.version} {artifact.url}")
            if deck.error is not None:
                print(f"  error: {deck.error}")

    return dispatch(operation, json_output=args.json)


def _refresh_flag_or_exit(as_json: bool) -> int | None:
    try:
        require(refresh.DECK_REFRESH_FLAG)
    except FlagOff as exc:
        return _flag_off(exc, as_json)
    return None


def _run_deck_hand_merge(args: argparse.Namespace) -> int:
    """``herald deck hand-merge <slug> [--fetched DIR] [--json]`` (CAP-66): the
    refresh run's first step. Lists each artifact ``published.json`` records --
    ``unchanged`` since its recorded version, ``edited`` (with a diff from the
    repository source to the fetched copy) or ``not-fetched``. It reads only the
    files an operator session saved; herald never calls claude.ai."""
    blocked = _refresh_flag_or_exit(args.json)
    if blocked is not None:
        return blocked
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        changes = published.changes_since(repo_root, args.slug, args.fetched)
        if args.json:
            print(json.dumps({"slug": args.slug, "artifacts": [c.to_dict() for c in changes]}, indent=2))
            return
        if not changes:
            print(f"{args.slug}: no published artifact recorded")
            return
        for change in changes:
            seen = f", fetched at version {change.fetched_version}" if change.fetched_version else ""
            print(f"{args.slug}: {change.name} {change.state} since version {change.version}{seen} ({change.url})")
            if change.diff:
                print(change.diff)

    return dispatch(operation, json_output=args.json)


def _run_deck_record_publish(args: argparse.Namespace) -> int:
    """``herald deck record-publish <slug> --artifact NAME --source PATH --url URL
    --version ID`` (CAP-66): after the operator publishes a deck source, record its
    url, version id and published hash in ``presentations/<slug>/published.json``."""
    blocked = _refresh_flag_or_exit(args.json)
    if blocked is not None:
        return blocked
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        row = published.record_publish(
            repo_root, args.slug, name=args.artifact, source=args.source, url=args.url, version=args.version
        )
        if args.json:
            payload = {"slug": args.slug, "artifact": row.name, "version": row.version, "url": row.url}
            print(json.dumps({**payload, "source": row.source}))
            return
        print(f"{args.slug}: recorded {row.name} version {row.version} ({row.url}) from {row.source}")

    return dispatch(operation, json_output=args.json)


def _run_deck_qa(args: argparse.Namespace) -> int:
    """``herald deck qa <slug> [--repo-root]`` (Story 14.1): runs
    ``deck_qa.DEFAULT_GATES`` (empty in this story) against ``slug`` and
    prints the report as one JSON object, through ``dispatch`` (AD-6).
    ``deck_qa.run`` is a fully local, offline computation over deck sources
    already on disk."""
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        report = deck_qa.run(slug=args.slug, repo_root=repo_root)
        print(json.dumps(deck_qa.to_dict(report)))

    return dispatch(operation, json_output=args.json)


def _run_deck_currency(args: argparse.Namespace) -> int:
    """``herald deck currency [--deck SLUG ...] [--root PATH] [--json]``
    (CAP-66, AD-24): the author's thin wrapper over
    ``scripts/deck_currency.py``. The script prints its own report; this
    returns its exit code (``0`` on a ``current`` or ``drifted`` verdict,
    ``2`` when the check cannot run), and a script that cannot be found or
    exits outside those two is a ``HeraldError`` through ``dispatch``."""
    outcome: dict[str, int] = {}

    def operation() -> None:
        outcome["code"] = currency.run(
            args.root,
            cwd=Path.cwd(),
            json_output=args.json,
            decks=args.deck or (),
        )

    code = dispatch(operation, json_output=args.json)
    return code if code != 0 else outcome.get("code", 0)


def _run_deck_history(args: argparse.Namespace) -> int:
    """``herald deck history <slug> [--kind KIND] [--json]`` and ``herald deck history <slug>
    --at COMMIT --out DIR [--kind KIND]`` (CAP-67): list every commit that changed each of the
    deck's outputs, renames followed, or write the outputs as they were at one commit, byte for
    byte, into a directory outside ``presentations/``. Git is read through ``pyforge.core.process``.
    With ``pyforge.herald.deck_history`` off it refuses with exit 2."""
    try:
        require(history.DECK_HISTORY_FLAG)
    except FlagOff as exc:
        return _flag_off(exc, args.json)
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        if (args.at is None) != (args.out is None):
            raise errors.DeckUsageError("--at and --out go together: --at COMMIT --out DIR")
        if args.at is not None:
            commit, written = history.write_at(repo_root, args.slug, args.at, args.out, kind=args.kind)
            if args.json:
                payload = {"slug": args.slug, "kind": args.kind, "commit": commit, "written": written}
                print(json.dumps(payload, default=lambda row: row.to_dict(), indent=2))
                return
            for row in written:
                print(f"{args.slug}: wrote {row.file} ({row.path} at {commit[:10]}, {row.bytes} bytes)")
            return
        listing = history.deck_history(repo_root, args.slug, kind=args.kind)
        if args.json:
            print(json.dumps(listing.to_dict(), indent=2))
            return
        if not listing.outputs:
            print(f"{args.slug}: no {args.kind} output in git")
            return
        for output in listing.outputs:
            for version in output.versions:
                print(f"{output.kind}  {version.sha}  {version.date}  {version.path}  {version.subject}")

    return dispatch(operation, json_output=args.json)


def _run_deck_pptx_spec(args: argparse.Namespace) -> int:
    """``herald deck pptx-spec [--template PATH] [-o out.json]`` (Story
    15.1, CAP-41): parse a ``.pptx``/``.potx`` template into ``spec.json``
    and print it (or write it with ``-o``). Fully local/offline, like
    ``_run_deck_qa``: it reads a template already on disk."""
    template_path = args.template if args.template is not None else pptx_pipeline.default_template_path()

    def operation() -> None:
        spec = pptx_pipeline.run_spec(template_path, out_path=args.out_path)
        if args.out_path is None:
            print(json.dumps(pptx_pipeline.spec_to_dict(spec)))
        elif args.json:
            print(json.dumps({"wrote": str(args.out_path)}))
        else:
            print(f"wrote {args.out_path}")

    return dispatch(operation, json_output=args.json)


def _run_deck_pptx_fill(args: argparse.Namespace) -> int:
    """``herald deck pptx-fill <content-plan.json> [--template PATH] -o
    out.pptx`` (Story 15.1, CAP-41): mechanically fill a content plan into a
    template, producing a genuinely editable ``.pptx`` (Design Notes: real
    ``text_frame``/``add_paragraph`` calls, never hand-written OOXML).
    Fully local/offline, same rationale as ``_run_deck_pptx_spec``."""
    template_path = args.template if args.template is not None else pptx_pipeline.default_template_path()

    def operation() -> None:
        pptx_pipeline.run_fill(template_path, args.content_plan, args.out_path)
        if args.json:
            print(json.dumps({"wrote": str(args.out_path)}))
            return
        print(f"wrote {args.out_path}")

    return dispatch(operation, json_output=args.json)


def _deck_pptx_native_flag_or_exit(as_json: bool) -> int | None:
    try:
        require(pptx_native.DECK_EXPORT_NATIVE_FLAG)
    except FlagOff as exc:
        return _flag_off(exc, as_json)
    return None


def _run_deck_pptx_native(args: argparse.Namespace) -> int:
    blocked = _deck_pptx_native_flag_or_exit(args.json)
    if blocked is not None:
        return blocked
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()

    def operation() -> None:
        result = pptx_native.export_native_pptx(args.slug, repo_root)
        if args.json:
            payload = {"wrote": str(result.output_path), "slide_count": result.slide_count}
            print(json.dumps({**payload, "marp_source": str(result.marp_source)}))
            return
        print(f"wrote {result.output_path} ({result.slide_count} slide(s) from {result.marp_source.name})")

    return dispatch(operation, json_output=args.json)


def _parse_date_range(raw: str) -> tuple[date, date]:
    """``<start>..<end>`` (``YYYY-MM-DD`` each) -> a ``(start, end)`` pair.

    Raises ``errors.InvalidDateRangeError`` (Story 6.2) on any shape that
    does not parse -- deliberately *not* an ``argparse`` ``type=``
    validator, which would exit ``2``; the AC calls for exit ``1`` here, so
    parsing happens post-parse, inside a ``dispatch``-wrapped ``operation``.
    Uses ``date.fromisoformat`` (a ``date``, never a ``datetime``) rather
    than ``datetime.strptime`` -- there is no time component or timezone to
    a date range, so there is no naive-datetime footgun to construct
    around."""
    parts = raw.split("..")
    problem = f"Invalid date format: {raw!r}; expected <start>..<end> as YYYY-MM-DD..YYYY-MM-DD"
    if len(parts) != 2:
        raise errors.InvalidDateRangeError(problem)
    start_raw, end_raw = parts
    try:
        start = date.fromisoformat(start_raw)
        end = date.fromisoformat(end_raw)
    except ValueError as exc:
        raise errors.InvalidDateRangeError(f"{problem} ({exc})") from exc
    if start > end:
        raise errors.InvalidDateRangeError(f"Invalid date range: {raw!r}; start ({start}) is after end ({end})")
    return start, end


def _progress_path() -> Path:
    """The local progress store, resolved against the cwd -- mirrors
    ``progress.py``'s own explicit-``Path``-argument convention (this is the
    one place that resolves it against a real repo root; ``progress.py``
    itself never assumes a cwd)."""
    return Path.cwd() / progress.DEFAULT_PROGRESS_PATH


def _validate_station(station: str) -> None:
    """Raises ``errors.HeraldError`` naming the unrecognized station and
    every known one, per Story 8.3's AC ("Station 'unknown' not found.
    Available: warden, atlas, marshal, ...")."""
    if station not in progress.STATIONS:
        raise errors.HeraldError(
            f"Station {station!r} not found. Available: "
            f"{', '.join(progress.STATIONS)}. Use --list to see recorded "
            f"stations."
        )


def _prompt_unblock_narrative(station: str, on_date: str, *, reader: Callable[[str], str] = input) -> str:
    """Story 8.2's scaled-down "operator prompted for the unblock
    narrative" AC: a plain text prompt (rather than the original webhook
    flow's draft-then-fill-in-later shape), reusing ``auth.confirm``'s
    injectable-``reader`` seam so a test never blocks on real stdin. A
    blank answer or ``EOFError`` records an empty narrative rather than
    aborting the whole update -- an operator without a narrative yet should
    still be able to record the rest of the ship."""
    try:
        answer = reader(f"Unblock narrative for {station} on {on_date} (blank for none): ")
    except EOFError:
        return ""
    return answer.strip()


def _format_progress_record(record: progress.Progress) -> str:
    capabilities = ", ".join(record.shipped_capabilities) or "(none)"
    return (
        f"station: {record.station}\n"
        f"date: {record.date}\n"
        f"shipped_capabilities: {capabilities}\n"
        f"compute_hours: {record.compute_hours}\n"
        f"token_spend: {record.token_spend}\n"
        f"wall_clock_hours: {record.wall_clock_hours}\n"
        f"unblock_narrative: {record.unblock_narrative or '(none)'}"
    )


def _run_progress_update(args: argparse.Namespace, station: str) -> None:
    """``herald progress <station> --update`` -- Story 8.2/8.3's write path
    (AD-16 names ``herald progress --update`` explicitly as a future
    operator-gated write in ``auth.py``'s own docstring). Records today's
    progress from explicit flags -- the scoped-down interpretation of the
    original AC's "extracted from bmad-loop journal / CI webhook payload"
    (see ``archive/docs/dreams/herald-moments-2-4-live-backend.md``)."""
    auth.require_operator_role(auth.resolve_auth_context(), action="herald progress --update")
    _validate_station(station)
    on_date = datetime.now(UTC).date().isoformat()
    with _prompts_to_stderr(args.json):
        narrative = (
            args.unblock_narrative
            if args.unblock_narrative is not None
            else _prompt_unblock_narrative(station, on_date)
        )
    record = progress.upsert(
        _progress_path(),
        station=station,
        date=on_date,
        shipped_capabilities=list(args.shipped) if args.shipped else [],
        compute_hours=args.compute_hours if args.compute_hours is not None else 0.0,
        token_spend=args.token_spend if args.token_spend is not None else 0,
        wall_clock_hours=(args.wall_clock_hours if args.wall_clock_hours is not None else 0.0),
        unblock_narrative=narrative,
    )
    if args.json:
        print(json.dumps(asdict(record)))
    else:
        print(f"Progress updated for {station}")


def _run_progress_show(args: argparse.Namespace, station: str) -> None:
    """``herald progress <station>`` -- the latest record for one station."""
    _validate_station(station)
    record = progress.latest_for_station(_progress_path(), station)
    if record is None:
        if args.json:
            print(json.dumps({"station": station, "record": None}))
        else:
            print(f"No progress recorded for {station}.")
        return
    if args.json:
        print(json.dumps(asdict(record)))
    else:
        print(_format_progress_record(record))


def _run_progress_list(args: argparse.Namespace) -> None:
    """``herald progress`` (bare) or ``herald progress --list`` -- every
    record matching the shared ``--station``/``--date-range`` filters,
    newest first. NDJSON with ``--json`` (Story 8.3's AC), a one-line
    summary per record otherwise."""
    if args.station is not None:
        _validate_station(args.station)
    date_range = _parse_date_range(args.date_range) if args.date_range is not None else None
    records = progress.list_records(_progress_path(), station=args.station, date_range=date_range)
    if args.json:
        for record in records:
            print(json.dumps(asdict(record)))
        return
    if not records:
        print("No progress records found.")
        return
    for record in records:
        print(
            f"{record.date}  {record.station}  "
            f"{len(record.shipped_capabilities)} capabilities  "
            f"compute={record.compute_hours}h  token_spend={record.token_spend}  "
            f"wall_clock={record.wall_clock_hours}h"
        )


def _run_progress(args: argparse.Namespace) -> int:
    """``herald progress`` (Moment 2, Stories 8.1-8.3). Three shapes:
    ``<station>`` (latest record), ``<station> --update`` (write, operator
    role required), and no station / ``--list`` (filtered listing,
    read-only). Listing never checks auth (AD-16); only ``--update`` does.

    ``--update`` with no positional station is a usage error, exit 2 (Story
    54.1): it used to fall through to the listing and exit 0 with nothing
    recorded. ``--station`` filters the listing; it never names the station
    ``--update`` writes."""
    if args.update and args.station_arg is None:
        print(
            f"{TOOL_NAME}: progress --update requires a station: herald progress <station> --update",
            file=sys.stderr,
        )
        return 2

    def operation() -> None:
        if args.station_arg is not None:
            if args.update:
                _run_progress_update(args, args.station_arg)
            else:
                _run_progress_show(args, args.station_arg)
        else:
            _run_progress_list(args)

    return dispatch(operation, json_output=args.json)


def _success_claims_path(args: argparse.Namespace) -> Path:
    """Resolve ``.herald/herald.db`` under ``args.repo_root`` (default:
    cwd) -- shared by every ``success`` subcommand handler below. Still
    named ``claims_path`` throughout: Story 13.3 moved the claims store
    into the shared database without changing any signature."""
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()
    return repo_root / claims.DEFAULT_CLAIMS_PATH


def _run_success_create(args: argparse.Namespace) -> int:
    """``herald success create <project>`` (Story 9.2, scaled down): the
    CLI-triggered replacement for the original spec's PR-close webhook --
    an operator supplies the fields the webhook payload would have carried
    (project name, shipped date, evidence links) directly as flags. No
    operator-role gate: creating a *draft* is the scaled-down equivalent of
    the webhook firing automatically, which the original spec never gated
    on a role either -- only *publishing* is gated (AD-16)."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        evidence = []
        if args.evidence_test_results:
            evidence.append(
                claims.Evidence(
                    type="test_results",
                    url=args.evidence_test_results,
                    label="test results",
                )
            )
        if args.evidence_metrics:
            evidence.append(claims.Evidence(type="metrics", url=args.evidence_metrics, label="metrics"))
        if args.evidence_adoption:
            evidence.append(claims.Evidence(type="adoption", url=args.evidence_adoption, label="adoption"))
        if args.evidence_notice:
            # Verify the referenced notice actually exists before citing it
            # -- `notices.get_notice` raises `errors.HeraldError` (caught by
            # `dispatch` like any other) naming the unresolved component,
            # rather than letting a claim silently cite a notice that was
            # never authored (or was mistyped).
            repo_root = args.repo_root if args.repo_root is not None else Path.cwd()
            notices.get_notice(repo_root, args.evidence_notice)
            evidence.append(
                claims.Evidence(
                    type="notice",
                    url=args.evidence_notice,
                    label=f"notice: {args.evidence_notice}",
                )
            )
        claim = claims.create(
            claims_path,
            project_name=args.project_name,
            shipped_date=args.shipped_date,
            evidence=evidence,
        )
        if args.json:
            print(json.dumps({"id": claim.id, "project_name": claim.project_name, "status": claim.status}))
            return
        print(f"created draft claim {claim.id} for {claim.project_name!r}")
        print(f"review with: herald success review {claim.id}")

    return dispatch(operation, json_output=args.json)


def _run_success_review(args: argparse.Namespace) -> int:
    """``herald success review <claim-id>`` (Story 9.2/9.3's review gate):
    read-only display of a claim's evidence, ahead of the operator-gated
    ``herald success publish``. Deliberately does not itself prompt to
    publish inline -- keeping ``publish`` as the sole path through
    ``auth.require_operator_role`` (Story 6.3's existing gate boundary)
    means there is exactly one place a bypass would have to defeat."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        claim = claims.read_one(claims_path, args.claim_id)
        if args.json:
            print(json.dumps(claims.to_dict(claim)))
            return
        print(f"claim {claim.id}: {claim.project_name} (status={claim.status})")
        print(f"shipped: {claim.shipped_date or '(unset)'}")
        print(f"thesis: {claim.thesis or '(none yet)'}")
        if claim.evidence:
            print("evidence:")
            for item in claim.evidence:
                mark = "validated" if item.validated else "unvalidated"
                print(f"  - [{item.type}] {item.label}: {item.url} ({mark})")
        else:
            print("evidence: (none)")
        if claim.status == "draft":
            print(f'to publish: herald success publish {claim.id} --thesis "..."')

    return dispatch(operation, json_output=args.json)


def _run_success_publish(args: argparse.Namespace) -> int:
    """``herald success publish <claim-id> [--thesis ...]`` -- Story 6.3's
    write-gated stub, now doing the real work (Story 9.3 + 9.5).
    ``auth.require_operator_role`` runs *before* anything else in
    ``operation``: a bypass would have to skip this call itself, not merely
    fail a check reachable after the "real" work already ran. Evidence
    links are validated via ``evidence.validate_for_publish`` (Story 6.4's
    shared protocol) inside ``claims.publish`` -- a broken link raises
    ``EvidenceLinkError`` before anything is persisted."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        auth.require_operator_role(auth.resolve_auth_context(), action="herald success publish")
        with _prompts_to_stderr(args.json):
            confirmed = auth.confirm("Continue? [Y/n] ")
        if not confirmed:
            if args.json:
                print(json.dumps({"id": args.claim_id, "published": False}))
                return
            print("aborted: publish not confirmed")
            return
        claim = claims.publish(claims_path, args.claim_id, thesis=args.thesis)
        if args.json:
            payload = {"id": claim.id, "project_name": claim.project_name, "shipped_date": claim.shipped_date}
            print(json.dumps({**payload, "published": True}))
            return
        print(f"published claim {claim.id} for {claim.project_name} on {claim.shipped_date}")

    return dispatch(operation, json_output=args.json)


def _run_success_list(args: argparse.Namespace) -> int:
    """``herald success`` with no subcommand, or ``herald success list``
    (Story 9.3): read-only listing over the claims store, optionally
    filtered by ``--status`` and/or the shared ``--date-range`` (matched
    against each claim's ``shipped_date``)."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        date_range = _parse_date_range(args.date_range) if args.date_range is not None else None
        status = getattr(args, "status", None)
        results = claims.list_claims(claims_path, status=status, date_range=date_range)
        if args.json:
            for claim in results:
                print(json.dumps(claims.to_dict(claim)))
        elif not results:
            print("success: no claims found")
        else:
            for claim in results:
                print(
                    f"{claim.id}  {claim.status:<9}  {claim.project_name}  "
                    f"{claim.shipped_date or '-'}  evidence={len(claim.evidence)}"
                )

    return dispatch(operation, json_output=args.json)


def _run_success_get(args: argparse.Namespace) -> int:
    """``herald success get <claim-id>`` (Story 9.3): full claim detail,
    read-only."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        claim = claims.read_one(claims_path, args.claim_id)
        if args.json:
            print(json.dumps(claims.to_dict(claim)))
            return
        print(f"id: {claim.id}")
        print(f"project_name: {claim.project_name}")
        print(f"status: {claim.status}")
        print(f"thesis: {claim.thesis or '(none)'}")
        print(f"shipped_date: {claim.shipped_date or '(unset)'}")
        print(f"created_at: {claim.created_at}")
        print(f"published_at: {claim.published_at or '(unset)'}")
        print(f"closed_at: {claim.closed_at or '(unset)'}")
        print(f"updated_at: {claim.updated_at}")
        print("evidence:")
        for item in claim.evidence:
            mark = "validated" if item.validated else "unvalidated"
            print(f"  - [{item.type}] {item.label}: {item.url} ({mark})")
        print("edit_history:")
        for version in claim.edit_history:
            print(f"  - {version.edited_at}: {version.thesis}")

    return dispatch(operation, json_output=args.json)


def _run_success_validate(args: argparse.Namespace) -> int:
    """``herald success validate <claim-id> | --all`` (Story 9.5, scaled
    down): the operator-run replacement for the original spec's weekly
    async re-validation cron -- re-checks evidence links via
    ``evidence.validate_link`` (never raises; this command's whole point is
    to surface breakage, not reject it) and updates
    ``validated``/``validated_at``."""
    claims_path = _success_claims_path(args)

    def operation() -> None:
        if bool(args.claim_id) == bool(args.all):
            raise errors.HeraldError("herald success validate: supply exactly one of <claim-id> or --all")
        if args.all:
            updated = claims.revalidate_all(claims_path)
        else:
            updated = [claims.revalidate(claims_path, args.claim_id)]
        if args.json:
            rows = [
                {"id": c.id, "valid": sum(1 for item in c.evidence if item.validated), "total": len(c.evidence)}
                for c in updated
            ]
            print(json.dumps({"claims": rows}))
        elif args.all:
            print(f"revalidated evidence for {len(updated)} claim(s)")
        else:
            (claim,) = updated
            broken = sum(1 for item in claim.evidence if not item.validated)
            total = len(claim.evidence)
            print(f"revalidated claim {claim.id}: {total - broken}/{total} evidence link(s) valid")

    return dispatch(operation, json_output=args.json)


def _notice_summary_line(notice: notices.Notice) -> str:
    deadline = f" (deadline {notice.deadline})" if notice.deadline else ""
    return f"[{notice.status}] {notice.type}/{notice.component}{deadline}"


def _notice_to_json(notice: notices.Notice, *, referenced_by: list[claims.Claim] = ()) -> dict:
    return {
        "type": notice.type,
        "component": notice.component,
        "what": notice.what,
        "why": notice.why,
        "migration": notice.migration,
        "deadline": notice.deadline,
        "reason_link": notice.reason_link,
        "status": notice.status,
        "path": notice.path,
        "created_at": notice.created_at,
        "published_at": notice.published_at,
        "closed_at": notice.closed_at,
        "closed_by": notice.closed_by,
        "close_reason": notice.close_reason,
        "revisions": list(notice.revisions),
        "referenced_by_claims": [
            {"id": c.id, "project_name": c.project_name, "status": c.status} for c in referenced_by
        ],
    }


def _run_notice_list(args: argparse.Namespace) -> int:
    """``herald notice`` (bare) or ``herald notice list`` -- read-only
    listing (Story 10.3/10.4/10.6). Draft notices are excluded unless
    ``--status draft``/``--status all`` was explicitly requested (Story
    10.6's AC: drafts are invisible by default, same as Success's
    draft/published distinction)."""
    category = getattr(args, "category", None)
    status = getattr(args, "status", None)

    def operation() -> None:
        date_range = _parse_date_range(args.date_range) if args.date_range is not None else None
        str_date_range = (date_range[0].isoformat(), date_range[1].isoformat()) if date_range is not None else None
        results = notices.list_notices(Path.cwd(), category=category, date_range=str_date_range, status=status)
        if args.json:
            print(json.dumps([_notice_to_json(n) for n in results]))
        elif not results:
            print("notice: no notices found")
        else:
            for notice in results:
                print(_notice_summary_line(notice))

    return dispatch(operation, json_output=args.json)


def _run_notice_author(args: argparse.Namespace) -> int:
    """``herald notice author`` (Story 10.2/10.4) -- Story 6.3's write gate,
    still the first thing this handler does, followed by an interactive
    prompt for any required field not given on the command line, then the
    usual ``Continue? [Y/n]`` confirmation before anything is written."""

    def operation() -> None:
        auth.require_operator_role(auth.resolve_auth_context(), action="herald notice author")
        with _prompts_to_stderr(args.json):
            notice_type = args.notice_type or _prompt(
                f"type ({'/'.join(notices.NOTICE_TYPES)})",
                validate=lambda v: v in notices.NOTICE_TYPES,
            )
            component = args.component or _prompt("component")
            what = args.what or _prompt("what")
            why = args.why or _prompt("why")
            migration = args.migration or _prompt("migration")
            deadline = args.deadline if args.deadline else _prompt("deadline (YYYY-MM-DD, optional)", required=False)
            confirmed = auth.confirm("Continue? [Y/n] ")
        reason_link = args.reason_link

        if not confirmed:
            if args.json:
                print(json.dumps({"authored": False}))
                return
            print("aborted: notice not authored")
            return
        notice = notices.author_notice(
            Path.cwd(),
            notice_type=notice_type,
            component=component,
            what=what,
            why=why,
            migration=migration,
            deadline=deadline or None,
            reason_link=reason_link,
            publish=args.publish,
        )
        if args.json:
            payload = {"authored": True, "component": notice.component, "status": notice.status}
            print(json.dumps({**payload, "path": notice.path}))
            return
        print(f"authored notice {notice.component!r} ({notice.status}) -> {notice.path}")

    return dispatch(operation, json_output=args.json)


def _run_notice_publish(args: argparse.Namespace) -> int:
    """``herald notice publish <component>`` (Story 10.2/10.6) -- draft ->
    published, gated the same as ``notice author``."""

    def operation() -> None:
        auth.require_operator_role(auth.resolve_auth_context(), action="herald notice publish")
        with _prompts_to_stderr(args.json):
            confirmed = auth.confirm("Continue? [Y/n] ")
        if not confirmed:
            if args.json:
                print(json.dumps({"component": args.component, "published": False}))
                return
            print("aborted: notice not published")
            return
        notice = notices.publish_notice(Path.cwd(), args.component)
        if args.json:
            print(json.dumps({"component": notice.component, "published": True}))
            return
        print(f"published notice {notice.component!r}")

    return dispatch(operation, json_output=args.json)


def _run_notice_get(args: argparse.Namespace) -> int:
    """``herald notice get <component>`` -- read-only full detail,
    following a rename redirect (Story 10.3). Also shows Story 11.3's
    cross-Moment backlink: every claim citing this notice as evidence
    (``claims.referenced_by_claims``, computed fresh from the claims store --
    not stored on the notice itself, see ``claims.py``'s module docstring).

    Passes ``notices.aliases_for``'s full alias set (the resolved name plus
    every old name that now redirects to it), not just the resolved name --
    a claim's evidence stores whatever name was cited at creation time,
    which may be a since-renamed old name; searching only the current
    resolved name would silently drop that claim from the backlink the
    moment a rename happens (regression, see spec-11-3's Review Triage
    Log)."""

    def operation() -> None:
        notice = notices.get_notice(Path.cwd(), args.component)
        aliases = notices.aliases_for(Path.cwd(), notice.component)
        referenced_by = claims.referenced_by_claims(
            Path.cwd() / claims.DEFAULT_CLAIMS_PATH, notice.component, aliases=aliases
        )
        if args.json:
            print(json.dumps(_notice_to_json(notice, referenced_by=referenced_by)))
        else:
            print(_notice_summary_line(notice))
            print(f"what: {notice.what}")
            print(f"why: {notice.why}")
            print(f"migration: {notice.migration}")
            print(f"path: {notice.path}")
            if referenced_by:
                print("referenced by claims:")
                for c in referenced_by:
                    print(f"  - {c.id}  {c.project_name}  ({c.status})")

    return dispatch(operation, json_output=args.json)


def _run_notice_close(args: argparse.Namespace) -> int:
    """``herald notice close <component> [--reason ...]`` (Story 10.6) --
    published -> closed, gated the same as ``notice author``. ``closed_by``
    is best-effort (see ``notices.py``'s module docstring on the operator-
    identity gap): the resolved auth context's role/source string when one
    is available, else ``notices.UNKNOWN_OPERATOR``."""

    def operation() -> None:
        context = auth.require_operator_role(auth.resolve_auth_context(), action="herald notice close")
        with _prompts_to_stderr(args.json):
            confirmed = auth.confirm("Continue? [Y/n] ")
        if not confirmed:
            if args.json:
                print(json.dumps({"component": args.component, "closed": False}))
                return
            print("aborted: notice not closed")
            return
        notice = notices.close_notice(
            Path.cwd(),
            args.component,
            reason=args.reason,
            closed_by=f"{context.role}:{context.source}",
        )
        if args.json:
            print(json.dumps({"component": notice.component, "closed": True}))
            return
        print(f"closed notice {notice.component!r}")

    return dispatch(operation, json_output=args.json)


def _run_notice_archive(args: argparse.Namespace) -> int:
    """``herald notice archive --rename OLD NEW`` (Story 10.3) -- file-based
    redirect bookkeeping only (no HTTP redirect; no server exists to serve
    one), gated the same as ``notice author``."""

    def operation() -> None:
        auth.require_operator_role(auth.resolve_auth_context(), action="herald notice archive")
        old_component, new_component = args.rename
        with _prompts_to_stderr(args.json):
            confirmed = auth.confirm(f"Redirect {old_component!r} -> {new_component!r}? [Y/n] ")
        if not confirmed:
            if args.json:
                print(json.dumps({"old": old_component, "new": new_component, "recorded": False}))
                return
            print("aborted: redirect not recorded")
            return
        notices.archive_rename(Path.cwd(), old_component, new_component)
        if args.json:
            print(json.dumps({"old": old_component, "new": new_component, "recorded": True}))
            return
        print(f"redirect recorded: {old_component!r} -> {new_component!r}")

    return dispatch(operation, json_output=args.json)


def _run_scheduler_run(args: argparse.Namespace) -> int:
    """``herald scheduler run`` (Story 13.5) -- the operator/cron-facing
    entry point composing ``scheduler.run_scheduled_jobs``'s two jobs
    (evidence revalidation, the progress snapshot export) into one
    invocation. Never gated on the operator role: mirrors ``success
    validate``'s own ungated behavior (AD-16) -- neither job creates or
    modifies claim/progress content, only refreshes derived state.

    ``--repo-root`` (default: the working directory) is the root holding
    the store both jobs read, ``<repo-root>/.herald/herald.db`` -- the
    repository root the operator runs ``herald`` from, which is what
    ``web/package.json``'s ``sync-progress`` and the how-tos pass. It is
    NOT this package's own directory.

    ``--out-dir`` defaults to ``<repo-root>/web/public``, joined onto that
    same root. The web dashboard reads its snapshot from this package's
    own ``web/public/`` (``scripts/export_progress_snapshot.py``'s default,
    which that dev-only script finds from its own file path -- a trick that
    resolves to nothing meaningful from an installed conda package, so
    this command does not use it). With ``--repo-root`` at the repository
    root the default is therefore a ``web/public`` directly under the
    repository, not the dashboard's: a caller who wants the dashboard
    updated passes ``--out-dir`` explicitly, as the crontab recipe in
    ``docs/how-to/record-progress-claims-and-notices-with-herald.md`` does."""
    repo_root = args.repo_root if args.repo_root is not None else Path.cwd()
    out_dir = args.out_dir if args.out_dir is not None else repo_root / "web" / "public"
    claims_path = repo_root / claims.DEFAULT_CLAIMS_PATH
    progress_path = repo_root / progress.DEFAULT_PROGRESS_PATH

    def operation() -> None:
        try:
            result = scheduler.run_scheduled_jobs(claims_path=claims_path, progress_path=progress_path, out_dir=out_dir)
        except OSError as exc:
            raise errors.HeraldError(f"scheduler run failed: {exc}") from exc
        if args.json:
            print(
                json.dumps(
                    {
                        "claims_checked": result.claims_checked,
                        "broken_evidence_claim_ids": list(result.broken_evidence_claim_ids),
                        "records_aggregated": result.records_aggregated,
                        "snapshot_path": str(result.snapshot_path),
                    }
                )
            )
            return
        print(f"progress: {result.records_aggregated} record(s) aggregated -> {result.snapshot_path}")
        if result.broken_evidence_claim_ids:
            broken = ", ".join(result.broken_evidence_claim_ids)
            print(
                f"evidence: {result.claims_checked} claim(s) revalidated, "
                f"{len(result.broken_evidence_claim_ids)} with broken "
                f"evidence: {broken}"
            )
        else:
            print(f"evidence: {result.claims_checked} claim(s) revalidated")

    return dispatch(operation, json_output=args.json)


def _prompt(
    field: str,
    *,
    reader: Callable[[str], str] = input,
    required: bool = True,
    validate: Callable[[str], bool] | None = None,
) -> str:
    """A ``"<field>: "``-shaped prompt for any required notice field not
    given on the command line (Story 10.2's AC), mirroring ``auth.confirm``'s
    injectable-``reader`` convention so a test never blocks on real stdin.
    Re-prompts on an empty answer when ``required`` (default), or on an
    answer ``validate`` rejects; returns the first blank answer unchanged
    when ``required=False``."""
    while True:
        try:
            answer = reader(f"{field}: ").strip()
        except EOFError:
            answer = ""
        if not answer:
            if not required:
                return answer
            print(f"{field} is required.")
            continue
        if validate is not None and not validate(answer):
            print(f"invalid value for {field}.")
            continue
        return answer


def dispatch(operation: Callable[[], None], *, json_output: bool = False) -> int:
    """Run ``operation``, catching ``HeraldError`` at the CLI boundary
    (AD-6): every module raises, this is the sole place that catches.

    Writes one structured line to stderr (tool name, error type name,
    message -- embedded newlines and every other non-printable character
    flattened to spaces, so a multi-line message can never break the
    one-line contract for line-oriented consumers, and a server-relayed
    message carrying ANSI escapes or backspaces can never erase or spoof
    the structured prefix on a terminal) and returns
    ``errors.exit_code_for``'s mapped exit code; returns 0 when
    ``operation`` completes without raising. Wired to every ``deck`` verb and
    to ``progress``/``success``/``notice`` (Epic 6); also exercised directly
    in tests.

    ``json_output`` (Epic 6 review fix): callers that parsed ``--json``
    pass ``args.json`` through so a ``HeraldError`` on those paths renders
    as one JSON object on stderr instead of the plain-text line -- a
    ``--json`` caller parsing stderr as JSON on failure would otherwise get
    a parse error instead of the real one. Every verb takes ``--json``
    (steward Story 22.8) and passes it, ``deck exports`` among them, and a
    flag-off refusal renders the same way (``_flag_off``)."""
    try:
        operation()
    except errors.HeraldError as exc:
        flat = " ".join(str(exc).splitlines())
        message = "".join(ch if ch.isprintable() else " " for ch in flat)
        if json_output:
            print(
                json.dumps({"tool": TOOL_NAME, "error": type(exc).__name__, "message": message}),
                file=sys.stderr,
            )
        else:
            print(f"{TOOL_NAME}: {type(exc).__name__}: {message}", file=sys.stderr)
        return errors.exit_code_for(exc)
    return 0
