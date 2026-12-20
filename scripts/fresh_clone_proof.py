#!/usr/bin/env python3
"""Prove that a fresh clone with an empty Tier 3 passes the checks that read Tier 3 and can dispatch, land and mark a
ticket (steward Story 165.12, STEWRD-CAP-194; operator rulings 2026-12-07 (ae): 'Stays, add fresh-machine Story
(Recommended)' and (bf): 'Confirm all seven (Recommended)').

Tier 3 is each station's gitignored folder that ``pyforge.core.planning_store.execution_dir`` names. A clone carries
none of it, so a second developer, CI or an agent on a fresh machine starts with it empty. The proof:

1. makes a disposable clone of the source checkout's ``HEAD``: a local bare repository holds that commit as ``main``
   and is the clone's ``origin``; no Tier-3 folder exists in the clone, or the proof stops with a finding;
2. runs, in the clone, each ``[[check]]`` of the tracked list ``LIST_REL`` (the gates, detectors and steward duties
   that read or write Tier 3) and reports each exit code; an output line that names a Tier-3 path and says it is
   missing (``MISSING_WORD``: no such file, not found, missing, does not exist, ...) is a finding, and so is any line
   that names a station's Tier-3 folder by its path in the output of a check that exits non-zero, or a check that
   never exits (a timeout, a command that is not there);
3. unless ``--skip-dispatch``: commits one fixture ticket, built by the testing kit (marshal's Story 139.3), into the
   clone's steward initiative and pushes it to ``origin``; asks ``marshal factory drain --plan`` about it (a check
   verb: it launches nothing); dispatches it in-process through marshal's own
   ``factory dispatch`` body (``dispatch_once``) under the station policy, with two doubles: ``FixtureSession`` stands
   in for the model session (it writes the plan ``built`` and commits it) and ``ProofProcess`` keeps the detached
   supervisor from starting; lands it by a fast-forward push of the dispatch branch to ``origin``'s ``main``, which
   stands in for GitHub merging the pull request; marks it through marshal's landing write
   (``mark_plan_done_on_origin_main``: ``tickets.py mark`` in a throwaway worktree of ``origin/main``, Story 139.6);
   pulls, and reads the plan's status on the clone's ``main``;
4. holds that ``git status --porcelain`` in the clone is empty and lists every new ignored path, each under a Tier-3
   folder or another ignored path.

It writes only inside its own temporary directory (``--workdir`` names where that directory is made); it reads the
source checkout and never writes there. Children and the dispatch run with ``PYTHONDONTWRITEBYTECODE=1`` and with
``BMAD_LOOP_HOME_ROOT`` naming an empty folder of its own, so no real loop home is read. ``--keep`` keeps the
directory; the record is printed (``--json`` for the whole of it) and written as ``record.json`` inside it.

``--check-list`` instead holds the tracked list complete: every tracked file the search (its ``[search]`` table) finds
has a ``[[reader]]`` row, every row names such a file, and each row's ``handling`` is one the list allows.

Exit 0: the proof holds (or the list is complete). Exit 1: a finding, each named. Exit 2: it could not run (not a git
work tree, a list that does not parse, a git step that failed, or a switch on that would start a paid review session).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from collections.abc import Callable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path

from pyforge.core import loop_home, planning_store
from pyforge.core.roster import STATIONS, long_form

EXIT_OK = 0
EXIT_FINDING = 1
EXIT_CANNOT_RUN = 2

#: The tracked list of what reads or writes Tier 3, relative to a checkout's root.
LIST_REL = "docs/foundry/tier3-readers.toml"

#: The station whose initiative takes the fixture ticket.
FIXTURE_STATION = "steward"
FIXTURE_EPIC = "The fresh-clone proof"
FIXTURE_TITLE = "The fresh-clone proof fixture ticket"
#: The one path the fixture ticket's story declares as its surface, and the one file its session double writes.
FIXTURE_SURFACE = "docs/foundry/fresh-clone-proof-fixture.txt"

HANDLINGS = ("creates", "degrades", "repaired", "inert")
TOUCHES = ("reads", "writes", "both", "inert")
CHECK_TIMEOUT_S = 900

#: The name of each station's Tier-3 folder, as the resolver gives it.
TIER3_NAME = planning_store.execution_dir(Path("."), STATIONS[0]).name
#: Each station's Tier-3 folder as a relative path, as the resolver gives it.
TIER3_PATHS = tuple(
    planning_store.execution_dir(Path("."), station).as_posix() for station in STATIONS
)
#: A word that makes a line naming a Tier-3 path a finding or an error that names it missing.
MISSING_WORD = re.compile(
    r"(?i)(no such file|filenotfounderror|not found|\bmissing\b|does not exist|\babsent\b|enoent|"
    r"cannot (open|read|find)|could not (open|read|find))"
)


class ProofError(Exception):
    """The proof cannot run (exit 2)."""


def _run(
    argv: Sequence[str],
    *,
    cwd: Path | None = None,
    env: Mapping[str, str] | None = None,
    timeout: float | None = None,
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        list(argv),
        check=False,
        cwd=cwd,
        env=None if env is None else dict(env),
        capture_output=True,
        text=True,
        timeout=timeout,
    )


def git(repo: Path, *args: str) -> str:
    result = _run(["git", "-C", str(repo), *args])
    if result.returncode != 0:
        raise ProofError(f"git {' '.join(args)} in {repo}: {result.stderr.strip()}")
    return result.stdout


# -- the tracked list -----------------------------------------------------------------------------------------------


def load_list(root: Path) -> dict:
    path = root / LIST_REL
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ProofError(f"{LIST_REL}: {exc}") from exc
    search = data.get("search")
    if (
        not isinstance(search, dict)
        or not search.get("terms")
        or not search.get("include")
    ):
        raise ProofError(
            f"{LIST_REL}: a [search] table with `terms` and `include` is required"
        )
    for check in data.get("check", []):
        if (
            not check.get("name")
            or not isinstance(check.get("argv"), list)
            or not check["argv"]
        ):
            raise ProofError(
                f"{LIST_REL}: every [[check]] needs a `name` and a non-empty `argv` list"
            )
    return data


def search(root: Path, spec: Mapping[str, object]) -> set[str]:
    """The tracked files under ``root`` that name a search term, within the list's include and exclude globs."""
    argv = ["git", "-C", str(root), "grep", "-l", "-I", "-F"]
    for term in spec["terms"]:  # type: ignore[union-attr]
        argv += ["-e", str(term)]
    argv.append("--")
    argv += [f":(glob){pattern}" for pattern in spec["include"]]  # type: ignore[union-attr]
    argv += [f":(exclude,glob){pattern}" for pattern in spec.get("exclude", [])]  # type: ignore[union-attr]
    result = _run(argv)
    if result.returncode not in (0, 1):
        raise ProofError(f"git grep in {root}: {result.stderr.strip()}")
    return {line for line in result.stdout.splitlines() if line}


