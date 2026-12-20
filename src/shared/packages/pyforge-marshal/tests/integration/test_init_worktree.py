"""Integration tests for ``marshal init``/``homes``/``preflight``/``teardown``.

Most cases are ``@pytest.mark.slow`` (real ``git``/filesystem I/O in a throwaway
repo with tracked ``_bmad-output/projects/<slug>/planning-artifacts/`` on
``main``). Story 104.1 adds fast cases (no ``slow`` marker) for root
``.mcp.json`` gitignore behavior after ``marshal init``.

Slow cases drive the full commands through ``cli.main.main`` with REAL
``GitVcs``/``LocalFs``/``BmadLoopHarness`` adapters (fakes live in
``tests/unit/test_init.py``).
"""

from __future__ import annotations

import importlib.metadata
import json
import subprocess
from pathlib import Path

import pytest

from pyforge.marshal.adapters.vcs_git import GitVcs
from pyforge.marshal.cli import config as marshal_config
from pyforge.marshal.cli.main import main
from pyforge.marshal.core import status as status_core
from pyforge.marshal.scope import verify_scope
from pyforge.marshal.seed.state import store as seed_state_store


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return result


def _build_repo(tmp_path: Path, slug: str) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test")
    project_dir = repo / "_bmad-output" / "projects" / slug / "planning-artifacts"
    project_dir.mkdir(parents=True)
    (project_dir / ".gitkeep").write_text("", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "seed project")
    return repo


