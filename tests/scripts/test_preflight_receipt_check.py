"""steward Story 156.2 (spec-pyforge-steward CAP-159, amended 2026-11-29; ruling D3): the Detectors job's last step,
``scripts/preflight_receipt_check.py``, waits a bounded time for the ``pyforge/preflight-full`` receipt on the pull
request's head and reds a pull request that changes a path outside ``recipes/`` when none arrives.

Stdlib only, like the script: the statuses come from a fake, and the clock is fake, so the wait runs instantly.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "preflight_receipt_check.py"
HEAD = "fedcba9876543210fedcba9876543210fedcba98"


def _load():
    spec = importlib.util.spec_from_file_location(
        "preflight_receipt_check_under_test", SCRIPT
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def time(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.now += seconds


def _statuses(appear_at: float | None, clock: Clock):
    calls: list[str] = []

    def fetch(sha: str) -> list[dict]:
        calls.append(sha)
        if appear_at is not None and clock.now >= appear_at:
            return [
                {"context": "other", "state": "success"},
                {"context": "pyforge/preflight-full", "state": "success", "description": NEW_SHAPE},
            ]
        return [{"context": "pyforge/preflight-full", "state": "pending"}]

    return fetch, calls


def test_preflight_receipt_check_passes_when_the_receipt_appears_inside_the_bound() -> (
    None
):
    mod = _load()
    clock = Clock()
    fetch, calls = _statuses(appear_at=90, clock=clock)

    code = mod.wait_for_receipt(
        HEAD,
        fetch=fetch,
        clock=clock.time,
        sleep=clock.sleep,
        bound_s=600,
        interval_s=30,
    )

    assert code == 0
    assert calls and set(calls) == {HEAD}


def test_preflight_receipt_check_fails_when_none_arrives_by_the_bound(capsys) -> None:
    mod = _load()
    clock = Clock()
    fetch, _calls = _statuses(appear_at=None, clock=clock)

    code = mod.wait_for_receipt(
        HEAD,
        fetch=fetch,
        clock=clock.time,
        sleep=clock.sleep,
        bound_s=600,
        interval_s=30,
    )

    assert code == 1
    assert clock.now >= 600
    out = capsys.readouterr().out
    assert "pyforge/preflight-full" in out and "gh run rerun" in out


def test_preflight_receipt_check_passes_at_once_on_a_recipes_only_diff(
    tmp_path: Path,
) -> None:
    mod = _load()
    fetched: list[str] = []

    code = mod.main_with(
        event={"pull_request": {"head": {"sha": HEAD}, "base": {"sha": "b" * 40}}},
        changed=["recipes/foo/recipe.yaml", "recipes/foo/build.sh"],
        fetch=lambda sha: fetched.append(sha) or [],
        clock=Clock().time,
        sleep=lambda s: None,
        bound_s=600,
    )

    assert code == 0
    assert fetched == []


def test_preflight_receipt_check_reads_the_pull_request_head_never_the_merge_ref() -> (
    None
):
    mod = _load()
    clock = Clock()
    seen: list[str] = []

    def fetch(sha: str) -> list[dict]:
        seen.append(sha)
        return [{"context": "pyforge/preflight-full", "state": "success", "description": NEW_SHAPE}]

    code = mod.main_with(
        event={"pull_request": {"head": {"sha": HEAD}, "base": {"sha": "b" * 40}}},
        changed=["src/shared/packages/pyforge-steward/src/x.py"],
        fetch=fetch,
        clock=clock.time,
        sleep=clock.sleep,
        bound_s=600,
    )

    assert code == 0 and seen == [HEAD]


def test_preflight_receipt_check_passes_off_a_pull_request() -> None:
    mod = _load()

    code = mod.main_with(
        event={},
        changed=[],
        fetch=lambda sha: [],
        clock=Clock().time,
        sleep=lambda s: None,
        bound_s=1,
    )

    assert code == 0


def test_preflight_receipt_check_reads_its_bound_from_the_environment() -> None:
    mod = _load()

    assert mod.bound_from({"PREFLIGHT_RECEIPT_WAIT": "120"}) == 120
    assert mod.bound_from({}) == 600
    assert json.loads(json.dumps(mod.CONTEXT)) == "pyforge/preflight-full"


# --- steward Story 157.3 (CAP-159, DW-steward-cursor-pilot-2026-11-30-3): the receipt names its run -----------------
# Each node runs the check through `main_with`, in-process, with a fake `gh`; the script has no catch-all, so a missing
# name raises in the test (Story 157.1, rule 4).

RUN = "3f2b8c4e-9d1a-4c6b-8e7f-0a1b2c3d4e5f"
# steward Story 117.49: the shape a run posts from then on counts the lanes it reused from an earlier green full run;
# the 2026-11-30 shape, which has no such count, is still accepted.
NEW_SHAPE = f"full run {RUN} head {HEAD} lanes 42 reused 5 proved 3 unjudged 0"
LEGACY_SHAPE = f"pr-preflight full run {RUN} head {HEAD} lanes 42 proved 3 unjudged 0"
OLD_SHAPE = "a full pr-preflight passed on this commit (42 lanes)"


def _check(description: str, capsys) -> tuple[int, str, float]:
    """``main_with`` on a pull request whose head carries one success status of the receipt's context, with
    ``description``; returns the exit code, stdout and the fake clock's time at the end."""
    mod = _load()
    clock = Clock()

    def fetch(sha: str) -> list[dict]:
        assert sha == HEAD
        return [
            {"context": "other", "state": "success", "description": NEW_SHAPE},
            {"context": "pyforge/preflight-full", "state": "pending", "description": NEW_SHAPE.replace(HEAD, "1" * 40)},
            {"context": "pyforge/preflight-full", "state": "success", "description": description},
        ]

    code = mod.main_with(
        event={"pull_request": {"head": {"sha": HEAD}, "base": {"sha": "b" * 40}}},
        changed=["src/shared/packages/pyforge-steward/src/x.py"],
        fetch=fetch,
        clock=clock.time,
        sleep=clock.sleep,
        bound_s=600,
    )
    return code, capsys.readouterr().out, clock.now


