"""Unit tests for ``sources.capability_effect`` caller reach (Story 21.9)."""

from __future__ import annotations

import subprocess
from pathlib import Path

from pyforge.doctor.sources import capability_effect

# Doctor Story 58.1 (spec-pyforge-doctor:CAP-97): no test here reads this repository, so the module runs in the
# package half; the tests that do run in test_live_sources_capability_effect_caller_reach.py.

_FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "capability_effect"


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


def _write_spec(
    specs_dir: Path,
    *,
    slug: str,
    caps: str,
    status: str = "in-progress",
) -> None:
    spec_dir = specs_dir / slug
    spec_dir.mkdir(parents=True, exist_ok=True)
    spec_dir.joinpath("SPEC.md").write_text(
        f"---\nstatus: {status}\n---\n\n## Capabilities\n\n{caps}\n",
        encoding="utf-8",
    )


def _write_epics(pa: Path, body: str) -> None:
    pa.mkdir(parents=True, exist_ok=True)
    pa.joinpath("epics.md").write_text(body, encoding="utf-8")


def _pa(tmp_path: Path, project: str) -> Path:
    return tmp_path / "_bmad-output" / "projects" / project / "planning-artifacts"


def test_document_surface_reports_not_applicable(tmp_path: Path) -> None:
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-doc-cap",
        caps="- **CAP-1 — doc only.**\n  - **intent:** x\n",
    )
    _write_epics(pa, (_FIXTURES / "epics-doc-surface.md").read_text(encoding="utf-8"))

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert len(findings) == 1
    assert findings[0].check == "capability-effect-document-surface"
    assert "not applicable, document surface" in findings[0].message


def test_missing_surface_path_is_named(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-missing-path",
        caps="- **CAP-1 — code cap.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: missing path\n\n"
        "**FR/AD:** spec-missing-path CAP-1\n\n"
        "**Surface:** `src/no/such/module.py`\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-absent-surface-path" for f in findings)
    missing = next(f for f in findings if f.check == "capability-effect-absent-surface-path")
    assert "src/no/such/module.py" in missing.message


def test_unreadable_epics_emits_named_finding(tmp_path: Path) -> None:
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-any",
        caps="- **CAP-1 — x.**\n",
    )
    pa.mkdir(parents=True, exist_ok=True)
    # A directory at the epics path makes read_text fail deterministically.
    (pa / "epics.md").mkdir()

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-unreadable-epics" for f in findings)


def test_no_caller_symbol_on_synthetic_fixture(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    module = tmp_path / "src" / "packages" / "demo" / "core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def orphan_helper():\n    return 1\n", encoding="utf-8")

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-orphan",
        caps="- **CAP-1 — orphan.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: orphan cap\n\n"
        "**FR/AD:** spec-orphan CAP-1\n\n"
        f"**Surface:** `{module.relative_to(tmp_path)}` (`orphan_helper`)\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    no_caller = [f for f in findings if f.check == "capability-effect-no-caller"]
    assert len(no_caller) == 1
    assert no_caller[0].evidence["symbol"] == "orphan_helper"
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

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-called",
        caps="- **CAP-1 — called.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: called cap\n\n"
        "**FR/AD:** spec-called CAP-1\n\n"
        f"**Surface:** `{module.relative_to(tmp_path)}` (`shared_fn`)\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-no-caller" for f in findings)


def test_citing_story_without_surface_line_is_named(tmp_path: Path) -> None:
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-no-surface",
        caps="- **CAP-1 — x.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n### Story 1.1: no surface\n\n**FR/AD:** spec-no-surface CAP-1\n\n",
    )

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-surface-line" for f in findings)


def test_gather_includes_caller_reach_pass(tmp_path: Path) -> None:
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-doc-cap",
        caps="- **CAP-1 — doc only.**\n",
        status="in-progress",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: cite doc cap\n\n"
        "**FR/AD:** spec-doc-cap CAP-1\n\n"
        "**Surface:** `docs/dreams/example.md`\n",
    )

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

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-orphan-test",
        caps="- **CAP-1 — orphan.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: orphan cap\n\n"
        "**FR/AD:** spec-orphan-test CAP-1\n\n"
        f"**Surface:** `{module.relative_to(tmp_path)}` (`orphan_only`)\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-caller" and f.evidence.get("symbol") == "orphan_only" for f in findings)


