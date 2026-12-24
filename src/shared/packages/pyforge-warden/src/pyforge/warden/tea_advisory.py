"""``tea-test-review`` is a warden advisory finding (Story 11.2, suite:AD-4).

BMAD TEA's test review of the diff, as a fail-open advisory lens beside
Warden's compliance gate: the score and findings are surfaced, but they do not
move a rung, the composed status, or the exit code (suite:AD-4: advisory
lenses never gate). The scanner is optional -- registered in
``scanner_plugins.OPTIONAL_SCANNER_IDS``, enabled only via
``WARDEN_OPTIONAL_SCANNERS=tea-test-review`` -- and sits behind the flag
``pyforge.warden.tea_test_review``, off by default (Story 40.2,
WARDEN-REQ-52). While the flag is off an enabled scanner reads neither the
roster nor the runner setting, starts nothing, and leaves one skip record that
names the flag.

The review is the skill ``bmad-tea-test-review`` (Story 40.1,
WARDEN-REQ-51), and a skill is run by a harness session. No such session
starts without the operator's explicit ask, so warden ships no runner and does
not look for one: it runs the command the operator names in
``WARDEN_TEA_REVIEW_RUNNER`` (``engines.tea_review_runner``), once the operator
has also enabled the scanner and the flag is on.

What the operator takes on
--------------------------

The scanned project steers the agent session. The skill takes scripts, activation steps, rules, settings and facts
from files of the project, and it reads the project's changed test files and other files, which an agent can take
as instructions. Among them are scripts under the project's ``_bmad/scripts/``; ``activation_steps_prepend``,
``activation_steps_append``, ``on_complete`` and ``persistent_facts`` from
``_bmad/custom/bmad-tea-test-review.toml``, ``_bmad/custom/bmad-tea-test-review.user.toml``,
``_bmad/custom/rules.toml`` and ``_bmad/custom/rules.user.toml``; and settings from ``_bmad/config.toml``,
``_bmad/custom/config.toml``, ``_bmad/custom/config.user.toml`` and the ``bmod.toml`` of a skill folder in the
project. This list is not complete: treat every file of the project as able to steer the session. Your runner's
agent tool may also load instruction files, settings, hooks and skills of the project by itself, the skill
``bmad-tea-test-review`` among them. So enabling this scanner on a project means that project's code runs in the
agent session, with whatever that session can reach. Enable it only for a project and a branch whose authors you
trust, never for a pull request from outside.

(In ``.agents/skills/bmad-tea-test-review/``: ``SKILL.md`` steps 1 to 4 and 6, the ``On Complete`` section of
``steps-c/step-04-generate-report.md``, and ``steps-c/step-01-load-context.md`` and ``step-02-discover-tests.md``
for the files it reads; ``_bmad/scripts/config_utils.py`` for the rules files and ``bmod.toml``.) Warden does not
confine the session.

The runner starts after the verdict
----------------------------------

The runner can write to the scanned project, so it starts after the verdict:
``TeaAdvisoryScanPlugin`` reads the flag and the roster at the point ``around``,
with the scan's other reads of the project, and starts the runner at the point
``after``, which ``cli.py`` calls once ``assemble_report`` has returned the
frozen report and its status is published. What the review returns fills that
report's ``advisory`` slot. The next scan reads the project as the session
left it.

The runner's contract
---------------------

* **Command.** ``WARDEN_TEA_REVIEW_RUNNER`` holds a command line, split into
  words as a POSIX shell splits them and run without a shell. Its first word
  is an absolute path.
* **Arguments.** After the operator's own words warden appends
  ``--skill bmad-tea-test-review --project-root <dir> --base
  refs/remotes/origin/main --json <file>``. ``<dir>`` is the scanned project's
  root, an absolute path. The runner runs that skill in that project, without
  prompting, on the test files changed in ``<base>...HEAD``.
* **Working folder.** An empty folder warden makes for the run and deletes
  after it, not the project: a command that looks a word up in its working
  folder, such as ``python -m <name>`` or ``sh <file>``, does not find the
  project's file of that name. The runner enters the project itself, and
  leaves it as it found it; warden does not check that it did.
* **Environment.** Warden's own, credentials included, plus ``NO_COLOR=1`` and
  without ``WARDEN_OPTIONAL_SCANNERS`` and ``WARDEN_TEA_REVIEW_RUNNER``, so
  that a scan started inside the session does not start the runner again.
  Standard input is empty; standard output and standard error are discarded.
* **Output.** One JSON object, UTF-8, at most 1,048,576 bytes, in ``<file>``,
  a temporary file warden creates and deletes. A review: ``qualityScore`` (a
  number from 0 to 100) and ``recommendation`` (a string), at least one of
  them, and ``violations`` (an object of severity to count), which reaches the
  report as the findings by severity. Nothing to review: ``{"skipped": true,
  "reason": "<why>"}``.
* **Exit code.** 0 or 1: the review was made, and 1 says it judged the tests
  poor. Another code: no review, whatever ``<file>`` holds.
* **Time.** 1800 seconds. Warden then kills the process it started, but not
  the processes that one started, so a runner that starts a session bounds
  that session itself.

What the runner returns is as trustworthy as the project the session read, so
``_clean`` strips escape sequences and control characters from each of its
strings and cuts it at ``RUNNER_TEXT_LIMIT`` characters, a count that is not a
whole number from 0 to 1,000,000 is reported as ``unknown``, and a score
outside 0 to 100 makes the review one that did not run.

Fail-open contract: when no usable runner is named, and when the runner does
not exist, may not be executed, exits with another code, runs out of time, or
leaves no JSON, more than the limit, something that is not a regular file,
JSON that is not an object, a score out of range, or an object with neither a
score nor a recommendation, the outcome is ``TeaAdvisoryResult(ran=False,
...)``, reported as one skip record that says why. It is not raised, and
``TeaAdvisoryScanPlugin.call`` reports any other exception of the review the
same way (belt-and-suspenders: a defect in this module must never crash a
PR-gate scan).

Fail-CLOSED exception -- ``TeaRosterMissingError`` (suite:AD-10, resolved
2026-09-07, DW-FU-11-2): "31.1 / 11.2 refuse when the suite:AD-9 roster lacks
tea" is architecture-mandated and distinct in KIND from the fail-open cases
above. When the scanner is explicitly enabled
(``WARDEN_OPTIONAL_SCANNERS=tea-test-review``) and its flag is on, but the
suite:AD-9 module roster
(``target/_bmad/custom/config.toml``'s ``[modules.tea]`` table) has no
``tea`` entry at all, that is not an environmental blip -- it means
``steward provision --module tea`` never ran here, i.e. this station never
adopted the tool the operator just asked it to run. A compliance-adjacent
scanner must not paper over that with a silent no-op (the same reasoning
this repo applies to an unauthenticated GitHub probe failing open as
"ok" -- see ``feedback_unauthenticated_github_probes_fail_open``): it
refuses loudly instead, via ``require_tea_roster`` raising
``TeaRosterMissingError`` at the point ``around``, which
``TeaAdvisoryScanPlugin.call`` lets through, so it
propagates out of the PR-gate scan; ``cli.py``'s ``_run_scan`` records it
as a ``CONFIG_VALIDATION`` error (the same treatment
``select_scanner_plugins``'s ``PluginError`` already gets), a real ERROR
rung -- never suite:AD-4's advisory-lens exit-code exemption, because this is a
tool-misconfiguration refusal, not a scored finding about the scanned
code. A roster entry that DOES name ``tea``, with no runner named, is
fail-open: suite:AD-10 governs the roster only.

Testing seam: ``TeaAdvisoryScanPlugin``'s ``runner`` parameter replaces the
ENTIRE default-resolution path -- the flag, the suite:AD-9 roster check and the
reading of ``WARDEN_TEA_REVIEW_RUNNER`` run only when ``runner is None``. The
tests of that path name a stand-in script as the runner.
"""

