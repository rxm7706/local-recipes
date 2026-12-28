"""Steward's dispatcher — and the sole owner of the process exit code (AD-8).

``main()`` catches every way a duty can end and **projects** it to a documented
code. It never trusts a ``SystemExit`` raised inside a duty verbatim, and it
never lets an unexpected exception fall through to the interpreter's bare ``1``
— an undocumented ``1`` is indistinguishable from a duty that legitimately
failed, which is exactly the false signal a gate must not emit.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Sequence
from datetime import date
from pathlib import Path

from pyforge.core import planning_store
from pyforge.core.cli_output import align_json_options
from pyforge.core.cutover_root import resolve_flags_path
from pyforge.core.flags import FlagConfigError, FlagOff, disabled_help, require

from . import __version__
from .interfaces import Duty, DutyResult, NullDuty, json_requested

EXIT_OK = 0
EXIT_FAILED = 1  # a duty ran and reported ok=False — the ONLY legitimate 1
EXIT_USAGE = 2  # argparse convention
EXIT_INTERRUPTED = 130  # 128 + SIGINT
EXIT_INTERNAL = 70  # EX_SOFTWARE — a crash, never conflated with EXIT_FAILED

# budget's own triad (AD-6, FR-18): "no metered spend source configured" is
# the ONLY one implemented in v1 (no metering source exists — see budget.py's
# module docstring) — 0 (EXIT_OK) and EXIT_FAILED remain reserved for a
# FUTURE "under budget"/"over budget" comparison a later story would add
# once a real metered spend source exists; nothing in v1 ever returns those
# two codes FROM `budget check` specifically. `3` is picked simply because
# it is the next unused small integer after EXIT_USAGE(2) — not itself
# meaningful, just distinct and documented.
EXIT_BUDGET_NOT_CONFIGURED = 3

# Every code steward documents (contract.md § Exit codes). A `SystemExit` raised inside main() with an integer
# outside it is projected to EXIT_INTERNAL (Story 133.1): a duty must not exit (AD-8), and argparse raises 0 or 2.
_DOCUMENTED_EXITS = frozenset(
    {EXIT_OK, EXIT_FAILED, EXIT_USAGE, EXIT_BUDGET_NOT_CONFIGURED, EXIT_INTERNAL, EXIT_INTERRUPTED}
)

# The refusal code two flag-gated duties share, defined beside each duty and only requested through
# `DutyResult.details["exit_code"]` (main() acts on it): `ci.EXIT_CI_REFUSAL` (3, Story 99.3: the
# `ci` flag is off, or gh cannot read) and `pages_duty.EXIT_PAGES_REFUSAL` (3, Story 102.3:
# `pyforge.steward.pages_duty` is off; refused before any subprocess). Not imported here, so
# `steward --help` loads neither module.

_ISO_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")

# The first eight duties, by the epic that built each (`DUTIES` below names every one). `keys` (Epic 1), `deploy`
# (Epic 2), `provision` (Epic 3), `budget` (Epic 4, complete as of Story 4.3),
# `sync` (Epic 8, Story 8.1), `workspace` (Epic 13, Stories 13.1–13.2),
# `upgrade` (Epic 14, Stories 14.1–14.5, on v7 since 165.1 — pre-flight + apply + CAP-11 custom gate + CAP-12 pin fan-out + CAP-13 prove-landed),
# `suite` (Epic 15, Story 15.1 — CAP-21 pipeline-truth report),
# `init`/`shell-init`/`setup`/`initrepo`/`validate-fast` (Epic 17 — machine bootstrap),
# `revoke` (Epic 42, Story 42.2 — stop one runaway subject),
# `catalog` (Epic 60, Story 60.1 — the estate BMAD catalog config),
# `measure` (Epic 62, Story 62.2 — Build League measure catalog config),
# `load` (Epic 61, Story 61.1 — corridor transports, idempotent on batch sha + waybill;
#   Story 61.4 added the outbound default-deny slice+signer gate),
# `passport` (Epic 61, Story 61.2 — vendor work-passport identity, a fresh UUID per mint),
# `glass` (Epic 61, Story 61.3 — as-of glass over the inbound corridor, standup/shipped + flag-gated export),
# `quarantine` (Epic 61, Story 61.5 — missing-passport mint-then-reject shelf),
# `session` (Epic 63, Story 63.4 — one verdict for the session preconditions, run from every entry point).
# `preflight` (Epic 103, Story 103.6 / CAP-159 — verify-deferred, the catch-up for a touched-scope preflight).
# `pages` (Epic 102, Story 102.3 / CAP-168 — build/deploy/status of the one Pages workflow; replaced
#   `deploy dashboard` and `deploy status`).
DUTIES: tuple[str, ...] = (
    "keys",
    "deploy",
    "provision",
    "budget",
    "sync",
    "workspace",
    "upgrade",
    "suite",
    "init",
    "shell-init",
    "setup",
    "initrepo",
    "validate-fast",
    "restore",
    "revoke",
    "track",
    "guards",
    "cutover",
    "ledger-query",
    "catalog",
    "measure",
    "load",
    "passport",
    "glass",
    "quarantine",
    "session",
    "estate",
    "ci",
    "pages",
    "preflight",
)

_HELP = {
    "glass": (
        "as-of glass -- standup/shipped freshness over the inbound corridor "
        "(cites a waybill; empty on-time file fails; late drop leaves yesterday stale; "
        "unborn before the first waybill); export is a flag-gated CSV/markdown plugin "
        "(Story 61.3)"
    ),
    "catalog": (
        "estate BMAD catalog — check/list/render/pointers/ship/publish over catalog.yaml "
        "(backends + sources declared in config, git is the edit store; "
        "generated Claude/Codex marketplace manifests; ship vendors the snapshot through "
        "the default conda backend; publish requires a review record; render also writes "
        "the Frame index and browse list under docs/foundry/frames/; Stories 60.1–60.4)"
    ),
    "measure": (
        "Build League measure catalog — check/list over measures.yaml "
        "(on/off/archived config flip; new rows start off; archived ids cannot be reused; "
        "Story 62.2)"
    ),
    "load": (
        "extract corridor -- idempotent inbound/outbound file loads keyed by "
        "batch sha + waybill; transports declared in corridor.yaml (Story 61.1); "
        "outbound additionally requires --slice + --signer -- default deny "
        "(Story 61.4)"
    ),
    "passport": (
        "vendor work-passport identity -- mints a FRESH UUID per inbound key, "
        "never merges by Jira key or GitHub number (Story 61.2)"
    ),
    "quarantine": (
        "quarantine shelf for inbound rows without a passport -- mint during the "
        "configured window, then reject mint (Story 61.5)"
    ),
    "ledger-query": (
        "pluggable estate sprint ledger query & telemetry reporting, read from the "
        "ticket tree (built and dropped counted apart from done) "
        "(markdown/summary/json/table/sync-matrix/herald-facts/atlas-dataset/"
        "static-dossier/jira-csv/github-json; exporters flag-gated via --flag); "
        "every story carries a next field (done/running/ready/waits on .../"
        "blocked/?), filterable with --ready / --running"
    ),
    "keys": "credential lifecycle — encrypt/decrypt/rotate/list/audit/revoke/exec",
    "deploy": (
        "perimeter: sld:AD-5 shareability + daphne/nginx manifests; static: CAP-116/sld:AD-10 "
        "static-export publish (the Pages artifact itself is `steward pages`); "
        "nic: CAP-176 NKP bring-up on kind (behind pyforge.steward.nkp_deploy)"
    ),
    "provision": (
        "environment and substrate provisioning; non-module suite pieces "
        "follow the class-keyed playbook (see provision --help)"
    ),
    "budget": "cost budgeting and enforcement",
    "sync": "bidirectional GitHub Projects V2 <-> Jira Cloud reconciliation",
    "workspace": (
        "story-scoped scratch worktrees — start/ls/status/clean "
        "(single-repo or repo-set; own-worktrees-only; archive-not-delete)"
    ),
    "upgrade": (
        "BMAD move by pinned refs — bmad-core pre-flight (CAP-9), "
        "deliberate --apply through the Skills CLI (CAP-10), CAP-11 custom gate, "
        "pin-fan-out report (CAP-12), prove-landed single verdict (CAP-13); "
        "never edits foreign-station pin sites beyond documented loop-home "
        "relay refresh"
    ),
    "suite": (
        "bmad-suite channel product — pipeline-truth (CAP-21) reports "
        "upstream/recipe/channel/installed/wired for the {active} active suite packages "
        "with per-stage drift and fail-open probes; advance (CAP-22) chains "
        "autotick→build→test→publish→listing→reviewable PR (never auto-merged)"
    ),
    "init": (
        "machine readiness — one verdict per profile (desktop, container, pod, ocp, nkp) from the checks of "
        "docs/governance/machine-readiness.yaml, each failing check with its remedy and who may run it; "
        "read-only (Story 17.1, Story 135.1)"
    ),
    "shell-init": ("emit idempotent PATH/completions/env shell snippet to stdout for eval (Story 17.1)"),
    "setup": (
        "machine bootstrap — clone (when missing), pixi install, pre-commit hooks, .mcp.json (Story 17.2); "
        "behind pyforge.steward.machine_baseline also the machine baseline (Story 168.2)"
    ),
    "initrepo": (
        "onboard a pixi checkout — scaffold pyforge.toml when absent, materialize env, run validate-fast (Story 17.2)"
    ),
    "validate-fast": ("fast green gate — prereqs, environment.yaml sync, steward CLI smoke (Story 17.2)"),
    "restore": (
        "PostgreSQL restore drill — scratch DB + manifest count assertions "
        "(Story 41.1; operator full restore is docs/how-to/restore-operations.md)"
    ),
    "revoke": (
        "stop one runaway subject — revoke its queued Celery tasks and cancel its live supervisor runs (Story 42.2)"
    ),
    "track": (
        "assemble one tracked track.json per run from journal/gate-record/state "
        "(Story 53.3 / STEWRD-CAP-54); not a detector"
    ),
    "guards": (
        "Hub Guard library — catalog, spec lacking, source-ground (AD-8 copy); "
        "never a PR verdict (Story 53.4 / STEWRD-CAP-55)"
    ),
    "cutover": (
        "the capability ledger's generator and validator, and the root-of-record flag (CUTOVR-CAP-8, CUTOVR-CAP-9)"
    ),
    "session": (
        "one verdict for the session preconditions -- pixi/pyforge-guild, bmad-method drift, "
        "the token-economy kit + codegraph index, gh auth/rate-limit, the planning store's "
        "tickets, scribe reachability (STEWRD-CAP-5, Story 63.4); behind "
        "pyforge.steward.machine_baseline three advisory rows on the machine's own harness settings (Story 168.2)"
    ),
    "estate": (
        "policy-driven estate pin refresh — plan (dry-run), refresh (upgrade + restore + lock), "
        "reconcile (regenerate derived surfaces + spec-surface), status (journal); "
        "behind pyforge.steward.estate_refresh (Story 100.2 / CAP-167)"
    ),
    "ci": (
        "CI pause visibility — status (one table/json of every surface) and vars (gitignored snapshot) "
        "behind pyforge.steward.ci_pause_control (Story 99.3 / CAP-166 FR-39)"
    ),
    "pages": (
        "the one Pages workflow -- build (fleet-status input + pages-check + tree hash), deploy "
        "(gh workflow run pages.yml, names the run), status (live root, last run, registry verdict) "
        "behind pyforge.steward.pages_duty (Story 102.3 / CAP-168 FR-41)"
    ),
    "preflight": (
        "the pre-push preflight's catch-up — verify-deferred lists every run that left lanes to CI "
        "(scope touched: PYFORGE_PREFLIGHT_SCOPE, or pyforge.steward.preflight_ci_arbitrates) or skipped "
        "the preflight, then runs the full preflight on HEAD (Story 103.6 / CAP-159)"
    ),
}


# Story 31.1 / STEWRD-CAP-27: how each piece of the BMAD suite is installed is in install-class-playbook.md, which this
# text points at and does not repeat; native commands live there (and in install-matrix.md), never invented here. It
# names no piece: which are module-set rows changes, and the module set says it (Story 173.3).
# The companion sits where the fold (Story 164.4) left it: the initiative's ``pyforge-steward/`` folder (Story 165.5).
INSTALL_CLASS_PLAYBOOK = (
    planning_store.initiative_dir(Path(), "steward") / "pyforge-steward" / "install-class-playbook.md"
).as_posix()
_PROVISION_PLAYBOOK_EPILOG = (
    "The rows of the module set are the --module targets; --list-modules prints them. How each piece of the BMAD "
    "suite is installed, a row or not, is in the class-keyed playbook — pixi path, cited native wire, and steward "
    f"verb/task per class: {INSTALL_CLASS_PLAYBOOK}"
)


# Epic 114 (FTFLAG-CAP-7): one kill switch per pre-rule runtime capability the flag
# inventory reads for steward, each defaulting ON. A verb switch (Q3) keeps the duty or sub-verb listed in
# ``--help`` marked disabled and refuses with steward's usage code (``FlagOff`` -> ``EXIT_USAGE`` in ``main``);
# an invariant switch is wired the same way, so OFF never re-opens the defect the capability closed (operator
# ruling 2026-10-26, R3). Keys are spelled literally so the gate's orphan check and the retirement walk find them;
# every read goes through ``pyforge.core.flags``. No tree reads every switch ON with no read.
RETROFIT_DEFAULT = True
RETROFIT_KEY_VERBS: dict[str, tuple[tuple[str, ...], ...]] = {
    "pyforge.steward.budget": (("budget",),),  # CAP-4, Story 114.1
    "pyforge.steward.workspace_clean": (("workspace", "clean"),),  # CAP-107, Story 114.3
    "pyforge.steward.workspace_own_worktrees_only": (("workspace", "clean"),),  # CAP-108, Story 114.4
    "pyforge.steward.deploy_perimeter": (("deploy", "perimeter"),),  # CAP-114, Story 114.5
    "pyforge.steward.nkp_deploy": (("deploy", "nic"),),  # CAP-176, Story 118.1
    "pyforge.steward.setup_hooks": (("setup",),),  # CAP-154, Story 114.6
    "pyforge.steward.workspace_full_refs": (  # CAP-158, Story 114.7
        ("workspace", "start"),
        ("workspace", "status"),
        ("workspace", "clean"),
    ),
}


def _retrofit_verb_flags() -> dict[tuple[str, ...], tuple[str, ...]]:
    table: dict[tuple[str, ...], list[str]] = {}
    for key, paths in RETROFIT_KEY_VERBS.items():
        for path in paths:
            table.setdefault(path, []).append(key)
    return {path: tuple(keys) for path, keys in table.items()}


RETROFIT_VERB_FLAGS: dict[tuple[str, ...], tuple[str, ...]] = _retrofit_verb_flags()


# Set by ``main`` around one ``build_parser`` call: the switches are read for the listing only when help is asked
# for, so an ordinary invocation reads only its own duty's keys. Any other caller of ``build_parser`` (the docs
# generator) gets the unmarked listing.
_MARK_RETROFIT_HELP = False


def _build_parser_for(tokens: Sequence[str]) -> argparse.ArgumentParser:
    """``build_parser()`` with the Q3 listing marked when ``tokens`` ask for help (Epic 114)."""
    global _MARK_RETROFIT_HELP  # noqa: PLW0603 -- one build's listing mode
    _MARK_RETROFIT_HELP = any(token in {"-h", "--help"} for token in tokens)
    try:
        return build_parser()
    finally:
        _MARK_RETROFIT_HELP = False


def retrofit_help(path: tuple[str, ...], text: str) -> str:
    """``text`` marked disabled for each OFF switch that gates the duty or sub-verb at ``path`` (Q3: still listed)."""
    keys = RETROFIT_VERB_FLAGS.get(path, ())
    if not keys or not _MARK_RETROFIT_HELP:
        return text
    tree = resolve_flags_path()
    if tree is None:
        return text
    for key in keys:
        text = disabled_help(text, key, RETROFIT_DEFAULT, flags_path=tree)
    return text


def retrofit_verb_path(ns: argparse.Namespace) -> tuple[str, ...]:
    """The invoked path: the duty plus its ``<duty>_verb`` sub-verb when the parser set one."""
    duty = getattr(ns, "duty", None)
    if not isinstance(duty, str):
        return ()
    verb = getattr(ns, f"{duty}_verb", None)
    return (duty, verb) if isinstance(verb, str) else (duty,)


def require_retrofit_flags(ns: argparse.Namespace) -> None:
    """Raise ``FlagOff`` naming the first OFF switch that gates the invoked duty; return when every one reads ON."""
    path = retrofit_verb_path(ns)
    # A duty-level switch (``("budget",)``) gates every sub-verb of that duty; a sub-verb switch gates one.
    keys = tuple(dict.fromkeys((*RETROFIT_VERB_FLAGS.get(path[:1], ()), *RETROFIT_VERB_FLAGS.get(path, ()))))
    if not keys:
        return
    tree = resolve_flags_path()
    if tree is None:
        return
    for key in keys:
        require(key, RETROFIT_DEFAULT, flags_path=tree)


def _active_suite_count() -> int:
    """How many members ``suite pipeline-truth`` reports, read from its roster, so no help text types the number."""
    from .suite import ACTIVE_SUITE_PACKAGES

    return len(ACTIVE_SUITE_PACKAGES)


def _duty_help(name: str) -> str:
    """The duty's line of ``_HELP``, the suite's with its number of members."""
    return _HELP[name].format(active=_active_suite_count()) if name == "suite" else _HELP[name]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="steward",
        description="Steward — the Provisioner's station.",
    )
    parser.add_argument("--version", action="version", version=f"steward {__version__}")
    subs = parser.add_subparsers(dest="duty", metavar="{" + ",".join(DUTIES) + "}")
    for name in DUTIES:
        duty_help = retrofit_help((name,), _duty_help(name))
        duty_parser = subs.add_parser(name, help=duty_help, description=duty_help)
        if name == "keys":
            _add_keys_subparsers(duty_parser)
        elif name == "deploy":
            _add_deploy_subparsers(duty_parser)
        elif name == "provision":
            duty_parser.formatter_class = argparse.RawDescriptionHelpFormatter
            duty_parser.epilog = _PROVISION_PLAYBOOK_EPILOG
            _add_provision_subparsers(duty_parser)
        elif name == "budget":
            _add_budget_subparsers(duty_parser)
        elif name == "sync":
            _add_sync_subparsers(duty_parser)
        elif name == "workspace":
            _add_workspace_subparsers(duty_parser)
        elif name == "upgrade":
            _add_upgrade_subparsers(duty_parser)
        elif name == "suite":
            _add_suite_subparsers(duty_parser)
        elif name == "restore":
            _add_restore_subparsers(duty_parser)
        elif name == "revoke":
            _add_revoke_arguments(duty_parser)
        elif name == "track":
            _add_track_subparsers(duty_parser)
        elif name == "guards":
            _add_guards_subparsers(duty_parser)
        elif name == "cutover":
            _add_cutover_subparsers(duty_parser)
        elif name == "ledger-query":
            _add_ledger_query_subparsers(duty_parser)
        elif name == "catalog":
            _add_catalog_subparsers(duty_parser)
        elif name == "measure":
            _add_measure_subparsers(duty_parser)
        elif name == "load":
            _add_load_subparsers(duty_parser)
        elif name == "passport":
            _add_passport_subparsers(duty_parser)
        elif name == "glass":
            _add_glass_subparsers(duty_parser)
        elif name == "quarantine":
            _add_quarantine_subparsers(duty_parser)
        elif name == "session":
            _add_session_subparsers(duty_parser)
        elif name == "estate":
            _add_estate_subparsers(duty_parser)
        elif name == "ci":
            _add_ci_subparsers(duty_parser)
        elif name == "pages":
            _add_pages_subparsers(duty_parser)
        elif name == "preflight":
            _add_preflight_subparsers(duty_parser)
        elif name in ("init", "shell-init", "setup", "initrepo", "validate-fast"):
            duty_parser.add_argument(
                "--json",
                action="store_true",
                help="emit JSON instead of human-readable text",
            )
            if name == "init":
                duty_parser.add_argument(
                    "--profile",
                    action="append",
                    default=None,
                    metavar="NAME",
                    help=(
                        "the kind of work to check, repeatable: a profile of docs/governance/machine-readiness.yaml "
                        "(desktop, container, pod, ocp, nkp) with the profiles it requires, or `all` "
                        "(default: desktop)"
                    ),
                )
                duty_parser.add_argument(
                    "--class",
                    dest="check_class",
                    action="append",
                    default=None,
                    choices=("software", "configuration", "environment", "usable"),
                    help="run only the checks of this class, repeatable (with every check one of them needs)",
                )
                duty_parser.add_argument(
                    "--deep",
                    action="store_true",
                    help=(
                        "also run the checks marked deep: ask a cluster, and start one throwaway linux/amd64 "
                        "container, which pulls one small image; without it they report skipped and never block"
                    ),
                )
                duty_parser.add_argument(
                    "--list",
                    action="store_true",
                    help="print the profiles and their checks from the data file and probe nothing (every profile unless --profile)",
                )
                duty_parser.add_argument(
                    "--repo",
                    default=None,
                    metavar="PATH",
                    help="the checkout to judge (default: current repo root)",
                )
            if name == "setup":
                duty_parser.add_argument(
                    "--url",
                    default=None,
                    metavar="URL",
                    help="git remote to clone when --dest is missing (default: local-recipes GitHub URL)",
                )
                duty_parser.add_argument(
                    "--dest",
                    default=None,
                    metavar="PATH",
                    help="checkout destination (default: current repo root)",
                )
                duty_parser.add_argument(
                    "--env",
                    default=None,
                    metavar="NAME",
                    help="pixi environment to materialize (default: pyforge-guild)",
                )
                duty_parser.add_argument(
                    "--dry-run",
                    action="store_true",
                    help="run no step and write nothing: list what each step, and the machine baseline, would do",
                )
            if name in ("initrepo", "validate-fast"):
                duty_parser.add_argument(
                    "--repo",
                    default=None,
                    metavar="PATH",
                    help="pixi project root (default: current repo root)",
                )
                duty_parser.add_argument(
                    "--env",
                    default=None,
                    metavar="NAME",
                    help="pixi environment for CLI smoke (default: pyforge-guild)",
                )
    align_json_options(parser)  # every verb that takes --json also takes --format json, and the reverse (Story 144.1)
    return parser


# Story 75.1: the flag and the two scopes `keys exec` knows. keys.py owns the
# canonical constants (GHE_FLAG_KEY / GHE_SCOPES); they are repeated here as
# literals because this module must build the parser without importing keys.py
# (the lazy import keeps `steward --help` free of the keys module and its
# dependency chain), and a unit test pins the two copies equal.
_KEYS_EXEC_FLAG = "pyforge.steward.ghe_fleet_credentials"
_KEYS_EXEC_SCOPES = ("ghe-fleet-read", "ghe-fleet-pr-draft")
_KEYS_EXEC_HELP = "run a command with a scoped GitHub Enterprise token in its environment (the only delivery path)"


_JSON_HELP = "emit JSON instead of human-readable text"


def _json_flag(parser: argparse.ArgumentParser, *, under_a_parent_flag: bool = False) -> None:
    """A verb's ``--json`` (steward Story 22.9); ``align_json_options`` gives it ``--format json``. Under a parent
    that takes ``--json`` itself the default is ``SUPPRESS``, so the parent's spelling still reaches the verb."""
    default = argparse.SUPPRESS if under_a_parent_flag else False
    parser.add_argument("--json", action="store_true", default=default, help=_JSON_HELP)


