"""``steward estate verify`` — prove a refreshed lock in a detached worktree (Story 100.4 / CAP-167)."""

from __future__ import annotations

import contextlib
import dataclasses
import fcntl
import hashlib
import json
import os
import shlex
import sys
import time
import tomllib
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Callable, Protocol

import yaml

from .estate import (
    EstateDeps,
    SubprocessRunner,
    _ensure_flag,
    _load_journal,
    _next_journal_path,
    _production_deps,
    _refusal,
    _write_journal,
)
from .estate_realize import RealizeDeps, run_probe
from .interfaces import DutyResult
from .preflight import (
    Lane,
    _announce_scratch_kept,
    _mk_scratch_root,
    _remove_scratch,
    _scratch_parent,
    list_preflight_lanes,
)
from .preflight_ci import select_lanes_for_paths
from .provision import load_pixi_environments

#: STEWRD-CAP-5's bound on the installed Guild environment, in MiB (``du -sm`` counts 1,048,576-byte
#: units): 3 GiB, raised from 2.5 GiB on the operator's ruling of 2026-12-04 (Story 163.1: 2,750 MiB after that day's
#: refresh, 240 MiB of it litellm, which headroom-ai pulls in from 0.40.0 on). 2.5 GiB had been raised from 2 GiB on
#: 2026-11-28 (Story 152.3). The row keys ``size_mb`` and ``bound_mb`` carry the same MiB.
GUILD_SIZE_BOUND_MIB = 3072
OTHER_PLATFORMS = ("osx-arm64", "win-64")
WORKTREE_REL = Path(".steward/estate-verify/worktree")
#: Story 161.1: one verify at a time. Every run uses ``WORKTREE_REL``, so a second run's ``git worktree remove --force``
#: removed the first one's worktree (seen 2026-12-04). The file is a flock sentinel and holds the holder's pid.
LOCK_REL = Path(".steward/estate-verify/lock")
VERIFY_CHANGED_PATHS = ("pixi.toml", "pixi.lock")
CI_SURFACES_REL = Path("docs/governance/ci-surfaces.yaml")

DEFAULT_TIER: tuple[str, ...] = (
    "pyforge-guild",
    "pyforge-core",
    "pyforge-testing-kit",
    "pyforge-atlas",
    "pyforge-doctor",
    "pyforge-herald",
    "pyforge-marshal",
    "pyforge-mason",
    "pyforge-scribe",
    "pyforge-steward",
    "pyforge-warden",
    "platform-ci-test",
    "pyforge-foundry-full",
)

MANUAL_ROWS: tuple[tuple[str, str, str], ...] = (
    (
        "atlas-browser-gate",
        "CI=1 pixi run --frozen -e pyforge-atlas pyforge-atlas-test",
        "pyforge-atlas",
    ),
    (
        "herald-browser-check",
        "pixi run --frozen -e pyforge-herald pyforge-herald-browser-check",
        "pyforge-herald",
    ),
    (
        "scribe-postgres",
        "pixi run -e pyforge-guild scribe-pg-up && pixi run --frozen -e pyforge-scribe pyforge-scribe-test",
        "pyforge-scribe",
    ),
)


class _Completed(Protocol):
    args: list[str] | str
    returncode: int
    stdout: str
    stderr: str


@dataclass
class VerifyDeps:
    root: Path
    runner: SubprocessRunner
    head_sha: Callable[[], str] = field(default=lambda: "deadbeef")
    platform: Callable[[], str] = field(default=lambda: "linux-64")
    flag_on: Callable[[], bool] = field(default=lambda: True)
    enforce_require: bool = True
    ci_surfaces_path: Path | None = None
    pause_overrides: dict[str, tuple[str, str]] | None = None  # lane task -> (switch, since)
    #: Story 161.1: where the children's ``TMPDIR`` goes; ``None`` is the preflight's rule (``TMPDIR`` when it is on
    #: disk, else ``~/.cache/pyforge-preflight-tmp``; Story 155.2, ruling D19).
    scratch_parent: Callable[[], Path] | None = None


