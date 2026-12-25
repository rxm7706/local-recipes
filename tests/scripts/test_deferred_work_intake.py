"""Coverage for ``scripts/deferred_work_intake.py`` (marshal Story 25.6).

Uses fixture trees under tmp_path — same discipline as
``test_deferred_work_promote.py``.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

import pytest

# pyforge-ci is stdlib-only (steward Story 103.3; the definition is the comment above `pyforge-ci` in
# pixi.toml), so this file skips there and runs in scripts-lib-test, in pyforge-guild.
pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
INTAKE = REPO_ROOT / "scripts" / "deferred_work_intake.py"

from pyforge.doctor.sources import store  # noqa: E402
from pyforge.testing_kit import ticket_store as kit  # noqa: E402

# DW-14-1-1 canary shape (doctor Story 14.1 frontmatter deferred item)
CANARY_DEFERRED_YAML = """\
---
title: canary spec
status: done
deferred:
  - summary: >-
      GitHub-releases fallback for the npm-invisible suite packages
    evidence: |-
      Live probe: bmad-loop 404 on registry.npmjs.org
    location: >-
      src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/bmad_method.py
    severity: medium
---

# Canary
"""


def _tickets(repo: Path, project: str) -> Path:
    """The ``tickets/`` folder of one epic of ``project``'s initiative, in a program store the testing kit builds
    (once per tree). Doctor Story 83.7: intake reads every plan and story file of an initiative's epics; the files
    below are written whole, as a build writes them, so the YAML shapes intake parses stay under test."""
    station = project.removeprefix("pyforge-")
    folder = repo / store.initiative_rel(station)
    if not folder.is_dir():
        kit.build_store(repo, (kit.Initiative(name=station, epics=(kit.Epic(id=1, title="Intake fixture"),)),))
    tickets = folder / "tickets" / "epic-intake-fixture" / "tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    return tickets


def _write_spec(repo: Path, project: str, rel: str, body: str) -> Path:
    """A plan (``rel``) of ``project``'s initiative whose frontmatter is ``body``'s."""
    path = _tickets(repo, project) / rel
    path.write_text(body, encoding="utf-8")
    return path


def _write_tracked(repo: Path, project: str, text: str) -> Path:
    _tickets(repo, project)
    path = _tracked(repo, project)
    path.write_text(text, encoding="utf-8")
    return path


def _tracked(repo: Path, project: str) -> Path:
    """``project``'s initiative ledger, where the store adapter puts it."""
    return repo / store.deferred_work_ledger_rel(project)


def _home(mod, project: str):
    """What intake's ``_ingest_project`` takes for ``project``: its initiative's deferred-work home."""
    return mod._homes()[project.removeprefix("pyforge-")]


def _load_intake_module(repo: Path):
    text = INTAKE.read_text(encoding="utf-8")
    patched = text.replace(
        "REPO_ROOT = Path(__file__).resolve().parent.parent",
        f"REPO_ROOT = Path({str(repo)!r})",
    )
    tmp_script = repo / "scripts" / "deferred_work_intake_patched.py"
    tmp_script.parent.mkdir(parents=True, exist_ok=True)
    tmp_script.write_text(patched, encoding="utf-8")
    spec = importlib.util.spec_from_file_location("deferred_work_intake_patched", tmp_script)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["deferred_work_intake_patched"] = mod
    spec.loader.exec_module(mod)
    return mod