def _add_keys_subparsers(keys_parser: argparse.ArgumentParser) -> None:
    """Add `encrypt`/`decrypt` verbs (Story 1.3) — the only CLI surface this
    story adds. Flag names deliberately mirror `age`'s own (`--recipient`/
    `-r`, `--identity`/`-i`, `--output`/`-o`).
    """
    keys_subs = keys_parser.add_subparsers(dest="keys_verb", metavar="{encrypt,decrypt,rotate,list,audit,revoke,exec}")

    encrypt = keys_subs.add_parser("encrypt", help="age-encrypt a file to a recipient")
    encrypt.add_argument("file", help="the plaintext file to encrypt")
    encrypt.add_argument("--recipient", "-r", required=True, help="the age public key to encrypt to")
    encrypt.add_argument("--output", "-o", required=True, help="path to write the encrypted file")
    _json_flag(encrypt)

    decrypt = keys_subs.add_parser("decrypt", help="age-decrypt a file with an identity")
    decrypt.add_argument("file", help="the age-encrypted file to decrypt")
    decrypt.add_argument("--identity", "-i", required=True, help="the age identity (secret key) file")
    decrypt.add_argument("--output", "-o", required=True, help="path to write the decrypted file")
    _json_flag(decrypt)

    rotate = keys_subs.add_parser("rotate", help="rotate an issued identity, re-encrypting every secret it protects")
    rotate.add_argument("--scope", required=True, help="the credential scope to rotate")
    rotate.add_argument("--new-identity", required=True, help="path to write the newly generated age identity")
    rotate.add_argument(
        "--inventory",
        default=None,
        help="path to keys-inventory.yaml (default: repo-root .steward/keys-inventory.yaml)",
    )
    _json_flag(rotate)

    list_ = keys_subs.add_parser("list", help="list known credential identities (never a secret value)")
    list_.add_argument(
        "--inventory",
        default=None,
        help="path to keys-inventory.yaml (default: repo-root .steward/keys-inventory.yaml)",
    )
    list_.add_argument("--json", action="store_true", help="emit JSON instead of a text table")

    audit = keys_subs.add_parser("audit", help="scan for host-unscoped credential attachment and/or plaintext secrets")
    audit.add_argument("--drift", action="store_true", help="scan for the historical host-unscoped-attachment shape")
    audit.add_argument(
        "--path",
        default=None,
        help="file to scan for --drift (default: the _http.py delegate module)",
    )
    audit.add_argument(
        "--secrets",
        default=None,
        metavar="PATH",
        help="file or directory to scan for plaintext-secret-shaped content",
    )
    audit.add_argument(
        "--inventory",
        default=None,
        help="path to keys-inventory.yaml to check for one payload serving both GHE scopes "
        "(default: repo-root .steward/keys-inventory.yaml; a clean result prints only when given)",
    )
    _json_flag(audit)

    revoke = keys_subs.add_parser("revoke", help="mark a credential retired and print manual remediation guidance")
    revoke.add_argument("--scope", required=True, help="the credential scope to revoke")
    revoke.add_argument(
        "--inventory",
        default=None,
        help="path to keys-inventory.yaml (default: repo-root .steward/keys-inventory.yaml)",
    )
    _json_flag(revoke)

    # Story 75.1 / Q3: the verb stays listed in --help, marked disabled, while its flag is off.
    # With no tree in reach the flag reads its default (off): mark it without a read, so `steward --help` outside a
    # checkout prints no WARN (marshal's `preserve` listing does the same).
    exec_help = (
        disabled_help(_KEYS_EXEC_HELP, _KEYS_EXEC_FLAG)
        if resolve_flags_path() is not None
        else f"{_KEYS_EXEC_HELP} [disabled: flag {_KEYS_EXEC_FLAG} is off]"
    )
    exec_ = keys_subs.add_parser("exec", help=exec_help, description=exec_help)
    exec_.add_argument(
        "--scope",
        required=True,
        choices=_KEYS_EXEC_SCOPES,
        help="which issued GitHub Enterprise identity to deliver (ghe-fleet-pr-draft is only for an approved proposal)",
    )
    exec_.add_argument(
        "--approval",
        default=None,
        metavar="REF",
        help="reference to the operator-approved proposal; required for ghe-fleet-pr-draft, "
        "journaled to keys-exec.log beside the inventory (never a secret)",
    )
    exec_.add_argument(
        "--inventory",
        default=None,
        help="path to keys-inventory.yaml (default: repo-root .steward/keys-inventory.yaml)",
    )
    exec_.add_argument(
        "argv",
        nargs=argparse.REMAINDER,
        metavar="COMMAND",
        help="after `--`: the command and its arguments to run; its environment carries GH_HOST and "
        "GH_ENTERPRISE_TOKEN (the ambient GitHub token variables are removed first)",
    )