def check_list(root: Path) -> list[str]:
    """Findings that keep the tracked list from naming every reader and writer of Tier 3 the search finds."""
    data = load_list(root)
    findings: list[str] = []
    rows: dict[str, dict] = {}
    for row in data.get("reader", []):
        path = str(row.get("path", ""))
        if path in rows:
            findings.append(f"{LIST_REL}: {path} is listed twice")
        rows[path] = row
        handling, touch = row.get("handling"), row.get("touch")
        if handling not in HANDLINGS:
            findings.append(
                f"{LIST_REL}: {path}: handling {handling!r} is not one of {', '.join(HANDLINGS)}"
            )
        if touch not in TOUCHES:
            findings.append(
                f"{LIST_REL}: {path}: touch {touch!r} is not one of {', '.join(TOUCHES)}"
            )
        if handling == "repaired" and not row.get("story"):
            findings.append(
                f"{LIST_REL}: {path}: a repaired row names the Story that repairs it (`story`)"
            )
        if not row.get("evidence"):
            findings.append(
                f"{LIST_REL}: {path}: a row gives its `evidence` (path:line and why)"
            )
    found = search(root, data["search"])
    for path in sorted(found - rows.keys()):
        findings.append(f"{path}: names a Tier-3 path and has no row in {LIST_REL}")
    for path in sorted(rows.keys() - found):
        findings.append(
            f"{LIST_REL}: {path} no longer names a Tier-3 path (or is not tracked): remove its row"
        )
    return findings


