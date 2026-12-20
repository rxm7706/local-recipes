"""Coverage for ``scripts/apply_verification_verdicts.py``, the
mutation-only writer that applies agent/human-judged CAP-4 verification
verdicts to tracked ``deferred-work-ledger.md`` entries (Story 11.4).

Mirrors ``test_deferred_work_promote.py``'s own pattern: a
``_patched_script`` fixture copies the real script into a ``tmp_path``,
string-replaces its ``REPO_ROOT = Path(__file__).resolve().parent.parent``
line with the tmp path (and ASSERTS the substitution actually fired), runs
it via ``subprocess.run([sys.executable, ...], check=False)``, and for
error/collision paths asserts non-zero exit AND that the target ledger
either doesn't exist or is byte-identical to a pre-run snapshot.

The script duplicates (rather than imports) its one REGEX dependency, but
since DW-doctor-38-1 it IMPORTS Story 38.1's ``verified_line_cites``
predicate from ``pyforge.doctor.sources.chain`` -- a rule, unlike a pattern
shape, must have one definition. These tests run under
``-e pyforge-doctor``, where that package is importable, so the patched
copy's own ``sys.path`` shim (which points into ``tmp_path`` and finds
nothing) is harmless. Consequence for every fixture below: a verdict's
``evidence`` must CITE something -- a ``path:line``, a ``path::symbol``, or
a backtick-quoted command with its exit code -- or the script refuses it."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

# `pyforge.doctor.sources.chain` imports PyYAML. Guarding it first makes this file skip in the stdlib-only pyforge-ci
# (steward Story 103.3) whatever the collection order, even after test_detectors_doctor_sources.py has put Doctor's
# source on sys.path.
pytest.importorskip("yaml")
pytest.importorskip("pyforge.doctor.sources.chain")

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "apply_verification_verdicts.py"


# Doctor Story 83.7: each station's ledger is its initiative's, where the store adapter puts it; the stations are the
# planning store's initiatives, built by the testing kit (both stdlib-only, imported from this checkout's sources).
for _pkg in ("pyforge-doctor", "pyforge-core", "pyforge-testing-kit"):
    _src = str(REPO_ROOT / "src" / "shared" / "packages" / _pkg / "src")
    if _src not in sys.path:
        sys.path.insert(0, _src)

from pyforge.doctor.sources import store  # noqa: E402
from pyforge.testing_kit import ticket_store as kit  # noqa: E402

# --- Fixture ledger entries -------------------------------------------------

_ENTRY_ALPHA = """## DW-1-1-1 — Fresh bmad-loop worktrees can't `pixi run`/`pixi lock`

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-fixture.md`
  summary: Fresh bmad-loop worktrees can't run pixi commands because a long worktree path panics pixi-build-python.
  evidence: Reproduced live in this worktree -- pixi-build-python panics on long paths.
  status: open
"""

_ENTRY_BETA = """## DW-1-1-2 — The `/dist/` and `/dist-conda/` lines are gitignored

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-fixture.md`
  summary: The /dist/ and /dist-conda/ lines in .gitignore silently drop build artifacts from tracking.
  evidence: Confirmed via git check-ignore against a real build output tree.
  status: open
"""

# A "review-budget-followup" shape entry -- flat, UNINDENTED fields (no
# bullet), a real live shape distinct from the bulleted one above (see
# `pyforge-marshal`'s/`pyforge-warden`'s own `DW-FU-*` entries).
_ENTRY_FLAT = """### DW-FU-1-1: Follow-up review still recommended after the damping cap was spent

