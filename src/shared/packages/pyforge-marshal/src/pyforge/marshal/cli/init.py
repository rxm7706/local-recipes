"""``marshal init`` (Stories 1.4/1.5, FR-1/FR-2/FR-3, AD-11/AD-21) --
provisions an isolated loop home: a git worktree at
``<loop-home-root>/<slug>`` on branch ``loop/<slug>``, carrying its own BMAD
active-project marker (``_bmad/custom/.active-project``), the
``_bmad-output/planning-artifacts`` and (Story 136.8) ``implementation-artifacts``
symlinks, and a backlink from the home's gitignored Tier-3 execution-artifact store
(``_bmad-output/projects/<slug>/implementation-artifacts``) to the main
checkout's canonical copy of the same path. Idempotent (AD-21,
reconcile-then-act): each of the four steps (worktree, tier3_backlink,
symlink, marker) is checked against real state via
``ports.VcsPort``/``ports.FsPort`` before any write is attempted, so a
re-run against an already-converged home performs zero writes and still
exits 0.

Ports this ``git worktree`` provisioning logic from ``scripts/bmad-loop-worktree``
(the ``home_path``/``loop_home_root``/``provision`` functions) plus the
marker/symlink primitives and ``ensure_tier3_backlink`` from
the retired switch launcher into Marshal's own ``VcsPort``/``FsPort`` seam,
rather than shelling out to either script -- see ``ports/vcs.py``/
``ports/fs.py`` and the spec's Design Notes for why (the AD-11
write-boundary meta-test needs every write observable through Marshal's own
ports). Deliberately simplified relative to the reference scripts: no
legacy sibling-repo layout (the spec's own Boundaries & Constraints -- "do
not reinvent the sibling-repo layout"). The top-level
``implementation-artifacts`` compatibility symlink (the launcher's
separate ``repoint_links`` function, shared with ``planning-artifacts``)
stayed out of Story 1.5's ``tier3_backlink`` scope; Story 136.8 ports it into
the ``symlink`` step -- see the section that closes this module.

Slug shape validation reuses ``core.policy.is_valid_project_slug`` directly
(a deliberate cross-module private import within this package, per the
spec's own instruction) rather than a second regex.

``repo_common_root`` is resolved from the CURRENT WORKING DIRECTORY -- a
CLI-boundary read, like ``cli/config.py``'s own ``BMAD_ACTIVE_PROJECT`` env
read -- so ``marshal init`` works whether invoked from the main checkout or
from inside another linked worktree. ``BMAD_LOOP_HOME_ROOT`` is read the
same way (mirrors the reference script's own env var), then anchored to an
ABSOLUTE path (review finding: a relative override would be resolved
against ``repo_root`` by ``git -C`` but against the CWD by ``LocalFs``,
splitting the two writers across different homes).

Ordering: the ``tier3_backlink`` step runs right after the in-home project
gate and BEFORE the marker/symlink desync check (mirrors
the retired switch launcher's own call order: ``ensure_tier3_backlink`` runs
before ``repoint_links``) -- it is entirely independent of the
``planning-artifacts`` marker/symlink pair and their desync guard, which
stays scoped to that pair exactly as Story 1.4 left it. Within the
marker/symlink pair, the DESYNC check runs before any write in this
invocation (a prior partial failure left the two naming different slugs, or
a symlink target this command never shaped -- ``MRS-INIT-003``, blocking);
the symlink is written BEFORE the marker (mirrors the retired switch launcher's
own ordering rationale -- the marker must never advance past a symlink that
failed to move). Once provisioning begins, each of the four steps reports
exactly one of ``done``/``skipped``/``failed`` in the envelope's
``data.steps``; an unattempted step (because an earlier step failed or
blocked) reports ``failed`` too, since it did not converge either. The
pre-provisioning gates (malformed slug, unknown project, repo-root
resolution failure) exit BEFORE ``data.steps`` exists -- their envelopes
carry no ``steps`` key at all.

``MRS-INIT-001`` (malformed slug, including slug shapes git rejects as a
branch-name component) and ``MRS-INIT-002`` (unknown project) classify
``Verdict.UNEVALUABLE`` and are checked before any write is attempted --
-001 before any I/O at all. ``MRS-INIT-003`` (desync, or a top-level link that
names another project or was not shaped here), ``MRS-INIT-004`` (any
git/filesystem operation failure, including resolving the repo root itself,
plus the blocking in-home check that the provisioned tree really contains the
project the symlink is about to target), and ``MRS-INIT-005`` (real content where
a Tier-3 link belongs; see the section that closes this module) classify ``Verdict.ERROR``.

Story 1.6 adds a second, entirely READ-ONLY command in this same module,
``marshal homes`` (``add_homes_subparser``/``run_homes``, FR-4/FR-8): it
takes no slug argument, auto-discovers every ``loop/<slug>`` worktree via
``VcsPort.list_worktrees``, gathers each home's (and the main checkout's
own) marker/symlink/Tier-3-backlink state via ``FsPort``, and hands that
plain data to the new pure ``core/status.py`` module, which computes the
isolation checks and builds the response. ``run_homes`` performs the SAME
kind of CLI-boundary I/O ``run_init`` does (``Path.cwd()``,
``repo_common_root``) but never writes -- proven by
``tests/meta/test_ad11_write_boundary.py``'s recording-fake extension.
Its own three codes, ``MRS-HOMES-001`` (a home's or the main checkout's
marker/symlink/branch-derived-slug agreement check failed), ``MRS-HOMES-002``
(a home's Tier-3 backlink realpath does not match its canonical store), and
``MRS-HOMES-003`` (a ``git``/filesystem operation failed while gathering
state), all classify ``Verdict.ERROR`` -- see ``core/status.py``'s own
docstring for the full isolation-check design, and this story's spec's
Design Notes for why this command lives here rather than in a new
``cli/status.py`` (reserved for a later, broader fleet-visibility story).

Story 1.7 adds a THIRD command in this same module, ``marshal preflight``
(``add_preflight_subparser``/``run_preflight``, FR-7/FR-47/FR-52): given a
provisioned loop home, it reports six presence/resolvability facts (harness
binary + version, multiplexer backend, configured adapter + its binary,
story-feed resolvability, each verify command's resolvability, and whether
``main`` is checked out exactly once), copies the configured adapter's
declared gitignored seed files into the home (real bytes, copy-when-absent,
AD-21), and gates on the adapter's first-run acknowledgement -- recorded,
idempotently, in a new machine-scoped JSON file
(``_ack_state_path``/``_read_acknowledged``/``_write_acknowledged``) rather
than the loop home itself (Design Notes: the underlying fact is per-machine
per-adapter, not per-project). It takes the SAME ``HarnessPort`` DI seam as
``run_init``/``run_homes`` (``BmadLoopHarness``, the sole module permitted to
invoke ``bmad-loop`` or import its package, per AD-3/AD-19), reuses
``policy.compose()`` (S-1.3) and its own ``MRS-POLICY-*`` findings, and
resolves the configured adapter's NAME via the SAME pure
``adapters.harness_bmadloop.render_policy_toml`` function ``marshal config
--write-harness-policy`` calls, so the two can never disagree about which
adapter is configured. Its ten codes: ``MRS-PREFLIGHT-001`` through
``MRS-PREFLIGHT-009`` all classify ``Verdict.ERROR``, and
``MRS-PREFLIGHT-010`` (a malformed slug, checked before any I/O) classifies
``Verdict.UNEVALUABLE`` -- see ``core/findings.py``'s own docstring for the
exact per-code mapping.

Story 1.9 (packaging, FR-52/FR-57) relocates the harness-version-range
constants and the parsing/range functions that used to live here
(``_HARNESS_MIN_VERSION``/``_HARNESS_MAX_MINOR_EXCLUSIVE``/
``HARNESS_VERSION_RANGE_TEXT``, ``harness_version_tuple``,
``harness_version_in_range``) into ``adapters/harness_bmadloop.py`` itself
(FR-52: "the seam declares the harness version range it supports") --
this module now imports them instead of defining its own copies -- and
graduates ``run_preflight``'s harness-version check into two tiers using
the new ``harness_version_is_major_mismatch`` seam function:
``harness_version is None`` or a genuine major-version mismatch still
blocks via ``MRS-PREFLIGHT-002`` (unchanged tier), while a determinable,
same-major version outside the declared minor range now warns via the
eleventh code, ``MRS-PREFLIGHT-011`` (``Verdict.WARN``, non-blocking),
instead of sharing ``MRS-PREFLIGHT-002``'s blocking tier as it did before
this story. ``cli/main.py``'s ``--version`` gains the same harness-version
reporting (and the same prominent warning for either tier) alongside
Marshal's own hand-synced version literal, still bypassing the envelope
entirely -- see that module's own docstring.

Story 1.8 adds a FIFTH command in this same module, ``marshal teardown``
(``add_teardown_subparser``/``run_teardown``, NFR-6/AD-29): removes the
``loop/<slug>`` worktree and branch ``run_init`` provisions, refusing
(``MRS-TEARDOWN-003``) when the home's working tree is dirty
(``VcsPort.has_uncommitted_changes``), the branch's content is not yet
safely captured on ``main`` (``VcsPort.is_branch_merged`` -- patch-CONTENT
equivalence, never bare ancestry; see that method's own docstring and this
story's spec Design Notes for why), or the AD-29 promotion-reachability
extension point (``_unreachable_promotions``, a hardcoded-empty stub Epic 4
replaces the BODY of, never the call site or contract) names anything
unreachable -- unless ``--force`` overrides all three together (``--force``
also carries past a dirty/merged PROBE failure, absorbing it as one more
named forced-past reason: under ``--force`` the probe's answer cannot
change the outcome, so its failure must not dead-end the flag). A slug with
nothing provisioned (no worktree, no branch) is a clean no-op
(``data.already_removed``), never a failure -- teardown is a cleanup
command, not a precondition-verifying one like ``preflight``. Once removal
is authorized, branch deletion always uses ``git branch -D``
(``delete_branch(..., force=True)``): git's own ``-d`` uses ancestry and
would spuriously refuse the exact squash-merged branches this story exists
to unblock, once Marshal's own more-accurate check (or the operator's
``--force``) has already authorized the removal; worktree removal passes
``--force`` only on the path where the operator's own ``--force`` was
needed to authorize it (a clean, already-verified-safe home removes with a
plain ``git worktree remove``). Takes the SAME ``vcs``/``fs`` DI seam as ``run_init``/``run_preflight``:
``fs`` is used ONLY for read-only existence checks (whether a registered
worktree's directory is actually present on disk, and whether a
deregistered slug left real files behind -- both mirror ``run_init``'s/
``run_homes``'s own stale-worktree-directory guards) -- this command calls
no ``FsPort`` WRITE method and never references the canonical Tier-3 store
path at all. (``is_branch_merged``'s fallback does create one internal git
object via ``VcsPort`` -- a detached, unreferenced commit, garbage-collected
in the ordinary course -- which is a write in the general sense but outside
AD-11's FsPort/tracked-artifact meaning of the term; see that method's own
docstring.) Its codes: ``MRS-TEARDOWN-001`` (a malformed slug,
checked before any I/O, mirroring ``MRS-INIT-001``/``MRS-PREFLIGHT-010``'s
identical shape gate) classifies ``Verdict.UNEVALUABLE``;
``MRS-TEARDOWN-002`` (a git operation failed), ``MRS-TEARDOWN-003``
(refused: work would be lost), ``MRS-TEARDOWN-004`` (Story 4.2: an
unreachable-promotion refusal met with ``--force`` but no/mismatched
``--abandon``), and ``MRS-TEARDOWN-005`` (code review, 2026-08-06, P1: the
AD-29 reachability check itself could not run -- an UNDETERMINED result,
refused at least as strictly as a confirmed non-empty one) all classify
``Verdict.ERROR`` -- see ``core/findings.py``'s own docstring for the exact
per-code mapping.

Story 82.8 (DW-1-8-5) makes teardown look BELOW the home as well: bmad-loop
registers each run's story worktrees as git worktrees nested inside the home
(``<home>/.bmad-loop/runs/<run>/worktrees/<story>``), under gitignored paths
neither ``git status`` nor ``git worktree remove`` of the home sees, so removing
the home recursively deleted them -- uncommitted story work included -- and left
prunable registrations behind. ``run_teardown`` now lists the registered
worktrees whose path sits under the home (``VcsPort.list_worktrees``) and adds
one ``MRS-TEARDOWN-003`` reason per nested worktree with uncommitted changes
(naming it), carried past by ``--force`` exactly like the home's own dirt; a CLEAN
nested worktree blocks nothing (every fleet home has them), and once the home is
removed the orphaned registrations are pruned (``VcsPort.prune_worktrees``).

Story 6.9 (tool-surface rendering and preflight probe, AD-43/the Q-11
resolution) adds a new project-scoped write target to ``run_init`` -- NOT a
sixth member of ``_STEP_NAMES``/``data.steps`` (that tuple stays the four
original provisioning primitives), but a new sibling top-level ``data.
mcp_json`` key, mirroring how Story 1.7's own seed-file copy step reports
through ``data.seed_files`` rather than joining ``_STEP_NAMES``. After the
marker step, ``run_init`` composes the project's policy (the SAME
``_read_project_policy``/``conventional_project_policy_path``/``policy.
compose`` calls ``run_preflight`` already makes) and, via
``_render_mcp_json``, renders ``<home>/.mcp.json`` from the composed
``mcp_servers`` policy key -- copy-when-absent, identical to Story 1.7's
adapter-seed discipline: a file already there, whether Marshal's own prior
render or an operator's hand edit, is never touched. A write failure
reuses the EXISTING ``MRS-INIT-004`` op-failed code rather than a new one
(the same "git/filesystem operation failed" fact). ``run_preflight`` gains
a companion resolvability probe, ``_probe_mcp_servers`` (modeled on its own
``verify_commands`` check): it reads back the home's OWN rendered
``.mcp.json`` (never ``~/.claude.json`` -- AD-43's hard constraint) and, for
each policy-declared server, checks whether its ``command`` is resolvable
via ``HarnessPort.binary_present``/``FsPort.exists``, reporting
``data.mcp_servers`` (mirroring ``data.verify_commands``' own per-entry
shape) and the one new code, ``MRS-PREFLIGHT-012`` (bundles a missing/
malformed ``.mcp.json`` and an unresolvable declared command, mirroring
``MRS-PREFLIGHT-008``'s own bundling precedent), classifying
``Verdict.ERROR`` -- see ``core/findings.py``'s own docstring for the exact
mapping.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import shlex
import subprocess
import tomllib
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path

from pyforge.core.loop_home import loop_home_root

from ..adapters.fs_local import DirectoryAlreadyExistsError, FsError, LocalFs
from ..adapters.harness_bmadloop import (
    HARNESS_VERSION_RANGE_TEXT,
    HarnessError,
    harness_version_in_range,
    harness_version_is_major_mismatch,
    harness_version_tuple,
    render_policy_toml,
    resolve_loop_runner,
)
from ..adapters.mcp_stdio_probe import probe_server_from_rendered
from ..adapters.vcs_git import GitVcs, VcsCommandError
from ..core import identity, policy, status
from ..core.dispatch import project_root_setting_findings
from ..core.identity import MalformedStoryKeyError
from ..core.journal import (
    JournalEntryId,
    Phase,
    build_entry,
    mint_run_id,
    prepare_for_write,
)
from ..core.mcp_probe import evaluate_mcp_probe
from ..core.model import Finding, Severity, build_envelope
from ..core.refs import local_branch_ref
from ..core.verdict import compute_verdict, exit_code_for
from ..ports.fs import FsPort
from ..ports.harness import HarnessPort
from ..ports.mcp_probe import McpProbePort
from ..ports.vcs import VcsPort, WorktreeEntry
from ..scope import UNRECOGNIZED, verify_scope
from ..seed.detect.findings import Severity as SeedSeverity
from ..seed.model.manifest import ManifestError
from ..seed.verbs.kit import run_kit as run_seed_kit
from ..seed.verbs.kit import timeout_note as kit_timeout_note
from . import deploy
from . import seed as seed_cli
from .config import (
    PolicyIOError,
    _read_project_policy,
    _suppress_downstream_pipe_close,
    conventional_project_policy_path,
)

ENV_MARSHAL_STATE_HOME = "MARSHAL_STATE_HOME"

_STEP_NAMES: tuple[str, ...] = ("worktree", "tier3_backlink", "symlink", "marker")

#: bmad_loop's own `ACTIONABLE_STATUSES` (sprintstatus.py) -- mirrored here
#: rather than imported, matching this module's existing AD-3 discipline of
#: never reaching into `bmad_loop` internals directly (only via `HarnessPort`).
_PREFLIGHT_ACTIONABLE_STATUSES = frozenset({"backlog", "ready-for-dev"})

#: Story 28.3: the seed subsystem's HARD/DRIFT/INFO ladder projected onto
#: this envelope's own presentational ERROR/WARN/INFO one. Total over
#: `SeedSeverity`, so a fourth member added there fails loudly here (a
#: `KeyError` at the call site) rather than silently taking a default.
#: INFO maps to INFO -- that is the whole point (see the call site).
#: DRIFT and HARD both map to WARN because `MRS-PREFLIGHT-015` classifies
#: `Verdict.WARN` regardless, and a finding rendered `error` under a
#: warn-classifying code would misrepresent the envelope's own verdict.
_PREFLIGHT_SEVERITY_FOR_KIT: dict[SeedSeverity, Severity] = {
    SeedSeverity.HARD: Severity.WARN,
    SeedSeverity.DRIFT: Severity.WARN,
    SeedSeverity.INFO: Severity.INFO,
}


def add_init_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``init`` subcommand on ``main.py``'s subparser tree."""
    parser = subparsers.add_parser(
        "init",
        help="Provision an isolated loop home for a BMAD project (AD-11/AD-21).",
        description=(
            "Idempotently provisions a git worktree at "
            "<loop-home-root>/<slug> on branch loop/<slug>, with its own "
            "active-project marker, planning-artifacts and implementation-artifacts "
            "symlinks, and a backlink from its gitignored Tier-3 implementation-artifacts "
            "store to the main checkout's canonical copy. "
            "Re-running against an already-converged home performs zero "
            "writes and exits 0."
        ),
    )
    parser.add_argument("slug", help="The BMAD project slug to provision a loop home for.")
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.set_defaults(handler=run_init)


