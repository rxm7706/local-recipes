"""Story 14.10, restated on v7 by Story 165.1: the next-release rehearsal.

It moves a throwaway worktree's BMAD-METHOD rows to a prerelease tag in the invocation shape the release-cadence
runbook documents (``NEXT_REHEARSAL_ARGV``, which ``tests/meta/test_release_cadence_runbook.py`` holds to that
runbook token for token): the pre-flight and the add form of the apply together, with ``node`` on no PATH but the
Guild environment's, which the Skills CLI's PATH gains, and Skill Forge laid from its conda package.
It proves CAP-37's rehearsal, with CAP-14 and CAP-15 as amended.
It is report-only fixture proof, never live proof: every program the apply runs is ``upgrade_testkit.FakeTools``,
and ``tmp_path`` stands in for the throwaway worktree.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path

import pytest
from upgrade_testkit import FakeTools, git, isolate_git, target_tree, v7_repo, write

from pyforge.steward import upgrade
from pyforge.steward.cli import build_parser

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

# Verbatim argv shape for the Story 46.10 cross-check against release-cadence.md.
# Placeholders stand in for paths resolved at runtime in a live rehearsal.
NEXT_REHEARSAL_ARGV = [
    "upgrade",
    "bmad-core",
    "--target",
    "v7.3.0-next.0",
    "--apply",
    "--repo-root",
    "<throwaway-worktree>",
    "--target-tree",
    "<checkout-of-the-next-tag>",
    "--branch",
    "rehearsal/next",
]

_SKF_SOURCE = ".pixi/envs/pyforge-guild/lib/node_modules/bmad-module-skill-forge/src"


@pytest.fixture(autouse=True)
def _isolated_git(monkeypatch: pytest.MonkeyPatch) -> None:
    isolate_git(monkeypatch)


def test_next_rehearsal_moves_a_throwaway_worktree_report_only(tmp_path: Path, monkeypatch) -> None:
    repo = v7_repo(tmp_path / "throwaway-worktree")
    write(
        repo,
        {
            "docs/governance/estate-skills.toml": 'schema = 1\n\n[groups]\nestate = ["skf-alpha"]\n',
            f"{_SKF_SOURCE}/skf-alpha/SKILL.md": "# skf-alpha, the locked release\n",
        },
    )
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "Skill Forge in the estate list")
    target = target_tree(tmp_path / "next-tag")
    argv = [
        {"<throwaway-worktree>": str(repo), "<checkout-of-the-next-tag>": str(target)}.get(token, token)
        for token in NEXT_REHEARSAL_ARGV
    ]
    ns = build_parser().parse_args(argv)
    git_only = tmp_path / "git-only-bin"  # PATH keeps git and loses node
    git_only.mkdir()
    real_git = shutil.which("git")
    assert real_git is not None
    (git_only / "git").symlink_to(real_git)
    monkeypatch.setenv("PATH", str(git_only))
    fake = FakeTools(repo, target=target, setup_moves={"bmad-beta": "bmad-gamma"})

    preflight = upgrade.build_preflight_report(repo=Path(ns.repo_root), target_ref=ns.target, target_tree=target)
    report = upgrade.apply_bmad_core_upgrade(
        repo=Path(ns.repo_root),
        target_ref=ns.target,
        target_tree=Path(ns.target_tree),
        branch=ns.branch,
        runner=fake,
        skills_cli=Path("/fake/cli.mjs"),
    )

    assert (ns.apply, ns.target) == (True, "v7.3.0-next.0")
    assert [item.name for item in preflight.retired] == ["bmad-beta", "bmad-old"]
    assert report.ok, upgrade.format_apply(report, as_json=False)
    assert git(repo, "rev-parse", "--abbrev-ref", "HEAD").strip() == "rehearsal/next"
    cli_env = fake.calls[0][1]
    assert cli_env is not None
    assert cli_env["PATH"].split(os.pathsep)[-1] == str(repo / ".pixi/envs/pyforge-guild/bin")
    assert fake.argvs()[0][0] == "node"  # not on the stripped PATH: the Guild bin on the CLI's PATH finds it
    assert report.skf_laid == ("skf-alpha",)
    assert "verdict:  ok" in upgrade.format_apply(report, as_json=False)