from __future__ import annotations

import json
import math
import re
import tempfile
import tomllib
import types
from collections.abc import Callable, Mapping, MutableMapping, Sequence
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any, Protocol

from pyforge.core.errors import PyforgeError

from .engines import (
    WARDEN_TEA_REVIEW_RUNNER_ENV,
    run_tea_test_review_engine,
    tea_review_flag_off,
    tea_review_runner,
)
from .hooks import PR_GATE_SCAN
from .models import ErrorKind

# The scanner's id and its name in the report, not a command (Story 40.1).
# What warden hands the runner (its arguments, folder and timeout) lives in
# ``engines.run_tea_test_review_engine`` (Story 11.3).
TEA_SCANNER_ID = "tea-test-review"

# Story 40.1: how much of a string the runner returned a report carries, and the highest count of violations it does.
RUNNER_TEXT_LIMIT = 300
_VIOLATIONS_LIMIT = 1_000_000

# The context key by which the plugin tells itself, at ``after``, which project it accepted at ``around`` and why the
# flag stops the review, if it does.
_REVIEW_DUE = "tea_review_due"

# What a terminal reads as one instruction: a control sequence (ESC [ or its one-character form), a string command
# such as "set the window title" up to its terminator, and any other escape.
_ESCAPE_SEQUENCE = re.compile(
    r"(?:\x1b\[|\x9b)[0-?]*[ -/]*[@-~]"
    r"|(?:\x1b[]PX^_]|[\x90\x98\x9d-\x9f])[^\x07\x1b\x9c]*(?:\x07|\x1b\\|\x9c)?"
    r"|\x1b[ -/]*[0-~]"
)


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
    """Raised by ``require_tea_roster`` when the suite:AD-9 module roster
    (``target/_bmad/custom/config.toml``'s ``[modules.tea]`` table) has no
    ``tea`` entry at all. Fail-CLOSED by architecture mandate (suite:AD-10:
    "31.1 / 11.2 refuse when the suite:AD-9 roster lacks tea", resolved
    2026-09-07 per DW-FU-11-2) -- distinct from the fail-open case where the
    roster DOES carry ``tea`` but no runner is named (not a governance gap).
    Deliberately NOT caught by ``TeaAdvisoryScanPlugin`` -- it must
    propagate out of the PR-gate scan so ``cli.py`` can record it as a loud
    ``CONFIG_VALIDATION`` error rather than a silent no-op.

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
    ``require_tea_roster``)."""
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