def _add_restore_subparsers(restore_parser: argparse.ArgumentParser) -> None:
    """Story 41.1: ``restore --drill`` count verification against a backup."""
    restore_parser.add_argument(
        "--drill",
        action="store_true",
        help="restore into a scratch database and assert manifest row counts",
    )
    restore_parser.add_argument(
        "--backup-path",
        required=True,
        metavar="PATH",
        help="directory holding manifest.json (e.g. .../backup/base/latest)",
    )
    _json_flag(restore_parser)


def _add_revoke_arguments(revoke_parser: argparse.ArgumentParser) -> None:
    """Story 42.2: flags directly on the duty, mirroring `provision`/`restore`.

    No verb subcommand, because the spec's grammar is exactly
    `pyforge steward revoke --sub <id>` — inventing `revoke subject <id>`
    beside it would be a second spelling of one operation.
    """
    revoke_parser.add_argument(
        "--sub",
        required=True,
        metavar="ID",
        help="the assertion `sub` claim whose tasks and runs are revoked",
    )
    revoke_parser.add_argument(
        "--python",
        default=None,
        metavar="BIN",
        help=("interpreter that can import the platform's Django (default: the one running steward)"),
    )
    _json_flag(revoke_parser)


def _add_cutover_subparsers(cutover_parser: argparse.ArgumentParser) -> None:
    """Story 121.2 (CUTOVR-CAP-8, CUTOVR-CAP-9): plan / flip; apply is retired."""
    cutover_subs = cutover_parser.add_subparsers(dest="cutover_verb", metavar="{plan,flip}")
    plan = cutover_subs.add_parser(
        "plan",
        help="generate (--regenerate, --append) or validate (--check, the default) the capability ledger",
    )
    plan.set_defaults(plan_mode="check")
    plan_mode = plan.add_mutually_exclusive_group()
    plan_mode.add_argument(
        "--regenerate",
        dest="plan_mode",
        action="store_const",
        const="regenerate",
        help="rewrite the derived fields from the live Specs, keep the decided ones "
        "(behind pyforge.steward.cutover_ledger_write)",
    )
    plan_mode.add_argument(
        "--append",
        dest="plan_mode",
        action="store_const",
        const="append",
        help="add rows for new capabilities only (behind pyforge.steward.cutover_ledger_write)",
    )
    plan_mode.add_argument(
        "--check",
        dest="plan_mode",
        action="store_const",
        const="check",
        help="judge the ledger against the live Specs and the written rules; write nothing, exit 1 on a finding",
    )
    plan.add_argument(
        "--ledger",
        default=None,
        metavar="PATH",
        help="the ledger file (default: <repo root>/docs/foundry/capability-ledger.yaml)",
    )
    plan.add_argument("--json", action="store_true", help="print the report as JSON")
    flip = cutover_subs.add_parser(
        "flip",
        help=retrofit_help(("cutover", "flip"), "set pyforge.cutover_root (refuses if a loop is running)"),
    )
    flip.add_argument("--to", required=True, choices=("local-recipes", "foundry"))
    flip.add_argument("--flags", default=None, metavar="PATH")
    _json_flag(flip)


