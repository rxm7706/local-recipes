"""Unit tests for ``scripts/_docs_gen_common.py`` -- the shared stamp +
write/check plumbing behind every Story 30.3 doc generator
(DOCTOR-CAP-84).

``pytest.importorskip("yaml")`` mirrors ``test_docs_map_render.py``'s own
precedent: ``pyforge-ci``, the env ``pyforge-doctor-scripts-test`` runs
from, is stdlib-only (steward Story 103.3; the definition is the comment
above ``pyforge-ci`` in ``pixi.toml``), so this file skips there. It runs
in the ``docs-gen-test`` and ``scripts-lib-test`` guild-tasks tasks, in
``pyforge-guild``.
"""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

import pytest

yaml = pytest.importorskip("yaml")

REPO_ROOT = Path(__file__).resolve().parents[2]
_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import _docs_gen_common as common


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True
    ).stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")


def _commit_all(repo: Path, message: str) -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


# --- head_stamp ---------------------------------------------------------


def test_head_stamp_clean_tree_has_no_dirty_suffix(tmp_path: Path):
    _init_repo(tmp_path)
    (tmp_path / "a.txt").write_text("v1\n", encoding="utf-8")
    _commit_all(tmp_path, "seed")

    stamp = common.head_stamp(tmp_path)

    assert not stamp["tree"].endswith("-dirty")
    assert stamp["tree"] == _git(tmp_path, "rev-parse", "HEAD").strip()


def test_head_stamp_dirty_tree_gets_suffix(tmp_path: Path):
    _init_repo(tmp_path)
    (tmp_path / "a.txt").write_text("v1\n", encoding="utf-8")
    _commit_all(tmp_path, "seed")
    (tmp_path / "a.txt").write_text("v2 uncommitted\n", encoding="utf-8")

    stamp = common.head_stamp(tmp_path)

    assert stamp["tree"].endswith("-dirty")


def test_head_stamp_is_idempotent_on_an_unchanged_tree(tmp_path: Path):
    _init_repo(tmp_path)
    (tmp_path / "a.txt").write_text("v1\n", encoding="utf-8")
    _commit_all(tmp_path, "seed")

    assert common.head_stamp(tmp_path) == common.head_stamp(tmp_path)


# --- parse_frontmatter ----------------------------------------------------


def test_parse_frontmatter_reads_a_fenced_block():
    text = "---\nname: example\ndescription: a thing\n---\n\nbody\n"
    assert common.parse_frontmatter(text) == {
        "name": "example",
        "description": "a thing",
    }


def test_parse_frontmatter_returns_empty_dict_when_no_fence():
    assert common.parse_frontmatter("just body text\n") == {}


def test_parse_frontmatter_returns_empty_dict_on_malformed_yaml():
    text = "---\n[unclosed\n---\nbody\n"
    assert common.parse_frontmatter(text) == {}


def test_parse_frontmatter_recovers_description_via_regex_when_the_block_fails_to_parse():
    # Real content (.claude/skills/performance-optimization/SKILL.md, found live
    # 2026-09-24): a mid-value ": " in an unquoted plain scalar is invalid YAML
    # (reads as a nested mapping), so the whole block fails to parse -- the
    # regex fallback must still recover `description` rather than losing it.
    text = (
        "---\n"
        "name: performance-optimization\n"
        "description: Measure before optimizing. Five-step workflow: Measure -> "
        "Identify -> Fix -> Verify -> Guard. No guessing.\n"
        "source: https://github.com/addyosmani/agent-skills\n"
        "---\n\nbody\n"
    )

    result = common.parse_frontmatter(text)

    assert result == {
        "description": "Measure before optimizing. Five-step workflow: Measure -> "
        "Identify -> Fix -> Verify -> Guard. No guessing."
    }


# --- the registry carries no stamp (doctor Story 30.6) ---------------------


def _generator_scripts() -> list[Path]:
    return sorted(_SCRIPTS_DIR.glob("docs_*.py"))


def test_the_common_module_has_no_map_stamp_writer():
    assert not hasattr(common, "update_map_stamp")


def test_no_docs_generator_hands_a_stamp_to_the_write_helper():
    """A generator keeps its derivation in its page's own header; the registry takes none from it."""
    generators = _generator_scripts()
    assert generators  # the glob found the scripts
    offenders = []
    for script in generators:
        for node in ast.walk(ast.parse(script.read_text(encoding="utf-8"))):
            if (
                isinstance(node, ast.Call)
                and getattr(node.func, "attr", None) == "write_generated_page"
                and any(keyword.arg == "stamp" for keyword in node.keywords)
            ):
                offenders.append(f"{script.name}:{node.lineno}")
    assert offenders == []


