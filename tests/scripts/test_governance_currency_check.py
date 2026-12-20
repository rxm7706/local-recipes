"""Acceptance tests for scripts/governance_currency_check.py (Story 26.1 / DW-FU-19-1)."""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
DETECTOR_PATH = REPO_ROOT / "scripts" / "governance_currency_check.py"


def _load_detector():
    spec = importlib.util.spec_from_file_location("governance_currency_under_test", DETECTOR_PATH)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["governance_currency_under_test"] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def test_governed_documents_include_pointer_files():
    mod = _load_detector()
    docs = mod.governed_documents(REPO_ROOT)
    assert "GEMINI.md" in docs
    assert ".github/copilot-instructions.md" in docs
    assert any(d.startswith(".cursor/rules/") and d.endswith(".mdc") for d in docs)


def test_governed_documents_include_the_agents_md_on_trigger_page():
    """Scribe Story 43.1: the text that left the root AGENTS.md stays governed where it went."""
    mod = _load_detector()
    assert "docs/reference/agents-md-on-trigger.md" in mod.governed_documents(REPO_ROOT)


def test_main_exits_zero_on_live_tree(capsys):
    mod = _load_detector()
    assert mod.main([]) == 0
    capsys.readouterr()


def test_main_json_file_flags(tmp_path, monkeypatch, capsys):
    mod = _load_detector()
    empty_root = tmp_path / "repo"
    empty_root.mkdir()
    (empty_root / "AGENTS.md").write_text("@AGENTS.md\n", encoding="utf-8")
    (empty_root / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    (empty_root / "GEMINI.md").write_text("# gemini\n", encoding="utf-8")
    (empty_root / ".github").mkdir()
    (empty_root / ".github" / "copilot-instructions.md").write_text("# copilot\n", encoding="utf-8")
    (empty_root / ".cursor" / "rules").mkdir(parents=True)
    (empty_root / "docs" / "reference").mkdir(parents=True)
    (empty_root / "docs" / "reference" / "agents-md-on-trigger.md").write_text("# on trigger\n", encoding="utf-8")
    probe = empty_root / "probe.md"
    probe.write_text("# probe\n", encoding="utf-8")
    monkeypatch.setattr(mod, "ROOT", empty_root)
    rel = probe.name
    assert mod.main(["--json", "--file", rel]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["documents"] == [rel]
    assert payload["findings"] == []


def test_gemini_md_stale_skill_reference_is_a_finding(tmp_path, monkeypatch):
    mod = _load_detector()
    empty_root = tmp_path / "repo"
    empty_root.mkdir()
    (empty_root / "GEMINI.md").write_text("Use `bmad-no-such-skill-ever` here.\n", encoding="utf-8")
    monkeypatch.setattr(mod, "ROOT", empty_root)
    findings = mod._check_document("GEMINI.md")
    assert any(f["kind"] == "skill-not-found" for f in findings)


def test_missing_copilot_instructions_is_a_finding(tmp_path, monkeypatch):
    mod = _load_detector()
    empty_root = tmp_path / "repo"
    empty_root.mkdir()
    monkeypatch.setattr(mod, "ROOT", empty_root)
    findings = mod._check_document(".github/copilot-instructions.md")
    assert findings[0]["kind"] == "missing-document"
    assert findings[0]["reference"] == ".github/copilot-instructions.md"


def test_main_subprocess_json_file_flag():
    proc = subprocess.run(
        [sys.executable, str(DETECTOR_PATH), "--json", "--file", "GEMINI.md"],
        capture_output=True,
        text=True,
        check=False,
        cwd=REPO_ROOT,
    )
    assert proc.returncode == 0
    payload = json.loads(proc.stdout)
    assert payload["documents"] == ["GEMINI.md"]


def test_missing_cursor_rules_glob_is_a_finding(tmp_path, monkeypatch):
    mod = _load_detector()
    empty_root = tmp_path / "repo"
    empty_root.mkdir()
    (empty_root / ".cursor" / "rules").mkdir(parents=True)
    monkeypatch.setattr(mod, "ROOT", empty_root)
    findings = mod._missing_cursor_rules_findings()
    assert len(findings) == 1
    assert findings[0]["kind"] == "missing-document"
    assert findings[0]["reference"] == mod._CURSOR_RULES_GLOB


# --- doctor Story 30.5: the rules docs_currency.py mirrors ------------------


def test_a_bmad_token_naming_a_check_task_resolves(tmp_path, monkeypatch):
    """`bmad-output-hygiene` is a Doctor source whose detector task is `bmad-output-hygiene-check`."""
    mod = _load_detector()
    empty_root = tmp_path / "repo"
    (empty_root / ".agents" / "skills").mkdir(parents=True)
    monkeypatch.setattr(mod, "ROOT", empty_root)
    monkeypatch.setattr(mod, "SKILLS_DIR", empty_root / ".agents" / "skills")
    monkeypatch.setattr(mod, "_TASKS", frozenset({"bmad-foo-check"}))
    assert mod._resolves_as_identifier("bmad-foo")
    assert not mod._resolves_as_identifier("bmad-bar")


def test_an_absent_directory_matched_only_by_a_directory_rule_is_ignored(tmp_path, monkeypatch):
    """git cannot tell an absent path is a directory, so `docs/build-export/` matches only the slashed form.

    Only a reference the document writes with the slash is retried; the same path written without it
    reads as a file, and a deleted file is dead.
    """
    for var in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR"):
        monkeypatch.delenv(var, raising=False)
    mod = _load_detector()
    repo = tmp_path / "repo"
    (repo / "docs").mkdir(parents=True)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    (repo / ".gitignore").write_text("docs/build-export/\n", encoding="utf-8")
    (repo / "docs" / "page.md").write_text(
        "Staged into `docs/build-export/`; `docs/build-export` named as a file and"
        " `docs/never-there/` are dead.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(mod, "ROOT", repo)
    dead = [f["reference"] for f in mod._check_document("docs/page.md")]
    assert dead == ["docs/build-export", "docs/never-there"]


# --- marshal Story 139.19: skills resolve in the one real tree and the lock --------


def _skill_root(tmp_path, monkeypatch, mod):
    root = tmp_path / "repo"
    (root / ".agents" / "skills").mkdir(parents=True)
    # The module's own skill tree, rehomed under the fixture root (computed before ROOT moves).
    monkeypatch.setattr(mod, "SKILLS_DIR", root / mod.SKILLS_DIR.relative_to(mod.ROOT))
    monkeypatch.setattr(mod, "ROOT", root)
    monkeypatch.setattr(mod, "_TASKS", frozenset())
    return root


def test_skills_resolve_in_the_one_real_tree():
    """Operator ruling 2026-12-07 (bd): `.agents/skills/` is the tree a skill name resolves in."""
    mod = _load_detector()
    assert mod.SKILLS_DIR == REPO_ROOT / ".agents" / "skills"


def test_a_linked_skill_folder_resolves(tmp_path, monkeypatch):
    mod = _load_detector()
    root = _skill_root(tmp_path, monkeypatch, mod)
    real = tmp_path / "elsewhere" / "bmad-linked"
    (real / "1.0").mkdir(parents=True)
    (real / "1.0" / "SKILL.md").write_text("---\nname: bmad-linked\n---\n", encoding="utf-8")
    (root / ".agents" / "skills" / "bmad-linked").symlink_to(real, target_is_directory=True)
    assert mod._resolves_as_identifier("bmad-linked")


def test_a_skill_the_lock_installs_resolves_wherever_the_lock_places_it(tmp_path, monkeypatch):
    mod = _load_detector()
    root = _skill_root(tmp_path, monkeypatch, mod)
    lock = {"version": 1, "skills": {"bmad-locked": {"skillPath": "skills/core/bmad-locked/SKILL.md"}}}
    (root / "skills-lock.json").write_text(json.dumps(lock), encoding="utf-8")
    assert mod._resolves_as_identifier("bmad-locked")
    assert not mod._resolves_as_identifier("bmad-unlocked")


def test_a_removed_skill_name_is_a_finding(tmp_path, monkeypatch):
    """A v6 name the move removed resolves nowhere: not in `.agents/skills/`, not in the lock, and a folder left in
    `.claude/skills/` is no resolution root."""
    mod = _load_detector()
    root = _skill_root(tmp_path, monkeypatch, mod)
    (root / ".claude" / "skills" / "bmad-create-story").mkdir(parents=True)
    (root / ".claude" / "skills" / "bmad-create-story" / "SKILL.md").write_text("old\n", encoding="utf-8")
    (root / "skills-lock.json").write_text(json.dumps({"skills": {"bmad-spec": {}}}), encoding="utf-8")
    (root / "AGENTS.md").write_text("Run `bmad-spec`, never `bmad-create-story`.\n", encoding="utf-8")
    findings = mod._check_document("AGENTS.md")
    assert [(f["kind"], f["reference"]) for f in findings] == [("skill-not-found", "bmad-create-story")]


def test_the_sync_runbook_is_governed_in_marshal_s_initiative(tmp_path, monkeypatch, capsys):
    """Marshal Story 139.15 moved `SYNC-RUNBOOK.md` into marshal's initiative folder; a dead reference there fails."""
    mod = _load_detector()
    root = _skill_root(tmp_path, monkeypatch, mod)
    runbook = mod._sync_runbook(root)
    assert runbook in mod.governed_documents(root)
    assert runbook.endswith("/SYNC-RUNBOOK.md") and "/tickets/" in runbook
    (root / runbook).parent.mkdir(parents=True)
    (root / runbook).write_text("Run `scripts/no_such_sync.py` after `bmad-no-such-skill`.\n", encoding="utf-8")
    assert mod.main(["--file", runbook]) == 1
    out = capsys.readouterr().out
    assert "script-not-found: scripts/no_such_sync.py" in out and "skill-not-found: bmad-no-such-skill" in out