def _add_ledger_query_subparsers(parser: argparse.ArgumentParser) -> None:
    """Story 65.1: pluggable estate sprint ledger query parser.

    `--format` choices come from the formatter registry, never a copied list.
    """
    from .sprint_ledger_query import KNOWN_STATUSES, default_formatter_names

    parser.add_argument("--unimplemented", action="store_true", help="filter to stories whose status is not done")
    parser.add_argument("--unlinked", action="store_true", help="filter to stories missing Jira key or GitHub item ID")
    parser.add_argument(
        "--ready",
        action="store_true",
        help=(
            "filter to stories whose next is ready (get_runnable_backlog()'s predicate: "
            "backlog, every dep done); mutually exclusive with --running"
        ),
    )
    parser.add_argument(
        "--running",
        action="store_true",
        help=(
            "filter to stories with a live dispatch or loop run on them, per one "
            "'marshal watch --fleet' call (this checkout's own; when marshal is "
            "unreachable every candidate's next becomes '?' instead, so --running "
            "then matches nothing -- see next=? in other formats); mutually "
            "exclusive with --ready"
        ),
    )
    parser.add_argument("--station", default=None, metavar="NAME", help="filter by station name (e.g. pyforge-steward)")
    parser.add_argument(
        "--status",
        default=None,
        metavar="STATUS",
        help=f"comma-separated status filter; known: {', '.join(KNOWN_STATUSES)}",
    )
    parser.add_argument(
        "--epic", default=None, metavar="ID", help="filter by epic id within the scanned station(s) (e.g. 65)"
    )
    parser.add_argument("--search", default=None, metavar="TERM", help="search term across title, story_id, jira_key")
    parser.add_argument(
        "--format",
        default="markdown",
        choices=default_formatter_names(),
        help="output format (sync-matrix/herald-facts/atlas-dataset/static-dossier/jira-csv/github-json are flag-gated)",
    )
    parser.add_argument(
        "--output",
        default=None,
        metavar="PATH",
        help="write the payload ONLY to this file (stdout stays empty; one confirmation line on stderr)",
    )
    parser.add_argument(
        "--sync-postgres",
        action="store_true",
        help="mint Work Passport UUIDs and sync to PostgreSQL / Django ORM (needs --flag enable_postgres_sync=true)",
    )
    parser.add_argument(
        "--flag",
        action="append",
        default=None,
        metavar="NAME=VALUE",
        help="feature-flag override, repeatable (e.g. --flag enable_dossier_export=true or pyforge.steward.ledger_query_dossier_export=true); outranks the tree",
    )
    parser.add_argument(
        "--json",
        action="store_const",
        dest="format",
        const="json",
        default=argparse.SUPPRESS,
        help="the same as --format json",
    )


def _add_measure_subparsers(measure_parser: argparse.ArgumentParser) -> None:
    """Story 62.2: ``check`` (default) / ``list``; ``--measures-dir DIR`` overrides the tracked config."""
    measures_help = "directory holding measures.yaml (default: the tracked Build League catalog)"
    json_help = "emit JSON instead of human-readable text"
    measure_parser.add_argument("--measures-dir", default=None, metavar="DIR", help=measures_help)
    measure_parser.add_argument("--json", action="store_true", default=False, help=json_help)
    measure_subs = measure_parser.add_subparsers(
        dest="measure_verb",
        metavar="{check,list}",
    )
    check = measure_subs.add_parser(
        "check",
        help="validate measure declarations (new rows off, no archived id reuse)",
    )
    listing = measure_subs.add_parser("list", help="every measure with dimension, source, and state")
    for sub in (check, listing):
        sub.add_argument("--measures-dir", default=argparse.SUPPRESS, metavar="DIR", help=measures_help)
        sub.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help=json_help)


def _add_catalog_subparsers(catalog_parser: argparse.ArgumentParser) -> None:
    """Story 60.1: ``check`` (default) / ``list`` / ``render [--check]`` /
    ``pointers``; Story 60.2: ``publish``; Story 60.3: ``ship``; all
    ``--json``. Story 60.4 widens ``render`` (Frame index + browse list).
    ``--catalog DIR`` points at another catalog dir (default:
    ``src/shared/packages/pyforge-steward/catalog``).

    ``--catalog`` and ``--json`` are accepted both before and after the verb:
    the parent parser owns the defaults, and the verb subparsers redeclare
    them with ``default=argparse.SUPPRESS`` so an omitted flag never clobbers
    the parent's value (``steward catalog --json`` with the verb omitted, and
    ``steward catalog check --catalog DIR``, both parse).
    """
    catalog_help = "catalog directory holding catalog.yaml (default: the tracked estate catalog)"
    json_help = "emit JSON instead of human-readable text"
    catalog_parser.add_argument("--catalog", default=None, metavar="DIR", help=catalog_help)
    catalog_parser.add_argument("--json", action="store_true", default=False, help=json_help)
    catalog_subs = catalog_parser.add_subparsers(
        dest="catalog_verb",
        metavar="{check,list,render,pointers,ship,publish}",
    )
    check = catalog_subs.add_parser(
        "check",
        help="bind declared backends/sources to plugins, validate listings, detect manifest drift (default)",
    )
    listing = catalog_subs.add_parser("list", help="every listing with its source and trust tier")
    render = catalog_subs.add_parser(
        "render",
        help=(
            "regenerate .claude-plugin/marketplace.json + .agents/plugins/marketplace.json "
            "(estate catalog: also docs/foundry/frames/frame-index.yaml + browse.yaml)"
        ),
    )
    render.add_argument(
        "--check",
        action="store_true",
        help="report drift between the committed manifests and a fresh render; write nothing",
    )
    pointers = catalog_subs.add_parser(
        "pointers",
        help="print how the installer, Claude and Codex point at this catalog (edits nothing)",
    )
    ship = catalog_subs.add_parser(
        "ship",
        help="materialize the vendored snapshot and run the default (conda) ship backend",
    )
    ship.add_argument(
        "--backend",
        default=None,
        metavar="NAME",
        help="ship backend row from catalog.yaml (default: the one backend with state on)",
    )
    ship.add_argument(
        "--output",
        default=None,
        metavar="DIR",
        help=f"snapshot output directory (default: catalog/{'snapshot'})",
    )
    publish = catalog_subs.add_parser(
        "publish",
        help="append a reviewed module row to registry/estate.yaml (Story 60.2)",
    )
    publish.add_argument(
        "--listing",
        required=True,
        metavar="PATH",
        help="YAML listing draft (one upstream-format module row)",
    )
    publish.add_argument(
        "--review",
        required=True,
        metavar="PATH",
        help="steward review record YAML for the module",
    )
    publish.add_argument(
        "--dry-run",
        action="store_true",
        help="validate listing + review without writing registry/estate.yaml",
    )
    for sub in (check, listing, render, pointers, ship, publish):
        sub.add_argument("--catalog", default=argparse.SUPPRESS, metavar="DIR", help=catalog_help)
        sub.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help=json_help)


def _add_load_subparsers(load_parser: argparse.ArgumentParser) -> None:
    """Story 61.1: bare (report declared transports, default) / ``inbound`` /
    ``outbound``. ``--corridor``/``--json`` sit on the parent only — unlike
    ``catalog``'s before-and-after-the-verb UX, this story only needs them to
    parse in the conventional position, before the verb.

    Story 61.4: ``outbound`` additionally takes ``--slice``/``--signer``.
    Both default to ``""`` here (not argparse ``required=True``) so a
    missing one is a normal duty-level "refused" outcome (the I/O Matrix's
    "unsigned dump -> refused" row), never a hard usage error — the same
    choice this story's default-deny gate makes inside ``corridor.py``.
    """
    from .corridor import SIGNER_ROLE

    load_parser.add_argument(
        "--corridor",
        default=None,
        metavar="DIR",
        help="corridor directory holding corridor.yaml (default: the tracked estate corridor)",
    )
    load_parser.add_argument(
        "--json", action="store_true", default=False, help="emit JSON instead of human-readable text"
    )
    load_subs = load_parser.add_subparsers(dest="load_verb", metavar="{inbound,outbound}")
    for verb in ("inbound", "outbound"):
        help_text = f"load a {verb} extract, idempotent on batch sha + waybill"
        if verb == "outbound":
            help_text += " -- requires --slice + --signer (default deny, Story 61.4)"
        sub = load_subs.add_parser(verb, help=help_text)
        sub.add_argument("--file", required=True, metavar="PATH", help="the extract file to load")
        sub.add_argument("--waybill", required=True, metavar="LABEL", help="caller-supplied waybill label")
        sub.add_argument(
            "--transport",
            default="app-upload",
            metavar="NAME",
            help="declared transport name in corridor.yaml (default: app-upload)",
        )
        if verb == "outbound":
            sub.add_argument(
                "--slice",
                dest="slice_name",
                default="",
                metavar="NAME",
                help="the named slice this file carries -- required (default deny, Story 61.4)",
            )
            sub.add_argument(
                "--signer",
                default="",
                metavar="NAME",
                help=(
                    f"the recorded {SIGNER_ROLE} who authorized this outbound slice "
                    "-- required (default deny, Story 61.4)"
                ),
            )
        _json_flag(sub, under_a_parent_flag=True)


def _add_passport_subparsers(passport_parser: argparse.ArgumentParser) -> None:
    """Story 61.2: bare (refuses -- a verb is required) / ``mint``.
    ``--json`` sits on the parent only, mirroring ``load``'s parent-only
    placement.
    """
    passport_parser.add_argument(
        "--json", action="store_true", default=False, help="emit JSON instead of human-readable text"
    )
    passport_subs = passport_parser.add_subparsers(dest="passport_verb", metavar="{mint}")
    mint = passport_subs.add_parser("mint", help="mint a fresh vendor Work Passport UUID -- never merges by key")
    mint.add_argument("--vendor-id", required=True, metavar="NAME", help="the vendor this row belongs to")
    mint.add_argument("--jira-key", default=None, metavar="KEY", help="Jira issue key nickname (optional)")
    mint.add_argument("--github-item-id", default=None, metavar="ID", help="GitHub item ID nickname (optional)")
    mint.add_argument("--title", default="", metavar="TEXT", help="a human-readable title (optional)")
    _json_flag(mint, under_a_parent_flag=True)


def _add_quarantine_subparsers(quarantine_parser: argparse.ArgumentParser) -> None:
    """Story 61.5: bare (refuses) / ``admit`` / ``shelf``."""
    quarantine_parser.add_argument(
        "--json", action="store_true", default=False, help="emit JSON instead of human-readable text"
    )
    quarantine_parser.add_argument(
        "--corridor",
        default=None,
        metavar="DIR",
        help="corridor directory holding corridor.yaml (default: the tracked estate corridor)",
    )
    quarantine_subs = quarantine_parser.add_subparsers(dest="quarantine_verb", metavar="{admit,shelf}")
    admit = quarantine_subs.add_parser(
        "admit", help="admit an inbound row without a passport onto the quarantine shelf"
    )
    admit.add_argument("--vendor-id", required=True, metavar="NAME")
    admit.add_argument("--jira-key", default=None, metavar="KEY")
    admit.add_argument("--github-item-id", default=None, metavar="ID")
    admit.add_argument("--title", default="", metavar="TEXT")
    admit.add_argument(
        "--arrived-at",
        default=None,
        metavar="ISO8601",
        help="when the row arrived (default: now); used for the missing-passport window",
    )
    shelf = quarantine_subs.add_parser("shelf", help="list unlinked rows on the quarantine shelf")
    shelf.add_argument(
        "--include-linked",
        action="store_true",
        default=False,
        help="include rows a human has already linked",
    )
    for sub in (admit, shelf):
        _json_flag(sub, under_a_parent_flag=True)