def add_homes_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``homes`` subcommand on ``main.py``'s subparser tree
    (Story 1.6, FR-4/FR-8). No slug argument -- full enumeration only."""
    parser = subparsers.add_parser(
        "homes",
        help="List every discovered loop home and verify isolation (FR-4/FR-8).",
        description=(
            "Auto-discovers every loop/<slug> git worktree, verifies each "
            "home's marker/symlink/branch-derived slug agree and its "
            "Tier-3 backlink resolves to the canonical store, and reports "
            "the main checkout's own marker/symlink self-consistency. "
            "Read-only -- never writes a marker, symlink, or backlink."
        ),
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.set_defaults(handler=run_homes)


def published_story_tasks(project_slug: str) -> dict[str, dict] | None:
    """Published-plane per-story task records; None when the host plane is unreachable."""
    slug = project_slug.removeprefix("pyforge-")
    try:
        from pyforge.core.published_loop import fetch_story_tasks
    except ImportError:
        return None
    try:
        return fetch_story_tasks(slug)
    except Exception:  # noqa: BLE001 -- callers fall back to loop-home file reads
        return None


def _loop_home_root() -> Path:
    # CAP-4: loop-home FILE read -- loop-home worktree root, not run-state truth. Story 136.1
    # (CORE-CAP-15): the one resolver answers it, the override anchored at the working directory as
    # this function did (a relative home left relative would split between git's and LocalFs's resolutions).
    return loop_home_root()


def _home_path(slug: str) -> Path:
    return _loop_home_root() / slug


def _mrs_init_003_from_scope_drift(
    home: Path,
    slug: str,
    drift: object,
    planning_link: Path,
) -> Finding | None:
    """Map ``verify_scope`` drift to a blocking MRS-INIT-003, or None to allow.

    Story 20.7 / FR-190 CAP-2+CAP-3: the sole triangle check is ``verify_scope``.
    Init still allows *partial* homes (empty or only one corner set) so first
    provision can converge; it refuses (1) unrecognized planning-symlink shapes
    that already exist, (2) internal disagreement among recognized corners, and
    (3) marker+planning agreement on a slug other than the one requested
    (DW-1-4-2 blind spot (2) — no silent reconcile of a repurposed home).
    """
    marker = drift.marker
    planning = drift.planning_artifacts
    implementation = drift.implementation_artifacts

    if planning == UNRECOGNIZED and planning_link.is_symlink():
        try:
            raw = planning_link.readlink()
        except OSError:
            raw = None
        return Finding(
            code="MRS-INIT-003",
            severity=Severity.ERROR,
            message=(
                f"unrecognized planning-artifacts symlink target "
                f"{str(raw)!r} in {home} -- expected "
                "projects/<slug>/planning-artifacts; refusing to "
                "repoint a link this command did not shape; resolve "
                "by hand before re-running"
            ),
            path=str(planning_link),
        )

    recognized = [value for value in (marker, planning, implementation) if value != UNRECOGNIZED]
    if len(set(recognized)) > 1:
        return Finding(
            code="MRS-INIT-003",
            severity=Severity.ERROR,
            message=(
                f"marker/symlink desync in {home}: marker={marker!r}, "
                f"planning-artifacts={planning!r}, "
                f"implementation-artifacts={implementation!r} "
                f"(expected {slug!r}) -- a prior partial failure left them "
                "disagreeing; resolve by hand before re-running"
            ),
            path=str(home),
        )

    if marker != UNRECOGNIZED and planning != UNRECOGNIZED and marker == planning and marker != slug:
        return Finding(
            code="MRS-INIT-003",
            severity=Severity.ERROR,
            message=(
                f"home {home} is scoped to {marker!r} (marker and "
                "planning-artifacts agree) but init requested "
                f"{slug!r} -- refusing to silently reconcile a "
                "repurposed home; resolve by hand before re-running"
            ),
            path=str(home),
        )

    return None


def _slug_from_marker(text: str | None) -> str | None:
    if text is None:
        return None
    value = text.strip()
    return value or None


def _slug_from_symlink_target(target: Path | None, name: str = "planning-artifacts") -> str | None:
    """Parse ``projects/<slug>/<name>`` (mirrors the retired switch launcher's
    ``read_link_slugs``; ``name`` is the top-level link read) -- any other
    shape (missing, absolute, wrong depth) is unrecognized, not a slug."""
    if target is None:
        return None
    parts = target.parts
    if len(parts) == 3 and parts[0] == "projects" and parts[2] == name:
        return parts[1]
    return None


def _op_failed_finding(message: str) -> Finding:
    return Finding(code="MRS-INIT-004", severity=Severity.ERROR, message=message)


def _render_mcp_json(effective: policy.EffectivePolicy, home: Path, fs: FsPort) -> tuple[str, list[Finding]]:
    """Story 6.9 (AD-43): renders ``<home>/.mcp.json`` from the composed
    policy's ``mcp_servers`` field, using the SAME copy-when-absent
    discipline ``run_preflight``'s own adapter seed-file step already
    established (Story 1.7) -- a file already there, whether Marshal's own
    prior render or an operator's hand edit, is never touched. Returns the
    step's own status (``"skipped"`` when ``mcp_servers`` is empty or the
    file already exists, ``"done"`` on a fresh render, ``"failed"`` on a
    write error) plus any findings -- a write failure reuses the EXISTING
    ``MRS-INIT-004`` op-failed code (``_op_failed_finding``), the same
    "git/filesystem operation failed" fact that code already covers
    everywhere else in ``run_init``, not a new one. Never reads or writes
    anything outside ``home`` -- in particular, never ``~/.claude.json``
    (AD-43's own hard constraint)."""
    servers = effective.mcp_servers.value
    if not servers:
        return "skipped", []
    dst = home / ".mcp.json"
    if fs.exists(dst):
        return "skipped", []
    payload = {
        "mcpServers": {
            name: {
                "command": spec["command"],
                "args": list(spec["args"]),
                "env": dict(spec["env"]),
            }
            for name, spec in servers.items()
        }
    }
    try:
        fs.write_text_atomic(dst, json.dumps(payload, indent=2, sort_keys=True) + "\n")
    except FsError as exc:
        return "failed", [_op_failed_finding(f"rendering {dst}: {exc}")]
    return "done", []


def _probe_mcp_servers(
    slug: str,
    home: Path,
    effective: policy.EffectivePolicy,
    fs: FsPort,
    harness: HarnessPort,
    *,
    mcp_probe: McpProbePort | None = None,
    handshake: bool = True,
) -> tuple[list[dict[str, object]], list[Finding]]:
    """Story 6.9 (AD-43): resolvability probe for the composed policy's
    ``mcp_servers``, modeled directly on ``run_preflight``'s own
    ``verify_commands`` check -- resolvable means the declared ``command``
    is findable on ``PATH`` (``HarnessPort.binary_present``, the SAME seam
    ``verify_commands``/the adapter binary check already use) or, for an
    absolute path, present on disk (``FsPort.exists``). Reads ONLY the
    home's OWN rendered ``.mcp.json`` -- never ``~/.claude.json`` (AD-43's
    hard constraint: the user-scoped registry is never read as authority
    and never written). One bundled code, ``MRS-PREFLIGHT-012``, covers all
    four sub-cases (missing file, malformed file, unresolvable command, and --
    Story 103.1 -- a resolvable command whose server fails the stdio startup
    handshake) -- mirrors ``MRS-PREFLIGHT-008``'s own precedent for bundling
    closely related "not satisfiably recorded" sub-cases under one code.

    Story 103.1: a server whose command resolved is then started through
    ``mcp_probe`` (the ``McpProbePort`` DI seam; production supplies the stdio
    adapter) from the home's own rendered entry, and its entry gains
    ``startable`` and ``tool_count``. A command that does not resolve keeps its
    message and runs no probe; a project with no declared server runs none.
    Story 136.9: with ``handshake=False`` (``preflight --check``) no server is
    started at all; a resolved entry gains ``handshake: "not-run"`` instead."""
    declared = effective.mcp_servers.value
    if not declared:
        return [], []

    mcp_path = home / ".mcp.json"
    text = fs.read_text(mcp_path)
    if text is None:
        return [], [
            Finding(
                code="MRS-PREFLIGHT-012",
                severity=Severity.ERROR,
                message=(
                    f"policy declares {len(declared)} MCP server(s) but "
                    f"{mcp_path} does not exist -- run 'marshal init {slug}' "
                    "to render it"
                ),
                path=str(mcp_path),
            )
        ]
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        return [], [
            Finding(
                code="MRS-PREFLIGHT-012",
                severity=Severity.ERROR,
                message=f"{mcp_path} is not valid JSON: {exc}",
                path=str(mcp_path),
            )
        ]
    rendered_servers = parsed.get("mcpServers") if isinstance(parsed, dict) else None
    if not isinstance(rendered_servers, dict):
        return [], [
            Finding(
                code="MRS-PREFLIGHT-012",
                severity=Severity.ERROR,
                message=f"{mcp_path} carries no top-level 'mcpServers' object",
                path=str(mcp_path),
            )
        ]

    entries: list[dict[str, object]] = []
    findings: list[Finding] = []
    for name in declared:
        rendered = rendered_servers.get(name)
        command = rendered.get("command") if isinstance(rendered, dict) else None
        resolvable = False
        if isinstance(command, str) and command:
            candidate = Path(command)
            if candidate.is_absolute():
                resolvable = fs.exists(candidate)
            elif len(candidate.parts) > 1:
                # A relative command containing a path separator (e.g.
                # "bin/atlas-mcp") is neither a bare PATH-lookup name nor an
                # absolute path -- `shutil.which` (which `binary_present`
                # wraps) does NOT search PATH for a name containing a
                # separator; it checks the literal path relative to the
                # process's OWN cwd instead. Delegating this case to
                # `binary_present` would make resolvability cwd-dependent
                # and non-deterministic (review finding) -- reject it
                # outright rather than risk a false "resolvable".
                resolvable = False
            else:
                resolvable = harness.binary_present(command)
        entry: dict[str, object] = {"name": name, "command": command, "resolvable": resolvable}
        if not resolvable:
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-012",
                    severity=Severity.ERROR,
                    message=(
                        f"MCP server {name!r}'s command {command!r} is not resolvable on PATH or as an absolute path"
                    ),
                    path=str(mcp_path),
                )
            )
            entries.append(entry)
            continue
        if not handshake:
            entry["handshake"] = "not-run"
        elif isinstance(rendered, dict):
            probe_result = probe_server_from_rendered(server_name=name, rendered=rendered, home=home, probe=mcp_probe)
            startable, probe_findings = evaluate_mcp_probe(probe_result, mcp_json_path=str(mcp_path))
            entry["startable"] = startable
            if probe_result.tool_count is not None:
                entry["tool_count"] = probe_result.tool_count
            findings.extend(probe_findings)
        entries.append(entry)
    return entries, findings