# -- the clone ------------------------------------------------------------------------------------------------------


def make_clone(source: Path, workdir: Path) -> tuple[str, Path, Path]:
    """``(commit, origin, clone)``: a bare ``origin`` whose ``main`` is ``source``'s ``HEAD``, and a clone of it."""
    sha = git(source, "rev-parse", "HEAD").strip()
    origin, clone = workdir / "origin.git", workdir / "clone"
    git(workdir, "init", "-q", "--bare", "-b", "main", str(origin))
    git(origin, "fetch", "-q", "--no-tags", str(source), "HEAD:refs/heads/main")
    if git(origin, "rev-parse", "refs/heads/main").strip() != sha:
        raise ProofError(f"origin's main is not {sha}")
    git(workdir, "clone", "-q", str(origin), str(clone))
    hooks = workdir / "no-hooks"
    hooks.mkdir()
    for key, value in (
        ("user.name", "Fresh-clone proof"),
        ("user.email", "fresh-clone-proof@example.invalid"),
        ("core.hooksPath", str(hooks)),
        ("commit.gpgsign", "false"),
    ):
        git(clone, "config", key, value)
    return sha, origin, clone


def tier3_dirs(root: Path) -> list[Path]:
    return [planning_store.execution_dir(root, station) for station in STATIONS]


def tier3_files(root: Path) -> list[str]:
    files: list[str] = []
    for folder in tier3_dirs(root):
        if folder.is_dir() or folder.is_symlink():
            files.append(folder.relative_to(root).as_posix() + "/")
            files += sorted(
                p.relative_to(root).as_posix()
                for p in folder.rglob("*")
                if not p.is_dir()
            )
    return files


def ignored(root: Path) -> set[str]:
    out = git(root, "status", "--porcelain", "--ignored", "--untracked-files=all")
    return {line[3:] for line in out.splitlines() if line.startswith("!! ")}


def proof_environ(workdir: Path) -> dict[str, str]:
    """What every child and the in-process dispatch run with: no bytecode written beside the sources they import, and
    the loop-home root (``BMAD_LOOP_HOME_ROOT``) an empty folder of the proof's own, so nothing reads a real loop home
    (a fresh machine has none)."""
    return {
        "PYTHONDONTWRITEBYTECODE": "1",
        loop_home.ENV_LOOP_HOME_ROOT: str(workdir / "loop-homes"),
    }


def child_env(workdir: Path, extra: Mapping[str, str] | None = None) -> dict[str, str]:
    env = dict(os.environ)
    env.update(proof_environ(workdir))
    env.update(extra or {})
    return env


def tier3_findings(text: str, *, failed: bool = False) -> list[str]:
    """The lines of ``text`` that name a Tier-3 path and say it is missing. When the command that printed them
    ``failed`` (a non-zero exit), a line that names a station's Tier-3 folder by its path (``TIER3_PATHS``) counts in
    whatever words: a reader that cannot use an absent folder has its own way to say so (``MISSING_WORD`` knows only
    some of them). A failing check that says the folder's bare name in passing, as a deferral's quoted text does, is
    not a finding."""
    return [
        line.strip()
        for line in text.splitlines()
        if (TIER3_NAME in line and MISSING_WORD.search(line))
        or (failed and any(path in line for path in TIER3_PATHS))
    ]