def _lock_sha(root: Path) -> str:
    path = root / "pixi.lock"
    if not path.is_file():
        return "missing"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return digest[:16]


def _load_pixi_document(root: Path) -> dict[str, Any]:
    data = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}


def _env_platforms(document: dict[str, Any], env_name: str) -> frozenset[str] | None:
    raw = document.get("environments", {}).get(env_name)
    if isinstance(raw, dict):
        plats = raw.get("platforms")
        if isinstance(plats, list):
            return frozenset(str(p) for p in plats)
    return None


def _env_supported(document: dict[str, Any], env_name: str, platform: str) -> bool:
    plats = _env_platforms(document, env_name)
    if plats is None:
        return True
    return platform in plats


def _environment_holding_task(
    pixi_data: dict[str, Any],
    task: str,
    *,
    root: Path,
    prefer: tuple[str, ...] = (),
) -> str | None:
    """Resolve which ``[environments]`` row composes the feature that owns ``task``.

    A task composed into several envs (the guild tasks reach ``pyforge-foundry-full`` too) runs in
    the first ``prefer`` env that holds it, so a register test runs where its row lives.
    """
    owning_features: set[str] = set()
    for feat_name, feat in pixi_data.get("feature", {}).items():
        tasks = feat.get("tasks") if isinstance(feat, dict) else None
        if isinstance(tasks, dict) and task in tasks:
            owning_features.add(str(feat_name))
    if not owning_features:
        return None
    holding = [
        env_name
        for env_name, env_feats in load_pixi_environments(cwd=root).items()
        if owning_features.intersection(env_feats)
    ]
    for env_name in prefer:
        if env_name in holding:
            return env_name
    return holding[0] if holding else None


def _tier_environments_from_root(root: Path, *, all_envs: bool) -> list[str]:
    all_names = sorted(load_pixi_environments(cwd=root))
    if all_envs:
        return all_names
    known = set(all_names)
    return [e for e in DEFAULT_TIER if e in known]


def _du_sm_mb(runner: SubprocessRunner, path: Path, cwd: Path) -> int | None:
    proc = runner(["du", "-sm", str(path)], cwd)
    if proc.returncode != 0:
        return None
    line = (proc.stdout or "").strip().split()
    if not line:
        return None
    try:
        return int(line[0])
    except ValueError:
        return None


def _load_ci_pauses(deps: VerifyDeps) -> dict[str, tuple[str, str]]:
    if deps.pause_overrides is not None:
        return dict(deps.pause_overrides)
    if deps.ci_surfaces_path is not None:
        path = deps.ci_surfaces_path
        if not path.is_file():
            return {}
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    else:
        from pyforge.steward.shared_registries import load_ci_surfaces

        data = load_ci_surfaces(deps.root)
        if not data:
            path = deps.root / CI_SURFACES_REL
            if not path.is_file():
                return {}
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {}
    pauses: dict[str, tuple[str, str]] = {}
    for row in data.get("surfaces") or []:
        if not isinstance(row, dict):
            continue
        if str(row.get("state") or "") != "paused":
            continue
        switch = str(row.get("switch") or "")
        since = str(row.get("paused_since") or "")
        twin = str(row.get("local_twin") or "")
        job = str(row.get("job") or "")
        lane_key = twin.split()[0] if twin else job
        if lane_key:
            pauses[lane_key] = (switch, since)
    return pauses


def _remove_worktree(deps: VerifyDeps, wt: Path) -> None:
    if not wt.exists():
        return
    deps.runner(["git", "worktree", "remove", "--force", str(wt)], deps.root)


def _add_detached_worktree(deps: VerifyDeps, tip: str) -> tuple[Path, _Completed]:
    wt = deps.root / WORKTREE_REL
    wt.parent.mkdir(parents=True, exist_ok=True)
    if wt.exists():
        _remove_worktree(deps, wt)
    argv = ["git", "worktree", "add", "--detach", str(wt), tip]
    proc = deps.runner(argv, deps.root)
    return wt, proc