def test_the_real_registry_holds_no_stamp_key():
    data = yaml.safe_load((REPO_ROOT / "docs" / "map.yaml").read_text(encoding="utf-8"))
    assert [page["path"] for page in data["pages"] if "stamp" in page] == []


# --- write_generated_page ---------------------------------------------------


def test_write_generated_page_check_mode_matches_current_content(tmp_path: Path):
    page = tmp_path / "docs" / "how-to" / "pixi-tasks.md"
    page.parent.mkdir(parents=True)
    page.write_text("content\n", encoding="utf-8")

    assert (
        common.write_generated_page(
            tmp_path, "how-to/pixi-tasks.md", "content\n", check=True
        )
        == 0
    )


def test_write_generated_page_check_mode_reports_stale(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
):
    page = tmp_path / "docs" / "how-to" / "pixi-tasks.md"
    page.parent.mkdir(parents=True)
    page.write_text("old content\n", encoding="utf-8")

    exit_code = common.write_generated_page(
        tmp_path, "how-to/pixi-tasks.md", "new content\n", check=True
    )

    assert exit_code == 1
    assert "STALE" in capsys.readouterr().err
    assert (
        page.read_text(encoding="utf-8") == "old content\n"
    )  # never writes in check mode


def test_write_generated_page_check_mode_reports_stale_when_never_generated(
    tmp_path: Path,
):
    assert (
        common.write_generated_page(
            tmp_path, "how-to/pixi-tasks.md", "content\n", check=True
        )
        == 1
    )


def test_write_generated_page_writes_and_is_idempotent(tmp_path: Path):
    # No docs/map.yaml is touched, so this needs no git repo at all.
    exit_code_1 = common.write_generated_page(
        tmp_path, "how-to/pixi-tasks.md", "content\n", check=False
    )
    page = tmp_path / "docs" / "how-to" / "pixi-tasks.md"

    assert exit_code_1 == 0
    assert page.read_text(encoding="utf-8") == "content\n"

    # Re-running with the SAME content is a no-op write, and --check now agrees.
    exit_code_2 = common.write_generated_page(
        tmp_path, "how-to/pixi-tasks.md", "content\n", check=False
    )
    assert exit_code_2 == 0
    assert (
        common.write_generated_page(
            tmp_path, "how-to/pixi-tasks.md", "content\n", check=True
        )
        == 0
    )


def test_write_generated_page_check_mode_ignores_stamp_drift_from_an_unrelated_commit(
    tmp_path: Path,
):
    # Reproduces the live bug: this branch's own auto-checkpoint commits
    # advance HEAD every few seconds with the page's real source untouched,
    # which must NOT flip a generated page to stale on its own.
    _init_repo(tmp_path)
    (tmp_path / "source.txt").write_text("v1\n", encoding="utf-8")
    _commit_all(tmp_path, "seed: source.txt")
    stamp_1 = common.head_stamp(tmp_path)
    content_1 = (
        common.render_header("scripts/example.py", "example-task", stamp_1) + "\nbody\n"
    )
    common.write_generated_page(tmp_path, "how-to/example.md", content_1, check=False)
    _commit_all(tmp_path, "add generated page")

    # An unrelated commit that does not touch source.txt (or the page).
    (tmp_path / "unrelated.txt").write_text("unrelated change\n", encoding="utf-8")
    _commit_all(tmp_path, "unrelated commit -- advances HEAD, source.txt untouched")

    stamp_2 = common.head_stamp(tmp_path)
    assert stamp_2 != stamp_1  # HEAD really did move
    content_2 = (
        common.render_header("scripts/example.py", "example-task", stamp_2) + "\nbody\n"
    )

    assert (
        common.write_generated_page(
            tmp_path, "how-to/example.md", content_2, check=True
        )
        == 0
    )


def test_write_generated_page_leaves_docs_map_yaml_byte_identical(tmp_path: Path):
    docs = tmp_path / "docs"
    docs.mkdir()
    registry = (
        "schema_version: 1\n"
        "pages:\n"
        "  - path: how-to/pixi-tasks.md\n"
        "    quadrant: how-to\n"
        "    owner: steward\n"
        "    kind: generated\n"
    )
    (docs / "map.yaml").write_text(registry, encoding="utf-8")

    # No git repo exists at tmp_path: a write reads nothing from git and nothing from the registry.
    exit_code = common.write_generated_page(
        tmp_path, "how-to/pixi-tasks.md", "content\n", check=False
    )

    assert exit_code == 0
    assert (docs / "how-to" / "pixi-tasks.md").read_text(
        encoding="utf-8"
    ) == "content\n"
    assert (docs / "map.yaml").read_text(encoding="utf-8") == registry


