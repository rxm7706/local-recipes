"""Unit tests for ``pyforge.doctor.sources.home_path_citations`` (Story 86.2, DOCTOR-CAP-111).

Every ``gather()``-level test drives a REAL tmp git repository (never a mocked subprocess call), as
``test_sources_frozen_path.py`` does. The module reads nothing of the repository it lives in, so it runs in the package
half of the doctor suite and carries no mark; the one test of the real tree is in
``test_live_sources_home_path_citations.py``.

The citations the fixtures hold are built from parts. This repository's own rule is that no document names a
home-directory path or a file of an agent's private memory, and a test module is a document a reader greps.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from pyforge.doctor.models import UNEVALUABLE_EVIDENCE_KEY, DoctorStatus, Finding, Source
from pyforge.doctor.sources import __main__ as dispatch
from pyforge.doctor.sources import home_path_citations

_LEAKY_GIT_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_CEILING_DIRECTORIES",
    "GIT_COMMON_DIR",
)

# A contributor's git config decides nothing here; the citations below are assembled, never written whole.
_HOME_ABS = "/" + "home" + "/alice"
_USERS_ABS = "/" + "Users" + "/bob"
_TILDE = "~" + "/"
_HOME_VAR = "$" + "HOME" + "/"
_HOME_BRACED = "$" + "{HOME}" + "/"
_PRIVATE_NOTE = "feedback_" + "keep_the_rule"
_CHECK = "home-path-citation"
_SUMMARY = "home-path-citations"


@pytest.fixture(autouse=True)
def _isolate_git_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in _LEAKY_GIT_VARS:
        monkeypatch.delenv(var, raising=False)


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def _repo(tmp_path: Path, files: dict[str, str]) -> Path:
    """A git repository at ``tmp_path / 'repo'`` whose tracked files are exactly ``files``."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")
    for rel, text in files.items():
        path = repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "fixture")
    return repo


def _fails(findings: tuple[Finding, ...]) -> list[Finding]:
    return [f for f in findings if f.status is DoctorStatus.FAIL]


def _summary(findings: tuple[Finding, ...]) -> Finding:
    rows = [f for f in findings if f.check == _SUMMARY]
    assert len(rows) == 1, f"expected one summary row, got {[f.check for f in findings]}"
    return rows[0]


def _doc(text: str) -> dict[str, str]:
    return {"docs/how-to/example.md": text + "\n"}


# --- AC1: each citation form fails -------------------------------------------------------------------------------

_CITATION_FORMS = {
    "home-abs": f"The rule is in {_HOME_ABS}/notes/plan.md and nowhere else.",
    "home-abs-users": f"The rule is in {_USERS_ABS}/notes/plan.md and nowhere else.",
    "home-tilde": f"The rule is in {_TILDE}notes/plan.md and nowhere else.",
    "home-var": f"The rule is in {_HOME_VAR}notes/plan.md and nowhere else.",
    "home-var-braced": f"The rule is in {_HOME_BRACED}notes/plan.md and nowhere else.",
    "home-link": f"The rule is in [the plan]({_TILDE}notes/plan.md).",
    "wiki-feedback": "The rule is in [[" + "feedback_" + "keep_the_rule]].",
    "wiki-project": "The rule is in [[" + "project_" + "the_state]].",
    "wiki-reference": "The rule is in [[" + "reference_" + "the_table]].",
    "wiki-user": "The rule is in [[" + "user_" + "the_operator]].",
    "memory-link": f"The rule is in [the rule](../../memory/{_PRIVATE_NOTE}.md).",
}


@pytest.mark.parametrize("form", sorted(_CITATION_FORMS))
def test_each_citation_form_is_one_fail_naming_its_file_and_line(tmp_path: Path, form: str) -> None:
    repo = _repo(tmp_path, _doc("# Title\n\n" + _CITATION_FORMS[form]))

    findings = home_path_citations.gather(repo)

    fails = _fails(findings)
    assert len(fails) == 1, [f.message for f in findings]
    assert fails[0].check == _CHECK
    assert fails[0].source is Source.HOME_PATH_CITATIONS
    assert fails[0].evidence["path"] == "docs/how-to/example.md"
    assert fails[0].evidence["line"] == 3
    assert fails[0].evidence["form"].split("-")[0] in {"home", "wiki", "memory"}
    assert "docs/how-to/example.md:3" in fails[0].message