origin: review-budget-followup
source_spec: `spec-1-1-fixture.md`
severity: low
reason: The follow-up-review damping cap was spent with the story finalized while the review pass still recommended an independent follow-up.
status: open
"""

# An entry that already carries one prior `verified:` line -- exercises the
# re-verification append path.
_ENTRY_WITH_PRIOR_VERIFIED = """## DW-1-1-3 — Three uncoordinated hatchling version constraints

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-fixture.md`
  summary: Three uncoordinated version constraints exist for the hatchling build backend.
  evidence: Pre-existing, faithfully mirrored across the package family.

  status: open

  verified: 2026-07-30 — CONFIRMED STILL OPEN — the constraints are unchanged.
"""


def _ledger(*entries: str) -> str:
    return (
        "---\n"
        "doc_type: deferred-work-ledger\n"
        "project: pyforge-fixture\n"
        "status: promoted-verbatim\n"
        "---\n\n"
        "# pyforge-fixture — deferred-work ledger (TRACKED, fixture)\n\n"
        "# Deferred Work\n\n" + "\n".join(entries)
    )


def _ledger_of(project_dir: Path) -> Path:
    """The tracked ledger of the station ``project_dir`` (``_bmad-output/projects/pyforge-<station>``) names: its
    initiative's ``deferred-work-ledger.md``."""
    return project_dir.parents[2] / store.deferred_work_ledger_rel(project_dir.name)


def _write_tracked(project_dir: Path, body: str) -> Path:
    d = _ledger_of(project_dir)
    d.parent.mkdir(parents=True, exist_ok=True)
    d.write_text(body, encoding="utf-8")
    return d


def _fixture_repo(tmp_path: Path) -> Path:
    """A miniature ``_bmad-output/projects/`` tree: ``pyforge-mason`` (three
    entries -- ``DW-1-1-1``, ``DW-1-1-2``, the flat ``DW-FU-1-1``, plus a
    ``## Deferred from: ...`` heading interposed between the first two, to
    exercise the heading-bounded span) and ``pyforge-doctor`` (one entry,
    ``DW-1-1-3``, already carrying a prior ``verified:`` line)."""
    kit.build_store(tmp_path, tuple(kit.Initiative(name=name) for name in store.initiative_names()))
    projects = tmp_path / "_bmad-output" / "projects"
    mason = projects / "pyforge-mason"
    _write_tracked(
        mason,
        _ledger(_ENTRY_ALPHA)
        + "\n## Deferred from: code review of spec-9-9-fixture (fixture)\n\n"
        + _ENTRY_BETA
        + "\n" + _ENTRY_FLAT,
    )

    doctor = projects / "pyforge-doctor"
    _write_tracked(doctor, _ledger(_ENTRY_WITH_PRIOR_VERIFIED))

    (tmp_path / "scripts").mkdir(parents=True, exist_ok=True)
    return tmp_path


def _patched_script(repo: Path) -> Path:
    """A copy of the real script rooted at the fixture repo, not this one.

    ``str.replace`` returns its input UNCHANGED, with no error, if the
    target substring is not found -- if a future edit reformats the
    ``REPO_ROOT`` line even slightly, the "patched" copy would silently
    keep pointing at the REAL repo, and every test below would then run
    against (and mutate) the actual committed ``_bmad-output/projects/``
    tree instead of the tmp_path fixture. Assert the substitution actually
    fired."""
    src = SCRIPT.read_text(encoding="utf-8")
    marker = "REPO_ROOT = Path(__file__).resolve().parent.parent"
    assert marker in src, (
        "REPO_ROOT line not found in scripts/apply_verification_verdicts.py "
        "-- update this test's substitution target, or every test below "
        "would silently run against the real repo instead of a fixture"
    )
    src = src.replace(marker, f"REPO_ROOT = Path({str(repo)!r})")
    dst = repo / "scripts" / "apply_verification_verdicts.py"
    dst.write_text(src, encoding="utf-8")
    return dst


def _write_verdicts(repo: Path, verdicts: list[dict]) -> Path:
    p = repo / "verdicts.json"
    p.write_text(json.dumps(verdicts), encoding="utf-8")
    return p


def _run(script: Path, repo: Path, *extra_args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(script), "--fix", *extra_args],
        capture_output=True, text=True, cwd=repo, check=False,
    )


def _tracked_text(repo: Path, slug: str) -> str | None:
    p = _ledger_of(repo / "_bmad-output" / "projects" / slug)
    return p.read_text(encoding="utf-8") if p.is_file() else None


def _verdict(
    project: str = "pyforge-mason", entry_id: str = "DW-1-1-1",
    verdict: str = "still-open",
    evidence: str = "Re-checked live: `foo.py:12` still shows the exact behavior.",
) -> dict:
    return {"project": project, "id": entry_id, "verdict": verdict, "evidence": evidence}


# --- I/O matrix row: valid verdict applied ----------------------------------


def test_valid_verdict_appends_one_new_verified_line_and_exits_zero(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr
    assert "pyforge-mason: applied 1 verdict(s) -- DW-1-1-1" in r.stdout

    after = _tracked_text(repo, "pyforge-mason")
    assert after is not None and after != before
    assert (
        "  verified: " in after
        and " — still-open — Re-checked live: `foo.py:12`" in after
    )
    # Only ONE new verified line landed.
    assert after.count("verified:") == 1
    # No other field's text changed -- every original line is still present.
    for line in before.splitlines():
        assert line in after


def test_no_other_field_of_the_entry_changes(tmp_path: Path):
    """System AC: no other field of the target entry changes."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-mason")
    assert "summary: Fresh bmad-loop worktrees can't run pixi commands" in after
    assert "evidence: Reproduced live in this worktree" in after
    assert "status: open" in after


def test_verified_line_lands_after_the_entrys_own_content_not_past_an_interposed_heading(
    tmp_path: Path,
):
    """Heading-bounded span: DW-1-1-1 is immediately followed (in the raw
    file) by a `## Deferred from: ...` heading, then DW-1-1-2. The new
    `verified:` line must land right after DW-1-1-1's own content -- BEFORE
    the interposed heading -- never after it."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-mason")
    verified_pos = after.index("verified:")
    heading_pos = after.index("## Deferred from:")
    assert verified_pos < heading_pos, (
        "the new verified: line landed AFTER the interposed heading instead "
        "of right after DW-1-1-1's own content"
    )


