"""steward Story 155.1 (operator ruling D1 of 2026-11-29): each blocking step ruling D1 adds to
``.github/workflows/detectors.yml`` reds the case it exists for and is green on this branch.

The step commands are read from the workflow itself, the job's interpreter (``${{ steps.py.outputs.cmd }}``)
replaced by this interpreter, and run the way the step runs them: from a checkout's root, the exit code read
directly. No ``act``:

* the citation step (``deferred-work``, doctor Story 77.1) exits 2 on a tree whose tracked ledger holds a bare
  ``resolution:`` line dated on the cutoff, naming ``resolution-line-uncited``;
* the hunk-survival step (doctor Story 77.2) exits 2 on a small repository the test builds, whose ``origin/main`` is its
  seed commit and whose ``HEAD`` is a "clear the red lanes" commit that reverts two resolved rows' fixes, naming the two
  reverted fixes and the test-only row whose commit also changed production code;
* the hunk-survival step also exits 2 on the Cursor pilot audit's probes (doctor Story 78.1, row
  ``DW-doctor-cursor-pilot-2026-11-30-1``): commits on a seed commit of the test's repository, dated on
  ``RESOLUTION_EVIDENCE_CUTOFF``, whose resolution lines cite a path, a test node and a SHA that do not exist, naming
  ``hunk-survival-citation`` for each and ``hunk-survival-unbacked-fix`` for the ``fixed:`` line committed alone;
* the hunk-survival step exits 2 on the same audit's repeated-line probes (doctor Story 78.2, row
  ``DW-doctor-cursor-pilot-2026-11-30-2``): commits that revert only one site of a line two fixes added in a file that
  repeats it, the line still standing at the other site;
* the hunk-survival step runs with ``--fail-unevaluable`` and exits 2 on a clone with no ``refs/remotes/origin/main``,
  naming ``hunk-survival-unevaluable`` (doctor Story 78.2, row ``DW-doctor-cursor-pilot-2026-11-30-3``);
* the burn-down-audit step (doctor Story 78.3, row ``DW-doctor-cursor-pilot-2026-11-30-4``) exits 2 on a tree whose
  one tracked burn-down story spec reads ``done`` with an empty Audit table, naming the spec and "no complete row";
* the ticket-trace and spec-lint steps (doctor Stories 84.3 and 84.4, DOCTOR-CAP-107) run with ``--fail-unevaluable`` and
  exit 2 on a tree with one planted gap and one planted vague qualifier, naming ``ticket-trace-uncovered`` and
  ``spec-lint-findings``;
* each exits 0 on this branch. (The last two do so only once every station's rewrite Story has merged: they judge the
  whole planning tree, whose count is not zero while another station's rewrite is unmerged.)

The move to BMAD v7 put each deferred-work ledger in its initiative folder, and both sources read it only there (doctor
Story 83.7). So the citation case writes its ledger into a store the testing kit builds, and each hunk-survival case
builds its own small repository with the ledger at that home.

The hunk-survival cases once replayed this repository's own commits (the burn-down of PR #2460 and the Cursor pilot
audit's range); the repository's history is now one root commit, so none of those SHAs can exist in a clone, and each
case builds the same shape of history in a repository under ``tmp_path`` instead. Doctor's sources must be importable,
so the module skips in the stdlib-only ``pyforge-ci`` environment and runs in ``scripts-lib-test`` (``pyforge-guild``).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

chain = pytest.importorskip("pyforge.doctor.sources.chain")
hunk_survival = pytest.importorskip("pyforge.doctor.sources.hunk_survival")
store = pytest.importorskip("pyforge.doctor.sources.store")
yaml = pytest.importorskip("yaml")

_ROOT = Path(__file__).resolve().parents[2]
_WORKFLOW = _ROOT / ".github" / "workflows" / "detectors.yml"
_INTERPRETER = "${{ steps.py.outputs.cmd }}"
#: The warden ledger where the move to BMAD v7 put it; the repositories the cases build keep their ledger there.
_LEDGER = store.deferred_work_ledger_rel("warden")
#: The days the built repositories' commits carry: before ``RESOLUTION_EVIDENCE_CUTOFF`` the citation pass counts a line
#: as grandfathered (the survival cases read nothing else), and on it the citation probes are judged.
_BEFORE_CUTOFF = "2026-11-20"
_ON_CUTOFF = chain.RESOLUTION_EVIDENCE_CUTOFF
#: The rows of the cases below: the burn-down's two reverted fixes and its test-only row, the pilot's two probes, and the
#: two fixes whose line repeats in its file.
_BURN_DOWN_REVERTED = ("DW-b-1", "DW-b-2")
_BURN_DOWN_TEST_ONLY = "DW-b-3"
_PILOT_FIXED_ROW = "DW-w-12"
_PILOT_ALREADY_ROW = "DW-w-13"
_REPEAT_ENGINE_ROW = "DW-r-1"
_REPEAT_CLI_ROW = "DW-r-2"
_ENGINES = "src/app/engines.py"
_CLI = "src/app/cli.py"
_KEYS = "src/app/keys.py"
_TESTS = "tests/test_engines.py"


def _step_argv(source: str) -> list[str]:
    """The blocking step's own ``run:`` line for ``source``, its flags included (``hunk-survival`` runs with
    ``--fail-unevaluable``, doctor Story 78.2), as an argv for this interpreter."""
    workflow = yaml.safe_load(_WORKFLOW.read_text(encoding="utf-8"))
    runs = [str(step.get("run", "")).strip() for step in workflow["jobs"]["detectors"]["steps"]]
    command = f"{_INTERPRETER} -m pyforge.doctor.sources {source}".split()
    matches = [run for run in runs if run.split()[: len(command)] == command]
    assert len(matches) == 1, f"expected one Detectors step running {' '.join(command)!r}, found {len(matches)}"
    return [sys.executable, *matches[0].removeprefix(_INTERPRETER).split()]


def _run(argv: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True, timeout=600, check=False)


def _git(cwd: Path, *args: str, stdin: str | None = None, env: dict[str, str] | None = None) -> str:
    return subprocess.run(
        ["git", *args], cwd=cwd, input=stdin, env=env, capture_output=True, text=True, check=True
    ).stdout


def _dated_env(day: str) -> dict[str, str]:
    stamp = f"{day}T12:00:00+00:00"
    return {
        **os.environ,
        "GIT_AUTHOR_NAME": "Probe",
        "GIT_AUTHOR_EMAIL": "probe@example.com",
        "GIT_COMMITTER_NAME": "Probe",
        "GIT_COMMITTER_EMAIL": "probe@example.com",
        "GIT_AUTHOR_DATE": stamp,
        "GIT_COMMITTER_DATE": stamp,
    }


def _ledger(rows: dict[str, tuple[str, str | None]]) -> str:
    """A deferred-work ledger: each ``ident`` maps to its ``location:`` and, once resolved, its ``resolution:`` line."""
    lines = ["# Deferred work", ""]
    for ident, (location, resolution) in rows.items():
        status = "resolved" if resolution else "open"
        lines += [f"### {ident}: a finding", f"- location: `{location}`", f"  status: {status}"]
        if resolution:
            lines.append(f"  resolution: {resolution}")
        lines.append("")
    return "\n".join(lines)


class _Repo:
    """A small repository under ``tmp_path`` with its deferred-work ledger at the warden home: the cases that read git
    history build the history they need instead of replaying this repository's, which is one root commit."""

    def __init__(self, path: Path) -> None:
        self.path = path
        path.mkdir(parents=True)
        for args in (
            ("init", "-q", "--initial-branch=main"),
            ("config", "user.email", "probe@example.com"),
            ("config", "user.name", "Probe"),
            ("config", "commit.gpgsign", "false"),
            ("config", "core.hooksPath", "/dev/null"),
        ):
            _git(path, *args)

    def commit(self, message: str, files: dict[str, str], rows: dict[str, tuple[str, str | None]], day: str) -> str:
        """A commit of ``files`` and a ledger of ``rows``, dated ``day``; the work tree and the branch move with it."""
        for rel, text in {**files, _LEDGER: _ledger(rows)}.items():
            target = self.path.joinpath(*rel.split("/"))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        _git(self.path, "add", "-A")
        _git(self.path, "commit", "-q", "-m", message, env=_dated_env(day))
        return _git(self.path, "rev-parse", "HEAD").strip()

    def step(self, *args: str) -> subprocess.CompletedProcess[str]:
        """The blocking hunk-survival step's own command, with ``args`` after it and the findings as JSON."""
        return _run([*_step_argv("hunk-survival"), *args, "--json"], self.path)