def run_init(
    args: argparse.Namespace,
    *,
    vcs: VcsPort | None = None,
    fs: FsPort | None = None,
) -> int:
    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-INIT-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings)

    # The shared shape check admits '.' freely, but the slug is also
    # interpolated into the branch name loop/<slug>, and git refuses a ref
    # component that starts/ends with '.', contains '..', or ends '.lock'
    # (review finding: those slugs died later as an opaque MRS-INIT-004
    # from git's own stderr instead of this crisp pre-I/O rejection). A
    # git-ref constraint on TOP of the shared check, not a second slug
    # regex -- the spec's single-shape-check rule still holds.
    if slug.startswith(".") or slug.endswith(".") or ".." in slug or slug.endswith(".lock"):
        findings.append(
            Finding(
                code="MRS-INIT-001",
                severity=Severity.ERROR,
                message=(
                    f"project slug {slug!r} is not usable as the git branch "
                    f"loop/{slug} -- a branch-name component must not start "
                    "or end with '.', contain '..', or end with '.lock'"
                ),
            )
        )
        return _emit(args, data, findings)

    try:
        invocation_dir = Path.cwd()
    except OSError as exc:
        # A deleted CWD (routine around concurrent worktree teardown) must
        # report through the envelope, not escape as a raw traceback
        # (review finding: Path.cwd() raises OSError, which the
        # VcsCommandError catch below never covered).
        findings.append(_op_failed_finding(f"resolving the current working directory: {exc}"))
        return _emit(args, data, findings)
    try:
        repo_root = vcs.repo_common_root(invocation_dir)
    except VcsCommandError as exc:
        findings.append(_op_failed_finding(f"resolving the repo root: {exc}"))
        return _emit(args, data, findings)
    data["repo_root"] = str(repo_root)

    # Checks the planning-artifacts subdirectory itself, not just its parent
    # project dir (review finding: checking only the parent let a project
    # missing planning-artifacts pass this gate, and the symlink step below
    # would then happily create a DANGLING link -- mirrors
    # the retired switch launcher's own repoint_links, which validates each
    # symlink's target directory before ever writing the link). This is the
    # cheap fail-fast against the MAIN CHECKOUT's working tree; the
    # authoritative gate against the tree the symlink actually resolves in
    # (the home's own checkout) runs after the worktree step below.
    planning_dir = repo_root / "_bmad-output" / "projects" / slug / "planning-artifacts"
    if not fs.is_dir(planning_dir):
        findings.append(
            Finding(
                code="MRS-INIT-002",
                severity=Severity.ERROR,
                message=(f"no such BMAD project: {slug!r} -- {planning_dir} does not exist in the main checkout"),
                path=str(planning_dir),
            )
        )
        return _emit(args, data, findings)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        # Path.home()/expanduser raise RuntimeError when HOME is
        # unresolvable (cron/systemd -- exactly Marshal's unattended
        # context), and the relative-override anchor's Path.cwd() can raise
        # OSError; both must land in the envelope (review finding).
        findings.append(_op_failed_finding(f"resolving the loop-home root: {exc}"))
        return _emit(args, data, findings)
    branch = f"loop/{slug}"
    data["home"] = str(home)
    data["branch"] = branch
    steps: dict[str, str] = {name: "failed" for name in _STEP_NAMES}
    data["steps"] = steps

    # --- step: worktree (reconcile-then-act against git's own truth) -------
    try:
        existing = vcs.worktree_path_for_branch(repo_root, branch)
    except VcsCommandError as exc:
        findings.append(_op_failed_finding(f"resolving worktree state for {branch}: {exc}"))
        return _emit(args, data, findings)

    if existing is not None and existing.resolve() == home.resolve():
        # git still registers the worktree, but its directory may have been
        # deleted by hand rather than via `git worktree remove` (this repo's
        # own history has hit exactly that -- a failed removal still
        # de-registers). Trusting git's record alone would silently write
        # the marker/symlink into a phantom, non-functioning path.
        if not fs.is_dir(home):
            findings.append(
                _op_failed_finding(
                    f"git still registers a worktree for {branch} at {home}, "
                    "but that directory does not exist on disk (a stale/"
                    "prunable entry) -- run 'git worktree prune' and re-run "
                    "marshal init"
                )
            )
            return _emit(args, data, findings)
        steps["worktree"] = "skipped"
    elif existing is not None:
        findings.append(
            _op_failed_finding(
                f"branch {branch} is already checked out at {existing}, "
                f"expected {home} -- refusing to attempt a second worktree "
                "for the same branch"
            )
        )
        return _emit(args, data, findings)
    else:
        try:
            vcs.add_worktree(repo_root, home, branch, base=local_branch_ref("main"))
            steps["worktree"] = "done"
        except VcsCommandError as exc:
            findings.append(_op_failed_finding(str(exc)))
            return _emit(args, data, findings)

    # --- in-home project gate: BLOCKING, before the symlink can dangle ------
    # The pre-flight above checked the MAIN CHECKOUT's tree, but the symlink
    # written below resolves inside the HOME's tree -- content from a fresh
    # mint of `main` or a pre-existing loop/<slug> branch, either of which
    # can lack the project even when the main checkout has it (review
    # finding: an uncommitted brand-new project -- exactly when init first
    # runs -- passed the pre-flight and exited 0 with a DANGLING symlink).
    home_planning_dir = home / "_bmad-output" / "projects" / slug / "planning-artifacts"
    if not fs.is_dir(home_planning_dir):
        findings.append(
            _op_failed_finding(
                f"the home's checked-out tree has no _bmad-output/projects/"
                f"{slug}/planning-artifacts (looked at {home_planning_dir}) "
                "-- the project exists in the main checkout but not in the "
                "tree the symlink would resolve in (uncommitted project, or "
                f"a stale {branch} branch); commit the project to main (or "
                "update the loop branch) and re-run"
            )
        )
        return _emit(args, data, findings)

    # --- step: tier3_backlink (Story 1.5) ------------------------------------
    # Symlinks the home's gitignored Tier-3 store to the main checkout's
    # canonical copy at the same repo-relative path (ports
    # the retired switch launcher's ensure_tier3_backlink). Runs before the
    # marker/symlink pair below and is entirely independent of their desync
    # guard -- this backlink has its own convergence check.
    canonical = repo_root / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    local = home / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    try:
        tier3_link_target = fs.read_symlink_target(local)
    except FsError as exc:
        findings.append(_op_failed_finding(f"reading tier-3 backlink state: {exc}"))
        return _emit(args, data, findings)

    if tier3_link_target == canonical and fs.is_dir(canonical):
        # Converged: matching symlink target AND the canonical directory
        # still present -- zero further FsPort calls (AD-21/NFR-7's
        # idempotency bar).
        steps["tier3_backlink"] = "skipped"
    else:
        if tier3_link_target is None and fs.is_dir(local):
            # A real (non-symlink) directory already sits at `local` -- only
            # a STALE EMPTY one may be cleared to make way for the backlink;
            # a real, non-empty one is a safe refusal (MRS-INIT-005), not a
            # failure (mirrors ensure_tier3_backlink's own any(iterdir())
            # check, plus this repo's own live incident: a BMAD write-skill
            # populated the local Tier-3 path before the backlink existed).
            try:
                removed = fs.remove_empty_dir(local)
            except FsError as exc:
                findings.append(_op_failed_finding(f"removing stale tier-3 directory {local}: {exc}"))
                return _emit(args, data, findings)
            if not removed:
                findings.append(
                    Finding(
                        code="MRS-INIT-005",
                        severity=Severity.ERROR,
                        message=(
                            f"{local} is a real, non-empty directory -- "
                            f"refusing to replace it with a backlink to "
                            f"{canonical}; move its contents into that "
                            "canonical directory by hand (creating it if "
                            "absent), remove the then-empty local "
                            "directory, and re-run"
                        ),
                        path=str(local),
                    )
                )
                return _emit(args, data, findings)

        try:
            fs.ensure_dir(canonical)
            fs.repoint_symlink_atomic(local, canonical)
            steps["tier3_backlink"] = "done"
        except FsError as exc:
            findings.append(_op_failed_finding(str(exc)))
            return _emit(args, data, findings)

    # --- scope check: BLOCKING via sole verify_scope primitive (Story 20.7) ---
    marker_path = home / "_bmad" / "custom" / ".active-project"
    link_path = home / "_bmad-output" / "planning-artifacts"

    drift = verify_scope(home, slug)
    if drift is not None:
        blocked = _mrs_init_003_from_scope_drift(home, slug, drift, link_path)
        if blocked is not None:
            findings.append(blocked)
            return _emit(args, data, findings)

    # FsPort reads still drive skip/write for this invocation's FakeFs/real seam.
    try:
        marker_slug = _slug_from_marker(fs.read_text(marker_path))
        pending_links, blocked = _plan_top_level_links(fs, home, slug)
    except FsError as exc:
        findings.append(_op_failed_finding(f"reading marker/symlink state: {exc}"))
        return _emit(args, data, findings)
    if blocked is not None:  # Story 136.8: refused before a link or the marker is written
        findings.append(blocked)
        return _emit(args, data, findings)

    # --- step: symlink (both top-level links), written BEFORE the marker ------
    # planning-artifacts, then (Story 136.8) implementation-artifacts.
    try:
        for pending_path, pending_target in pending_links:
            fs.repoint_symlink_atomic(pending_path, pending_target)
        steps["symlink"] = "done" if pending_links else "skipped"
    except FsError as exc:
        findings.append(_op_failed_finding(str(exc)))
        return _emit(args, data, findings)

    # --- step: marker -----------------------------------------------------------
    if marker_slug == slug:
        steps["marker"] = "skipped"
    else:
        try:
            fs.write_text_atomic(marker_path, slug + "\n")
            steps["marker"] = "done"
        except FsError as exc:
            findings.append(_op_failed_finding(str(exc)))
            return _emit(args, data, findings)

    # --- mcp.json render (Story 6.9, AD-43): seed-not-overwrite, identical
    # to adapter seeds (Story 1.7) -- policy-declared MCP servers rendered
    # into the home, never overwriting an operator-edited file. Composes
    # the SAME project policy run_preflight composes (never
    # ~/.claude.json -- AD-43's own hard constraint: the user-scoped
    # registry is never read as authority and never written). A failure
    # here (MRS-INIT-004) reports but does not undo the four steps above,
    # which have already converged.
    mcp_project_data: Mapping[str, object] = {}
    mcp_policy_path = conventional_project_policy_path(slug)
    try:
        mcp_policy_present = mcp_policy_path.is_file()
    except OSError:
        # Same Python-3.12-ancestor-permission-error tolerance as
        # run_preflight's own identical guard (see that function's comment)
        # -- treat as present so _read_project_policy converts the failure
        # into its typed PolicyIOError finding instead of a raw crash.
        mcp_policy_present = True
    if mcp_policy_present:
        try:
            mcp_project_data = _read_project_policy(mcp_policy_path)
        except PolicyIOError as exc:
            findings.append(exc.finding)
    mcp_effective, mcp_policy_findings = policy.compose(project_slug=slug, project=mcp_project_data, flags={})
    findings.extend(mcp_policy_findings)
    mcp_status, mcp_render_findings = _render_mcp_json(mcp_effective, home, fs)
    data["mcp_json"] = {"status": mcp_status}
    findings.extend(mcp_render_findings)

    # shlex.quote keeps the line directly pasteable even when the home path
    # needs shell quoting (a BMAD_LOOP_HOME_ROOT override containing a
    # space); it is a no-op for the common unspaced path, and the slug's
    # charset never needs quoting (review finding).
    data["launch_line"] = f"cd {shlex.quote(str(home))} && export BMAD_ACTIVE_PROJECT={shlex.quote(slug)}"
    return _emit(args, data, findings)


def _render_text(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching ``cli/config.py``'s own
    ``_render_text`` convention."""
    lines = [f"init: {data['slug']}"]
    if "home" in data:
        lines.append(f"home: {data['home']}")
    if "branch" in data:
        lines.append(f"branch: {data['branch']}")
    if "steps" in data:
        lines.append("steps:")
        for name in _STEP_NAMES:
            lines.append(f"  {name}: {data['steps'][name]}")
    if "mcp_json" in data:
        lines.append(f"mcp_json: {data['mcp_json']['status']}")
    if "launch_line" in data:
        lines.append(f"launch: {data['launch_line']}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    verdict_value = compute_verdict(tuple(findings))
    envelope = build_envelope(command="init", verdict=verdict_value, data=data, findings=tuple(findings))
    # flush=True + the broken-pipe guard mirror cli/config.py::run_config
    # exactly -- see that function's comment for the full rationale (stdout
    # is block-buffered when piped/redirected, so an un-flushed write never
    # touches the fd inside this guard).
    try:
        if args.format == "json":
            print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True), flush=True)
        else:
            print(_render_text(envelope.data, envelope.findings), flush=True)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


# =====================================================================
# ``marshal homes`` (Story 1.6, FR-4/FR-8) -- read-only, never writes.
# =====================================================================


def _homes_op_failed_finding(message: str) -> Finding:
    return Finding(code="MRS-HOMES-003", severity=Severity.ERROR, message=message)


def _gather_home_facts(entry: WorktreeEntry, repo_root: Path, fs: FsPort) -> status.HomeFacts:
    """Reads ONE ``loop/<slug>`` worktree's raw state via ``FsPort`` --
    ``entry.branch`` is guaranteed ``loop/``-prefixed by ``run_homes``'s own
    discovery filter before this is ever called."""
    assert entry.branch is not None  # narrows for the type checker; see docstring
    slug = entry.branch.removeprefix("loop/")
    marker_path = entry.path / "_bmad" / "custom" / ".active-project"
    link_path = entry.path / "_bmad-output" / "planning-artifacts"
    tier3_local_path = entry.path / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    tier3_canonical_path = repo_root / "_bmad-output" / "projects" / slug / "implementation-artifacts"

    marker_text = fs.read_text(marker_path)
    symlink_target = fs.read_symlink_target(link_path)
    # A real (non-symlink) directory or file at the planning-artifacts path
    # is NOT "symlink absent" -- it means writes no longer reach the
    # canonical project tree. Same occupancy distinction as the Tier-3 probe
    # below, applied to the OTHER symlink this command checks (review
    # finding: previously read as benign absence).
    link_occupied = symlink_target is None and fs.exists(link_path)
    # Genuinely NOTHING at the local Tier-3 path (no symlink, no directory,
    # no file) has no realpath worth comparing -- None mirrors "absence is
    # not a violation" (core/status.py's own docstring). A REAL, non-symlink
    # occupant there is a distinct third state, not absence: a DIRECTORY is
    # exactly what init's own MRS-INIT-005 refuses to silently replace, and
    # a plain FILE blocks any future backlink the same way (review finding:
    # the first occupancy fix probed is_dir only, leaving the file case read
    # as absence) -- either means Tier-3 is NOT single-sourced for this
    # home. Resolving it anyway (it resolves to itself, since there is no
    # link to follow) lets the ordinary realpath comparison below catch the
    # divergence as MRS-HOMES-002 rather than this being silently reported
    # as clean (review finding).
    tier3_local_target = fs.read_symlink_target(tier3_local_path)
    tier3_occupied = tier3_local_target is not None or fs.exists(tier3_local_path)
    tier3_local_realpath = fs.resolve_path(tier3_local_path) if tier3_occupied else None
    tier3_canonical_realpath = fs.resolve_path(tier3_canonical_path)
    # A backlink that resolves to the RIGHT path can still dangle: the
    # canonical store itself may have been deleted after provisioning.
    # init's own convergence check has always required is_dir(canonical);
    # gather the same fact so core/status can name that state instead of
    # blessing it (review finding).
    tier3_canonical_is_dir = fs.is_dir(tier3_canonical_path)

    return status.HomeFacts(
        path=entry.path,
        branch=entry.branch,
        marker_text=marker_text,
        symlink_target=symlink_target,
        tier3_local_realpath=tier3_local_realpath,
        tier3_canonical_realpath=tier3_canonical_realpath,
        link_occupied=link_occupied,
        tier3_canonical_is_dir=tier3_canonical_is_dir,
    )


def _gather_main_checkout_facts(main_entry: WorktreeEntry, repo_root: Path, fs: FsPort) -> status.MainCheckoutFacts:
    """Reads the main checkout's own raw state via ``FsPort``. Sub-paths are
    built from ``repo_root`` (not ``main_entry.path``) -- both name the same
    directory, but ``repo_root`` is this module's one authoritative value for
    it everywhere else."""
    marker_path = repo_root / "_bmad" / "custom" / ".active-project"
    link_path = repo_root / "_bmad-output" / "planning-artifacts"
    marker_text = fs.read_text(marker_path)
    symlink_target = fs.read_symlink_target(link_path)
    # Same occupancy probe as _gather_home_facts (review finding): a real
    # directory materialized where the main checkout's planning-artifacts
    # symlink belongs is the hand-configuration state the two-way rule
    # exists to name, not benign absence.
    link_occupied = symlink_target is None and fs.exists(link_path)
    return status.MainCheckoutFacts(
        path=repo_root,
        branch=main_entry.branch,
        marker_text=marker_text,
        symlink_target=symlink_target,
        link_occupied=link_occupied,
    )


def run_homes(
    args: argparse.Namespace,
    *,
    vcs: VcsPort | None = None,
    fs: FsPort | None = None,
) -> int:
    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()

    findings: list[Finding] = []
    data: dict[str, object] = {}

    try:
        invocation_dir = Path.cwd()
    except OSError as exc:
        findings.append(_homes_op_failed_finding(f"resolving the current working directory: {exc}"))
        return _emit_homes(args, data, findings)
    try:
        repo_root = vcs.repo_common_root(invocation_dir)
    except VcsCommandError as exc:
        findings.append(_homes_op_failed_finding(f"resolving the repo root: {exc}"))
        return _emit_homes(args, data, findings)

    try:
        worktrees = vcs.list_worktrees(repo_root)
    except VcsCommandError as exc:
        findings.append(_homes_op_failed_finding(f"listing worktrees: {exc}"))
        return _emit_homes(args, data, findings)

    # Identify the main checkout by REALPATH (not a raw-string/ordinal
    # assumption about git's own listing order) -- every OTHER loop/<slug>
    # entry becomes a home candidate; anything else (a detached-HEAD
    # worktree, an unrelated hand-made linked worktree) is neither.
    try:
        repo_root_realpath = fs.resolve_path(repo_root)
        main_entry: WorktreeEntry | None = None
        home_entries: list[WorktreeEntry] = []
        for entry in worktrees:
            if fs.resolve_path(entry.path) == repo_root_realpath:
                main_entry = entry
            elif entry.branch is not None and entry.branch.startswith("loop/"):
                home_entries.append(entry)
    except FsError as exc:
        findings.append(_homes_op_failed_finding(f"resolving worktree paths: {exc}"))
        return _emit_homes(args, data, findings)

    if main_entry is None:
        findings.append(
            _homes_op_failed_finding(
                f"'git worktree list' for {repo_root} did not include an entry for the main checkout itself"
            )
        )
        return _emit_homes(args, data, findings)

    try:
        gathered_home_facts: list[status.HomeFacts] = []
        for entry in home_entries:
            # git still registers the worktree, but its directory may have
            # been deleted by hand rather than via `git worktree remove`
            # (mirrors run_init's own identical guard for the same known
            # failure mode). Every FsPort read below would silently return
            # None for a missing path, misreporting a genuinely stale/
            # prunable home as a harmless "never provisioned" one (review
            # finding) -- named as its own finding instead, and excluded
            # from data.homes rather than gathered.
            if not fs.is_dir(entry.path):
                findings.append(
                    _homes_op_failed_finding(
                        f"git still registers a worktree for {entry.branch} at "
                        f"{entry.path}, but that directory does not exist on "
                        "disk (a stale/prunable entry) -- run "
                        "'git worktree prune'"
                    )
                )
                continue
            gathered_home_facts.append(_gather_home_facts(entry, repo_root, fs))
        home_facts = tuple(gathered_home_facts)
        main_facts = _gather_main_checkout_facts(main_entry, repo_root, fs)
    except FsError as exc:
        findings.append(_homes_op_failed_finding(f"reading loop-home state: {exc}"))
        return _emit_homes(args, data, findings)

    evaluation = status.evaluate_homes(home_facts, main_facts)
    data["homes"] = [dict(row) for row in evaluation.homes]
    data["main_checkout"] = dict(evaluation.main_checkout)
    findings.extend(evaluation.findings)

    return _emit_homes(args, data, findings)


def _render_text_homes(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching ``_render_text``'s own
    convention for ``init``."""
    lines = ["homes:"]
    for row in data.get("homes", []):
        lines.append(f"  {row['slug']} ({row['path']}):")
        lines.append(f"    branch: {row['branch']}")
        lines.append(f"    active_project: {row['active_project']}")
        lines.append(f"    desynced: {row['desynced']}")
        # Marshal Story 139.18: a parked home shows as parked -- the SAME `home_state` the JSON row carries (139.7).
        if row.get("home_state"):
            lines.append(f"    home_state: {row['home_state']}")
    if "main_checkout" in data:
        row = data["main_checkout"]
        lines.append(f"main_checkout ({row['path']}):")
        lines.append(f"  branch: {row['branch']}")
        lines.append(f"  active_project: {row['active_project']}")
        lines.append(f"  desynced: {row['desynced']}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit_homes(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    verdict_value = compute_verdict(tuple(findings))
    envelope = build_envelope(command="homes", verdict=verdict_value, data=data, findings=tuple(findings))
    # Same flush + broken-pipe-suppression convention as _emit (init's own)
    # and cli/config.py::run_config.
    try:
        if args.format == "json":
            print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True), flush=True)
        else:
            print(_render_text_homes(envelope.data, envelope.findings), flush=True)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