def test_157_3_check_passes_a_receipt_of_the_new_shape_on_the_head(capsys) -> None:
    code, out, now = _check(NEW_SHAPE, capsys)

    assert code == 0, out
    assert now == 0, "a receipt of the shape on the head passes at once"
    assert "::warning::" not in out


def test_157_3_check_fails_an_old_shape_receipt_at_the_bound_and_quotes_it(capsys) -> None:
    code, out, now = _check(OLD_SHAPE, capsys)

    assert code == 1
    assert now >= 600, "the step waits on to its bound"
    warnings = [line for line in out.splitlines() if line.startswith("::warning::")]
    assert len(warnings) == 1, out  # quoted once, never on every poll
    assert repr(OLD_SHAPE) in warnings[0]


def test_157_3_check_fails_a_malformed_run_id_or_another_commits_sha(capsys) -> None:
    for description in (
        NEW_SHAPE.replace(RUN, "run-1"),
        NEW_SHAPE.replace(RUN, RUN.replace("-4c6b-", "-1c6b-")),  # a uuid of another version
        NEW_SHAPE.replace(HEAD, "a" * 40),
        NEW_SHAPE.replace("lanes 42", "lanes 0"),
        NEW_SHAPE + " and more",
        f"full run {RUN} head {HEAD.upper()} lanes 42 reused 5 proved 3 unjudged 0",
        f"pr-preflight full run {RUN} head {HEAD.upper()} lanes 42 proved 3 unjudged 0",
    ):
        code, out, _now = _check(description, capsys)
        assert code == 1, description
        assert repr(description) in out, description


# --- steward Story 117.49 (CAP-159): the receipt counts the lanes it reused -----------------------------------------


def test_117_49_check_passes_the_2026_11_30_shape_beside_the_new_one(capsys) -> None:
    for description in (LEGACY_SHAPE, NEW_SHAPE):
        code, out, now = _check(description, capsys)

        assert code == 0, (description, out)
        assert now == 0 and "::warning::" not in out, description


def test_117_49_check_passes_a_run_that_reused_nothing_or_every_lane(capsys) -> None:
    for reused in (0, 42):
        code, out, _now = _check(NEW_SHAPE.replace("reused 5", f"reused {reused}"), capsys)

        assert code == 0, (reused, out)


def test_117_49_check_fails_a_reused_count_above_the_lane_count_or_not_a_number(capsys) -> None:
    for description in (
        NEW_SHAPE.replace("reused 5", "reused 43"),
        NEW_SHAPE.replace("reused 5", "reused five"),
        NEW_SHAPE.replace("reused 5", "reused -1"),
        NEW_SHAPE.replace("reused 5", "reused "),
        NEW_SHAPE.replace(" reused 5", ""),  # the new shape without its count is neither shape
        NEW_SHAPE.replace("lanes 42 reused 5", "reused 5 lanes 42"),
    ):
        code, out, now = _check(description, capsys)

        assert code == 1, description
        assert now >= 600, "the step waits on to its bound"
        assert repr(description) in out, description


def test_117_49_the_longest_new_shape_fits_githubs_140_characters(capsys) -> None:
    description = f"full run {RUN} head {HEAD} lanes 999 reused 999 proved 999 unjudged 999"

    assert len(description) <= 136 < 140
    code, out, _now = _check(description, capsys)
    assert code == 0, out