@pytest.mark.parametrize("form", sorted(_CITATION_FORMS))
def test_each_citation_form_exits_two_through_the_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], form: str
) -> None:
    repo = _repo(tmp_path, _doc(_CITATION_FORMS[form]))
    monkeypatch.chdir(repo)

    assert dispatch.main(["home-path-citations"]) == 2
    assert f"[home-path-citations] {_CHECK}: fail" in capsys.readouterr().out


def test_the_forms_are_named_apart(tmp_path: Path) -> None:
    text = "\n".join(_CITATION_FORMS.values())
    repo = _repo(tmp_path, _doc(text))

    forms = sorted(f.evidence["form"] for f in _fails(home_path_citations.gather(repo)))

    assert forms == sorted(
        [
            "home-abs",
            "home-abs",
            "home-tilde",
            "home-var",
            "home-var",
            "home-tilde",
            "wiki-link",
            "wiki-link",
            "wiki-link",
            "wiki-link",
            "memory-link",
        ]
    )


# --- AC1: each location form and each placeholder form passes -----------------------------------------------------

_LOCATION_FORMS = {
    "a folder, tilde": f"Scratch goes in {_TILDE}.cache/preflight-tmp/ by default.",
    "a folder, absolute": f"The checkout sits under {_HOME_ABS}/work/ on one machine.",
    "a folder, variable": f"Put it under {_HOME_VAR}projects/ first.",
    "a bare folder name, tilde": f"Clone it into {_TILDE}projects",
    "a bare folder name, variable": f"Clone it into {_HOME_VAR}projects.",
    "a tool's own file, dotfile": f"Credentials go in {_TILDE}.netrc.",
    "a tool's own file, in its folder": f"Set the index in {_TILDE}.pixi/config.toml.",
    "a tool's own file, at the home root": f"Servers are listed in {_TILDE}.claude.json.",
    "a tool's own file, below the config root": f"Set it in {_TILDE}.config/pip/pip.conf.",
    "a file in the documented scratch folder": f"Write the report to {_HOME_VAR}.cache/pyforge-preflight-tmp/junit-1.xml.",
    "a file deeper in the documented scratch folder": f"Write it to {_TILDE}.cache/pyforge-preflight-tmp/run/junit-1.xml.",
    "a log directly under the cache root": f"The log is {_TILDE}.cache/nightly-compile.log.",
    "a tool's own file, braced variable": f"Credentials go in {_HOME_BRACED}.docker/config.json.",
}

_PLACEHOLDER_FORMS = {
    "a folder placeholder, tilde": f"Read {_TILDE}<project>/notes/plan.md first.",
    "a folder placeholder, variable": f"Read {_HOME_VAR}<project>/notes/plan.md first.",
    "a placeholder inside a longer path": f"Read {_TILDE}.claude/projects/<encoded-path>/memory/{_PRIVATE_NOTE}.md first.",
    "a wiki placeholder, feedback": "Capture it as [[" + "feedback_" + "<name>]].",
    "a wiki placeholder, project": "Capture it as [[" + "project_" + "<name>]].",
    "a wiki placeholder, reference": "Capture it as [[" + "reference_" + "<name>]].",
    "a wiki placeholder, user": "Capture it as [[" + "user_" + "<name>]].",
    "a team record link": "See [the record](../../.agents/memory/feedback/the-rule.md).",
    "a wiki link to a team record": "See [[the-rule]].",
}


@pytest.mark.parametrize("form", sorted(_LOCATION_FORMS))
def test_a_location_named_as_a_location_is_not_a_citation(tmp_path: Path, form: str) -> None:
    repo = _repo(tmp_path, _doc(_LOCATION_FORMS[form]))

    findings = home_path_citations.gather(repo)

    assert _fails(findings) == [], [f.message for f in findings]
    assert _summary(findings).status is DoctorStatus.OK