def test_station_relative_surface_resolves_under_pyforge_package(
    tmp_path: Path,
) -> None:
    _init_repo(tmp_path)
    station_root = tmp_path / "src" / "shared" / "packages" / "pyforge-demo" / "src" / "pyforge" / "demo"
    module = station_root / "core.py"
    module.parent.mkdir(parents=True, exist_ok=True)
    module.write_text("def station_fn():\n    return 0\n", encoding="utf-8")

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-station-rel",
        caps="- **CAP-1 — station path.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: station relative surface\n\n"
        "**FR/AD:** spec-station-rel CAP-1\n\n"
        "**Surface:** `core.py` (`station_fn`)\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert any(f.check == "capability-effect-no-caller" and f.evidence.get("symbol") == "station_fn" for f in findings)


def test_directory_surface_fragment_resolves_as_existing(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pkg_dir = tmp_path / "src" / "shared" / "packages" / "pyforge-demo" / "src" / "pyforge" / "demo" / "views"
    pkg_dir.mkdir(parents=True)
    (pkg_dir / "__init__.py").write_text("", encoding="utf-8")

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-dir-surface",
        caps="- **CAP-1 — directory surface.**\n",
    )
    rel = pkg_dir.relative_to(tmp_path).as_posix() + "/"
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: directory surface\n\n"
        "**FR/AD:** spec-dir-surface CAP-1\n\n"
        f"**Surface:** `{rel}` (delete)\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_brace_expansion_fragment_not_split_on_internal_comma(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-brace-surface",
        caps="- **CAP-1 — brace surface.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: brace surface\n\n"
        "**FR/AD:** spec-brace-surface CAP-1\n\n"
        # `.py`, not `.yml`/`.md` — a document-suffixed fragment would be
        # filtered out as a document surface before reaching path resolution,
        # which would pass for the wrong reason (see the doc-suffix test
        # above) rather than exercising the brace-depth fix.
        "**Surface:** `src/pkg/{mod_a,mod_b}.py`\n",
    )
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

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-colon-surface",
        caps="- **CAP-1 — colon surface.**\n",
    )
    rel = module.relative_to(tmp_path).as_posix()
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: colon surface\n\n"
        "**FR/AD:** spec-colon-surface CAP-1\n\n"
        f"**Surface:** `{rel}::some_fn`\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_document_suffix_with_annotation_is_not_absent_path(tmp_path: Path) -> None:
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(
        pa / "specs",
        slug="spec-doc-annotated",
        caps="- **CAP-1 — doc with annotation.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: doc with annotation\n\n"
        "**FR/AD:** spec-doc-annotated CAP-1\n\n"
        "**Surface:** `install-matrix.md` (installed-stage caveat retired)\n",
    )

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)
    assert any(f.check == "capability-effect-document-surface" for f in findings)


