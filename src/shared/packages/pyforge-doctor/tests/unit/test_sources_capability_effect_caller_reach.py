"""Unit tests for ``sources.capability_effect`` caller reach (Story 21.9).

Doctor Story 83.3 restated the trees: each is a v7 program store built by the testing kit's builder. A capability is a
requirement line of the doctor initiative's ticket; an entry of an epic's ``tickets.toml`` covers it by its prefixed
id, and the entry's ``Surface`` is its plan's ``surface``, else its story file's, else the ``**Surface:**`` field its
``description`` carries from v6. Doctor Story 83.15 made that join the one the flag inventory reads too
(``_initiative_capabilities``) and removed the v6 text joins over ``epics.md`` blocks and story specs.
"""

from __future__ import annotations

import subprocess
from collections.abc import Mapping, Sequence
from pathlib import Path

import pytest
from pyforge.core import planning_store
from pyforge.testing_kit import ticket_store as kit

from pyforge.doctor.sources import capability_effect

# Doctor Story 58.1 (DOCTOR-CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_capability_effect_caller_reach.py.

_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "capability_effect"
#: The doctor initiative's project, and where its package sits under a checkout root.
_PROJECT = "pyforge-doctor"
_PACKAGE = "src/shared/packages/pyforge-doctor"
_STATION = f"{_PACKAGE}/src/pyforge/doctor"


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    subprocess.run(
        ["git", "config", "user.email", "doctor-test@example.com"],
        cwd=repo,
        check=True,
    )
    subprocess.run(["git", "config", "user.name", "Doctor Test"], cwd=repo, check=True)
    subprocess.run(["git", "config", "commit.gpgsign", "false"], cwd=repo, check=True)


def _commit_all(repo: Path, message: str = "seed") -> None:
    subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
    subprocess.run(["git", "commit", "-q", "-m", message], cwd=repo, check=True)


def _cap(n: int = 1) -> str:
    """The prefixed id of the doctor initiative's capability ``n``."""
    return f"DOCTOR-CAP-{n}"


def _entry(
    n: int,
    *,
    covers: Sequence[str] = (_cap(1),),
    surface: Sequence[str] | None = None,
    story_surface: Sequence[str] | None = None,
    description: str | None = None,
) -> kit.Entry:
    """Entry ``n`` covering ``covers``, whose plan holds ``surface`` and whose story file holds ``story_surface``
    (each written only when given) and whose ``description`` is the v6 story text the conversion carries."""
    return kit.Entry(
        id=n,
        title=f"Story {n}",
        covers=covers,
        description=description,
        story={"surface": list(story_surface)} if story_surface is not None else None,
        plan=kit.Plan(status="done", frontmatter={"surface": list(surface)}) if surface is not None else None,
    )


def _store(
    root: Path,
    *entries: kit.Entry,
    caps: int = 1,
    status: str = "in-progress",
    files: Mapping[str, str] | None = None,
) -> Path:
    """A checkout root holding the doctor initiative: ``caps`` capability lines (``DOCTOR-CAP-1`` on) in its ticket,
    one epic with ``entries``, and ``files`` (a path relative to the initiative's folder to its text)."""
    body = "## Requirements\n\n" + "".join(f"- {_cap(n)}: capability {n}\n" for n in range(1, caps + 1))
    epic = kit.Epic(id=1, title="Capability reach", entries=entries)
    kit.build_store(
        root,
        [kit.Initiative(name="doctor", frontmatter={"status": status}, body=body, epics=(epic,), files=files or {})],
    )
    return root


def test_document_surface_reports_not_applicable(tmp_path: Path) -> None:
    # The entry's description is the v6 story text; its ``**Surface:**`` field names a Markdown file.
    description = (_FIXTURES / "epics-doc-surface.md").read_text(encoding="utf-8")
    _store(tmp_path, _entry(1, description=description))

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert len(findings) == 1
    assert findings[0].check == "capability-effect-document-surface"
    assert "not applicable, document surface" in findings[0].message
    assert findings[0].evidence["cap"] == _cap(1)