def _run_timed(
    deps: VerifyDeps,
    argv: list[str],
    cwd: Path,
    *,
    budget_seconds: float | None,
    started: float,
) -> tuple[_Completed | _FakeCompleted, float, str | None]:
    if budget_seconds is not None and (time.monotonic() - started) >= budget_seconds:
        return _FakeCompleted(argv, 124), 0.0, "timed-out"
    t0 = time.monotonic()
    proc = deps.runner(argv, cwd)
    elapsed = time.monotonic() - t0
    if budget_seconds is not None and elapsed > budget_seconds:
        return proc, elapsed, "timed-out"
    return proc, elapsed, None


@dataclass
class _FakeCompleted:
    args: list[str]
    returncode: int = 0
    stdout: str = ""
    stderr: str = ""


_TAIL_LINES = 15
#: Lines pixi itself prints on stderr: a task's banner and the nested-manifest warning. A task with dependencies prints a
#: banner per task, and its whole tail was banners (``sbom-laptop-gate``, 2026-12-04), so they never enter a tail.
_PIXI_NOISE_PREFIXES = ("\N{SPARKLES} Pixi task (", "WARN Using local manifest")


def _output_tail(proc: object) -> str:
    """The last lines a red step printed, so a journal row says why it failed (Story 161.1: pixi's own banners and
    blank lines left out)."""
    lines = [
        line.rstrip()
        for part in (getattr(proc, "stdout", "") or "", getattr(proc, "stderr", "") or "")
        for line in part.splitlines()
        if line.strip() and not line.strip().startswith(_PIXI_NOISE_PREFIXES)
    ]
    return "\n".join(lines[-_TAIL_LINES:])


def _row_verdict(exit_code: int, *, special: str | None = None) -> str:
    if special:
        return special
    return "ok" if exit_code == 0 else "red"


def _platform_status(
    *,
    run_platform: str,
    lock_check_ok: bool,
    lock_sha: str,
) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    out[run_platform] = {
        "lock_sha": lock_sha,
        "verdict": "confirmed" if lock_check_ok else "unsolved",
    }
    for plat in OTHER_PLATFORMS:
        out[plat] = {
            "lock_sha": lock_sha,
            "verdict": "lock-solved" if lock_check_ok else "unsolved",
        }
    return out


def _with_dependencies(chosen: list[tuple[str, str]], lanes: list[Lane]) -> list[tuple[str, str]]:
    """``chosen`` and every lane they depend on, dependencies first in the lane list's order (herald Story 45.1's
    review). Each lane runs with ``--skip-deps``, so a lane it depends on runs as a row of its own before it; a
    ``--lane`` filter that ran the lane alone dropped them (``pages-build`` without ``docs-site-install``). A chosen
    lane the list does not hold keeps its place after them."""
    by_key = {(lane.task, lane.environment): lane for lane in lanes}
    needed: set[tuple[str, str]] = set()
    stack = list(chosen)
    while stack:
        key = stack.pop()
        if key in needed:
            continue
        needed.add(key)
        if key in by_key:
            stack.extend(by_key[key].depends_on)
    ordered = [key for key in by_key if key in needed]
    return ordered + [key for key in dict.fromkeys(chosen) if key not in by_key]


@contextlib.contextmanager
def _verify_lock(root: Path) -> Iterator[str | None]:
    """Hold ``LOCK_REL`` for one verify: yields ``None`` when this run holds it, else what the file says of the holder."""
    path = root / LOCK_REL
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8") as handle:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            handle.seek(0)
            yield handle.read().strip() or "unknown"
            return
        try:
            handle.seek(0)
            handle.truncate()
            handle.write(f"pid {os.getpid()}\n")
            handle.flush()
            yield None
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


@contextlib.contextmanager
def _children_tmpdir(scratch: Path) -> Iterator[None]:
    """Every child of the run sees ``TMPDIR=scratch`` (Story 161.1); the caller's value comes back afterwards.

    herald's built-site tests fail with their scratch on tmpfs (2026-12-04: ``No cached compile metadata found``), the
    trap the preflight's own scratch avoids (``preflight._scratch_parent``). The runner passes no environment, so the
    children inherit this process's, which is set for the run and restored after it."""
    prior = os.environ.get("TMPDIR")
    os.environ["TMPDIR"] = str(scratch)
    try:
        yield
    finally:
        if prior is None:
            os.environ.pop("TMPDIR", None)
        else:
            os.environ["TMPDIR"] = prior