def test_detectors_blocking_citation_step_reds_a_bare_post_cutoff_closure(tmp_path: Path) -> None:
    kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
    kit.build_store(tmp_path, (kit.Initiative(name="doctor", epics=()),))
    ledger = store.deferred_work_ledger_path(tmp_path, "doctor")
    dated = chain.RESOLUTION_CITATION_CUTOFF.isoformat()
    ledger.write_text(
        f"## DW-x-1\nstatus: closed\nresolution: {dated} — already fixed: re-checked against the tree\n",
        encoding="utf-8",
    )
    baseline = tmp_path / "scripts" / ".deferred-work-baseline.json"
    baseline.parent.mkdir()
    baseline.write_text("{}", encoding="utf-8")

    result = _run(_step_argv("deferred-work"), tmp_path)

    assert result.returncode == 2, result.stdout + result.stderr
    assert "resolution-line-uncited" in result.stdout


def test_detectors_blocking_hunk_survival_step_reds_the_burn_down_range(tmp_path: Path) -> None:
    """The burn-down of PR #2460 in miniature: two rows resolved with a fix, a test-only row resolved in a commit that
    also changed production code, then one later commit that puts the two fixes' old lines back."""
    repo = _Repo(tmp_path / "repo")
    old = {
        _ENGINES: "def run():\n    engine = OldEngine()\n    return engine.go()\n",
        _CLI: "def main():\n    parser = OldParser()\n    return parser.parse()\n",
        _KEYS: "KEY = 1\n",
        _TESTS: "def test_run():\n    assert True\n",
    }
    rows: dict[str, tuple[str, str | None]] = {
        "DW-b-1": (_ENGINES, None),
        "DW-b-2": (_CLI, None),
        _BURN_DOWN_TEST_ONLY: (_TESTS, None),
    }
    base = repo.commit("seed", old, rows, _BEFORE_CUTOFF)
    _git(repo.path, "update-ref", "refs/remotes/origin/main", base)

    def fixed(path: str) -> str:
        return f"{_BEFORE_CUTOFF} — fixed: `{path}`"

    new_engines = "def run():\n    engine = NewEngine(timeout=30)\n    return engine.go()\n"
    rows["DW-b-1"] = (_ENGINES, fixed(_ENGINES))
    repo.commit("fix the engine row", {**old, _ENGINES: new_engines}, rows, _BEFORE_CUTOFF)
    new_cli = "def main():\n    parser = NewParser(strict=True)\n    return parser.parse()\n"
    rows["DW-b-2"] = (_CLI, fixed(_CLI))
    repo.commit("fix the cli row", {**old, _ENGINES: new_engines, _CLI: new_cli}, rows, _BEFORE_CUTOFF)
    fixed_files = {
        _ENGINES: new_engines,
        _CLI: new_cli,
        _KEYS: "KEY = 2\n",
        _TESTS: "def test_run():\n    assert run() is None\n",
    }
    rows[_BURN_DOWN_TEST_ONLY] = (_TESTS, fixed(_TESTS))
    repo.commit("fix the test-only row, and a key beside it", fixed_files, rows, _BEFORE_CUTOFF)
    reverted = {**fixed_files, _ENGINES: old[_ENGINES], _CLI: old[_CLI]}
    repo.commit("clear the red lanes", reverted, rows, _BEFORE_CUTOFF)

    result = repo.step()

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    findings = json.loads(result.stdout)
    failed = {f["evidence"]["id"] for f in findings if f["status"] == "fail"}
    assert {*_BURN_DOWN_REVERTED, _BURN_DOWN_TEST_ONLY} <= failed, sorted(failed)
    # Doctor Story 78.2's review, M1: the exact set of reverted fixes, so a count rule that drifts toward reading
    # refinements as reverts reds here, not only in the one-off replay.
    survival = {f["evidence"]["id"] for f in findings if f["check"] == "hunk-survival" and f["status"] == "fail"}
    assert survival == set(_BURN_DOWN_REVERTED), sorted(survival)
    scope = {f["evidence"]["id"] for f in findings if f["check"] == "hunk-survival-scope" and f["status"] == "fail"}
    assert scope == {_BURN_DOWN_TEST_ONLY}, sorted(scope)


