"""Judge a path-filtered workflow's suite jobs for its summary check (Story 241.1).

A skipped suite job is a pass: the pull request touched none of the workflow's paths, or a
pause skipped the job. A failed or cancelled suite job fails the summary. The flag
``pyforge.steward.gate.summary_checks`` is read here; this Story starts without the CI gate
reader, so the workflows always run the summary step (the flag's ON behaviour). With the flag
OFF the helper reports the fallback: each workflow reports its jobs as before, and the
summary step is not the gate.
"""

from __future__ import annotations

import os
import sys
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

FLAG_KEY = "pyforge.steward.gate.summary_checks"
_FAILING = frozenset({"failure", "cancelled"})


@dataclass(frozen=True)
class Verdict:
    ok: bool
    exit_code: int
    reason: str


def enabled(*, flags_path: Path | str | None = None) -> bool:
    from pyforge.core.gate_flags import gate_on

    return gate_on("summary_checks", FLAG_KEY, flags_path=flags_path, default=True)


def judge(results: Mapping[str, str], *, flag_on: bool | None = None) -> Verdict:
    """Pass when every suite job succeeded or was skipped; fail on failure or cancelled."""
    on = enabled() if flag_on is None else flag_on
    if not on:
        return Verdict(True, 0, "flag off: each workflow reports its jobs as before")
    bad = [f"{name}={result}" for name, result in sorted(results.items()) if result in _FAILING]
    if bad:
        return Verdict(False, 1, "suite job failed or was cancelled: " + ", ".join(bad))
    return Verdict(True, 0, "suite jobs succeeded or skipped")


def results_from_environ(environ: Mapping[str, str] | None = None) -> dict[str, str]:
    env = os.environ if environ is None else environ
    found: dict[str, str] = {}
    for key, value in env.items():
        if key.startswith("SUMMARY_RESULT_"):
            found[key.removeprefix("SUMMARY_RESULT_").lower()] = value
    return found


def main(argv: list[str] | None = None) -> int:
    del argv
    from pyforge.core.gate_flags import apply_gate, gate_flags_enabled, list_skipped

    if gate_flags_enabled():
        applied = apply_gate("summary_checks")
        if applied.skipped:
            print(applied.record)
            for row in list_skipped():
                if row != applied.record:
                    print(row)
            return 0
        verdict = judge(results_from_environ(), flag_on=True)
    else:
        # Story 241.1 starts without the CI gate reader: the workflow step always applies the ON rule.
        verdict = judge(results_from_environ(), flag_on=True)
    stream = sys.stdout if verdict.ok else sys.stderr
    print(verdict.reason, file=stream)
    return verdict.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