def require_tea_roster(target: Path) -> None:
    """Refuse a project whose suite:AD-9 roster names no ``tea`` (suite:AD-10): fail-CLOSED for a governance gap,
    whether or not a runner is named. It decides an error rung, so it runs before the verdict is composed."""
    if not _ad9_roster_has_tea(target):
        raise TeaRosterMissingError(
            "tea-test-review: the suite:AD-9 module roster "
            "(_bmad/custom/config.toml [modules.tea]) has no `tea` "
            "entry -- run `steward provision --module tea` before "
            "enabling WARDEN_OPTIONAL_SCANNERS=tea-test-review "
            "(suite:AD-10: an unprovisioned tool refuses loudly; a "
            "provisioned tool with no runner named still fails open)"
        )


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
    text, error, exit_code = run_tea_test_review_engine(runner=command, project_root=target)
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


def _clean(text: str) -> str:
    """``text`` as a report may carry it: no escape sequence, one space for each run of whitespace and characters
    that do not print (controls, surrogates, bidirectional marks), cut at ``RUNNER_TEXT_LIMIT``."""
    printable = "".join(char if char.isprintable() else " " for char in _ESCAPE_SEQUENCE.sub("", text))
    line = " ".join(printable.split())
    return line if len(line) <= RUNNER_TEXT_LIMIT else line[:RUNNER_TEXT_LIMIT] + "..."


def _violation_count(count: object) -> str:
    if isinstance(count, int) and not isinstance(count, bool) and 0 <= count <= _VIOLATIONS_LIMIT:
        return str(count)
    return "unknown"


def _did_not_run(reason: str) -> TeaAdvisoryResult:
    return TeaAdvisoryResult(ran=False, score=None, recommendation=None, summary="", skipped_reason=_clean(reason))