def test_detectors_blocking_hunk_survival_step_reds_a_lost_base(tmp_path: Path) -> None:
    argv = _step_argv("hunk-survival")
    assert "--fail-unevaluable" in argv, argv
    clone = tmp_path / "clone"
    common = Path(_git(_ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    _git(tmp_path, "clone", "--quiet", "--shared", "--no-checkout", str(common), str(clone))
    _git(clone, "update-ref", "-d", "refs/remotes/origin/main")
    assert _run(["git", "rev-parse", "--verify", "--quiet", "refs/remotes/origin/main"], clone).returncode

    result = _run([*argv, "--json"], clone)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    findings = json.loads(result.stdout)
    assert [(f["check"], f["status"], f["evidence"].get("unevaluable")) for f in findings] == [
        ("hunk-survival-unevaluable", "fail", True)
    ], findings


def test_detectors_blocking_burn_down_audit_step_reds_an_empty_audit(tmp_path: Path) -> None:
    # Doctor Story 83.6: the check reads the planning store's build plans, so the burn-down story is a plan.
    kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
    built = kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="doctor",
                epics=(kit.Epic(id=1, title="E", entries=(kit.Entry(id=1, title="A burn-down", plan=kit.Plan()),)),),
            ),
        ),
    )
    path = built.plans["doctor:1.1"]
    spec = path.relative_to(tmp_path).as_posix()
    path.write_text(
        "---\ntitle: '1.1: a burn-down'\nticket: 1\nstatus: 'done'\ncontext:\n  - docs/how-to/run-a-deferral-burn-down.md\n"
        "---\n\n## Audit\n\n| Failure class | Gate | Verdict | Evidence |\n|---|---|---|---|\n\n## Spec Change Log\n",
        encoding="utf-8",
    )
    for args in (("init", "-q"), ("add", "-A")):
        _git(tmp_path, *args)

    result = _run([*_step_argv("burn-down-audit"), "--json"], tmp_path)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    failed = [f for f in json.loads(result.stdout) if f["check"] == "burn-down-audit" and f["status"] == "fail"]
    assert len(failed) == 1, result.stdout
    assert failed[0]["evidence"]["path"] == spec and failed[0]["evidence"]["missing"] == "no complete row", failed
    assert spec in failed[0]["message"] and "no complete row" in failed[0]["message"], failed