@pytest.mark.parametrize("form", sorted(_PLACEHOLDER_FORMS))
def test_a_placeholder_in_angle_brackets_is_not_a_citation(tmp_path: Path, form: str) -> None:
    repo = _repo(tmp_path, _doc(_PLACEHOLDER_FORMS[form]))

    findings = home_path_citations.gather(repo)

    assert _fails(findings) == [], [f.message for f in findings]


@pytest.mark.parametrize(
    "form", ["a folder, tilde", "a tool's own file, in its folder", "a placeholder inside a longer path"]
)
def test_a_location_or_placeholder_exits_zero_through_the_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], form: str
) -> None:
    text = {**_LOCATION_FORMS, **_PLACEHOLDER_FORMS}[form]
    repo = _repo(tmp_path, _doc(text))
    monkeypatch.chdir(repo)

    assert dispatch.main(["home-path-citations"]) == 0
    assert "fail" not in capsys.readouterr().out


def test_a_file_deeper_in_a_tools_folder_than_its_own_slot_is_a_citation(tmp_path: Path) -> None:
    text = "\n".join(
        [
            f"A note: {_TILDE}.claude/projects/-enc-path/memory/the-rule.md.",
            f"A scratch note: {_TILDE}.cache/work/churn/pass.md.",
            f"A command: {_TILDE}.claude/commands/group/deep/search.md.",
        ]
    )
    repo = _repo(tmp_path, _doc(text))

    fails = _fails(home_path_citations.gather(repo))

    assert [f.evidence["line"] for f in fails] == [1, 2, 3]
    assert {f.evidence["form"] for f in fails} == {"home-tilde"}


@pytest.mark.parametrize("prefix", [_TILDE, _HOME_VAR])
def test_a_file_in_a_work_folder_of_the_cache_is_a_citation(tmp_path: Path, prefix: str) -> None:
    repo = _repo(tmp_path, _doc(f"A work note: {prefix}.cache/some-work/notes.md."))

    fails = _fails(home_path_citations.gather(repo))

    assert [f.evidence["citation"] for f in fails] == [f"{prefix}.cache/some-work/notes.md"]


def test_only_the_preflight_scratch_folder_of_the_cache_is_a_location(tmp_path: Path) -> None:
    text = "\n".join(
        [
            f"Scratch: {_TILDE}.cache/pyforge-preflight-tmp/notes.md.",
            f"A sibling: {_TILDE}.cache/pyforge-preflight-tmp-old/notes.md.",
            f"A twin: {_TILDE}.cache/other/pyforge-preflight-tmp/notes.md.",
        ]
    )
    repo = _repo(tmp_path, _doc(text))

    assert [f.evidence["line"] for f in _fails(home_path_citations.gather(repo))] == [2, 3]


@pytest.mark.parametrize("mark", [".", ":", "!", "?"])
def test_a_sentence_mark_after_a_file_path_is_not_part_of_the_citation(tmp_path: Path, mark: str) -> None:
    repo = _repo(tmp_path, _doc(f"Read {_TILDE}notes/plan.md{mark}"))

    fails = _fails(home_path_citations.gather(repo))

    assert [f.evidence["citation"] for f in fails] == [f"{_TILDE}notes/plan.md"]


@pytest.mark.parametrize("mark", [".", ":", "!", "?"])
def test_a_sentence_mark_after_a_folder_path_does_not_make_it_a_file(tmp_path: Path, mark: str) -> None:
    repo = _repo(tmp_path, _doc(f"Clone it into {_TILDE}projects/foo{mark}"))

    assert _fails(home_path_citations.gather(repo)) == []