def run_checks(
    clone: Path, workdir: Path, checks: Sequence[Mapping[str, object]]
) -> list[dict]:
    results = []
    for check in checks:
        argv = [str(token) for token in check["argv"]]  # type: ignore[union-attr]
        if argv[0] == "python":
            argv[0] = sys.executable
        started = time.monotonic()
        try:
            done = _run(
                argv,
                cwd=clone,
                env=child_env(workdir, check.get("env")),  # type: ignore[arg-type]
                timeout=float(check.get("timeout", CHECK_TIMEOUT_S)),
            )  # type: ignore[arg-type]
            code, output = done.returncode, done.stdout + done.stderr
        except subprocess.TimeoutExpired as exc:
            code, output = None, f"timed out after {exc.timeout}s"
        except OSError as exc:
            code, output = None, f"could not run: {exc}"
        results.append(
            {
                "name": check["name"],
                "argv": [str(token) for token in check["argv"]],  # type: ignore[union-attr]
                "exit": code,
                "seconds": round(time.monotonic() - started, 1),
                "findings": tier3_findings(output, failed=code != 0)[:20],
                # a check that never exited (a timeout, a command that is not there) has no exit code to judge
                "error": output if code is None else None,
            }
        )
    return results


# -- the dispatch, the landing and the mark -------------------------------------------------------------------------


@contextmanager
def _inside(clone: Path, environ: Mapping[str, str]) -> Iterator[None]:
    cwd, saved = Path.cwd(), {key: os.environ.get(key) for key in environ}
    os.chdir(clone)
    os.environ.update(environ)
    try:
        yield
    finally:
        os.chdir(cwd)
        for key, value in saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def readiness_challenge_on(
    clone: Path, flag_on: Callable[[str], bool], keys: Sequence[str]
) -> bool:
    """True when every switch of ``keys`` reads on in ``clone``. The flag tree is found from the working directory
    upward, so the read happens inside the clone: the dispatch that follows runs there, and the caller's own tree
    (this checkout, where a switch may be on) is not the one it would read."""
    with _inside(clone, {}):
        return all(flag_on(key) for key in keys)


def _dead_pid() -> int:
    child = subprocess.Popen([sys.executable, "-c", ""])
    child.wait()
    return child.pid


def _seed_fixture(clone: Path, workdir: Path) -> str:
    """Commit one kit-built fixture ticket into the clone's steward initiative, push it, and return its reference."""
    from pyforge.testing_kit import ticket_store as kit

    folder = planning_store.initiative_dir(clone, FIXTURE_STATION)
    breakdown = folder / "tickets" / "tickets.toml"
    text = breakdown.read_text(encoding="utf-8")
    epic_id = (
        max(
            (int(epic["id"]) for epic in tomllib.loads(text).get("epic", [])), default=0
        )
        + 1
    )
    story = {"surface": [FIXTURE_SURFACE], "difficulty": "low"}
    built = kit.build_store(
        workdir / "fixture",
        [
            kit.Initiative(
                FIXTURE_STATION,
                epics=(
                    kit.Epic(
                        epic_id,
                        FIXTURE_EPIC,
                        entries=(kit.Entry(1, FIXTURE_TITLE, story=story),),
                    ),
                ),
            )
        ],
    )
    epic_folder = built.epics[f"{FIXTURE_STATION}:{epic_id}"]
    shutil.copytree(epic_folder, folder / "tickets" / epic_folder.name)
    table = (built.initiatives[FIXTURE_STATION] / "tickets" / "tickets.toml").read_text(
        encoding="utf-8"
    )
    breakdown.write_text(text.rstrip("\n") + "\n\n" + table, encoding="utf-8")
    git(clone, "add", "-A")
    git(clone, "commit", "-q", "-m", "Add the fresh-clone proof's fixture ticket")
    git(clone, "push", "-q", "origin", "main")
    return f"{epic_id}.1"


def _plan_status(plan: Path) -> str | None:
    match = (
        re.search(
            r'(?m)^status:\s*"?([^"\n]*?)"?\s*$', plan.read_text(encoding="utf-8")
        )
        if plan.is_file()
        else None
    )
    return match.group(1) if match else None


