"""``tea-test-review`` is a warden advisory finding (Story 11.2, suite:AD-4).

BMAD TEA's test review of the diff, as a fail-open advisory lens beside
Warden's compliance gate: the score and findings are surfaced, but they NEVER
move a rung, the composed status, or the exit code (suite:AD-4: advisory
lenses never gate). The scanner is optional -- registered in
``scanner_plugins.OPTIONAL_SCANNER_IDS``, enabled only via
``WARDEN_OPTIONAL_SCANNERS=tea-test-review``.

The review is the skill ``bmad-tea-test-review`` (Story 40.1,
WARDEN-REQ-51), and a skill is run by a harness session. No such session
starts without the operator's explicit ask, so warden ships no runner and does
not look for one: it runs the command the operator names in
``WARDEN_TEA_REVIEW_RUNNER`` (``engines.tea_review_runner``), once the operator
has also enabled the scanner.

The runner's contract
---------------------

* **Command.** ``WARDEN_TEA_REVIEW_RUNNER`` holds a command line, split into
  words as a POSIX shell splits them and run without a shell. Its first word
  is an absolute path.
* **Arguments.** After the operator's own words warden appends
  ``--skill bmad-tea-test-review --base refs/remotes/origin/main --json
  <file>``. The runner runs that skill, without prompting, on the test files
  changed in ``<base>...HEAD``.
* **Working folder.** The scanned project's root. The runner leaves the
  project as it found it; warden does not check that it did.
* **Environment.** Warden's own, credentials included, plus ``NO_COLOR=1``.
  Standard input is empty; standard output and standard error are discarded.
* **Output.** One JSON object, UTF-8, in ``<file>``, a temporary file warden
  creates and deletes. A review: ``qualityScore`` (a number) and
  ``recommendation`` (a string), at least one of them, and ``violations`` (an
  object of severity to count), which reaches the report as the findings by
  severity. Nothing to review: ``{"skipped": true, "reason": "<why>"}``.
* **Exit code.** 0 or 1: the review was made, and 1 says it judged the tests
  poor. Another code: no review, whatever ``<file>`` holds.
* **Time.** 1800 seconds. Warden then kills the process it started, but not
  the processes that one started, so a runner that starts a session bounds
  that session itself.

Fail-open contract: when no usable runner is named, and when the runner does
not exist, may not be executed, exits with another code, runs out of time, or
writes no JSON, JSON that is not an object, or an object with neither a score
nor a recommendation, the outcome is ``TeaAdvisoryResult(ran=False, ...)``,
reported as one skip record that says why. It is not raised, and
``TeaAdvisoryScanPlugin.call`` does not raise for THOSE cases either
(belt-and-suspenders: a defect in this module must never crash a PR-gate
scan).

Fail-CLOSED exception -- ``TeaRosterMissingError`` (suite:AD-10, resolved
2026-09-07, DW-FU-11-2): "31.1 / 11.2 refuse when the suite:AD-9 roster lacks
tea" is architecture-mandated and distinct in KIND from the fail-open cases
above. When the scanner is explicitly enabled
(``WARDEN_OPTIONAL_SCANNERS=tea-test-review``) but the suite:AD-9 module roster
(``target/_bmad/custom/config.toml``'s ``[modules.tea]`` table) has no
``tea`` entry at all, that is not an environmental blip -- it means
``steward provision --module tea`` never ran here, i.e. this station never
adopted the tool the operator just asked it to run. A compliance-adjacent
scanner must not paper over that with a silent no-op (the same reasoning
this repo applies to an unauthenticated GitHub probe failing open as
"ok" -- see ``feedback_unauthenticated_github_probes_fail_open``): it
refuses loudly instead, via ``run_tea_test_review`` raising
``TeaRosterMissingError``, which ``TeaAdvisoryScanPlugin._contribute``
deliberately does NOT swallow (unlike every other exception) so it
propagates out of the PR-gate scan; ``cli.py``'s ``_run_scan`` records it
as a ``CONFIG_VALIDATION`` error (the same treatment
``select_scanner_plugins``'s ``PluginError`` already gets), a real ERROR
rung -- never suite:AD-4's advisory-lens exit-code exemption, because this is a
tool-misconfiguration refusal, not a scored finding about the scanned
code. A roster entry that DOES name ``tea``, with no runner named, is
fail-open: suite:AD-10 governs the roster only.

Testing seam: ``run_tea_test_review``'s ``runner`` parameter replaces the
ENTIRE default-resolution path -- the suite:AD-9 roster check and the reading
of ``WARDEN_TEA_REVIEW_RUNNER`` both run only when ``runner is None``. The
tests of that path name a stand-in script as the runner.
"""