@pytest.mark.parametrize(
    ("scheme_path", "citation"),
    [
        (f"file://{_HOME_ABS}/notes.md", f"{_HOME_ABS}/notes.md"),
        (f"file://{_USERS_ABS}/notes.md", f"{_USERS_ABS}/notes.md"),
    ],
)
def test_a_file_url_into_a_home_folder_is_a_citation(tmp_path: Path, scheme_path: str, citation: str) -> None:
    repo = _repo(tmp_path, _doc(f"Open {scheme_path} now."))

    fails = _fails(home_path_citations.gather(repo))

    assert [(f.evidence["form"], f.evidence["citation"]) for f in fails] == [("home-abs", citation)]


def test_an_extensionless_name_directly_under_a_home_folder_is_a_citation(tmp_path: Path) -> None:
    text = "\n".join([f"Read {_HOME_ABS}/LEAD-NOTES.", f"Read {_USERS_ABS}/LEAD-NOTES"])
    repo = _repo(tmp_path, _doc(text))

    fails = _fails(home_path_citations.gather(repo))

    assert [(f.evidence["form"], f.evidence["citation"]) for f in fails] == [
        ("home-abs", f"{_HOME_ABS}/LEAD-NOTES"),
        ("home-abs", f"{_USERS_ABS}/LEAD-NOTES"),
    ]


def test_an_extensionless_path_deeper_than_a_home_folder_names_no_file_we_can_tell(tmp_path: Path) -> None:
    text = "\n".join([f"Work in {_HOME_ABS}/work/app.", f"Work in {_HOME_ABS}/work/", f"A tool: {_HOME_ABS}/"])
    repo = _repo(tmp_path, _doc(text))

    assert _fails(home_path_citations.gather(repo)) == []


def test_a_home_path_in_a_folder_the_user_names_is_a_citation_even_when_it_is_a_dotfile(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _doc(f"Copy {_TILDE}projects/app/.envrc into place."))

    assert len(_fails(home_path_citations.gather(repo))) == 1


def test_an_absolute_home_path_to_a_tools_own_file_is_still_a_citation(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _doc(f"Credentials sit in {_HOME_ABS}/.netrc."))

    assert [f.evidence["form"] for f in _fails(home_path_citations.gather(repo))] == ["home-abs"]


# --- a link to a private note: judged by whether it resolves -----------------------------------------------------


def test_a_link_to_a_private_named_note_that_resolves_to_a_tracked_file_is_not_a_citation(tmp_path: Path) -> None:
    files = {
        "docs/how-to/example.md": f"See [the rule](../notes/{_PRIVATE_NOTE}.md#why).\n",
        f"docs/notes/{_PRIVATE_NOTE}.md": "# The rule\n",
    }
    repo = _repo(tmp_path, files)

    assert _fails(home_path_citations.gather(repo)) == []


def test_a_link_to_a_private_named_note_that_resolves_to_no_tracked_file_is_a_citation(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _doc(f"See [the rule](../notes/{_PRIVATE_NOTE}.md#why)."))

    fails = _fails(home_path_citations.gather(repo))

    assert [f.evidence["form"] for f in fails] == ["memory-link"]
    assert fails[0].evidence["citation"].endswith(f"{_PRIVATE_NOTE}.md")


def test_a_link_to_an_ordinary_missing_file_is_not_this_sources_business(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _doc("See [the page](../missing/other-page.md)."))

    assert _fails(home_path_citations.gather(repo)) == []


# --- AC2: a record is counted and not judged ---------------------------------------------------------------------


def _record_files() -> dict[str, str]:
    cite = f"A note in {_TILDE}notes/plan.md and [[" + "feedback_" + "keep_the_rule]].\n"
    return {
        "archive/docs/old/page.md": cite,
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/archive-v6/notes.md": cite,
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/.memlog.md": "- (event) " + cite,
        "docs/dreams/pyforge-x.md": (
            "---\ntitle: X\n---\n\n# X\n\nThe header names no home path.\n\n## 2026-12-19 — A dated entry\n\n" + cite
        ),
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-a-plan.md": (
            "---\ntitle: A\nstatus: done\n---\n\n" + cite
        ),
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-b-result.md": (
            "---\ntitle: B\nticket: 2\nstatus: done\n---\n\n" + cite
        ),
    }