def test_flat_unindented_field_shape_is_also_a_valid_target(tmp_path: Path):
    """The `review-budget-followup` shape (flat, unindented fields, no
    bullet) is a real live shape -- must be a valid target too, and the new
    `verified:` line is still written with the script's own canonical
    2-space indent regardless of the entry's own field style."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict(entry_id="DW-FU-1-1", verdict="resolved")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-mason")
    assert "  verified: " in after and " — resolved — " in after


# --- I/O matrix row: invalid verdict token ----------------------------------


def test_invalid_verdict_token_aborts_the_whole_project_batch(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [_verdict(verdict="escalate")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "ABORTED" in r.stdout
    assert "invalid verdict 'escalate'" in r.stdout
    assert "DW-1-1-1" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- I/O matrix row: evidence restates the entry's own prose ---------------


def test_evidence_restating_the_summary_field_aborts_with_no_write(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    restated = (
        "fresh bmad-loop worktrees can't run    pixi commands because a "
        "LONG worktree path panics pixi-build-python."
    )
    vfile = _write_verdicts(repo, [_verdict(evidence=restated)])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "ABORTED" in r.stdout
    assert "restates the entry's own summary:" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


def test_evidence_restating_the_evidence_field_aborts_with_no_write(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    restated = "Reproduced live in this worktree -- pixi-build-python panics on long paths."
    vfile = _write_verdicts(repo, [_verdict(evidence=restated)])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "restates the entry's own evidence:" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- I/O matrix row: empty evidence -----------------------------------------


def test_empty_evidence_aborts_with_no_write(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [_verdict(evidence="   ")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "ABORTED" in r.stdout
    assert "evidence is empty" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- I/O matrix row: unknown entry id ---------------------------------------


def test_unknown_entry_id_aborts_that_project_only_sibling_still_writes(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    mason_before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [
        _verdict(entry_id="DW-9-9-9"),
        _verdict(project="pyforge-doctor", entry_id="DW-1-1-3", verdict="resolved",
                  evidence="Both constraints were consolidated in one follow-up PR: `pyproject.toml:14`."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0, "the unknown id must surface in the overall exit code"
    assert "pyforge-mason: ABORTED" in r.stdout
    assert "DW-9-9-9" in r.stdout and "no such entry" in r.stdout
    assert "pyforge-doctor: applied 1 verdict(s)" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == mason_before
    doctor_after = _tracked_text(repo, "pyforge-doctor")
    assert doctor_after is not None and "resolved" in doctor_after


# --- I/O matrix row: duplicate (project, id) in one input file -------------


def test_duplicate_project_id_pair_aborts_and_names_both_occurrences(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [
        _verdict(verdict="still-open"),
        _verdict(verdict="resolved", evidence="A different, later evidence string entirely: `setup.cfg:3`."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "ABORTED" in r.stdout
    assert "duplicate id 'DW-1-1-1'" in r.stdout
    assert "position 0 and 1" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- I/O matrix row: re-verification ----------------------------------------


def test_reverification_appends_after_the_last_verified_line_prior_lines_untouched(
    tmp_path: Path,
):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-doctor")
    assert before.count("verified:") == 1
    vfile = _write_verdicts(repo, [
        _verdict(project="pyforge-doctor", entry_id="DW-1-1-3", verdict="resolved",
                  evidence="Confirmed fixed by the shared constraint at `pyproject.toml:14`."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-doctor")
    assert after.count("verified:") == 2
    # The prior verified: line is byte-identical, still present in full.
    prior_line = next(ln for ln in before.splitlines() if ln.strip().startswith("verified:"))
    assert prior_line in after
    # The new line comes AFTER the prior one.
    assert after.index(prior_line) < after.rindex("verified:")
    assert " — resolved — Confirmed fixed by the shared constraint" in after


# --- I/O matrix row: concurrent ledger change mid-run -----------------------


def test_concurrent_ledger_change_is_detected_and_aborts_without_losing_it(tmp_path: Path):
    """Reproduces the race `deferred_work_promote.py`'s own review found:
    the script reads the tracked ledger once (its snapshot), validates, and
    must re-check immediately before the terminal write. Instrumented by
    replacing the fixture's tracked ledger on disk with different content
    BEFORE invoking the subprocess -- simulating "changed between two
    separate runs/processes" is equivalent in effect to "changed mid-run"
    for this script's own single-read-then-write shape, and is the
    reproducible variant available from outside the process."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    tracked_path = _ledger_of(repo / "_bmad-output" / "projects" / "pyforge-mason")
    original = tracked_path.read_text(encoding="utf-8")
    vfile = _write_verdicts(repo, [_verdict()])

    # Simulate a concurrent writer having already landed a change by the
    # time the race re-check (immediately before the write) runs: patch the
    # script so `_read_tracked` returns different content on its SECOND
    # call only (the race re-check), not its first (the snapshot) --
    # verifies the two-read shape rather than merely "the file happens to
    # differ before the process even starts."
    src = script.read_text(encoding="utf-8")
    marker = "def _apply_project("
    assert marker in src
    injected = (
        "_read_tracked_call_count = {\"n\": 0}\n"
        "_real_read_tracked = _read_tracked\n"
        "def _read_tracked(path):  # noqa: ANN001, ANN201\n"
        "    _read_tracked_call_count[\"n\"] += 1\n"
        "    if _read_tracked_call_count[\"n\"] == 2:\n"
        "        return True, _real_read_tracked(path)[1] + \"\\nCONCURRENT CHANGE\\n\"\n"
        "    return _real_read_tracked(path)\n\n\n"
        + marker
    )
    script.write_text(src.replace(marker, injected, 1), encoding="utf-8")

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "pyforge-mason: ABORTED" in r.stdout
    assert "changed during this run" in r.stdout
    assert "concurrent" in r.stdout.lower()

    # The real on-disk content (never touched by the injected shim, which
    # only changes what the SECOND in-process read returns) is untouched.
    assert tracked_path.read_text(encoding="utf-8") == original