from __future__ import annotations

import json
import math
import tempfile
import tomllib
import types
from collections.abc import Callable, Mapping, MutableMapping, Sequence
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any, Protocol

from pyforge.core.errors import PyforgeError

from .engines import WARDEN_TEA_REVIEW_RUNNER_ENV, run_tea_test_review_engine, tea_review_runner
from .hooks import PR_GATE_SCAN
from .models import ErrorKind

# The scanner's id and its name in the report, not a command (Story 40.1).
# What warden hands the runner (--skill, --base, --json, the timeout) lives in
# ``engines.run_tea_test_review_engine`` (Story 11.3).
TEA_SCANNER_ID = "tea-test-review"


class TeaRunOutcome(Protocol):
    """Structural return type for the default runner seam — only ``returncode``
    is read; ``subprocess.CompletedProcess`` satisfies this in tests."""

    returncode: int


# The low-level runner seam: (target, json_path) -> an outcome with
# ``returncode`` (or None — only whatever the runner left at ``json_path``
# is consulted when ``returncode`` is absent). A fake test runner writes its
# canned JSON verdict to ``json_path`` as its only required side effect.
TeaRunner = Callable[[Path, Path], TeaRunOutcome | None]


class TeaRosterMissingError(PyforgeError, RuntimeError):
    """Raised by ``run_tea_test_review`` (default-resolution path only --
    ``runner is None``) when the suite:AD-9 module roster
    (``target/_bmad/custom/config.toml``'s ``[modules.tea]`` table) has no
    ``tea`` entry at all. Fail-CLOSED by architecture mandate (suite:AD-10:
    "31.1 / 11.2 refuse when the suite:AD-9 roster lacks tea", resolved
    2026-09-07 per DW-FU-11-2) -- distinct from the fail-open case where the
    roster DOES carry ``tea`` but no runner is named (not a governance gap).
    Deliberately NOT caught by ``TeaAdvisoryScanPlugin``'s
    belt-and-suspenders fail-open net -- it must propagate out of the
    PR-gate scan so ``cli.py`` can record it as a loud ``CONFIG_VALIDATION``
    error rather than a silent no-op.

    Story 52.1, SPEC-pyforge-core CAP-5: gains ``PyforgeError`` as an
    additional base -- ``RuntimeError`` stays in the MRO."""


def _ad9_roster_has_tea(target: Path) -> bool:
    """Read the suite:AD-9 module roster exactly as ``engines._doctor_check_tea``
    does: ``target/_bmad/custom/config.toml``'s ``[modules.tea]`` table,
    written by ``steward provision --module tea``. A missing, unreadable,
    or malformed config file degrades to "no roster entry" -- the same
    fail-open posture ``_doctor_check_tea`` uses for I/O problems; only a
    CONFIRMED absent ``tea`` key in an actually-readable roster reports
    ``False`` here with any confidence, but either way this function never
    raises (the raising happens one level up, deliberately, in
    ``run_tea_test_review``)."""
    config_path = target / "_bmad" / "custom" / "config.toml"
    if not config_path.is_file():
        return False
    try:
        with config_path.open("rb") as handle:
            document = tomllib.load(handle)
    except OSError, tomllib.TOMLDecodeError, UnicodeDecodeError:
        return False
    modules = document.get("modules")
    return isinstance(modules, Mapping) and "tea" in modules


@dataclass(frozen=True, slots=True)
class TeaAdvisoryResult:
    """One ``tea-test-review`` run's advisory outcome. Never a ``Finding``:
    this result flows only into ``context["advisory_notes"]``, never
    ``context["plugin_findings"]`` -- it cannot move a rung, the composed
    status, or the exit code."""

    ran: bool
    score: int | None
    recommendation: str | None
    summary: str
    skipped_reason: str | None


def _default_runner(command: Sequence[str], target: Path, json_path: Path) -> TeaRunOutcome:
    """Run the operator's runner via ``engines.run_tea_test_review_engine``
    (Story 11.3 -- the package's sole subprocess seam) and hand its JSON on
    at ``json_path``. The message for a command that does not exist names the
    setting and leaves the command line out: the report may be published."""
    text, error, exit_code = run_tea_test_review_engine(runner=command, cwd=target)
    if error is not None:
        if error.kind is ErrorKind.ENGINE_UNAVAILABLE:
            raise RuntimeError(
                f"the command {WARDEN_TEA_REVIEW_RUNNER_ENV} names could not be started: "
                "it, or the interpreter its first line names, does not exist"
            )
        raise RuntimeError(error.message)
    if exit_code is None:
        raise RuntimeError("the runner did not complete")
    json_path.write_text(text or "", encoding="utf-8")
    return types.SimpleNamespace(returncode=exit_code)