def test_a_citation_in_a_record_is_counted_and_not_judged(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _record_files())

    findings = home_path_citations.gather(repo)

    assert _fails(findings) == [], [f.message for f in findings]
    summary = _summary(findings)
    assert summary.status is DoctorStatus.OK
    # Each of the six records holds two citations (the home path and the wiki link).
    assert summary.evidence["records_counted"] == 12
    assert summary.evidence["records_by_class"] == {
        "archive": 4,
        "memlog": 2,
        "dated-dream-entry": 2,
        "done-plan": 4,  # the plan's two and the result file's two (doctor Story 88.1)
    }
    assert "12 citation" in summary.message


def test_a_done_story_file_whose_slug_ends_in_result_is_judged(tmp_path: Path) -> None:
    """A result file names its Story by ``ticket``, as ``store.plans_at_revision`` tells the two apart. A Story file
    whose own slug ends in ``-result`` names none, so its ``done`` makes it no done record (Story 88.1's review)."""
    rel = "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-read-a-result.md"
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    repo = _repo(tmp_path, {rel: "---\nid: 1\ntype: story\ntitle: A\nstatus: done\n---\n\n" + cite})

    findings = home_path_citations.gather(repo)

    assert [(f.evidence["path"], f.evidence["line"]) for f in _fails(findings)] == [(rel, 8)]
    assert "done-plan" not in _summary(findings).evidence["records_by_class"]


def test_the_same_citation_outside_a_record_is_judged(tmp_path: Path) -> None:
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    files = {
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-a-plan.md": (
            "---\ntitle: A\nstatus: ready-for-dev\n---\n\n" + cite
        ),
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-b-plan.md": (
            "---\ntitle: B\nstatus: in-review\n---\n\n" + cite
        ),
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/tickets/epic-a/tickets/story-c-result.md": (
            "---\ntitle: C\nticket: 3\nstatus: built\n---\n\n" + cite
        ),
        "docs/dreams/pyforge-x.md": "---\ntitle: X\n---\n\n# X\n\n" + cite + "\n## 2026-12-19 — An entry\n\nNothing.\n",
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/deferred-work-ledger.md": cite,
    }
    repo = _repo(tmp_path, files)

    fails = _fails(home_path_citations.gather(repo))

    assert len(fails) == 5
    assert _summary(home_path_citations.gather(repo)).evidence["records_counted"] == 0


# --- scope -------------------------------------------------------------------------------------------------------


def test_the_scope_is_the_skills_the_store_docs_team_memory_and_the_root_instruction_files(tmp_path: Path) -> None:
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    inside = {
        ".agents/skills/some-skill/SKILL.md": cite,
        ".agents/memory/feedback/a-rule.md": cite,
        "_bmad-output/program-pyforge/tickets/initiative-pyforge-x/initiative-pyforge-x.md": cite,
        "docs/how-to/example.md": cite,
        "AGENTS.md": cite,
        "CLAUDE.md": cite,
        "docs/governance/machine.yaml": "note: " + cite,
        ".cursor/rules/a-rule.mdc": cite,
        "docs/data/x.json": '{"note": "' + f"A note in {_TILDE}notes/plan.md" + '"}\n',
        "docs/data/x.toml": 'note = "' + f"A note in {_TILDE}notes/plan.md" + '"\n',
    }
    outside = {
        "recipes/some-recipe/recipe.yaml": cite,
        "src/pkg/readme.md": cite,
        "scripts/tool.py": f"# {cite}",
        "docs/how-to/example.txt": cite,
        "pixi.toml": 'note = "' + f"A note in {_TILDE}notes/plan.md" + '"\n',
    }
    repo = _repo(tmp_path, {**inside, **outside})

    paths = {f.evidence["path"] for f in _fails(home_path_citations.gather(repo))}

    assert paths == set(inside)


_LOCK = '{"version": 2, "skills": {"vendor-skill": {"source": "someone/else", "computedHash": "abc"}}}\n'