def run_tea_test_review(
    target: Path,
    *,
    runner: TeaRunner | None = None,
) -> TeaAdvisoryResult:
    """Run the TEA review and read its verdict -- fail-open for an
    environmental problem. The caller has checked the flag
    (``engines.tea_review_flag_off``) and the roster (``require_tea_roster``).

    No ``runner`` injected (the real default-resolution path):
    ``WARDEN_TEA_REVIEW_RUNNER`` is read; with
    no usable runner there, nothing is started and the result says what is
    missing. A runner that errors (an exit code outside ``{0, 1}``, a
    timeout, no or garbled ``--json`` output) ALSO degrades to ``ran=False``
    -- the advisory contract for an environmental problem is "contribute no
    score, never error", not "assume the tool works". The verdict is read on
    exit 0 and on exit 1 (a review that judged the tests poor, never a
    subprocess failure); an exit code outside that pair is no verdict,
    regardless of whatever JSON happens to exist at ``json_path``.
    A ``{"skipped": true, ...}`` or ``{"promptOnly": true, ...}`` verdict is
    likewise treated as nothing-to-report, not a failure, and an object with
    a score outside 0 to 100, or with neither a score nor a recommendation, is
    no verdict.
    """
    if runner is None:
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
            # that judged the tests poor and still carries a score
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
        if isinstance(reason, str) and _clean(reason):
            return _did_not_run(reason)
        return _did_not_run("tea-test-review reported nothing to review")
    score_raw = raw.get("qualityScore")
    score = None
    if isinstance(score_raw, float) and math.isnan(score_raw):
        score_raw = None
    if isinstance(score_raw, (int, float)) and not isinstance(score_raw, bool):
        if not 0 <= score_raw <= 100:
            return _did_not_run("tea-test-review produced a verdict with a qualityScore outside 0 to 100")
        score = int(score_raw)
    recommendation_raw = raw.get("recommendation")
    recommendation = (_clean(recommendation_raw) or None) if isinstance(recommendation_raw, str) else None
    if score is None and recommendation is None:
        return _did_not_run("tea-test-review produced a verdict with neither a score nor a recommendation")
    violations = raw.get("violations")
    violations_text = ""
    if isinstance(violations, Mapping):
        violations_text = _clean(
            ", ".join(
                f"{_clean(str(severity))}={_violation_count(count)}" for severity, count in sorted(violations.items())
            )
        )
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
    """Optional advisory scanner (Story 11.2). It appends to
    ``context["advisory_notes"]`` -- not to
    ``context["plugin_findings"]`` -- so a SCORED note does not become a
    ``Finding``, move a rung, or change the composed status/exit code.
    Registered OPTIONAL-only (``scanner_plugins.OPTIONAL_SCANNER_IDS``);
    enabled only via ``WARDEN_OPTIONAL_SCANNERS=tea-test-review``.

    It acts at two points (Story 40.1). At ``around``, with the other
    scanners, it reads its flag (Story 40.2). While the flag is on it reads
    the project's roster too and lets ``TeaRosterMissingError`` through
    (suite:AD-10, DW-FU-11-2): an unprovisioned suite:AD-9 roster is a
    tool-misconfiguration refusal, not a scored finding, so ``cli.py``
    records it as a ``CONFIG_VALIDATION`` error (a real ERROR rung). That is the only path by which this plugin's own
    state can reach the exit code. At ``after``, which ``cli.py`` calls once
    the verdict is composed, it runs the review, if ``around`` let it, or
    reports that the flag is off.

    ``runner`` (defaults to ``None``, forwarded verbatim to
    ``run_tea_test_review``) is the sole test-injection seam -- production
    code never supplies one, so a shipped scan always reads the flag and, while
    it is on, the real suite:AD-9 roster and the operator's runner setting."""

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
            target = context.get("target")
            if self.scanner_id in enabled and isinstance(target, Path):
                flag_off = tea_review_flag_off() if self._runner is None else None
                if self._runner is None and flag_off is None:
                    require_tea_roster(target)
                context[_REVIEW_DUE] = (target, flag_off)
            nxt = context.get("next")
            if callable(nxt):
                return nxt(context)
        elif point == "after" and _REVIEW_DUE in context:
            self._contribute(context, *context.pop(_REVIEW_DUE))
        return context

    def _contribute(self, context: MutableMapping[str, Any], target: Path, flag_off: str | None) -> None:
        """Run the review, unless ``flag_off`` says why the flag stops it, and
        put its one record first in ``advisory_notes``.
        Fail-open at the plugin boundary too (belt-and-suspenders): a defect
        in the review is a skip record, not an exception.

        Stories 13.2, 40.1 and 40.2 (WARDEN-CAP-23): an enabled review that
        gave no trusted verdict (the flag off, no runner named, a non-0/1
        exit such as one on a missing ``--base`` ref, a runner error, an unparsable or
        non-object verdict, or the skill's own skip) appends one skip
        record -- ``tool``, ``skipped: True``, ``reason`` and a
        ``summary`` for the text renderer, with no score and no
        recommendation -- so the report tells a skipped review from a scan
        with TEA not enabled. A skip record is advisory like a scored note:
        it is not in ``plugin_findings`` and moves no rung or exit code."""
        try:
            result = run_tea_test_review(target, runner=self._runner) if flag_off is None else _did_not_run(flag_off)
        except Exception as exc:  # noqa: BLE001 -- fail-open: the verdict is composed, and this must not replace it
            result = _did_not_run(f"tea-test-review run failed: {type(exc).__name__}")
        record: dict[str, object] = {"tool": self.scanner_id}
        if result.ran:
            record |= {"score": result.score, "recommendation": result.recommendation, "summary": result.summary}
        else:
            reason = result.skipped_reason
            record |= {"skipped": True, "reason": reason, "summary": f"skipped: {reason}"}
        notes = context.get("advisory_notes")
        if not isinstance(notes, list):
            notes = []
            context["advisory_notes"] = notes
        notes.insert(0, record)