def run_verify(
    deps: VerifyDeps,
    *,
    env_filter: str | None,
    lane_filter: str | None,
    probe_filter: str | None,
    all_envs: bool,
    keep: bool,
    ignore_ci_pauses: bool,
    budget_minutes: float | None,
) -> DutyResult:
    estate = EstateDeps(
        root=deps.root,
        runner=deps.runner,
        head_sha=deps.head_sha,
        platform=deps.platform,
        flag_on=deps.flag_on,
        enforce_require=deps.enforce_require,
    )
    refused = _ensure_flag(estate)
    if refused is not None:
        return refused
    with _verify_lock(deps.root) as holder:
        if holder is not None:
            return _refusal(f"estate verify: refused — another estate verify holds {LOCK_REL} ({holder})")
        parent = (
            deps.scratch_parent() if deps.scratch_parent is not None else _scratch_parent(os.environ, Path.home(), None)
        )
        # The preflight's own scratch maker, so the name is one platform-ci-local recognises when it reclaims a
        # Postgres an interrupted run left (``_is_leftover_preflight_postgres``); kept after a red run, like the
        # preflight's, since a red row's log (``platform-ci-local``'s ``WORK``) lives in it.
        scratch = _mk_scratch_root(parent)
        result: DutyResult | None = None
        try:
            with _children_tmpdir(scratch):
                result = _run_verify_locked(
                    deps,
                    env_filter=env_filter,
                    lane_filter=lane_filter,
                    probe_filter=probe_filter,
                    all_envs=all_envs,
                    keep=keep,
                    ignore_ci_pauses=ignore_ci_pauses,
                    budget_minutes=budget_minutes,
                )
        finally:
            if result is not None and result.ok:
                _remove_scratch(scratch)
            else:
                _announce_scratch_kept(scratch)
        assert result is not None  # the try block returned or raised
        if not result.ok:
            result = dataclasses.replace(result, summary=f"{result.summary}\nscratch kept at {scratch}")
        return result


