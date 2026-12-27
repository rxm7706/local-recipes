"""``marshal adapters`` (Story 6.2, FR-41, AD-12/AD-36) -- a NEW top-level
command group, its first action ``sync`` (PRD UJ-5:
"``marshal adapters sync`` projects the 89 skills into the tree that
adapter expects"). Mirrors the Consistency Conventions table's own already
-declared shape (``adapters <sub>: sync|probe|conform|matrix|check``) --
``probe``/``conform``/``matrix``/``check`` are later Epic-6 stories' own
additions to this SAME nested parser, not this story's scope.

``run_adapters_sync`` projects this project's canonical skill tree
(``core.skill_projection.CANONICAL_SKILL_TREE_REL``, ``.agents/skills`` since
Story 139.21) into every OTHER tree a CONFIGURED adapter declares that the
repository does not track whole (a tree it tracks is reported ``tracked`` and
left alone)
(``HarnessPort.adapter_skill_trees`` -- every profile
``bmad_loop.adapters.profile.load_profiles`` resolves for the loop home,
packaged plus any project-local overlay, never only the one home's own
active ``[adapter].name``; see ``core/skill_projection.py``'s own
docstring for why). One directory symlink per DISTINCT declared tree value
(never per adapter, and never per skill) is the whole mechanism (AD-36's
declared, one-row-today ``(platform -> mechanism)`` table); a small,
gitignored derived-artifact manifest (``.bmad-loop/skill-projection.json``,
the SAME AD-12/AD-35 precedent ``.bmad-loop/policy.toml`` already
established) records which trees were projected, so a later run whose
configured-adapter set has SHRUNK can detect and remove the now-stale
tree -- the one thing a self-converging directory symlink cannot signal on
its own (see this story's own spec Design Notes).

Order of operations (``run_adapters_sync``): slug shape (``MRS-ADP-001``)
-> loop home provisioned (``MRS-ADP-002``) -> canonical tree presence
(``MRS-ADP-003``, non-blocking: stale-removal still proceeds even when
canonical is missing) -> ``HarnessPort.adapter_skill_trees``
(``MRS-ADP-004``) -> read + parse the manifest (``MRS-ADP-009`` on
malformed JSON, degrades to "nothing previously projected") ->
``core.skill_projection.plan_projection`` (``MRS-ADP-005`` if the resolved
platform has no declared mechanism-table row) -> execute each tree's
create/update/unchanged decision against live filesystem state
(``MRS-ADP-006``/``007`` per tree, isolated -- one tree's failure never
aborts another's) -> execute stale-tree removal, re-verified live before
any delete (``MRS-ADP-007``/``008`` per tree) -> write the manifest ONLY
if its computed content actually changed (``MRS-ADP-010`` on failure,
degrades gracefully) -> envelope build/print/exit.

Story 6.3 (FR-42, AD-31/AD-36) adds a second, READ-ONLY action, ``conform``
(``run_adapters_conform`` / ``marshal adapters conform <slug>``), plus the
shared helper both it and ``cli/init.py::run_preflight`` call,
``gather_conformance_findings``. Neither calls ``repoint_symlink_atomic``,
``remove_symlink``, ``ensure_dir``, or ``write_text_atomic`` -- detecting
drift never repairs it. ``gather_conformance_findings`` reuses
``plan_projection`` (the SAME desired-tree computation ``sync`` uses) and
``_confine_skill_trees``/``_read_manifest`` (extracted/reused from
``run_adapters_sync`` verbatim) to read each in-scope tree's live symlink
state, then hands it to ``core.conformance.evaluate_conformance`` for the
LINK-TARGET IDENTITY check that module's own docstring describes. Reuses
``MRS-ADP-001/002/003/004/005/009/011`` verbatim for the preconditions it
shares with ``sync`` (AD-31's own ``MRS-DEPLOY-003`` precedent: the same
code, the same tier, a second call site); the one wholly new code,
``MRS-CONFORM-001`` (``Verdict.ERROR``), reports drift (added/removed/
modified, folded into one code per the ``MRS-GATE-001`` "one code, several
triggering shapes" precedent). See the story's own spec Design Notes for
why ``cli/init.py`` -- not named in the epics doc's own coarse ``Surface``
line -- is touched anyway: "runs as part of preflight" is only satisfiable
there, via a LOCAL import (``cli/deploy.py``'s own established pattern) to
avoid the load-time circular import ``cli/adapters.py``'s own
module-level ``from .init import _home_path`` would otherwise create.
"""

from __future__ import annotations

import argparse
import http.client
import json
import os
import platform
import secrets
import tomllib
from collections.abc import Callable, Iterable, Mapping, Sequence
from datetime import date, datetime, timezone
from pathlib import Path
from typing import TYPE_CHECKING

from pyforge.core import planning_store
from pyforge.core.errors import PyforgeError

from ..adapters.fs_local import FsError, LocalFs
from ..adapters.harness_bmadloop import (
    HarnessError,
    HarnessPolicyWriteError,
    resolve_loop_runner,
    write_policy_toml,
)
from ..adapters.model_list_live import LiveModelListFetch, fetch_live_ids_for_profile
from ..adapters.vcs_git import GitVcs, VcsCommandError
from ..core import policy
from ..core.conformance import (
    ENTRY_FILE_FAMILY,
    PASSING_STATUSES,
    STATUS_ADDED,
    STATUS_SMOKE_FAIL,
    EntryFileState,
    MatrixRow,
    SkillLinkState,
    SmokeFacts,
    TreeConformance,
    TreeLiveState,
    build_matrix_row,
    build_probe_record,
    build_smoke_record,
    check_per_skill_tree,
    check_tracked_tree,
    evaluate_conformance,
    evaluate_entry_file_family,
    evaluate_smoke,
    render_matrix_markdown,
)
from ..core.egress import to_redacted
from ..core.harness_profile import OVERLAY_RELPATH, HarnessProfile, load_profiles
from ..core.model import Finding, Severity, build_envelope
from ..core.model_list_refresh import (
    HarnessListResult,
    HarnessListStatus,
    accumulate_last_ok_ids,
    build_snapshot_payload,
    collect_catalog_refs,
    collect_profile_map_refs,
    collect_tier_map_refs,
    diff_harness_ids,
    ensure_no_secret_in_text,
    find_not_listed,
    last_ok_blocks,
    merge_snapshot_blocks_for_write,
    parse_snapshot_payload,
    providers_named_by_profiles,
    render_report_text,
    snapshot_filename_for_date,
    unchecked_catalog_providers,
)
from ..core.refs import local_branch_ref
from ..core.skill_projection import (
    CANONICAL_SKILL_TREE_REL,
    LAYOUT_PER_SKILL,
    LAYOUT_TRACKED,
    decide_tree_layout,
    is_tracked_tree,
    links_skill,
    plan_projection,
    skill_md_name,
    tracked_entry_names,
)
from ..core.verdict import compute_verdict, exit_code_for
from ..dispatch_verify import dispatch_policy_path
from ..ports.fs import FsPort
from ..ports.harness import HarnessPort
from ..ports.model_list_fetch import ModelListFetchPort
from ..ports.record import RecordPort
from ..ports.vcs import VcsPort
from .config import _suppress_downstream_pipe_close, repo_root
from .init import _home_path, _loop_home_root, _machine_state_dir

if TYPE_CHECKING:
    from ..core.context import MarshalContext

_MANIFEST_RELPATH = (".bmad-loop", "skill-projection.json")

# Story 6.4 (FR-43, AD-37) -- the ONE machine-scoped filename this story
# adds under `_machine_state_dir()`'s already-declared base, alongside
# `cli/init.py`'s own `adapter-acknowledgements.json`. A single JSON object,
# keyed by adapter name, each value the adapter's LATEST probe record --
# mirrors that sibling file's own "one file, one collection" shape rather
# than proliferating one file per adapter.
_PROBE_STATE_FILENAME = "adapter-probes.json"

# Review finding: two concurrent `marshal adapters probe` invocations for
# DIFFERENT adapters share this one file's read-merge-write cycle; a short
# timeout is enough since the guarded section is one small JSON read+write,
# never a real subprocess call (the probe itself already completed before
# the lock is acquired).
_PROBE_LOCK_TIMEOUT_S = 5.0

# Story 6.5 (FR-44, AD-37) -- the smoke's own machine-scoped filename,
# alongside `adapter-probes.json`/`adapter-acknowledgements.json`. Same
# "one file, one collection, keyed by adapter name" shape and the SAME
# advisory-lock discipline `_PROBE_LOCK_TIMEOUT_S` above already
# established (this run's own `bmad-loop run` subprocess has already
# completed before this lock is ever acquired -- the guarded section is
# one small JSON read+write, never a long-running operation).
_SMOKE_STATE_FILENAME = "adapter-smoke.json"
_SMOKE_LOCK_TIMEOUT_S = 5.0

# The sibling marker file naming an ephemeral home (AD-37: "a flag only
# this command may set") -- deliberately NOT a field folded into the
# BMAD-owned `.active-project` marker `cli/init.py::run_init` manages (see
# the spec's own Design Notes): the smoke's own scaffold is not a real
# registered BMAD project at all.
_SMOKE_MARKER_FILENAME = ".marshal-ephemeral"

# The canonical smoke story's own target file and marker line -- Marshal-
# authored, adapter-agnostic, regenerated byte-identically on every smoke
# run (never a real project's own content).
_SMOKE_TARGET_FILENAME = "SMOKE.md"
_SMOKE_MARKER_LINE = "marshal-conformance-smoke: ok"

# No supervisor watches an ephemeral smoke run (unlike `marshal factory
# loop`'s own sidecar) -- this is the hard ceiling on the bounded
# `bmad-loop run` subprocess call.
_SMOKE_DEFAULT_TIMEOUT_S = 900.0

# The synthetic, one-story sprint-status.yaml this command materializes
# fresh inside the ephemeral home on every run -- `development_status`'s
# own documented shape (bmad_loop.sprintstatus.STORY_RE: `<epic>-<num>-
# <slug>`).
_SMOKE_STORY_KEY = "1-1-marshal-conformance-smoke"
_SMOKE_SPRINT_STATUS = f"development_status:\n  {_SMOKE_STORY_KEY}: ready-for-dev\n"
_SMOKE_SPEC_FILENAME = f"spec-{_SMOKE_STORY_KEY}.md"


def _now_utc() -> datetime:
    """Mirrors `cli/loop_run.py`'s/`cli/retire.py`'s own identically-named,
    un-injected helper -- no `ClockPort` precedent exists in this file, and
    Story 6.6 does not introduce one."""
    return datetime.now(timezone.utc)


# Story 6.6 (conformance matrix, FR-45/SM-6/AD-31/AD-37) -- the default
# age, in days, past which `run_adapters_matrix` marks a row's own smoke
# evidence `stale` (data in the rendered row, never a finding -- see the
# story's own spec Design Notes).
_MATRIX_STALE_AFTER_DAYS_DEFAULT = 30

_SMOKE_SPEC_CONTENT = f"""# Marshal conformance smoke story

Marshal's own canonical, adapter-agnostic conformance smoke story (Story
6.5, FR-44) -- a minimal, purpose-built task exercising the full spec read
-> change -> verify -> commit lifecycle inside an ephemeral, throwaway loop
home. Regenerated fresh on every `marshal adapters smoke` invocation; never
a real project's own work.

## Task

1. Read this spec.
2. Append the exact line `{_SMOKE_MARKER_LINE}` to `{_SMOKE_TARGET_FILENAME}`
   at the repository root (create the file if it does not already exist).
3. Verify: run `grep -qF "{_SMOKE_MARKER_LINE}" {_SMOKE_TARGET_FILENAME}`.
4. Commit the change with a short, descriptive commit message.
"""


