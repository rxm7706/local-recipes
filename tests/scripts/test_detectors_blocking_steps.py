"""steward Story 155.1 (operator ruling D1 of 2026-11-29): each blocking step ruling D1 adds to
``.github/workflows/detectors.yml`` reds the case it exists for and is green on this branch.

The step commands are read from the workflow itself, the job's interpreter (``${{ steps.py.outputs.cmd }}``)
replaced by this interpreter, and run the way the step runs them: from a checkout's root, the exit code read
directly. No ``act``:

* the citation step (``deferred-work``, doctor Story 77.1) exits 2 on a tree whose tracked ledger holds a bare
  ``resolution:`` line dated on the cutoff, naming ``resolution-line-uncited``;
* the hunk-survival step (doctor Story 77.2) exits 2 on a clone of this repository whose ``origin/main`` is
  ``29ed526669`` and whose ``HEAD`` is ``870b8c6437``, the burn-down of PR #2460, naming the three reverted fixes and the
  out-of-scope test-only row;
* the hunk-survival step also exits 2 on the Cursor pilot audit's probes (doctor Story 78.1, row
  ``DW-doctor-cursor-pilot-2026-11-30-1``): commits on ``39eade43aa``, dated on ``RESOLUTION_EVIDENCE_CUTOFF``, whose
  resolution lines cite a path, a test node and a SHA that do not exist, naming ``hunk-survival-citation`` for each and
  ``hunk-survival-unbacked-fix`` for the ``fixed:`` line committed alone;
* the hunk-survival step exits 2 on the same audit's repeated-line probes (doctor Story 78.2, row
  ``DW-doctor-cursor-pilot-2026-11-30-2``): commits on ``61a9c63eeb`` that revert only the ``OsvEngine`` site of
  ``03a5cff7a6`` or only the ``cli.py:1857`` line of ``6469e67443``, each line still standing elsewhere in its file;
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
Story 83.7). So the citation case writes its ledger into a store the testing kit builds, and each hunk-survival replay
first gives its pre-move commits replacements whose trees hold every ledger at its v7 home (``_ledgers_at_v7_homes``);
the commits, the cases and their verdicts are unchanged.

The hunk-survival case needs this repository's history (the Detectors scripts-suite job checks out with
``fetch-depth: 0``). Doctor's sources must be importable, so the module skips in the stdlib-only ``pyforge-ci``
environment and runs in ``scripts-lib-test`` (``pyforge-guild``).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path, PurePosixPath

import pytest

chain = pytest.importorskip("pyforge.doctor.sources.chain")
hunk_survival = pytest.importorskip("pyforge.doctor.sources.hunk_survival")
store = pytest.importorskip("pyforge.doctor.sources.store")
yaml = pytest.importorskip("yaml")

_ROOT = Path(__file__).resolve().parents[2]
_WORKFLOW = _ROOT / ".github" / "workflows" / "detectors.yml"
_INTERPRETER = "${{ steps.py.outputs.cmd }}"
_BURN_DOWN_BASE = "29ed526669"
_BURN_DOWN_HEAD = "870b8c6437"
_BURN_DOWN_ROWS = ("DW-atlas-egm-2026-11-1", "DW-FU-53-3", "DW-2-9-1", "DW-marshal-87-14")
#: Every row whose fix the burn-down range undid (doctor Story 77.2's 15, which Story 78.2's count rule keeps by id).
_BURN_DOWN_SURVIVAL = frozenset(
    {
        "DW-2-2-10", "DW-2-2-6", "DW-2-2-7", "DW-2-3-3", "DW-2-9-1", "DW-3-7-3", "DW-3-8-1", "DW-5-5-4", "DW-5-9-1",
        "DW-FU-4-10", "DW-FU-53-3", "DW-atlas-egm-2026-11-1", "DW-mason-25-4-2", "DW-mason-25-4-4",
        "DW-mason-egm-2026-11-2",
    }
)  # fmt: skip
#: The Cursor pilot audit's base (warden Story 38.1, § Audit, finding D1) and the two warden rows its probes close, in
#: warden's ledger where the move to BMAD v7 put it.
_PILOT_BASE = "39eade43aa"
_PILOT_LEDGER = store.deferred_work_ledger_rel("warden")
_PILOT_FIXED_ROW = "DW-warden-cutover-2026-11-10-12"
_PILOT_ALREADY_ROW = "DW-warden-cutover-2026-11-10-13"
#: The Cursor pilot's range and the two fixes whose line repeats in its file (warden Story 38.1, § Audit, finding D2;
#: doctor Story 78.2, row ``DW-doctor-cursor-pilot-2026-11-30-2``).
_REPEAT_BASE = "71ddb7d220"
_REPEAT_HEAD = "61a9c63eeb"
_REPEAT_FIXES = ("03a5cff7a6", "6469e67443")
_WARDEN = "src/shared/packages/pyforge-warden/src/pyforge/warden"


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


def _ledgers_at_v7_homes(clone: Path, base: str, head: str) -> None:
    """Give ``base`` and every commit of ``base..head`` in ``clone`` a replacement (``git replace``) whose tree holds
    each station's deferred-work ledger where the move to BMAD v7 put it, its initiative folder: the project folder's
    one ledger (the v6 home ``hunk_survival`` reads a moved ledger's lines from) leaves the tree and the same blob
    sits at ``store.deferred_work_ledger_rel``. Each replacement keeps every other file, the parents, the authors,
    the dates and the message, so each commit keeps its SHA: the replay's refs, the commits a ledger line cites and
    the probes built on them read as before. Plumbing only: no work tree is touched."""
    homes = {
        f"{hunk_survival._PROJECTS_PREFIX}/{store.project_slug(name)}/": store.deferred_work_ledger_rel(name)
        for name in store.initiative_names()
    }
    top = PurePosixPath(hunk_survival._PROJECTS_PREFIX).parts[0]
    assert {PurePosixPath(home).parts[0] for home in homes.values()} == {top}, homes
    ledger = PurePosixPath(store.deferred_work_ledger_rel("warden")).name
    index = clone / "v7-homes-index"
    env = {**os.environ, "GIT_INDEX_FILE": str(index)}
    base_sha = _git(clone, "rev-parse", f"{base}^{{commit}}").strip()
    commits = [base_sha, *_git(clone, "rev-list", "--reverse", "--topo-order", f"{base_sha}..{head}").split()]
    for commit in commits:
        moves: list[str] = []
        moved: set[str] = set()
        for line in _git(clone, "ls-tree", "-r", commit, "--", hunk_survival._PROJECTS_PREFIX).splitlines():
            meta, path = line.split("\t", 1)
            mode, _kind, blob = meta.split()
            folder = next((f for f in homes if path.startswith(f)), None)
            if folder is not None and PurePosixPath(path).name == ledger:
                assert folder not in moved, f"{commit[:10]}: two ledgers under {folder}"
                moved.add(folder)
                moves += [f"0 {'0' * 40}\t{path}\n", f"{mode} {blob}\t{homes[folder]}\n"]
        # Only the top folder is read into the index: the replacement's root tree is the commit's with that one entry
        # swapped, so the cost is the planning tree's, not the repository's.
        index.unlink(missing_ok=True)
        _git(clone, "read-tree", f"--prefix={top}/", f"{commit}:{top}", env=env)
        _git(clone, "update-index", "--index-info", stdin="".join(moves), env=env)
        subtree = _git(clone, "write-tree", f"--prefix={top}/", env=env).strip()
        entries = _git(clone, "ls-tree", commit).splitlines()
        swapped = [entry if entry.split("\t", 1)[1] != top else f"040000 tree {subtree}\t{top}" for entry in entries]
        tree = _git(clone, "mktree", stdin="".join(f"{entry}\n" for entry in swapped)).strip()
        old_tree, rest = _git(clone, "cat-file", "commit", commit).split("\n", 1)
        assert old_tree.startswith("tree "), old_tree
        replacement = _git(clone, "hash-object", "-t", "commit", "-w", "--stdin", stdin=f"tree {tree}\n{rest}")
        _git(clone, "replace", "-f", commit, replacement.strip())
    index.unlink(missing_ok=True)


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
    for sha in (_BURN_DOWN_BASE, _BURN_DOWN_HEAD):
        assert _git(_ROOT, "cat-file", "-t", sha).strip() == "commit", f"{sha} is not in this clone's history"
    clone = tmp_path / "clone"
    common = Path(_git(_ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    _git(tmp_path, "clone", "--quiet", "--shared", "--no-checkout", str(common), str(clone))
    _ledgers_at_v7_homes(clone, _BURN_DOWN_BASE, _BURN_DOWN_HEAD)
    _git(clone, "update-ref", "refs/remotes/origin/main", _BURN_DOWN_BASE)
    _git(clone, "update-ref", "--no-deref", "HEAD", _BURN_DOWN_HEAD)

    result = _run([*_step_argv("hunk-survival"), "--json"], clone)

    assert result.returncode == 2, result.stdout[-2000:] + result.stderr[-2000:]
    findings = json.loads(result.stdout)
    failed = {f["evidence"]["id"] for f in findings if f["status"] == "fail"}
    assert set(_BURN_DOWN_ROWS) <= failed, sorted(set(_BURN_DOWN_ROWS) - failed)
    # Doctor Story 78.2's review, M1: the exact set Story 77.2's rule reads there, so a count rule that drifts toward
    # reading refinements as reverts reds here, not only in the one-off replay.
    survival = {f["evidence"]["id"] for f in findings if f["check"] == "hunk-survival" and f["status"] == "fail"}
    assert survival == _BURN_DOWN_SURVIVAL, (sorted(survival - _BURN_DOWN_SURVIVAL), sorted(_BURN_DOWN_SURVIVAL - survival))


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


def _probe_commit(clone: Path, ident: str, line: str, day: str) -> str:
    """A commit on ``_PILOT_BASE`` (its ledgers at their v7 homes, ``_ledgers_at_v7_homes``) that changes only the warden
    ledger, closing ``ident`` with ``line``; built with plumbing in the clone, so no work tree and no checkout is
    touched."""
    ledger = _git(clone, "show", f"{_PILOT_BASE}:{_PILOT_LEDGER}")
    return _commit_file(clone, _PILOT_BASE, _PILOT_LEDGER, _close_row(ledger, ident, line), day, f"probe: close {ident}")


def _commit_file(clone: Path, parent: str, path: str, text: str, day: str, message: str) -> str:
    """A commit on ``parent`` whose only change is ``path`` holding ``text``; built with plumbing in the clone, so no
    work tree and no checkout is touched."""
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
    stamp = f"{day}T12:00:00+00:00"
    dated = {
        **os.environ,
        "GIT_AUTHOR_NAME": "Probe",
        "GIT_AUTHOR_EMAIL": "probe@example.com",
        "GIT_COMMITTER_NAME": "Probe",
        "GIT_COMMITTER_EMAIL": "probe@example.com",
        "GIT_AUTHOR_DATE": stamp,
        "GIT_COMMITTER_DATE": stamp,
    }
    return subprocess.run(
        ["git", "commit-tree", tree, "-p", parent, "-m", message],
        cwd=clone,
        env=dated,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def test_detectors_blocking_hunk_survival_step_reds_the_pilot_citation_probes(tmp_path: Path) -> None:
    assert _git(_ROOT, "cat-file", "-t", _PILOT_BASE).strip() == "commit", f"{_PILOT_BASE} is not in this clone"
    clone = tmp_path / "clone"
    common = Path(_git(_ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    _git(tmp_path, "clone", "--quiet", "--shared", "--no-checkout", str(common), str(clone))
    _ledgers_at_v7_homes(clone, _PILOT_BASE, _PILOT_BASE)
    day = chain.RESOLUTION_EVIDENCE_CUTOFF
    probes = {
        # The audit's lines keep its date, 2026-11-30; the probe commits are dated on the cutoff, which judges them.
        "fixed": _probe_commit(
            clone,
            _PILOT_FIXED_ROW,
            "2026-11-30 — fixed: `warden/nonexistent.py:9999`; "
            "`src/shared/packages/pyforge-warden/tests/unit/test_nonexistent.py::test_fabricated_node`",
            day,
        ),
        "already": _probe_commit(clone, _PILOT_ALREADY_ROW, "2026-11-30 — already fixed: deadbeef12", day),
    }
    seen: dict[str, set[str]] = {}
    for name, probe in probes.items():
        result = _run([*_step_argv("hunk-survival"), "--base", _PILOT_BASE, "--head", probe, "--json"], clone)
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


def _revert_osv_engine_site(text: str) -> str:
    """``engines.py`` with only the ``OsvEngine`` pre-flight site of ``03a5cff7a6`` reverted; the same argv line stays in
    ``run_doctor_checks``."""
    head, sep, tail = text.partition("class OsvEngine")
    assert sep and head.count("argv=OSV_SCANNER_VERSION_ARGV,") == 1, "the probe's two sites moved"
    assert tail.count("argv=OSV_SCANNER_VERSION_ARGV,") == 1, "the probe's OsvEngine site moved"
    return head + sep + tail.replace("argv=OSV_SCANNER_VERSION_ARGV,", 'argv=["osv-scanner", "--version"],')


def _revert_cli_nudge_line(text: str) -> str:
    """``cli.py`` without the ``warn_as_error=config.warn_as_error,`` line ``6469e67443`` added to ``_run_scan``'s
    report call; the same keyword line stays in the earlier call."""
    line = "                    warn_as_error=config.warn_as_error,\n"
    assert text.count(line) == 1 and text.count("warn_as_error=config.warn_as_error,") == 2, "the probe's line moved"
    return text.replace(line, "")


def test_detectors_blocking_hunk_survival_step_reds_the_pilot_repeated_line_probes(tmp_path: Path) -> None:
    for sha in (_REPEAT_BASE, _REPEAT_HEAD, *_REPEAT_FIXES):
        assert _git(_ROOT, "cat-file", "-t", sha).strip() == "commit", f"{sha} is not in this clone's history"
    clone = tmp_path / "clone"
    common = Path(_git(_ROOT, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    _git(tmp_path, "clone", "--quiet", "--shared", "--no-checkout", str(common), str(clone))
    _ledgers_at_v7_homes(clone, _REPEAT_BASE, _REPEAT_HEAD)
    probes = {
        "DW-5-1-5": (f"{_WARDEN}/engines.py", _revert_osv_engine_site),
        "DW-6-5-2": (f"{_WARDEN}/cli.py", _revert_cli_nudge_line),
    }
    for ident, (path, revert) in probes.items():
        text = revert(_git(clone, "show", f"{_REPEAT_HEAD}:{path}"))
        probe = _commit_file(clone, _REPEAT_HEAD, path, text, "2026-11-30", f"probe: revert one site of {ident}")

        result = _run([*_step_argv("hunk-survival"), "--base", _REPEAT_BASE, "--head", probe, "--json"], clone)

        assert result.returncode == 2, (ident, result.stdout[-2000:] + result.stderr[-2000:])
        failed = {
            f["evidence"]["id"]: f
            for f in json.loads(result.stdout)
            if f["check"] == "hunk-survival" and f["status"] == "fail"
        }
        assert set(failed) == {ident}, (ident, sorted(failed))
        assert failed[ident]["evidence"]["files"] == [path], failed[ident]

    unreverted = _run([*_step_argv("hunk-survival"), "--base", _REPEAT_BASE, "--head", _REPEAT_HEAD, "--json"], clone)

    assert unreverted.returncode == 0, unreverted.stdout[-2000:] + unreverted.stderr[-2000:]