def dispatch_land_mark(clone: Path, workdir: Path) -> tuple[dict, list[str]]:
    """Dispatch, land and mark one fixture ticket in ``clone``; ``(record, findings)``."""
    from pyforge.core import ticket_tree
    from pyforge.core.process import PosixProcess
    from pyforge.marshal.adapters.vcs_git import GitVcs
    from pyforge.marshal.cli import dispatch as dispatch_cli
    from pyforge.marshal.cli.challenge import (
        EGM_CHALLENGE_FLAG_KEY,
        EGM_DISPATCH_READINESS_FLAG_KEY,
        flag_on,
    )
    from pyforge.marshal.dispatch_land import mark_plan_done_on_origin_main
    from pyforge.marshal.ports.build_harness import (
        DispatchLaunchResult,
        HarnessResolution,
        HookListingResult,
    )

    if readiness_challenge_on(
        clone, flag_on, (EGM_CHALLENGE_FLAG_KEY, EGM_DISPATCH_READINESS_FLAG_KEY)
    ):
        raise ProofError(
            "the readiness challenge is switched on: a dispatch would start a paid review session"
        )

    class FixtureSession:
        """Stands in for the model session: writes the ticket's plan ``built`` and commits it on the run's branch."""

        def __init__(self) -> None:
            self.launches: list[dict] = []

        def binary_present(
            self, preference: Sequence[str] = (), repo_root: Path | None = None
        ) -> HarnessResolution:
            chosen = next(iter(preference), "claude")
            return HarnessResolution(
                profile=chosen, binary_path=f"/fixture-session/{chosen}"
            )

        def list_hooks(
            self, worktree: Path, *, resolution: HarnessResolution
        ) -> HookListingResult:
            return HookListingResult(
                argv=(), worktree=str(worktree), hook="", outcome="enabled"
            )

        def dispatch(self, worktree: Path, **kwargs: object) -> DispatchLaunchResult:
            self.launches.append(
                {"worktree": str(worktree), "ticket": kwargs.get("ticket")}
            )
            plan = Path(str(kwargs["spec_path"]))
            plan.parent.mkdir(parents=True, exist_ok=True)
            plan.write_text(
                "---\n"
                f"title: {json.dumps(FIXTURE_TITLE)}\n"
                "type: chore\n"
                "ticket: 1\n"
                "status: built\n"
                "followup_review_recommended: false\n"
                "---\n\n## Verification\n\n**Commands:**\n\n**Manual checks:**\n- none\n",
                encoding="utf-8",
            )
            surface = worktree / FIXTURE_SURFACE
            surface.parent.mkdir(parents=True, exist_ok=True)
            surface.write_text(
                "Written by the fresh-clone proof's session double.\n", encoding="utf-8"
            )
            git(worktree, "add", "-A")
            git(
                worktree,
                "commit",
                "-q",
                "-m",
                "Build the fresh-clone proof's fixture ticket",
            )
            resolution = kwargs.get("resolution")
            return DispatchLaunchResult(
                pid=_dead_pid(),
                command=("fixture-session",),
                model=None,
                budget_env={},
                profile=getattr(resolution, "profile", None),
            )

    class ProofProcess(PosixProcess):
        """The real process port, except that the detached supervisor is recorded and never started."""

        def __init__(self) -> None:
            super().__init__()
            self.detached: list[list[str]] = []

        def spawn_detached(
            self, argv: Sequence[str], *, cwd: Path, log_path: Path
        ) -> int:
            self.detached.append([str(token) for token in argv])
            return _dead_pid()

    findings: list[str] = []
    ref = _seed_fixture(clone, workdir)
    session, process = FixtureSession(), ProofProcess()
    slug = long_form(FIXTURE_STATION)
    plan_argv = [
        "marshal",
        "factory",
        "drain",
        "--plan",
        "--station",
        slug,
        "--stories",
        ref,
        "--mode",
        "drain_to_zero",
    ]
    planned = _run(
        plan_argv, cwd=clone, env=child_env(workdir), timeout=CHECK_TIMEOUT_S
    )
    plan_lines = [
        line.strip()
        for line in (planned.stdout + planned.stderr).splitlines()
        if ref in line
    ]
    with _inside(clone, {"BMAD_ACTIVE_PROJECT": slug, **proof_environ(workdir)}):
        attempt = dispatch_cli.dispatch_once(
            slug=slug, story=ref, build_harness=session, process=process
        )
    record: dict = {
        "ticket": ref,
        "drain_plan": {
            "argv": plan_argv,
            "exit": planned.returncode,
            "lines": plan_lines,
            "tier3_findings": tier3_findings(
                planned.stdout + planned.stderr, failed=planned.returncode != 0
            ),
        },
        "dispatch_findings": [
            f"{f.code} {f.severity.value}: {f.message}" for f in attempt.findings
        ],
        "run_id": attempt.data.get("run_id"),
        "launches": session.launches,
        "supervisor_not_started": process.detached,
    }
    for line in record["drain_plan"]["tier3_findings"]:
        findings.append(f"the drain plan of {ref} names a missing Tier-3 path: {line}")
    errors = [f for f in attempt.findings if f.severity.value == "error"]
    if errors or len(session.launches) != 1:
        findings.append(
            f"the dispatch of {ref} did not launch: {record['dispatch_findings']}"
        )
        return record, findings
    worktree = Path(session.launches[0]["worktree"])
    git(worktree, "push", "-q", "origin", "HEAD:refs/heads/main")
    mark = mark_plan_done_on_origin_main(GitVcs(), clone, slug, ref)
    record["mark_finding"] = None if mark is None else f"{mark.code}: {mark.message}"
    if mark is not None:
        findings.append(f"the mark of {ref} refused: {record['mark_finding']}")
    git(clone, "pull", "-q", "--ff-only", "origin", "main")
    rows = {row.ref: row for row in ticket_tree.read_statuses(clone, FIXTURE_STATION)}
    row = rows.get(ref)
    status = None if row is None or row.plan is None else _plan_status(row.plan)
    record["final_status"] = status
    if status != "done":
        findings.append(
            f"{ref} reads {status!r} in its plan's frontmatter on the clone's main, not 'done'"
        )
    return record, findings


