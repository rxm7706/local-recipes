"""Unit tests for scripts/mason_cfe_surface_check.py (Story 5.2, FR-45/AD-15) --
covers every row of the spec's I/O & Edge-Case Matrix against REAL tmp git
repositories, mirroring pyforge-doctor's ``test_sources_ledger.py`` fixture
pattern (``_isolate_git_env``, ``_git``, ``_init_repo``, ``_commit_all``) and
reaching the module the same way ``test_detectors_doctor_sources.py`` reaches
``detectors.py`` (``scripts/`` has no ``__init__.py``).
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

_SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

import mason_cfe_surface_check as m  # noqa: E402  (sys.path must be set up first)

MASON_PATH = m.MASON_PATH
CFE_CHANGELOG = m.CFE_CHANGELOG
# The skill's real folder since steward Story 164.9.
CFE_SKILL_MD = ".agents/skills/conda-forge-expert/SKILL.md"
KIT_CFE_SURFACE = REPO_ROOT / "src" / "shared" / "packages" / "pyforge-testing-kit" / "src" / "pyforge" / "testing_kit" / "cfe_surface.py"

# A contributor's own git config must not decide whether this suite passes --
# see src/shared/packages/pyforge-doctor/tests/unit/test_sources_ledger.py for
# the full rationale (13 tests failed without this scrub, incl. a FAIL/WARN
# regression).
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


@pytest.fixture(autouse=True)
def _cfe_seam_off_for_residual_cli(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 54.1: the shipped flag is ON and skips the residual CLI. These
    tests exercise the OFF fallback, where the finished check still runs."""
    tree = tmp_path / "cfe-seam-off-flags.json"
    tree.write_text(
        json.dumps({
            "flags": {
                "pyforge.mason.gate.cfe_seam": {
                    "state": "ENABLED",
                    "variants": {"on": True, "off": False},
                    "defaultVariant": "off",
                }
            }
        }),
        encoding="utf-8",
    )
    monkeypatch.setenv("PYFORGE_FLAGS_PATH", str(tree))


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
    # --initial-branch pins the default branch regardless of the contributor's
    # own init.defaultBranch; mason_commits() resolves HEAD, so the branch
    # name itself is not load-bearing, but a deterministic one keeps
    # failures readable.
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "mason-cfe-test@example.com")
    _git(repo, "config", "user.name", "Mason CFE Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _write(repo: Path, rel: str, content: str = "x") -> None:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _commit_all(repo: Path, message: str) -> str:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD").strip()


# --- I/O & Edge-Case Matrix ------------------------------------------------


def test_clean_history_zero_findings(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: add mason foo")
    _write(tmp_path, f"{MASON_PATH}/bar.py", "two")
    _commit_all(tmp_path, "feat: add mason bar")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert len(shas) == 2

    findings = m.scan(tmp_path, shas)
    assert findings == []


def test_unsanctioned_cfe_touch(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_SKILL_MD, "edited")
    sha = _commit_all(tmp_path, "feat: sneaky mason+cfe change")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    f = findings[0]
    assert f["kind"] == "unsanctioned-cfe-touch"
    assert f["ref"] == sha[:10]
    assert CFE_SKILL_MD in f["detail"]


def test_unsanctioned_cfe_touch_exact_server_file(tmp_path: Path) -> None:
    """CFE_SURFACE_FILES (exact match, not a prefix) -- the
    .agents/mcp/conda_forge_server.py branch of is_cfe_path."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, ".agents/mcp/conda_forge_server.py", "edited")
    sha = _commit_all(tmp_path, "feat: sneaky server-tool change")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_a_commit_that_edited_the_server_before_it_moved_is_still_a_cfe_touch(tmp_path: Path) -> None:
    """Steward Story 168.1: the server moved from ``.claude/tools/`` to ``.agents/mcp/``; mason's history holds
    commits made before the move, and each still touched the CFE surface (the kit's ``CFE_PRE_MOVE_FILES``)."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, "/".join((".claude", "tools", "conda_forge_server.py")), "edited")
    sha = _commit_all(tmp_path, "feat: sneaky change before the move")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_scripts_conda_forge_expert_prefix_also_detected(tmp_path: Path) -> None:
    """The `.agents/scripts/conda-forge-expert/` prefix branch of
    CFE_SURFACE_PREFIXES -- test_unsanctioned_cfe_touch above only exercises
    the skill's own folder, its sibling."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, ".agents/scripts/conda-forge-expert/wrapper.py", "edited")
    sha = _commit_all(tmp_path, "feat: sneaky wrapper-entrypoint change")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_borrowed_retro_subject_without_changelog_still_unsanctioned(tmp_path: Path) -> None:
    """Subject alone never launders a CFE touch."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_SKILL_MD, "edited, no changelog move")
    sha = _commit_all(tmp_path, "retro: borrows the subject but not the changelog")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_sanctioned_single_retro_commit_zero_findings(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_CHANGELOG, "## new version entry")
    _commit_all(tmp_path, "retro: close out the mason-cli effort")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)
    assert findings == []


def test_changelog_deletion_not_sanctioned(tmp_path: Path) -> None:
    """A `retro:`-subject commit that DELETES the CFE CHANGELOG (rather than
    adding to it) must not be waved through as the sanctioned exception --
    the sanction check looks at the CHANGELOG's diff status (A/M), not merely
    whether its path appears in the file list."""
    _init_repo(tmp_path)
    # Seeds the changelog in a commit that never touches the mason path, so
    # it is invisible to mason_commits()'s path filter -- isolates the
    # deletion scenario below from also tripping on the seed commit itself.
    _write(tmp_path, CFE_CHANGELOG, "## existing entry")
    _commit_all(tmp_path, "feat: seed an existing changelog (not a mason commit)")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    (tmp_path / CFE_CHANGELOG).unlink()
    sha = _commit_all(tmp_path, "retro: deletes the changelog instead of adding to it")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert len(shas) == 2  # the changelog-seed commit never touched the mason path
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_exception_reused_two_qualifying_commits(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_CHANGELOG, "## first retro entry")
    sha1 = _commit_all(tmp_path, "retro: first closing retro")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "three")
    _write(tmp_path, CFE_CHANGELOG, "## second retro entry")
    sha2 = _commit_all(tmp_path, "retro: second closing retro")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    findings = m.scan(tmp_path, shas)

    assert len(findings) == 1
    f = findings[0]
    assert f["kind"] == "exception-reused"
    # `ref` is always a single primary sha, one of the offenders (schema
    # consistent with every other finding kind, not a comma-joined string);
    # `refs` is the full list a machine consumer can rely on without
    # special-casing parsing by `kind`. Scan order (newest-first, from `git
    # log`) decides which sha is primary -- not asserted here, since it's an
    # implementation detail, not a documented contract.
    assert set(f["refs"]) == {sha1[:10], sha2[:10]}
    assert f["ref"] in f["refs"]