def _gate_steps() -> list[dict]:
    return yaml.safe_load(_WORKFLOW.read_text(encoding="utf-8"))["jobs"]["detectors"]["steps"]


@pytest.mark.parametrize("source", ["ticket-trace", "spec-lint"])
def test_detectors_gate_step_follows_the_burn_down_step_and_lets_no_fail_pass(source: str) -> None:
    """doctor Stories 84.3 and 84.4 (DOCTOR-CAP-107): the gate re-runs its source after the advisory sweep, with the
    blocking option, and carries nothing that would let a FAIL pass."""
    steps = _gate_steps()
    command = f"{_INTERPRETER} -m pyforge.doctor.sources {source} --fail-unevaluable"
    index = [i for i, step in enumerate(steps) if str(step.get("run", "")).strip() == command]
    assert len(index) == 1, f"expected one Detectors step running {command!r}, found {len(index)}"
    step = steps[index[0]]
    burn_down = next(i for i, s in enumerate(steps) if str(s.get("run", "")).strip().endswith("sources burn-down-audit"))
    sweep = next(i for i, s in enumerate(steps) if s.get("name") == "Run repo-scope detectors")

    assert sweep < burn_down < index[0], (sweep, burn_down, index)
    assert "DOCTOR-CAP-107" in step.get("name", ""), step.get("name")
    assert "continue-on-error" not in step, step
    assert "if" not in step, step
    assert "|| true" not in str(step["run"]), step


def test_detectors_ticket_trace_step_reds_a_planted_gap(tmp_path: Path) -> None:
    kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
    kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="atlas",
                body="## Requirements\n\n- ATLAS-CAP-1: The store shall list each ticket.\n- ATLAS-CAP-2: The store shall sort.\n",
                epics=(kit.Epic(id=1, title="E", covers=("ATLAS-CAP-1",), entries=()),),
            ),
        ),
    )
    argv = _step_argv("ticket-trace")
    assert "--fail-unevaluable" in argv, argv

    result = _run([*argv, "--json"], tmp_path)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    failed = [f for f in json.loads(result.stdout) if f["status"] == "fail"]
    assert [(f["check"], f["evidence"]["gaps"]) for f in failed] == [("ticket-trace-uncovered", ["ATLAS-CAP-2"])], failed