def test_write_generated_page_leaves_a_page_whose_body_is_unchanged_as_it_is(
    tmp_path: Path,
):
    """A regeneration whose body is what the page holds writes nothing: a page the spec-surface baseline hashes
    (``docs/how-to/pixi-tasks.md``) is then no drift of its own, and the header names the last real derivation."""
    page_rel = "how-to/example.md"
    stamp_1 = {"derived_at": "2026-01-01T00:00:00+00:00", "tree": "a" * 40}
    stamp_2 = {"derived_at": "2026-02-02T00:00:00+00:00", "tree": "b" * 40}
    content_1 = (
        common.render_header("scripts/example.py", "example-task", stamp_1) + "\nbody\n"
    )
    content_2 = (
        common.render_header("scripts/example.py", "example-task", stamp_2) + "\nbody\n"
    )
    assert common.write_generated_page(tmp_path, page_rel, content_1, check=False) == 0
    page = tmp_path / "docs" / page_rel
    first = page.read_bytes()

    assert common.write_generated_page(tmp_path, page_rel, content_2, check=False) == 0

    assert page.read_bytes() == first
    assert f"tree: {stamp_1['tree']} -->" in page.read_text(encoding="utf-8")

    # A body that moved is still written, with the new header.
    content_3 = (
        common.render_header("scripts/example.py", "example-task", stamp_2)
        + "\nbody v2\n"
    )
    assert common.write_generated_page(tmp_path, page_rel, content_3, check=False) == 0
    assert page.read_text(encoding="utf-8") == content_3


# --- the stamp's dirty flag is scoped to the page (doctor Story 60.2) ------

_PAGE_REL = "how-to/example.md"


def _render(stamp: dict[str, str], body: str = "body v1\n") -> str:
    return (
        common.render_header("scripts/docs_example.py", "docs-example", stamp)
        + "\n"
        + body
    )


def _scoped_repo(
    repo: Path, *, sources: list[str] | None, page_body: str | None = "body v1\n"
) -> None:
    """A committed tree: ``docs/map.yaml`` with one generated row (declaring ``sources`` unless ``None``), the
    source files, and -- unless ``page_body`` is ``None`` -- the generated page."""
    _init_repo(repo)
    row: dict = {
        "path": _PAGE_REL,
        "quadrant": "how-to",
        "owner": "fleet",
        "kind": "generated",
    }
    if sources is not None:
        row["sources"] = sources
    (repo / "docs").mkdir()
    (repo / "docs" / "map.yaml").write_text(
        yaml.safe_dump({"schema_version": 1, "pages": [row]}, sort_keys=False),
        encoding="utf-8",
    )
    (repo / "src.txt").write_text("v1\n", encoding="utf-8")
    (repo / "srcdir").mkdir()
    (repo / "srcdir" / "a.txt").write_text("v1\n", encoding="utf-8")
    (repo / "unrelated.txt").write_text("v1\n", encoding="utf-8")
    if page_body is not None:
        page = repo / "docs" / _PAGE_REL
        page.parent.mkdir(parents=True)
        page.write_text(
            _render(
                {"derived_at": "2020-01-01T00:00:00+00:00", "tree": "0" * 40}, page_body
            )
        )
    _commit_all(repo, "seed")


def test_scoped_stamp_ignores_an_unrelated_modified_file(tmp_path: Path):
    _scoped_repo(tmp_path, sources=["src.txt", "srcdir"])
    (tmp_path / "unrelated.txt").write_text("v2 uncommitted\n", encoding="utf-8")

    assert (
        common.head_stamp(tmp_path).get("tree", "").endswith("-dirty")
    )  # the whole-tree form still sees it
    stamp = common.head_stamp(tmp_path, _PAGE_REL)
    assert stamp["tree"] == _git(tmp_path, "rev-parse", "HEAD").strip()


def test_scoped_stamp_ignores_an_edit_of_docs_map_yaml(tmp_path: Path):
    """The registry is no source of a page its row does not name it for: a new page's row must not dirty the next
    run of another page's generator."""
    _scoped_repo(tmp_path, sources=["src.txt"])
    registry = tmp_path / "docs" / "map.yaml"
    registry.write_text(
        registry.read_text(encoding="utf-8") + "# a new row\n", encoding="utf-8"
    )
    assert _git(tmp_path, "status", "--porcelain").strip()

    assert not common.head_stamp(tmp_path, _PAGE_REL)["tree"].endswith("-dirty")


@pytest.mark.parametrize("rel", ["src.txt", "srcdir/a.txt"])
def test_scoped_stamp_is_dirty_when_a_declared_source_is_modified(
    tmp_path: Path, rel: str
):
    _scoped_repo(tmp_path, sources=["src.txt", "srcdir"])
    (tmp_path / rel).write_text("v2 uncommitted\n", encoding="utf-8")

    assert common.head_stamp(tmp_path, _PAGE_REL)["tree"].endswith("-dirty")