# --- I/O matrix row: No --fix -----------------------------------------------


def test_bare_invocation_explains_purpose_and_does_not_write(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    mason_before = _tracked_text(repo, "pyforge-mason")
    doctor_before = _tracked_text(repo, "pyforge-doctor")
    vfile = _write_verdicts(repo, [_verdict()])

    r = subprocess.run(
        [sys.executable, str(script), "--verdicts-file", str(vfile)],
        capture_output=True, text=True, cwd=repo, check=False,
    )
    assert r.returncode == 2
    assert "--fix" in r.stderr
    # Review finding, patch: the prior `A or B` form let either substring
    # alone satisfy the test, so a near-empty stderr containing just one of
    # the two words would pass -- both must actually be present, matching
    # what the purpose text (main()'s own docstring-length explanation)
    # genuinely promises: the closed vocabulary AND the `verified:` line
    # shape it produces.
    assert "verified:" in r.stderr
    assert "verdict" in r.stderr
    assert "still-open" in r.stderr  # names the closed vocabulary, not just its shape

    assert _tracked_text(repo, "pyforge-mason") == mason_before
    assert _tracked_text(repo, "pyforge-doctor") == doctor_before


def test_completely_bare_invocation_is_also_a_usage_error(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)

    r = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, cwd=repo, check=False,
    )
    assert r.returncode == 2
    assert "--fix" in r.stderr


