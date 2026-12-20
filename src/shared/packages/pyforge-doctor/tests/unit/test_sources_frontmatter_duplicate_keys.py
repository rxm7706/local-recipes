"""Unit tests for ``frontmatter_duplicate_keys.gather`` (Story 42.1).

Doctor Story 83.6 (DOCTOR-CAP-104): the source reads every plan and story file of the planning store
through the store adapter. Each tree is a program store built by the testing kit's builder (marshal Story 139.3), one
plan per file a test names; the test then writes that plan's text, since the kit writes only frontmatter that parses
and a repeated key is what this source exists to find.
"""

from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import frontmatter_duplicate_keys, store
from pyforge.doctor.verdict import exit_code_for

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _add_commit(repo: Path, message: str = "commit") -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


#: Per tree: each station's plan names in the order a test wrote them, and the text each plan holds.
_PLANNED: dict[Path, dict[str, dict[str, str]]] = {}


def _write_story_spec(repo: Path, project: str, filename: str, body: str) -> Path:
    """Build the tree's store with the kit, one epic per station and one plan per name a test gave, then write each
    plan's text (``body`` for this one): the plan of ``filename`` is the file the source reads."""
    planned = _PLANNED.setdefault(repo, {})
    planned.setdefault(project.removeprefix("pyforge-"), {})[filename] = body
    initiatives = tuple(
        kit.Initiative(
            name=station,
            epics=(
                kit.Epic(
                    id=1,
                    title="Frontmatter fixture",
                    entries=tuple(
                        kit.Entry(id=number, title=Path(name).stem, plan=kit.Plan())
                        for number, name in enumerate(names, start=1)
                    ),
                ),
            ),
        )
        for station, names in planned.items()
    )
    built = kit.build_store(repo, initiatives)
    written: Path | None = None
    for station, names in planned.items():
        for number, (name, text) in enumerate(names.items(), start=1):
            path = built.plans[f"{station}:1.{number}"]
            path.write_text(text, encoding="utf-8")
            if name == filename and station == project.removeprefix("pyforge-"):
                written = path
    assert written is not None
    return written


def test_ac1_top_level_repeat_fails_with_lines_and_values(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-herald",
        "spec-29-2-example.md",
        "---\n"
        "title: Example\n"
        "type: feature\n"
        "created: '2026-10-11'\n"
        "status: ready-for-dev\n"
        "followup_review_recommended: true\n"
        "review_loop_iteration: 0\n"
        "flag-exempt: detector-or-gate\n"
        "context: []\n"
        "followup_review_recommended: false\n"
        "---\n\n# Body\n",
    )
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    fails = [f for f in findings if f.check == "frontmatter-duplicate-key"]
    assert len(fails) == 1
    fail = fails[0]
    assert fail.status is DoctorStatus.FAIL
    assert fail.evidence["key"] == "followup_review_recommended"
    assert fail.evidence["lines"] == [6, 10]
    assert fail.evidence["values"] == ["true", "false"]
    assert fail.status is DoctorStatus.FAIL


def test_ac2_nested_dotted_path_and_quoted_bare_spelling(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-nested.md",
        "---\nflag:\n  key: first\n  key: second\n---\n\n# Body\n",
    )
    _add_commit(repo, "nested")

    nested_findings = frontmatter_duplicate_keys.gather(repo)
    nested = [f for f in nested_findings if f.check == "frontmatter-duplicate-key"][0]
    assert nested.evidence["key"] == "flag.key"

    quoted_plan = _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-quoted.md",
        '---\n"status": draft\nstatus: ready\n---\n\n# Body\n',
    )
    _add_commit(repo, "quoted")

    quoted = [
        f
        for f in frontmatter_duplicate_keys.gather(repo)
        if f.evidence.get("path", "") == quoted_plan.relative_to(repo).as_posix()
    ][0]
    assert quoted.evidence["key"] == "status"


def test_ac2_banner_topped_block_is_read(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-steward",
        "spec-banner.md",
        "<!-- provenance -->\n---\nstatus: draft\nstatus: ready\n---\n\n# Body\n",
    )
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    assert any(f.check == "frontmatter-duplicate-key" for f in findings)


def test_ac3_the_subject_is_every_plan_and_story_file_and_nothing_else_of_the_store(tmp_path: Path) -> None:
    """Doctor Story 83.6: the source reads the plans and story files the store adapter lists, tracked or not; the
    initiative ticket, a Spec folder's file, the archived v6 epics file and the ledger are not read."""
    repo = tmp_path / "repo"
    _init_repo(repo)
    plan = _write_story_spec(repo, "pyforge-doctor", "spec-clean.md", "---\nstatus: draft\n---\n\n# Clean\n")
    initiative = plan.parents[3]
    for rel in ("spec-pyforge-doctor/SPEC.md", "archive-v6/epics.md", "deferred-work-ledger.md"):
        outside = initiative / rel
        outside.parent.mkdir(parents=True, exist_ok=True)
        outside.write_text("---\nstatus: a\nstatus: b\n---\n", encoding="utf-8")
    _add_commit(repo)
    untracked = _write_story_spec(
        repo, "pyforge-doctor", "spec-untracked-dup.md", "---\nstatus: a\nstatus: b\n---\n\n# Untracked\n"
    )

    findings = frontmatter_duplicate_keys.gather(repo)
    assert [f.evidence["path"] for f in findings if f.check == "frontmatter-duplicate-key"] == [
        untracked.relative_to(repo).as_posix()
    ]
    _write_story_spec(repo, "pyforge-doctor", "spec-untracked-dup.md", "---\nstatus: a\n---\n")
    (ok,) = frontmatter_duplicate_keys.gather(repo)
    assert ok.status is DoctorStatus.OK
    assert ok.evidence["story_spec_count"] == 2


