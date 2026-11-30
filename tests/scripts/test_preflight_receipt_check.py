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
                {"context": "pyforge/preflight-full", "state": "success"},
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
        return [{"context": "pyforge/preflight-full", "state": "success"}]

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