def test_package_relative_tests_path_resolves(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    test_file = tmp_path / "src" / "shared" / "packages" / "pyforge-demo" / "tests" / "unit" / "test_thing.py"
    test_file.parent.mkdir(parents=True, exist_ok=True)
    test_file.write_text("def test_x():\n    assert True\n", encoding="utf-8")

    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-tests-rel",
        caps="- **CAP-1 — tests relative.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: tests relative surface\n\n"
        "**FR/AD:** spec-tests-rel CAP-1\n\n"
        "**Surface:** `tests/unit/test_thing.py`\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


def test_sibling_spec_shorthand_resolves_under_specs_dir(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pa = _pa(tmp_path, "pyforge-demo")
    _write_spec(
        pa / "specs",
        slug="spec-sibling-target",
        caps="- **CAP-1 — sibling target.**\n",
    )
    _write_spec(
        pa / "specs",
        slug="spec-citer",
        caps="- **CAP-1 — cites sibling.**\n",
    )
    _write_epics(
        pa,
        "## Epic 1\n\n"
        "### Story 1.1: sibling spec shorthand\n\n"
        "**FR/AD:** spec-citer CAP-1\n\n"
        "**Surface:** `spec-sibling-target/SPEC.md`\n",
    )
    _commit_all(tmp_path)

    findings = capability_effect.gather_caller_reach(tmp_path)

    assert not any(f.check == "capability-effect-absent-surface-path" for f in findings)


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


def test_story_surface_by_cap_reads_multiline_epics_surface() -> None:
    epics = (
        "## Epic 1\n\n### Story 1.1: x\n\n**FR/AD:** spec-demo CAP-1\n\n"
        "**Surface:**\n- `src/pkg/a.py` (`alpha`)\n- `src/pkg/b.py`\n\n**Deps:** none\n"
    )

    assert capability_effect._story_surface_by_cap(epics, ["spec-demo"]) == {
        ("spec-demo", 1): "`src/pkg/a.py` (`alpha`), `src/pkg/b.py`"
    }


def _write_story_spec(specs_dir: Path, name: str, body: str) -> None:
    specs_dir.mkdir(parents=True, exist_ok=True)
    specs_dir.joinpath(name).write_text(body, encoding="utf-8")


def test_story_spec_parent_line_joins_a_cap_to_its_surface(tmp_path: Path) -> None:
    specs = tmp_path / "specs"
    _write_story_spec(
        specs,
        "spec-5-1-a-story.md",
        "---\nstatus: done\n---\n\n## Binding\n\n"
        "Parent: spec-demo CAP-2, CAP-4-CAP-6, CAP-9..10 (the capabilities).\n"
        "Surface: `src/pkg/a.py` (`alpha`), `src/pkg/b.py`\n",
    )

    got = capability_effect._story_surface_by_cap("", ["spec-demo"], story_specs_dir=specs)

    surface = "`src/pkg/a.py` (`alpha`), `src/pkg/b.py`"
    assert got == {("spec-demo", n): surface for n in (2, 4, 5, 6, 9, 10)}


def test_story_spec_join_never_overrides_epics_and_ignores_a_longer_slug(tmp_path: Path) -> None:
    specs = tmp_path / "specs"
    _write_story_spec(
        specs,
        "spec-5-1-a-story.md",
        "Parent: spec-demo-extra CAP-1 (a different Spec whose slug extends this one)\nSurface: `story/spec.py`\n",
    )
    _write_story_spec(specs, "spec-5-2-b-story.md", "Parent: spec-demo CAP-2\nSurface: `story/two.py`\n")
    epics = "## Epic 1\n\n### Story 1.1: x\n\n**FR/AD:** spec-demo CAP-2\n\n**Surface:** `epics/win.py`\n"

    got = capability_effect._story_surface_by_cap(epics, ["spec-demo"], story_specs_dir=specs)

    assert got == {("spec-demo", 2): "`epics/win.py`"}


def test_story_spec_with_prose_surface_or_no_parent_names_no_code(tmp_path: Path) -> None:
    specs = tmp_path / "specs"
    _write_story_spec(specs, "spec-6-1-prose.md", "Parent: spec-demo CAP-3\nSurface: named on the story in epics.md\n")
    _write_story_spec(specs, "spec-6-2-no-parent.md", "Surface: `x.py`\n")
    _write_story_spec(specs, "spec-6-1-prose.memlog.md", "Parent: spec-demo CAP-8\nSurface: `m.py`\n")

    got = capability_effect._story_surface_by_cap("", ["spec-demo"], story_specs_dir=specs)

    assert got == {("spec-demo", 3): None}


def test_story_spec_join_missing_dir_is_empty(tmp_path: Path) -> None:
    assert capability_effect._story_surface_by_cap("", ["spec-demo"], story_specs_dir=tmp_path / "nope") == {}


def test_story_surface_citations_keep_every_citing_story_in_order(tmp_path: Path) -> None:
    """Story 51.1: a later chore citing a CAP range with a planning Surface does not hide the earlier story."""
    specs = tmp_path / "specs"
    _write_story_spec(specs, "spec-5-1-a-story.md", "Parent: spec-demo CAP-2\nSurface: `story/two.py`\n")
    _write_story_spec(specs, "spec-5-2-prose.md", "Parent: spec-demo CAP-2\nSurface: named in epics.md\n")
    epics = (
        "## Epic 1\n\n### Story 1.1: x\n\n**FR/AD:** spec-demo CAP-2\n\n**Surface:** `src/pkg/cli.py`\n\n"
        "### Story 9.3: a later chore\n\n**FR/AD:** spec-demo CAP-1..CAP-3 (their text)\n\n"
        "**Surface:** `planning-artifacts/specs/spec-demo/SPEC.md`\n\n"
        "### Story 9.4: no surface\n\n**FR/AD:** spec-demo CAP-2\n"
    )

    got = capability_effect._story_surface_citations_by_cap(epics, ["spec-demo"], story_specs_dir=specs)

    C = capability_effect.StorySurfaceCitation
    assert got[("spec-demo", 2)] == [
        C("1.1", "`src/pkg/cli.py`"),
        C("9.3", "`planning-artifacts/specs/spec-demo/SPEC.md`"),
        C("9.4", None),
        C("spec-5-1-a-story.md", "`story/two.py`"),
        C("spec-5-2-prose.md", None),
    ]
    assert got[("spec-demo", 1)] == [C("9.3", "`planning-artifacts/specs/spec-demo/SPEC.md`")]
    assert set(got) == {("spec-demo", 1), ("spec-demo", 2), ("spec-demo", 3)}
    # The last-wins join is unchanged: the chore's Surface still wins there.
    last = capability_effect._story_surface_by_cap(epics, ["spec-demo"], story_specs_dir=specs)
    assert last[("spec-demo", 2)] == "`planning-artifacts/specs/spec-demo/SPEC.md`"


def test_caps_are_attributed_to_the_nearest_spec_mention() -> None:
    """Story 51.1 AC8: each CAP token belongs to the Spec it sits beside."""
    f = capability_effect._caps_attributed_on_line
    slugs = ["spec-a", "spec-b"]
    assert f("spec-a CAP-1 (<- spec-x CAP-2, CAP-3; note), CAP-4", slugs) == {"spec-a": {1, 4}, "spec-b": set()}
    assert f("`spec-a` CAP-10 over the CAP-6 seam, and the env of `spec-b`", slugs) == {
        "spec-a": {6, 10},
        "spec-b": set(),
    }
    assert f("CAP-5 of spec-b", slugs) == {"spec-a": set(), "spec-b": {5}}
    assert f("spec-b CAP-1..3 and CAP-7-CAP-8", slugs) == {"spec-a": set(), "spec-b": {1, 2, 3, 7, 8}}
    assert f("spec-b CAP-1 listed in docs/inventory/a.md", ["spec-a", "spec-b"])["spec-a"] == set()
    assert f("no spec here CAP-1", slugs) == {"spec-a": set(), "spec-b": set()}
    known = {"spec-a", "spec-b", "spec-x"}
    assert f("spec-a CAP-1, and spec-surface-check reads CAP-2", slugs, known) == {"spec-a": {1, 2}, "spec-b": set()}
    assert f("spec-a CAP-1, and spec-surface-check reads CAP-2", slugs) == {"spec-a": {1}, "spec-b": set()}


def test_the_citations_join_ends_a_story_block_at_an_epic_heading() -> None:
    epics = (
        "## Epic 1\n\n### Story 1.1: x\n\n**FR/AD:** spec-demo CAP-1\n\n**Surface:** `a.py`\n\n"
        "## Epic 2: next (spec-demo CAP-2)\n\n### Story 2.1: y\n\nnothing\n"
    )
    got = capability_effect._story_surface_citations_by_cap(epics, ["spec-demo"])
    assert set(got) == {("spec-demo", 1)}
    # The last-wins join keeps its reading (the heading line joins the block above it).
    assert ("spec-demo", 2) in capability_effect._story_surface_by_cap(epics, ["spec-demo"])


def test_story_surface_citations_missing_dir_and_empty_epics_are_empty(tmp_path: Path) -> None:
    assert capability_effect._story_surface_citations_by_cap("", ["spec-demo"], story_specs_dir=tmp_path / "nope") == {}
    assert capability_effect._story_surface_citations_by_cap("", ["spec-demo"]) == {}


def test_caller_reach_resolves_a_cap_through_its_story_spec(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    pa = _pa(tmp_path, "pyforge-testproj")
    _write_spec(pa / "specs", slug="spec-viaparent", caps="- **CAP-1 — code cap.**\n")
    _write_epics(
        pa,
        "## Epic 1\n\n### Story 1.1: cites the cap, names no surface\n\n**FR/AD:** spec-viaparent CAP-1\n",
    )
    _write_story_spec(
        pa / "specs",
        "spec-1-1-cites-the-cap.md",
        "Parent: spec-viaparent CAP-1\nSurface: `src/pkg/nowhere.py`\n",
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
