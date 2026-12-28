"""steward Story 164.2 (STEWRD-CAP-192): the render check of every BMAD override, and the disposition
table.

``scripts/bmad_override_check.py`` judges each ``_bmad/custom/<skill>.toml`` against its installed skill with the
``bmad`` skill's own ``resolve_customization.py --check`` and, where the skill has a ``workflow.md``, its
``render_skill.py``; and it holds ``docs/governance/bmad-override-dispositions.toml``: every row names an override
(file and key, both present) or a reason and an owner, and every override has a row. Each case runs the check as a
child against a tree whose ``bmad`` skill is a link to this checkout's, so the real v7 tools judge it.
"""
from __future__ import annotations

import os
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

# render_skill.py needs jinja2, which pyforge-ci (stdlib-only) does not carry: this file runs in scripts-lib-test.
pytest.importorskip("jinja2")

ROOT = Path(__file__).resolve().parents[2]
CHECK = ROOT / "scripts" / "bmad_override_check.py"
TABLE = "docs/governance/bmad-override-dispositions.toml"
REAL_BMAD = next(p for p in (ROOT / r / "bmad" for r in (".agents/skills", ".claude/skills")) if (p / "SKILL.md").is_file())

ROW = '[[row]]\nid = "demo-fact"\nsubject = "the demo rule"\nrule = "a fact"\noverride = "_bmad/custom/demo.toml"\nkey = "workflow.persistent_facts"\n'


def _tree(tmp_path: Path, *, skill_root: str = ".agents/skills", link_from: str | None = None) -> Path:
    root = tmp_path / "repo"
    (root / "_bmad" / "custom").mkdir(parents=True)
    (root / "_bmad" / "render").mkdir()
    (root / "_bmad" / "render" / ".gitignore").write_text("*\n!.gitignore\n", encoding="utf-8")
    (root / "_bmad" / "config.toml").write_text('[core]\nproject_name = "t"\n', encoding="utf-8")
    (root / ".agents" / "skills").mkdir(parents=True)
    (root / ".agents" / "skills" / "bmad").symlink_to(REAL_BMAD, target_is_directory=True)
    demo = root / skill_root / "demo"
    demo.mkdir(parents=True)
    (demo / "SKILL.md").write_text("---\nname: demo\ndescription: d\n---\n# demo\n", encoding="utf-8")
    (demo / "customize.toml").write_text(
        "[workflow]\npersistent_facts = []\nactivation_steps_append = []\n"
        '[[workflow.lenses]]\nid = "base"\ninstruction = "b"\n',
        encoding="utf-8",
    )
    (demo / "workflow.md").write_text(
        "# Demo\n\n{{ workflow.persistent_facts }}\n\n{{ workflow.activation_steps_append }}\n", encoding="utf-8"
    )
    if link_from is not None:
        (root / link_from).mkdir(parents=True, exist_ok=True)
        (root / link_from / "demo").symlink_to(demo, target_is_directory=True)
    (root / "_bmad" / "custom" / "demo.toml").write_text('[workflow]\npersistent_facts = ["fact one"]\n',
                                                         encoding="utf-8")
    (root / "docs" / "governance").mkdir(parents=True)
    (root / TABLE).write_text(ROW, encoding="utf-8")
    return root


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k != "PYTHONSAFEPATH"}
    return subprocess.run([sys.executable, str(CHECK), "--project-root", str(root)],
                          capture_output=True, text=True, env=env, cwd=root.parent, check=False)


def _findings(result: subprocess.CompletedProcess[str]) -> list[str]:
    """The check's own finding lines: each names a file, then a key or a row, then what is wrong."""
    return [line for line in result.stdout.splitlines() if line.startswith("FINDING ")]


def _assert_one_finding(result: subprocess.CompletedProcess[str], expected: str) -> None:
    assert result.returncode == 1, (result.stdout, result.stderr)
    assert _findings(result) == [f"FINDING {expected}"], (result.stdout, result.stderr)


def test_a_declared_override_passes_the_check_and_the_render(tmp_path: Path) -> None:
    result = _run(_tree(tmp_path))
    assert result.returncode == 0, (result.stdout, result.stderr)
    assert _findings(result) == []
    assert "[bmad-override-check] clean: 1 override checked, 1 rendered, 1 disposition row" in result.stdout


@pytest.mark.parametrize(
    ("skill_root", "link_from"),
    [(".claude/skills", None), (".agents/skills", ".claude/skills"), (".claude/skills", ".agents/skills"),
     ("elsewhere", ".devin/skills")],
)
def test_the_skill_is_found_by_name_through_a_link(tmp_path: Path, skill_root: str, link_from: str | None) -> None:
    result = _run(_tree(tmp_path, skill_root=skill_root, link_from=link_from))
    assert result.returncode == 0, (result.stdout, result.stderr)