def test_detectors_spec_lint_step_reds_a_planted_vague_qualifier(tmp_path: Path) -> None:
    kit = pytest.importorskip("pyforge.testing_kit.ticket_store")
    kit.build_store(
        tmp_path,
        (
            kit.Initiative(
                name="atlas",
                body="## Requirements\n\n- ATLAS-CAP-1: The store shall list each ticket.\n\n## Notes\n\nThe store answers fast.\n",
            ),
        ),
    )
    argv = _step_argv("spec-lint")
    assert "--fail-unevaluable" in argv, argv

    result = _run([*argv, "--json"], tmp_path)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    failed = [f for f in json.loads(result.stdout) if f["status"] == "fail"]
    assert [(f["check"], f["evidence"]["by_rule"]) for f in failed] == [("spec-lint-findings", {"ste-vague-qualifier": 1})], failed


@pytest.mark.parametrize("source", ["deferred-work", "hunk-survival", "burn-down-audit", "ticket-trace", "spec-lint"])
def test_detectors_blocking_step_is_green_on_this_branch(source: str) -> None:
    result = _run(_step_argv(source), _ROOT)

    assert result.returncode == 0, result.stdout[-3000:] + result.stderr[-2000:]


def _close_row(text: str, ident: str, line: str) -> str:
    """``text`` with the row ``ident`` resolved by ``line``: its first ``status: open`` reads ``resolved``, and the
    resolution line follows it."""
    start = text.index(f"### {ident}:")
    status = text.index("  status: open", start)
    end = status + len("  status: open")
    return f"{text[:status]}  status: resolved\n  resolution: {line}{text[end:]}"


def _probe_commit(repo: _Repo, base: str, ident: str, line: str, day: str) -> str:
    """A commit on ``base`` that changes only the warden ledger, closing ``ident`` with ``line``; built with plumbing in
    the repository, so no work tree and no checkout is touched."""
    ledger = _git(repo.path, "show", f"{base}:{_LEDGER}")
    return _commit_file(repo.path, base, _LEDGER, _close_row(ledger, ident, line), day, f"probe: close {ident}")