# -- the proof ------------------------------------------------------------------------------------------------------


def prove(source: Path, workdir: Path, *, dispatch: bool) -> tuple[dict, list[str]]:
    findings: list[str] = []
    sha, _origin, clone = make_clone(source, workdir)
    record: dict = {"commit": sha, "clone": str(clone)}
    before = tier3_files(clone)
    record["tier3_before"] = before
    if before:
        findings.append(
            f"the clone holds Tier-3 paths before the run (tracked?): {before}"
        )
    ignored_before = ignored(clone)
    data = load_list(clone)
    record["checks"] = run_checks(clone, workdir, data.get("check", []))
    for check in record["checks"]:
        if check["error"]:
            findings.append(f"check {check['name']} did not finish: {check['error']}")
        for line in check["findings"]:
            findings.append(
                f"check {check['name']} (exit {check['exit']}) names a missing Tier-3 path: {line}"
            )
    if dispatch:
        dispatched, dispatch_findings = dispatch_land_mark(clone, workdir)
        record["dispatch"] = dispatched
        findings += dispatch_findings
    record["tier3_after"] = tier3_files(clone)
    porcelain = git(clone, "status", "--porcelain")
    record["clone_status_porcelain"] = porcelain.splitlines()
    if porcelain.strip():
        findings.append(
            f"git status --porcelain in the clone is not empty after the run: {porcelain.splitlines()}"
        )
    tier3_prefixes = tuple(
        folder.relative_to(clone).as_posix() + "/" for folder in tier3_dirs(clone)
    )
    new_ignored = sorted(ignored(clone) - ignored_before)
    in_tier3 = [p for p in new_ignored if p.startswith(tier3_prefixes)]
    other: dict[str, int] = {}
    for path in new_ignored:
        if not path.startswith(tier3_prefixes):
            top = "/".join(path.strip('"').split("/")[:2])
            other[top] = other.get(top, 0) + 1
    # Every path here is one git ignores; the record lists the Tier-3 ones and counts the rest by their top folder.
    record["new_ignored"] = {"tier3": in_tier3[:200], "other_by_folder": other}
    return record, findings