@pytest.mark.slow
def test_init_end_to_end_provision_then_idempotent_rerun(tmp_path, monkeypatch, capsys):
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    # Story 1.5 AC: "the main checkout's own marker and symlinks are
    # unchanged" -- seed state resembling a real pre-move (switch-launcher-established)
    # main checkout (a DIFFERENT active project, BOTH top-level artifact
    # links) so this is a genuine regression check, not a trivially-true
    # "still absent" one. The implementation-artifacts link matters most:
    # it is the surface this story's canonical-Tier-3 writes come closest
    # to.
    repo_marker = repo / "_bmad" / "custom" / ".active-project"
    repo_marker.parent.mkdir(parents=True)
    repo_marker.write_text("some-other-project\n", encoding="utf-8")
    repo_planning_link = repo / "_bmad-output" / "planning-artifacts"
    repo_planning_link.symlink_to(Path("projects/some-other-project/planning-artifacts"))
    repo_impl_link = repo / "_bmad-output" / "implementation-artifacts"
    repo_impl_link.symlink_to(Path("projects/some-other-project/implementation-artifacts"))
    repo_marker_before = repo_marker.read_text(encoding="utf-8")
    repo_planning_link_target_before = repo_planning_link.readlink()
    repo_impl_link_target_before = repo_impl_link.readlink()

    first_exit = main(["init", slug])
    assert first_exit == 0
    first_out = capsys.readouterr().out
    assert "worktree: done" in first_out
    assert "tier3_backlink: done" in first_out
    assert "symlink: done" in first_out
    assert "marker: done" in first_out
    assert f"export BMAD_ACTIVE_PROJECT={slug}" in first_out

    home = loop_home_root / slug
    assert home.is_dir()
    marker = home / "_bmad" / "custom" / ".active-project"
    link = home / "_bmad-output" / "planning-artifacts"
    assert marker.read_text(encoding="utf-8").strip() == slug
    assert link.is_symlink()
    assert link.resolve() == (home / "_bmad-output" / "projects" / slug / "planning-artifacts").resolve()

    # Story 1.5: the home's Tier-3 store resolves to the SAME real
    # directory as the repo's own canonical copy -- one canonical store,
    # not a per-worktree fork.
    home_tier3 = home / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    canonical_tier3 = repo / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    assert home_tier3.is_symlink()
    assert canonical_tier3.is_dir()
    assert home_tier3.resolve() == canonical_tier3.resolve()

    # Story 136.8: the top-level link the installed BMAD config resolves
    # `implementation_artifacts` through -- relative, reaching that same
    # canonical store, and completing the triangle `verify_scope` reads.
    home_impl_link = home / "_bmad-output" / "implementation-artifacts"
    assert home_impl_link.readlink() == Path("projects") / slug / "implementation-artifacts"
    assert home_impl_link.resolve() == canonical_tier3.resolve()
    assert verify_scope(home, slug) is None

    # the new branch was created FROM main; main itself was never checked
    # out a second time (the main checkout stays on main throughout).
    home_branch = _git(home, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    assert home_branch == f"loop/{slug}"
    main_branch = _git(repo, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    assert main_branch == "main"

    marker_mtime_before = marker.stat().st_mtime_ns
    link_target_before = link.readlink()
    tier3_link_target_before = home_tier3.readlink()
    impl_link_inode_before = home_impl_link.lstat().st_ino

    second_exit = main(["init", slug])
    assert second_exit == 0
    second_out = capsys.readouterr().out
    assert "worktree: skipped" in second_out
    assert "tier3_backlink: skipped" in second_out
    assert "symlink: skipped" in second_out
    assert "marker: skipped" in second_out

    # true zero-write no-op: neither artifact was touched by the second run
    assert marker.stat().st_mtime_ns == marker_mtime_before
    assert link.readlink() == link_target_before
    assert home_tier3.readlink() == tier3_link_target_before
    assert home_impl_link.lstat().st_ino == impl_link_inode_before  # a repoint would replace the link

    # the main checkout's own marker/symlinks, seeded above, are untouched
    # by either run -- `marshal init` never writes to `repo_root` itself
    # beyond creating the canonical Tier-3 directory.
    assert repo_marker.read_text(encoding="utf-8") == repo_marker_before
    assert repo_planning_link.readlink() == repo_planning_link_target_before
    assert repo_impl_link.readlink() == repo_impl_link_target_before


@pytest.mark.slow
def test_init_refuses_a_real_nonempty_local_tier3_directory(tmp_path, monkeypatch, capsys):
    """The headline new capability (MRS-INIT-005), proven against the REAL
    adapters -- not just the FakeFs coverage in tests/unit/test_init.py."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    first_exit = main(["init", slug])
    assert first_exit == 0
    capsys.readouterr()

    home = loop_home_root / slug
    home_tier3 = home / "_bmad-output" / "projects" / slug / "implementation-artifacts"
    # Simulate this repo's own documented live incident: something (e.g. a
    # BMAD write-skill) populates the local Tier-3 path with a real,
    # non-empty directory before/instead of the backlink.
    home_tier3.unlink()
    home_tier3.mkdir()
    stray_file = home_tier3 / "sprint-status.yaml"
    stray_file.write_text("status: in-progress\n", encoding="utf-8")

    second_exit = main(["init", slug])
    assert second_exit != 0
    out = capsys.readouterr().out
    assert "MRS-INIT-005" in out
    assert str(home_tier3) in out
    assert "tier3_backlink: failed" in out

    # left untouched: no data lost, nothing replaced
    assert home_tier3.is_dir()
    assert not home_tier3.is_symlink()
    assert stray_file.read_text(encoding="utf-8") == "status: in-progress\n"


@pytest.mark.slow
def test_homes_end_to_end_two_clean_worktrees_then_a_real_desync(tmp_path, monkeypatch, capsys):
    """Story 1.6: real ``git worktree list`` auto-discovery against two
    real ``marshal init``-provisioned worktrees, then a hand-edited marker
    (exactly the kind of external tampering ``marshal homes`` exists to
    catch) really trips ``MRS-HOMES-001`` on a second real invocation."""
    slug_one = "acme"
    repo = _build_repo(tmp_path, slug_one)
    slug_two = "beta"
    beta_dir = repo / "_bmad-output" / "projects" / slug_two / "planning-artifacts"
    beta_dir.mkdir(parents=True)
    (beta_dir / ".gitkeep").write_text("", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "seed second project")

    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug_one]) == 0
    capsys.readouterr()
    assert main(["init", slug_two]) == 0
    capsys.readouterr()

    exit_code = main(["homes", "--format", "json"])
    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["status"] == "ok"
    homes_by_slug = {row["slug"]: row for row in payload["data"]["homes"]}
    assert set(homes_by_slug) == {slug_one, slug_two}
    for row in homes_by_slug.values():
        assert row["desynced"] is False
        assert row["active_project"] == row["slug"]
    assert payload["data"]["main_checkout"]["desynced"] is False
    assert payload["findings"] == []

    # Real external tampering: hand-edit acme's own marker to name a
    # different project while its symlink/branch stay put.
    acme_marker = loop_home_root / slug_one / "_bmad" / "custom" / ".active-project"
    acme_marker.write_text(f"{slug_two}\n", encoding="utf-8")

    second_exit = main(["homes", "--format", "json"])
    assert second_exit != 0
    second_payload = json.loads(capsys.readouterr().out)
    codes = {finding["code"] for finding in second_payload["findings"]}
    assert "MRS-HOMES-001" in codes
    acme_row = next(row for row in second_payload["data"]["homes"] if row["slug"] == slug_one)
    assert acme_row["desynced"] is True
    beta_row = next(row for row in second_payload["data"]["homes"] if row["slug"] == slug_two)
    assert beta_row["desynced"] is False  # unaffected by acme's own tampering


def _seed_bmad_config_and_sprint_status(project: Path) -> None:
    """A real ``_bmad/bmm/config.yaml`` + a real, valid ``sprint-status.yaml``
    at the path it resolves to: the TOP-LEVEL
    ``_bmad-output/implementation-artifacts``. Since Story 136.8
    ``marshal init`` makes that path a link to the project's Tier-3 store,
    so in a provisioned home the ``mkdir`` below is a no-op and the feed
    lands in that store, where ``bmad_loop.bmadconfig.load_paths``/
    ``sprintstatus.load`` find it through the link."""
    bmad_dir = project / "_bmad" / "bmm"
    bmad_dir.mkdir(parents=True, exist_ok=True)
    (bmad_dir / "config.yaml").write_text(
        "implementation_artifacts: '{project-root}/_bmad-output/implementation-artifacts'\n"
        "planning_artifacts: '{project-root}/_bmad-output/planning-artifacts'\n",
        encoding="utf-8",
    )
    feed_dir = project / "_bmad-output" / "implementation-artifacts"
    feed_dir.mkdir(parents=True, exist_ok=True)
    (feed_dir / "sprint-status.yaml").write_text("development_status: {}\n", encoding="utf-8")


def _findings_besides_the_parked_homes(out: str) -> list[str]:
    """The finding lines of a preflight's text other than ``MRS-SPIN-019``, which every preflight reports while the
    loop homes are parked (Story 139.7; DW-marshal-139-21-2)."""
    lines = out.splitlines()
    if "findings:" not in lines:
        return []
    found = [line.strip() for line in lines[lines.index("findings:") + 1 :] if line.startswith("  ")]
    parked = "MRS-SPIN-019 [warn] the loop homes are parked"
    return [line for line in found if not (status_core.LOOP_HOMES_PARKED and line.startswith(parked))]


@pytest.mark.slow
def test_preflight_end_to_end_converges_seeds_and_acknowledges(tmp_path, monkeypatch, capsys):
    """Story 1.7: a real end-to-end ``marshal preflight`` pass -- the real
    ``bmad-loop --version`` subprocess call, the real installed
    ``bmad_loop.adapters.profile``/``multiplexer``/``bmadconfig``/
    ``sprintstatus`` reads, a real ``shutil.copy2`` seed-file copy, and a
    real machine-scoped acknowledgement file -- proving what
    ``tests/unit/test_init.py``'s ``FakeHarness`` cannot: the REAL adapters
    wired together converge to exit 0 and stay well under NFR-14's 10s
    budget."""
    import time

    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    loop_home_root = tmp_path / "loop-homes"
    state_home = tmp_path / "state-home"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.setenv("MARSHAL_STATE_HOME", str(state_home))
    monkeypatch.chdir(repo)

    # A real seed-file SOURCE in the main checkout, so the copy step really
    # copies real bytes (never a symlink) rather than skip.
    (repo / ".mcp.json").write_text('{"mcpServers": {}}', encoding="utf-8")

    assert main(["init", slug]) == 0
    capsys.readouterr()

    home = loop_home_root / slug
    _seed_bmad_config_and_sprint_status(home)
    # Story 6.3's own MRS-ADP-003 (projection conformance, now an
    # unconditional `run_preflight` step) expects the canonical skill tree
    # to exist in the home -- a real git-worktree-provisioned loop home
    # gets `.agents/skills` (the canonical tree since Story 139.21) for free
    # (it's tracked repo content), but this fixture's own synthetic home is
    # not a real worktree checkout. An empty directory is sufficient: the
    # check only probes `is_dir()`.
    (home / ".agents" / "skills").mkdir(parents=True, exist_ok=True)

    started = time.perf_counter()
    first_exit = main(["preflight", slug, "--acknowledge", "claude"])
    elapsed = time.perf_counter() - started
    first_out = capsys.readouterr().out
    assert first_exit == 0, first_out
    assert elapsed < 10.0, f"preflight took {elapsed:.2f}s, over NFR-14's 10s budget"
    assert _findings_besides_the_parked_homes(first_out) == [], first_out
    # The installed harness's own version, never a literal: the literal this
    # line carried (0.11.0) went stale when the environment moved to 0.12.0.
    assert f"harness_version: {importlib.metadata.version('bmad-loop')}" in first_out
    assert "adapter: name='claude' binary_present=True" in first_out
    # While the loop homes are parked the feed is reported parked, never resolved (Story 139.7).
    feed_line = f"story_feed: parked ({status_core.PARKED_CODE})" if status_core.LOOP_HOMES_PARKED else None
    assert (feed_line in first_out.splitlines()) if feed_line else ("story_feed: resolvable=True" in first_out)
    assert "main_checked_out_once: True" in first_out
    assert "first_run_acknowledged: True" in first_out

    # the seed file really landed as real bytes, never a symlink
    seeded = home / ".mcp.json"
    assert seeded.is_file()
    assert not seeded.is_symlink()
    assert seeded.read_text(encoding="utf-8") == '{"mcpServers": {}}'

    # the acknowledgement really persists across a SECOND invocation with no
    # --acknowledge flag, and the now-present seed file is reported skipped
    second_exit = main(["preflight", slug])
    second_out = capsys.readouterr().out
    assert second_exit == 0, second_out
    assert _findings_besides_the_parked_homes(second_out) == [], second_out
    assert "first_run_acknowledged: True" in second_out
    assert "  .mcp.json: skipped" in second_out


@pytest.mark.slow
def test_preflight_refuses_an_unprovisioned_loop_home(tmp_path, monkeypatch, capsys):
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.setenv("MARSHAL_STATE_HOME", str(tmp_path / "state-home"))
    monkeypatch.chdir(repo)
    # deliberately no `marshal init` call first

    exit_code = main(["preflight", slug])
    out = capsys.readouterr().out
    assert exit_code != 0
    assert "MRS-PREFLIGHT-009" in out
    assert "marshal init" in out


def _packaged_model_ignores_template_path() -> Path:
    store_mod = Path(seed_state_store.__file__).resolve()
    return store_mod.parents[1] / "templates" / "files" / "model-ignores.gitignore.j2"


def _model_ignores_template_body(*, include_root_mcp_json_rule: bool = True) -> str:
    body = _packaged_model_ignores_template_path().read_text(encoding="utf-8")
    if not include_root_mcp_json_rule:
        body = body.replace("/.mcp.json\n", "")
    return body


def _seed_model_ignores_gitignore(repo: Path, *, include_root_mcp_json_rule: bool = True) -> None:
    """Story 104.1: the home's checkout must carry the packaged ``model-ignores`` body."""
    region_body = _model_ignores_template_body(include_root_mcp_json_rule=include_root_mcp_json_rule)
    gitignore = (
        "# marshal-seed:begin region=model-ignores model-version=1.0.0 sha=00000000\n"
        f"{region_body}"
        "# marshal-seed:end region=model-ignores\n"
    )
    (repo / ".gitignore").write_text(gitignore, encoding="utf-8")
    _git(repo, "add", ".gitignore")
    _git(repo, "commit", "-m", "seed model-ignores gitignore")


def _seed_mcp_servers_policy(repo: Path, slug: str) -> None:
    policy_dir = repo / "_bmad-output" / "projects" / slug / "planning-artifacts"
    (policy_dir / "marshal-policy.toml").write_text(
        '[mcp_servers.test]\ncommand = "true"\nargs = []\n',
        encoding="utf-8",
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "declare mcp server")


def _seed_real_gitignore(repo: Path) -> None:
    """Commits the SAME ``.gitignore`` patterns this repo's own root
    ``.gitignore`` carries for a loop home's ``_bmad/custom/.active-project``
    marker and its ``_bmad-output/planning-artifacts`` and (Story 136.8)
    ``_bmad-output/implementation-artifacts`` symlinks -- without this, a
    freshly ``marshal init``-provisioned worktree in a throwaway test repo
    (which starts with no ``.gitignore`` at all) would report those
    ``run_init``-written paths as untracked, making ``has_uncommitted_changes``
    report every fresh home dirty regardless of any REAL uncommitted work."""
    (repo / ".gitignore").write_text(
        "_bmad/custom/.active-project\n"
        "_bmad-output/planning-artifacts\n"
        "_bmad-output/implementation-artifacts\n"
        "_bmad-output/projects/*/implementation-artifacts/\n"
        "_bmad-output/projects/*/implementation-artifacts\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".gitignore")
    _git(repo, "commit", "-m", "seed gitignore")


def test_init_rendered_root_mcp_json_leaves_home_clean(tmp_path, monkeypatch, capsys):
    """Story 104.1 AC3: ``marshal init``'s ``.mcp.json`` render must not trip
    ``has_uncommitted_changes`` when the checkout carries ``/.mcp.json`` in
    ``model-ignores``."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_model_ignores_gitignore(repo)
    _seed_mcp_servers_policy(repo, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(marshal_config, "repo_root", lambda: repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    assert (home / ".mcp.json").is_file()

    vcs = GitVcs()
    assert vcs.has_uncommitted_changes(home) is False
    assert _git(home, "status", "--porcelain").stdout.strip() == ""


def test_nested_mcp_json_is_not_hidden_by_root_anchor(tmp_path, monkeypatch, capsys):
    """Story 104.1 AC4: ``/.mcp.json`` ignores only the repository root."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    nested = repo / "pkg"
    nested.mkdir()
    (nested / ".gitkeep").write_text("", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-m", "tracked subdir")
    _seed_model_ignores_gitignore(repo)
    _seed_mcp_servers_policy(repo, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(marshal_config, "repo_root", lambda: repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    nested_mcp = home / "pkg" / ".mcp.json"
    nested_mcp.parent.mkdir(parents=True, exist_ok=True)
    nested_mcp.write_text('{"mcpServers": {}}', encoding="utf-8")

    check = subprocess.run(
        ["git", "-C", str(home), "check-ignore", str(nested_mcp.relative_to(home))],
        capture_output=True,
        text=True,
    )
    assert check.returncode == 1
    status = _git(home, "status", "--porcelain").stdout
    assert "pkg/.mcp.json" in status.replace("\\", "/")


def test_init_rendered_root_mcp_json_without_ignore_rule_is_dirty(tmp_path, monkeypatch, capsys):
    """Story 104.1 AC5: without ``/.mcp.json`` in the template-built ignore file,
    the home reports dirty after init renders the file."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_model_ignores_gitignore(repo, include_root_mcp_json_rule=False)
    _seed_mcp_servers_policy(repo, slug)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(marshal_config, "repo_root", lambda: repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    assert (home / ".mcp.json").is_file()
    vcs = GitVcs()
    assert vcs.has_uncommitted_changes(home) is True
    assert ".mcp.json" in _git(home, "status", "--porcelain").stdout


@pytest.mark.slow
def test_teardown_end_to_end_removes_a_clean_merged_home(tmp_path, monkeypatch, capsys):
    """Story 1.8 AC: a provisioned, clean loop home's worktree AND branch
    are really removed, and a real ``git worktree list`` is clean
    afterward. A second real invocation reports ``already_removed`` with no
    error (the spec's own literal Verification instruction)."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_real_gitignore(repo)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    assert home.is_dir()

    exit_code = main(["teardown", slug])
    out = capsys.readouterr().out
    assert exit_code == 0, out
    assert "removed: True" in out
    assert not home.exists()

    worktrees = _git(repo, "worktree", "list", "--porcelain").stdout
    assert str(home) not in worktrees
    branches = _git(repo, "branch", "--list", f"loop/{slug}").stdout
    assert branches.strip() == ""

    second_exit = main(["teardown", slug])
    second_out = capsys.readouterr().out
    assert second_exit == 0, second_out
    assert "already_removed: True" in second_out
    assert "findings:" not in second_out


@pytest.mark.slow
def test_teardown_end_to_end_refuses_dirty_then_force_removes(tmp_path, monkeypatch, capsys):
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_real_gitignore(repo)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    (home / "uncommitted.txt").write_text("real uncommitted work\n", encoding="utf-8")

    refused_exit = main(["teardown", slug])
    refused_out = capsys.readouterr().out
    assert refused_exit != 0
    assert "MRS-TEARDOWN-003" in refused_out
    assert "uncommitted changes" in refused_out
    assert home.is_dir()  # nothing removed

    forced_exit = main(["teardown", slug, "--force"])
    forced_out = capsys.readouterr().out
    assert forced_exit == 0, forced_out
    assert "forced: True" in forced_out
    assert not home.exists()


@pytest.mark.slow
def test_teardown_end_to_end_recognizes_a_real_squash_merge(tmp_path, monkeypatch, capsys):
    """The story's own headline scenario, live-verified during planning and
    now pinned as a regression test: a branch landed via THIS REPO's own
    single-parent squash-merge convention removes cleanly with NO --force,
    even though real bare ancestry (``git merge-base --is-ancestor``) would
    report it as unmerged."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_real_gitignore(repo)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug

    (home / "FEATURE.md").write_text("real feature work\n", encoding="utf-8")
    _git(home, "add", "FEATURE.md")
    _git(home, "commit", "-m", "feature work")

    # This repo's own landing convention: `git merge --squash` + a normal
    # commit -- a SINGLE-parent commit on main, never an ancestry-visible
    # merge.
    _git(repo, "merge", "--squash", f"loop/{slug}")
    _git(repo, "commit", "-m", f"Merge loop/{slug} into main")
    squash_commit = _git(repo, "cat-file", "-p", "HEAD").stdout
    assert squash_commit.count("\nparent ") + (1 if squash_commit.startswith("parent ") else 0) == 1

    ancestry = subprocess.run(
        ["git", "-C", str(repo), "merge-base", "--is-ancestor", f"loop/{slug}", "main"],
        capture_output=True,
    )
    assert ancestry.returncode != 0  # confirms bare ancestry WOULD misreport this

    exit_code = main(["teardown", slug])
    out = capsys.readouterr().out
    assert exit_code == 0, out
    assert "removed: True" in out
    assert "forced" not in out  # no --force needed or given
    assert not home.exists()
    assert _git(repo, "branch", "--list", f"loop/{slug}").stdout.strip() == ""


def _seed_nested_worktree(repo: Path, home: Path, name: str, *, dirty: bool) -> Path:
    """Register a REAL worktree inside ``home`` at bmad-loop's own layout
    (``<home>/.bmad-loop/runs/<run>/worktrees/<story>``), on its own
    ``bmad-loop/<name>`` branch; ``dirty`` leaves an uncommitted file in it.
    ``.bmad-loop/`` is gitignored in the home, as in the real fleet, so the
    home's own ``git status`` never sees it."""
    nested = home / ".bmad-loop" / "runs" / "20260930-120000-abcd" / "worktrees" / name
    nested.parent.mkdir(parents=True, exist_ok=True)
    _git(repo, "worktree", "add", "-b", f"bmad-loop/{name}", str(nested), "main")
    if dirty:
        (nested / "uncommitted-story-work.txt").write_text("real uncommitted work\n", encoding="utf-8")
    return nested


def _seed_bmad_loop_ignore(repo: Path) -> None:
    gitignore = repo / ".gitignore"
    gitignore.write_text(gitignore.read_text(encoding="utf-8") + ".bmad-loop/\n", encoding="utf-8")
    _git(repo, "add", ".gitignore")
    _git(repo, "commit", "-m", "ignore bmad-loop run state")


@pytest.mark.slow
def test_teardown_end_to_end_refuses_a_dirty_nested_worktree_then_force_removes_and_prunes(
    tmp_path, monkeypatch, capsys
):
    """DW-1-8-5 (Story 82.8), live-verified shape: an unforced ``git worktree
    remove <home>`` over a nested registered worktree succeeds, deletes its
    uncommitted file and leaves a prunable orphan. Teardown must refuse
    first, naming it, and --force must leave no prunable entry behind."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_real_gitignore(repo)
    _seed_bmad_loop_ignore(repo)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    nested = _seed_nested_worktree(repo, home, "2-1-story", dirty=True)
    # The home itself is clean: only the nested worktree holds uncommitted work.
    assert _git(home, "status", "--porcelain").stdout.strip() == ""

    refused_exit = main(["teardown", slug])
    refused_out = capsys.readouterr().out
    assert refused_exit != 0
    assert "MRS-TEARDOWN-003" in refused_out
    assert str(nested.resolve()) in refused_out
    assert (nested / "uncommitted-story-work.txt").is_file()  # nothing removed
    assert home.is_dir()
    assert _git(repo, "branch", "--list", f"loop/{slug}").stdout.strip() != ""

    forced_exit = main(["teardown", slug, "--force"])
    forced_out = capsys.readouterr().out
    assert forced_exit == 0, forced_out
    assert "forced: True" in forced_out
    assert not home.exists()
    worktrees = _git(repo, "worktree", "list", "--porcelain").stdout
    assert "prunable" not in worktrees
    assert str(home) not in worktrees


@pytest.mark.slow
def test_teardown_end_to_end_with_only_clean_nested_worktrees_removes_and_leaves_no_prunable_entry(
    tmp_path, monkeypatch, capsys
):
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_real_gitignore(repo)
    _seed_bmad_loop_ignore(repo)
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    capsys.readouterr()
    home = loop_home_root / slug
    _seed_nested_worktree(repo, home, "2-1-story", dirty=False)
    _seed_nested_worktree(repo, home, "2-2-story", dirty=False)
    assert _git(repo, "worktree", "list", "--porcelain").stdout.count("worktree ") == 4

    exit_code = main(["teardown", slug])
    out = capsys.readouterr().out
    assert exit_code == 0, out
    assert "removed: True" in out
    assert "forced" not in out  # a clean nested worktree needs no --force
    assert not home.exists()

    worktrees = _git(repo, "worktree", "list", "--porcelain").stdout
    assert "prunable" not in worktrees
    assert str(home) not in worktrees
    assert worktrees.count("worktree ") == 1  # only the main checkout remains
    assert _git(repo, "branch", "--list", f"loop/{slug}").stdout.strip() == ""
    # Committed nested work survives as its branch ref, as the ledger row notes.
    assert _git(repo, "branch", "--list", "bmad-loop/2-1-story").stdout.strip() != ""


@pytest.mark.slow
def test_add_worktree_mints_a_dispatch_branch_from_main(tmp_path: Path) -> None:
    repo = _build_repo(tmp_path, "pyforge-marshal")
    vcs = GitVcs()
    destination = tmp_path / "dispatch-home"
    branch = "dispatch/pyforge-marshal/134.2"
    vcs.add_worktree(repo, destination, branch, base="main")
    assert vcs.branch_exists(repo, branch)
    head = _git(repo, "rev-parse", "HEAD").stdout.strip()
    assert vcs.merge_base(repo, branch, "main") == head


def _seed_pre_move_skills(repo: Path) -> None:
    """The tree before steward Story 164.9: three real skills under ``.claude/skills`` -- ``a``, ``b`` and
    ``pyforge-x``, a station skill whose ``SKILL.md`` sits below a versioned directory ``active`` names -- and scribe
    Story 43.3's tracked links ``.agents/skills/a`` and ``.agents/skills/pyforge-x`` under the ignored ``/.agents/``."""
    skills = repo / ".claude" / "skills"
    for name in ("a", "b"):
        (skills / name).mkdir(parents=True)
        (skills / name / "SKILL.md").write_text(f"---\nname: {name}\ndescription: d\n---\n", encoding="utf-8")
    versioned = skills / "pyforge-x" / "0.1.0" / "pyforge-x"
    versioned.mkdir(parents=True)
    (versioned / "SKILL.md").write_text("---\nname: pyforge-x\ndescription: d\n---\n", encoding="utf-8")
    (skills / "pyforge-x" / "active").symlink_to(Path("0.1.0"))
    links = repo / ".agents" / "skills"
    links.mkdir(parents=True)
    (links / "a").symlink_to(Path("../../.claude/skills/a"))
    (links / "pyforge-x").symlink_to(Path("../../.claude/skills/pyforge-x/active/pyforge-x"))
    # The repository's own ignore lines for what `marshal init` writes (as `_seed_real_gitignore`), and for the
    # projected tree and the projection manifest, as they stood before the move.
    (repo / ".gitignore").write_text(_IGNORE_BEFORE_THE_MOVE, encoding="utf-8")


_IGNORE_BEFORE_THE_MOVE = (
    "_bmad/custom/.active-project\n"
    "_bmad-output/planning-artifacts\n"
    "_bmad-output/implementation-artifacts\n"
    "_bmad-output/projects/*/implementation-artifacts/\n"
    "_bmad-output/projects/*/implementation-artifacts\n"
    "/.agents/\n"
    "/.bmad-loop/\n"
)


def _commit_the_move(repo: Path) -> None:
    """Steward Story 164.9's move, as ``scripts/skill_tree_move.py`` makes it: every skill becomes a real folder under
    ``.agents/skills/``, ``.claude/skills/`` holds one relative link for each, and the real tree is no longer
    ignored."""
    _git(repo, "rm", "-q", "--cached", ".agents/skills/a", ".agents/skills/pyforge-x")
    for name in ("a", "pyforge-x"):
        (repo / ".agents" / "skills" / name).unlink()
    for name in ("a", "b", "pyforge-x"):
        _git(repo, "mv", f".claude/skills/{name}", f".agents/skills/{name}")
        (repo / ".claude" / "skills" / name).symlink_to(Path(f"../../.agents/skills/{name}"))
    (repo / ".gitignore").write_text(
        _IGNORE_BEFORE_THE_MOVE.replace("/.agents/\n", "/.agents/*\n!/.agents/skills/\n"), encoding="utf-8"
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "move every skill under .agents/skills and link the harness folder")


def _skill_tree_state(home: Path) -> dict[str, str]:
    """Every entry below the two skill trees: a link as its target, a file as its bytes, a folder as itself."""
    state: dict[str, str] = {}
    for tree in (home / ".agents" / "skills", home / ".claude" / "skills"):
        for path in sorted(tree.rglob("*")):
            rel = path.relative_to(home).as_posix()
            if path.is_symlink():
                state[rel] = f"link -> {path.readlink()}"
            elif path.is_dir():
                state[rel] = "dir"
            else:
                state[rel] = path.read_text(encoding="utf-8")
    return state


@pytest.mark.slow
def test_a_home_parked_before_the_move_fast_forwards_and_sync_writes_nothing(tmp_path, monkeypatch, capsys):
    """Story 139.21 (MARSHL-CAP-6 amended 2026-12-07), on real git: a home parked before the move holds the derived
    link ``.agents/skills/b`` that sync made and the record of it. It fast-forwards past the move's commit (git
    replaces the ignored derived link with the tracked folder), its ``git status --porcelain`` is empty, and the next
    ``adapters sync`` reports both trees tracked, changes no entry of either, removes no tracked link and leaves the
    home clean; conform finds no drift; a second sync writes not even the manifest."""
    slug = "acme"
    repo = _build_repo(tmp_path, slug)
    _seed_pre_move_skills(repo)
    _git(repo, "add", "-A")
    _git(repo, "add", "-f", ".agents/skills/a", ".agents/skills/pyforge-x")
    _git(repo, "commit", "-q", "-m", "skills before the move")
    loop_home_root = tmp_path / "loop-homes"
    monkeypatch.setenv("BMAD_LOOP_HOME_ROOT", str(loop_home_root))
    monkeypatch.chdir(repo)

    assert main(["init", slug]) == 0
    home = loop_home_root / slug
    # Parked before the move: sync had completed the per-skill tree with `b` and recorded it.
    (home / ".agents" / "skills" / "b").symlink_to(Path("../../.claude/skills/b"))
    manifest = home / ".bmad-loop" / "skill-projection.json"
    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(
        json.dumps(
            {"canonical": ".claude/skills", "projected": {".agents/skills": {"layout": "per-skill", "links": ["b"]}}}
        ),
        encoding="utf-8",
    )
    assert _git(home, "status", "--porcelain").stdout == ""
    capsys.readouterr()

    _commit_the_move(repo)
    _git(home, "merge", "--ff-only", "main")
    assert _git(home, "status", "--porcelain").stdout == ""
    assert not (home / ".agents" / "skills" / "b").is_symlink()  # the tracked folder replaced the derived link
    tracked_before = _git(home, "ls-files", ".agents/skills", ".claude/skills").stdout
    state_before = _skill_tree_state(home)

    assert main(["adapters", "sync", slug, "--format", "json"]) == 0
    sync = json.loads(capsys.readouterr().out)
    assert sync["findings"] == []
    assert {p["tree"]: p["action"] for p in sync["data"]["projections"]} == {
        ".agents/skills": "tracked",
        ".claude/skills": "tracked",
    }
    assert _skill_tree_state(home) == state_before
    assert _git(home, "ls-files", ".agents/skills", ".claude/skills").stdout == tracked_before
    assert _git(home, "status", "--porcelain").stdout == ""
    assert json.loads(manifest.read_text(encoding="utf-8")) == {"canonical": ".agents/skills", "projected": {}}

    assert main(["adapters", "conform", slug, "--format", "json"]) == 0
    conform = json.loads(capsys.readouterr().out)
    assert "MRS-CONFORM-001" not in {finding["code"] for finding in conform["findings"]}

    written = manifest.stat().st_mtime_ns
    assert main(["adapters", "sync", slug, "--format", "json"]) == 0
    capsys.readouterr()
    assert manifest.stat().st_mtime_ns == written
    assert _skill_tree_state(home) == state_before