def add_adapters_subparser(subparsers: argparse._SubParsersAction) -> None:
    """Register the ``adapters`` subcommand on ``main.py``'s subparser
    tree, with a nested ``sync`` action (mirrors ``cli/loop_run.py``'s own
    ``factory``/``loop``/``attach`` nested-action shape). ``probe``/
    ``conform``/``matrix``/``check`` are later stories' own additions to
    this SAME nested parser."""
    parser = subparsers.add_parser(
        "adapters",
        help="Project the canonical skill tree into every configured adapter's own tree (FR-41).",
        description=(
            "Skill-tree projection and (in later stories) adapter probing/"
            "conformance: 'marshal adapters sync' makes the canonical "
            "skill tree available in every tree a configured adapter "
            "declares (AD-12/AD-36)."
        ),
    )
    adapters_subparsers = parser.add_subparsers(dest="adapters_command", required=True)

    sync_parser = adapters_subparsers.add_parser(
        "sync",
        help="Project the canonical skill tree into every configured adapter's declared tree.",
        description=(
            "Reads every configured adapter's declared skill_tree "
            "(bmad_loop.adapters.profile.load_profiles), repoints one "
            "directory symlink per distinct non-canonical tree at the "
            "canonical .agents/skills where the repository does not track the tree, "
            "and removes any previously "
            "projected tree no configured adapter declares any more."
        ),
    )
    sync_parser.add_argument("slug", help="The BMAD project slug whose loop home to sync.")
    sync_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    sync_parser.set_defaults(handler=run_adapters_sync)

    conform_parser = adapters_subparsers.add_parser(
        "conform",
        help="Detect drift between the canonical skill tree and every projected adapter tree (FR-42).",
        description=(
            "Read-only: asserts LINK-TARGET IDENTITY for the symlink "
            "projection mechanism (the only one this project supports, "
            "AD-36) -- reports added/removed/modified per adapter tree; "
            "never mutates anything (use 'marshal adapters sync' to "
            "converge)."
        ),
    )
    conform_parser.add_argument("slug", help="The BMAD project slug whose loop home to check.")
    conform_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    conform_parser.set_defaults(handler=run_adapters_conform)

    probe_parser = adapters_subparsers.add_parser(
        "probe",
        help="Observe a named adapter's real support on this machine (FR-43).",
        description=(
            "Read-only: records binary presence and version, the resolved "
            "profile's own declared capabilities, and bmad-loop "
            "probe-adapter --json's own (redacted) scan-mode output, then "
            "writes the observation to the single declared machine-scoped "
            "path (AD-37) -- never into any project's own artifacts. An "
            "adapter absent from this host reports 'unavailable' and exits "
            "0 (this read-only surface never blocks on it, AD-31)."
        ),
    )
    probe_parser.add_argument("slug", help="The BMAD project slug whose loop home to probe from.")
    probe_parser.add_argument(
        "--adapter",
        required=True,
        help="The adapter (profile) name to probe, e.g. 'claude', 'codex'.",
    )
    probe_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    probe_parser.set_defaults(handler=run_adapters_probe)

    smoke_parser = adapters_subparsers.add_parser(
        "smoke",
        help="Drive a canonical smoke story end to end against a named adapter, in a throwaway home (FR-44).",
        description=(
            "Provisions a fresh, ephemeral loop home (never promoted, "
            "leaves no residue), drives a minimal canonical story through "
            "the full spec read -> change -> verify -> commit lifecycle "
            "against --adapter, reports pass/fail/unavailable with the "
            "failing stage named, and tears the home down unconditionally "
            "before returning."
        ),
    )
    smoke_parser.add_argument(
        "--adapter",
        required=True,
        help="The adapter (profile) name to drive, e.g. 'claude', 'codex'.",
    )
    smoke_parser.add_argument(
        "--timeout-seconds",
        dest="timeout_seconds",
        type=float,
        default=_SMOKE_DEFAULT_TIMEOUT_S,
        metavar="N",
        help=f"Bound on the harness's own run attempt (default: {_SMOKE_DEFAULT_TIMEOUT_S:.0f}s).",
    )
    smoke_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    smoke_parser.set_defaults(handler=run_adapters_smoke)

    matrix_parser = adapters_subparsers.add_parser(
        "matrix",
        help="Accumulate probe/smoke results into the tracked, per-host conformance matrix (FR-45).",
        description=(
            "Reads the machine-scoped adapter-probes.json/adapter-smoke.json "
            "records and writes the ONE tracked, per-host portability claim "
            "at conformance/matrix/<hostname>.md in the named station's "
            "initiative folder (AD-37). "
            "Needs no loop home."
        ),
    )
    matrix_parser.add_argument(
        "slug", help="The station (short or pyforge- form), or `guild`, whose initiative folder to write in."
    )
    matrix_parser.add_argument(
        "--stale-after-days",
        dest="stale_after_days",
        type=int,
        default=_MATRIX_STALE_AFTER_DAYS_DEFAULT,
        metavar="N",
        help=f"Age, in days, past which a row's smoke evidence is marked stale (default: {_MATRIX_STALE_AFTER_DAYS_DEFAULT}).",
    )
    matrix_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    matrix_parser.set_defaults(handler=run_adapters_matrix)

    models_parser = adapters_subparsers.add_parser(
        "models",
        help="Refresh harness live model lists and report drift (FR-232 / CAP-285).",
        description=(
            "Operator-run only: reads each profile's declared model-list source, "
            "reports declared ids absent from the live list, and optionally writes "
            "a dated snapshot under model-lists/ in the named station's initiative folder."
        ),
    )
    models_parser.add_argument(
        "slug", help="The station (short or pyforge- form), or `guild`, whose folder holds the snapshots."
    )
    models_parser.add_argument(
        "--write",
        action="store_true",
        help="Write today's model-list snapshot JSON under model-lists/ in the station's initiative folder.",
    )
    models_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    models_parser.set_defaults(handler=run_adapters_models)

    entry_files_parser = adapters_subparsers.add_parser(
        "entry-files",
        help="Detect cross-tool entry-file family drift, report-only (FR-46).",
        description=(
            "Read-only: reports presence and mutual consistency across "
            "this repo's own entry-file family (AGENTS.md plus its "
            "per-tool satellite pointers) -- never edits any of them "
            "(C-3/AD-11: ownership between stations is unsettled)."
        ),
    )
    entry_files_parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    entry_files_parser.set_defaults(handler=run_adapters_entry_files)