def _add_glass_subparsers(glass_parser: argparse.ArgumentParser) -> None:
    """Story 61.3: bare (report standup/shipped, default) / ``export``.
    ``--json`` sits on the parent only, mirroring ``load``/``passport``'s
    parent-only placement.
    """
    from .glass import GLASS_EXPORT_FORMATS

    glass_parser.add_argument(
        "--json", action="store_true", default=False, help="emit JSON instead of human-readable text"
    )
    glass_subs = glass_parser.add_subparsers(dest="glass_verb", metavar="{export}")
    export = glass_subs.add_parser(
        "export", help="render a two-row standup/shipped table (needs --flag enable_glass_export=true)"
    )
    export.add_argument(
        "--format",
        default="markdown",
        choices=GLASS_EXPORT_FORMATS,
        help="output format (default: markdown)",
    )
    export.add_argument(
        "--flag",
        action="append",
        default=None,
        metavar="NAME=VALUE",
        help="feature-flag override, repeatable (e.g. --flag enable_glass_export=true)",
    )
    _json_flag(export, under_a_parent_flag=True)


def _add_track_subparsers(track_parser: argparse.ArgumentParser) -> None:
    """Story 53.3: ``assemble`` is the only verb (same shape as ``budget``)."""
    track_subs = track_parser.add_subparsers(dest="track_verb", metavar="{assemble}")
    assemble = track_subs.add_parser(
        "assemble",
        help="write one track.json from a run dir (journal, gate-record, state)",
    )
    assemble.add_argument(
        "--run-dir",
        required=True,
        metavar="DIR",
        help="dispatch-run or fixture directory containing journal/gate-record/state",
    )
    assemble.add_argument(
        "--out",
        required=True,
        metavar="PATH",
        help="destination track.json path",
    )
    _json_flag(assemble)


def _add_guards_subparsers(guards_parser: argparse.ArgumentParser) -> None:
    """Story 53.4: catalog / lacking / source-ground (not a detector)."""
    guards_subs = guards_parser.add_subparsers(dest="guards_verb", metavar="{catalog,lacking,source-ground}")
    catalog = guards_subs.add_parser("catalog", help="print the seven-category library")
    _json_flag(catalog)
    lacking = guards_subs.add_parser(
        "lacking",
        help="paper categories a Spec (or the library) still lacks",
    )
    lacking.add_argument(
        "--spec",
        default=None,
        metavar="PATH",
        help="SPEC.md with a hub_guards: list; omit to list library gaps",
    )
    _json_flag(lacking)
    ground = guards_subs.add_parser(
        "source-ground",
        help="AD-8 copy: require resolvable [source: path] on text (not a PR gate)",
    )
    ground.add_argument("--text", required=True, metavar="PATH", help="file to check")
    ground.add_argument(
        "--repo",
        default=None,
        metavar="DIR",
        help="repo root for citation resolution (default: cwd)",
    )
    _json_flag(ground)


def _add_deploy_subparsers(deploy_parser: argparse.ArgumentParser) -> None:
    """Add the `perimeter` and `static` verbs. `perimeter` (Story 9.5, CAP-114)
    validates and renders the `pyforge.steward.dashboard` Django app's
    deployment perimeter (sld:AD-5 shareability + daphne/nginx manifests).
    `static` (Story 9.7, CAP-116/sld:AD-10) writes a board as a self-contained
    static export to `docs/dashboard/<board>/index.html`, which lands
    through a pull request like any tracked file. Story 102.3 retired
    `dashboard` and `status` (the Pages artifact is `steward pages`); a call
    to either is a usage error.
    """
    deploy_subs = deploy_parser.add_subparsers(dest="deploy_verb", metavar="{perimeter,static,nic}")

    perimeter = deploy_subs.add_parser(
        "perimeter",
        help=retrofit_help(
            ("deploy", "perimeter"),
            "validate the sld:AD-5 cross-worker shareability of a dashboard "
            "deployment topology and render its daphne+nginx manifests (CAP-114)",
        ),
    )
    perimeter.add_argument(
        "--workers",
        type=int,
        default=1,
        metavar="N",
        help="daphne worker count (default: 1 — a single worker may use in-process backends, sld:AD-5)",
    )
    perimeter.add_argument(
        "--cache-backend",
        default="django.core.cache.backends.locmem.LocMemCache",
        metavar="DOTTED_PATH",
        help=(
            "dotted class path an adopter's Django CACHES setting would name "
            "(default: LocMemCache — single-worker only)"
        ),
    )
    perimeter.add_argument(
        "--channel-layer-backend",
        default="channels.layers.InMemoryChannelLayer",
        metavar="DOTTED_PATH",
        help=(
            "dotted class path an adopter's Django CHANNEL_LAYERS setting "
            "would name (default: InMemoryChannelLayer — single-worker only)"
        ),
    )
    perimeter.add_argument(
        "--trusted-address",
        action="append",
        metavar="ADDR",
        help="a trusted ingress peer address (repeatable) — required together with --output-dir",
    )
    perimeter.add_argument(
        "--tls-cert", metavar="PATH", help="path to the TLS certificate — required together with --output-dir"
    )
    perimeter.add_argument(
        "--tls-key", metavar="PATH", help="path to the TLS private key — required together with --output-dir"
    )
    perimeter.add_argument(
        "--output-dir",
        metavar="DIR",
        help="write the rendered daphne unit + nginx edge config here (omit for validation-only)",
    )
    perimeter.add_argument(
        "--app-db-role",
        metavar="ROLE",
        help=(
            "PostgreSQL role the dashboard app uses — required with --output-dir; "
            "rendered audit grants allow only SELECT and INSERT on the audit table"
        ),
    )
    perimeter.add_argument(
        "--audit-retention-db-role",
        metavar="ROLE",
        help=(
            "PostgreSQL role that runs audit retention — required with --output-dir; "
            "rendered audit grants grant it DELETE on the audit table only"
        ),
    )
    perimeter.add_argument(
        "--asgi-application",
        metavar="MODULE:ATTR",
        default=None,
        help=(
            "dotted ASGI import path for daphne's --proxy-headers target "
            "(default: myproject.asgi:application placeholder — replace by hand in the unit)"
        ),
    )
    _json_flag(perimeter)

    static_help = (
        "write a board as a self-contained static export (docs/dashboard/<board>/index.html) — "
        "CAP-116/sld:AD-10; the file lands through a pull request like any tracked file (no verb pushes)"
    )
    static = deploy_subs.add_parser("static", help=static_help, description=static_help)
    static.add_argument(
        "--board",
        required=True,
        metavar="SLUG",
        help=(
            "the board slug (filesystem-safe: ^[A-Za-z0-9_-]+$; also refused when "
            "docs/dashboard/<slug>/ is excluded by a .gitignore rule, since such a "
            "board could never be committed)"
        ),
    )
    static.add_argument(
        "--panel",
        action="append",
        metavar="LABEL=PATH",
        help="a pre-rendered HTML panel to embed verbatim (repeatable, in call order)",
    )
    static.add_argument(
        "--access-column",
        default=None,
        metavar="NAME",
        help=(
            "the board's declared access column, if any — refuses (sld:AD-10) rather than "
            "publishing, since static export cannot honor row-level access"
        ),
    )
    _json_flag(static)

    nic_help = retrofit_help(
        ("deploy", "nic"),
        "wrap nic validate|deploy|kubeconfig|outputs|destroy for an NKP cluster (CAP-176, Story 118.1)",
    )
    nic = deploy_subs.add_parser("nic", help=nic_help, description=nic_help)
    nic_subs = nic.add_subparsers(dest="deploy_nic_verb", metavar="{validate,up,kubeconfig,outputs,down}")
    config_help = "tracked NIC config (for example src/platform/deploy/nic/my-nebari-local.yaml)"
    for action, blurb in (
        ("validate", "run nic validate on the config"),
        ("up", "run nic deploy (cluster bring-up)"),
        ("kubeconfig", "run nic kubeconfig"),
        ("outputs", "run nic outputs"),
        ("down", "run nic destroy (tear down the cluster)"),
    ):
        sub = nic_subs.add_parser(action, help=blurb, description=blurb)
        sub.add_argument("-f", "--config", required=True, metavar="PATH", help=config_help)
        if action == "up":  # Story 118.9 (CAP-176): the operator's consent off local kind
            sub.add_argument("--yes", action="store_true", help="the operator's consent to a non-local-kind bring-up")
        _json_flag(sub)


def _add_provision_subparsers(provision_parser: argparse.ArgumentParser) -> None:
    """Add the `--list-modules`/`--module`/`--env`/`--runner`/`--list`/
    `--json`/`--verify`/`--prove-class-path` flags (Epic 3's four stories, plus Epic 6 Story
    6.1's `--module` and Story 6.2's `--list-modules`; Story 31.3 CAP-29 proof).

    Unlike `keys`/`deploy`, `provision` has no verb subcommands — every
    action is a flag directly on the `provision` duty parser, matching each
    story's own `steward provision --list-modules [--json]` / `--module
    <name> [--json]` / `--env <name>` / `--runner bmad-loop --env <name>` /
    `--list [--json]` / `--verify` shape verbatim.
    """
    # A module is its row in the module set (Story 165.3), so the help names that file and no list of names,
    # which would age; `--list-modules` prints the rows. The 6.x names and the conda packages' installers
    # they ran are gone (Story 173.2).
    provision_parser.add_argument(
        "--list-modules",
        action="store_true",
        help="list every module of the install record and the module set with its state (derived from the filesystem)",
    )
    provision_parser.add_argument(
        "--module",
        metavar="NAME",
        help=(
            "BMAD module to provision, by the name of its row in docs/governance/bmad-module-set.toml: "
            "the skills of the row that the lock does not hold are installed through the Skills CLI"
        ),
    )
    provision_parser.add_argument(
        "--prove-class-path",
        action="store_true",
        help=(
            "prove the documented fresh-clone class-path (CAP-29): "
            "method core installed, loop home script present, Skill Forge's skills present, the consented labs "
            "skills present, the Kedro-Viz producer (kedro-viz-export artifact), template N/A"
        ),
    )
    provision_parser.add_argument(
        "--plugin",
        metavar="NAME",
        help=(
            "plugin-path install class to provision one consented skill from, by name "
            "(supported: labs — the row of that name in the module set, bmad-labs/skills). See "
            "install-class-playbook.md"
        ),
    )
    provision_parser.add_argument(
        "--skill",
        metavar="NAME",
        help=("skill to install with --plugin labs (consent list: mcp-builder, slides-generator, release-please)"),
    )
    provision_parser.add_argument(
        "--env", metavar="NAME", help="pixi environment name (pixi.toml's [environments] table)"
    )
    provision_parser.add_argument(
        "--runner",
        choices=["bmad-loop"],
        help="retired (Story 5.1): it makes no loop home and answers with the marshal init command that does",
    )
    provision_parser.add_argument(
        "--list", action="store_true", help="list every environment in pixi.toml's [environments] table"
    )
    provision_parser.add_argument(
        "--json",
        action="store_true",
        help=("with --list, --module, --list-modules, --plugin, or --prove-class-path, emit JSON instead of text"),
    )
    provision_parser.add_argument(
        "--verify", action="store_true", help="check environment.yaml against pixi.toml (the PR CI sync gate)"
    )


