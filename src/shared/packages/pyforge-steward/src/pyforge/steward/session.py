"""``steward session check`` — one verdict for session preconditions (Epic 63, Story 63.4).

A session begins on any harness (Claude Code, Cursor, GitHub Copilot cloud agent, a
`marshal factory dispatch` launch, ...) — local or cloud. This module composes eight
findings that answer "is this session ready to do planning-chain work?" as data, not
prose:

1. pixi is present and ``pyforge-guild`` is materialized at the frozen lock.
2. bmad-method sits at the pinned version — the verdict of ``pixi run -e pyforge-guild
   bmad-drift-check`` (run frozen), through the subprocess ``upgrade.py`` already runs; never
   re-implemented.
3. the token-economy kit — reuses marshal's own ``seed check --json`` verdict.
4. ``gh`` is authenticated and has API budget left — this probe must NEVER fail
   open (see ``feedback_unauthenticated_github_probes_fail_open`` in team memory).
5. the codegraph structure-graph index is present — the same ``seed check --json``
   call that answers (3) also answers this.
6. the Tier-3 sprint-status feed exists for the active project, if any.
7. scribe recall is reachable — reported, never gates the exit code (AC #8).
8. the git hooks (pre-commit, commit-msg, pre-push) are installed — ``steward init``'s own probe
   (Story 155.3): a cloud session's fresh clone has none until its bootstrap runs ``steward setup``.

Findings (2), (3) and (5) delegate to another station's already-published verdict
rather than re-deriving pin/kit logic (Design Notes). New code is confined to the
three probes nothing already exposes: gh, the Tier-3 feed, and scribe reachability.

``session.py`` is a peer of ``bootstrap.py``, not an extension of it — mirrors its
``ValidateFastStep`` / ``validate_fast_steps`` / ``format_validate_fast_report`` /
``ValidateFastDuty`` shape (AD-8: a duty never calls ``sys.exit``).
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any

from .bootstrap import _REMEDIES, _missing_remedy, prereq_remedies, repo_root
from .interfaces import DutyResult

if TYPE_CHECKING:
    from collections.abc import Sequence

    from .upgrade import CommandRunner

_DEFAULT_PIXI_ENV = "pyforge-guild"
_GUILD_ENV_RELATIVE_PATH = Path(".pixi/envs") / _DEFAULT_PIXI_ENV
_ACTIVE_PROJECT_MARKER_RELATIVE_PATH = Path("_bmad/custom/.active-project")
_SEED_CHECK_ARGV = ("pixi", "run", "--frozen", "-e", _DEFAULT_PIXI_ENV, "marshal", "seed", "check", "--json")
_SEED_CHECK_AS_IS_ARGV = ("pixi", "run", "--as-is", "-e", _DEFAULT_PIXI_ENV, "marshal", "seed", "check", "--json")
_SEED_CHECK_TIMEOUT_S = 60.0
#: Finding (2)'s drift task gets the timeout ``upgrade.py``'s default runner gave it.
_DRIFT_CHECK_TIMEOUT_S = 60.0
_GH_TIMEOUT_S = 20.0
_TIER3_FEED_REMEDY = "cp planning-artifacts/sprint-status-ledger.yaml implementation-artifacts/sprint-status.yaml"


@dataclass(frozen=True)
class SessionFinding:
    """One session-precondition finding — evidence, not prose."""

    name: str
    ok: bool
    detail: str
    remedy: str | None = None

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "ok": self.ok,
            "detail": self.detail,
            "remedy": self.remedy,
        }


def _install_remedy(name: str, root: Path | None) -> str:
    """A missing tool's remedy: its desktop data row's, the one ``steward init`` and ``validate-fast`` print (the code
    table only when no data file loads under ``root``), so every surface prints one remedy per tool (Story 135.1)."""
    return _missing_remedy(name, prereq_remedies(root) if root is not None else _REMEDIES)


def _pixi_guild_finding(root: Path) -> SessionFinding:
    """Finding (1): pixi present + pyforge-guild materialized at the frozen lock."""
    if shutil.which("pixi") is None:
        return SessionFinding(
            name="pixi-guild",
            ok=False,
            detail="pixi is not on PATH",
            remedy=_install_remedy("pixi", root),
        )
    env_dir = root / _GUILD_ENV_RELATIVE_PATH
    if not env_dir.is_dir():
        return SessionFinding(
            name="pixi-guild",
            ok=False,
            detail=f"{env_dir} is not materialized",
            remedy=f"pixi install --frozen -e {_DEFAULT_PIXI_ENV}",
        )
    return SessionFinding(name="pixi-guild", ok=True, detail=f"{env_dir} is materialized")


def _run_drift_check(argv: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """Finding (2)'s default runner: the drift task, run frozen, and never raising.

    ``pixi run --frozen`` does not hand ``--frozen`` to a child pixi, so the nested run sets
    ``PIXI_FROZEN`` (pixi's environment form of the flag) rather than re-solving, or rewriting,
    a lock that disagrees with ``pixi.toml`` under a session-start check; the seed check's argv
    above is frozen for the same reason. A launch error reads as exit 2, the task's own
    could-not-run code, and a timeout as 124, so the detail names the drift check and not a
    doctor import this finding no longer makes (Story 123.3, review round 1).
    """
    try:
        return subprocess.run(
            list(argv),
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=_DRIFT_CHECK_TIMEOUT_S,
            env={**os.environ, "PIXI_FROZEN": "true"},
            check=False,
        )
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(
            list(argv), 124, stdout="", stderr=f"timeout after {_DRIFT_CHECK_TIMEOUT_S:g}s"
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return subprocess.CompletedProcess(list(argv), 2, stdout="", stderr=f"could not launch: {exc}")


def _bmad_method_finding(root: Path, runner: CommandRunner | None = None) -> SessionFinding:
    """Finding (2): bmad-method at the pinned version — ``bmad-drift-check``'s verdict, everywhere.

    Always the exact subprocess ``upgrade.py::run_bmad_drift_integrity`` runs when
    ``pyforge.doctor`` is not importable (exit 0 pass, 1 findings, 2 could not run), through
    ``_run_drift_check`` unless a ``runner`` is given (the test seam). The in-process doctor read
    it replaces could not fail where doctor was importable: a guard that could not fire (operator
    ruling 2026-11-10, Story 123.3).
    """
    from .upgrade import _run_bmad_drift_task

    result = _run_bmad_drift_task(root, runner or _run_drift_check)
    return SessionFinding(
        name="bmad-method",
        ok=result.ok,
        detail=result.detail,
        remedy=None if result.ok else f"pixi run -e {_DEFAULT_PIXI_ENV} bmad-drift-check",
    )


def _run_seed_check(root: Path) -> subprocess.CompletedProcess[str]:
    """Shells ``marshal seed check --json`` inside the Guild env. May raise OSError/TimeoutExpired."""
    return subprocess.run(
        list(_SEED_CHECK_ARGV),
        cwd=str(root),
        capture_output=True,
        text=True,
        timeout=_SEED_CHECK_TIMEOUT_S,
    )


def _seed_check_kit(payload: object) -> tuple[list[Any] | None, str]:
    """The ``kit`` array from ``marshal seed check --json``, or why there is none.

    Every ``marshal seed`` verb wraps its report in the schema-stable ``{verb, ok, result}``
    envelope, and a failed verb answers ``{verb, ok: false, error}`` instead (marshal's
    ``cli/seed.py``, Story 12.5 / FR-123). So ``kit`` sits under ``result``, never at the top
    level: reading it there made every real run look unparseable (Story 73.1, CAP-162). The
    seed check's exit code is never read here; it exits 1 whenever its own report fails,
    whatever the kit says.
    """
    if not isinstance(payload, dict):
        return None, f"returned no kit report: the document is a JSON {type(payload).__name__}, not an object"
    if payload.get("ok") is False:
        error = payload.get("error")
        if not isinstance(error, dict):
            return None, "reported a seed error with no detail"
        kind = error.get("type") or "SeedError"
        message = error.get("message") or "no message"
        return None, f"reported a seed error: {kind}: {message}"
    envelope_result = payload.get("result")
    kit = envelope_result.get("kit") if isinstance(envelope_result, dict) else None
    if not isinstance(kit, list):
        found = ", ".join(sorted(payload)) or "none"
        if isinstance(envelope_result, dict):
            found += f"; result keys: {', '.join(sorted(envelope_result)) or 'none'}"
        return None, f"returned no kit report (keys found: {found})"
    return kit, ""


#: Kit statuses that raise no finding. Marshal's kit contract makes ``ok`` and
#: ``layer-off`` its two silent outcomes (``seed/detect/kit.py``: ``KitStatus``'s "two
#: silent outcomes"; a layer read as off is "declared-off, not missing"), and findings (3)
#: and (5) reuse that verdict rather than re-derive it. Any other status -- ``missing``,
#: ``stale``, ``instrument-unavailable``, one this module does not know, or a value that
#: is not a string -- is non-ok (Story 81.1, spec-pyforge-steward CAP-162 amended 2026-10-01).
_SILENT_KIT_STATUSES = frozenset({"ok", "layer-off"})


def _kit_status_is_silent(item: dict[str, Any]) -> bool:
    """Whether a kit entry's status is one of marshal's silent outcomes; fails closed."""
    status = item.get("status")
    return isinstance(status, str) and status in _SILENT_KIT_STATUSES


def _run_seed_check_as_is(root: Path) -> subprocess.CompletedProcess[str]:
    """The same seed check with ``--as-is``: it never installs the Guild env (``steward init``, Story 135.1)."""
    return subprocess.run(
        list(_SEED_CHECK_AS_IS_ARGV),
        cwd=str(root),
        capture_output=True,
        text=True,
        timeout=_SEED_CHECK_TIMEOUT_S,
    )


def _seed_kit_findings(root: Path, *, as_is: bool = False) -> tuple[SessionFinding, SessionFinding]:
    """Findings (3) token-kit and (5) codegraph-index — ONE ``marshal seed check --json`` call.

    Any ``kit`` entry whose status is not silent (``_SILENT_KIT_STATUSES``) surfaces as a
    non-ok token-kit finding naming it; a ``layer-off`` entry is reported in the detail
    but never fails the finding (Story 81.1). The same call's ``codegraph-index`` entry
    drives the codegraph-index finding by the same rule. ``as_is`` runs the seed check with
    ``pixi run --as-is``, which never installs: ``steward init`` asks for it (Story 135.1).
    """
    kit_remedy = f"pixi run -e {_DEFAULT_PIXI_ENV} marshal seed kit --apply"
    argv = _SEED_CHECK_AS_IS_ARGV if as_is else _SEED_CHECK_ARGV
    try:
        result = _run_seed_check_as_is(root) if as_is else _run_seed_check(root)
    except (OSError, subprocess.TimeoutExpired) as exc:
        detail = f"{' '.join(argv)} could not run: {exc}"
        unreachable = SessionFinding(name="token-kit", ok=False, detail=detail, remedy=kit_remedy)
        return unreachable, SessionFinding(name="codegraph-index", ok=False, detail=detail, remedy=kit_remedy)

    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError, TypeError:
        tail_lines = (result.stderr or result.stdout or "").strip().splitlines()
        tail = "; ".join(tail_lines[-3:]) if tail_lines else "no output"
        detail = f"{' '.join(argv)} returned unparseable output: {tail}"
        unreachable = SessionFinding(name="token-kit", ok=False, detail=detail, remedy=kit_remedy)
        return unreachable, SessionFinding(name="codegraph-index", ok=False, detail=detail, remedy=kit_remedy)

    kit, problem = _seed_check_kit(payload)
    if kit is None:
        detail = f"{' '.join(argv)} {problem}"
        unreachable = SessionFinding(name="token-kit", ok=False, detail=detail, remedy=kit_remedy)
        return unreachable, SessionFinding(name="codegraph-index", ok=False, detail=detail, remedy=kit_remedy)

    try:
        non_ok = [item for item in kit if not _kit_status_is_silent(item)]
        if non_ok:
            detail = "; ".join(f"{item.get('item')}: {item.get('status')}" for item in non_ok)
            kit_finding = SessionFinding(name="token-kit", ok=False, detail=detail, remedy=kit_remedy)
        else:
            detail = "; ".join(f"{item.get('item')}: {item.get('status')}" for item in kit) or "no kit items reported"
            kit_finding = SessionFinding(name="token-kit", ok=True, detail=detail)

        codegraph_item = next((item for item in kit if item.get("item") == "codegraph-index"), None)
        if codegraph_item is None:
            codegraph_finding = SessionFinding(
                name="codegraph-index",
                ok=False,
                detail="marshal seed check --json reported no codegraph-index entry",
                remedy=kit_remedy,
            )
        elif not _kit_status_is_silent(codegraph_item):
            item_detail = codegraph_item.get("detail") or ""
            status_text = f"codegraph-index: {codegraph_item.get('status')}"
            codegraph_finding = SessionFinding(
                name="codegraph-index",
                ok=False,
                detail=f"{status_text} -- {item_detail}" if item_detail else status_text,
                remedy=kit_remedy,
            )
        else:
            item_detail = codegraph_item.get("detail") or ""
            if codegraph_item.get("status") == "ok":
                detail = item_detail or "codegraph-index: ok"
            else:
                detail = f"codegraph-index: layer-off -- {item_detail}" if item_detail else "codegraph-index: layer-off"
            codegraph_finding = SessionFinding(name="codegraph-index", ok=True, detail=detail)
    except AttributeError:
        detail = f"{' '.join(argv)} returned a malformed kit entry"
        unreachable = SessionFinding(name="token-kit", ok=False, detail=detail, remedy=kit_remedy)
        return unreachable, SessionFinding(name="codegraph-index", ok=False, detail=detail, remedy=kit_remedy)
    return kit_finding, codegraph_finding


def _gh_auth_finding(*, root: Path | None = None) -> SessionFinding:
    """Finding (4): gh auth status + gh api rate_limit.

    AC6: an unauthenticated or exhausted session is a finding — every failure mode
    (missing binary, launch error, non-zero exit, unparseable output, 0 remaining)
    degrades to non-ok. Never defaults to ok on a probe failure.
    """
    gh = shutil.which("gh")
    if gh is None:
        return SessionFinding(
            name="gh-auth",
            ok=False,
            detail="gh is not on PATH",
            remedy=_install_remedy("gh", root),
        )

    try:
        auth = subprocess.run([gh, "auth", "status"], capture_output=True, text=True, timeout=_GH_TIMEOUT_S)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return SessionFinding(
            name="gh-auth", ok=False, detail=f"gh auth status could not run: {exc}", remedy="gh auth login"
        )
    if auth.returncode != 0:
        tail_lines = (auth.stderr or auth.stdout or "").strip().splitlines()
        detail = tail_lines[-1] if tail_lines else "gh auth status reported an unauthenticated session"
        return SessionFinding(name="gh-auth", ok=False, detail=detail, remedy="gh auth login")

    try:
        rate = subprocess.run([gh, "api", "rate_limit"], capture_output=True, text=True, timeout=_GH_TIMEOUT_S)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return SessionFinding(
            name="gh-auth", ok=False, detail=f"gh api rate_limit could not run: {exc}", remedy="gh auth login"
        )
    if rate.returncode != 0:
        tail_lines = (rate.stderr or rate.stdout or "").strip().splitlines()
        detail = tail_lines[-1] if tail_lines else "gh api rate_limit failed"
        return SessionFinding(name="gh-auth", ok=False, detail=detail, remedy="gh auth login")

    try:
        payload = json.loads(rate.stdout)
        remaining = int(payload["resources"]["core"]["remaining"])
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        return SessionFinding(
            name="gh-auth",
            ok=False,
            detail=f"gh api rate_limit returned unparseable output: {exc}",
            remedy="gh auth login",
        )
    if remaining <= 0:
        return SessionFinding(
            name="gh-auth",
            ok=False,
            detail="gh api rate_limit is exhausted (0 remaining)",
            remedy="wait for the rate limit to reset, or authenticate a second token",
        )
    return SessionFinding(name="gh-auth", ok=True, detail=f"gh authenticated; {remaining} API calls remaining")


def _active_project_slug(*, project: str | None, root: Path) -> str | None:
    """Resolution priority: ``--project`` flag > ``BMAD_ACTIVE_PROJECT`` env > the marker file."""
    if project:
        return project
    env_slug = os.environ.get("BMAD_ACTIVE_PROJECT")
    if env_slug:
        return env_slug
    marker = root / _ACTIVE_PROJECT_MARKER_RELATIVE_PATH
    try:
        text = marker.read_text(encoding="utf-8").strip()
    except OSError, UnicodeDecodeError:
        return None
    return text or None


def _tier3_feed_finding(*, root: Path, project: str | None) -> SessionFinding:
    """Finding (6): the Tier-3 sprint-status feed for the project in hand.

    AC7: when absent, the remedy is EXACTLY ``cp planning-artifacts/sprint-status-ledger.yaml
    implementation-artifacts/sprint-status.yaml``.
    """
    slug = _active_project_slug(project=project, root=root)
    if slug is None:
        return SessionFinding(
            name="tier3-feed",
            ok=True,
            detail="no active project resolved (--project, BMAD_ACTIVE_PROJECT, or "
            f"{_ACTIVE_PROJECT_MARKER_RELATIVE_PATH}) -- nothing to check",
        )
    feed = root / "_bmad-output" / "projects" / slug / "implementation-artifacts" / "sprint-status.yaml"
    if feed.is_file():
        return SessionFinding(name="tier3-feed", ok=True, detail=f"{feed} is present")
    return SessionFinding(
        name="tier3-feed",
        ok=False,
        detail=f"{feed} is absent for active project {slug!r}",
        remedy=_TIER3_FEED_REMEDY,
    )


def _scribe_reachability_finding(root: Path) -> SessionFinding:
    """Finding (7): scribe recall reachability — reported, NEVER fails the run (AC8)."""
    scribe = shutil.which("scribe")
    if scribe is not None:
        return SessionFinding(name="scribe-recall", ok=True, detail=f"scribe is on PATH ({scribe})")
    if (root / _GUILD_ENV_RELATIVE_PATH).is_dir():
        return SessionFinding(
            name="scribe-recall",
            ok=True,
            detail=f"scribe is not on PATH directly; reachable via `pixi run -e {_DEFAULT_PIXI_ENV} scribe recall`",
        )
    return SessionFinding(
        name="scribe-recall",
        ok=True,
        detail=f"scribe is not reachable -- {_DEFAULT_PIXI_ENV} is not materialized",
        remedy=f"pixi install --frozen -e {_DEFAULT_PIXI_ENV}",
    )


#: The hook set a session needs (Story 155.3, spec-pyforge-steward CAP-154): the pre-commit checks, the commit-msg
#: refusal of an AI-attribution line, and the pre-push preflight. ``steward init``'s row ``git-hooks`` names the same.
_GIT_HOOK_TYPES: tuple[str, ...] = ("pre-commit", "commit-msg", "pre-push")
_GIT_HOOKS_REMEDY = f"pixi run -e {_DEFAULT_PIXI_ENV} pyforge steward setup --env {_DEFAULT_PIXI_ENV}"


def _git_hooks_finding(root: Path) -> SessionFinding:
    """Finding (8): the git hook set is installed in the checkout's shared hooks directory (Story 155.3).

    A cloud session clones fresh and gets no hooks, so it never met the commit-msg attribution refusal or the
    pre-push preflight, and no finding said so. The verdict is ``steward init``'s own probe,
    ``machine._probe_git_hooks``: a check another verb makes is composed, never written twice (CAP-183)."""
    from pyforge.steward import machine  # noqa: PLC0415 -- machine imports this module for its session rows

    outcome = machine._probe_git_hooks(
        machine._Run(deps=machine.production_deps(root), data={}, deep=False),
        {"kind": "git-hooks", "types": list(_GIT_HOOK_TYPES)},
    )
    ok = outcome.status == machine.OK
    return SessionFinding(name="git-hooks", ok=ok, detail=outcome.detail, remedy=None if ok else _GIT_HOOKS_REMEDY)


#: The findings ``steward init`` composes as rows of ``docs/governance/machine-readiness.yaml`` (Story 135.1,
#: spec-pyforge-steward CAP-183). The other three are a session's, not a machine's: the Guild environment is an
#: ``environments`` row there, and the Tier-3 feed and scribe recall belong to the session in hand.
MACHINE_FINDING_NAMES: tuple[str, ...] = ("gh-auth", "bmad-method", "token-kit", "codegraph-index")


def _run_drift_check_as_is(argv: Sequence[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """The drift task with ``--as-is`` (no install, no lock write) put after ``pixi run``."""
    words = list(argv)
    if words[:2] == ["pixi", "run"] and "--as-is" not in words:
        words[2:2] = ["--as-is"]
    return _run_drift_check(words, cwd)


def machine_findings(root: Path, names: Sequence[str]) -> dict[str, SessionFinding]:
    """The named findings for ``steward init``, each run so that it installs nothing.

    The verdicts are this module's own (never written a second time); what differs from ``session check`` is that
    the two in-environment probes run ``pixi run --as-is``, so a readiness report cannot bring an environment
    current. ``token-kit`` and ``codegraph-index`` come from one seed check. An unknown name is a ``ValueError``.
    """
    unknown = [name for name in names if name not in MACHINE_FINDING_NAMES]
    if unknown:
        raise ValueError(f"unknown session finding(s): {', '.join(unknown)}")
    found: dict[str, SessionFinding] = {}
    if "gh-auth" in names:
        found["gh-auth"] = _gh_auth_finding(root=root)
    if "bmad-method" in names:
        found["bmad-method"] = _bmad_method_finding(root, _run_drift_check_as_is)
    if "token-kit" in names or "codegraph-index" in names:
        kit, codegraph = _seed_kit_findings(root, as_is=True)
        if "token-kit" in names:
            found["token-kit"] = kit
        if "codegraph-index" in names:
            found["codegraph-index"] = codegraph
    return found


def gather_session_findings(*, root: Path, project: str | None = None) -> tuple[SessionFinding, ...]:
    """Compose all eight session-precondition findings. Never raises for an ordinary probe failure."""
    kit_finding, codegraph_finding = _seed_kit_findings(root)
    return (
        _pixi_guild_finding(root),
        _bmad_method_finding(root),
        kit_finding,
        _gh_auth_finding(root=root),
        codegraph_finding,
        _tier3_feed_finding(root=root, project=project),
        _scribe_reachability_finding(root),
        _git_hooks_finding(root),
    )


def format_session_report(findings: tuple[SessionFinding, ...], *, as_json: bool) -> str:
    all_ok = all(finding.ok for finding in findings)
    if as_json:
        return json.dumps({"ok": all_ok, "findings": [f.to_dict() for f in findings]}, indent=2)
    lines = ["steward session check: gate report"]
    for finding in findings:
        prefix = "ok  " if finding.ok else "FAIL"
        lines.append(f"  {prefix} {finding.name}: {finding.detail}")
        if not finding.ok and finding.remedy:
            lines.append(f"       remedy: {finding.remedy}")
    lines.append("steward session check: PASS" if all_ok else "steward session check: FAIL")
    return "\n".join(lines)


class SessionDuty:
    """``steward session`` — one verdict for the session preconditions (Story 63.4)."""

    name = "session"

    def run(self, ns: argparse.Namespace) -> DutyResult:
        verb = getattr(ns, "session_verb", None)
        if verb != "check":
            return DutyResult(ok=False, summary="steward session: available verbs are 'check'")
        root = Path(ns.repo).expanduser().resolve() if getattr(ns, "repo", None) else repo_root()
        project = getattr(ns, "project", None)
        findings = gather_session_findings(root=root, project=project)
        all_ok = all(finding.ok for finding in findings)
        return DutyResult(
            ok=all_ok,
            summary=format_session_report(findings, as_json=bool(getattr(ns, "json", False))),
            details={"findings": [f.to_dict() for f in findings]},
        )