def _print_record(record: dict, findings: Sequence[str]) -> None:
    print(f"fresh-clone proof at {record.get('commit')}")
    print(f"  Tier 3 before the run: {record.get('tier3_before') or 'none'}")
    for check in record.get("checks", []):
        print(
            f"  check {check['name']}: exit {check['exit']} ({check['seconds']}s), "
            f"{len(check['findings'])} Tier-3 finding(s)"
        )
    dispatched = record.get("dispatch")
    if dispatched:
        plan = dispatched.get("drain_plan", {})
        print(
            f"  drain --plan for {dispatched['ticket']}: exit {plan.get('exit')}: {plan.get('lines')}"
        )
        print(
            f"  ticket {dispatched['ticket']}: run {dispatched.get('run_id')}, "
            f"final status {dispatched.get('final_status')!r}, mark {dispatched.get('mark_finding') or 'ok'}"
        )
    print(f"  Tier 3 after the run: {len(record.get('tier3_after', []))} path(s)")
    print(f"  new ignored paths: {record.get('new_ignored')}")
    print(
        f"  git status --porcelain in the clone: {record.get('clone_status_porcelain') or 'empty'}"
    )
    for finding in findings:
        print(f"FINDING: {finding}")


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--source",
        type=Path,
        default=Path.cwd(),
        help="the checkout to clone (default: here)",
    )
    parser.add_argument(
        "--workdir",
        type=Path,
        default=None,
        help="where the proof's temporary directory is made",
    )
    parser.add_argument(
        "--keep", action="store_true", help="keep the temporary directory"
    )
    parser.add_argument(
        "--skip-dispatch", action="store_true", help="run the clone and the checks only"
    )
    parser.add_argument(
        "--json", action="store_true", help="print the whole record as JSON"
    )
    parser.add_argument(
        "--check-list", action="store_true", help=f"hold {LIST_REL} complete and exit"
    )
    args = parser.parse_args(argv)
    source = args.source.resolve()
    try:
        if (
            _run(
                ["git", "-C", str(source), "rev-parse", "--is-inside-work-tree"]
            ).returncode
            != 0
        ):
            raise ProofError(f"{source} is not a git work tree")
        if args.check_list:
            findings = check_list(source)
            for finding in findings:
                print(finding)
            return EXIT_FINDING if findings else EXIT_OK
        if args.workdir is not None:
            args.workdir.mkdir(parents=True, exist_ok=True)
        workdir = Path(
            tempfile.mkdtemp(prefix="fresh-clone-proof-", dir=args.workdir)
        ).resolve()
        if workdir.is_relative_to(source):
            shutil.rmtree(workdir)
            raise ProofError(
                f"the temporary directory {workdir} lies inside the source checkout"
            )
        try:
            record, findings = prove(source, workdir, dispatch=not args.skip_dispatch)
            record["findings"] = findings
            (workdir / "record.json").write_text(
                json.dumps(record, indent=2) + "\n", encoding="utf-8"
            )
            if args.json:
                print(json.dumps(record, indent=2))
            else:
                _print_record(record, findings)
        finally:
            if not args.keep:
                shutil.rmtree(workdir, ignore_errors=True)
    except ProofError as exc:
        print(f"fresh-clone proof could not run: {exc}", file=sys.stderr)
        return EXIT_CANNOT_RUN
    return EXIT_FINDING if findings else EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