def test_intake_promotes_canary_frontmatter_deferral(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(
        repo,
        "pyforge-doctor",
        "spec-14-1-canary.md",
        CANARY_DEFERRED_YAML,
    )
    _write_tracked(repo, "pyforge-doctor", "# empty ledger\n")

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "ingested"
    tracked = _tracked(repo, "pyforge-doctor")
    text = tracked.read_text(encoding="utf-8")
    assert "spec-deferred" in text
    assert "GitHub-releases fallback" in text
    assert "bmad_method.py" in text
    assert "status: open" in text


def test_intake_is_idempotent(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-marshal", "spec-25-6-test.md", CANARY_DEFERRED_YAML)
    _write_tracked(repo, "pyforge-marshal", "")

    mod = _load_intake_module(repo)
    first = mod._ingest_project("marshal", _home(mod, "marshal"))
    second = mod._ingest_project("marshal", _home(mod, "marshal"))

    assert first.status == "ingested"
    assert second.status == "no-op"
    assert "already in tracked ledger" in second.message


def test_intake_marks_long_summary_truncation_instead_of_silently_corrupting(
    tmp_path: Path,
) -> None:
    # DW-FU-21-8-6: a `summary:` over 500 chars used to be hard-sliced with no
    # marker -- silent, mid-sentence data loss in the promoted ledger heading AND
    # `summary:` line. It must now say so (and the original length must be
    # recoverable), not disappear.
    long_summary = "The widget subsystem silently drops every third request. " * 12
    assert len(long_summary) > 500
    long_summary_yaml = f"""\
---
title: canary spec
status: done
deferred:
  - summary: {long_summary.strip()!r}
    evidence: seen in prod logs
    location: src/pyforge/doctor/sources/widget.py
    severity: medium
---

# Canary
"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "spec-long-summary.md", long_summary_yaml)
    _write_tracked(repo, "pyforge-doctor", "# empty ledger\n")

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "ingested"
    tracked = _tracked(repo, "pyforge-doctor")
    text = tracked.read_text(encoding="utf-8")
    flat_original = " ".join(long_summary.split()).strip()
    assert "[truncated" in text
    assert str(len(flat_original)) in text  # original length recoverable, not lost


def test_intake_no_op_without_frontmatter_deferred(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(
        repo,
        "pyforge-doctor",
        "spec-plain.md",
        "---\ntitle: plain\nstatus: done\n---\n\n# Plain\n",
    )
    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))
    assert outcome.status == "no-op"


UNCITED_DEFERRED_YAML = """\
---
title: uncited spec
status: done
deferred:
  - summary: deferred to a later story
    evidence: out of scope for this pass
    severity: medium
---

# Uncited
"""


def test_intake_refuses_entry_with_no_resolvable_location(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "spec-uncited.md", UNCITED_DEFERRED_YAML)
    tracked = _write_tracked(repo, "pyforge-doctor", "# existing ledger\n")

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "refused"
    assert outcome.refused == 1
    assert tracked.read_text(encoding="utf-8") == "# existing ledger\n"
    captured = capsys.readouterr()
    assert "spec-uncited.md" in captured.err
    assert "missing resolvable `location:`" in captured.err


def test_intake_main_exits_nonzero_when_all_refused(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "spec-uncited.md", UNCITED_DEFERRED_YAML)
    _write_tracked(repo, "pyforge-doctor", "# existing ledger\n")

    mod = _load_intake_module(repo)
    old_argv = sys.argv
    try:
        sys.argv = ["deferred_work_intake.py", "--fix", "--project", "doctor"]
        assert mod.main() == 1
    finally:
        sys.argv = old_argv


def test_intake_preserves_pre_existing_ledger_on_append(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    existing = """\
# ledger

### DW-OLD-1: pre-existing entry

- source_spec: `old-spec.md`
  summary: keep me verbatim
  status: open
"""
    _write_spec(repo, "pyforge-doctor", "spec-good.md", CANARY_DEFERRED_YAML)
    tracked = _write_tracked(repo, "pyforge-doctor", existing)

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "ingested"
    text = tracked.read_text(encoding="utf-8")
    assert "keep me verbatim" in text
    assert "GitHub-releases fallback" in text


EVIDENCE_ONLY_DEFERRED_YAML = """\
---
title: evidence-only spec
status: done
deferred:
  - summary: tighten the parser
    evidence: |-
      `src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py` over-matches
    severity: medium
---

# Evidence only
"""


def test_intake_accepts_deferral_with_path_only_in_evidence(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "spec-evidence-only.md", EVIDENCE_ONLY_DEFERRED_YAML)
    _write_tracked(repo, "pyforge-doctor", "# empty ledger\n")

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "ingested"
    text = _tracked(repo, "pyforge-doctor").read_text(encoding="utf-8")
    assert "tighten the parser" in text
    assert "chain.py" in text


def test_intake_accepts_resolvable_entry_and_refuses_uncited_in_same_run(
    tmp_path: Path,
) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "spec-good.md", CANARY_DEFERRED_YAML)
    _write_spec(repo, "pyforge-doctor", "spec-uncited.md", UNCITED_DEFERRED_YAML)
    _write_tracked(repo, "pyforge-doctor", "# empty ledger\n")

    mod = _load_intake_module(repo)
    outcome = mod._ingest_project("doctor", _home(mod, "doctor"))

    assert outcome.status == "ingested"
    assert outcome.refused == 1
    text = _tracked(repo, "pyforge-doctor").read_text(encoding="utf-8")
    assert "GitHub-releases fallback" in text
    assert "deferred to a later story" not in text


def test_after_intake_a_plans_deferral_has_its_tracked_twin(tmp_path: Path) -> None:
    """Then (doctor Story 83.7): a plan whose ``deferred:`` entry has no twin FAILs ``deferred-work``, and passes once
    intake has run: intake writes the twin to the initiative's ledger, where the detector looks for it."""
    from pyforge.doctor.sources import chain

    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "pyforge-doctor", "story-canary-plan.md", CANARY_DEFERRED_YAML)
    _write_tracked(repo, "pyforge-doctor", "# empty ledger\n")
    (repo / "scripts" / ".deferred-work-baseline.json").parent.mkdir(parents=True, exist_ok=True)
    (repo / "scripts" / ".deferred-work-baseline.json").write_text("{}", encoding="utf-8")

    def only(findings) -> list[str]:
        return [f.evidence["tier3"] for f in findings if f.check == "spec-frontmatter-only-deferral"]

    plan = _tickets(repo, "pyforge-doctor") / "story-canary-plan.md"
    assert only(chain.gather_deferred_work(repo)) == [plan.relative_to(repo).as_posix()]

    mod = _load_intake_module(repo)
    assert mod._ingest_project("doctor", _home(mod, "doctor")).status == "ingested"

    assert only(chain.gather_deferred_work(repo)) == []


def test_a_guild_plans_deferral_is_ingested_and_its_twin_clears_the_check(tmp_path: Path) -> None:
    """Fix after the review of doctor Story 83.7 (F1): the guild's initiative holds no station, and its plans' deferrals
    mint ``DW-guild-...`` ids like a station's; ``--fix`` ingests them, and a second run finds them already there."""
    from pyforge.doctor.sources import chain

    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(repo, "guild", "story-canary-plan.md", CANARY_DEFERRED_YAML)
    _write_tracked(repo, "guild", "# empty ledger\n")
    (repo / "scripts" / ".deferred-work-baseline.json").parent.mkdir(parents=True, exist_ok=True)
    (repo / "scripts" / ".deferred-work-baseline.json").write_text("{}", encoding="utf-8")

    def only(findings) -> list[str]:
        return [f.evidence["tier3"] for f in findings if f.check == "spec-frontmatter-only-deferral"]

    plan = _tickets(repo, "guild") / "story-canary-plan.md"
    assert only(chain.gather_deferred_work(repo)) == [plan.relative_to(repo).as_posix()]

    mod = _load_intake_module(repo)
    first = mod._ingest_project("guild", _home(mod, "guild"))

    assert first.status == "ingested", first.message
    text = _tracked(repo, "guild").read_text(encoding="utf-8")
    assert re.search(r"^### DW-guild-[A-Za-z0-9-]+: GitHub-releases fallback", text, re.M), text
    assert only(chain.gather_deferred_work(repo)) == []
    assert mod._ingest_project("guild", _home(mod, "guild")).status == "no-op"


# --- marshal Story 142.2: a deferral written as a bullet ---

RESULT_WITH_BULLETS = """\
---
title: "Canary"
ticket: 1
status: built
review: "medium"
---

## Follow-ups

- The reader drops a tab. `scripts/canary.py:3` splits on a blank. Severity: low
- The writer keeps no lock. `scripts/canary.py:9`
"""

REVIEW_NOTES = """\
# Deferred work

## Deferred from: code review (2026-12-24)

- [ ] [Review][Defer] The cache is never cleared [scripts/canary.py:12] — deferred: it was so before.
"""


def _write_canary(repo: Path) -> None:
    """The file the bullets above name: a bullet's location is a file that is in the repository."""
    (repo / "scripts").mkdir(parents=True, exist_ok=True)
    (repo / "scripts" / "canary.py").write_text("X = 1\n", encoding="utf-8")


def _main(mod, monkeypatch: pytest.MonkeyPatch, project: str) -> int:
    monkeypatch.setattr(sys, "argv", ["deferred_work_intake.py", "--fix", "--project", project])
    return mod.main()


def test_the_bullets_of_a_result_file_and_of_a_deferred_work_file_reach_the_ledger_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_canary(repo)
    _write_spec(repo, "pyforge-doctor", "story-canary-result.md", RESULT_WITH_BULLETS)
    tracked = _write_tracked(repo, "pyforge-doctor", "# ledger\n")
    (tracked.parent / "deferred-work.md").write_text(REVIEW_NOTES, encoding="utf-8")

    mod = _load_intake_module(repo)
    assert _main(mod, monkeypatch, "doctor") == 0

    text = tracked.read_text(encoding="utf-8")
    assert re.findall(r"^  location: (.*)$", text, re.M) == [
        "scripts/canary.py:3",
        "scripts/canary.py:9",
        "scripts/canary.py:12",
    ]
    assert len(set(re.findall(r"^### (DW-doctor-\S+):", text, re.M))) == 3
    assert re.findall(r"^  severity: (.*)$", text, re.M) == ["low"]

    assert _main(mod, monkeypatch, "doctor") == 0
    assert tracked.read_text(encoding="utf-8") == text


@pytest.mark.parametrize(
    ("key", "rows"),
    [('review: "medium"\n', 1), ('blocked_reason: "waits on a ruling"\n', 1), ("", 0)],
    ids=["review", "blocked-reason", "an-earlier-plan"],
)
def test_a_follow_up_of_a_plan_a_v7_3_0_build_wrote_into_reaches_the_ledger_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, key: str, rows: int
) -> None:
    """Marshal Story 142.6: v7.3.0 writes its result into the Story's plan where it has one. A bullet of another section
    of that plan gives no row, and neither does a plan with neither key."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_canary(repo)
    bullet = "- The reader drops a tab. `scripts/canary.py:3` splits on a blank."
    head = f'---\ntitle: "Canary"\nticket: 1\nstatus: built\n{key}---\n'
    body = f"\n## Review\n\n- A finding of the review. `scripts/canary.py:3`\n\n## Follow-ups\n\n{bullet}\n"
    _write_spec(repo, "pyforge-doctor", "story-canary-plan.md", f"{head}{body}")
    tracked = _write_tracked(repo, "pyforge-doctor", "# ledger\n")
    mod = _load_intake_module(repo)

    assert _main(mod, monkeypatch, "doctor") == 0

    text = tracked.read_text(encoding="utf-8")
    assert re.findall(r"^  evidence: (.*)$", text, re.M) == [bullet[2:]] * rows
    assert _main(mod, monkeypatch, "doctor") == 0
    assert tracked.read_text(encoding="utf-8") == text


def test_a_bullet_that_names_no_file_is_refused_as_an_uncited_item_is(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """The exit code, the ledger and the opening of the message are those of
    ``test_intake_refuses_entry_with_no_resolvable_location``."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_spec(
        repo,
        "pyforge-doctor",
        "story-canary-result.md",
        "---\ntitle: Canary\n---\n\n## Follow-ups\n\n- The reader drops a tab in `scripts/gone.py`.\n",
    )
    tracked = _write_tracked(repo, "pyforge-doctor", "# existing ledger\n")

    assert _main(_load_intake_module(repo), monkeypatch, "doctor") == 1

    assert tracked.read_text(encoding="utf-8") == "# existing ledger\n"
    err = capsys.readouterr().err
    assert "story-canary-result.md" in err
    assert "missing resolvable `location:`" in err