# =====================================================================
# ``marshal preflight`` (Story 1.7, FR-7/FR-47/FR-52).
# =====================================================================

# The default machine-scoped state path (AD-37's fourth write target),
# overridable via MARSHAL_STATE_HOME -- mirrors BMAD_LOOP_HOME_ROOT's own
# override convention. This fact ("has the operator answered this adapter's
# trust dialog on THIS MACHINE") belongs to the operator's machine and the
# adapter, not to any one project's loop home -- see the spec's Design Notes.
_ACK_STATE_FILENAME = "adapter-acknowledgements.json"

_SUSTAINED_AUTOMATION_CAVEAT = (
    "once acknowledged, bmad-loop will launch this adapter unattended and "
    "repeatedly for every future session against every project -- "
    "acknowledge only after personally running the adapter once and "
    "answering its own first-run trust dialog on this machine"
)


def _machine_state_dir() -> Path:
    """AD-37's single declared machine-scoped path (the BASE directory, not
    any one fact's filename) -- extracted from this function's own former
    body (Story 6.4, FR-43) so a second machine-scoped fact
    (``cli/adapters.py``'s own adapter-probe record) resolves through the
    SAME override/anchoring logic rather than a second, driftable copy of
    it. Behavior unchanged: ``_ack_state_path`` below is now a one-line
    caller."""
    override = os.environ.get(ENV_MARSHAL_STATE_HOME)
    base = Path(override).expanduser() if override else Path.home() / ".local" / "state" / "pyforge-marshal"
    if not base.is_absolute():
        # Same anchoring as _loop_home_root's own BMAD_LOOP_HOME_ROOT
        # override (review finding: a relative MARSHAL_STATE_HOME would
        # otherwise resolve against a DIFFERENT directory on every
        # invocation with a different CWD, so the acknowledgement would
        # never appear to "stick" from the operator's point of view).
        base = Path.cwd() / base
    return base


def _ack_state_path() -> Path:
    return _machine_state_dir() / _ACK_STATE_FILENAME


def _read_acknowledged(fs: FsPort, path: Path) -> set[str]:
    """The set of adapter names ever acknowledged on this machine. Absent,
    unreadable, or malformed (not valid JSON, or not a JSON array of
    strings) all read as the empty set -- this is Marshal's own internal
    state file, never hand-edited, so a defensive "nothing acknowledged yet"
    is the safe degrade rather than a raised exception."""
    try:
        text = fs.read_text(path)
    except FsError:
        return set()
    if text is None:
        return set()
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        return set()
    if not isinstance(parsed, list):
        return set()
    return {item for item in parsed if isinstance(item, str)}


def _write_acknowledged(fs: FsPort, path: Path, names: set[str]) -> None:
    fs.write_text_atomic(path, json.dumps(sorted(names), indent=2) + "\n")