def _run_verify_locked(
    deps: VerifyDeps,
    *,
    env_filter: str | None,
    lane_filter: str | None,
    probe_filter: str | None,
    all_envs: bool,
    keep: bool,
    ignore_ci_pauses: bool,
    budget_minutes: float | None,
) -> DutyResult:
    run_platform = deps.platform()
    document = _load_pixi_document(deps.root)
    budget_seconds = budget_minutes * 60.0 if budget_minutes is not None else None
    rows: list[dict[str, Any]] = []
    any_red = False
    prev_guild_mb: int | None = None

    tip = deps.head_sha()
    wt, wt_proc = _add_detached_worktree(deps, tip)
    rows.append(
        {
            "kind": "worktree",
            "platform": run_platform,
            "verdict": _row_verdict(wt_proc.returncode),
            "exit": wt_proc.returncode,
            "seconds": 0.0,
            "argv": list(wt_proc.args) if isinstance(wt_proc.args, list) else [str(wt_proc.args)],
        }
    )
    if wt_proc.returncode != 0:
        any_red = True
        return _finish_verify(
            deps,
            rows=rows,
            any_red=True,
            run_platform=run_platform,
            lock_check_ok=False,
            keep=keep,
            wt=wt,
            summary="estate verify: git worktree add failed",
        )

    lock_argv = ["pixi", "lock", "--check"]
    lock_proc = deps.runner(lock_argv, wt)
    lock_check_ok = lock_proc.returncode == 0
    lock_sha = _lock_sha(deps.root)
    rows.append(
        {
            "kind": "lock-check",
            "platform": run_platform,
            "verdict": "ok" if lock_check_ok else "red",
            "exit": lock_proc.returncode,
            "seconds": 0.0,
            "argv": lock_argv,
        }
    )
    if not lock_check_ok:
        any_red = True

    for plat in OTHER_PLATFORMS:
        rows.append(
            {
                "kind": "platform",
                "name": plat,
                "platform": plat,
                "verdict": "lock-solved" if lock_check_ok else "unsolved",
                "exit": 0,
                "seconds": 0.0,
            }
        )

    scoped = bool(env_filter or lane_filter or probe_filter)
    run_full = not scoped

    env_names = _tier_environments_from_root(deps.root, all_envs=all_envs)
    if env_filter:
        env_names = [e for e in env_names if e == env_filter]
    elif not run_full:
        env_names = []

    install_started = time.monotonic()
    for env_name in env_names:
        if not _env_supported(document, env_name, run_platform):
            rows.append(
                {
                    "kind": "environment",
                    "name": env_name,
                    "platform": run_platform,
                    "verdict": "lock-solved",
                    "exit": 0,
                    "seconds": 0.0,
                    "size_delta_mb": None,
                }
            )
            continue
        argv = ["pixi", "install", "--frozen", "-e", env_name]
        proc, seconds, special = _run_timed(deps, argv, wt, budget_seconds=budget_seconds, started=install_started)
        verdict = _row_verdict(proc.returncode, special=special)
        if verdict != "ok":
            any_red = True
        size_delta: int | None = None
        if env_name == "pyforge-guild":
            # The env, not .pixi: .pixi/bld holds pixi-build's cache for the path-dependency
            # packages (about 1 GB), which is not the install footprint STEWRD-CAP-5 bounds.
            guild_mb = _du_sm_mb(deps.runner, wt / ".pixi" / "envs" / "pyforge-guild", wt)
            if guild_mb is not None:
                if prev_guild_mb is not None:
                    size_delta = guild_mb - prev_guild_mb
                prev_guild_mb = guild_mb
                rows.append(
                    {
                        "kind": "guild-bound",
                        "platform": run_platform,
                        "verdict": "ok" if guild_mb <= GUILD_SIZE_BOUND_MIB else "red",
                        "exit": 0 if guild_mb <= GUILD_SIZE_BOUND_MIB else 1,
                        "seconds": 0.0,
                        "size_mb": guild_mb,
                        "bound_mb": GUILD_SIZE_BOUND_MIB,
                    }
                )
                if guild_mb > GUILD_SIZE_BOUND_MIB:
                    any_red = True
        rows.append(
            {
                "kind": "environment",
                "name": env_name,
                "platform": run_platform,
                "verdict": verdict,
                "exit": proc.returncode,
                "seconds": round(seconds, 3),
                "size_delta_mb": size_delta,
                "argv": argv,
                "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
            }
        )

    pixi_data = document
    pauses = _load_ci_pauses(deps)
    #: (task, environment) -> the row of each lane this run ran, so a register test that is the same task in the same
    #: environment reuses its verdict instead of running it again (Story 161.1: ``platform-ci-local-test``).
    lane_rows: dict[tuple[str, str], dict[str, Any]] = {}
    if run_full or lane_filter:
        try:
            # pr-preflight runs from -e pyforge-guild (the pre-push hook); a lane with no
            # explicit env runs there, not in the pyforge-steward env verify runs from.
            lanes = list_preflight_lanes(pixi_data, invoking_env="pyforge-guild")
        except Exception:  # noqa: BLE001
            lanes = []
        selection = select_lanes_for_paths(deps.root, lanes, pixi_data, VERIFY_CHANGED_PATHS)
    else:
        selection = None

    if selection is not None:
        chosen = [
            (verdict.task, verdict.environment)
            for verdict in selection.verdicts
            if verdict.selected and (not lane_filter or verdict.task == lane_filter)
        ]
        for task, environment in _with_dependencies(chosen, lanes):
            lane = Lane(task, environment, ())
            pause = pauses.get(lane.task)
            if pause and not ignore_ci_pauses:
                switch, since = pause
                rows.append(
                    {
                        "kind": "lane",
                        "name": lane.task,
                        "environment": lane.environment,
                        "platform": run_platform,
                        "verdict": f"skipped: paused in CI ({switch} since {since})",
                        "exit": 0,
                        "seconds": 0.0,
                    }
                )
                continue
            argv = [
                "pixi",
                "run",
                "--frozen",
                "--skip-deps",
                "-e",
                lane.environment,
                lane.task,
            ]
            proc, seconds, special = _run_timed(deps, argv, wt, budget_seconds=budget_seconds, started=install_started)
            verdict_s = _row_verdict(proc.returncode, special=special)
            if verdict_s not in ("ok", "lock-solved"):
                any_red = True
            lane_row: dict[str, Any] = {
                "kind": "lane",
                "name": lane.task,
                "environment": lane.environment,
                "platform": run_platform,
                "verdict": verdict_s,
                "exit": proc.returncode,
                "seconds": round(seconds, 3),
                "argv": argv,
                "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
            }
            rows.append(lane_row)
            lane_rows[(lane.task, lane.environment)] = lane_row

    if run_full and (lane_filter is None or lane_filter == "sbom-laptop-gate"):
        argv = ["pixi", "run", "--frozen", "-e", "pyforge-foundry-full", "sbom-laptop-gate"]
        proc, seconds, special = _run_timed(deps, argv, wt, budget_seconds=budget_seconds, started=install_started)
        verdict_s = _row_verdict(proc.returncode, special=special)
        if verdict_s != "ok":
            any_red = True
        rows.append(
            {
                "kind": "lane",
                "name": "sbom-laptop-gate",
                "environment": "pyforge-foundry-full",
                "platform": run_platform,
                "verdict": verdict_s,
                "exit": proc.returncode,
                "seconds": round(seconds, 3),
                "argv": argv,
                "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
            }
        )

    if run_full and (lane_filter is None or lane_filter == "verify-env"):
        # verify-env checks it runs in `cfe` (steward Story 159.4); pyforge-foundry-full composes the same task.
        verify_env = _environment_holding_task(pixi_data, "verify-env", root=deps.root, prefer=("cfe",))
        if verify_env is not None:
            argv = ["pixi", "run", "--frozen", "-e", verify_env, "verify-env"]
            proc, seconds, special = _run_timed(deps, argv, wt, budget_seconds=budget_seconds, started=install_started)
            verdict_s = _row_verdict(proc.returncode, special=special)
            if verdict_s != "ok":
                any_red = True
            rows.append(
                {
                    "kind": "lane",
                    "name": "verify-env",
                    "environment": verify_env,
                    "platform": run_platform,
                    "verdict": verdict_s,
                    "exit": proc.returncode,
                    "seconds": round(seconds, 3),
                    "argv": argv,
                    "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
                }
            )

    if run_full and (lane_filter is None or lane_filter == "pin-fan-out"):
        argv = [sys.executable, "scripts/pin_policy_check.py", "--fan-out", "--json"]
        proc, seconds, special = _run_timed(deps, argv, wt, budget_seconds=budget_seconds, started=install_started)
        verdict_s = _row_verdict(proc.returncode, special=special)
        if verdict_s != "ok":
            any_red = True
        rows.append(
            {
                "kind": "lane",
                "name": "pin-fan-out",
                "environment": "pyforge-guild",
                "platform": run_platform,
                "verdict": verdict_s,
                "exit": proc.returncode,
                "seconds": round(seconds, 3),
                "argv": argv,
                "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
            }
        )

    if run_full and lane_filter is None:
        for name, command, plat in MANUAL_ROWS:
            rows.append(
                {
                    "kind": "lane",
                    "name": name,
                    "platform": plat,
                    "verdict": "manual",
                    "command": command,
                    "exit": None,
                    "seconds": 0.0,
                }
            )

    realize = RealizeDeps(
        root=wt,
        runner=deps.runner,
        flag_on=deps.flag_on,
        enforce_require=False,
        platform=deps.platform,
    )
    root_realize = RealizeDeps(
        root=deps.root,
        runner=deps.runner,
        flag_on=deps.flag_on,
        enforce_require=False,
        platform=deps.platform,
    )
    register_path = deps.root / "docs/governance/realization-register.yaml"
    register: dict[str, Any] = {}
    if register_path.is_file():
        register = yaml.safe_load(register_path.read_text(encoding="utf-8")) or {}
    by_pkg = {str(r["package"]): r for r in (register.get("rows") or []) if isinstance(r, dict) and r.get("package")}
    tests_seen: set[str] = set()
    if not run_full and not probe_filter:
        by_pkg = {}
    for pkg, row in sorted(by_pkg.items()):
        if probe_filter and pkg != probe_filter:
            continue
        row_env = str(row.get("env") or "pyforge-guild")
        # A kit item (the caveman skill, the codegraph index) is state of the checkout,
        # which a fresh verify worktree never carries: probe it in the real checkout.
        is_kit = row.get("class") == "kit"
        probe_deps = root_realize if is_kit else realize
        probe_root = deps.root if is_kit else wt
        # An env is installed once pixi wrote its conda-meta history; `pixi run --as-is`
        # can leave an empty env directory behind without installing anything.
        if not (probe_root / ".pixi" / "envs" / row_env / "conda-meta" / "history").is_file():
            # A probe never installs its env (Story 100.7), so a row whose env this
            # verify did not install cannot read live or stale here: say so, never red.
            rows.append(
                {
                    "kind": "probe",
                    "name": pkg,
                    "platform": run_platform,
                    "verdict": f"skipped: {row_env} not installed (verify --all installs every env)",
                    "exit": 0,
                    "seconds": 0.0,
                }
            )
            state = "skipped"
        else:
            state = run_probe(probe_deps, row, package=pkg)
            if state in ("stale", "missing"):
                any_red = True
            rows.append(
                {
                    "kind": "probe",
                    "name": pkg,
                    "platform": run_platform,
                    "verdict": state,
                    "exit": 0 if state == "live" else 1,
                    "seconds": 0.0,
                }
            )
        tests = row.get("test") or []
        if isinstance(tests, str):
            tests = [tests]
        for test_name in tests:
            t = str(test_name)
            if t in tests_seen:
                continue
            tests_seen.add(t)
            if lane_filter and t != lane_filter:
                continue
            words = shlex.split(t)
            # Run the test in an env that holds its task (pyforge-steward-test is a
            # pyforge-steward task, platform-ci-local a Guild one), preferring the
            # row's env, then pyforge-guild; a task no env holds runs in the row's env.
            row_env = str(row.get("env") or "pyforge-guild")
            test_env = (
                _environment_holding_task(pixi_data, words[0], root=deps.root, prefer=(row_env, "pyforge-guild"))
                if words
                else None
            )
            argv = ["pixi", "run", "--frozen", "-e", test_env or row_env, *words]
            # Kit items (caveman skill, codegraph index) live in the real checkout, as their probes do.
            test_cwd = deps.root if row.get("class") == "kit" else wt
            ran = lane_rows.get((words[0], test_env or row_env)) if len(words) == 1 and test_cwd == wt else None
            if ran is not None:
                rows.append(
                    {
                        "kind": "register-test",
                        "name": t,
                        "package": pkg,
                        "platform": run_platform,
                        "verdict": ran["verdict"],
                        "exit": ran["exit"],
                        "seconds": 0.0,
                        "argv": argv,
                        "output_tail": ran["output_tail"],
                        "reused": f"lane {ran['name']} in {ran['environment']}",
                    }
                )
                continue
            proc, seconds, special = _run_timed(
                deps, argv, test_cwd, budget_seconds=budget_seconds, started=install_started
            )
            verdict_s = _row_verdict(proc.returncode, special=special)
            if verdict_s != "ok":
                any_red = True
            rows.append(
                {
                    "kind": "register-test",
                    "name": t,
                    "package": pkg,
                    "platform": run_platform,
                    "verdict": verdict_s,
                    "exit": proc.returncode,
                    "seconds": round(seconds, 3),
                    "argv": argv,
                    "output_tail": _output_tail(proc) if proc.returncode != 0 else None,
                }
            )

    platform_block = _platform_status(
        run_platform=run_platform,
        lock_check_ok=lock_check_ok,
        lock_sha=lock_sha,
    )
    summary = "estate verify: " + ("FAIL" if any_red else "ok")
    if keep:
        summary += f"; worktree kept at {wt.relative_to(deps.root)}"
    return _finish_verify(
        deps,
        rows=rows,
        any_red=any_red,
        run_platform=run_platform,
        lock_check_ok=lock_check_ok,
        keep=keep,
        wt=wt,
        summary=summary,
        platform_block=platform_block,
        lock_sha=lock_sha,
    )