def test_scoped_stamp_is_dirty_when_a_declared_source_directory_gains_an_untracked_file(
    tmp_path: Path,
):
    _scoped_repo(tmp_path, sources=["srcdir"])
    (tmp_path / "srcdir" / "new.txt").write_text("not yet added\n", encoding="utf-8")

    assert common.head_stamp(tmp_path, _PAGE_REL)["tree"].endswith("-dirty")


def test_scoped_stamp_with_no_declared_sources_falls_back_to_the_whole_tree(
    tmp_path: Path,
):
    _scoped_repo(tmp_path, sources=None)
    assert not common.head_stamp(tmp_path, _PAGE_REL)["tree"].endswith("-dirty")
    (tmp_path / "unrelated.txt").write_text("v2 uncommitted\n", encoding="utf-8")

    assert common.head_stamp(tmp_path, _PAGE_REL)["tree"].endswith("-dirty")


def test_scoped_stamp_reads_the_page_body_against_head_not_its_stamp(tmp_path: Path):
    """The page is part of the flag by its BODY: a render whose body is what HEAD holds is clean (the stamp
    lines always differ from the committed ones), a render that changes the body is uncommitted work."""
    _scoped_repo(tmp_path, sources=["src.txt"])

    assert not common.head_stamp(tmp_path, _PAGE_REL, body="\nbody v1\n")[
        "tree"
    ].endswith("-dirty")
    assert common.head_stamp(tmp_path, _PAGE_REL, body="\nbody v2\n")["tree"].endswith(
        "-dirty"
    )


def test_scoped_stamp_is_dirty_for_a_page_head_does_not_hold(tmp_path: Path):
    _scoped_repo(tmp_path, sources=["src.txt"], page_body=None)

    assert common.head_stamp(tmp_path, _PAGE_REL, body="\nbody v1\n")["tree"].endswith(
        "-dirty"
    )


def _generate(repo: Path, body: str) -> tuple[dict[str, str], str]:
    calls: list[dict[str, str]] = []

    def render(stamp: dict[str, str]) -> str:
        calls.append(stamp)
        return _render(stamp, body)

    stamp, content = common.stamped_render(repo, _PAGE_REL, render)
    assert (
        len(calls) == 1
    )  # one render: a generator that shells out is not run twice for its stamp
    assert common.write_generated_page(repo, _PAGE_REL, content, check=False) == 0
    return stamp, (repo / "docs" / _PAGE_REL).read_text(encoding="utf-8")


@pytest.mark.parametrize(("body", "dirty"), [("body v1\n", False), ("body v2\n", True)])
def test_stamped_render_write_is_idempotent(tmp_path: Path, body: str, dirty: bool):
    """Two writes on the same tree are byte-identical, page and ``docs/map.yaml`` both. A render that changes the
    page (dirty stamp, on the first run already) writes its new header; one whose body is what HEAD holds leaves
    the page as committed, header included. The registry is written by neither: the page's own header holds the
    stamp."""
    _scoped_repo(tmp_path, sources=["src.txt"])
    (tmp_path / "unrelated.txt").write_text("v2 uncommitted\n", encoding="utf-8")
    head = _git(tmp_path, "rev-parse", "HEAD").strip()
    map_0 = (tmp_path / "docs" / "map.yaml").read_text(encoding="utf-8")
    committed = (tmp_path / "docs" / _PAGE_REL).read_text(encoding="utf-8")

    stamp_1, page_1 = _generate(tmp_path, body)
    map_1 = (tmp_path / "docs" / "map.yaml").read_text(encoding="utf-8")
    stamp_2, page_2 = _generate(tmp_path, body)

    assert stamp_1 == stamp_2
    assert stamp_1["tree"] == head + ("-dirty" if dirty else "")
    assert page_1 == page_2
    if dirty:
        assert f"tree: {stamp_1['tree']} -->" in page_1
        assert f"derived_at: {stamp_1['derived_at']}\n" in page_1
    else:
        assert page_1 == committed
    assert (tmp_path / "docs" / "map.yaml").read_text(encoding="utf-8") == map_1
    assert "stamp" not in yaml.safe_load(map_1)["pages"][0]
    assert map_1 == map_0


def test_stamped_render_of_a_generator_that_ignores_its_stamp_still_returns_the_real_one(
    tmp_path: Path,
):
    _scoped_repo(tmp_path, sources=["src.txt"])

    stamp, content = common.stamped_render(
        tmp_path, _PAGE_REL, lambda stamp: "no header\nbody v1\n"
    )

    assert content == "no header\nbody v1\n"
    assert stamp["tree"].startswith(_git(tmp_path, "rev-parse", "HEAD").strip())