def test_multi_parent_merge_falls_back_to_first_parent_diff(tmp_path: Path) -> None:
    """A real 2-parent merge that resolves a conflict on the mason path and
    slips in a CFE-surface change during resolution must not be silently
    waved through just because plain `diff-tree` (no -m/-c) reports nothing
    for merge commits. The sneaky CFE file exists on no parent, so it
    counts as authored."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "base")
    _commit_all(tmp_path, "feat: base mason commit")

    _git(tmp_path, "checkout", "-q", "-b", "branchA")
    _write(tmp_path, f"{MASON_PATH}/foo.py", "branchA change")
    _commit_all(tmp_path, "feat: branchA change")

    _git(tmp_path, "checkout", "-q", "main")
    _write(tmp_path, f"{MASON_PATH}/foo.py", "main change")
    _commit_all(tmp_path, "feat: main change")

    # Deliberately conflicting merge -- non-zero rc is expected here, the
    # conflict is resolved by hand below.
    subprocess.run(
        ["git", "merge", "branchA", "-m", "merge: conflict"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    _write(tmp_path, f"{MASON_PATH}/foo.py", "resolved")
    _write(tmp_path, ".agents/skills/conda-forge-expert/sneaky.txt",
           "slipped in during conflict resolution")
    merge_sha = _commit_all(tmp_path, "merge: conflict")

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert merge_sha in shas

    # Confirm the fixture actually exercises the fallback path: plain
    # diff-tree reports nothing for this merge commit.
    assert m.git(tmp_path, "diff-tree", "--no-commit-id", "--name-only", "-r",
                 "--root", merge_sha) == ""

    findings = m.scan(tmp_path, shas)
    matching = [f for f in findings if f["ref"] == merge_sha[:10]]
    assert len(matching) == 1
    assert matching[0]["kind"] == "unsanctioned-cfe-touch"


def test_merge_from_main_importing_cfe_is_not_a_finding(tmp_path: Path) -> None:
    """CFE files that arrived from main onto a mason branch are not Mason
    authoring the CFE surface — first-parent would false-positive."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "base")
    _commit_all(tmp_path, "feat: mason baseline")

    _git(tmp_path, "checkout", "-q", "-b", "mason-work")
    _write(tmp_path, f"{MASON_PATH}/foo.py", "mason-work")
    _commit_all(tmp_path, "feat: mason work")

    _git(tmp_path, "checkout", "-q", "main")
    _write(tmp_path, CFE_SKILL_MD, "from main")
    _commit_all(tmp_path, "feat: main moves CFE only")
    _write(tmp_path, f"{MASON_PATH}/from_main.py", "also mason, from main")
    _commit_all(tmp_path, "feat: main also moves a mason file")

    _git(tmp_path, "checkout", "-q", "mason-work")
    merge = subprocess.run(
        ["git", "merge", "main", "-m",
         "Merge remote-tracking branch 'origin/main' into mason-work"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert merge.returncode == 0, merge.stderr
    merge_sha = _git(tmp_path, "rev-parse", "HEAD").strip()

    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert merge_sha in shas
    assert m.git(tmp_path, "diff-tree", "--no-commit-id", "--name-only", "-r",
                 "--root", merge_sha) == ""
    findings = m.scan(tmp_path, shas)
    assert findings == []


def test_story_15_1_closeout_is_sanctioned(tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_SKILL_MD, "mirrors retired")
    _commit_all(
        tmp_path,
        "feat(mason): Story 15.1 -- retire both CFE rebuild-campaign mirrors",
    )

    findings = m.scan(tmp_path, m.mason_commits(tmp_path) or [])
    assert findings == []


def test_story_15_1_subject_without_closeout_verbs_is_unsanctioned(
        tmp_path: Path) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_SKILL_MD, "launder")
    sha = _commit_all(tmp_path, "feat(mason): Story 15.1 -- unrelated CFE edit")

    findings = m.scan(tmp_path, m.mason_commits(tmp_path) or [])
    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"
    assert findings[0]["ref"] == sha[:10]


def test_landed_44_7_waiver_is_that_sha_and_native_build_only(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, ".agents/scripts/conda-forge-expert/native-build.sh", "hook")
    sha = _commit_all(tmp_path, "Wire mason to the foundry factory island (Story 44.7).")
    monkeypatch.setattr(m, "LANDED_MIXED_44_7", sha)

    findings = m.scan(tmp_path, m.mason_commits(tmp_path) or [])
    assert findings == []

    _write(tmp_path, f"{MASON_PATH}/foo.py", "three")
    _write(tmp_path, ".agents/scripts/conda-forge-expert/native-build.sh", "hook2")
    _write(tmp_path, CFE_SKILL_MD, "extra")
    extra = _commit_all(tmp_path, "Wire mason to the foundry factory island (Story 44.7).")
    monkeypatch.setattr(m, "LANDED_MIXED_44_7", extra)
    findings = m.scan(tmp_path, [extra])
    assert len(findings) == 1
    assert findings[0]["kind"] == "unsanctioned-cfe-touch"


def test_a_root_commit_touching_the_cfe_surface_is_not_judged_as_an_edit(tmp_path: Path) -> None:
    """The very first commit in history (no parent) touches both mason and
    the CFE surface. It is a snapshot, not an edit: a history reset to one
    orphan commit puts the whole tree in it, and a root commit carries no change
    date to judge. It is not a finding; the next commit that does the same is."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _write(tmp_path, CFE_SKILL_MD, "one")
    root_sha = _commit_all(tmp_path, "feat: the snapshot commit, every path at once")

    shas = m.mason_commits(tmp_path)
    assert shas == [root_sha]
    assert m.authored_cfe_touches(tmp_path, root_sha) == ([], [])
    assert m.scan(tmp_path, shas) == []


def test_a_commit_after_a_root_snapshot_is_still_judged(tmp_path: Path) -> None:
    """Skipping the root commit does not blind the check to what follows it."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _write(tmp_path, CFE_SKILL_MD, "one")
    _commit_all(tmp_path, "feat: the snapshot commit, every path at once")

    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, CFE_SKILL_MD, "two")
    sha = _commit_all(tmp_path, "feat: sneaky mason+cfe change after the snapshot")

    findings = m.scan(tmp_path, m.mason_commits(tmp_path) or [])
    assert [(f["kind"], f["ref"]) for f in findings] == [("unsanctioned-cfe-touch", sha[:10])]