def _commit_file(clone: Path, parent: str, path: str, text: str, day: str, message: str) -> str:
    """A commit on ``parent`` whose only change is ``path`` holding ``text``; built with plumbing in the repository, so
    no work tree and no checkout is touched."""
    blob = subprocess.run(
        ["git", "hash-object", "-w", "--stdin"],
        cwd=clone,
        input=text,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    index = clone / "probe-index"
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    for args in (("read-tree", parent), ("update-index", "--cacheinfo", f"100644,{blob},{path}")):
        subprocess.run(["git", *args], cwd=clone, env=env, capture_output=True, text=True, check=True)
    tree = subprocess.run(
        ["git", "write-tree"], cwd=clone, env=env, capture_output=True, text=True, check=True
    ).stdout.strip()
    index.unlink()
    return subprocess.run(
        ["git", "commit-tree", tree, "-p", parent, "-m", message],
        cwd=clone,
        env=_dated_env(day),
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes(tmp_path: Path) -> None:
    repo = _Repo(tmp_path / "repo")
    open_rows: dict[str, tuple[str, str | None]] = {
        _PILOT_FIXED_ROW: (_ENGINES, None),
        _PILOT_ALREADY_ROW: (_ENGINES, None),
    }
    base = repo.commit("seed", {_ENGINES: "def run():\n    return 1\n"}, open_rows, _BEFORE_CUTOFF)
    probes = {
        # The audit's lines keep its date, 2026-11-30; the probe commits are dated on the cutoff, which judges them.
        "fixed": _probe_commit(
            repo,
            base,
            _PILOT_FIXED_ROW,
            "2026-11-30 — fixed: `warden/nonexistent.py:9999`; "
            "`src/shared/packages/pyforge-warden/tests/unit/test_nonexistent.py::test_fabricated_node`",
            _ON_CUTOFF,
        ),
        "already": _probe_commit(repo, base, _PILOT_ALREADY_ROW, "2026-11-30 — already fixed: deadbeef12", _ON_CUTOFF),
    }
    seen: dict[str, set[str]] = {}
    for name, probe in probes.items():
        result = repo.step("--base", base, "--head", probe)
        assert result.returncode == 2, (name, result.stdout[-2000:] + result.stderr[-2000:])
        findings = json.loads(result.stdout)
        for finding in findings:
            if finding["status"] != "fail":
                continue
            cited = {c["citation"] for c in finding["evidence"].get("citations", [])}
            seen.setdefault(finding["check"], set()).update(cited or {finding["evidence"]["id"]})

    assert {
        "warden/nonexistent.py:9999",
        "src/shared/packages/pyforge-warden/tests/unit/test_nonexistent.py::test_fabricated_node",
        "deadbeef12",
    } <= seen.get("hunk-survival-citation", set()), seen
    assert seen.get("hunk-survival-unbacked-fix") == {_PILOT_FIXED_ROW}, seen


#: Two files that each repeat a line: the fix gives ``preflight``'s call ``run_checks``'s argv line, and gives
#: ``run_scan``'s call the keyword line ``scan_one``'s call carries.
_REPEAT_ENGINES_OLD = """\
def preflight():
    return run(
        argv=["osv-scanner", "--version"],
        timeout=5,
    )


def run_checks():
    return run(
        argv=VERSION_ARGV,
        timeout=5,
    )
"""
_REPEAT_ENGINES_FIXED = _REPEAT_ENGINES_OLD.replace('argv=["osv-scanner", "--version"],', "argv=VERSION_ARGV,")
_REPEAT_CLI_OLD = """\
def scan_one(config, data):
    report(
        data,
        warn_as_error=config.warn_as_error,
    )


def run_scan(config, data):
    report(
        data,
    )
"""
_REPEAT_CLI_FIXED = _REPEAT_CLI_OLD.replace(
    "        data,\n    )\n", "        data,\n        warn_as_error=config.warn_as_error,\n    )\n"
)


def _revert_engines_site(text: str) -> str:
    """``engines.py`` with only ``preflight``'s site reverted; the same argv line stays in ``run_checks``."""
    assert text == _REPEAT_ENGINES_FIXED and text.count("argv=VERSION_ARGV,") == 2, "the probe's two sites moved"
    return text.replace("argv=VERSION_ARGV,", 'argv=["osv-scanner", "--version"],', 1)


def _revert_cli_line(text: str) -> str:
    """``cli.py`` without the keyword line the fix added to ``run_scan``'s report call; the same keyword line stays in
    ``scan_one``'s call."""
    line = "        warn_as_error=config.warn_as_error,\n"
    assert text == _REPEAT_CLI_FIXED and text.count(line) == 2, "the probe's line moved"
    head, _, tail = text.rpartition(line)
    return head + tail


def test_detectors_blocking_hunk_survival_step_reds_the_pilot_repeated_line_probes(tmp_path: Path) -> None:
    repo = _Repo(tmp_path / "repo")
    files = {_ENGINES: _REPEAT_ENGINES_OLD, _CLI: _REPEAT_CLI_OLD}
    rows: dict[str, tuple[str, str | None]] = {_REPEAT_ENGINE_ROW: (_ENGINES, None), _REPEAT_CLI_ROW: (_CLI, None)}
    base = repo.commit("seed", files, rows, _BEFORE_CUTOFF)
    rows[_REPEAT_ENGINE_ROW] = (_ENGINES, f"{_BEFORE_CUTOFF} — fixed: `{_ENGINES}`")
    files[_ENGINES] = _REPEAT_ENGINES_FIXED
    repo.commit("fix the engine row", files, rows, _BEFORE_CUTOFF)
    rows[_REPEAT_CLI_ROW] = (_CLI, f"{_BEFORE_CUTOFF} — fixed: `{_CLI}`")
    files[_CLI] = _REPEAT_CLI_FIXED
    head = repo.commit("fix the cli row", files, rows, _BEFORE_CUTOFF)
    probes = {
        _REPEAT_ENGINE_ROW: (_ENGINES, _revert_engines_site),
        _REPEAT_CLI_ROW: (_CLI, _revert_cli_line),
    }
    for ident, (path, revert) in probes.items():
        text = revert(_git(repo.path, "show", f"{head}:{path}"))
        probe = _commit_file(repo.path, head, path, text, _BEFORE_CUTOFF, f"probe: revert one site of {ident}")

        result = repo.step("--base", base, "--head", probe)

        assert result.returncode == 2, (ident, result.stdout[-2000:] + result.stderr[-2000:])
        failed = {
            f["evidence"]["id"]: f
            for f in json.loads(result.stdout)
            if f["check"] == "hunk-survival" and f["status"] == "fail"
        }
        assert set(failed) == {ident}, (ident, sorted(failed))
        assert failed[ident]["evidence"]["files"] == [path], failed[ident]

    unreverted = repo.step("--base", base, "--head", head)

    assert unreverted.returncode == 0, unreverted.stdout[-2000:] + unreverted.stderr[-2000:]