def _finish_verify(
    deps: VerifyDeps,
    *,
    rows: list[dict[str, Any]],
    any_red: bool,
    run_platform: str,
    lock_check_ok: bool,
    keep: bool,
    wt: Path,
    summary: str,
    platform_block: dict[str, dict[str, str]] | None = None,
    lock_sha: str = "",
) -> DutyResult:
    if not keep:
        _remove_worktree(deps, wt)
    verify_block = {
        "platforms": platform_block
        or _platform_status(run_platform=run_platform, lock_check_ok=lock_check_ok, lock_sha=lock_sha),
        "rows": rows,
    }
    from .estate import _list_journals

    journals = _list_journals(deps.root)
    if journals:
        # The verify block belongs to the refresh it verifies: the latest journal.
        journal_path = journals[-1]
        try:
            journal = json.loads(journal_path.read_text(encoding="utf-8"))
        except OSError, json.JSONDecodeError:
            journal = None
        if isinstance(journal, dict):
            journal["verify"] = verify_block
            _write_journal(journal_path, journal, deps.root)
            return DutyResult(
                ok=not any_red,
                summary=f"{summary}\njournal → {journal_path.relative_to(deps.root)}",
                details={"journal_path": str(journal_path), "verify": verify_block},
            )
    journal_path = _next_journal_path(deps.root, today=date.today())
    journal = {
        "base_sha": deps.head_sha(),
        "result_sha": deps.head_sha(),
        "platform": run_platform,
        "command": "estate verify",
        "moves": [],
        "losses_restored": [],
        "fan_out": {"ok": True, "findings": []},
        "realize_due": [],
        "transitive": False,
        "bmad": {"pinned": "unknown", "installed": "unknown", "latest": "unknown", "applied": False},
        "steps": [],
        "realize": {},
        "reconcile": {},
        "verify": verify_block,
    }
    _write_journal(journal_path, journal, deps.root)
    return DutyResult(
        ok=not any_red,
        summary=f"{summary}\njournal → {journal_path.relative_to(deps.root)}",
        details={"journal_path": str(journal_path), "verify": verify_block},
    )