# --- System AC: two-project batch, one invalid one clean --------------------


def test_two_project_batch_one_invalid_one_clean_writes_only_the_clean_one(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    mason_before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [
        _verdict(project="pyforge-mason", entry_id="DW-1-1-1", verdict="not-a-real-verdict"),
        _verdict(project="pyforge-doctor", entry_id="DW-1-1-3", verdict="moot-superseded",
                  evidence="Superseded by the shared fix at `pyproject.toml:14` (PR #999)."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "pyforge-mason: ABORTED" in r.stdout
    assert "pyforge-doctor: applied 1 verdict(s)" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == mason_before
    doctor_after = _tracked_text(repo, "pyforge-doctor")
    assert doctor_after is not None
    assert " — moot-superseded — Superseded by the shared fix" in doctor_after


# --- Additional coverage: malformed input, missing flags, unknown project ---


def test_malformed_json_is_a_top_level_usage_error_not_a_project_failure(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    mason_before = _tracked_text(repo, "pyforge-mason")
    vfile = repo / "verdicts.json"
    vfile.write_text("{ not valid json", encoding="utf-8")

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 2
    assert "not valid JSON" in r.stderr

    assert _tracked_text(repo, "pyforge-mason") == mason_before


def test_verdicts_file_not_a_json_array_is_a_usage_error(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = repo / "verdicts.json"
    vfile.write_text(json.dumps({"project": "pyforge-mason"}), encoding="utf-8")

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 2
    assert "must contain a JSON array" in r.stderr


def test_verdicts_file_object_missing_a_required_key_is_a_usage_error(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = repo / "verdicts.json"
    vfile.write_text(
        json.dumps([{"project": "pyforge-mason", "id": "DW-1-1-1", "verdict": "still-open"}]),
        encoding="utf-8",
    )

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 2
    assert "missing required key" in r.stderr and "evidence" in r.stderr


def test_fix_without_verdicts_file_is_a_usage_error(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)

    r = subprocess.run(
        [sys.executable, str(script), "--fix"],
        capture_output=True, text=True, cwd=repo, check=False,
    )
    assert r.returncode == 2
    assert "--verdicts-file" in r.stderr


def test_empty_verdicts_list_is_a_clean_noop(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    mason_before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr
    assert "nothing to apply" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == mason_before


def test_project_with_no_tracked_ledger_aborts_with_no_write(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    (repo / "_bmad-output" / "projects" / "pyforge-warden").mkdir(parents=True)
    vfile = _write_verdicts(repo, [_verdict(project="pyforge-warden", entry_id="DW-1-1-1")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "pyforge-warden: ABORTED" in r.stdout
    assert "no tracked ledger" in r.stdout
    assert _tracked_text(repo, "pyforge-warden") is None


# --- Atomic write: no stray temp file left behind ---------------------------


def test_atomic_write_leaves_no_stray_temp_file_and_correct_content(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    tracked_dir = _ledger_of(repo / "_bmad-output" / "projects" / "pyforge-mason").parent
    names = sorted(p.name for p in tracked_dir.iterdir())
    ledger_name = store.deferred_work_ledger_rel("mason").rsplit("/", 1)[-1]
    assert ledger_name in names, names
    assert not [name for name in names if name.startswith(ledger_name + ".")], names


# --- Multiple verdicts for different entries within one clean project batch -


def test_multiple_verdicts_in_one_project_batch_each_land_at_their_own_entry(tmp_path: Path):
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [
        _verdict(entry_id="DW-1-1-1", verdict="still-open",
                  evidence="Re-checked: the panic is still reproducible at `tools.rs:461`."),
        _verdict(entry_id="DW-1-1-2", verdict="resolved",
                  evidence="The lines were removed in a follow-up commit: `.gitignore:3`."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr
    assert "applied 2 verdict(s) -- DW-1-1-1, DW-1-1-2" in r.stdout

    after = _tracked_text(repo, "pyforge-mason")
    assert after.count("verified:") == 2
    alpha_span = after[after.index("DW-1-1-1"):after.index("DW-1-1-2")]
    beta_span = after[after.index("DW-1-1-2"):]
    assert " — still-open — Re-checked: the panic" in alpha_span
    assert " — resolved — The lines were removed" in beta_span


# --- Review pass: unknown/malicious project value never escapes the tree ---


def test_unknown_project_slug_aborts_with_no_write(tmp_path: Path):
    """A `project` value that is not a real discovered directory (typo,
    made-up slug) must abort, never silently create/probe an unexpected
    path."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict(project="pyforge-not-a-real-project")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "unknown project" in r.stdout


def test_absolute_project_value_cannot_escape_the_projects_tree(tmp_path: Path):
    """Review finding (Blind Hunter + Edge Case Hunter, same finding):
    `Path.__truediv__` silently discards everything to its left when the
    right operand is absolute, so an absolute `project` string used to
    resolve `tracked_path` entirely outside `_bmad-output/projects/`.
    Plants a real ledger at the traversal target to prove it is genuinely
    unreachable, not merely absent."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    escape_target = tmp_path / "escaped"
    planted = escape_target / "deferred-work-ledger.md"
    planted.parent.mkdir(parents=True)
    planted.write_text(_ledger(_ENTRY_ALPHA), encoding="utf-8")
    vfile = _write_verdicts(repo, [_verdict(project=str(escape_target))])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "unknown project" in r.stdout
    # The planted ledger outside _bmad-output/projects/ is untouched.
    assert "verified:" not in planted.read_text(encoding="utf-8")


def test_empty_project_value_aborts_rather_than_dropping_the_path_segment(tmp_path: Path):
    """`Path(...) / ''` silently drops an empty path component -- must be
    rejected as an unknown project, not resolve to a different (wrong)
    path one level up."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict(project="")])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "unknown project" in r.stdout


# --- Review pass: anti-restatement check for the flat DW-FU-* shape --------


def test_flat_shape_evidence_restating_its_own_reason_field_aborts(tmp_path: Path):
    """Review finding (Blind Hunter + Edge Case Hunter, same finding): the
    flat `review-budget-followup` shape carries a `reason:` field, not
    `summary:`/`evidence:` -- the anti-restatement check was structurally
    inert for this entire documented, tested-as-valid shape until
    `_FIELD_RE`/`_validate_project_batch` were extended to also check
    `reason:`."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    restated = (
        "The follow-up-review damping cap was spent with the story "
        "finalized while the review pass still recommended an "
        "independent follow-up."
    )
    vfile = _write_verdicts(repo, [
        _verdict(entry_id="DW-FU-1-1", verdict="resolved", evidence=restated),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "restates the entry's own reason:" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- Review pass: embedded newline in evidence is rejected -----------------


def test_evidence_with_an_embedded_newline_aborts_with_no_write(tmp_path: Path):
    """Review finding (Blind Hunter + Edge Case Hunter, same finding): every
    real `summary:`/`evidence:` value is one physical line
    (`_entry_spans`'s own docstring assumption); an unrejected embedded
    newline in the applied evidence would write a stray, unindented line
    into the ledger matching no `_FIELD_RE`/`_ENTRY_RE` pattern."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [
        _verdict(evidence="Line one of the evidence.\nLine two of the evidence."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode != 0
    assert "ABORTED" in r.stdout
    assert "single physical line" in r.stdout

    assert _tracked_text(repo, "pyforge-mason") == before


# --- Review pass: full closed-vocabulary coverage ---------------------------


def test_pending_on_precondition_verdict_is_accepted(tmp_path: Path):
    """The 4th and last closed-vocabulary member (`pending-on-precondition`)
    had zero test coverage (Edge Case Hunter)."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [
        _verdict(verdict="pending-on-precondition",
                  evidence="Genuinely undecidable until Story 12.3 lands; read `Makefile:12`."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-mason")
    assert " — pending-on-precondition — Genuinely undecidable" in after


# --- Review pass: blank-line/spacing structure is genuinely preserved ------


def test_blank_line_spacing_around_the_target_entry_is_unchanged(tmp_path: Path):
    """Strengthens the existing `for line in before.splitlines(): assert
    line in after` assertion (Blind Hunter): that check is near-a-no-op for
    blank lines, since `"" in after` is trivially true for any non-empty
    string. This test instead asserts the exact line-by-line SEQUENCE
    around the target entry, so a spacing/structure regression would fail
    it even though the weaker membership check would not."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))
    assert r.returncode == 0, r.stderr

    after = _tracked_text(repo, "pyforge-mason")
    lines = after.splitlines()
    verified_idx = next(i for i, ln in enumerate(lines) if "verified:" in ln)
    # Exactly one blank line separates the entry's last original field line
    # (`  status: open`) from the new `verified:` line, and exactly one
    # blank line separates the `verified:` line from the next heading.
    assert lines[verified_idx - 1] == ""
    assert lines[verified_idx - 2].strip() == "status: open"
    assert lines[verified_idx + 1] == ""
    assert lines[verified_idx + 2].startswith("## Deferred from:")


# === Story 41.1: the writer obeys the rule its reader enforces ===============


def test_uncited_evidence_is_refused_and_nothing_is_written(tmp_path: Path):
    """DW-doctor-38-1: Story 38.1's deferred-work check reds a post-cutoff
    `verified:` line that cites nothing, and this script is the one
    sanctioned writer of such a line -- so it must refuse the verdict
    rather than write a line the reader then reds. The refusal names the
    shapes that would satisfy the rule, and the ledger is untouched."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [
        _verdict(evidence="I looked and it is definitely still broken."),
    ])

    r = _run(script, repo, "--verdicts-file", str(vfile))

    assert r.returncode == 1, r.stdout
    assert "ABORTED, no write" in r.stdout
    assert "cites nothing it read" in r.stdout
    assert "path:line" in r.stdout
    assert _tracked_text(repo, "pyforge-mason") == before


def test_citation_predicate_is_the_imported_one_not_a_local_copy():
    """DW-doctor-38-1: ONE definition. The script's `_citation_predicate`
    must hand back `chain.verified_line_cites` ITSELF -- an identity check,
    so a future "just inline the regex here" edit fails this test instead of
    quietly letting the writer and the reader disagree."""
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    sys.path.insert(0, str(REPO_ROOT / "src" / "shared" / "packages" / "pyforge-doctor" / "src"))
    try:
        import apply_verification_verdicts as script_mod
        from pyforge.doctor.sources import chain
    finally:
        sys.path.pop(0)
        sys.path.pop(0)

    assert script_mod._citation_predicate() is chain.verified_line_cites


def test_duplicate_entry_id_in_the_ledger_aborts_naming_both_lines(tmp_path: Path):
    """DW-FU-11-4: `_entry_spans` built its map by plain dict assignment, so
    a ledger holding two `## DW-1-1-1` entries silently kept only the LAST
    span -- the verdict landed on whichever came last and the other entry,
    possibly the one actually read, was never written to and stayed due. A
    duplicate id is a ledger defect: write nothing, and name both lines so
    it can be reconciled."""
    repo = _fixture_repo(tmp_path)
    mason = repo / "_bmad-output" / "projects" / "pyforge-mason"
    _write_tracked(mason, _ledger(_ENTRY_ALPHA) + "\n" + _ENTRY_ALPHA)
    script = _patched_script(repo)
    before = _tracked_text(repo, "pyforge-mason")
    vfile = _write_verdicts(repo, [_verdict()])

    r = _run(script, repo, "--verdicts-file", str(vfile))

    assert r.returncode == 1, r.stdout
    assert "ABORTED, no write" in r.stdout
    assert "DW-1-1-1 appears twice" in r.stdout
    # BOTH line numbers, so the two entries can actually be found.
    lines = before.splitlines()
    both = [str(i) for i, ln in enumerate(lines, 1) if ln.startswith("## DW-1-1-1")]
    assert len(both) == 2
    for line_no in both:
        assert f"line {line_no}" in r.stdout
    assert _tracked_text(repo, "pyforge-mason") == before


def test_rerunning_the_same_verdicts_file_is_idempotent(tmp_path: Path):
    """DW-FU-11-4-2: a re-run -- after a sibling project aborted, after a
    race abort, after an interrupted sweep -- used to append a second,
    byte-identical `verified:` line every time. Story 38.1's scan judges
    EVERY line in an entry, so those duplicates were not merely noise. The
    second run must skip, say so, and leave the file byte-identical."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)
    vfile = _write_verdicts(repo, [_verdict()])

    first = _run(script, repo, "--verdicts-file", str(vfile))
    assert first.returncode == 0, first.stderr
    after_first = _tracked_text(repo, "pyforge-mason")

    second = _run(script, repo, "--verdicts-file", str(vfile))

    assert second.returncode == 0, second.stderr
    assert "applied 0 verdict(s), no write needed" in second.stdout
    assert "skipped 1 already-applied: DW-1-1-1" in second.stdout
    assert _tracked_text(repo, "pyforge-mason") == after_first
    assert after_first.count("verified:") == 1


def test_a_different_verdict_on_an_already_verified_entry_still_lands(tmp_path: Path):
    """DW-FU-11-4-2 stays NARROW: the skip matches the exact line, so a
    different verdict or different evidence on the same entry is new
    information and is still written. Re-verification history is additive
    (the module's own Never clause)."""
    repo = _fixture_repo(tmp_path)
    script = _patched_script(repo)

    first = _run(script, repo, "--verdicts-file", str(_write_verdicts(repo, [_verdict()])))
    assert first.returncode == 0, first.stderr

    changed = _verdict(verdict="resolved", evidence="Now fixed: `foo.py:14`.")
    second = _run(script, repo, "--verdicts-file", str(_write_verdicts(repo, [changed])))

    assert second.returncode == 0, second.stderr
    assert "applied 1 verdict(s) -- DW-1-1-1" in second.stdout
    assert "skipped" not in second.stdout
    after = _tracked_text(repo, "pyforge-mason")
    assert after.count("verified:") == 2
    assert " — still-open — Re-checked live" in after
    assert " — resolved — Now fixed" in after


def test_refuses_when_citation_predicate_cannot_import(tmp_path: Path, monkeypatch):
    """Story 41.1: without `chain.verified_line_cites`, the writer exits 2 and
    writes nothing — never a local copy of the predicate."""
    sys.path.insert(0, str(REPO_ROOT / "scripts"))
    try:
        import apply_verification_verdicts as av
    finally:
        sys.path.pop(0)

    def _raise_import():
        raise ImportError("no pyforge.doctor")

    monkeypatch.setattr(av, "_citation_predicate", _raise_import)
    repo = _fixture_repo(tmp_path)
    vfile = _write_verdicts(repo, [_verdict()])
    before = _tracked_text(repo, "pyforge-mason")
    monkeypatch.setattr(
        sys,
        "argv",
        ["apply_verification_verdicts.py", "--verdicts-file", str(vfile), "--fix"],
    )

    rc = av.main()

    assert rc == 2
    assert _tracked_text(repo, "pyforge-mason") == before