def _did_not_run(reason: str) -> TeaAdvisoryResult:
    return TeaAdvisoryResult(ran=False, score=None, recommendation=None, summary="", skipped_reason=reason)


def run_tea_test_review(
    target: Path,
    *,
    runner: TeaRunner | None = None,
) -> TeaAdvisoryResult:
    """Run the TEA review and read its verdict -- fail-open for an
    environmental problem, fail-CLOSED for a governance gap (suite:AD-10).

    No ``runner`` injected (the real default-resolution path): the suite:AD-9
    roster is checked FIRST -- a roster with no ``tea`` entry at all raises
    ``TeaRosterMissingError`` (never caught by this function; it is meant
    to propagate) whether or not a runner is named. Only once the roster
    confirms ``tea`` is provisioned is ``WARDEN_TEA_REVIEW_RUNNER`` read; with
    no usable runner there, nothing is started and the result says what is
    missing. A runner that errors (an exit code outside ``{0, 1}``, a
    timeout, no or garbled ``--json`` output) ALSO degrades to ``ran=False``
    -- the advisory contract for an environmental problem is "contribute no
    score, never error", not "assume the tool works". Exit 0 and exit 1 are
    BOTH trusted (exit 1 is a review that judged the tests poor, never a
    subprocess failure); only an exit code outside that pair is treated as
    untrusted, regardless of whatever JSON happens to exist at ``json_path``.
    A ``{"skipped": true, ...}`` or ``{"promptOnly": true, ...}`` verdict is
    likewise treated as nothing-to-report, not a failure, and an object with
    neither a score nor a recommendation is no verdict.
    """
    if runner is None:
        if not _ad9_roster_has_tea(target):
            raise TeaRosterMissingError(
                "tea-test-review: the suite:AD-9 module roster "
                "(_bmad/custom/config.toml [modules.tea]) has no `tea` "
                "entry -- run `steward provision --module tea` before "
                "enabling WARDEN_OPTIONAL_SCANNERS=tea-test-review "
                "(suite:AD-10: an unprovisioned tool refuses loudly; a "
                "provisioned tool with no runner named still fails open)"
            )
        command, no_runner = tea_review_runner()
        if no_runner is not None:
            return _did_not_run(no_runner)
        active_runner: TeaRunner = partial(_default_runner, command)
    else:
        active_runner = runner
    try:
        with tempfile.TemporaryDirectory() as tmp_dir:
            json_path = Path(tmp_dir) / "tea-test-review.json"
            completed = active_runner(target, json_path)
            # The runner's contract: exit 0 = clean pass, exit 1 = a review
            # that judged the tests poor, carrying a real, trustworthy score
            # -- neither is a subprocess failure. Any OTHER exit code is
            # untrusted (defense in depth, belt-and-suspenders per the module
            # docstring): whatever JSON happens to exist at json_path is not
            # read at all.
            if completed is not None and completed.returncode not in (0, 1):
                raise RuntimeError(f"tea-test-review exited {completed.returncode} -- verdict not trusted")
            with json_path.open("r", encoding="utf-8") as handle:
                raw: Any = json.load(handle)
    except Exception as exc:  # noqa: BLE001 -- fail-open: any runner/parse
        # failure (missing binary side effect, non-zero exit that wrote no
        # file, a timeout, invalid JSON, ...) is "skipped", never raised.
        return _did_not_run(f"tea-test-review run failed: {type(exc).__name__}: {exc}")
    if not isinstance(raw, Mapping):
        return _did_not_run("tea-test-review produced a non-object verdict")
    if raw.get("skipped") or raw.get("promptOnly"):
        reason = raw.get("reason")
        return _did_not_run(str(reason) if reason else "tea-test-review reported nothing to review")
    score_raw = raw.get("qualityScore")
    score = (
        int(score_raw)
        if isinstance(score_raw, (int, float)) and not isinstance(score_raw, bool) and math.isfinite(score_raw)
        else None
    )
    recommendation_raw = raw.get("recommendation")
    recommendation = str(recommendation_raw) if isinstance(recommendation_raw, str) else None
    if score is None and recommendation is None:
        return _did_not_run("tea-test-review produced a verdict with neither a score nor a recommendation")
    violations = raw.get("violations")
    violations_text = ""
    if isinstance(violations, Mapping):
        violations_text = ", ".join(f"{severity}={count}" for severity, count in sorted(violations.items()))
    summary = (
        f"tea-test-review: recommendation={recommendation or 'unknown'} "
        f"score={score if score is not None else 'unknown'}"
    )
    if violations_text:
        summary += f" violations({violations_text})"
    return TeaAdvisoryResult(
        ran=True,
        score=score,
        recommendation=recommendation,
        summary=summary,
        skipped_reason=None,
    )