def production_verify_deps(root: Path) -> VerifyDeps:
    base = _production_deps(root)
    return VerifyDeps(
        root=root,
        runner=base.runner,
        head_sha=base.head_sha,
        platform=base.platform,
        flag_on=base.flag_on,
        enforce_require=base.enforce_require,
    )


def format_status_platforms(journal: dict[str, Any]) -> list[str]:
    verify = journal.get("verify") or {}
    platforms = verify.get("platforms") or {}
    lines: list[str] = []
    for plat in sorted(platforms):
        entry = platforms[plat]
        if not isinstance(entry, dict):
            continue
        lines.append(f"{plat}: lock_sha={entry.get('lock_sha')} verdict={entry.get('verdict')}")
    return lines


def load_latest_verify_platforms(root: Path) -> dict[str, dict[str, str]]:
    from .estate import _list_journals

    journals = _list_journals(root)
    for path in reversed(journals):
        doc = _load_journal(path)
        verify = doc.get("verify") or {}
        plats = verify.get("platforms")
        if isinstance(plats, dict) and plats:
            out: dict[str, dict[str, str]] = {}
            for key, val in plats.items():
                if isinstance(val, dict):
                    out[str(key)] = {str(k): str(v) for k, v in val.items()}
            if out:
                return out
    return {}