def test_a_planted_undeclared_key_exits_1_naming_the_file_and_the_key(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / "demo.toml").write_text(
        '[workflow]\npersistent_facts = ["fact one"]\nnot_declared = "x"\n', encoding="utf-8"
    )
    _assert_one_finding(_run(root), "_bmad/custom/demo.toml: workflow.not_declared: unknown-key")


def test_a_planted_undeclared_key_in_a_user_layer_is_named_too(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / "demo.user.toml").write_text('[workflow]\nnot_declared = "x"\n', encoding="utf-8")
    _assert_one_finding(_run(root), "_bmad/custom/demo.user.toml: workflow.not_declared: unknown-key")


def test_an_override_of_a_skill_not_installed_is_named(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / "gone.toml").write_text('[workflow]\npersistent_facts = ["x"]\n', encoding="utf-8")
    with (root / TABLE).open("a", encoding="utf-8") as handle:
        handle.write(ROW.replace("demo-fact", "gone-fact").replace("demo.toml", "gone.toml"))
    _assert_one_finding(_run(root), "_bmad/custom/gone.toml: -: no installed skill named gone")


def test_a_disposition_row_with_neither_an_override_nor_a_reason_fails(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    with (root / TABLE).open("a", encoding="utf-8") as handle:
        handle.write('\n[[row]]\nid = "bare"\nsubject = "a 6.x edit"\nrule = "a rule"\n')
    _assert_one_finding(
        _run(root), f"{TABLE}: row bare: names neither an override (override and key) nor a reason (reason and owner)"
    )


@pytest.mark.parametrize(("extra", "expected"), [
    ('override = "_bmad/custom/demo.toml"\n', "names an override without its key"),
    ('reason = "it ends"\n', "names a reason without its owner"),
    ('override = "_bmad/custom/demo.toml"\nkey = "workflow.persistent_facts"\nreason = "r"\nowner = "o"\n',
     "names both an override and a reason"),
    ('override = "_bmad/custom/missing.toml"\nkey = "workflow.persistent_facts"\n',
     "_bmad/custom/missing.toml does not exist"),
    ('override = "_bmad/custom/demo.toml"\nkey = "workflow.not_there"\n',
     "_bmad/custom/demo.toml has no key workflow.not_there"),
    ('override = "_bmad/custom/demo.toml"\nkey = "workflow.lenses"\nitem = "nope"\n',
     "_bmad/custom/demo.toml has no workflow.lenses entry nope"),
])
def test_a_malformed_disposition_row_is_named(tmp_path: Path, extra: str, expected: str) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / "demo.toml").write_text(
        '[workflow]\npersistent_facts = ["fact one"]\n[[workflow.lenses]]\nid = "ours"\ninstruction = "o"\n',
        encoding="utf-8",
    )
    with (root / TABLE).open("a", encoding="utf-8") as handle:
        handle.write(f'\n[[row]]\nid = "odd"\nsubject = "s"\nrule = "r"\n{extra}')
    _assert_one_finding(_run(root), f"{TABLE}: row odd: {expected}")


def test_a_row_naming_an_array_entry_passes(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / "_bmad" / "custom" / "demo.toml").write_text(
        '[workflow]\npersistent_facts = ["fact one"]\n[[workflow.lenses]]\nid = "ours"\ninstruction = "o"\n',
        encoding="utf-8",
    )
    with (root / TABLE).open("a", encoding="utf-8") as handle:
        handle.write('\n[[row]]\nid = "lens"\nsubject = "s"\nrule = "r"\noverride = "_bmad/custom/demo.toml"\n'
                     'key = "workflow.lenses"\nitem = "ours"\n')
    result = _run(root)
    assert result.returncode == 0, (result.stdout, result.stderr)