def test_mason_commits_returns_none_when_git_log_cannot_run(tmp_path: Path) -> None:
    # tmp_path is not a git repository at all -- the exit-2 case.
    assert m.mason_commits(tmp_path) is None


def test_mason_commits_returns_empty_list_when_path_never_touched(tmp_path: Path) -> None:
    """A real git repo where MASON_PATH simply has no commits -- distinct
    from `git log` failing outright -- returns `[]`, not `None`. `main()`
    (below) is what turns this into exit 2 rather than a vacuous "clean"."""
    _init_repo(tmp_path)
    _write(tmp_path, "unrelated.txt", "x")
    _commit_all(tmp_path, "feat: nothing under mason yet")

    assert m.mason_commits(tmp_path) == []


def test_live_repo_today_is_clean() -> None:
    """Confirms the current state of the real repository is green (per the
    spec's Verification section) -- not a synthetic fixture."""
    shas = m.mason_commits(REPO_ROOT)
    assert shas is not None
    assert len(shas) > 0
    findings = m.scan(REPO_ROOT, shas)
    assert findings == []


# --- main() / CLI wiring ---------------------------------------------------


def test_main_exit_0_clean(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                            capsys: pytest.CaptureFixture[str]) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")

    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["mason_cfe_surface_check.py"])
    rc = m.main()
    out = capsys.readouterr().out

    assert rc == 0
    assert "clean" in out