def _add_budget_subparsers(budget_parser: argparse.ArgumentParser) -> None:
    """Add the `set`/`show`/`check` verbs (Epic 4, all three stories)."""
    budget_subs = budget_parser.add_subparsers(dest="budget_verb", metavar="{set,show,check}")

    set_ = budget_subs.add_parser("set", help="declare a machine-readable budget ceiling")
    set_.add_argument("--cap", required=True, help="<amount><currency>/<period>, e.g. '1500usd/month'")
    _json_flag(set_)

    show = budget_subs.add_parser("show", help="print the currently declared ceiling(s)")
    show.add_argument("--json", action="store_true", help="emit JSON instead of human-readable text")

    check = budget_subs.add_parser(
        "check", help="report whether spend is under the declared ceiling (v1: honest 'no data' only)"
    )
    _json_flag(check)


def _add_sync_subparsers(sync_parser: argparse.ArgumentParser) -> None:
    """Add the `reconcile` verb (Epic 8, Story 8.1) — the only verb this
    story defines. `--github-item`/`--jira-issue`/`--schedule` are mutually
    exclusive and one is required: `reconcile` resolves whichever identifier
    wasn't given via the other side's link field (see `sync.py`'s
    `reconcile` docstring); `--schedule` (Story 8.4, `trigger=schedule`,
    AD-1's default operating mode) instead bulk-enumerates every linked item
    on the board and reconciles each in one run (`sync.py`'s
    `reconcile_schedule_batch`).
    """
    sync_subs = sync_parser.add_subparsers(dest="sync_verb", metavar="{reconcile}")

    reconcile_ = sync_subs.add_parser("reconcile", help="re-read both linked items and converge the divergent side")
    identifier_group = reconcile_.add_mutually_exclusive_group(required=True)
    identifier_group.add_argument("--github-item", metavar="ID", help="GitHub Projects V2 item node ID")
    identifier_group.add_argument("--jira-issue", metavar="KEY", help="Jira issue key")
    identifier_group.add_argument(
        "--schedule",
        action="store_true",
        help=(
            "trigger=schedule: bulk-enumerate every linked item on the GitHub Projects V2 "
            "board and reconcile each in this one run"
        ),
    )
    reconcile_.add_argument(
        "--config",
        default=None,
        metavar="PATH",
        help="path to sync-config.yaml (default: repo-root .steward/sync-config.yaml)",
    )
    reconcile_.add_argument(
        "--dry-run", action="store_true", help="compute and report the decision — make no write calls"
    )
    _json_flag(reconcile_)


def _add_workspace_subparsers(workspace_parser: argparse.ArgumentParser) -> None:
    """Add `start`/`ls`/`status`/`clean` (Stories 13.1–13.4 / CAP-104..107 + set teardown)."""
    workspace_subs = workspace_parser.add_subparsers(dest="workspace_verb", metavar="{start,ls,status,clean}")

    start = workspace_subs.add_parser(
        "start",
        help=retrofit_help(("workspace", "start"), "create a scratch worktree and record it in bookkeeping"),
    )
    start.add_argument(
        "slug",
        help=(
            "story/task slug (single-repo branch name) or a repo-set feature "
            "slug from .steward/repo-sets.yaml projects.<slug>"
        ),
    )
    start.add_argument(
        "--from",
        dest="from_ref",
        default="origin/main",
        metavar="BRANCH",
        help="source ref to branch from (default: origin/main)",
    )
    start.add_argument("--json", action="store_true", help="emit JSON instead of the path")

    ls = workspace_subs.add_parser("ls", help="list tool-created scratch worktrees (bookkeeping only; cheap)")
    ls.add_argument("--json", action="store_true", help="emit JSON instead of a text table")

    status = workspace_subs.add_parser(
        "status",
        help=retrofit_help(
            ("workspace", "status"),
            "report dirty/clean, ahead/behind, merged? for owned worktrees "
            "(pays per-worktree git cost; optional slug or repo-set feature)",
        ),
    )
    status.add_argument(
        "slug",
        nargs="?",
        default=None,
        help=(
            "optional slug — owned worktree, or a repo-set feature (reports dirty/unpushed across every open member)"
        ),
    )
    status.add_argument("--json", action="store_true", help="emit JSON instead of text")

    clean = workspace_subs.add_parser(
        "clean",
        help=retrofit_help(
            ("workspace", "clean"), "archive-not-delete owned scratch worktrees (bmad-loop clean discipline)"
        ),
    )
    clean.add_argument(
        "slug",
        nargs="?",
        default=None,
        help=(
            "optional slug — single owned worktree, or a repo-set feature "
            "(refuses while any member is dirty; names the dirty member)"
        ),
    )
    clean.add_argument(
        "--merged-only",
        action="store_true",
        help=(
            "only archive worktrees whose branch is already merged into its source. "
            "A fresh branch whose tip is that source counts as merged and is archived too"
        ),
    )
    clean.add_argument(
        "--delete",
        action="store_true",
        help="drop gone or proven-landed workspaces without prompting or writing an archive",
    )
    clean.add_argument("--json", action="store_true", help="emit JSON instead of text")


def _add_ci_subparsers(ci_parser: argparse.ArgumentParser) -> None:
    ci_subs = ci_parser.add_subparsers(dest="ci_verb", required=True)
    status = ci_subs.add_parser("status", help="report pause state for every CI surface")
    status.add_argument("--json", action="store_true", help="emit ci-status-schema JSON")
    vars_p = ci_subs.add_parser("vars", help="read or refresh the gitignored ci-vars snapshot")
    vars_p.add_argument(
        "--refresh",
        action="store_true",
        help="fetch gh variable list and write .steward/ci-vars.json",
    )
    pause_p = ci_subs.add_parser("pause", help="pause a CI surface (dry run unless --yes)")
    pause_p.add_argument("target", help="registry row id or GitHub variable name")
    pause_p.add_argument("--reason", required=True, help="why CI is paused (required)")
    pause_p.add_argument(
        "--review-by",
        required=True,
        dest="review_by",
        metavar="YYYY-MM-DD",
        help="date to re-review the pause",
    )
    pause_p.add_argument(
        "--yes",
        action="store_true",
        help="perform gh variable set and update the registry (operator only)",
    )
    pause_p.add_argument(
        "--i-am-removing-a-merge-gate",
        action="store_true",
        dest="remove_merge_gate",
        help="allow pausing a gate: true row (ruling Q5)",
    )
    resume_p = ci_subs.add_parser("resume", help="resume a paused CI surface (dry run unless --yes)")
    resume_p.add_argument("target", help="registry row id or GitHub variable name")
    resume_p.add_argument(
        "--yes",
        action="store_true",
        help="perform gh variable delete and update the registry (operator only)",
    )
    for sub in (vars_p, pause_p, resume_p):
        _json_flag(sub)


def _add_pages_subparsers(pages_parser: argparse.ArgumentParser) -> None:
    """Story 102.3 (CAP-168): the three verbs of the Pages duty. No `required=True`: a bare
    `steward pages` names the verbs (AD-7's degrade)."""
    pages_subs = pages_parser.add_subparsers(dest="pages_verb", metavar="{build,deploy,status}")
    build = pages_subs.add_parser(
        "build",
        help=(
            "write docs-site/src/content/fleet-status.json from the ledgers, run pages-check, report the tree hash "
            "(never writes build.json unless --stamp)"
        ),
    )
    build.add_argument("--json", action="store_true", help="emit {exit, tree_hash, root, fleet_status}")
    build.add_argument("--dry-run", action="store_true", help="print what would run and run nothing")
    build.add_argument(
        "--stamp",
        action="store_true",
        help="after a green build, run scripts/pages_build_stamp.py as the workflow does (a local rehearsal)",
    )
    build.add_argument("--site-url", default=None, metavar="URL", help="the live site for --stamp (default: gh api)")
    deploy = pages_subs.add_parser(
        "deploy", help="trigger one run of .github/workflows/pages.yml on main and name it (gh workflow run)"
    )
    deploy.add_argument("--dry-run", action="store_true", help="print the gh argv lines and run nothing")
    deploy.add_argument("--wait", action="store_true", help="watch the run to the end and report the page url")
    _json_flag(deploy)
    status = pages_subs.add_parser(
        "status", help="read the live root, the last pages.yml run and the pages registry verdict"
    )
    status.add_argument("--json", action="store_true", help="emit the three blocks as JSON")
    status.add_argument(
        "--site-url",
        default=None,
        metavar="URL",
        help="the live site (default: gh api repos/{owner}/{repo}/pages --jq .html_url)",
    )