def test_a_duplicate_row_id_is_named(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    with (root / TABLE).open("a", encoding="utf-8") as handle:
        handle.write("\n" + ROW)
    _assert_one_finding(_run(root), f"{TABLE}: row demo-fact: the id is used twice")


def test_an_override_no_row_names_is_named(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / TABLE).write_text('[[row]]\nid = "other"\nsubject = "s"\nrule = "r"\nreason = "r"\nowner = "o"\n',
                              encoding="utf-8")
    _assert_one_finding(_run(root), "_bmad/custom/demo.toml: -: no disposition row names this override")


def test_a_render_halt_is_a_finding_naming_the_file(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    (root / ".agents" / "skills" / "demo" / "workflow.md").write_text("# Demo\n\n{{ workflow.persistent_facts\n",
                                                                      encoding="utf-8")
    result = _run(root)
    assert result.returncode == 1, (result.stdout, result.stderr)
    (line,) = _findings(result)
    assert line.startswith("FINDING .agents/skills/demo/workflow.md: -: render HALT: "), line


def test_a_tool_that_crashes_is_could_not_run_never_a_finding(tmp_path: Path) -> None:
    root = _tree(tmp_path)
    fake = tmp_path / "fake-bmad"
    (fake / "scripts").mkdir(parents=True)
    (fake / "SKILL.md").write_text("---\nname: bmad\n---\n", encoding="utf-8")
    (fake / "scripts" / "resolve_customization.py").write_text("raise RuntimeError('boom')\n", encoding="utf-8")
    (fake / "scripts" / "render_skill.py").write_text("raise RuntimeError('boom')\n", encoding="utf-8")
    (root / ".agents" / "skills" / "bmad").unlink()
    (root / ".agents" / "skills" / "bmad").symlink_to(fake, target_is_directory=True)
    result = _run(root)
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert _findings(result) == []
    assert "[bmad-override-check] could-not-run -- resolve_customization.py --check for demo" in result.stdout


@pytest.mark.parametrize("missing", ["bmad", "table", "render-ignore"])
def test_a_missing_input_is_could_not_run(tmp_path: Path, missing: str) -> None:
    root = _tree(tmp_path)
    target = {"bmad": root / ".agents" / "skills" / "bmad", "table": root / TABLE,
              "render-ignore": root / "_bmad" / "render" / ".gitignore"}[missing]
    target.unlink()
    result = _run(root)
    assert result.returncode == 2, (result.stdout, result.stderr)
    assert _findings(result) == []
    assert "[bmad-override-check] could-not-run -- " in result.stdout


# ---- the live table (rulings and the Story's And) ----------------------------------------------------------------

EDITED_INSTALLER_FILES = (
    "the former build skill/compile-epic-context.md",
    "the former build skill/spec-template.md",
    "the former build skill/step-01-clarify-and-route.md",
    "the former build skill/step-04-review.md",
    "the former sprint-planning skill/references/generate-tracking.md",
    "the former sprint-planning skill/scripts/tests/test_sprint_plan.py",
    "the former sprint-planning skill/sprint-status-template.yaml",
    "bmad-retrospective/scripts/tests/test_sprint_status.py",
    "the former spec skill/assets/stories-schema.md",
    "bmad-brainstorming/assets/brain-methods.csv",
)
REMOVED_OVERRIDES = (
    "the former spec skill.toml",
    "bmad-prd.toml",
    "the former architecture skill.toml",
    "bmad-cis-design-thinking.toml",
)


def _live_rows() -> list[dict]:
    return tomllib.loads((ROOT / TABLE).read_text(encoding="utf-8"))["row"]


def test_each_edited_installer_file_has_a_row() -> None:
    subjects = {row["subject"] for row in _live_rows()}
    for name in EDITED_INSTALLER_FILES:
        assert any(s.startswith(f".claude/skills/{name}") for s in subjects), name


def test_each_removed_override_s_rules_have_a_home_or_an_end() -> None:
    rows = _live_rows()
    for name in REMOVED_OVERRIDES:
        mine = [row for row in rows if row["subject"].startswith(f"_bmad/custom/{name}")]
        assert mine, name
        for row in mine:
            assert (row.get("override") and row.get("key")) or (row.get("reason") and row.get("owner")), row["id"]


def test_the_build_auto_rows_are_written_from_cap_310() -> None:
    rows = [row for row in _live_rows() if row["subject"].startswith(".claude/skills/the former build skill/")]
    assert len({row["subject"].split(" (")[0] for row in rows}) == 4
    # steward Story 165.13: a row cites its capability by its prefixed id, the one form the map gives it
    assert all(row.get("source") == "MARSHL-CAP-310" for row in rows), [r["id"] for r in rows]


# ---- the live walk (DW-steward-164-2-5) ----------------------------------------------------------------------------


def _walked(check: Path, root: Path) -> list[str]:
    """The override files the check's own walk, ``overrides``, reads under ``root``'s ``_bmad/custom/``."""
    import importlib.util

    spec = importlib.util.spec_from_file_location("bmad_override_check_walk", check)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return sorted(path.name for paths in module.overrides(root).values() for path in paths)


def test_the_walk_reads_every_override_file_of_the_live_tree() -> None:
    """The review of Story 164.2 dropped `bmad-tea.toml` from the walk and every case above stayed green. Here the
    walk is held to the live tree: every `_bmad/custom/*.toml` but the `config` and `rules` layers, team and user."""
    expected = sorted(
        path.name
        for path in (ROOT / "_bmad" / "custom").glob("*.toml")
        if path.name.removesuffix(".toml").removesuffix(".user") not in {"config", "rules"}
    )
    # Eight since steward Story 170.5: the two Build override files left the estate with their skills.
    assert "bmad-tea.toml" in expected and len(expected) >= 8, expected
    assert _walked(CHECK, ROOT) == expected