class TeaAdvisoryScanPlugin:
    """Optional advisory scanner (Story 11.2). Mirrors
    ``scanner_plugins.OptionalScanPlugin.call``'s "around"-only shape, but
    appends to ``context["advisory_notes"]`` -- NEVER
    ``context["plugin_findings"]`` -- so a SCORED note can never become a
    ``Finding``, move a rung, or change the composed status/exit code.
    Registered OPTIONAL-only (``scanner_plugins.OPTIONAL_SCANNER_IDS``);
    enabled only via ``WARDEN_OPTIONAL_SCANNERS=tea-test-review``.

    Exception to the above (suite:AD-10, DW-FU-11-2): ``TeaRosterMissingError``
    is deliberately let through ``_contribute``'s otherwise-total
    fail-open net -- an unprovisioned suite:AD-9 roster is a tool-misconfiguration
    refusal, not a scored finding, so ``cli.py`` records it as a
    ``CONFIG_VALIDATION`` error (a real ERROR rung) rather than swallowing
    it. That is the only path by which this plugin's own state can ever
    reach the exit code.

    ``runner`` (defaults to ``None``, forwarded verbatim to
    ``run_tea_test_review``) is the sole test-injection seam -- production
    code never supplies one, so a shipped scan always reads the real
    suite:AD-9 roster and the operator's runner setting."""

    hook_spec: str = PR_GATE_SCAN.name
    owner: str = TEA_SCANNER_ID
    is_default: bool = False
    scanner_id: str = TEA_SCANNER_ID

    def __init__(self, *, runner: TeaRunner | None = None) -> None:
        self._runner = runner

    def call(self, point: str, context: MutableMapping[str, Any]) -> Any:
        if point == "around":
            enabled = context.get("enabled_optional") or ()
            if isinstance(enabled, str):
                enabled = (enabled,)
            if self.scanner_id in enabled:
                self._contribute(context)
            nxt = context.get("next")
            if callable(nxt):
                return nxt(context)
        return context

    def _contribute(self, context: MutableMapping[str, Any]) -> None:
        """Fail-open at the plugin boundary too (belt-and-suspenders): no
        subprocess/parse/runner defect ever raises. The ONE deliberate
        exception is ``TeaRosterMissingError`` (suite:AD-10, DW-FU-11-2) --
        re-raised, not swallowed, so a genuinely unprovisioned suite:AD-9 roster
        propagates out of the PR-gate scan for ``cli.py`` to record as a
        loud ``CONFIG_VALIDATION`` error instead of a silent no-op.

        Stories 13.2 and 40.1 (WARDEN-CAP-23): an enabled review that
        gave no trusted verdict (no runner named, a non-0/1 exit such as
        one on a missing ``--base`` ref, a runner error, an unparsable or
        non-object verdict, or the skill's own skip) appends one skip
        record -- ``tool``, ``skipped: True``, ``reason`` and a
        ``summary`` for the text renderer, with no score and no
        recommendation -- so the report tells a skipped review from a scan
        with TEA not enabled. A skip record is advisory like a scored note:
        it is not in ``plugin_findings`` and moves no rung or exit code."""
        target = context.get("target")
        if not isinstance(target, Path):
            return
        try:
            result = run_tea_test_review(target, runner=self._runner)
        except TeaRosterMissingError:
            raise
        except Exception:  # noqa: BLE001 -- fail-open: never raise (except
            # the roster-missing refusal above, which suite:AD-10 requires loud)
            return
        notes = context.get("advisory_notes")
        if not isinstance(notes, list):
            notes = []
            context["advisory_notes"] = notes
        if not result.ran:
            notes.append(
                {
                    "tool": self.scanner_id,
                    "skipped": True,
                    "reason": result.skipped_reason,
                    "summary": f"skipped: {result.skipped_reason}",
                }
            )
            return
        notes.append(
            {
                "tool": self.scanner_id,
                "score": result.score,
                "recommendation": result.recommendation,
                "summary": result.summary,
            }
        )