def _since_date(text: str) -> date:
    """``--since``: a date, exactly ``YYYY-MM-DD`` (AGENTS.md § Dates); anything else is a usage error."""
    if not _ISO_DATE.fullmatch(text):
        raise argparse.ArgumentTypeError(f"{text!r} is not a YYYY-MM-DD date")
    try:
        return date.fromisoformat(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{text!r} is not a date: {exc}") from exc


def _add_preflight_subparsers(preflight_parser: argparse.ArgumentParser) -> None:
    preflight_subs = preflight_parser.add_subparsers(dest="preflight_verb", required=True)
    verify = preflight_subs.add_parser(
        "verify-deferred",
        help=(
            "list the runs that deferred lanes to CI and the pushes that skipped the preflight, "
            "then run the full preflight on HEAD (exit 0 green, 1 red, 3 could not run)"
        ),
    )
    verify.add_argument(
        "--since",
        type=_since_date,
        default=None,
        metavar="YYYY-MM-DD",
        help="list only runs and pushes on or after this UTC date (default: every one journaled)",
    )
    _json_flag(verify)
    prove = preflight_subs.add_parser(
        "prove-row",
        help=(
            "prove a fixed deferred-work row's test fails without its fix and passes with it, in scratch worktrees "
            "(exit 0 proved, 1 not proved, 2 cannot be judged; Story 156.1 / CAP-186)"
        ),
    )
    prove.add_argument("row", metavar="DW-ID", help="the row's id, as its tracked ledger heading names it")
    prove.add_argument(
        "--station",
        metavar="NAME",
        default=None,
        help="the station whose ledger holds the row (row ids repeat across stations' ledgers)",
    )
    prove.add_argument("--json", action="store_true", help="print the report as one JSON document")
    prove.add_argument(
        "--per-hunk",
        action="store_true",
        help=(
            "also revert each judged hunk of the fix alone and run every node the row names against it; exit 1 on a "
            "hunk no test pins (Story 157.1)"
        ),
    )
    prove_all = preflight_subs.add_parser(
        "prove-rows",
        help=(
            "prove every fixed deferred-work row the branch resolves since its merge-base with origin/main (exit 0 "
            "every row proved or none resolved, 1 a row not proved, 2 a row cannot be judged; Story 157.2 / CAP-186)"
        ),
    )
    prove_all.add_argument("--per-hunk", action="store_true", help="judge every row hunk by hunk (Story 157.1)")
    prove_all.add_argument("--json", action="store_true", help="print the report as one JSON document")
    receipt = preflight_subs.add_parser(
        "receipt",
        help="the full preflight's receipt, the commit status pyforge/preflight-full (Story 156.2 / CAP-159)",
    )
    receipt_subs = receipt.add_subparsers(dest="receipt_verb", required=True)
    post = receipt_subs.add_parser(
        "post",
        help=(
            "post a green full run's recorded receipt once the commit is on origin "
            "(exit 0 posted, 1 not posted, 2 no green full run recorded that SHA)"
        ),
    )
    post.add_argument("--sha", required=True, metavar="SHA", help="the full commit SHA the green full run recorded")
    post.add_argument(
        "--wait",
        type=int,
        default=0,
        metavar="SECONDS",
        help="poll up to this long for the commit to reach origin before giving up (default: 0, one look)",
    )
    _json_flag(post)


def _add_estate_subparsers(estate_parser: argparse.ArgumentParser) -> None:
    estate_subs = estate_parser.add_subparsers(
        dest="estate_verb",
        metavar="{plan,refresh,reconcile,verify,realize,status}",
    )
    plan = estate_subs.add_parser("plan", help="dry-run upgrade through the pin policy")
    plan.add_argument("--json", action="store_true", help="emit plan JSON (estate-journal-schema plan shape)")
    plan.add_argument(
        "--due",
        action="store_true",
        help="exit non-zero when the last journal is older than 30 days or absent",
    )
    refresh = estate_subs.add_parser("refresh", help="run upgrade, restore losses, re-lock, journal")
    refresh.add_argument(
        "--transitive",
        action="store_true",
        help="also run pixi update after upgrade (operator-only; session hook denies agents)",
    )
    reconcile = estate_subs.add_parser(
        "reconcile",
        help="regenerate derived surfaces, run checks, reconcile spec-surface drift",
    )
    verify = estate_subs.add_parser(
        "verify",
        help="install default tier in a detached worktree and run CI lanes + realization probes",
    )
    verify.add_argument("--env", metavar="NAME", default=None, help="install and skip other environments")
    verify.add_argument("--lane", metavar="NAME", default=None, help="run one preflight or extra lane only")
    verify.add_argument("--probe", metavar="PACKAGE", default=None, help="run one realization-register probe only")
    verify.add_argument(
        "--all",
        action="store_true",
        help="install every [environments] entry, not only the default tier",
    )
    verify.add_argument(
        "--keep",
        action="store_true",
        help="leave the detached worktree on disk and print its path",
    )
    verify.add_argument(
        "--ignore-ci-pauses",
        action="store_true",
        help="run lanes that CI currently pauses (Story 99.5)",
    )
    verify.add_argument(
        "--budget-minutes",
        type=float,
        default=None,
        metavar="N",
        help="mark pixi install rows timed-out after N wall minutes",
    )
    realize = estate_subs.add_parser(
        "realize",
        help="re-apply side-effect installs for moved register rows (agents: --plan only)",
    )
    realize.add_argument(
        "--plan",
        action="store_true",
        help="print due rows only; write no realize, probe, or journal",
    )
    realize.add_argument(
        "--yes",
        action="store_true",
        help="run operator-gated realize steps (session hook denies agents)",
    )
    realize.add_argument(
        "--all",
        action="store_true",
        help="every register row (still honors operator gates unless --yes)",
    )
    realize.add_argument(
        "--journal",
        metavar="PATH",
        default=None,
        help="estate refresh journal (default: latest under .steward/estate-refresh/)",
    )
    for sub in (refresh, reconcile, verify, realize):
        _json_flag(sub)
    status = estate_subs.add_parser("status", help="print the last estate refresh journal")
    status.add_argument("--json", action="store_true", help="emit JSON")
    status.add_argument("--all", action="store_true", help="print every journal, not just the last")


def _add_session_subparsers(session_parser: argparse.ArgumentParser) -> None:
    """Add ``check`` (Story 63.4 — one verdict for the session preconditions)."""
    session_subs = session_parser.add_subparsers(dest="session_verb", metavar="{check}")

    check = session_subs.add_parser(
        "check",
        help="gather the eight session-precondition findings (and the machine baseline's three advisory rows)"
        " and report one verdict",
    )
    check.add_argument(
        "--repo",
        default=None,
        metavar="PATH",
        help="pixi project root (default: current repo root)",
    )
    check.add_argument(
        "--project",
        default=None,
        metavar="SLUG",
        help="active BMAD project slug for the ticket-store check (default: BMAD_ACTIVE_PROJECT)",
    )
    check.add_argument("--json", action="store_true", help="emit JSON instead of text")


def _add_upgrade_subparsers(upgrade_parser: argparse.ArgumentParser) -> None:
    """Add ``bmad-core`` (14.1–14.3, on v7 since 165.1), ``pin-fan-out`` (14.4), ``prove-landed`` (14.5)."""
    upgrade_subs = upgrade_parser.add_subparsers(
        dest="upgrade_verb", metavar="{bmad-core,pin-fan-out,prove-landed,verify}"
    )
    bmad_core = upgrade_subs.add_parser(
        "bmad-core",
        help=(
            "pre-flight (default) of a move of the BMAD module set to a pinned ref, or the deliberate --apply that "
            "installs it through the Skills CLI on a review branch and holds the tree to the lock check"
        ),
    )
    bmad_core.add_argument(
        "--target",
        default=None,
        metavar="REF",
        help=(
            "the ref the moved rows go to: a release tag or a full commit, never a branch name (required for the "
            "pre-flight and for the add form of --apply)"
        ),
    )
    bmad_core.add_argument(
        "--source",
        action="append",
        default=None,
        metavar="NAME",
        help=(
            "a row of docs/governance/bmad-module-set.toml that moves (repeatable; default: every "
            "bmad-code-org/BMAD-METHOD row); one repository per move"
        ),
    )
    bmad_core.add_argument(
        "--target-tree",
        default=None,
        metavar="DIR",
        help=(
            "a checkout of the rows' repository at --target to read the target's records from (retired.toml, "
            "customize.toml, bmod.toml, migration-*.toml); default: fetched by git into a temporary folder"
        ),
    )
    bmad_core.add_argument(
        "--apply",
        action="store_true",
        help=(
            "CAP-10 deliberate apply on a committed tree, never on main, on a new review branch: the add form "
            "writes the moved rows' ref and skill names into the module set and installs them with the Skills CLI "
            "the locked bmad-method package carries (DO_NOT_TRACK=1, stdin closed, the module set's install "
            "ids); then setup with the tracked answers, the override check and the lock check, each of which "
            "stops it"
        ),
    )
    bmad_core.add_argument(
        "--restore",
        action="store_true",
        help="with --apply: restore the skills from the lock by the frozen form (install --frozen-lockfile)",
    )
    bmad_core.add_argument(
        "--update",
        action="store_true",
        help=(
            "with --apply: move the skills by the update form (update -p -y); the lock check stops the apply on a "
            "skill whose ref no row of the module set names"
        ),
    )
    bmad_core.add_argument(
        "--branch",
        default=None,
        metavar="NAME",
        help="review branch for --apply (default: steward/bmad-core-upgrade-<target, restore or update>)",
    )
    bmad_core.add_argument(
        "--skills-cli",
        default=None,
        metavar="PATH",
        help=(
            "the Skills CLI's cli.mjs --apply runs (default: the copy inside the locked bmad-method package under "
            ".pixi/envs/pyforge-guild)"
        ),
    )
    bmad_core.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable report",
    )
    bmad_core.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root the move reads and writes (tests)",
    )

    pin_fan = upgrade_subs.add_parser(
        "pin-fan-out",
        help=(
            "CAP-12 report-only: enumerate known pin sites for a bmad-loop or "
            "bmad-method version change with moved/not-moved status; "
            "foreign-station sites are never edited"
        ),
    )
    pin_fan.add_argument(
        "--package",
        dest="pin_package",
        required=True,
        choices=("bmad-loop", "bmad-method"),
        help="which tool's pin fan-out to enumerate",
    )
    pin_fan.add_argument(
        "--from",
        dest="from_version",
        required=True,
        metavar="X.Y.Z",
        help="previous version (the floor still present on not-moved sites)",
    )
    pin_fan.add_argument(
        "--to",
        dest="to_version",
        required=True,
        metavar="X.Y.Z",
        help="target version (moved sites already reflect this floor)",
    )
    pin_fan.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root used for pin-site reads (tests)",
    )
    pin_fan.add_argument(
        "--loops-home",
        default=None,
        metavar="DIR",
        help="override ~/.bmad-loops when reporting hook relays (tests)",
    )
    pin_fan.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable report",
    )

    prove = upgrade_subs.add_parser(
        "prove-landed",
        help=(
            "CAP-13 post-apply gate: the lock check + the override check + the ticket store + "
            "for each loop home marshal lists, bmad-loop init (relay refresh) + marshal preflight --check; "
            "reports one pass/fail verdict"
        ),
    )
    prove.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root the lock check, the override check and the ticket store read (tests)",
    )
    prove.add_argument(
        "--loops-home",
        default=None,
        metavar="DIR",
        help="judge only the loop homes marshal lists under DIR (default: every home marshal lists)",
    )
    prove.add_argument(
        "--no-init",
        action="store_true",
        help=(
            "skip bmad-loop init relay refresh (marshal's read-only check only); "
            "default runs init — the only documented foreign-tree mutation"
        ),
    )
    prove.add_argument(
        "--skip-native-spot-checks",
        action="store_true",
        help="skip the native-path spot checks inside prove-landed",
    )
    prove.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable report",
    )

    verify = upgrade_subs.add_parser(
        "verify",
        help=("alias for prove-landed (CAP-13 post-apply single-verdict gate)"),
    )
    verify.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root the lock check, the override check and the ticket store read (tests)",
    )
    verify.add_argument(
        "--loops-home",
        default=None,
        metavar="DIR",
        help="judge only the loop homes marshal lists under DIR (default: every home marshal lists)",
    )
    verify.add_argument(
        "--no-init",
        action="store_true",
        help=(
            "skip bmad-loop init relay refresh (marshal's read-only check only); "
            "default runs init — the only documented foreign-tree mutation"
        ),
    )
    verify.add_argument(
        "--skip-native-spot-checks",
        action="store_true",
        help="skip the native-path spot checks inside prove-landed",
    )
    verify.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable report",
    )