def add_preflight_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``preflight`` subcommand (Story 1.7, FR-7/FR-47/FR-52)."""
    parser = subparsers.add_parser(
        "preflight",
        help="Verify a loop home can run, seed adapter config, and gate on first-run acknowledgement.",
        description=(
            "Resolves the composed policy and the configured adapter's "
            "declarative profile, reports harness/multiplexer/adapter/"
            "story-feed/verify-command/single-checkout presence and "
            "resolvability, copies the adapter's declared gitignored seed "
            "files into the home (copy-when-absent, real bytes), and blocks "
            "on an unacknowledged adapter first-run requirement."
        ),
    )
    parser.add_argument("slug", help="The BMAD project slug whose loop home to preflight.")
    writes = parser.add_mutually_exclusive_group()  # Story 136.9: --check writes nothing, so it refuses --acknowledge
    writes.add_argument(
        "--acknowledge",
        metavar="ADAPTER",
        default=None,
        help=(
            "Record this machine's acknowledgement of ADAPTER's first-run requirement "
            "(idempotent), before the first-run check runs in this same invocation."
        ),
    )
    writes.add_argument(
        "--check",
        action="store_true",
        help=_PREFLIGHT_CHECK_HELP,
    )
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Output format (default: text).")
    parser.set_defaults(handler=run_preflight)


def _shared_git_state_findings(vcs: VcsPort, home: Path) -> tuple[list[Finding], dict]:
    """S-1.11 (FR-178): does the SHARED git directory carry an ignore rule that
    shadows tracked files?

    Every loop home and every per-story worktree resolves ``--git-common-dir``
    to the SAME ``.git``. ``info/exclude`` is therefore repo-wide state any dev
    session can write, and Marshal's isolation contract (FR-8) -- worktrees and
    branches -- structurally cannot see it. Observed three times on 2026-08-09,
    once while a run was live: the rule for the skill folder of the day re-added, hiding NEW files
    from ``git status`` AND ``git add -A`` in every worktree at once. It nearly
    cost a commit its own new test file.

    The test is "does this rule shadow TRACKED paths", not "is this rule on a
    list". A rule matching nothing tracked is ordinary local hygiene and stays
    silent; one matching tracked paths hides their future siblings, invisibly.
    That needs no baseline to maintain and no vocabulary to keep current -- it
    is self-validating against the repo as it actually is.

    WARN, never ERROR: this is a diagnostic about shared state, not a reason to
    refuse to run a loop. Any failure to read is reported as no finding rather
    than a refusal."""
    findings: list[Finding] = []
    data: dict = {}
    try:
        repo_root = vcs.repo_common_root(home)
        exclude = repo_root / ".git" / "info" / "exclude"
        text = exclude.read_text(encoding="utf-8", errors="replace")
    except VcsCommandError, OSError:
        return findings, data
    shadowing: list[dict] = []
    for raw in text.splitlines():
        rule = raw.strip()
        if not rule or rule.startswith("#") or rule.startswith("!"):
            continue
        matched = vcs.tracked_paths_matching(repo_root, rule)
        if matched:
            shadowing.append({"rule": rule, "tracked_shadowed": len(matched), "example": matched[0]})
    data["shared_git_exclude_rules_shadowing_tracked"] = shadowing
    for entry in shadowing:
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-013",
                severity=Severity.WARN,
                message=(
                    f"the SHARED git directory's info/exclude carries "
                    f"{entry['rule']!r}, which shadows {entry['tracked_shadowed']} "
                    f"tracked path(s) (e.g. {entry['example']}). info/exclude is "
                    f"repo-wide -- every loop home and story worktree shares one "
                    f"--git-common-dir -- and it hides only NEW files, so neither "
                    f"`git status` nor `git add -A` will show what it is "
                    f"suppressing. Remove the rule unless it is deliberate."
                ),
            )
        )
    return findings, data


def _home_currency_findings(vcs: VcsPort, home: Path, slug: str) -> tuple[list[Finding], dict]:
    """S-1.12 (FR-180): is this loop home CURRENT with main before we start a loop run in it?

    Preflight is the chokepoint every loop passes through, which is why the check
    lives here and not only in the landing path. S-4.12 makes a LANDING leave the
    home current -- but a landing done by hand (`gh pr merge`, as every landing on
    2026-08-09 was) never runs that code, so relying on it alone leaves the hole
    wide open. Preflight cannot be skipped.

    **Why ERROR, not WARN.** A stale home degrades SILENTLY: the S-13.7 surface
    guard only bites when drift GATES, and a home carrying an old baseline sees its
    drift as non-gating `[drift-presumed]`, so `spec_surface_check` exits 0 and the
    loop never reconciles. Measured 2026-08-09 -- steward (current home)
    self-reconciled 4/4, mason (stale home) 0/3, and NOTHING reported why: nothing
    failed and nothing was logged, three stories' worth of governance simply did
    not happen. It is also trivially clearable by one `git merge --ff-only`, so it
    gates without ever being an unclearable red.

    Any probe failure returns no finding: a diagnostic must not become a refusal.
    """
    findings: list[Finding] = []
    data: dict = {}
    try:
        repo_root = vcs.repo_common_root(home)
        # `resolve_ref` prefixes refs/heads/ -- it resolves BRANCH NAMES only, not
        # `HEAD` or `origin/main`. An earlier cut passed both and every probe raised
        # VcsCommandError, which this function swallows, so the check silently did
        # NOTHING while its unit tests passed: the fake returned whatever it was
        # told and never modelled the real semantics. `worktree_head_sha` is the
        # port method that actually answers "what is this home at".
        main_sha = vcs.resolve_ref(repo_root, "main")
        head = vcs.worktree_head_sha(home)
    except VcsCommandError, OSError, subprocess.SubprocessError:
        return findings, data
    data["home_head"] = head[:10]
    data["main_head"] = main_sha[:10]
    data["home_current_with_main"] = head == main_sha
    if head == main_sha:
        return findings, data
    try:
        behind = vcs.merge_base(repo_root, head, main_sha) == head
    except VcsCommandError, OSError, subprocess.SubprocessError:
        behind = True
    if behind:
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-014",
                severity=Severity.ERROR,
                message=(
                    f"loop home {slug!r} is BEHIND main ({head[:10]} vs {main_sha[:10]}) "
                    f"-- spinning now would run stories against a stale baseline and "
                    f"the spec-surface guard would silently stop biting (measured "
                    f"2026-08-09: a current home self-reconciled 4/4, a stale one 0/3, "
                    f"with nothing reported). Fix: git -C {home} merge --ff-only "
                    f"refs/remotes/origin/main && marshal config --project {slug} "
                    f"--write-harness-policy {home}"
                ),
            )
        )
    return findings, data


def run_preflight(
    args: argparse.Namespace,
    *,
    vcs: VcsPort | None = None,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    kit_probe=None,
    kit_index_builder=None,
    mcp_probe: McpProbePort | None = None,
) -> int:
    """Story 28.3 adds two more DI seams alongside ``vcs``/``fs``/``harness``:
    ``kit_probe`` (a ``seed.detect.kit.probe_instrument``-shaped callable
    deciding whether an instrument is available) and ``kit_index_builder``
    (a ``seed.verbs.kit.IndexBuilder``). Production supplies neither, so the
    real probes run.

    They exist for the same reason the other three do, and one specific
    failure made it necessary: without them a test's kit outcome is decided
    by whether the DEVELOPER'S SHELL happens to carry
    ``.pixi/envs/local-recipes/bin`` on ``PATH``. It does locally and does
    not on CI -- ``.github/workflows/coverage-gates.yml`` installs the
    ``pyforge-marshal`` env, which declares none of the three instruments --
    nor on macOS, where caveman and codegraph cannot be installed at all.
    A test that inherits availability from the machine is green here and red
    there; injecting it makes the scenario the test claims to cover the one
    it actually runs."""
    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()

    slug, check = args.slug, bool(getattr(args, "check", False))  # Story 136.9: with --check, no write below runs
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug, "check": True} if check else {"slug": slug}

    # --- slug shape -- blocking, before ANY filesystem read/write (review
    # finding: an unvalidated slug reached _home_path/conventional_project_
    # policy_path below and, via '..'/an absolute path, could resolve OUTSIDE
    # loop_home_root entirely -- the seed-copy step would then write real
    # bytes there, violating AD-11. Mirrors run_init's own MRS-INIT-001 gate,
    # reusing the SAME shape check (core.policy.is_valid_project_slug, which
    # excludes '/' from its charset) rather than a second regex. -----------
    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-010",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit_preflight(args, data, findings)

    # --- loop home must exist -- blocking, before any of the eight checks ---
    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-009",
                severity=Severity.ERROR,
                message=f"resolving the loop-home root: {exc}",
            )
        )
        return _emit_preflight(args, data, findings)
    data["home"] = str(home)

    if not fs.is_dir(home):
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-009",
                severity=Severity.ERROR,
                message=(f"loop home not provisioned: {home} is not a directory -- run 'marshal init {slug}' first"),
                path=str(home),
            )
        )
        return _emit_preflight(args, data, findings)

    # --- composed policy (S-1.3) -- its own findings merge into ours --------
    project_data: Mapping[str, object] = {}
    policy_path = conventional_project_policy_path(slug)
    try:
        policy_present = policy_path.is_file()
    except OSError:
        # Python 3.12 pathlib raises PermissionError for an unreadable
        # ancestor (3.13+ suppresses all OSError -- the same class
        # fs_local.py backports for this package's 3.12 floor). Treat it as
        # present so _read_project_policy converts the identical failure
        # into its typed PolicyIOError finding instead of a raw crash
        # (review finding).
        policy_present = True
    if policy_present:
        try:
            project_data = _read_project_policy(policy_path)
        except PolicyIOError as exc:
            findings.append(exc.finding)
    effective, policy_findings = policy.compose(project_slug=slug, project=project_data, flags={})
    findings.extend(policy_findings)

    # --- repo root -- needed by main_checked_out_once and the seed-copy source
    repo_root: Path | None
    repo_root_error: str | None
    try:
        repo_root = vcs.repo_common_root(Path.cwd())
        repo_root_error = None
    except (OSError, VcsCommandError) as exc:
        repo_root = None
        repo_root_error = str(exc)
    if repo_root is not None:
        # Marshal Story 139.10 (CAP-311): settings that move where v7 resolves `_bmad/` are reported.
        findings.extend(project_root_setting_findings(repo_root, fs.read_text))

    # --- harness presence/version --------------------------------------------
    if not harness.binary_present("bmad-loop"):
        data["harness_version"] = None
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-001",
                severity=Severity.ERROR,
                message="harness binary 'bmad-loop' not found on PATH",
            )
        )
    else:
        harness_version = harness.harness_version()
        data["harness_version"] = harness_version
        # Story 1.9 (FR-52/FR-57): graduated two-tier split using the
        # adapters.harness_bmadloop seam's harness_version_is_major_mismatch
        # (which already treats None as a mismatch, so the PREDICATE needs
        # no separate `is None` check here -- only the message wording
        # below branches on it) and harness_version_in_range -- the same
        # harness_version_in_range function cli/main.py's --version also
        # calls for its own out-of-range warning. Undeterminable or a
        # genuine major-version mismatch still blocks (unchanged
        # MRS-PREFLIGHT-002 tier); a determinable, same-major version
        # outside the declared minor range now warns instead
        # (MRS-PREFLIGHT-011, non-blocking) rather than sharing -002's
        # blocking tier with the undeterminable/major-mismatch case, as it
        # did before this story.
        if harness_version_is_major_mismatch(harness_version):
            # Name the ACTUAL problem (review-caught, the same wording fix
            # cli/main.py's _version_text got): an undetermined or
            # unparseable "version" is not numerically "outside the
            # supported range" -- it is not a version at all.
            if harness_version is None:
                message = (
                    "harness version could not be determined -- expected a "
                    f"bmad-loop version in {HARNESS_VERSION_RANGE_TEXT}"
                )
            elif harness_version_tuple(harness_version) is None:
                message = (
                    f"harness version {harness_version!r} could not be parsed "
                    f"-- expected a version in {HARNESS_VERSION_RANGE_TEXT}"
                )
            else:
                message = (
                    f"harness version {harness_version!r} has a different "
                    "major version than the supported range "
                    f"{HARNESS_VERSION_RANGE_TEXT}"
                )
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-002",
                    severity=Severity.ERROR,
                    message=message,
                )
            )
        elif not harness_version_in_range(harness_version):
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-011",
                    severity=Severity.WARN,
                    message=(
                        f"harness version {harness_version!r} is outside the "
                        f"supported range {HARNESS_VERSION_RANGE_TEXT} (same "
                        "major version -- non-blocking)"
                    ),
                )
            )

    # --- multiplexer -----------------------------------------------------------
    try:
        backend_name, backend_available = harness.multiplexer_backend_available()
    except HarnessError as exc:
        backend_name, backend_available = "", False
        findings.append(Finding(code="MRS-PREFLIGHT-003", severity=Severity.ERROR, message=str(exc)))
    else:
        if not backend_available:
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-003",
                    severity=Severity.ERROR,
                    message=f"multiplexer backend {backend_name!r} is not available",
                )
            )
    data["multiplexer"] = {"backend": backend_name, "available": backend_available}

    # --- adapter name resolution (the SAME render_policy_toml marshal config uses) --
    adapter_name: str | None
    try:
        rendered = render_policy_toml(effective)
    except ValueError as exc:
        adapter_name = None
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-004",
                severity=Severity.ERROR,
                message=f"cannot resolve the configured adapter: {exc}",
            )
        )
    else:
        parsed_policy = tomllib.loads(rendered)
        adapter_name = parsed_policy.get("adapter", {}).get("name")
        if not isinstance(adapter_name, str) or not adapter_name:
            # Fail loud, never open (review finding): a rendered policy with
            # no [adapter].name previously left adapter_name None with NO
            # finding, so the adapter check, seeding, and the first-run gate
            # all silently skipped and preflight could exit 0 having gated
            # nothing. Unreachable while the vendored template always emits
            # the baseline name -- this guards the template edit that would
            # make it reachable.
            adapter_name = None
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-004",
                    severity=Severity.ERROR,
                    message=(
                        "cannot resolve the configured adapter: the rendered harness policy declares no [adapter].name"
                    ),
                )
            )

    adapter_binary_name: str | None = None
    adapter_present = False
    seed_files: tuple[str, ...] = ()
    first_run_note = ""
    if adapter_name is not None:
        try:
            adapter_binary_name = harness.adapter_binary(adapter_name, home)
        except HarnessError as exc:
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-004",
                    severity=Severity.ERROR,
                    message=f"cannot resolve adapter {adapter_name!r}: {exc}",
                )
            )
        else:
            adapter_present = harness.binary_present(adapter_binary_name)
            if not adapter_present:
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-004",
                        severity=Severity.ERROR,
                        message=(f"adapter {adapter_name!r} binary {adapter_binary_name!r} not found on PATH"),
                    )
                )
            # Both draw from the SAME resolved profile as adapter_binary
            # above, so a failure here would be the identical root cause
            # already reported -- HarnessError is not re-raised as a second
            # finding.
            try:
                seed_files = harness.adapter_seed_files(adapter_name, home)
            except HarnessError:
                seed_files = ()
            try:
                first_run_note = harness.adapter_first_run_note(adapter_name, home)
            except HarnessError:
                first_run_note = ""
    data["adapter"] = {"name": adapter_name, "binary_present": adapter_present}

    # --- story feed -------------------------------------------------------------
    # Story 139.7 (MARSHL-CAP-309): while the loop homes are
    # parked the story feed bmad-loop reads no longer exists, so its check and
    # the Tier-3 drift check it gates give way to the one parked finding (WARN:
    # a parked, otherwise sound home exits 0).
    feed_error: str | None = None
    if status.LOOP_HOMES_PARKED:
        data["story_feed"] = {"parked": True, "reason": status.PARKED_REASON}
        findings.append(status.parked_finding())
    else:
        feed_error = harness.story_feed_error(home)
        data["story_feed"] = {"resolvable": feed_error is None, "error": feed_error}
        if feed_error is not None:
            findings.append(Finding(code="MRS-PREFLIGHT-005", severity=Severity.ERROR, message=feed_error))

    # --- Tier-3 feed drift against the tracked ledger (2026-09-10) ---------------
    # `story_feed_error`/`story_feed_keys` above only prove the Tier-3
    # `sprint-status.yaml` bmad-loop reads PARSES -- they say nothing about
    # whether it still agrees with the TRACKED `sprint-status-ledger.yaml`
    # `marshal factory dispatch` reads instead. Nothing
    # keeps the two in sync automatically (`marshal refresh` now
    # regenerates the Tier-3 copy, but a loop between refreshes, or a
    # ledger edited by hand, can still drift). A stale Tier-3 copy is not an
    # error there -- it just silently omits stories, so `bmad-loop run`
    # reports "no actionable stories" with no error at all. Live incident
    # 2026-09-10: pyforge-mason's Tier-3 copy sat 4 days stale, missing two
    # whole epics, before this check existed. WARN, never blocking --
    # `marshal refresh` is the fix, this is only the smoke detector.
    if not status.LOOP_HOMES_PARKED and feed_error is None and repo_root is not None:
        project_dir = repo_root / "_bmad-output" / "projects" / slug
        ledger_path = project_dir / "planning-artifacts" / "sprint-status-ledger.yaml"
        try:
            ledger_raw = harness.ledger_story_statuses(ledger_path)
            tier3_raw = harness.ledger_story_statuses(project_dir / "implementation-artifacts" / "sprint-status.yaml")
        except HarnessError:
            ledger_raw = tier3_raw = ()
        if ledger_raw or tier3_raw:
            ledger_actionable = {k for k, v in ledger_raw if v in _PREFLIGHT_ACTIONABLE_STATUSES}
            tier3_actionable = {k for k, v in tier3_raw if v in _PREFLIGHT_ACTIONABLE_STATUSES}
            missing = sorted(ledger_actionable - tier3_actionable)
            data["story_feed"]["tier3_drift"] = missing
            if missing:
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-016",
                        severity=Severity.WARN,
                        message=(
                            f"sprint-status.yaml (Tier-3) is stale against the "
                            f"tracked ledger: {len(missing)} actionable "
                            f"stor{'y is' if len(missing) == 1 else 'ies are'} "
                            f"missing (e.g. {missing[0]!r}) -- "
                            "`marshal factory loop` will silently see fewer "
                            "stories than `marshal factory dispatch` does. "
                            "Run `marshal refresh --project "
                            f"{slug}` to regenerate it."
                        ),
                        path=str(ledger_path),
                    )
                )

    # --- verify commands ---------------------------------------------------------
    verify_entries: list[dict[str, object]] = []
    for command in effective.verify_commands.value:
        try:
            tokens = shlex.split(command)
        except ValueError:
            tokens = []
        program = tokens[0] if tokens else None
        resolvable = bool(program) and harness.binary_present(program)
        verify_entries.append({"command": command, "resolvable": resolvable})
        if not resolvable:
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-006",
                    severity=Severity.ERROR,
                    message=f"verify command {command!r} is not resolvable on PATH",
                )
            )
    data["verify_commands"] = verify_entries

    # --- MCP tool surface resolvability (Story 6.9, AD-43) -----------------------
    mcp_entries, mcp_probe_findings = _probe_mcp_servers(
        slug, home, effective, fs, harness, mcp_probe=mcp_probe, handshake=not check
    )
    data["mcp_servers"] = mcp_entries
    findings.extend(mcp_probe_findings)

    # --- main checked out exactly once -------------------------------------------
    if repo_root is None:
        data["main_checked_out_once"] = False
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-007",
                severity=Severity.ERROR,
                message=f"cannot verify main is checked out once: {repo_root_error}",
            )
        )
    else:
        try:
            worktree_entries = vcs.list_worktrees(repo_root)
        except VcsCommandError as exc:
            data["main_checked_out_once"] = False
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-007",
                    severity=Severity.ERROR,
                    message=f"cannot list worktrees to verify main is checked out once: {exc}",
                )
            )
        else:
            try:
                # Mirrors run_homes's own identical try/except around its
                # resolve_path calls (review finding: this block previously
                # called resolve_path unguarded, unlike its sibling command
                # in the same file -- an FsError here, e.g. a
                # permission-denied ancestor, crashed the whole command
                # instead of yielding MRS-PREFLIGHT-007).
                repo_root_realpath = fs.resolve_path(repo_root)
                violators = [
                    entry.path
                    for entry in worktree_entries
                    if entry.branch == "main" and fs.resolve_path(entry.path) != repo_root_realpath
                ]
            except FsError as exc:
                data["main_checked_out_once"] = False
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-007",
                        severity=Severity.ERROR,
                        message=f"cannot resolve worktree paths to verify main is checked out once: {exc}",
                    )
                )
                violators = None
            if violators is not None:
                data["main_checked_out_once"] = not violators
            if violators:
                other_paths = ", ".join(str(path) for path in violators)
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-007",
                        severity=Severity.ERROR,
                        message=(f"main is checked out in more than one worktree: {repo_root} and {other_paths}"),
                    )
                )

    # --- seed files: copy-when-absent, real bytes, halt after one failure -------
    seed_entries: list[dict[str, object]] = []
    halted = False
    for rel in seed_files:
        if halted:
            seed_entries.append({"path": rel, "status": "failed"})
            continue
        dst = home / rel
        if fs.exists(dst):
            seed_entries.append({"path": rel, "status": "skipped"})
            continue
        if repo_root is None:
            seed_entries.append({"path": rel, "status": "failed"})
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-009",
                    severity=Severity.ERROR,
                    message=(f"cannot seed {dst}: the main checkout could not be resolved: {repo_root_error}"),
                    path=str(dst),
                )
            )
            halted = True
            continue
        src = repo_root / rel
        if not fs.exists(src):
            # bmad_loop.install.provision_worktree's own copy-when-absent
            # semantics: a seed entry with no source in the main checkout is
            # nothing to seed, not a failure -- an operator who never made a
            # given optional config file must not fail preflight over it.
            seed_entries.append({"path": rel, "status": "skipped"})
            continue
        try:
            if not check:
                fs.copy_file(src, dst)
            seed_entries.append({"path": rel, "status": "would-copy" if check else "copied"})
        except FsError as exc:
            seed_entries.append({"path": rel, "status": "failed"})
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-009",
                    severity=Severity.ERROR,
                    message=f"cannot seed {dst}: {exc}",
                    path=str(dst),
                )
            )
            halted = True
    data["seed_files"] = seed_entries

    # --- token-economy kit (Story 28.3, SPEC-marshal-token-economy CAP-3/CAP-4) --
    # Genesis owns provisioning: the caveman skill, the CCR store directory,
    # and the codegraph index exist in a loop home because THIS step put
    # them there, never because an operator ran a per-home ritual (the
    # story's own Never bullet). Each item is gated by its own `[context]`
    # layer, so a home with the block absent -- today, every home -- does
    # exactly nothing here and reports an empty list.
    #
    # The `[context]` declaration is resolved from the HOME's own policy
    # files rather than from `effective` above. `effective` composes without
    # the repo-defaults layer (a pre-existing asymmetry Story 28.2 already
    # deferred as out of proportion to fix here -- it would change
    # resolution for all 30 policy keys on preflight), and reading it here
    # would make preflight and `marshal seed kit --repo-root <home>`
    # disagree about the same declaration. `seed_cli.resolve_context_layers`
    # is the single site both now use.
    #
    # Cost, stated rather than hidden AND surfaced to the operator rather
    # than left in this comment: with the `structure-graph` layer enabled
    # and no index yet, this step runs a real `codegraph init` and can take
    # minutes on a large repo. `seed.verbs.kit.timeout_note()` renders the
    # actual ceilings (derived from the constants, never restated), and it
    # goes into the reported line below so the number reaches a log.
    #
    # GATED ON `halted`: the seed-file loop above is explicitly
    # halt-after-one-failure, and a home whose seeding hard-failed
    # (MRS-PREFLIGHT-009, ERROR) is not a home to then spend up to
    # `INDEX_TIMEOUT_S` provisioning. Skipping is reported, never silent --
    # the same rule the seed loop itself follows for its own remaining
    # entries.
    if halted:
        data["token_economy_kit"] = []
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-015",
                severity=Severity.INFO,
                message=(
                    "token-economy kit not provisioned: seeding halted earlier in "
                    "this preflight, so the home is not in a state to provision into"
                ),
            )
        )
    else:
        try:
            kit_result = run_seed_kit(
                home,
                seed_cli.resolve_context_layers(home, slug),
                seed_cli.packaged_seed_model_version(),
                fs=fs,
                apply=not check,
                adapter=adapter_name,
                **({"probe": kit_probe} if kit_probe is not None else {}),
                **({"index_builder": kit_index_builder} if kit_index_builder is not None else {}),
            )
        except (ManifestError, OSError, ValueError) as exc:
            data["token_economy_kit"] = []
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-015",
                    severity=Severity.WARN,
                    message=f"the token-economy kit could not be provisioned: {exc}",
                )
            )
        else:
            data["token_economy_kit"] = [outcome.to_json_dict() for outcome in kit_result.outcomes]
            if any(
                outcome.item_id == "codegraph-index" and outcome.action.value in ("applied", "failed")
                for outcome in kit_result.outcomes
            ):
                data["token_economy_kit_note"] = kit_timeout_note()
            for finding in _kit_findings_to_report(kit_result.findings, check):
                # The kit's OWN severity is mapped through, never flattened
                # to WARN. `seed/detect/kit.py` makes
                # `kit-instrument-unavailable` INFO precisely so an operator
                # on a platform where caveman/codegraph cannot exist is not
                # handed a warning for a package that will never install
                # there; re-labelling every kit finding WARN here would undo
                # that decision one layer up. `MRS-PREFLIGHT-015` still
                # classifies `Verdict.WARN` (AD-31: the lattice member comes
                # from the CODE, never from this presentational enum), so
                # the exit code is unchanged either way -- what changes is
                # what the operator reads.
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-015",
                        severity=_PREFLIGHT_SEVERITY_FOR_KIT[finding.severity],
                        message=f"token-economy kit: {finding.message}",
                    )
                )

    # --- first-run acknowledgement -- ack write happens BEFORE the check --------
    try:
        ack_path = _ack_state_path()
    except (RuntimeError, OSError) as exc:
        data["first_run_acknowledged"] = False
        findings.append(
            Finding(
                code="MRS-PREFLIGHT-008",
                severity=Severity.ERROR,
                message=f"cannot resolve the acknowledgement state path: {exc}",
            )
        )
    else:
        acknowledged = _read_acknowledged(fs, ack_path)
        requested = getattr(args, "acknowledge", None)
        if requested and not check and requested not in acknowledged:
            candidate = acknowledged | {requested}
            try:
                _write_acknowledged(fs, ack_path, candidate)
            except FsError as exc:
                # Review finding: the in-memory set was previously unioned
                # BEFORE the write was attempted, so a failed write still
                # left `is_acknowledged` (and data.first_run_acknowledged)
                # reading True below -- self-contradicting the blocking
                # finding this except clause emits. `acknowledged` stays
                # UNCHANGED here (never reassigned to `candidate`), so the
                # is_acknowledged check below reflects what is actually on
                # disk, not what this invocation merely attempted to persist.
                findings.append(
                    Finding(
                        code="MRS-PREFLIGHT-008",
                        severity=Severity.ERROR,
                        message=f"cannot record acknowledgement for {requested!r}: {exc}",
                    )
                )
            else:
                acknowledged = candidate
        is_acknowledged = adapter_name is not None and adapter_name in acknowledged
        data["first_run_acknowledged"] = is_acknowledged
        if adapter_name is not None and not is_acknowledged:
            note = first_run_note or "(this adapter's profile declares no first-run note)"
            findings.append(
                Finding(
                    code="MRS-PREFLIGHT-008",
                    severity=Severity.ERROR,
                    message=(
                        f"adapter {adapter_name!r} first-run requirement not "
                        f"acknowledged -- {note} -- {_SUSTAINED_AUTOMATION_CAVEAT} "
                        f"-- once verified, run 'marshal preflight {slug} "
                        f"--acknowledge {adapter_name}'"
                    ),
                )
            )

    # --- projection conformance (Story 6.3, FR-42/AD-31/AD-36) -- an
    # additional step, never a wholly separate command: local import to
    # avoid a load-time circular dependency (`cli/adapters.py` already
    # imports `_home_path` FROM this module at module level -- mirrors
    # `cli/deploy.py`'s own identical local-import precedent for the same
    # reason). Unconditional call whose own output is empty/no-finding
    # whenever no configured adapter's declared tree differs from
    # canonical -- see the story's own spec Design Notes for why this
    # satisfies "runs whenever a non-default adapter is configured"
    # without a second, narrower predicate.
    from .adapters import gather_conformance_findings

    # Review finding (Edge Case Hunter, Story 6.4): `treat_never_synced_as_
    # drift=False` -- a tree a configured adapter declares but that has
    # never gone through `marshal adapters sync` is the ordinary,
    # expected state right after `marshal init`, not a regression to
    # flag at ERROR on every routine preflight run. See
    # `gather_conformance_findings`'s own docstring for the full
    # reasoning; `run_adapters_conform` (the standalone operator-invoked
    # audit) keeps the stricter default.
    conform_data, conform_findings = gather_conformance_findings(
        home, fs=fs, harness=harness, vcs=vcs, treat_never_synced_as_drift=False
    )
    data["projection_conformance"] = conform_data
    findings.extend(conform_findings)

    # S-1.11 (FR-178): the SHARED git directory is state no worktree owns --
    # checked on the main path, not only in an error branch.
    # S-1.12 (FR-180): a stale home degrades the surface guard SILENTLY.
    currency_findings, currency_data = _home_currency_findings(vcs, home, slug)
    data.update(currency_data)
    findings.extend(currency_findings)

    shared_findings, shared_data = _shared_git_state_findings(vcs, home)
    data.update(shared_data)
    findings.extend(shared_findings)

    return _emit_preflight(args, _with_check_notes(data) if check else data, findings)


def _render_text_preflight(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching this module's own
    ``_render_text``/``_render_text_homes`` convention."""
    lines = [f"preflight: {data.get('slug', '')}" + (" (check: nothing written)" if data.get("check") else "")]
    if "home" in data:
        lines.append(f"home: {data['home']}")
    if "harness_version" in data:
        lines.append(f"harness_version: {data['harness_version']}")
    if "multiplexer" in data:
        multiplexer = data["multiplexer"]
        lines.append(f"multiplexer: backend={multiplexer['backend']!r} available={multiplexer['available']}")
    if "adapter" in data:
        adapter = data["adapter"]
        lines.append(f"adapter: name={adapter['name']!r} binary_present={adapter['binary_present']}")
    if "story_feed" in data:
        story_feed = data["story_feed"]
        if story_feed.get("parked"):
            lines.append(f"story_feed: parked ({status.PARKED_CODE})")
        else:
            lines.append(f"story_feed: resolvable={story_feed['resolvable']} error={story_feed['error']!r}")
    if "verify_commands" in data:
        lines.append("verify_commands:")
        for entry in data["verify_commands"]:
            lines.append(f"  {entry['command']!r}: resolvable={entry['resolvable']}")
    if "mcp_servers" in data:
        lines.append("mcp_servers:")
        for entry in data["mcp_servers"]:
            lines.append(f"  {entry['name']!r} ({entry['command']!r}): resolvable={entry['resolvable']}")
    if "main_checked_out_once" in data:
        lines.append(f"main_checked_out_once: {data['main_checked_out_once']}")
    if "seed_files" in data:
        lines.append("seed_files:")
        for entry in data["seed_files"]:
            lines.append(f"  {entry['path']}: {entry['status']}")
    if "token_economy_kit" in data:
        lines.append("token_economy_kit:")
        for entry in data["token_economy_kit"]:
            lines.append(f"  {entry['item']}: {entry['action']} -- {entry['detail']}")
        if "token_economy_kit_note" in data:
            lines.append(f"  note: {data['token_economy_kit_note']}")
    if "first_run_acknowledged" in data:
        lines.append(f"first_run_acknowledged: {data['first_run_acknowledged']}")
    lines.extend(f"note ({key[:-5]}): {data[key]}" for key in ("seed_files_note", "mcp_servers_note") if key in data)
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit_preflight(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    verdict_value = compute_verdict(tuple(findings))
    envelope = build_envelope(command="preflight", verdict=verdict_value, data=data, findings=tuple(findings))
    # Same flush + broken-pipe-suppression convention as _emit/_emit_homes
    # and cli/config.py::run_config.
    try:
        if args.format == "json":
            print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True), flush=True)
        else:
            print(_render_text_preflight(envelope.data, envelope.findings), flush=True)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