def _render_text(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints (AD-14)."""
    lines = [f"adapters sync -- canonical={data.get('canonical')}"]
    projections = data.get("projections")
    if isinstance(projections, list):
        for entry in projections:
            if not isinstance(entry, dict):
                continue
            tree = entry.get("tree", "?")
            action = entry.get("action", "?")
            mechanism = entry.get("mechanism", "?")
            adapter_names = entry.get("adapters", [])
            lines.append(
                f"  {action:9} {tree:24} mechanism={mechanism} "
                f"adapters={','.join(adapter_names) if isinstance(adapter_names, list) else adapter_names}"
            )
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_conform(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints, mirroring ``_render_text``'s own shape
    (AD-14)."""
    lines = [f"adapters conform -- canonical={data.get('canonical')} mechanism={data.get('platform_mechanism')}"]
    checks = data.get("checks")
    if isinstance(checks, list):
        for entry in checks:
            if not isinstance(entry, dict):
                continue
            status = entry.get("status", "?")
            tree = entry.get("tree", "?")
            detail = entry.get("detail", "")
            lines.append(f"  {status:24} {tree:24} {detail}")
    unevaluated = data.get("unevaluated_trees")
    if isinstance(unevaluated, list) and unevaluated:
        lines.append(f"unevaluated: {', '.join(unevaluated)}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_probe(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints, mirroring ``_render_text_conform``'s own
    shape (AD-14)."""
    probe = data.get("probe")
    lines = [f"adapters probe -- adapter={data.get('adapter')}"]
    if isinstance(probe, dict):
        lines.append(f"  status:          {probe.get('status', '?')}")
        lines.append(f"  binary:          {probe.get('binary', '?')}")
        lines.append(f"  binary_present:  {probe.get('binary_present', '?')}")
        lines.append(f"  binary_version:  {probe.get('binary_version', '?')}")
        capabilities = probe.get("capabilities")
        if isinstance(capabilities, dict):
            for key, value in sorted(capabilities.items()):
                lines.append(f"  capability.{key}: {value}")
        if probe.get("probe_note"):
            lines.append(f"  probe_note:      {probe.get('probe_note')}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_smoke(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints, mirroring ``_render_text_probe``'s own
    shape (AD-14)."""
    smoke = data.get("smoke")
    lines = [f"adapters smoke -- adapter={data.get('adapter')}"]
    if "home" in data:
        lines.append(f"  home:            {data.get('home')}")
    if isinstance(smoke, dict):
        lines.append(f"  status:          {smoke.get('status', '?')}")
        lines.append(f"  failing_stage:   {smoke.get('failing_stage')}")
        lines.append(f"  detail:          {smoke.get('detail', '?')}")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_matrix(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints, mirroring ``_render_text_smoke``'s own
    shape (AD-14)."""
    lines = [f"adapters matrix -- hostname={data.get('hostname')} path={data.get('path')}"]
    rows = data.get("rows")
    if isinstance(rows, list):
        for entry in rows:
            if not isinstance(entry, dict):
                continue
            lines.append(
                f"  {entry.get('adapter', '?'):16} {entry.get('status', '?'):14} "
                f"adapter_version={entry.get('adapter_version')} "
                f"harness_version={entry.get('harness_version')} "
                f"date={entry.get('date')} stale={entry.get('stale')}"
            )
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _render_text_entry_files(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    """A pure projection of the SAME envelope ``data``/``findings`` the
    ``--format json`` path prints, mirroring ``_render_text_matrix``'s own
    shape (AD-14)."""
    lines = ["adapters entry-files"]
    divergences = data.get("divergences")
    if isinstance(divergences, list):
        for entry in divergences:
            if not isinstance(entry, dict):
                continue
            lines.append(
                f"  {entry.get('path', '?'):32} {entry.get('detail', '')} "
                f"affected={','.join(entry.get('affected_tools', []))} "
                f"cross_contaminating={entry.get('cross_contaminating')}"
            )
    if not divergences:
        lines.append("  no divergence detected")
    if findings:
        lines.append("findings:")
        for finding in findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines)


def _emit(
    args: argparse.Namespace,
    data: dict[str, object],
    findings: list[Finding],
    *,
    command: str = "adapters sync",
    renderer: Callable[[dict[str, object], tuple[Finding, ...]], str] = _render_text,
    scan_output: Callable[[str], None] | None = None,
) -> int:
    verdict_value = compute_verdict(findings)
    envelope = build_envelope(
        command=command,
        verdict=verdict_value,
        data=data,
        data_version=1,
        findings=tuple(findings),
    )
    if args.format == "json":
        rendered = json.dumps(envelope.to_json_dict(), indent=2, sort_keys=True)
    else:
        rendered = renderer(envelope.data, envelope.findings)
    if scan_output is not None:
        scan_output(rendered)
    try:
        print(rendered, flush=True)
    except OSError:
        _suppress_downstream_pipe_close()
    return exit_code_for(envelope.verdict)


def _rel_path(home: Path, rel: str) -> Path:
    """``rel`` is always project-relative and forward-slash-separated
    (``CLIProfile.skill_tree``'s own documented shape) -- ``Path(rel)``
    parses it correctly on POSIX, the only platform this story's own
    mechanism table declares a row for."""
    return home / Path(rel)


def _read_manifest(fs: FsPort, manifest_path: Path, findings: list[Finding]) -> dict[str, object]:
    raw = fs.read_text(manifest_path)
    if raw is None:
        return {"canonical": CANONICAL_SKILL_TREE_REL, "projected": {}}
    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-009",
                severity=Severity.WARN,
                message=(
                    f"skill-projection manifest {str(manifest_path)!r} is not valid JSON "
                    f"({exc}) -- treated as 'nothing previously projected'. IF A STALE "
                    "projected tree exists on disk from before this manifest was "
                    "corrupted, it will NOT be detected or cleaned up this run (there is "
                    "no record of it to compare against) -- inspect "
                    f"{str(manifest_path)!r} by hand, or any previously-projected tree "
                    "under this loop home, before assuming this run's cleanup was "
                    "complete. A fresh manifest will be written reflecting only what "
                    "this run itself projects."
                ),
                path=str(manifest_path),
            )
        )
        return {"canonical": CANONICAL_SKILL_TREE_REL, "projected": {}}
    if not isinstance(parsed, dict) or not isinstance(parsed.get("projected"), dict):
        findings.append(
            Finding(
                code="MRS-ADP-009",
                severity=Severity.WARN,
                message=(
                    f"skill-projection manifest {str(manifest_path)!r} does not carry the "
                    "expected {'projected': {...}} shape -- treated as 'nothing "
                    "previously projected'. IF A STALE projected tree exists on disk "
                    "from before this manifest lost its shape, it will NOT be detected "
                    "or cleaned up this run (there is no record of it to compare "
                    f"against) -- inspect {str(manifest_path)!r} by hand, or any "
                    "previously-projected tree under this loop home, before assuming "
                    "this run's cleanup was complete. A fresh manifest will be written "
                    "reflecting only what this run itself projects."
                ),
                path=str(manifest_path),
            )
        )
        return {"canonical": CANONICAL_SKILL_TREE_REL, "projected": {}}
    return parsed


def _confine_skill_trees(
    skill_trees: Mapping[str, str],
    home: Path,
    home_resolved: Path,
    fs: FsPort,
) -> tuple[dict[str, str], list[Finding]]:
    """An adapter-declared ``skill_tree`` (including one from a
    project-local ``.bmad-loop/profiles/*.toml`` overlay -- untrusted
    relative to the packaged profiles) is never trusted unconfined.
    ``home / Path(rel)`` for an ABSOLUTE ``rel`` discards ``home`` entirely
    (Python's own ``Path.__truediv__`` semantics), and a ``..``-laden
    relative value can walk out from under ``home`` just as easily -- both
    would otherwise let a caller create/repoint a symlink (``run_adapters_
    sync``) or read a live symlink's state (``gather_conformance_findings``)
    anywhere this process can reach, with none of ``MRS-ADP-001``'s
    slug-shape scrutiny. Every declared tree is confined here, ONCE, before
    any of it reaches ``plan_projection`` -- an offending tree is skipped
    (never aborts the whole run) and named in a registered finding
    (``MRS-ADP-011``, extracted from ``run_adapters_sync`` verbatim so
    ``gather_conformance_findings`` shares the identical check, Story
    6.3)."""
    findings: list[Finding] = []
    safe_skill_trees: dict[str, str] = {}
    for adapter_name, tree in skill_trees.items():
        if Path(tree).is_absolute():
            findings.append(
                Finding(
                    code="MRS-ADP-011",
                    severity=Severity.WARN,
                    message=(
                        f"adapter {adapter_name!r} declares an absolute "
                        f"skill_tree {tree!r} -- refusing to project outside "
                        "the loop home; this tree is skipped"
                    ),
                )
            )
            continue
        try:
            candidate_resolved = fs.resolve_path(home / Path(tree))
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-011",
                    severity=Severity.WARN,
                    message=(
                        f"adapter {adapter_name!r}'s declared skill_tree "
                        f"{tree!r} could not be resolved: {exc} -- this "
                        "tree is skipped"
                    ),
                )
            )
            continue
        if candidate_resolved != home_resolved and home_resolved not in candidate_resolved.parents:
            findings.append(
                Finding(
                    code="MRS-ADP-011",
                    severity=Severity.WARN,
                    message=(
                        f"adapter {adapter_name!r} declares a skill_tree "
                        f"{tree!r} that resolves outside the loop home "
                        f"({candidate_resolved}) -- refusing to project "
                        "outside it; this tree is skipped"
                    ),
                )
            )
            continue
        safe_skill_trees[adapter_name] = tree
    return safe_skill_trees, findings


def _canonical_skills(fs: FsPort, canonical_dir: Path) -> tuple[str, ...]:
    """Story 136.4: the canonical tree's skills -- each directory directly under it, a hidden entry aside."""
    return tuple(
        name for name in fs.list_dir(canonical_dir) if not name.startswith(".") and fs.is_dir(canonical_dir / name)
    )


def _entry_links_skill(fs: FsPort, entry_path: Path, canonical_dir: Path, canonical_resolved: Path) -> bool:
    """Story 136.4 (finding B8): whether the tree entry at ``entry_path`` is the link of the skill it is named after
    (``skill_projection.links_skill``), its target's ``SKILL.md`` read through ``FsPort``. A real occupant is never a
    link. Raises ``FsError`` when the entry cannot be read."""
    if fs.read_symlink_target(entry_path) is None:
        return False
    name = entry_path.name
    resolved = fs.resolve_path(entry_path)
    canonical_entry = fs.resolve_path(canonical_dir / name)
    declared = None
    if resolved != canonical_entry and fs.is_dir(resolved):
        declared = skill_md_name(fs.read_text(resolved / "SKILL.md"))
    return links_skill(
        name, resolved=resolved, canonical=canonical_resolved, canonical_entry=canonical_entry, declared_name=declared
    )


def _per_skill_links(fs: FsPort, tree_path: Path, canonical_dir: Path) -> tuple[tuple[str, ...], frozenset[str]] | None:
    """Story 136.4: when ``tree_path`` is a per-skill tree (``decide_tree_layout``), its entries and the names of
    those that are their skill's link; ``None`` for any other layout. Raises ``FsError`` on a read failure."""
    is_dir = fs.is_dir(tree_path)
    entries = fs.list_dir(tree_path) if is_dir else ()
    canonical_resolved = fs.resolve_path(canonical_dir)
    skill_links = frozenset(
        name for name in entries if _entry_links_skill(fs, tree_path / name, canonical_dir, canonical_resolved)
    )
    layout = decide_tree_layout(is_symlink=False, exists=True, is_dir=is_dir, has_skill_link=bool(skill_links))
    if layout != LAYOUT_PER_SKILL:
        return None
    return entries, skill_links


def _is_per_skill_record(record: object) -> bool:
    """Story 136.4: a manifest record of a per-skill tree, ``{"layout": "per-skill", "links": [...]}``."""
    return isinstance(record, dict) and record.get("layout") == LAYOUT_PER_SKILL


def _recorded_links(record: object) -> frozenset[str]:
    """Story 136.4: the links a per-skill manifest record says sync created; empty for a directory-symlink record or
    anything else."""
    if not isinstance(record, dict) or not _is_per_skill_record(record):
        return frozenset()
    links = record.get("links")
    if not isinstance(links, list):
        return frozenset()
    return frozenset(link for link in links if isinstance(link, str))


def _live_link_target(fs: FsPort, entry_path: Path) -> str | None:
    """Story 136.4: an entry's raw link target, for a conform detail; ``None`` for a real occupant."""
    target = fs.read_symlink_target(entry_path)
    return str(target) if target is not None else None


def _sync_per_skill_tree(
    fs: FsPort,
    *,
    tree_path: Path,
    canonical_dir: Path,
    record: object,
    findings: list[Finding],
) -> tuple[dict[str, object], dict[str, object]] | None:
    """Story 136.4 (CAP-6 and AD-36 amended): complete a per-skill tree beside its links, never replace it.

    Returns the projection entry's fields and the tree's new manifest record, or ``None`` when the tree is not
    per-skill (the caller's ``MRS-ADP-007`` conflict, as before). It adds a relative link for each canonical skill the
    tree lacks, never touches an existing entry, names each entry that is neither a skill's link nor one of its own
    links in ``MRS-ADP-007``, and removes only the links its record lists whose skill left the canonical tree -- a
    tracked link is never removed. A directory-symlink record converts to the per-skill record with no conflict."""
    try:
        found = _per_skill_links(fs, tree_path, canonical_dir)
        if found is None:
            return None
        entries, skill_links = found
        canonical = frozenset(_canonical_skills(fs, canonical_dir))
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-006",
                severity=Severity.ERROR,
                message=f"cannot read the per-skill tree {str(tree_path)!r}: {exc}",
                path=str(tree_path),
            )
        )
        return {"action": "failed"}, (record if isinstance(record, dict) else {})
    own = _recorded_links(record)
    present = frozenset(entries)
    for name in entries:
        if name not in skill_links and name not in own:
            findings.append(
                Finding(
                    code="MRS-ADP-007",
                    severity=Severity.WARN,
                    message=(
                        f"{str(tree_path / name)!r} is neither a skill's link nor one sync made -- left as it is "
                        "in the per-skill tree"
                    ),
                    path=str(tree_path / name),
                )
            )
    removed: list[str] = []
    kept: set[str] = set()
    for name in sorted(own & present):
        if name in canonical:
            kept.add(name)
            continue
        try:
            fs.remove_symlink(tree_path / name)
        except FsError as exc:
            kept.add(name)
            findings.append(
                Finding(
                    code="MRS-ADP-008",
                    severity=Severity.ERROR,
                    message=f"cannot remove the stale skill link {str(tree_path / name)!r}: {exc}",
                    path=str(tree_path / name),
                )
            )
        else:
            removed.append(name)
    added: list[str] = []
    for name in sorted(canonical - present):
        link = tree_path / name
        try:
            fs.repoint_symlink_atomic(link, Path(os.path.relpath(str(canonical_dir / name), start=str(tree_path))))
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-006",
                    severity=Severity.ERROR,
                    message=f"cannot link skill {name!r} into {str(tree_path)!r}: {exc}",
                    path=str(link),
                )
            )
        else:
            added.append(name)
    fields: dict[str, object] = {
        "layout": LAYOUT_PER_SKILL,
        "action": "completed" if added or removed else "unchanged",
        "links_added": added,
        "links_removed": removed,
    }
    return fields, {"layout": LAYOUT_PER_SKILL, "links": sorted(kept | set(added))}


def _tracked_trees(vcs: VcsPort, home: Path, trees: Iterable[str]) -> frozenset[str]:
    """Story 139.21: the trees among ``trees`` the repository tracks whole in ``home``
    (``skill_projection.is_tracked_tree``), each read from ``git ls-files -- <tree>`` once."""
    canonical_names = tracked_entry_names(
        CANONICAL_SKILL_TREE_REL, vcs.tracked_paths_matching(home, CANONICAL_SKILL_TREE_REL)
    )
    return frozenset(
        tree
        for tree in sorted(set(trees))
        if is_tracked_tree(tree, tracked_paths=vcs.tracked_paths_matching(home, tree), canonical_names=canonical_names)
    )


def _adapters_declaring(skill_trees: Mapping[str, str], tree: str) -> list[str]:
    return sorted(adapter for adapter, declared in skill_trees.items() if declared == tree)


def _is_contained_tree_key(tree: str) -> bool:
    """A recorded tree key is a relative path inside the home: never absolute, never with a `..` segment."""
    path = Path(tree)
    return bool(tree) and not path.is_absolute() and ".." not in path.parts


def _is_bare_entry_name(name: str) -> bool:
    """A recorded link name is one entry of its tree: never empty, ``.`` or ``..``, and never a path."""
    return name not in ("", ".", "..") and Path(name).name == name


def _remove_recorded_links(
    fs: FsPort,
    *,
    tree_path: Path,
    record: object,
    tracked_names: frozenset[str],
    findings: list[Finding],
) -> tuple[list[str], list[str]]:
    """Story 139.21: a per-skill tree no adapter declares any more loses only the links its record lists -- never a
    link git tracks, never an entry that is no longer a link, never anything else. The record is data on disk, so a
    name is acted on only when it is a bare name of an entry present in the tree: a name that is a path
    (``../../outside-link``, an absolute path, ``sub/x``) is refused in ``MRS-ADP-007`` and dropped. Returns the names
    removed and the names that could not be."""
    recorded = _recorded_links(record) - tracked_names
    removed: list[str] = []
    failed: list[str] = []
    try:
        present = frozenset(fs.list_dir(tree_path))
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-006",
                severity=Severity.ERROR,
                message=f"cannot read the per-skill tree {str(tree_path)!r}: {exc}",
                path=str(tree_path),
            )
        )
        return removed, sorted(name for name in recorded if _is_bare_entry_name(name))
    for name in sorted(recorded):
        if not _is_bare_entry_name(name):
            findings.append(
                Finding(
                    code="MRS-ADP-007",
                    severity=Severity.WARN,
                    message=(
                        f"the manifest record of {str(tree_path)!r} lists {name!r}, which is not the name of an entry "
                        "of the tree -- refused, nothing outside the tree is removed"
                    ),
                    path=str(tree_path),
                )
            )
            continue
        if name not in present:
            continue
        entry = tree_path / name
        try:
            if fs.read_symlink_target(entry) is None:
                continue
            fs.remove_symlink(entry)
        except FsError as exc:
            failed.append(name)
            findings.append(
                Finding(
                    code="MRS-ADP-008",
                    severity=Severity.ERROR,
                    message=f"cannot remove the stale skill link {str(entry)!r}: {exc}",
                    path=str(entry),
                )
            )
        else:
            removed.append(name)
    return removed, failed


def run_adapters_sync(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    vcs: VcsPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    # Story 5.6's own "resolved once at the front door, accepted but
    # deliberately unused" precedent (see cli/loop_run.py::run_loop) -- this
    # command identifies its project via a positional slug, exactly like
    # factory loop/land, not via --project.
    del context
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    vcs = vcs if vcs is not None else GitVcs()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug, "canonical": CANONICAL_SKILL_TREE_REL}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-ADP-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=f"resolving the loop-home root: {exc}",
            )
        )
        return _emit(args, data, findings)
    data["home"] = str(home)

    if not fs.is_dir(home):
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home not provisioned: {str(home)!r} is not a directory -- run 'marshal init {slug}' first"
                ),
                path=str(home),
            )
        )
        return _emit(args, data, findings)

    canonical_dir = _rel_path(home, CANONICAL_SKILL_TREE_REL)
    canonical_present = fs.is_dir(canonical_dir)
    if not canonical_present:
        findings.append(
            Finding(
                code="MRS-ADP-003",
                severity=Severity.ERROR,
                message=(
                    f"canonical skill tree {str(canonical_dir)!r} does not exist -- "
                    "no tree will be projected this run (stale-entry cleanup still proceeds)"
                ),
                path=str(canonical_dir),
            )
        )

    try:
        skill_trees = harness.adapter_skill_trees(home)
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-004",
                severity=Severity.ERROR,
                message=f"cannot enumerate configured adapters: {exc}",
            )
        )
        return _emit(args, data, findings)

    home_resolved = fs.resolve_path(home)
    safe_skill_trees, confinement_findings = _confine_skill_trees(skill_trees, home, home_resolved, fs)
    findings.extend(confinement_findings)
    skill_trees = safe_skill_trees

    manifest_path = _rel_path(home, "/".join(_MANIFEST_RELPATH))
    manifest = _read_manifest(fs, manifest_path, findings)
    previously_projected = frozenset(manifest.get("projected", {}))
    recorded = manifest.get("projected", {})
    recorded = recorded if isinstance(recorded, dict) else {}

    plan = plan_projection(
        skill_trees,
        canonical=CANONICAL_SKILL_TREE_REL,
        previously_projected=previously_projected,
        tracked=_tracked_trees(vcs, home, (*skill_trees.values(), *previously_projected)),
        platform_name=os.name,
    )
    data["platform_mechanism"] = plan.platform_mechanism

    projections: list[dict[str, object]] = []
    new_projected: dict[str, object] = dict(manifest.get("projected", {}))

    # Story 139.21: a tree the repository tracks whole is git's; sync adds no link there, removes none, and drops the
    # record a home parked before the move kept of it.
    for tree in plan.tracked:
        projections.append(
            {
                "tree": tree,
                "adapters": _adapters_declaring(skill_trees, tree),
                "mechanism": None,
                "layout": LAYOUT_TRACKED,
                "action": LAYOUT_TRACKED,
            }
        )
        new_projected.pop(tree, None)

    if plan.unsupported_trees:
        findings.append(
            Finding(
                code="MRS-ADP-005",
                severity=Severity.WARN,
                message=(
                    f"no declared projection mechanism for platform {os.name!r} -- "
                    f"trees not projected this run: {', '.join(plan.unsupported_trees)}"
                ),
            )
        )
        for tree in plan.unsupported_trees:
            projections.append(
                {"tree": tree, "adapters": [], "mechanism": None, "action": "skipped-unsupported-platform"}
            )

    if canonical_present:
        for action in plan.to_project:
            tree_path = _rel_path(home, action.tree)
            desired_target_str = os.path.relpath(str(canonical_dir), start=str(tree_path.parent))
            current_target = fs.read_symlink_target(tree_path)
            entry: dict[str, object] = {
                "tree": action.tree,
                "adapters": list(action.adapters),
                "mechanism": plan.platform_mechanism,
            }
            if current_target is not None and str(current_target) == desired_target_str:
                entry["action"] = "unchanged"
                new_projected[action.tree] = {
                    "mechanism": plan.platform_mechanism,
                    "target": desired_target_str,
                }
            elif current_target is None and fs.exists(tree_path):
                # Story 136.4: a real directory of tracked per-skill links is completed beside them; any other real
                # occupant is still refused.
                per_skill = _sync_per_skill_tree(
                    fs,
                    tree_path=tree_path,
                    canonical_dir=canonical_dir,
                    record=new_projected.get(action.tree),
                    findings=findings,
                )
                if per_skill is not None:
                    fields, record = per_skill
                    entry.update(fields)
                    if fields["action"] != "failed":
                        new_projected[action.tree] = record
                else:
                    entry["action"] = "conflict"
                    findings.append(
                        Finding(
                            code="MRS-ADP-007",
                            severity=Severity.WARN,
                            message=(
                                f"{str(tree_path)!r} exists and is not a symlink -- refusing "
                                "to project the canonical skill tree over it"
                            ),
                            path=str(tree_path),
                        )
                    )
            else:
                try:
                    fs.ensure_dir(tree_path.parent)
                    fs.repoint_symlink_atomic(tree_path, Path(desired_target_str))
                except FsError as exc:
                    entry["action"] = "failed"
                    findings.append(
                        Finding(
                            code="MRS-ADP-006",
                            severity=Severity.ERROR,
                            message=f"cannot project {action.tree!r}: {exc}",
                            path=str(tree_path),
                        )
                    )
                else:
                    entry["action"] = "created" if current_target is None else "updated"
                    new_projected[action.tree] = {
                        "mechanism": plan.platform_mechanism,
                        "target": desired_target_str,
                    }
            projections.append(entry)

    for tree in plan.to_remove:
        if not _is_contained_tree_key(tree):
            # The manifest is data on disk: a tree key that is absolute or holds a `..` segment is never joined.
            findings.append(
                Finding(
                    code="MRS-ADP-007",
                    severity=Severity.WARN,
                    message=f"the manifest records the tree {tree!r}, which is not a path inside the home -- refused, nothing is removed",
                    path=str(manifest_path),
                )
            )
            new_projected.pop(tree, None)
            continue
        tree_path = _rel_path(home, tree)
        current_target = fs.read_symlink_target(tree_path)
        if current_target is None and _is_per_skill_record(recorded.get(tree)) and fs.is_dir(tree_path):
            # Story 139.21: a per-skill tree no adapter declares any more loses only the links its record lists.
            removed, failed = _remove_recorded_links(
                fs,
                tree_path=tree_path,
                record=recorded.get(tree),
                tracked_names=tracked_entry_names(tree, vcs.tracked_paths_matching(home, tree)),
                findings=findings,
            )
            if failed:
                new_projected[tree] = {"layout": LAYOUT_PER_SKILL, "links": failed}
            else:
                new_projected.pop(tree, None)
            projections.append(
                {
                    "tree": tree,
                    "adapters": [],
                    "mechanism": None,
                    "layout": LAYOUT_PER_SKILL,
                    "action": "links-removed",
                    "links_removed": removed,
                }
            )
            continue
        if current_target is None:
            # `read_symlink_target` probes `is_symlink()` (lstat -- never
            # follows), so `None` here means genuinely nothing at this
            # path at all -- not merely a dangling link. See the branch
            # below for why a dangling link is handled differently (review
            # finding: this used to be tested with `fs.exists()`, which
            # FOLLOWS symlinks and returns False for a dangling one too,
            # so a dangling projected symlink was silently untracked here
            # without ever being removed -- an unrecoverable leak, since
            # popping it from the manifest meant no future run would ever
            # revisit it).
            new_projected.pop(tree, None)
            projections.append({"tree": tree, "adapters": [], "mechanism": None, "action": "already-absent"})
            continue
        live_exists = fs.exists(tree_path)  # follows the symlink; False iff dangling
        resolves_to_canonical = live_exists and fs.resolve_path(tree_path) == fs.resolve_path(canonical_dir)
        if live_exists and not resolves_to_canonical:
            # A LIVE symlink pointing somewhere else entirely -- possibly
            # hand-modified by the operator. Never touched.
            findings.append(
                Finding(
                    code="MRS-ADP-007",
                    severity=Severity.WARN,
                    message=(
                        f"stale projected tree {str(tree_path)!r} no longer resolves to "
                        "the canonical skill tree -- refusing to remove it (kept "
                        "in the manifest so it is re-flagged next run)"
                    ),
                    path=str(tree_path),
                )
            )
            projections.append({"tree": tree, "adapters": [], "mechanism": None, "action": "conflict-kept"})
            continue
        # Either it resolves to canonical, or it is DANGLING (`live_exists`
        # is False) -- both are safe to remove: a symlink that resolves
        # nowhere cannot be pointing at real content worth preserving, so
        # it is never left as a permanent, un-revisitable leak the way
        # `already-absent` handling used to leave it.
        try:
            fs.remove_symlink(tree_path)
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-008",
                    severity=Severity.ERROR,
                    message=f"cannot remove stale projected tree {tree!r}: {exc}",
                    path=str(tree_path),
                )
            )
            projections.append({"tree": tree, "adapters": [], "mechanism": None, "action": "failed"})
        else:
            new_projected.pop(tree, None)
            projections.append({"tree": tree, "adapters": [], "mechanism": None, "action": "removed"})

    data["projections"] = projections

    new_manifest = {"canonical": CANONICAL_SKILL_TREE_REL, "projected": new_projected}
    if new_manifest != manifest:
        try:
            fs.ensure_dir(manifest_path.parent)
            fs.write_text_atomic(manifest_path, json.dumps(new_manifest, indent=2, sort_keys=True) + "\n")
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-010",
                    severity=Severity.WARN,
                    message=(
                        f"skill-projection manifest could not be written: {exc} -- the "
                        "live symlinks are already correct; only next run's staleness "
                        "bookkeeping degrades"
                    ),
                    path=str(manifest_path),
                )
            )

    return _emit(args, data, findings)


def gather_conformance_findings(
    home: Path,
    *,
    fs: FsPort,
    harness: HarnessPort,
    vcs: VcsPort | None = None,
    treat_never_synced_as_drift: bool = True,
) -> tuple[dict[str, object], list[Finding]]:
    """Story 6.3 (FR-42, AD-31/AD-36): the READ-ONLY "does the live
    filesystem still satisfy the current projection plan" check -- shared by
    the standalone ``marshal adapters conform <slug>`` verb
    (``run_adapters_conform``) AND ``marshal preflight``'s own additional
    step (``cli/init.py::run_preflight``, via a local import to avoid a
    load-time circular dependency). Never mutates anything -- no
    ``repoint_symlink_atomic``/``remove_symlink``/manifest-write call
    anywhere in this function, unlike ``run_adapters_sync``.

    Returns ``(data, findings)`` rather than emitting an envelope itself --
    the two callers wrap it differently (a standalone envelope vs folding
    into ``marshal preflight``'s own).

    ``treat_never_synced_as_drift`` (review finding, Edge Case Hunter on
    Story 6.4): a tree that is DESIRED but has never gone through ``marshal
    adapters sync`` (``STATUS_ADDED`` -- not yet in ``previously_projected``
    at all) is the ordinary, expected state for a project right after
    ``marshal init`` with a non-default adapter configured -- it is "not
    yet synced", not "drifted from a working state". ``run_adapters_conform``
    (the operator-invoked standalone audit) keeps the default ``True``: an
    operator explicitly asking "does the live filesystem match the desired
    plan" wants to see a never-synced tree named. ``run_preflight`` (this
    function's OTHER caller, wired to run unconditionally on every
    invocation) passes ``False``: without it, a perfectly ordinary
    freshly-configured, not-yet-synced project failed preflight at ERROR on
    every run until the operator separately ran ``adapters sync`` -- a
    basic onboarding-flow regression this parameter closes. ``removed``/
    ``modified`` (a tree that WAS projected and is no longer, or now
    resolves elsewhere) are real drift either way and are never filtered by
    this parameter -- only the "never synced" shape changes tier.

    Deliberately gathers the DESIRED-tree plan (``plan_projection``, exactly
    like ``sync``) BEFORE ever probing the canonical tree's own presence --
    unlike ``run_adapters_sync``, which is a deliberately-invoked, standalone
    command where an unconditional canonical-presence check is cheap and
    always relevant. This function's SECOND call site is
    ``cli/init.py::run_preflight``, invoked far more often and for many
    projects that configure no non-default adapter at all; probing canonical
    presence before knowing whether anything is even in scope to check would
    surface a spurious ``MRS-ADP-003`` on every such run. When nothing is
    desired AND nothing was previously tracked, this function returns
    immediately with empty ``checks``/``unevaluated_trees`` and no
    findings -- the AC's own "runs... whenever a non-default adapter is
    configured" made literal."""
    findings: list[Finding] = []
    data: dict[str, object] = {}
    vcs = vcs if vcs is not None else GitVcs()

    try:
        skill_trees = harness.adapter_skill_trees(home)
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-004",
                severity=Severity.ERROR,
                message=f"cannot enumerate configured adapters: {exc}",
            )
        )
        return data, findings

    try:
        home_resolved = fs.resolve_path(home)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-004",
                severity=Severity.ERROR,
                message=f"cannot resolve the loop home's own realpath to confine configured adapters: {exc}",
            )
        )
        return data, findings

    safe_skill_trees, confinement_findings = _confine_skill_trees(skill_trees, home, home_resolved, fs)
    findings.extend(confinement_findings)

    manifest_path = _rel_path(home, "/".join(_MANIFEST_RELPATH))
    manifest = _read_manifest(fs, manifest_path, findings)
    previously_projected = frozenset(manifest.get("projected", {}))

    plan = plan_projection(
        safe_skill_trees,
        canonical=CANONICAL_SKILL_TREE_REL,
        previously_projected=previously_projected,
        tracked=_tracked_trees(vcs, home, (*safe_skill_trees.values(), *previously_projected)),
        platform_name=os.name,
    )
    data["platform_mechanism"] = plan.platform_mechanism
    # Story 139.21: a tree the repository tracks whole is reported `tracked`, never drift, and is not read further.
    tracked_checks = [
        check_tracked_tree(tree, tuple(_adapters_declaring(safe_skill_trees, tree))) for tree in plan.tracked
    ]
    previously_projected = previously_projected - frozenset(plan.tracked)

    if not plan.to_project and not plan.unsupported_trees and not previously_projected:
        # Nothing desired, nothing recorded -- no adapter declares a tree the
        # repository does not track (or ever did), so there is nothing this
        # check could possibly assess, let alone fail. Never probes canonical
        # presence for this case (see this function's own docstring).
        data["checks"] = _check_rows(tracked_checks)
        data["unevaluated_trees"] = []
        return data, findings

    canonical_dir = _rel_path(home, CANONICAL_SKILL_TREE_REL)
    if not fs.is_dir(canonical_dir):
        # Non-blocking (mirrors `run_adapters_sync`'s identical canonical-
        # missing handling): the identity check below is a pure STRING
        # comparison against the computed canonical-relative target, so it
        # needs no real canonical content to proceed.
        findings.append(
            Finding(
                code="MRS-ADP-003",
                severity=Severity.ERROR,
                message=(
                    f"canonical skill tree {str(canonical_dir)!r} does not exist -- "
                    "drift cannot be meaningfully assessed against it, but the "
                    "link-target identity check still proceeds"
                ),
                path=str(canonical_dir),
            )
        )

    desired_adapters_by_tree = {action.tree: action.adapters for action in plan.to_project}
    # `plan.to_project` and `plan.unsupported_trees` are mutually exclusive
    # (`plan_projection` populates exactly one, never both, depending on
    # whether the platform's mechanism resolved) -- their union is always
    # the FULL desired-tree set regardless of mechanism resolution. Using
    # `desired_adapters_by_tree` alone here would silently be empty
    # whenever the mechanism is unsupported (Story 6.2's own contract:
    # `to_project` comes back `()` in that case), undercounting `all_trees`
    # exactly when the branch below needs it to be complete.
    desired_trees = set(desired_adapters_by_tree) | set(plan.unsupported_trees)
    all_trees = sorted(desired_trees | previously_projected)

    if plan.platform_mechanism is None:
        # Review finding (Edge Case Hunter): `plan.unsupported_trees` alone
        # under-reports here -- Story 6.2's own `plan_projection` scopes it
        # to the CURRENTLY DESIRED set only. A tree that is
        # previously-projected but no longer desired by any configured
        # adapter would silently vanish from both this finding AND
        # `unevaluated_trees` if only `plan.unsupported_trees` were used --
        # a real, previously-projected tree's live symlink state never read
        # or compared, yet reported exactly like "nothing to check" (empty
        # checks, empty unevaluated_trees) -- precisely the "clean for a
        # check that structurally cannot fail" shape this whole story
        # exists to forbid. `all_trees` (desired UNION previously-projected,
        # already computed above) is the complete set this check would
        # otherwise assess.
        if all_trees:
            findings.append(
                Finding(
                    code="MRS-ADP-005",
                    severity=Severity.WARN,
                    message=(
                        f"no declared projection mechanism for platform {os.name!r} -- "
                        f"link-target identity cannot be checked this run for: "
                        f"{', '.join(all_trees)}"
                    ),
                )
            )
        data["checks"] = _check_rows(tracked_checks)
        data["unevaluated_trees"] = all_trees
        return data, findings

    live_states: list[TreeLiveState] = []
    unreadable_trees: list[str] = []
    per_skill_checks: list[TreeConformance] = []
    projected_records = manifest.get("projected", {})
    if not isinstance(projected_records, dict):
        projected_records = {}
    for tree in all_trees:
        tree_path = _rel_path(home, tree)
        expected_target = os.path.relpath(str(canonical_dir), start=str(tree_path.parent))
        # Review finding (Blind Hunter): unlike every other `FsError`-raising
        # call in this module, this one was unguarded -- an unsearchable
        # ancestor directory (a real, documented `LocalFs.read_symlink_
        # target`/`exists` failure mode on this package's own Python 3.12
        # floor) would propagate a raw `FsError` straight out of this
        # function. Since `gather_conformance_findings` now runs
        # UNCONDITIONALLY as part of `marshal preflight` (this story's own
        # AC), that would crash the entire preflight command instead of
        # degrading to a finding -- directly defeating this story's "runs
        # unconditionally, never crashes" design. One tree's I/O failure is
        # isolated here, never aborting the rest (mirrors this module's own
        # per-tree isolation convention elsewhere).
        try:
            raw_target = fs.read_symlink_target(tree_path)
            live_exists = fs.exists(tree_path)
            # Story 136.4: a real directory of per-skill links is checked skill by skill.
            per_skill = _per_skill_links(fs, tree_path, canonical_dir) if raw_target is None and live_exists else None
            skills = _canonical_skills(fs, canonical_dir) if per_skill is not None else ()
            targets = {
                skill: _live_link_target(fs, tree_path / skill)
                for skill in skills
                if per_skill and skill in per_skill[0]
            }
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-012",
                    severity=Severity.ERROR,
                    message=(
                        f"cannot read live symlink state for {tree!r}: {exc} -- "
                        "link-target identity not evaluated this run"
                    ),
                    path=str(tree_path),
                )
            )
            unreadable_trees.append(tree)
            continue
        if per_skill is not None:
            entries, skill_links = per_skill
            record = projected_records.get(tree)
            own = _recorded_links(record)
            # A tree sync projected whole (one directory symlink) had every skill linked before.
            whole = tree in previously_projected and not _is_per_skill_record(record)
            per_skill_checks.extend(
                check_per_skill_tree(
                    tree,
                    tuple(desired_adapters_by_tree.get(tree, ())),
                    (
                        SkillLinkState(
                            skill=skill,
                            present=skill in entries,
                            links_skill=skill in skill_links,
                            synced=whole or skill in own,
                            live_target=targets.get(skill),
                        )
                        for skill in skills
                    ),
                )
            )
            continue
        live_states.append(
            TreeLiveState(
                tree=tree,
                adapters=tuple(desired_adapters_by_tree.get(tree, ())),
                desired=tree in desired_adapters_by_tree,
                previously_projected=tree in previously_projected,
                live_target=str(raw_target) if raw_target is not None else None,
                live_exists=live_exists,
                expected_target=expected_target,
            )
        )

    report = evaluate_conformance(live_states, mechanism=plan.platform_mechanism)
    checks = sorted((*report.checks, *per_skill_checks, *tracked_checks), key=lambda check: check.tree)
    data["checks"] = _check_rows(checks)
    # `unreadable_trees` (an I/O failure reading this tree's own live
    # symlink state, already reported via MRS-ADP-012 above) is a tree
    # `evaluate_conformance` never saw at all -- it must be named here too,
    # not just the ones the mechanism-specific check itself could not
    # evaluate, or a read failure would silently vanish from this report's
    # own accounting the same way the Edge Case Hunter finding above named.
    data["unevaluated_trees"] = sorted(set(report.unevaluated_trees) | set(unreadable_trees))

    if report.unevaluated_trees:
        findings.append(
            Finding(
                code="MRS-ADP-005",
                severity=Severity.WARN,
                message=(f"link-target identity could not be evaluated for: {', '.join(report.unevaluated_trees)}"),
            )
        )

    drift = [check for check in checks if check.status not in PASSING_STATUSES]
    if not treat_never_synced_as_drift:
        drift = [check for check in drift if check.status != STATUS_ADDED]
    if drift:
        summary = "; ".join(f"{check.tree} ({check.status}: {check.detail})" for check in drift)
        findings.append(
            Finding(
                code="MRS-CONFORM-001",
                severity=Severity.ERROR,
                message=f"projection drift detected for {len(drift)} tree(s): {summary}",
            )
        )

    return data, findings


def _check_rows(checks: Iterable[TreeConformance]) -> list[dict[str, object]]:
    return [
        {"tree": check.tree, "adapters": list(check.adapters), "status": check.status, "detail": check.detail}
        for check in sorted(checks, key=lambda check: check.tree)
    ]


def run_adapters_conform(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    vcs: VcsPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    del context
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()

    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug, "canonical": CANONICAL_SKILL_TREE_REL}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-ADP-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings, command="adapters conform", renderer=_render_text_conform)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=f"resolving the loop-home root: {exc}",
            )
        )
        return _emit(args, data, findings, command="adapters conform", renderer=_render_text_conform)
    data["home"] = str(home)

    if not fs.is_dir(home):
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home not provisioned: {str(home)!r} is not a directory -- run 'marshal init {slug}' first"
                ),
                path=str(home),
            )
        )
        return _emit(args, data, findings, command="adapters conform", renderer=_render_text_conform)

    conform_data, conform_findings = gather_conformance_findings(home, fs=fs, harness=harness, vcs=vcs)
    data.update(conform_data)
    findings.extend(conform_findings)

    return _emit(args, data, findings, command="adapters conform", renderer=_render_text_conform)


def _read_probe_state(fs: FsPort, path: Path, findings: list[Finding]) -> dict[str, object]:
    """Mirrors ``cli/init.py::_read_acknowledged``'s own defensive degrade:
    absent, unreadable, or malformed (not a JSON object) all read as an
    empty collection -- this run's own fresh probe entry still merges into
    it and writes normally. Malformed (present but unparseable) is the ONE
    case worth a WARN finding (``MRS-ADP-016``, mirrors ``_read_manifest``'s
    own ``MRS-ADP-009`` precedent for a corrupted derived-state file);
    genuinely absent is silent -- the ordinary first-probe-ever shape."""
    try:
        text = fs.read_text(path)
    except FsError:
        return {}
    if text is None:
        return {}
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        findings.append(
            Finding(
                code="MRS-ADP-016",
                severity=Severity.WARN,
                message=(
                    f"machine-scoped probe record {str(path)!r} is not valid JSON -- "
                    "treating as empty; this probe's own entry still writes"
                ),
                path=str(path),
            )
        )
        return {}
    if not isinstance(parsed, dict):
        findings.append(
            Finding(
                code="MRS-ADP-016",
                severity=Severity.WARN,
                message=(
                    f"machine-scoped probe record {str(path)!r} is not a JSON object -- "
                    "treating as empty; this probe's own entry still writes"
                ),
                path=str(path),
            )
        )
        return {}
    return parsed


def run_adapters_probe(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    record: RecordPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    """``marshal adapters probe`` (Story 6.4, FR-43/AD-31/AD-34/AD-37):
    observes a NAMED adapter's real support on this machine and records it
    to the single declared machine-scoped path. Read-only with respect to
    the loop home and every projection artifact -- the ONLY write this
    command makes is the one machine-scoped probe-record file, and it goes
    through ``RecordPort`` (never ``FsPort.write_text_atomic``), the ONE
    egress-classified port AD-34 requires for a durable record. ``record``
    is a separate parameter from ``fs`` (distinct Protocols, per AD-34's
    "redaction is a port-boundary property") even though ``LocalFs`` is the
    sole implementation of both -- Story 2.6 shipped ``RecordPort`` with no
    real caller yet; this is its first."""
    del context
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    record = record if record is not None else LocalFs()

    slug = args.slug
    adapter_name = args.adapter
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug, "adapter": adapter_name}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-ADP-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)

    try:
        home = _home_path(slug)
    except (RuntimeError, OSError) as exc:
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=f"resolving the loop-home root: {exc}",
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)
    data["home"] = str(home)

    if not fs.is_dir(home):
        findings.append(
            Finding(
                code="MRS-ADP-002",
                severity=Severity.ERROR,
                message=(
                    f"loop home not provisioned: {str(home)!r} is not a directory -- run 'marshal init {slug}' first"
                ),
                path=str(home),
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)

    if not isinstance(adapter_name, str) or not adapter_name.strip():
        findings.append(
            Finding(
                code="MRS-ADP-013",
                severity=Severity.ERROR,
                message=f"--adapter must be a non-blank adapter name, got {adapter_name!r}",
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)

    try:
        probe = harness.adapter_probe(adapter_name, home)
    except HarnessError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-014",
                severity=Severity.ERROR,
                message=f"could not probe adapter {adapter_name!r}: {exc}",
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)

    probe_record = build_probe_record(probe)
    data["probe"] = probe_record

    state_path = _machine_state_dir() / _PROBE_STATE_FILENAME
    # Review finding: this file is shared across EVERY adapter this machine
    # ever probes (`existing[adapter_name] = probe_record`, one growing
    # dict) -- two concurrent `marshal adapters probe` invocations for
    # DIFFERENT adapters would each read the same starting state, each add
    # only their own entry, and whichever process's write landed last would
    # silently discard the other's already-succeeded probe result. Guarded
    # by the SAME injectable `FsPort.acquire_advisory_lock`/
    # `release_advisory_lock` pair Story 4.9 established for the spec
    # promotion marshal Story 139.25 retired (AD-42) -- never a second, raw
    # `fcntl` mechanism.
    try:
        lock = fs.acquire_advisory_lock(state_path, timeout_s=_PROBE_LOCK_TIMEOUT_S)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-ADP-015",
                severity=Severity.ERROR,
                message=(
                    f"cannot acquire the probe-record lock on {str(state_path)!r} "
                    f"within {_PROBE_LOCK_TIMEOUT_S}s -- another probe is plausibly "
                    f"running concurrently; this probe's own observation is not "
                    f"recorded this run: {exc}"
                ),
                path=str(state_path),
            )
        )
        return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)
    try:
        existing = _read_probe_state(fs, state_path, findings)
        existing[adapter_name] = probe_record
        try:
            record.write_redacted_atomic(state_path, to_redacted(existing))
        except FsError as exc:
            findings.append(
                Finding(
                    code="MRS-ADP-015",
                    severity=Severity.ERROR,
                    message=f"writing the machine-scoped probe record {str(state_path)!r}: {exc}",
                    path=str(state_path),
                )
            )
    finally:
        fs.release_advisory_lock(lock)

    return _emit(args, data, findings, command="adapters probe", renderer=_render_text_probe)


# =====================================================================
# ``marshal adapters smoke`` (Story 6.5, FR-44/AD-37).
# =====================================================================


class _SmokeProvisionError(PyforgeError, Exception):
    """Raised by ``_provision_smoke_home`` for any git/filesystem failure
    while provisioning the ephemeral smoke home -- ``run_adapters_smoke``
    converts this to ``MRS-SMOKE-002``.

    Story 14.3, SPEC-pyforge-core CAP-5: gains ``PyforgeError`` as an
    additional base -- ``Exception`` stays in the MRO."""


def _add_smoke_worktree(vcs: VcsPort, repo_root: Path, adapter_name: str) -> tuple[Path, str]:
    """Step ONE of provisioning: mints a FRESH, randomly-suffixed slug and
    creates the git worktree/branch for it. Deliberately split from
    ``_materialize_smoke_scaffold`` below (Story 6.5) -- if THIS raises, no
    worktree/branch was ever created, so ``run_adapters_smoke`` may safely
    return without attempting any teardown; a failure ANYWHERE past this
    point means a worktree now exists and teardown becomes mandatory. Raises
    ``_SmokeProvisionError`` -- ``run_adapters_smoke`` converts it to
    ``MRS-SMOKE-002``."""
    safe_adapter = "".join(ch for ch in adapter_name if ch.isalnum() or ch in "-_")[:40] or "adapter"
    suffix = secrets.token_hex(4)
    # Plain concatenation, not an f-string with two placeholders separated
    # by a bare "-" (AD-23's own `test_ad23_inline_key_format_guard.py`
    # flags that EXACT shape as story-key-shaped formatting -- this is an
    # ephemeral home slug, not a story key, but the guard is a blunt
    # structural pattern match with no semantic awareness).
    slug = "_smoke-" + safe_adapter + "-" + suffix
    if not policy.is_valid_project_slug(slug):
        raise _SmokeProvisionError(f"generated ephemeral smoke slug {slug!r} is not a valid project slug")
    home = _loop_home_root() / slug
    branch = f"loop/{slug}"
    try:
        vcs.add_worktree(repo_root, home, branch, base=local_branch_ref("main"))
    except VcsCommandError as exc:
        # A timeout can leave a REGISTERED, partial worktree/branch behind
        # (see GitVcs.add_worktree's own docstring) -- ordinarily left as-is
        # for an operator to inspect, but an ephemeral smoke home promises
        # to leave NO residue (AD-37), so best-effort clean up any partial
        # state here (review finding) rather than silently leaking it: this
        # function's own contract, that a raise means nothing was created,
        # must hold even on the timeout path.
        _teardown_smoke_home(vcs, repo_root, home, branch)
        raise _SmokeProvisionError(f"cannot provision ephemeral smoke home: {exc}") from exc
    return home, branch


def _materialize_smoke_scaffold(fs: FsPort, home: Path, adapter_name: str) -> None:
    """Step TWO of provisioning, run INSIDE an already-created worktree
    (Story 6.5): the ``.marshal-ephemeral`` sibling marker (AD-37's "a flag
    only this command may set"), a synthetic BMAD scaffold (a real
    ``_bmad-output/implementation-artifacts`` directory -- never a symlink:
    a smoke home is made by ``add_worktree`` alone, never by ``marshal init``,
    so nothing gives it the top-level link ``init`` creates since Story 136.8;
    ``tests/integration/test_init_worktree.py::_seed_bmad_config_and_sprint_status``
    took the same shape before that story), and a rendered
    ``.bmad-loop/policy.toml`` forcing ``[adapter].name`` to
    ``adapter_name`` (the new ``write_policy_toml(..., adapter=...)``
    parameter). Raises ``_SmokeProvisionError`` on any failure -- the
    CALLER is responsible for tearing down the worktree either way (this
    function never does; it never touches ``VcsPort``). Never touches this
    repo's own active-project marker/symlink pair or any real project's
    Tier-3 store."""
    slug = home.name
    try:
        fs.write_text_atomic(home / _SMOKE_MARKER_FILENAME, "ephemeral: true\n")

        impl_dir = home / "_bmad-output" / "implementation-artifacts"
        fs.ensure_dir(impl_dir)
        fs.write_text_atomic(impl_dir / "sprint-status.yaml", _SMOKE_SPRINT_STATUS)
        fs.write_text_atomic(impl_dir / _SMOKE_SPEC_FILENAME, _SMOKE_SPEC_CONTENT)

        planning_dir = home / "_bmad-output" / "planning-artifacts"
        fs.ensure_dir(planning_dir)

        effective, _policy_findings = policy.compose(project_slug=slug, project={}, flags={})
        write_policy_toml(effective, home, adapter=adapter_name)
    except (FsError, HarnessPolicyWriteError) as exc:
        raise _SmokeProvisionError(f"cannot materialize the ephemeral smoke scaffold in {home}: {exc}") from exc


def _teardown_smoke_home(vcs: VcsPort, repo_root: Path, home: Path, branch: str) -> str | None:
    """Unconditional, best-effort force removal (Story 6.5) -- NEVER
    routes through ``cli/init.py::run_teardown``'s refusal machinery (see
    the spec's own Design Notes for why: that machinery protects real,
    promotable work, and an ephemeral home has none by construction,
    AD-37). Returns a joined error message describing what failed, or
    ``None`` on full success. Always attempted for BOTH steps even if the
    first fails, so a worktree-removal failure never masks a genuinely
    orphaned branch."""
    errors: list[str] = []
    try:
        vcs.remove_worktree(repo_root, home, force=True)
    except VcsCommandError as exc:
        errors.append(f"removing worktree {home}: {exc}")
    try:
        vcs.delete_branch(repo_root, branch, force=True)
    except VcsCommandError as exc:
        errors.append(f"deleting branch {branch}: {exc}")
    return "; ".join(errors) if errors else None


def _read_smoke_state(fs: FsPort, path: Path, findings: list[Finding]) -> dict[str, object]:
    """Mirrors ``_read_probe_state``'s own defensive degrade verbatim:
    absent, unreadable, or malformed (not a JSON object) all read as an
    empty collection -- this run's own fresh smoke entry still merges
    into it and writes normally. Malformed registers ``MRS-SMOKE-007``
    (mirrors ``MRS-ADP-016``); genuinely absent is silent."""
    try:
        text = fs.read_text(path)
    except FsError:
        return {}
    if text is None:
        return {}
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError:
        findings.append(
            Finding(
                code="MRS-SMOKE-007",
                severity=Severity.WARN,
                message=(
                    f"machine-scoped smoke record {str(path)!r} is not valid JSON -- "
                    "treating as empty; this smoke's own entry still writes"
                ),
                path=str(path),
            )
        )
        return {}
    if not isinstance(parsed, dict):
        findings.append(
            Finding(
                code="MRS-SMOKE-007",
                severity=Severity.WARN,
                message=(
                    f"machine-scoped smoke record {str(path)!r} is not a JSON object -- "
                    "treating as empty; this smoke's own entry still writes"
                ),
                path=str(path),
            )
        )
        return {}
    return parsed


def run_adapters_smoke(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    harness: HarnessPort | None = None,
    vcs: VcsPort | None = None,
    record: RecordPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    """``marshal adapters smoke`` (Story 6.5, FR-44/AD-37): drives a
    canonical, adapter-agnostic smoke story through the full spec read ->
    change -> verify -> commit lifecycle against ``--adapter``, inside a
    fresh ``ephemeral: true`` loop home this command provisions and
    unconditionally tears down before returning -- never via ``cli/init.py::
    run_teardown``'s refusal machinery (AD-29's own promotion-reachability
    predicate does not apply here, AD-37). Reports ``pass``/``fail``/
    ``unavailable`` with the failing stage named; ``unavailable`` registers
    NO finding and exits 0 (mirrors ``adapters probe``'s own AD-31
    "read-only reporting surface" tier). Takes NO project slug, unlike
    ``sync``/``conform``/``probe`` -- this is a machine-and-adapter fact,
    independent of any one project."""
    del context
    fs = fs if fs is not None else LocalFs()
    harness = harness if harness is not None else resolve_loop_runner()
    vcs = vcs if vcs is not None else GitVcs()
    record = record if record is not None else LocalFs()

    adapter_name = args.adapter
    timeout_s = float(getattr(args, "timeout_seconds", _SMOKE_DEFAULT_TIMEOUT_S))
    findings: list[Finding] = []
    data: dict[str, object] = {"adapter": adapter_name}

    if not isinstance(adapter_name, str) or not adapter_name.strip():
        findings.append(
            Finding(
                code="MRS-SMOKE-005",
                severity=Severity.ERROR,
                message=f"--adapter must be a non-blank adapter name, got {adapter_name!r}",
            )
        )
        return _emit(args, data, findings, command="adapters smoke", renderer=_render_text_smoke)

    try:
        repo_root = vcs.repo_common_root(Path.cwd())
    except (OSError, VcsCommandError) as exc:
        findings.append(
            Finding(
                code="MRS-SMOKE-002",
                severity=Severity.ERROR,
                message=f"resolving the repo root: {exc}",
            )
        )
        return _emit(args, data, findings, command="adapters smoke", renderer=_render_text_smoke)

    try:
        home, branch = _add_smoke_worktree(vcs, repo_root, adapter_name)
    except _SmokeProvisionError as exc:
        # No worktree/branch was ever created -- safe to return without any
        # teardown attempt (there is nothing to remove).
        findings.append(Finding(code="MRS-SMOKE-002", severity=Severity.ERROR, message=str(exc)))
        return _emit(args, data, findings, command="adapters smoke", renderer=_render_text_smoke)

    data["home"] = str(home)
    # From HERE on, a worktree/branch genuinely exists -- every exit path
    # below MUST attempt teardown (the `finally` below), including a
    # scaffold-materialization failure that happens after the worktree was
    # already created (review finding, self-caught: an earlier version of
    # this function called scaffold materialization INSIDE the same
    # try/except that produced `_SmokeProvisionError` above, so a failure
    # there returned before ever reaching this `finally` -- leaking the
    # worktree/branch as residue, directly contradicting the AC's "leaves
    # no residue afterwards").
    try:
        try:
            _materialize_smoke_scaffold(fs, home, adapter_name)
        except _SmokeProvisionError as exc:
            findings.append(Finding(code="MRS-SMOKE-002", severity=Severity.ERROR, message=str(exc)))
            smoke_result = None
        else:
            # Retried once (review finding: a single transient read failure
            # here used to permanently disable the commit-advancement check
            # for the rest of this run, misreporting a genuine PASS as FAIL
            # -- `pre_sha` staying `None` makes `commit_made` unconditionally
            # `False` below regardless of what the harness actually did).
            pre_sha: str | None = None
            pre_sha_exc: VcsCommandError | None = None
            for _attempt in range(2):
                try:
                    pre_sha = vcs.worktree_head_sha(home)
                    pre_sha_exc = None
                    break
                except VcsCommandError as exc:
                    pre_sha_exc = exc
            if pre_sha_exc is not None:
                findings.append(
                    Finding(
                        code="MRS-SMOKE-002",
                        severity=Severity.WARN,
                        message=(
                            f"cannot read the ephemeral home's pre-run HEAD sha: {pre_sha_exc} -- "
                            "the commit-advancement check below degrades accordingly"
                        ),
                        path=str(home),
                    )
                )

            log_path = home / "smoke.log"
            smoke_result = None
            try:
                smoke_result = harness.run_smoke(
                    home,
                    adapter_name=adapter_name,
                    story=_SMOKE_STORY_KEY,
                    timeout_s=timeout_s,
                    log_path=log_path,
                )
            except HarnessError as exc:
                findings.append(
                    Finding(
                        code="MRS-SMOKE-001",
                        severity=Severity.ERROR,
                        message=(f"could not drive the conformance smoke against adapter {adapter_name!r}: {exc}"),
                    )
                )

        if smoke_result is not None:
            file_changed = False
            if smoke_result.binary_present:
                target_text = fs.read_text(home / _SMOKE_TARGET_FILENAME)
                file_changed = target_text is not None and _SMOKE_MARKER_LINE in target_text

            commit_made = False
            if smoke_result.binary_present and pre_sha is not None:
                try:
                    post_sha = vcs.worktree_head_sha(home)
                except VcsCommandError:
                    post_sha = None
                commit_made = post_sha is not None and post_sha != pre_sha

            report = evaluate_smoke(
                SmokeFacts(
                    binary_present=smoke_result.binary_present,
                    launched=smoke_result.launched,
                    timed_out=smoke_result.timed_out,
                    returncode=smoke_result.returncode,
                    file_changed=file_changed,
                    commit_made=commit_made,
                )
            )
            # Story 6.6 (FR-45): captured HERE, never reconstructed later --
            # the bmad-loop version and the instant this smoke ran are only
            # ever truthfully known at smoke time (see this story's own spec
            # Design Notes).
            smoke_record = build_smoke_record(
                adapter_name,
                report,
                binary=smoke_result.binary,
                binary_present=smoke_result.binary_present,
                harness_version=harness.harness_version(),
                recorded_at=_now_utc().isoformat(),
            )
            data["smoke"] = smoke_record

            if report.status == STATUS_SMOKE_FAIL:
                findings.append(
                    Finding(
                        code="MRS-SMOKE-003",
                        severity=Severity.ERROR,
                        message=(
                            f"conformance smoke against adapter {adapter_name!r} failed "
                            f"at stage {report.failing_stage!r}: {report.detail}"
                        ),
                    )
                )

            # --- machine-scoped write (AD-37), advisory-locked (mirrors probe) --
            state_path = _machine_state_dir() / _SMOKE_STATE_FILENAME
            try:
                lock = fs.acquire_advisory_lock(state_path, timeout_s=_SMOKE_LOCK_TIMEOUT_S)
            except FsError as exc:
                findings.append(
                    Finding(
                        code="MRS-SMOKE-006",
                        severity=Severity.ERROR,
                        message=(
                            f"cannot acquire the smoke-record lock on {str(state_path)!r} "
                            f"within {_SMOKE_LOCK_TIMEOUT_S}s -- another smoke run is "
                            f"plausibly running concurrently; this smoke's own "
                            f"observation is not recorded this run: {exc}"
                        ),
                        path=str(state_path),
                    )
                )
            else:
                try:
                    existing = _read_smoke_state(fs, state_path, findings)
                    existing[adapter_name] = smoke_record
                    try:
                        record.write_redacted_atomic(state_path, to_redacted(existing))
                    except FsError as exc:
                        findings.append(
                            Finding(
                                code="MRS-SMOKE-006",
                                severity=Severity.ERROR,
                                message=(f"writing the machine-scoped smoke record {str(state_path)!r}: {exc}"),
                                path=str(state_path),
                            )
                        )
                finally:
                    fs.release_advisory_lock(lock)
    finally:
        teardown_error = _teardown_smoke_home(vcs, repo_root, home, branch)
        if teardown_error is not None:
            findings.append(
                Finding(
                    code="MRS-SMOKE-004",
                    severity=Severity.WARN,
                    message=f"tearing down the ephemeral smoke home: {teardown_error}",
                    path=str(home),
                )
            )

    return _emit(args, data, findings, command="adapters smoke", renderer=_render_text_smoke)


# =====================================================================
# ``marshal adapters matrix`` (Story 6.6, FR-45/SM-6/AD-31/AD-37).
# =====================================================================


def run_adapters_matrix(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    """``marshal adapters matrix`` (Story 6.6, FR-45/SM-6/AD-31/AD-37):
    accumulates the two EXISTING machine-scoped observations
    (``adapter-probes.json``/``adapter-smoke.json``) into the ONE tracked,
    per-host portability claim (AD-37's F-7 amendment) -- never a second
    machine-scoped write, never a loop-home dependency (unlike ``sync``/
    ``conform``/``probe``)."""
    del context
    fs = fs if fs is not None else LocalFs()

    slug = args.slug
    stale_after_days = int(getattr(args, "stale_after_days", _MATRIX_STALE_AFTER_DAYS_DEFAULT))
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-ADP-001",
                severity=Severity.ERROR,
                message=(
                    f"malformed project slug {slug!r} -- must be one safe "
                    "path segment (letters, digits, '.', '_', '-'; not '.' "
                    "or '..'; at most 255 characters)"
                ),
            )
        )
        return _emit(args, data, findings, command="adapters matrix", renderer=_render_text_matrix)

    # `_read_probe_state`/`_read_smoke_state` register `MRS-ADP-016`/
    # `MRS-SMOKE-007` for a malformed file -- this command reports the SAME
    # underlying fact under its own area's code instead (mirrors
    # `MRS-DEPLOY-003`'s own "same fact, this caller's own code" precedent)
    # rather than leaking a sibling command's own finding code into this
    # envelope.
    raw_findings: list[Finding] = []
    probe_state = _read_probe_state(fs, _machine_state_dir() / _PROBE_STATE_FILENAME, raw_findings)
    smoke_state = _read_smoke_state(fs, _machine_state_dir() / _SMOKE_STATE_FILENAME, raw_findings)
    for raw_finding in raw_findings:
        if raw_finding.code in ("MRS-ADP-016", "MRS-SMOKE-007"):
            findings.append(
                Finding(
                    code="MRS-MATRIX-001",
                    severity=Severity.WARN,
                    message=raw_finding.message,
                    path=raw_finding.path,
                )
            )
        else:
            findings.append(raw_finding)

    now = _now_utc()
    hostname = platform.node()
    adapters = sorted(set(probe_state) | set(smoke_state))
    rows: list[MatrixRow] = [
        build_matrix_row(
            adapter,
            smoke_record=smoke_state.get(adapter) if isinstance(smoke_state.get(adapter), dict) else None,
            probe_record=probe_state.get(adapter) if isinstance(probe_state.get(adapter), dict) else None,
            now=now,
            stale_after_days=stale_after_days,
        )
        for adapter in adapters
    ]
    data["hostname"] = hostname
    data["rows"] = [
        {
            "adapter": row.adapter,
            "status": row.status,
            "adapter_version": row.adapter_version,
            "harness_version": row.harness_version,
            "date": row.date,
            "failing_stage": row.failing_stage,
            "stale": row.stale,
        }
        for row in rows
    ]

    generated_at = now.isoformat()
    markdown = render_matrix_markdown(rows, hostname=hostname, generated_at=generated_at)

    try:
        initiative = planning_store.initiative_dir(repo_root(), slug)
    except planning_store.PlanningStoreError as exc:
        # The slug names no station, so there is no initiative folder to write in.
        findings.append(
            Finding(
                code="MRS-MATRIX-002",
                severity=Severity.ERROR,
                message=(
                    f"cannot write the tracked conformance matrix: {exc} -- "
                    "the computed rows are still reported in data.rows"
                ),
            )
        )
        return _emit(args, data, findings, command="adapters matrix", renderer=_render_text_matrix)
    matrix_path = initiative / "conformance" / "matrix" / f"{hostname}.md"
    data["path"] = str(matrix_path)
    try:
        fs.ensure_dir(matrix_path.parent)
        fs.write_text_atomic(matrix_path, markdown)
    except FsError as exc:
        findings.append(
            Finding(
                code="MRS-MATRIX-002",
                severity=Severity.ERROR,
                message=(
                    f"cannot write the tracked conformance matrix {str(matrix_path)!r}: {exc} -- "
                    "the computed rows are still reported in data.rows"
                ),
                path=str(matrix_path),
            )
        )

    return _emit(args, data, findings, command="adapters matrix", renderer=_render_text_matrix)


# =====================================================================
# ``marshal adapters models`` (Story 84.1, FR-232 / CAP-285).
# =====================================================================


def _render_text_models(data: dict[str, object], findings: tuple[Finding, ...]) -> str:
    report = data.get("report")
    lines: list[str] = []
    if isinstance(report, str):
        lines.append(report)
    other_findings = tuple(f for f in findings if f.code != "MRS-MDL-001")
    if other_findings:
        lines.append("")
        lines.append("findings:")
        for finding in other_findings:
            lines.append(f"  {finding.code} [{finding.severity.value}] {finding.message}")
    return "\n".join(lines) if lines else ""


def _scan_text_for_profile_secrets(text: str, profiles: Mapping[str, object]) -> None:
    for profile in profiles.values():
        source = getattr(profile, "model_list", None)
        if source is None or not source.credential_env:
            continue
        secret = os.environ.get(source.credential_env, "")
        if secret:
            ensure_no_secret_in_text(text, secret)


def _overlay_rejected(overlay_path: Path, overlay_errors: Sequence[str]) -> bool:
    """True when ``load_profiles`` recorded ``overlay_path`` as ignored."""
    prefix = f"overlay profile {overlay_path} "
    return any(err.startswith(prefix) for err in overlay_errors)


def _declared_policy_paths(root: Path) -> list[Path]:
    """Every station policy under ``root`` that exists, sorted: one per initiative of the planning store, where
    ``dispatch_verify.dispatch_policy_path`` finds it (marshal Story 139.17, by Story 139.2's rule), and one per
    other project folder under ``_bmad-output/projects/``, which that rule keeps where it was. No path of this
    module's own: the one rule says where a station's policy lives."""
    names = list(planning_store.initiatives())
    projects_root = root / "_bmad-output" / "projects"
    if projects_root.is_dir():
        names.extend(entry.name for entry in projects_root.iterdir() if entry.is_dir())
    return sorted({path for path in (dispatch_policy_path(name, root) for name in names) if path.is_file()})


def _gather_declared_model_refs(
    root: Path,
    profiles: Mapping[str, HarnessProfile],
    *,
    overlay_errors: Sequence[str] = (),
) -> list:
    from ..core.model_list_refresh import DeclaredModelRef

    refs: list[DeclaredModelRef] = []
    for policy_path in _declared_policy_paths(root):
        try:
            policy_data = tomllib.loads(policy_path.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError:
            continue
        tier_map = policy_data.get("model_tier_map")
        if not isinstance(tier_map, Mapping):
            continue
        pref = policy_data.get("harness_preference")
        default_harness: str | None = None
        if isinstance(pref, list) and pref and isinstance(pref[0], str):
            default_harness = pref[0]
        rel_policy = str(policy_path.relative_to(root.resolve()))
        refs.extend(
            collect_tier_map_refs(
                policy_path=rel_policy,
                tier_map=tier_map,
                default_harness=default_harness,
            )
        )
    marshal_policy = dispatch_policy_path("pyforge-marshal", root)
    if marshal_policy.is_file():
        try:
            policy_data = tomllib.loads(marshal_policy.read_text(encoding="utf-8"))
            catalog = policy_data.get("model_cost_catalog")
            catalog_path = str(marshal_policy.relative_to(root.resolve()))
            for name, prof in profiles.items():
                source = prof.model_list
                provider = source.catalog_provider if source is not None else ""
                if provider and catalog is not None:
                    refs.extend(
                        collect_catalog_refs(
                            catalog=catalog,
                            catalog_path=catalog_path,
                            provider=provider,
                            harness=name,
                        )
                    )
        except OSError, tomllib.TOMLDecodeError:
            pass
    for name, profile in profiles.items():
        if not hasattr(profile, "model_map"):
            continue
        # An overlay replaces the whole profile, model_map included -- but only
        # when it loaded; a rejected overlay leaves the packaged map in force
        # (Story 84.2).
        overlay_path = root / OVERLAY_RELPATH / f"{name}.toml"
        if overlay_path.is_file() and not _overlay_rejected(overlay_path, overlay_errors):
            profile_path = str(overlay_path.relative_to(root))
        else:
            profile_path = f"src/shared/packages/pyforge-marshal/src/pyforge/marshal/data/harness_profiles/{name}.toml"
        refs.extend(
            collect_profile_map_refs(
                harness=name,
                profile_path=profile_path,
                model_map=dict(profile.model_map),
            )
        )
    return refs


def _snapshot_day_from_path(path: Path) -> date | None:
    stem = path.stem
    if not stem.startswith("model-list-"):
        return None
    day_str = stem.removeprefix("model-list-")
    try:
        return date.fromisoformat(day_str)
    except ValueError:
        return None


def _load_snapshot_history(
    snapshot_dir: Path,
    *,
    before: date,
) -> list[tuple[date, dict[str, frozenset[str]], dict[str, HarnessListStatus]]]:
    if not snapshot_dir.is_dir():
        return []
    dated: list[tuple[date, Path]] = []
    for path in snapshot_dir.glob("model-list-*.json"):
        day = _snapshot_day_from_path(path)
        if day is not None and day < before:
            dated.append((day, path))
    dated.sort(key=lambda item: item[0])
    history: list[tuple[date, dict[str, frozenset[str]], dict[str, HarnessListStatus]]] = []
    for day, path in dated:
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except OSError, json.JSONDecodeError, ValueError:
            continue
        if not isinstance(raw, dict):
            continue
        try:
            _snap_date, ids_map, status_map = parse_snapshot_payload(raw)
        except ValueError:
            continue
        history.append((day, ids_map, status_map))
    return history


def run_adapters_models(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    fetch: ModelListFetchPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    """``marshal adapters models`` (Story 84.1, CAP-285): operator-run refresh.

    ``fetch`` is the injected command/HTTP port (AD-20); the live adapter is
    built only when the caller passes none (Story 84.2).
    """
    del context
    fs = fs if fs is not None else LocalFs()
    slug = args.slug
    findings: list[Finding] = []
    data: dict[str, object] = {"slug": slug}

    if not policy.is_valid_project_slug(slug):
        findings.append(
            Finding(
                code="MRS-ADP-001",
                severity=Severity.ERROR,
                message=f"malformed project slug {slug!r}",
            )
        )
        return _emit(args, data, findings, command="adapters models", renderer=_render_text_models)

    root = repo_root()
    profiles, overlay_errors = load_profiles(root)
    for err in overlay_errors:
        findings.append(Finding(code="MRS-DISP-028", severity=Severity.WARN, message=err))

    fetcher = fetch if fetch is not None else LiveModelListFetch(repo_root=str(root))
    harness_results: dict[str, HarnessListResult] = {}
    harness_ids: dict[str, frozenset[str]] = {}
    aliases_by_harness: dict[str, frozenset[str]] = {}
    catalog_provider_by_harness: dict[str, str] = {}

    for name, profile in sorted(profiles.items()):
        try:
            result = fetch_live_ids_for_profile(profile, fetcher)
        except OSError, ValueError, TimeoutError, http.client.HTTPException:
            result = HarnessListResult(
                harness=name,
                status="unavailable",
                live_ids=frozenset(),
                reason="fetch failed",
            )
        harness_results[name] = result
        harness_ids[name] = result.live_ids
        source = profile.model_list
        aliases_by_harness[name] = frozenset(source.aliases) if source is not None else frozenset()
        if source is not None and source.catalog_provider:
            catalog_provider_by_harness[name] = source.catalog_provider

    declared = _gather_declared_model_refs(root, profiles, overlay_errors=overlay_errors)
    not_listed = find_not_listed(declared, harness_results, aliases_by_harness)
    for item in not_listed:
        findings.append(
            Finding(
                code="MRS-MDL-001",
                severity=Severity.WARN,
                message=(
                    f"model {item.model_id!r} for harness {item.harness!r} not in live list "
                    f"(declared in {item.source_file} key {item.source_key})"
                ),
            )
        )

    marshal_policy = dispatch_policy_path("pyforge-marshal", root)
    unchecked: frozenset[str] = frozenset()
    if marshal_policy.is_file():
        try:
            policy_data = tomllib.loads(marshal_policy.read_text(encoding="utf-8"))
            catalog = policy_data.get("model_cost_catalog")
            named = providers_named_by_profiles(catalog_provider_by_harness)
            unchecked = unchecked_catalog_providers(catalog, named)
        except OSError, tomllib.TOMLDecodeError:
            pass

    unavailable_harnesses = [name for name, r in harness_results.items() if r.status == "unavailable"]
    if unavailable_harnesses:
        findings.append(
            Finding(
                code="MRS-MDL-002",
                severity=Severity.WARN,
                message="harness model list unavailable: " + ", ".join(sorted(unavailable_harnesses)),
            )
        )
    if unchecked:
        findings.append(
            Finding(
                code="MRS-MDL-003",
                severity=Severity.WARN,
                message="unchecked catalog providers: " + ", ".join(sorted(unchecked)),
            )
        )
    data["unchecked_providers"] = sorted(unchecked)

    today = date.today()
    snapshot_dir: Path | None = None
    try:
        snapshot_dir = planning_store.initiative_dir(root, slug) / "model-lists"
    except planning_store.PlanningStoreError as exc:
        # The slug names no station, so there is no initiative folder: no snapshot to compare with, none to write.
        if args.write:
            findings.append(
                Finding(
                    code="MRS-MDL-004",
                    severity=Severity.ERROR,
                    message=f"cannot write the model-list snapshot: {exc}",
                )
            )
    history = _load_snapshot_history(snapshot_dir, before=today) if snapshot_dir is not None else []
    snapshot_diff = None
    prior_ok_ids = accumulate_last_ok_ids(history)
    if prior_ok_ids:
        comparable = frozenset(name for name, result in harness_results.items() if result.status == "ok")
        comparable &= frozenset(prior_ok_ids.keys())
        snapshot_diff = diff_harness_ids(prior_ok_ids, harness_ids, comparable_harnesses=comparable)

    report = render_report_text(
        not_listed=not_listed,
        harness_results=harness_results,
        unchecked_providers=unchecked,
        snapshot_diff=snapshot_diff,
    )
    data["report"] = report
    data["harness_results"] = {
        name: {"status": r.status, "count": len(r.live_ids), "reason": r.reason} for name, r in harness_results.items()
    }

    def _scan_output(text: str) -> None:
        _scan_text_for_profile_secrets(text, profiles)

    if args.write and snapshot_dir is not None:
        write_ids = dict(harness_ids)
        write_status: dict[str, HarnessListStatus] = {name: r.status for name, r in harness_results.items()}
        last_ok = last_ok_blocks(history)
        same_day_path = snapshot_dir / snapshot_filename_for_date(today)
        same_day_harnesses: Mapping[str, object] | None = None
        if same_day_path.is_file():
            try:
                same_raw = json.loads(same_day_path.read_text(encoding="utf-8"))
                if isinstance(same_raw, dict):
                    harness_block = same_raw.get("harnesses")
                    if isinstance(harness_block, Mapping):
                        same_day_harnesses = harness_block
            except OSError, json.JSONDecodeError, ValueError:
                pass
        write_ids, write_status, carried = merge_snapshot_blocks_for_write(
            harness_ids=write_ids,
            harness_status=write_status,
            same_day_existing=same_day_harnesses,
            last_ok=last_ok,
        )
        payload = build_snapshot_payload(
            snapshot_date=today.isoformat(),
            harness_ids=write_ids,
            harness_status=write_status,
            carried=carried,
        )
        snapshot_text = json.dumps(payload, indent=2, sort_keys=True)
        _scan_text_for_profile_secrets(snapshot_text, profiles)
        out_path = snapshot_dir / snapshot_filename_for_date(today)
        fs.ensure_dir(snapshot_dir)
        fs.write_text_atomic(out_path, snapshot_text + "\n")
        data["snapshot_path"] = str(out_path.relative_to(root))

    return _emit(
        args,
        data,
        findings,
        command="adapters models",
        renderer=_render_text_models,
        scan_output=_scan_output,
    )


# =====================================================================
# ``marshal adapters entry-files`` (Story 6.7, FR-46/C-3/AD-11).
# =====================================================================


def run_adapters_entry_files(
    args: argparse.Namespace,
    *,
    fs: FsPort | None = None,
    context: MarshalContext | None = None,
) -> int:
    """``marshal adapters entry-files`` (Story 6.7, FR-46/C-3/AD-11):
    read-only cross-tool entry-file family drift detection -- reports
    presence and mutual consistency, never edits any family member (a
    shared repo-level file whose ownership between stations is unsettled)."""
    del context
    fs = fs if fs is not None else LocalFs()

    findings: list[Finding] = []
    data: dict[str, object] = {}

    root = repo_root()
    states: dict[str, EntryFileState] = {}
    for path in ENTRY_FILE_FAMILY:
        # `FsPort.read_text` raises `FsError` for a real read failure (a
        # permission error, or `path` naming a directory) -- distinct from
        # its `None` "does not exist" return. Self-review finding: an
        # unguarded call here would crash this whole detect-only command on
        # an unreadable ancestor directory, the identical class of failure
        # `gather_conformance_findings`'s own docstring already documents
        # (Blind Hunter, Story 6.3) -- degrades to the SAME "absent" shape
        # a genuinely missing file already reports, rather than crashing.
        try:
            text = fs.read_text(root / path)
        except FsError:
            text = None
        mentions_hub: bool | None
        if path == ENTRY_FILE_FAMILY[0]:
            mentions_hub = None
        elif text is None:
            mentions_hub = None
        else:
            mentions_hub = ENTRY_FILE_FAMILY[0] in text
        states[path] = EntryFileState(path=path, exists=text is not None, mentions_hub=mentions_hub)

    divergences = evaluate_entry_file_family(states)
    data["divergences"] = [
        {
            "path": divergence.path,
            "detail": divergence.detail,
            "affected_tools": list(divergence.affected_tools),
            "cross_contaminating": divergence.cross_contaminating,
        }
        for divergence in divergences
    ]

    if divergences:
        summary = "; ".join(f"{d.path} ({d.detail})" for d in divergences)
        findings.append(
            Finding(
                code="MRS-ENTRY-001",
                severity=Severity.WARN,
                message=(f"entry-file family drift detected for {len(divergences)} member(s): {summary}"),
            )
        )

    return _emit(args, data, findings, command="adapters entry-files", renderer=_render_text_entry_files)