def test_missing_surface_path_is_named(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _store(tmp_path, _entry(1, surface=["src/no/such/module.py"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-absent-surface-path" for f in findings)
    missing = next(f for f in findings if f.check == "capability-effect-absent-surface-path")
    assert "src/no/such/module.py" in missing.message
    assert _cap(1) in missing.message


def test_unreadable_epics_emits_named_finding(tmp_path: Path) -> None:
    _store(tmp_path, _entry(1, surface=["src/x.py"]))
    # An initiative ticket whose frontmatter does not parse cannot be read, so the tree cannot be evaluated.
    folder = planning_store.initiative_dir(tmp_path, "doctor")
    (folder / f"{folder.name}.md").write_text("---\ntitle: [unclosed\n---\n", encoding="utf-8")

    findings = capability_effect.gather_caller_reach(tmp_path)

    unreadable = [f for f in findings if f.check == "capability-effect-unreadable-epics"]
    assert len(unreadable) == 1
    assert unreadable[0].evidence["project"] == _PROJECT


def test_no_caller_symbol_on_synthetic_fixture(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    module = tmp_path / "src" / "packages" / "demo" / "core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def orphan_helper():\n    return 1\n", encoding="utf-8")

    _store(tmp_path, _entry(1, surface=[f"{module.relative_to(tmp_path).as_posix()} (`orphan_helper`)"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    no_caller = [f for f in findings if f.check == "capability-effect-no-caller"]
    assert len(no_caller) == 1
    assert no_caller[0].evidence["symbol"] == "orphan_helper"
    assert no_caller[0].evidence["cap"] == _cap(1)
    assert "whole-word textual scan" in no_caller[0].message


def test_external_caller_suppresses_no_caller_finding(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    module = tmp_path / "src" / "packages" / "demo" / "core.py"
    caller = tmp_path / "src" / "packages" / "demo" / "use.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def shared_fn():\n    return 1\n", encoding="utf-8")
    caller.write_text(
        "from core import shared_fn\n\ndef run():\n    return shared_fn()\n",
        encoding="utf-8",
    )

    _store(tmp_path, _entry(1, surface=[f"{module.relative_to(tmp_path).as_posix()} (`shared_fn`)"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-no-caller" for f in findings)


def test_citing_story_without_surface_line_is_named(tmp_path: Path) -> None:
    # The entry covers the capability and no plan, story file or description names a surface.
    _store(tmp_path, _entry(1))

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-surface-line" for f in findings)


def test_gather_includes_caller_reach_pass(tmp_path: Path) -> None:
    _store(tmp_path, _entry(1, surface=["docs/dreams/example.md"]), status="in-progress")

    findings = capability_effect.gather(tmp_path)

    checks = {f.check for f in findings}
    assert "capability-effect-document-surface" in checks
    assert "capability-effect-verified" not in checks


def test_test_only_reference_still_reports_no_caller(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    module = tmp_path / "src" / "packages" / "demo" / "core.py"
    test_file = tmp_path / "src" / "packages" / "demo" / "tests" / "test_core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    test_file.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def orphan_only():\n    return 1\n", encoding="utf-8")
    test_file.write_text(
        "from core import orphan_only\n\ndef test_it():\n    assert orphan_only()\n",
        encoding="utf-8",
    )

    _store(tmp_path, _entry(1, surface=[f"{module.relative_to(tmp_path).as_posix()} (`orphan_only`)"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-caller" and f.evidence.get("symbol") == "orphan_only" for f in findings)


def test_station_relative_surface_resolves_under_pyforge_package(
    tmp_path: Path,
) -> None:
    _init_repo(tmp_path)
    module = tmp_path / _STATION / "core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def station_fn():\n    return 0\n", encoding="utf-8")

    _store(tmp_path, _entry(1, surface=["core.py (`station_fn`)"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-caller" and f.evidence.get("symbol") == "station_fn" for f in findings)


def test_directory_surface_fragment_resolves_as_existing(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pkg_dir = tmp_path / _STATION / "views"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "__init__.py").write_text("", encoding="utf-8")

    rel = pkg_dir.relative_to(tmp_path).as_posix() + "/"
    _store(tmp_path, _entry(1, surface=[f"{rel} (delete)"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_brace_expansion_fragment_not_split_on_internal_comma(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    # `.py`, not `.yml`/`.md` — a document-suffixed fragment would be
    # filtered out as a document surface before reaching path resolution,
    # which would pass for the wrong reason (see the doc-suffix test
    # above) rather than exercising the brace-depth fix.
    _store(tmp_path, _entry(1, surface=["src/pkg/{mod_a,mod_b}.py"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    missing = [f for f in findings if f.check == "capability-effect-absent-surface-path"]
    assert len(missing) == 1
    assert missing[0].evidence["missing_path"] == "src/pkg/{mod_a,mod_b}.py"


def test_double_colon_symbol_suffix_resolves_path(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    module = tmp_path / "src" / "packages" / "demo" / "core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def some_fn():\n    return 1\n", encoding="utf-8")

    rel = module.relative_to(tmp_path).as_posix()
    _store(tmp_path, _entry(1, surface=[f"{rel}::some_fn"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_document_suffix_with_annotation_is_not_absent_path(tmp_path: Path) -> None:
    # The description's ``**Surface:**`` field keeps the v6 form: a backticked file, then its ``(...)`` annotation.
    _store(
        tmp_path,
        _entry(1, description="**Surface:** `install-matrix.md` (installed-stage caveat retired)\n"),
    )

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)
    assert any(f.check == "capability-effect-document-surface" for f in findings)


def test_package_relative_tests_path_resolves(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    test_file = tmp_path / _PACKAGE / "tests" / "unit" / "test_thing.py"
    test_file.parent.mkdir(parents=True, exist_ok=True)
    test_file.write_text("def test_x():\n    assert True\n", encoding="utf-8")

    # The surface sits in the entry's story file, which no plan overrides.
    _store(tmp_path, _entry(1, story_surface=["tests/unit/test_thing.py"]))
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_a_companion_named_relative_to_the_initiative_folder_resolves(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    # A file beside the initiative's ticket (a Spec's companion), named by its path relative to the initiative's folder.
    _store(
        tmp_path,
        _entry(1, surface=["sibling-target/companion.py"]),
        files={"sibling-target/companion.py": "x = 1\n"},
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_an_entrys_surface_is_its_plan_then_its_story_file_then_its_description(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _store(
        tmp_path,
        _entry(
            1,
            covers=(_cap(1),),
            surface=["plan/one.py"],
            story_surface=["story/one.py"],
            description="**Surface:** `description/one.py`\n",
        ),
        _entry(2, covers=(_cap(2),), story_surface=["story/two.py"], description="**Surface:** `description/two.py`\n"),
        _entry(3, covers=(_cap(3),), description="**Surface:** `description/three.py`\n"),
        caps=3,
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    missing = {
        f.evidence["cap"]: f.evidence["missing_path"] for f in findings if f.check.endswith("absent-surface-path")
    }
    assert missing == {_cap(1): "plan/one.py", _cap(2): "story/two.py", _cap(3): "description/three.py"}


def test_the_last_entry_covering_a_cap_names_its_surface(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _store(
        tmp_path,
        _entry(1, surface=["first/earlier.py"]),
        _entry(2, surface=["second/later.py"]),
        _entry(3),
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    # The last entry that names a surface wins; a later entry that names none does not hide it.
    assert [(f.check, f.evidence["missing_path"]) for f in findings] == [
        ("capability-effect-absent-surface-path", "second/later.py")
    ]


def test_no_planning_store_gives_no_caller_reach_findings(tmp_path: Path) -> None:
    assert capability_effect.gather_caller_reach(tmp_path) == ()


# --- corpus fallback (the path taken when `git grep` cannot run) ------------


def _write_corpus_tree(tmp_path: Path) -> None:
    """A tree exercising every branch of the corpus scan: a defining module,
    an external caller, a test-only caller, a pruned ``__pycache__`` file, a
    non-UTF-8 file, and a non-``.py`` mention that must not count."""
    src = tmp_path / "src" / "pkg"
    src.mkdir(parents=True)
    (src / "core.py").write_text(
        "def shared_fn():\n    return shared_fn\n\nclass Other:\n    pass\n",
        encoding="utf-8",
    )
    (src / "use.py").write_text(
        "from core import shared_fn\n\n\ndef shared_fn_wrapper():\n    return shared_fn()\n",
        encoding="utf-8",
    )
    (src / "notes.txt").write_text("shared_fn shared_fn\n", encoding="utf-8")
    cache = src / "__pycache__"
    cache.mkdir()
    (cache / "stale.py").write_text("shared_fn()\n", encoding="utf-8")
    (src / "binary.py").write_bytes(b"\xff\xfe shared_fn\n")
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "tool.py").write_text("x = shared_fn()  # shared_fn\n", encoding="utf-8")
    tests = tmp_path / "src" / "pkg" / "tests"
    tests.mkdir()
    (tests / "test_use.py").write_text("shared_fn()\n", encoding="utf-8")


def test_build_python_corpus_prunes_pycache_and_undecodable(tmp_path: Path) -> None:
    _write_corpus_tree(tmp_path)

    corpus = capability_effect._build_python_corpus(tmp_path)

    assert set(corpus) == {
        "src/pkg/core.py",
        "src/pkg/use.py",
        "src/pkg/tests/test_use.py",
        "scripts/tool.py",
    }
    assert corpus["scripts/tool.py"] == ["x = shared_fn()  # shared_fn"]


def test_external_reference_count_in_corpus_skips_tests_and_declarations(
    tmp_path: Path,
) -> None:
    _write_corpus_tree(tmp_path)
    corpus = capability_effect._build_python_corpus(tmp_path)
    corpus["docs/prose.md"] = ["shared_fn shared_fn"]

    count = capability_effect._external_reference_count_in_corpus(
        corpus,
        symbol="shared_fn",
        defining_rel_paths={"src/pkg/core.py"},
    )

    # core.py: only the `def shared_fn` line counts, minus the declaration
    # itself (0); use.py: the import line and the call line (2), while
    # `def shared_fn_wrapper` is not a whole-word match; scripts/tool.py: one
    # line (1). tests/ and the .md entry never count.
    assert count == 3


def test_external_reference_count_falls_back_to_corpus_without_git(
    tmp_path: Path,
) -> None:
    _write_corpus_tree(tmp_path)  # deliberately NOT a git repo
    corpus_holder: list[dict[str, list[str]] | None] = [None]

    count = capability_effect._external_reference_count(
        tmp_path,
        symbol="shared_fn",
        defining_rel_paths={"src/pkg/core.py"},
        grep_cache={},
        corpus_holder=corpus_holder,
    )

    assert count == 3
    assert corpus_holder[0] is not None  # corpus built once and cached


def _skill_script_tree(tmp_path: Path, *, link: bool) -> None:
    """A defining module and one caller that sits in a skill's script, in the real tree ``.agents/skills/`` and, when
    ``link``, behind the relative link ``.claude/skills/some-skill`` (doctor Story 83.14)."""
    module = tmp_path / "src" / "pkg" / "core.py"
    module.parent.mkdir(parents=True)
    module.write_text("def shared_fn():\n    return 1\n", encoding="utf-8")
    script = tmp_path / ".agents" / "skills" / "some-skill" / "scripts" / "run.py"
    script.parent.mkdir(parents=True)
    script.write_text("from core import shared_fn\n\nshared_fn()\n", encoding="utf-8")
    if link:
        harness = tmp_path / ".claude" / "skills"
        harness.mkdir(parents=True)
        (harness / "some-skill").symlink_to(
            Path("..", "..", ".agents", "skills", "some-skill"), target_is_directory=True
        )


def test_the_corpus_reads_a_skill_script_through_the_real_tree_once(tmp_path: Path) -> None:
    _skill_script_tree(tmp_path, link=True)

    corpus = capability_effect._build_python_corpus(tmp_path)

    assert ".agents/skills/some-skill/scripts/run.py" in corpus
    assert not [rel for rel in corpus if rel.startswith(".claude/")]


def test_a_caller_in_a_skill_script_counts_without_git_and_without_a_link(tmp_path: Path) -> None:
    _skill_script_tree(tmp_path, link=False)  # deliberately NOT a git repo, no harness link

    count = capability_effect._external_reference_count(
        tmp_path,
        symbol="shared_fn",
        defining_rel_paths={"src/pkg/core.py"},
        grep_cache={},
        corpus_holder=[None],
    )

    assert count == 2  # the import line and the call line


def test_a_surface_fragment_naming_a_skill_file_is_a_document_surface() -> None:
    assert capability_effect._is_document_surface_fragment(".agents/skills/some-skill/references/")
    assert capability_effect._is_document_surface_fragment("`.agents/skills/some-skill/SKILL.md`")
    assert not capability_effect._is_document_surface_fragment(".agents/skills/some-skill/scripts/run.py")


# --- DW-doctor-34-4: the wider Surface join (multi-line field, story-spec Parent: join) ---------------


def test_surface_field_reads_a_bullet_list_and_keeps_leading_paths() -> None:
    block = (
        "### Story 1.1: x\n\n"
        "**Type:** fix\n\n"
        "**Surface:**\n"
        "- `src/pkg/a.py` (`alpha`, `beta`): the wrapped\n"
        "  continuation line is prose.\n"
        "- Moves, each a `git mv`:\n"
        "  - `src/pkg/b.py` gains `gamma`.\n"
        "\n"
        "**Deps:** none\n"
    )

    surface = capability_effect._surface_field(block)

    assert surface == "`src/pkg/a.py` (`alpha`, `beta`), `src/pkg/b.py`"
    assert capability_effect._split_surface_fragments(surface or "") == [
        "`src/pkg/a.py` (`alpha`, `beta`)",
        "`src/pkg/b.py`",
    ]


def test_surface_field_inline_joins_indented_wrap_and_stops_at_the_next_field() -> None:
    block = "**Surface:** `a.py`,\n  `b.py`\n**Deps:** none\n- unrelated bullet\n"

    assert capability_effect._surface_field(block) == "`a.py`, `b.py`"


def test_surface_field_absent_or_bare_returns_none() -> None:
    assert capability_effect._surface_field("### Story 1.1: x\n\nno field here\n") is None
    assert capability_effect._surface_field("**Surface:**\n\n**Deps:** none\n") is None


# --- Doctor's one capability join (doctor Story 83.15) -------------------------------------------------------------


def test_the_join_keeps_every_covering_entry_in_build_order_with_its_surface_and_status(tmp_path: Path) -> None:
    """The flag inventory reads every entry that covers a capability, with its status; caller reach reads the last
    surface. A capability an entry names twice is one citation."""
    _store(
        tmp_path,
        _entry(1, surface=["first.py"]),
        kit.Entry(id=2, title="Story 2", covers=(_cap(1), _cap(1)), plan=kit.Plan(status="in-review")),
        _entry(3, covers=(_cap(2),), surface=["third.py"]),
        caps=3,
    )

    caps = capability_effect._initiative_capabilities(tmp_path, "doctor")

    cite = capability_effect.StorySurfaceCitation
    assert caps.declared == (_cap(1), _cap(2), _cap(3))
    assert caps.status == "in-progress"
    assert caps.folder == planning_store.initiative_dir(tmp_path, "doctor")
    assert dict(caps.citations) == {
        _cap(1): (cite("1.1", "`first.py`", "done"), cite("1.2", None, "in-review")),
        _cap(2): (cite("1.3", "`third.py`", "done"),),
    }
    assert capability_effect._last_surface(caps.citations[_cap(1)]) == "`first.py`"
    assert capability_effect._last_surface((cite("1.2", None, "done"),)) is None


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Parent: `spec-pyforge-marshal` MARSHL-CAP-275", {"MARSHL-CAP-275"}),
        ("MARSHL-CAP-91..93", {"MARSHL-CAP-91", "MARSHL-CAP-92", "MARSHL-CAP-93"}),
        ("MARSHL-CAP-148..MARSHL-CAP-150", {"MARSHL-CAP-148", "MARSHL-CAP-149", "MARSHL-CAP-150"}),
        ("ATLAS-CAP-1..CAP-2", {"ATLAS-CAP-1", "ATLAS-CAP-2"}),
        ("DOCTOR-CAP-1/3", {"DOCTOR-CAP-1", "DOCTOR-CAP-3"}),
        ("MARSHL-CAP-1..STEWRD-CAP-2", {"MARSHL-CAP-1", "STEWRD-CAP-2"}),
        ("DOCTOR-CAP-10..4 and DOCTOR-CAP-1..9999", set()),
        ("spec-pyforge-doctor CAP-1, DOCTOR-CAP-12x, x-DOCTOR-CAP-2, TOOLONGX-CAP-3", set()),
    ],
    ids=["bare", "range", "prefixed-range", "half-prefixed-range", "slash", "two-prefixes", "bad-range", "not-ids"],
)
def test_prefixed_caps_cited_reads_each_spelling_of_a_prefixed_id(text: str, expected: set[str]) -> None:
    assert capability_effect._prefixed_caps_cited(text) == expected


def test_parent_text_reads_the_line_and_its_wrapped_continuation() -> None:
    text = "intro\n\nParent: `spec-pyforge-marshal` MARSHL-CAP-1\n  and MARSHL-CAP-2\n\nParent: later\n"
    assert capability_effect._parent_text(text) == "`spec-pyforge-marshal` MARSHL-CAP-1 and MARSHL-CAP-2"
    assert capability_effect._parent_text("no parent here\n") == ""


def test_caller_reach_resolves_a_cap_through_its_entrys_plan_surface(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    # The entry's description cites the capability and names no surface; its plan's ``surface`` does.
    _store(
        tmp_path,
        _entry(
            1,
            description=f"Cites the cap, names no surface.\n\n**FR/AD:** {_cap(1)}\n",
            surface=["src/pkg/nowhere.py"],
        ),
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert [f.check for f in findings] == ["capability-effect-absent-surface-path"]
    assert "src/pkg/nowhere.py" in findings[0].message


def test_prefetched_greps_fill_the_cache_as_serial_lookups_would(monkeypatch, tmp_path: Path) -> None:
    """Doctor Story 68.1: the greps run side by side, once per symbol not yet cached, and the cache ends up holding
    what one lookup after another would have put there."""
    calls: list[str] = []

    def fake_run_git(target, args, *, ok_exit_codes=frozenset({0})):
        symbol = args[args.index("--") + 1]
        calls.append(symbol)
        if symbol == "broken":
            raise capability_effect.CliBridgeError("git grep failed")
        return f"src/a.py:1:{symbol}()\nsrc/b.py:7:x = {symbol}\n"

    monkeypatch.setattr(capability_effect, "run_git", fake_run_git)
    serial: dict[str, list[tuple[str, str]] | None] = {}
    for symbol in ("alpha", "beta", "broken"):
        capability_effect._git_grep_symbol_lines(tmp_path, symbol, grep_cache=serial)
    calls.clear()

    cache: dict[str, list[tuple[str, str]] | None] = {"cached": [("src/c.py", "cached")]}
    capability_effect._prefetch_symbol_greps(tmp_path, ["alpha", "beta", "alpha", "broken", "cached"], grep_cache=cache)
    assert sorted(calls) == ["alpha", "beta", "broken"]
    assert cache == {**serial, "cached": [("src/c.py", "cached")]}
    calls.clear()
    capability_effect._prefetch_symbol_greps(tmp_path, ["alpha", "beta"], grep_cache=cache)
    assert calls == []


def test_the_grep_opens_only_python_files_ignored_ones_included(monkeypatch, tmp_path: Path) -> None:
    """Doctor Story 80.1: the grep reads only ``.py`` files, the only hits the count keeps. An ignored data file that
    names the symbol never comes back (a 10 GB one drove each grep to about 9.3 GB), and an ignored Python file
    still does, as before."""
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(name, raising=False)
    _init_repo(tmp_path)
    (tmp_path / ".gitignore").write_text("data/\nvendored/\n", encoding="utf-8")
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "a.py").write_text("alpha_symbol()\n", encoding="utf-8")
    (tmp_path / "src" / "notes.md").write_text("alpha_symbol is documented here\n", encoding="utf-8")
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "index.db").write_text("row alpha_symbol\n", encoding="utf-8")
    (tmp_path / "vendored").mkdir()
    (tmp_path / "vendored" / "mod.py").write_text("x = alpha_symbol\n", encoding="utf-8")
    _commit_all(tmp_path)

    hits = capability_effect._git_grep_symbol_lines(tmp_path, "alpha_symbol", grep_cache={})

    assert hits is not None
    assert sorted(path for path, _ in hits) == ["src/a.py", "vendored/mod.py"]


def test_the_grep_asks_git_for_python_files_only(monkeypatch, tmp_path: Path) -> None:
    """Doctor Story 80.1: the narrowing is git's pathspec, not a filter after the read, so git never opens a large
    non-Python file; the symbol stays right after ``--``."""
    seen: list[list[str]] = []

    def fake_run_git(target, args, *, ok_exit_codes=frozenset({0})):
        seen.append(args)
        return ""

    monkeypatch.setattr(capability_effect, "run_git", fake_run_git)
    capability_effect._git_grep_symbol_lines(tmp_path, "alpha_symbol", grep_cache={})

    [args] = seen
    pathspecs = args[args.index("--") + 2 :]
    assert args[args.index("--") + 1] == "alpha_symbol"
    assert [spec for spec in pathspecs if not spec.startswith(":(exclude")] == [":(glob)**/*.py"]


def test_a_pycache_path_is_not_a_surface(tmp_path: Path) -> None:
    """DW-doctor-34-4-1: a glob must not report a bytecode file as a surface."""
    package = tmp_path / "pkg"
    cache = package / "__pycache__"
    cache.mkdir(parents=True)
    (package / "mod.py").write_text("x = 1\n", encoding="utf-8")
    (cache / "mod.cpython-314.pyc").write_bytes(b"pyc")
    found = capability_effect._resolve_surface_paths(tmp_path, "`pkg/**`", project="other")
    assert package / "mod.py" in found
    assert all("__pycache__" not in path.parts for path in found)