def _add_suite_subparsers(suite_parser: argparse.ArgumentParser) -> None:
    """Add ``pipeline-truth`` (15.1) and ``advance`` (15.2). Story 15.3+ stay out."""
    suite_subs = suite_parser.add_subparsers(dest="suite_verb", metavar="{pipeline-truth,advance}")
    truth = suite_subs.add_parser(
        "pipeline-truth",
        help=(
            "CAP-21: report upstream (npm/GitHub), recipe, channel, installed, "
            f"and wired-or-not for the {_active_suite_count()} active suite packages — drift named "
            "per stage; every probe fail-open"
        ),
    )
    truth.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root used for recipe/installed/wired probes (tests)",
    )
    truth.add_argument(
        "--baseline",
        action="store_true",
        help=(
            "without this flag the command live-probes the network; with it, "
            "replay the recorded 2026-08-22 research matrix offline (no network)"
        ),
    )
    truth.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable report",
    )
    advance = suite_subs.add_parser(
        "advance",
        help=(
            "CAP-22: advance one stale suite package end-to-end "
            "(autotick tag|head → build → test → publish → listing → "
            "reviewable PR; never auto-merged); without --dry-run it refuses before "
            "the autotick while no publish path is configured"
        ),
    )
    advance.add_argument(
        "--package",
        required=True,
        metavar="NAME",
        help="suite package name (must be one of the 13 bmad-suite packages)",
    )
    advance.add_argument(
        "--repo-root",
        default=None,
        metavar="DIR",
        help="override the repo root used for truth/recipe resolution (tests)",
    )
    advance.add_argument(
        "--baseline",
        action="store_true",
        help=(
            "resolve staleness from the recorded 2026-08-22 research matrix instead of live probes (offline / fixtures)"
        ),
    )
    advance.add_argument(
        "--dry-run",
        action="store_true",
        help="plan and validate the chain without writing recipes, publishing, or opening a PR",
    )
    advance.add_argument(
        "--json",
        action="store_true",
        help="emit JSON instead of the human-readable advance report",
    )


def resolve_duty(name: str) -> Duty:
    """Return the duty implementation for *name*.

    `keys` returns a real `KeysDuty` (Story 1.3); `deploy` returns a real
    `DeployDuty` (Story 2.1); `provision` returns a real `ProvisionDuty`
    (Story 3.1); `budget` returns a real `BudgetDuty` (Story 4.1); `sync`
    returns a real `SyncDuty` (Story 8.1); `workspace` returns a real
    `WorkspaceDuty` (Story 13.1); `upgrade` returns a real `UpgradeDuty`
    (Stories 14.1–14.2); `suite` returns a real `SuiteDuty` (Story 15.1).
    No duty is `NullDuty` any more — the seam remains for a future ninth duty.
    """
    if name == "keys":
        # Imported here, not at module top: only `keys` needs keys.py (yaml, the
        # age subprocess wraps and, at first use, the `_http.py` bridge --
        # `http_bridge()`, which refuses outside a local-recipes checkout), so
        # `steward --help`/`--version` and every other duty never load it.
        from .keys import KeysDuty

        return KeysDuty()
    if name == "deploy":
        from .deploy import DeployDuty

        return DeployDuty()
    if name == "provision":
        from .provision import ProvisionDuty

        return ProvisionDuty()
    if name == "budget":
        from .budget import BudgetDuty

        return BudgetDuty()
    if name == "sync":
        # Imported here, not at module top, for the same reason as `keys`
        # above: sync.py imports keys.py directly (it reuses
        # HostScopedCredential/resolve_headers/repo_root verbatim), so it
        # inherits keys.py's own local-recipes-checkout guard.
        from .sync import SyncDuty

        return SyncDuty()
    if name == "workspace":
        from .workspace import WorkspaceDuty

        return WorkspaceDuty()
    if name == "upgrade":
        from .upgrade import UpgradeDuty

        return UpgradeDuty()
    if name == "suite":
        from .suite import SuiteDuty

        return SuiteDuty()
    if name == "init":
        from .bootstrap import InitDuty

        return InitDuty()
    if name == "shell-init":
        from .bootstrap import ShellInitDuty

        return ShellInitDuty()
    if name == "setup":
        from .bootstrap import SetupDuty

        return SetupDuty()
    if name == "initrepo":
        from .bootstrap import InitRepoDuty

        return InitRepoDuty()
    if name == "validate-fast":
        from .bootstrap import ValidateFastDuty

        return ValidateFastDuty()
    if name == "restore":
        from .restore import RestoreDuty

        return RestoreDuty()
    if name == "revoke":
        from .revoke import RevokeDuty

        return RevokeDuty()
    if name == "track":
        from .track import TrackDuty

        return TrackDuty()
    if name == "guards":
        from .guards import GuardsDuty

        return GuardsDuty()
    if name == "cutover":
        from .cutover import CutoverDuty

        return CutoverDuty()
    if name == "ledger-query":
        from .sprint_ledger_query import LedgerQueryDuty

        return LedgerQueryDuty()
    if name == "catalog":
        from .catalog import CatalogDuty

        return CatalogDuty()
    if name == "measure":
        from .measures import MeasureDuty

        return MeasureDuty()
    if name == "load":
        from .corridor import LoadDuty

        return LoadDuty()
    if name == "passport":
        from .passport import PassportDuty

        return PassportDuty()
    if name == "glass":
        from .glass import GlassDuty

        return GlassDuty()
    if name == "quarantine":
        from .quarantine import QuarantineDuty

        return QuarantineDuty()
    if name == "session":
        from .session import SessionDuty

        return SessionDuty()
    if name == "estate":
        from .estate import EstateDuty

        return EstateDuty()
    if name == "ci":
        from .ci import CiDuty

        return CiDuty()
    if name == "pages":
        from .pages_duty import PagesDuty

        return PagesDuty()
    if name == "preflight":
        from .preflight_verify import PreflightDuty

        return PreflightDuty()
    return NullDuty(name)


def _json_error(error: str, message: str) -> str:
    """Under JSON a failure is one line on stderr, the shape herald's ``dispatch`` prints (steward Story 22.9)."""
    return json.dumps({"tool": "steward", "error": error, "message": message})


def _failure_line(summary: str) -> str:
    """A failure under JSON as one stderr line: a summary that is already an object, compacted; text, wrapped."""
    try:
        return json.dumps(json.loads(summary))
    except ValueError:
        return _json_error("DutyFailed", summary)


def _json_in_tokens(tokens: Sequence[str]) -> bool:
    """Whether the raw argv asks for JSON: a flags error arrives before the parser has read it."""
    pairs = zip(tokens, [*tokens[1:], ""], strict=True)
    return any(t in ("--json", "--format=json") or (t == "--format" and nxt == "json") for t, nxt in pairs)


def main(argv: Sequence[str] | None = None) -> int:
    json_out = False
    tokens: list[str] = []
    try:
        tokens = sys.argv[1:] if argv is None else list(argv)
        parser = _build_parser_for(tokens)
        ns = parser.parse_args(argv)
        json_out = json_requested(ns)
        if not ns.duty:
            parser.print_help()
            return EXIT_OK
        # Epic 114 (FTFLAG-CAP-7): the invoked duty's kill switches, read before it runs (FlagOff -> EXIT_USAGE below).
        require_retrofit_flags(ns)
        result: DutyResult = resolve_duty(ns.duty).run(ns)
        # An empty summary prints nothing: a duty that has already delivered its
        # payload elsewhere (`ledger-query --output`) must leave stdout EMPTY
        # for machine consumers, not hand them a lone newline.
        if result.summary:
            # A failed duty prints to stderr unless it asks for stdout: a machine payload whose exit code says the
            # read was partial (`ci status --json`, Story 103.7).
            to_stdout = result.ok or result.details.get("summary_stream") == "stdout"
            summary = result.summary
            if json_out and not to_stdout:
                summary = _failure_line(summary)
            print(summary, file=sys.stdout if to_stdout else sys.stderr)
        # A duty never calls sys.exit() (AD-8) — but it may name a specific
        # documented exit code (e.g. budget.EXIT_BUDGET_NOT_CONFIGURED) via
        # `DutyResult.details["exit_code"]` when the plain ok/not-ok binary
        # can't express it (budget check's three-way not-configured/under/
        # over signal, FR-18). main() is still the one that ACTS on it —
        # the decision stays sole-owned here, a duty only requests it.
        override = result.details.get("exit_code")
        if isinstance(override, int):
            return override
        return EXIT_OK if result.ok else EXIT_FAILED
    except KeyboardInterrupt:
        print("steward: interrupted", file=sys.stderr)
        return EXIT_INTERRUPTED
    except SystemExit as exc:
        # argparse raises this for --help/--version/usage. Legitimate codes pass
        # through; anything non-int is projected rather than trusted.
        code = exc.code
        if code is None:
            return EXIT_OK
        if not isinstance(code, int):
            return EXIT_USAGE
        if code not in _DOCUMENTED_EXITS:
            print(f"steward: SystemExit({code}) is outside the documented exit codes", file=sys.stderr)
            return EXIT_INTERNAL
        return code
    except FlagOff as exc:
        # A flag-gated capability was invoked while its flag reads OFF
        # (spec-feature-flag-governance Q3): steward's usage code, never a new
        # one. `pyforge.core.flags` defines no exit code -- the choice is here.
        print(_json_error("FlagOff", str(exc)) if json_out else f"steward: {exc}", file=sys.stderr)
        return EXIT_USAGE
    except FlagConfigError as exc:
        # A bad PYFORGE_ENVIRONMENT or flag-overlays.json (Story 76.1): `build_parser` reads a
        # flag for `keys exec`'s help, so this arrives before any verb runs. The named message
        # and the same usage code, never a traceback and exit 70.
        print(
            _json_error("FlagConfigError", str(exc)) if _json_in_tokens(tokens) else f"steward: {exc}", file=sys.stderr
        )
        return EXIT_USAGE
    except Exception:  # noqa: BLE001 — deliberate boundary
        import traceback

        traceback.print_exc()
        return EXIT_INTERNAL


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