def test_main_exit_1_findings_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                    capsys: pytest.CaptureFixture[str]) -> None:
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")
    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, ".agents/mcp/conda_forge_server.py", "edited")
    sha = _commit_all(tmp_path, "feat: sneaky change")

    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["mason_cfe_surface_check.py", "--json"])
    rc = m.main()
    out = capsys.readouterr().out

    assert rc == 1
    payload = json.loads(out)
    assert payload["commits_scanned"] == 2
    assert len(payload["findings"]) == 1
    assert payload["findings"][0]["kind"] == "unsanctioned-cfe-touch"
    assert payload["findings"][0]["ref"] == sha[:10]


def test_main_exit_2_not_a_git_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                     capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["mason_cfe_surface_check.py"])
    rc = m.main()
    captured = capsys.readouterr()

    assert rc == 2
    assert "UNKNOWN" in captured.err


def test_main_exit_2_zero_commits_never_reads_as_clean(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    """A real repo where MASON_PATH has zero commits (wrong cwd/branch/shallow
    clone, in practice) must exit 2, never the 0-findings "clean" exit 0 a
    naive empty-list check would produce."""
    _init_repo(tmp_path)
    _write(tmp_path, "unrelated.txt", "x")
    _commit_all(tmp_path, "feat: nothing under mason yet")

    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["mason_cfe_surface_check.py"])
    rc = m.main()
    captured = capsys.readouterr()

    assert rc == 2
    assert "UNKNOWN" in captured.err
    assert "clean" not in captured.out


def test_main_exit_2_json_still_emits_json(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str]) -> None:
    """`--json` on the could-not-run/zero-commits path must still emit
    parseable JSON to stdout, not plain stderr text -- a machine consumer of
    `--json` should never need to special-case exit 2."""
    monkeypatch.setattr(m, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["mason_cfe_surface_check.py", "--json"])
    rc = m.main()
    out = capsys.readouterr().out

    assert rc == 2
    payload = json.loads(out)
    assert payload["commits_scanned"] is None
    assert payload["findings"] == []
    assert "error" in payload


def test_cli_against_live_repo_exits_zero() -> None:
    """`python scripts/mason_cfe_surface_check.py` -- exact command from the
    spec's Verification section."""
    proc = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "mason_cfe_surface_check.py")],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "clean" in proc.stdout


def test_the_matcher_takes_the_kits_surface_on_the_real_tree() -> None:
    """Steward Story 164.11: the script loads the testing kit's ``cfe_surface`` and keys on the skill's real folder."""
    assert Path(m._CFE.__file__).resolve() == KIT_CFE_SURFACE.resolve()
    assert m.is_cfe_path(".agents/skills/conda-forge-expert/scripts/_http.py")
    assert m.CFE_CHANGELOG == ".agents/skills/conda-forge-expert/CHANGELOG.md"


def test_a_commit_made_before_the_move_is_read_at_the_old_folder(tmp_path: Path) -> None:
    """Steward Story 164.11: a mason commit made before Story 164.9 that touched the skill's old folder is still a
    CFE touch."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")
    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, m.CFE_CHANGELOG_PATHS[1].rsplit("/", 1)[0] + "/SKILL.md", "edited")
    sha = _commit_all(tmp_path, "feat: sneaky mason+cfe change before the move")
    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert [(f["kind"], f["ref"]) for f in m.scan(tmp_path, shas)] == [("unsanctioned-cfe-touch", sha[:10])]


def test_a_retro_commit_made_before_the_move_is_sanctioned_at_the_old_changelog(tmp_path: Path) -> None:
    """Steward Story 164.11: the sanctioned retro reads the changelog at the skill's old folder too, as a retro made
    before Story 164.9's move added it there beside a mason file."""
    _init_repo(tmp_path)
    _write(tmp_path, f"{MASON_PATH}/foo.py", "one")
    _commit_all(tmp_path, "feat: mason baseline")
    old_changelog = m.CFE_CHANGELOG_PATHS[1]
    assert old_changelog != m.CFE_CHANGELOG
    _write(tmp_path, f"{MASON_PATH}/foo.py", "two")
    _write(tmp_path, old_changelog, "## new version entry")
    _write(tmp_path, old_changelog.rsplit("/", 1)[0] + "/SKILL.md", "edited")
    _commit_all(tmp_path, "retro(cfe): close out the mason-cli effort before the move")
    shas = m.mason_commits(tmp_path)
    assert shas is not None
    assert m.scan(tmp_path, shas) == []