def test_a_skill_the_lock_installs_is_the_vendors_text_and_is_not_judged(tmp_path: Path) -> None:
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    files = {
        "skills-lock.json": _LOCK,
        ".agents/skills/vendor-skill/SKILL.md": cite,
        ".agents/skills/vendor-skill/references/deep/page.md": cite,
        ".agents/skills/our-skill/SKILL.md": cite,
        ".agents/skills/vendor-skill-twin/SKILL.md": cite,
    }
    repo = _repo(tmp_path, files)

    findings = home_path_citations.gather(repo)

    assert {f.evidence["path"] for f in _fails(findings)} == {
        ".agents/skills/our-skill/SKILL.md",
        ".agents/skills/vendor-skill-twin/SKILL.md",
    }
    assert _summary(findings).evidence["vendored_skipped"] == 2


def test_with_no_lock_every_skill_is_judged(tmp_path: Path) -> None:
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    repo = _repo(tmp_path, {".agents/skills/vendor-skill/SKILL.md": cite})

    assert len(_fails(home_path_citations.gather(repo))) == 1


def test_a_lock_that_is_not_json_judges_every_skill_and_does_not_crash(tmp_path: Path) -> None:
    cite = f"A note in {_TILDE}notes/plan.md.\n"
    repo = _repo(tmp_path, {"skills-lock.json": "{not json", ".agents/skills/vendor-skill/SKILL.md": cite})

    assert len(_fails(home_path_citations.gather(repo))) == 1


def test_an_untracked_file_and_a_symlink_are_not_read(tmp_path: Path) -> None:
    repo = _repo(tmp_path, {"docs/how-to/clean.md": "Nothing here.\n"})
    (repo / "docs/how-to/untracked.md").write_text(f"A note in {_TILDE}notes/plan.md.\n", encoding="utf-8")
    (repo / "docs/how-to/link.md").symlink_to("untracked.md")
    _git(repo, "add", "docs/how-to/link.md")
    _git(repo, "commit", "-q", "-m", "a link")

    assert _fails(home_path_citations.gather(repo)) == []


def test_a_tracked_file_that_is_not_utf8_is_skipped_not_a_crash(tmp_path: Path) -> None:
    repo = _repo(tmp_path, {"docs/how-to/clean.md": "Nothing here.\n"})
    (repo / "docs/how-to/binary.md").write_bytes(b"\xff\xfe" + f"{_TILDE}notes/plan.md".encode())
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "binary")

    findings = home_path_citations.gather(repo)

    assert _fails(findings) == []
    assert _summary(findings).status is DoctorStatus.OK


# --- a source that cannot read says so ---------------------------------------------------------------------------


def test_a_directory_that_is_not_a_repository_is_one_unevaluable_warn(tmp_path: Path) -> None:
    findings = home_path_citations.gather(tmp_path)

    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.WARN
    assert findings[0].check == "home-path-citations-unevaluable"
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True


def test_a_repository_with_nothing_in_scope_is_one_unevaluable_warn(tmp_path: Path) -> None:
    repo = _repo(tmp_path, {"src/pkg/mod.py": "x = 1\n"})

    findings = home_path_citations.gather(repo)

    assert [f.check for f in findings] == ["home-path-citations-unevaluable"]
    assert findings[0].evidence[UNEVALUABLE_EVIDENCE_KEY] is True


def test_a_clean_tree_is_one_ok_row_that_counts_what_it_read(tmp_path: Path) -> None:
    repo = _repo(tmp_path, {"docs/how-to/a.md": "Clean.\n", "docs/how-to/b.md": "Clean.\n", "src/x.py": "x = 1\n"})

    findings = home_path_citations.gather(repo)

    assert len(findings) == 1
    assert findings[0].status is DoctorStatus.OK
    assert findings[0].check == _SUMMARY
    assert findings[0].evidence["files_scanned"] == 2
    assert findings[0].evidence["records_counted"] == 0


def test_the_evidence_carries_the_matched_citation_text(tmp_path: Path) -> None:
    repo = _repo(tmp_path, _doc(f"Read {_TILDE}notes/plan.md now."))

    fail = _fails(home_path_citations.gather(repo))[0]

    assert fail.evidence["citation"] == f"{_TILDE}notes/plan.md"