# =====================================================================
# ``marshal teardown`` (Story 1.8, NFR-6/AD-29).
# =====================================================================


def add_teardown_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``teardown`` subcommand (Story 1.8, NFR-6/AD-29)."""
    parser = subparsers.add_parser(
        "teardown",
        help="Remove a loop home's worktree and branch, refusing when work would be lost.",
        description=(
            "Removes the loop/<slug> git worktree and branch run_init "
            "provisions, refusing when the home (or a nested registered "
            "worktree) has uncommitted changes or "
            "the branch's content is not yet safely captured on main, "
            "unless --force overrides the refusal. A slug with nothing "
            "provisioned is a clean no-op."
        ),
    )
    parser.add_argument("slug", help="The BMAD project slug whose loop home to tear down.")
    parser.add_argument(
        "--force",
        action="store_true",
        help=(
            "Override refusal: remove the worktree/branch even when the "
            "home or a nested registered worktree is dirty, the branch is "
            "genuinely unmerged, or the "
            "AD-29 promotion-reachability check names something "
            "unreachable (the latter ALSO requires --abandon naming "
            "exactly the unreachable story keys)."
        ),
    )
    parser.add_argument(
        "--abandon",
        nargs="+",
        metavar="KEY",
        default=None,
        help=(
            "Name every unreachable-promotion story key being abandoned -- "
            "must EXACTLY match the set the AD-29 reachability check "
            "reports (no more, no fewer); required together with --force "
            "to proceed past that specific refusal. If the check itself "
            "could not run (reachability UNDETERMINED, MRS-TEARDOWN-005), "
            "pass the literal token 'UNDETERMINED' instead -- no real "
            "story keys can be named in that state."
        ),
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.set_defaults(handler=run_teardown)


def _unreachable_promotions(
    repo_root: Path,
    branch: str,
    project_slug: str,
    *,
    vcs: VcsPort,
    fs: FsPort,
) -> tuple[str, ...] | None:
    """AD-29's promotion-reachability extension point (Story 4.2: this
    function's real body, replacing Story 1.8's hardcoded-empty stub --
    "the call site and contract... are permanent, Epic 4 replaces only this
    function's BODY", exactly as that stub's own docstring promised).
    Delegates to ``cli.deploy.unreachable_promotions_for_slug``, which
    answers ``()`` since marshal Story 139.25 retired ``deploy promote``:
    a story's plan is tracked in the ticket tree, so no paper trail waits
    for a promotion (AD-29's "reachability computed at teardown time,
    never a journal flag" still holds: nothing is cached; the seam stays
    for the call site's own contract).

    Signature grows ``project_slug`` (the story's own promise) AND threads
    the SAME ``vcs``/``fs`` DI seam ``run_teardown`` already takes (a
    deviation from the spec's literal signature, recorded in this story's
    own Spec Change Log -- needed so tests can exercise this path through
    the same fakes ``run_teardown``'s own test suite already uses, rather
    than a fresh ``GitVcs()``/``LocalFs()`` neither test doubles can
    intercept). ``branch`` is accepted but unused by the delegate (the
    real predicate is keyed by ``project_slug``, not the branch name) --
    kept for call-site compatibility, per the stub's own "call site...
    permanent" promise.

    Returns ``None`` -- rather than ``()`` -- when the delegate itself
    returns ``None`` (code review, 2026-08-06, P1): reachability is
    UNDETERMINED (the REQUIRED local-``main`` read failed), never
    CONFIRMED-empty. ``run_teardown`` treats the two differently -- see its
    own comment at the call site for the override discipline an
    UNDETERMINED result now requires."""
    keys = deploy.unreachable_promotions_for_slug(repo_root, project_slug, vcs=vcs, fs=fs)
    if keys is None:
        return None
    return tuple(str(key) for key in keys)


def _teardown_op_failed_finding(message: str) -> Finding:
    return Finding(code="MRS-TEARDOWN-002", severity=Severity.ERROR, message=message)


# --- abandonment journaling (Story 4.2, AD-27) -------------------------------
# `--force --abandon` authorizes teardown to proceed over an AD-29
# unreachable-promotion refusal; AD-27's trust model requires every such
# WIDENING to be a recorded event ("a widening that left no entry is itself
# a hard finding at fold time"). One `observation` entry per abandoned key,
# written to the CANONICAL Tier-3 store (never the home's own local
# backlink, which is about to be removed by this same invocation) so it
# survives teardown -- mirrors cli/loop_run.py's own mint-then-append protocol
# (AD-25/AD-28/AD-30), scoped to a single fresh "run" representing this
# teardown's own abandonment event (there is no pre-existing run this event
# belongs to -- teardown is not itself a story run).
# CAP-4: loop-home FILE read -- marshal's own file: the journal marshal writes in its own run dir, not bmad-loop run state
_ABANDON_JOURNAL_FILENAME = "journal.jsonl"
_ABANDON_KIND = "promotion-abandoned"

# The literal token an operator must pass to `--abandon` to force past an
# UNDETERMINED reachability result (code review, 2026-08-06, P1) -- no real
# story keys can be named in that state (the check never ran), so naming
# THIS sentinel is the "operator actually read the refusal" proof the
# ordinary --abandon exact-match discipline provides for the confirmed-
# unreachable case. Never a valid story-key shape (core.identity.normalize
# would reject it), so it can never collide with a real key.
_UNDETERMINED_ABANDON_TOKEN = "UNDETERMINED"


def _abandon_writer_id() -> str:
    """A fresh, process-scoped, filesystem-safe writer id -- mirrors
    ``cli/loop_run.py::_writer_id``'s identical rationale, scoped to this
    module's own caller."""
    return f"teardown-{os.getpid()}"


def _abandon_random_token() -> str:
    return secrets.token_hex(4)


def _abandon_format_utc_compact(moment: datetime) -> str:
    return moment.strftime("%Y%m%dT%H%M%S") + f"{moment.microsecond // 1000:03d}Z"


def _abandon_format_entry_ts(moment: datetime) -> str:
    return moment.strftime("%Y-%m-%dT%H:%M:%S.") + f"{moment.microsecond // 1000:03d}Z"


def _append_abandonment_journal_entry(fs: FsPort, run_dir: Path, entry, *, fsync: bool) -> None:
    """Mirrors ``cli/loop_run.py::_append_entry``'s own write path exactly
    (AD-30: sidecar-if-any BEFORE the line that references it, then the
    line itself)."""
    prepared = prepare_for_write(entry)
    if prepared.sidecar_relative_path is not None:
        fs.write_text_atomic(run_dir / prepared.sidecar_relative_path, prepared.sidecar_content)
    fs.append_line(run_dir / _ABANDON_JOURNAL_FILENAME, prepared.line, fsync=fsync)


def _journal_abandonments(fs: FsPort, repo_root: Path, slug: str, story_keys: tuple[str, ...]) -> Finding | None:
    """One journal ``observation`` entry per abandoned story key (AD-27:
    operator-attributed, attributable not authenticated -- see that AD's
    own trust-model text). Returns a ``Finding`` (never raises) on any I/O
    failure -- ``run_teardown`` treats a non-``None`` result as blocking:
    an unrecorded widening must not proceed (AD-27's own "a widening that
    left no entry is itself a hard finding" -- here enforced at write time
    rather than deferred to a later fold)."""
    run_dir = repo_root
    run_id = ""
    for _attempt in range(3):
        moment = datetime.now(timezone.utc)
        run_id = mint_run_id(slug, _abandon_format_utc_compact(moment), _abandon_random_token())
        run_dir = repo_root / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "runs" / run_id
        try:
            fs.ensure_dir(run_dir.parent)
            fs.create_dir_exclusive(run_dir)
            break
        except DirectoryAlreadyExistsError:
            continue
        except FsError as exc:
            return Finding(
                code="MRS-TEARDOWN-002",
                severity=Severity.ERROR,
                message=f"cannot create journal directory for abandonment record {run_dir}: {exc}",
            )
    else:
        return Finding(
            code="MRS-TEARDOWN-002",
            severity=Severity.ERROR,
            message=f"cannot create journal directory for abandonment record {run_dir}: run id collided",
        )

    writer_id = _abandon_writer_id()
    for counter, story_key in enumerate(sorted(story_keys)):
        entry = build_entry(
            id=JournalEntryId(writer_id, counter),
            ts=_abandon_format_entry_ts(datetime.now(timezone.utc)),
            run_id=run_id,
            kind=_ABANDON_KIND,
            phase=Phase.OBSERVATION,
            payload={
                "story_key": story_key,
                "reason": (
                    f"teardown of loop/{slug} forced past an unreachable promotion for {story_key}, named via --abandon"
                ),
            },
        )
        try:
            # fsync=True (code review, 2026-08-06, P6): AD-27's own
            # guarantee ("every widening is a recorded event... append-only,
            # never rewritten") and this entry's own role -- authorizing
            # proceeding with a DESTRUCTIVE removal -- put it in the same
            # durable-at-authorization-time class Story 3.1's `intent`-phase
            # entries already earned fsync for (AD-30). Was fsync=False.
            _append_abandonment_journal_entry(fs, run_dir, entry, fsync=True)
        except FsError as exc:
            return Finding(
                code="MRS-TEARDOWN-002",
                severity=Severity.ERROR,
                message=f"cannot journal abandonment of {story_key}: {exc}",
            )
    return None


def _worktrees_nested_under(entries: tuple[WorktreeEntry, ...], home: Path) -> tuple[WorktreeEntry, ...]:
    """The registered worktrees whose path sits strictly below ``home``
    (Story 82.8, DW-1-8-5): compared by path COMPONENT, so a sibling such as
    ``<root>/acme-2`` is never mistaken for one nested under ``<root>/acme``."""
    return tuple(entry for entry in entries if entry.path != home and home in entry.path.parents)


def run_teardown(
    args: argparse.Namespace,
    *,
    vcs: VcsPort | None = None,
    fs: FsPort | None = None,
) -> int:
    vcs = vcs if vcs is not None else GitVcs()
    fs = fs if fs is not None else LocalFs()
    # `fs` is used ONLY for read-only existence checks (see this module's
    # own docstring) -- this command calls no FsPort WRITE method.

    slug = args.slug
    force = bool(getattr(args, "force", False))
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-TEARDOWN-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit_teardown(args, data, findings)

    # Same git-ref-shape guard as run_init's identical gate -- a branch-name
    # component git itself would refuse, checked here so it dies as a crisp
    # pre-I/O MRS-TEARDOWN-001 instead of an opaque MRS-TEARDOWN-002
    # carrying raw git stderr. (review finding: run_preflight does NOT
    # apply this same guard today -- a pre-existing Story 1.7 gap, not
    # introduced here; logged to deferred-work.md rather than fixed in this
    # story's own surface.)
    if slug.startswith(".") or slug.endswith(".") or ".." in slug or slug.endswith(".lock"):
        findings.append(
            Finding(
                code="MRS-TEARDOWN-001",
                severity=Severity.ERROR,
                message=(
                    f"project slug {slug!r} is not usable as the git branch "
                    f"loop/{slug} -- a branch-name component must not start "
                    "or end with '.', contain '..', or end with '.lock'"
                ),
            )
        )
        return _emit_teardown(args, data, findings)

    try:
        invocation_dir = Path.cwd()
    except OSError as exc:
        findings.append(_teardown_op_failed_finding(f"resolving the current working directory: {exc}"))
        return _emit_teardown(args, data, findings)
    try:
        repo_root = vcs.repo_common_root(invocation_dir)
    except VcsCommandError as exc:
        findings.append(_teardown_op_failed_finding(f"resolving the repo root: {exc}"))
        return _emit_teardown(args, data, findings)
    data["repo_root"] = str(repo_root)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(_teardown_op_failed_finding(f"resolving the loop-home root: {exc}"))
        return _emit_teardown(args, data, findings)
    branch = f"loop/{slug}"
    data["home"] = str(home)
    data["branch"] = branch

    # --- reconcile: what is actually provisioned for this slug? -------------
    try:
        worktree_path = vcs.worktree_path_for_branch(repo_root, branch)
    except VcsCommandError as exc:
        findings.append(_teardown_op_failed_finding(f"resolving worktree state for {branch}: {exc}"))
        return _emit_teardown(args, data, findings)
    try:
        branch_present = vcs.branch_exists(repo_root, branch)
    except VcsCommandError as exc:
        findings.append(_teardown_op_failed_finding(f"checking whether {branch} exists: {exc}"))
        return _emit_teardown(args, data, findings)

    if worktree_path is None:
        # No worktree REGISTERED for this slug (the branch may or may not
        # remain). Usually a clean no-op or a branch-only reconciliation
        # (teardown is a cleanup command, not a precondition-verifying one
        # like preflight) -- but a prior partial/failed removal (or manual
        # git surgery) can deregister a worktree while leaving real files
        # behind, and this repo's own history has hit exactly that failure
        # mode. Trusting git's registry alone here would silently claim
        # full cleanup while unverified -- possibly uncommitted -- content
        # sits untouched on disk (review finding); check for it (read-only)
        # rather than assume absence. `exists`, not `is_dir` (follow-up
        # review finding): a leftover regular FILE at the home path would
        # otherwise slip through as "already removed". And the guard runs
        # for the branch-only state too (follow-up review finding): it
        # previously ran only when NOTHING was registered, so a leftover
        # dir plus a surviving branch reported `removed: True` while the
        # unverified leftover sat there.
        try:
            leftover = fs.exists(home)
        except FsError as exc:
            findings.append(_teardown_op_failed_finding(f"checking for a leftover at {home}: {exc}"))
            return _emit_teardown(args, data, findings)
        if leftover:
            findings.append(
                _teardown_op_failed_finding(
                    f"{home} still exists on disk but git no longer "
                    "registers it as a worktree for any branch -- its "
                    "contents were never checked for uncommitted work; "
                    "inspect and remove it by hand"
                )
            )
            return _emit_teardown(args, data, findings)
        if not branch_present:
            data["already_removed"] = True
            return _emit_teardown(args, data, findings)

    # --- refusal decision: dirty working tree, unmerged content, or an ------
    # unreachable promotion -- the finding names EVERY condition that fires.
    reasons: list[str] = []
    nested_worktrees: tuple[WorktreeEntry, ...] = ()
    nested_enumeration_failed = False

    if worktree_path is not None:
        # git still registers the worktree, but its directory may have been
        # deleted by hand rather than via `git worktree remove` (mirrors
        # run_init's/run_homes's own identical guard for the same known
        # failure mode -- this repo's own history has hit it). There is
        # nothing to check for dirtiness in that case, and calling
        # has_uncommitted_changes against a missing path raises rather than
        # answering (review finding: this previously left --force with no
        # way to proceed past that raised error). git's own
        # `worktree remove` cleans up this exact stale registration WITHOUT
        # needing --force (confirmed live), so removal below still
        # succeeds once this check is skipped.
        try:
            worktree_on_disk = fs.is_dir(worktree_path)
        except FsError as exc:
            findings.append(_teardown_op_failed_finding(f"checking whether {worktree_path} exists: {exc}"))
            return _emit_teardown(args, data, findings)
        if worktree_on_disk:
            # Probe failures block only an UNFORCED teardown (follow-up
            # review finding): a VcsCommandError here previously returned
            # MRS-TEARDOWN-002 before the --force branch was ever reached,
            # so --force could not carry past a damaged-but-present
            # worktree (e.g. a corrupt .git gitdir pointer) -- the exact
            # states teardown is most needed for, and the same dead-end
            # class the missing-directory guard above already removed.
            # Under --force the probe's answer cannot change the outcome,
            # so its failure becomes one more (named) forced-past reason.
            try:
                dirty = vcs.has_uncommitted_changes(worktree_path)
            except VcsCommandError as exc:
                if not force:
                    findings.append(
                        _teardown_op_failed_finding(f"checking for uncommitted changes in {worktree_path}: {exc}")
                    )
                    return _emit_teardown(args, data, findings)
                reasons.append(f"the dirty-state of {worktree_path} could not be determined: {exc}")
            else:
                if dirty:
                    reasons.append(f"{worktree_path} has uncommitted changes")

        # Story 82.8 (DW-1-8-5): worktrees registered INSIDE the home. They
        # live under gitignored paths, so the home's own dirty probe above
        # cannot see their uncommitted work, yet removing the home deletes
        # them recursively. A dirty one joins `reasons` (named), appended
        # AFTER the home's own dirt so the existing refusals keep their
        # relative order; a clean one blocks nothing. Probe failures follow
        # the home probe's rule: they block only an UNFORCED teardown, and
        # under --force become one more named forced-past reason.
        try:
            nested_worktrees = _worktrees_nested_under(vcs.list_worktrees(repo_root), worktree_path)
        except VcsCommandError as exc:
            if not force:
                findings.append(
                    _teardown_op_failed_finding(f"listing the worktrees nested under {worktree_path}: {exc}")
                )
                return _emit_teardown(args, data, findings)
            reasons.append(f"the worktrees nested under {worktree_path} could not be enumerated: {exc}")
            # Unknown, so prune afterwards anyway: pruning stale registrations is harmless.
            nested_worktrees = ()
            nested_enumeration_failed = True
        for nested in nested_worktrees:
            try:
                if not fs.is_dir(nested.path):
                    # Registered but gone from disk: nothing in it to lose.
                    continue
                nested_dirty = vcs.has_uncommitted_changes(nested.path)
            except (FsError, VcsCommandError) as exc:
                if not force:
                    findings.append(
                        _teardown_op_failed_finding(
                            f"checking for uncommitted changes in nested worktree {nested.path}: {exc}"
                        )
                    )
                    return _emit_teardown(args, data, findings)
                reasons.append(f"the dirty-state of nested worktree {nested.path} could not be determined: {exc}")
            else:
                if nested_dirty:
                    reasons.append(f"nested worktree {nested.path} has uncommitted changes")

    if branch_present:
        # Same forced-past treatment as the dirty probe above.
        try:
            merged = vcs.is_branch_merged(repo_root, branch, into="main")
        except VcsCommandError as exc:
            if not force:
                findings.append(_teardown_op_failed_finding(f"checking whether {branch} is merged into main: {exc}"))
                return _emit_teardown(args, data, findings)
            reasons.append(f"whether {branch} is merged into main could not be determined: {exc}")
        else:
            if not merged:
                reasons.append(f"branch {branch}'s content is not yet safely captured on main")

    # --- AD-29 unreachable-promotion check: --force ALONE is never enough. --
    # Unlike the dirty/unmerged reasons above, this refusal survives a bare
    # --force -- the operator must ALSO name, via --abandon, EXACTLY the set
    # of story keys the check reports (no more, no fewer: a superset would
    # let a habitual, unread flag rubber-stamp past this gate, a subset
    # would silently abandon keys never named -- the story's own Design
    # Notes rationale). `unreachable_authorized` tracks whether that exact
    # match was met; only then does force carry past THIS reason.
    #
    # This check is PROJECT-slug-wide, not scoped to `branch` specifically
    # (code review, 2026-08-06, P2, Blind Hunter): the reported keys may
    # belong to ANY story in this project, not necessarily one that ever
    # touched this branch/worktree -- the refusal message below says so
    # explicitly rather than implying a causal link that doesn't exist (an
    # operator who read "teardown of branch X is blocked because keys Y, Z
    # are unreachable" would reasonably, and wrongly, assume Y/Z came from
    # branch X specifically).
    unreachable = _unreachable_promotions(repo_root, branch, slug, vcs=vcs, fs=fs)
    undetermined_reachability = unreachable is None
    abandoned_keys: tuple[str, ...] = ()
    raw_abandon = getattr(args, "abandon", None) or ()
    try:
        abandon_set = frozenset(str(identity.normalize(key)) for key in raw_abandon)
    except MalformedStoryKeyError:
        abandon_set = frozenset(str(key) for key in raw_abandon)

    if undetermined_reachability:
        # P1 (CRITICAL, code review 2026-08-06, both reviewers' independent
        # top finding): an UNDETERMINED reachability state (the AD-29 check
        # itself could not run -- e.g. local main's commit history could
        # not be read, MRS-DEPLOY-003) must NEVER be treated the same as a
        # CONFIRMED-empty one. This used to degrade silently to "nothing
        # unreachable" here, so a plain --force (no --abandon at all) would
        # proceed with zero visible signal that the safety check never ran,
        # for a command that destroys a git worktree and branch.
        #
        # Refused AT LEAST as strictly as a real non-empty unreachable set:
        # the SAME --force + --abandon discipline applies, but since no
        # real story keys can be named (the check never ran to produce
        # any), the operator must instead name the literal sentinel token
        # `_UNDETERMINED_ABANDON_TOKEN` -- proof they read and understood
        # this specific finding, not a guess that happens to satisfy it.
        reasons.append(
            f"promotion reachability for project {slug!r} could not be "
            "determined -- the AD-29 unreachable-promotion check itself "
            "failed to run (e.g. local main's commit history could not be "
            "read)"
        )
    elif unreachable:
        unreachable_set = frozenset(unreachable)
        reasons.append(
            f"project {slug!r} has {len(unreachable_set)} unreachable "
            "promotion(s) (not necessarily originating from this "
            f"branch/worktree): {', '.join(sorted(unreachable_set))}"
        )
        if force and not unreachable_set.issubset(abandon_set):
            # Only when the operator actually attempted --force does the
            # mismatch itself earn its own finding (the story's own I/O
            # matrix: a bare, unforced refusal is "No error, refusal is the
            # correct behavior" -- MRS-TEARDOWN-003 alone; MRS-TEARDOWN-004
            # is specifically "you tried to force past this and didn't name
            # it right").
            findings.append(
                Finding(
                    code="MRS-TEARDOWN-004",
                    severity=Severity.ERROR,
                    message=(
                        "an unreachable-promotion refusal requires --force "
                        "together with --abandon naming EXACTLY the "
                        f"unreachable set {sorted(unreachable_set)} -- got "
                        f"--abandon {sorted(abandon_set) if raw_abandon else '(not given)'}"
                    ),
                )
            )

    from ..core.dispatch_preserve import preserve_refs_flag_on
    from ..core.teardown_preserve import TeardownUnpreservedItem, scan_teardown_unpreserved

    unpreserved_items: tuple[TeardownUnpreservedItem, ...] = ()
    preserve_debt_tags: tuple[str, ...] = ()
    unpreserved_set: frozenset[str] = frozenset()
    if preserve_refs_flag_on():
        try:
            preserve_scan = scan_teardown_unpreserved(
                repo_root=repo_root,
                home=home,
                slug=slug,
                branch=branch,
                vcs=vcs,
                nested_worktrees=nested_worktrees,
            )
        except VcsCommandError as exc:
            findings.append(_teardown_op_failed_finding(str(exc)))
            return _emit_teardown(args, data, findings)
        unpreserved_items = preserve_scan.items
        preserve_debt_tags = preserve_scan.preserve_debt_tags
        unpreserved_set = frozenset(item.abandon_token for item in unpreserved_items)
        if unpreserved_set:
            reasons.append(
                f"home holds {len(unpreserved_set)} unpreserved item(s): {', '.join(sorted(unpreserved_set))}"
            )
        if preserve_debt_tags:
            data["preserve_debt"] = sorted(preserve_debt_tags)

    abandon_required: set[str] = set(unpreserved_set)
    if undetermined_reachability:
        abandon_required.add(_UNDETERMINED_ABANDON_TOKEN)
    elif unreachable:
        abandon_required.update(unreachable)
    abandon_required_frozen = frozenset(abandon_required)
    abandon_authorized = force and (not abandon_required_frozen or abandon_set == abandon_required_frozen)

    if undetermined_reachability and not abandon_authorized:
        findings.append(
            Finding(
                code="MRS-TEARDOWN-005",
                severity=Severity.ERROR,
                message=(
                    f"promotion reachability for project {slug!r} could "
                    "not be determined -- an undetermined safety-check "
                    "result is never treated as confirmed-clean; pass "
                    "--force together with --abandon "
                    f"{_UNDETERMINED_ABANDON_TOKEN} to explicitly "
                    "acknowledge proceeding without that check"
                ),
            )
        )

    if force and abandon_required_frozen and not abandon_authorized:
        if unpreserved_set and not undetermined_reachability and not unreachable:
            findings.append(
                Finding(
                    code="MRS-TEARDOWN-007",
                    severity=Severity.ERROR,
                    message=(
                        "an unpreserved-work refusal requires --force together with "
                        f"--abandon naming EXACTLY {sorted(abandon_required_frozen)} -- got "
                        f"--abandon {sorted(abandon_set) if raw_abandon else '(not given)'}"
                    ),
                )
            )
        elif unpreserved_set and (undetermined_reachability or unreachable):
            findings.append(
                Finding(
                    code="MRS-TEARDOWN-007",
                    severity=Severity.ERROR,
                    message=(
                        "teardown abandonment must name EXACTLY the combined set "
                        f"{sorted(abandon_required_frozen)} -- got "
                        f"--abandon {sorted(abandon_set) if raw_abandon else '(not given)'}"
                    ),
                )
            )

    if reasons and (
        not force or ((unreachable or undetermined_reachability or unpreserved_set) and not abandon_authorized)
    ):
        for item in unpreserved_items:
            findings.append(
                Finding(
                    code="MRS-TEARDOWN-006",
                    severity=Severity.ERROR,
                    message=item.message,
                )
            )
        # Name the path the checks and the removal actually operate on --
        # git's registered location when one exists (follow-up review
        # finding: the headline previously named the merely COMPUTED
        # `home` even in the moved-home case where the two disagree and
        # every operation targets git's truth).
        refusal_target = worktree_path if worktree_path is not None else home
        findings.append(
            Finding(
                code="MRS-TEARDOWN-003",
                severity=Severity.ERROR,
                message=(
                    f"refusing to tear down {refusal_target} -- work would be lost: "
                    f"{'; '.join(reasons)} -- pass --force to override"
                ),
            )
        )
        return _emit_teardown(args, data, findings)

    if abandon_authorized and abandon_required_frozen:
        # AD-27 / Story 87.7: every widening is a recorded event -- write BEFORE removal.
        abandoned_keys = tuple(sorted(abandon_required_frozen))
        journal_failure = _journal_abandonments(fs, repo_root, slug, abandoned_keys)
        if journal_failure is not None:
            findings.append(journal_failure)
            return _emit_teardown(args, data, findings)
        data["abandoned"] = sorted(abandoned_keys)

    # --- removal: authorized either because every check passed, or because -
    # the operator's own --force overrode a real refusal. Worktree removal
    # only needs --force on the latter path; branch deletion always uses -D
    # (see this module's own docstring for why plain -d is unsafe here even
    # on the clean path).
    worktree_needed_force = bool(reasons)

    if worktree_path is not None:
        try:
            # git's own registered location, not the merely COMPUTED `home`
            # (review finding: these can disagree -- e.g. BMAD_LOOP_HOME_ROOT
            # changed since provisioning -- and run_init's own precedent is
            # to trust git's truth, exactly like the dirty-check above
            # already does).
            vcs.remove_worktree(repo_root, worktree_path, force=worktree_needed_force)
        except VcsCommandError as exc:
            findings.append(_teardown_op_failed_finding(str(exc)))
            return _emit_teardown(args, data, findings)
        if nested_worktrees or nested_enumeration_failed:
            # Story 82.8 (DW-1-8-5): removing the home deleted the directories
            # of the worktrees nested in it but left their registrations in the
            # common git dir as prunable orphans -- clear them now.
            try:
                vcs.prune_worktrees(repo_root)
            except VcsCommandError as exc:
                findings.append(
                    _teardown_op_failed_finding(
                        f"the worktree was already removed; pruning its nested worktrees' registrations failed: {exc}"
                    )
                )
                return _emit_teardown(args, data, findings)

    if branch_present:
        try:
            vcs.delete_branch(repo_root, branch, force=True)
        except VcsCommandError as exc:
            message = str(exc)
            if worktree_path is not None:
                # By this point the worktree removal above already
                # succeeded (any failure there returned early) -- naming
                # that here saves the operator from re-diagnosing "did
                # anything happen" after a partial failure (review finding:
                # the recovery path, a bare re-run, is already handled by
                # this function's own branch-only reconciliation above, but
                # was not surfaced in the message).
                message = f"the worktree was already removed; {message}"
            findings.append(_teardown_op_failed_finding(message))
            return _emit_teardown(args, data, findings)

    data["removed"] = True
    if worktree_needed_force:
        data["forced"] = True

    return _emit_teardown(args, data, findings)


def _render_text_teardown(data: Mapping[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14), matching this module's own
    ``_render_text``/``_render_text_homes``/``_render_text_preflight``
    convention."""
    lines = [f"teardown: {data.get('slug', '')}"]
    if "home" in data:
        lines.append(f"home: {data['home']}")
    if "branch" in data:
        lines.append(f"branch: {data['branch']}")
    if "already_removed" in data:
        lines.append(f"already_removed: {data['already_removed']}")
    if "removed" in data:
        lines.append(f"removed: {data['removed']}")
    if "forced" in data:
        lines.append(f"forced: {data['forced']}")
    if "abandoned" in data:
        lines.append(f"abandoned: {data['abandoned']}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit_teardown(args: argparse.Namespace, data: dict[str, object], findings: list[Finding]) -> int:
    verdict_value = compute_verdict(tuple(findings))
    envelope = build_envelope(command="teardown", verdict=verdict_value, data=data, findings=tuple(findings))
    # Same flush + broken-pipe-suppression convention as _emit/_emit_homes/
    # _emit_preflight and cli/config.py::run_config.
    try:
        if args.format == "json":
            print(json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True), flush=True)
        else:
            print(_render_text_teardown(envelope.data, envelope.findings), flush=True)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


# =====================================================================
# ``marshal init``'s two top-level links (Story 136.8, CAP-58; closes
# ``DW-1-5-12``). The section sits below every other command on purpose:
# the compiled ``pyforge-marshal`` skill cites this module's public
# functions by line, and code added above them would move every citation.
# =====================================================================


def _plan_top_level_links(fs: FsPort, home: Path, slug: str) -> tuple[list[tuple[Path, Path]], Finding | None]:
    """What ``run_init``'s ``symlink`` step still has to write in ``home``.

    Returns ``(pending, refusal)``. ``pending`` lists the ``(link, target)``
    pairs to write, ``planning-artifacts`` before ``implementation-artifacts``
    (the retired switch launcher's own ``_ARTIFACT_LINKS`` order), and is empty on
    a converged home; ``refusal`` is the finding that blocks the step, and
    then nothing is pending. Reads only, through ``fs``; an ``FsError`` is the
    caller's to report.

    The ``implementation-artifacts`` link is new with Story 136.8. The
    installed ``_bmad/bmm/config.yaml`` resolves ``implementation_artifacts``
    to ``<home>/_bmad-output/implementation-artifacts``, so without it
    bmad-loop finds no sprint status in a home ``init`` provisioned. It is
    relative (``projects/<slug>/implementation-artifacts``, the form
    ``verify_scope`` reads) and points at the nested Tier-3 backlink, which
    exists by the time this runs.

    Both links follow one rule (operator ruling, 2026-12-06): ``init`` only
    ever CREATES one.

    * nothing there: pending;
    * a link that already names ``slug``: left alone, no write;
    * a link that names another project (scope drift), or one whose target
      this command never shaped (hand configuration): refused and never
      repointed, ``MRS-INIT-003``, whatever the marker says. The desync guard
      already refuses these when two recognized corners disagree; this covers
      the partial homes that guard lets through, where writing the other
      corners for ``slug`` would make the drift rather than report it. Before
      the ruling a ``planning-artifacts`` link that named another project was
      repointed in a home with no marker.

    A real directory or file is where the two differ:

    * at the ``implementation-artifacts`` path it is never deleted, moved or
      replaced -- unlike the nested backlink step, not even an empty directory
      is cleared, since a consumer that resolved the BMAD config before the
      link existed may have written Tier-3 state there. The nested step's own
      safe refusal, ``MRS-INIT-005``. ``exists`` follows a link, so it is
      asked only after ``read_symlink_target`` found none: what it then sees
      is real, never a dangling link;
    * at the ``planning-artifacts`` path it is left as it always was: the
      write is attempted and ``repoint_symlink_atomic`` itself refuses to
      replace real content (``MRS-INIT-004``).
    """
    output = home / "_bmad-output"
    pending: list[tuple[Path, Path]] = []
    for name in ("planning-artifacts", "implementation-artifacts"):
        link = output / name
        expected = Path("projects") / slug / name
        target = fs.read_symlink_target(link)
        if target is None:
            if name == "implementation-artifacts" and fs.exists(link):
                if fs.is_dir(link):
                    occupant = "directory"
                    remedy = (
                        f"it may hold Tier-3 state a consumer wrote there; move its contents into {output / expected} "
                        "by hand, remove the then-empty directory, and re-run"
                    )
                else:
                    occupant = "file"
                    remedy = "move it aside by hand and re-run"
                message = (
                    f"{link} is a real {occupant}, not a symlink -- refusing to replace it with a link to "
                    f"{expected}: {remedy}"
                )
                return [], Finding(code="MRS-INIT-005", severity=Severity.ERROR, message=message, path=str(link))
            pending.append((link, expected))
            continue
        found = _slug_from_symlink_target(target, name)
        if found == slug:
            continue
        if found is None:
            message = (
                f"unrecognized {name} symlink target {str(target)!r} at {link} -- expected {expected}; "
                "refusing to repoint a link this command did not shape; resolve by hand before re-running"
            )
        else:
            message = (
                f"the {name} link at {link} names project {found!r} (target {str(target)!r}), but init requested "
                f"{slug!r} -- scope drift; refusing to repoint it; resolve by hand before re-running"
            )
        return [], Finding(code="MRS-INIT-003", severity=Severity.ERROR, message=message, path=str(link))
    return pending, None


# =====================================================================
# ``marshal preflight --check`` (Story 136.9, CAP-1). Steward's
# ``prove-landed`` asks this verb for its verdict in a loop home an agent
# must not write to. Under ``--check`` ``run_preflight`` makes no write
# through any port and starts no process the home's own files declare:
#
# * a seed file a run without ``--check`` would copy reads ``would-copy``
#   in ``data.seed_files`` and is not copied;
# * the token-economy kit is planned, not applied: ``run_kit(apply=False)``
#   takes no lock and writes nothing, and each item a run would provision
#   or refresh reads ``planned`` in ``data.token_economy_kit``;
# * a declared MCP server is resolved from the home's ``.mcp.json`` as in
#   a run and is never started: its entry reads ``handshake: "not-run"``;
# * the acknowledgement is read and never recorded. The parser refuses
#   ``--check`` with ``--acknowledge`` (a usage error, exit 2); the handler
#   also never writes it under ``check``, for a caller past the parser.
#
# ``data.check`` is ``true`` and the text header says "(check: nothing
# written)". Every check that needs no write and no server start reports
# what a run without ``--check`` reports, finding for finding. What only a
# write or a start can show, a check does not find, so it can read cleaner
# than a run would: a seed destination that cannot be written
# (``MRS-PREFLIGHT-009`` in a run), a kit step that fails when applied
# (``MRS-PREFLIGHT-015``), a declared server that does not start
# (``MRS-PREFLIGHT-012``). A kit item that is missing or stale is what a
# run repairs, so a check plans it and reports no finding for it; the
# kit's other findings pass through. The three notes below say this in the
# data wherever it applies. Like the section above, this one sits below
# every cited function of the module, which is also why the help text and
# the seed finding types are reached from down here.
# =====================================================================

_PREFLIGHT_CHECK_HELP = (
    "Run every check and write nothing: report each seed file a run would copy, plan the token-economy kit "
    "without applying it, resolve each declared MCP server's command, and start no declared MCP server (the "
    "startup handshake is not run). What only a write or a start shows is not found by a check: a seed "
    "destination that cannot be written (MRS-PREFLIGHT-009), a kit step that fails when applied, a server "
    "that does not start (MRS-PREFLIGHT-012). Cannot be given with --acknowledge."
)

_PREFLIGHT_CHECK_SEED_NOTE = (
    "would-copy: a run without --check copies the file from the main checkout. A check does not try the "
    "write, so a destination that cannot be written is not found here; a run reports it as MRS-PREFLIGHT-009."
)

_PREFLIGHT_CHECK_MCP_NOTE = (
    "handshake not run: --check starts no declared server; the home's .mcp.json and each command's "
    "resolvability are checked as in a run. A server that does not start is not found here; a run reports it "
    "as MRS-PREFLIGHT-012."
)

_PREFLIGHT_CHECK_KIT_NOTE = (
    "planned, not applied: --check provisions nothing. An item marked planned is what a run without --check "
    "provisions or refreshes; it is not a finding here, and a step that fails when applied is not found by a check."
)


def _kit_findings_to_report(kit_findings: tuple, check: bool) -> tuple:
    """The kit findings ``run_preflight`` passes on. A run reports them all.
    Under ``--check`` the kit was only planned, so a finding that an item is
    missing or stale -- what a run then repairs -- is dropped; every other
    kit finding (an instrument that is not installed, an output layer on an
    adapter other than claude) is one a run reports too, and stays."""
    if not check:
        return kit_findings
    from ..seed.detect.findings import FindingType

    repaired_by_a_run = (FindingType.KIT_ITEM_MISSING, FindingType.KIT_ITEM_STALE)
    return tuple(finding for finding in kit_findings if finding.type not in repaired_by_a_run)


def _with_check_notes(data: dict[str, object]) -> dict[str, object]:
    """Under ``--check``: add ``<section>_note`` to each section in which the
    check stopped short of what a run does (a seed it would copy, a server it
    did not start, a kit item it only planned). Returns ``data``."""
    for section, field, value, note in (
        ("seed_files", "status", "would-copy", _PREFLIGHT_CHECK_SEED_NOTE),
        ("mcp_servers", "handshake", "not-run", _PREFLIGHT_CHECK_MCP_NOTE),
        ("token_economy_kit", "action", "planned", _PREFLIGHT_CHECK_KIT_NOTE),
    ):
        entries = data.get(section)
        if isinstance(entries, list) and any(isinstance(e, dict) and e.get(field) == value for e in entries):
            data[f"{section}_note"] = note
    return data