def test_ac3_a_story_file_is_read_too(tmp_path: Path) -> None:
    """Doctor Story 83.6: the story file of a ticket with no plan yet is read as a plan is."""
    repo = tmp_path / "repo"
    entry = kit.Entry(id=1, title="Unstarted", story={"surface": ["src/x.py"]})
    built = kit.build_store(
        repo, (kit.Initiative(name="doctor", epics=(kit.Epic(id=1, title="E", entries=(entry,)),)),)
    )
    story = built.story_files["doctor:1.1"]
    story.write_text(
        story.read_text(encoding="utf-8").replace("hitl: false", "hitl: false\nhitl: true"), encoding="utf-8"
    )

    (fail,) = frontmatter_duplicate_keys.gather(repo)
    assert fail.check == "frontmatter-duplicate-key"
    assert fail.evidence["path"] == story.relative_to(repo).as_posix()


def test_ac3_a_tree_with_no_planning_store_is_one_unevaluable_warn(tmp_path: Path) -> None:
    """Doctor Story 83.6: a tree the adapter cannot list is the source's unevaluable WARN, never an OK."""
    (warn,) = frontmatter_duplicate_keys.gather(tmp_path)
    assert warn.check == "frontmatter-duplicate-keys-unevaluable"
    assert warn.status is DoctorStatus.WARN
    assert warn.evidence[UNEVALUABLE_EVIDENCE_KEY] is True
    with pytest.raises(store.StoreUnavailable) as caught:
        store.initiatives(tmp_path)
    assert warn.evidence["reason"] == str(caught.value)  # the store's own reason, not the generic no-file WARN


def test_ac3_an_initiative_whose_breakdown_does_not_parse_is_unevaluable_beside_the_others(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _write_story_spec(repo, "pyforge-doctor", "spec-dup.md", "---\nstatus: a\nstatus: b\n---\n")
    marshal = _write_story_spec(repo, "pyforge-marshal", "spec-clean.md", "---\nstatus: a\n---\n")
    (marshal.parents[3] / "tickets" / "tickets.toml").write_text("[[epic]\n", encoding="utf-8")

    findings = frontmatter_duplicate_keys.gather(repo)
    assert sorted(f.check for f in findings) == [
        "frontmatter-duplicate-key",
        "frontmatter-duplicate-keys-unevaluable",
    ]


def test_ac4_unclosed_fence_and_invalid_yaml_warn(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-unclosed.md",
        "---\nstatus: draft\n",
    )
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-invalid.md",
        "---\nstatus: [unclosed\n---\n",
    )
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    warns = [f for f in findings if f.check == "frontmatter-unreadable"]
    assert len(warns) == 2
    assert all(f.status is DoctorStatus.WARN for f in warns)
    assert exit_code_for(findings) == 0


def test_ac4_no_frontmatter_is_silent(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(repo, "pyforge-doctor", "spec-prose.md", "# No frontmatter\n")
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    assert findings[0].status is DoctorStatus.OK


def test_ac5_dispatch_and_detectors_fixture_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-dup.md",
        "---\nreview_loop_iteration: 0\nreview_loop_iteration: 1\n---\n",
    )
    _add_commit(repo)

    assert "frontmatter-duplicate-keys" in dispatch.DISPATCH
    dup_findings = frontmatter_duplicate_keys.gather(repo)
    doctor_src = Path(__file__).resolve().parents[2] / "src"
    proc = subprocess.run(
        [sys.executable, "-m", "pyforge.doctor.sources", "frontmatter-duplicate-keys"],
        cwd=repo,
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONPATH": str(doctor_src)},
    )
    assert proc.returncode == exit_code_for(dup_findings)
    assert "frontmatter-duplicate-key" in proc.stdout + proc.stderr

    repo_root = Path(__file__).resolve().parents[6]
    sys.path.insert(0, str(repo_root / "scripts"))
    doctor_src = Path(__file__).resolve().parents[2] / "src"
    if str(doctor_src) not in sys.path:
        sys.path.insert(0, str(doctor_src))
    import detectors  # noqa: PLC0415

    monkeypatch.setattr(detectors, "ROOT", repo)
    monkeypatch.setattr(
        detectors,
        "_DOCTOR_SOURCE_TASKS",
        (("frontmatter-duplicate-keys", "frontmatter-duplicate-keys-check"),),
    )
    (row,) = detectors._run_doctor_sources("repo")
    assert row["name"] == "frontmatter-duplicate-keys"
    assert row["rc"] == 1


def test_matrix_ok_row_when_clean(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(repo, "pyforge-marshal", "spec-ok.md", "---\nstatus: draft\n---\n")
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    assert findings[0].status is DoctorStatus.OK
    assert exit_code_for(findings) == 0


def test_ac8_mutation_removing_duplicate_scan_yields_ok(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-dup.md",
        "---\nfollowup_review_recommended: true\nfollowup_review_recommended: false\n---\n",
    )
    _add_commit(repo)

    monkeypatch.setattr(frontmatter_duplicate_keys, "_find_duplicate_keys", lambda _b, _s: [])
    findings = frontmatter_duplicate_keys.gather(repo)
    assert findings[0].status is DoctorStatus.OK


def test_ac8_mutation_warn_instead_of_fail_breaks_exit_code(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    _init_repo(repo)
    _write_story_spec(
        repo,
        "pyforge-doctor",
        "spec-dup.md",
        "---\nfollowup_review_recommended: true\nfollowup_review_recommended: false\n---\n",
    )
    _add_commit(repo)

    findings = frontmatter_duplicate_keys.gather(repo)
    warnified = tuple(
        f if f.status is not DoctorStatus.FAIL else replace(f, status=DoctorStatus.WARN) for f in findings
    )
    assert exit_code_for(warnified) == 0