@pytest.mark.parametrize(("old", "new"), [("canary.py:3", "other.py:9"), ("loses a row", "loses a column")])
def test_a_second_bullet_with_the_first_one_s_opening_words_gets_its_own_row(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, old: str, new: str
) -> None:
    """The second bullet names another file, or another problem of the same file, and is written after the first has
    its row; it stands twice in the file and is one row."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_canary(repo)
    (repo / "scripts" / "other.py").write_text("X = 1\n", encoding="utf-8")
    first = "- The writer takes no lock. `scripts/canary.py:3` loses a row under two writers.\n"
    second = first.replace(old, new)
    text = f"---\ntitle: Canary\n---\n\n## Follow-ups\n\n{first}"
    result = _write_spec(repo, "pyforge-doctor", "story-canary-result.md", text)
    tracked = _write_tracked(repo, "pyforge-doctor", "# ledger\n")
    mod = _load_intake_module(repo)
    assert _main(mod, monkeypatch, "doctor") == 0

    result.write_text(text + second + second, encoding="utf-8")
    assert _main(mod, monkeypatch, "doctor") == 0

    assert re.findall(r"^  evidence: (.*)$", tracked.read_text(encoding="utf-8"), re.M) == [
        first[2:-1],
        second[2:-1],
    ]


def test_a_bullet_whose_severity_is_none_of_the_three_is_refused_and_says_so(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo = tmp_path / "repo"
    repo.mkdir()
    _write_canary(repo)
    _write_spec(
        repo,
        "pyforge-doctor",
        "story-canary-result.md",
        "---\ntitle: Canary\n---\n\n## Follow-ups\n\n- The reader drops a tab in `scripts/canary.py`. Severity: critical\n",
    )
    tracked = _write_tracked(repo, "pyforge-doctor", "# existing ledger\n")

    assert _main(_load_intake_module(repo), monkeypatch, "doctor") == 1

    assert tracked.read_text(encoding="utf-8") == "# existing ledger\n"
    out, err = capsys.readouterr()
    assert "story-canary-result.md" in err
    assert "Severity: critical" in err
    assert "this run wrote no row for a refused deferral" in out
    assert "location" not in out + err
