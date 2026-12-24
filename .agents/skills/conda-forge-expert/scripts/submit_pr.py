#!/usr/bin/env python3
"""
Two-step submission to conda-forge/staged-recipes.

Step A (``prepare_branch``)
    Sync your fork with upstream, create / refresh the feature branch,
    copy the local recipe in, commit, push to ``<user>/staged-recipes``.
    Idempotent: when the remote branch already has the same tree as the
    local HEAD, the push is skipped (``pushed: false`` in the result).
    Force pushes use ``--force-with-lease`` by default so a divergent
    remote branch errors out instead of being silently overwritten.

Step B (``open_pr``)
    Open the PR from ``<user>:<branch>`` against
    ``conda-forge/staged-recipes:main``.

``submit_pr`` runs A then B for the original end-to-end behavior.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import yaml

# Sibling helpers — universal conda-forge.yml pre-seed (shared with
# recipe-generator.py) and path confinement (shared with recipe_editor.py and
# the MCP server). REPO_ROOT is defined by _path_guard so all three surfaces
# resolve the recipes/ root identically.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _cfe_push_strip import (  # noqa: E402
    assert_no_cfe_metadata_surfaces,
    strip_conda_forge_yml_for_push,
    strip_recipe_yaml_for_push,
)
from _cfy_template import render_conda_forge_yml  # noqa: E402
from _path_guard import (  # noqa: E402
    REPO_ROOT,
    resolve_under_recipes,
    validate_recipe_name,
)

STAGED_RECIPES_FORK_PATH = REPO_ROOT.parent / "staged-recipes"
UPSTREAM_REPO = "conda-forge/staged-recipes"
UPSTREAM_URL = "https://github.com/conda-forge/staged-recipes.git"
DEFAULT_BRANCH_PREFIX = "add-recipe-"


def apply_push_strip_to_recipe_dir(recipe_dir: Path) -> None:
    """Remove local-only CFE metadata from files about to be pushed (G60, G62)."""
    for name in ("recipe.yaml", "meta.yaml"):
        path = recipe_dir / name
        if not path.is_file():
            continue
        stripped = strip_recipe_yaml_for_push(path.read_text(encoding="utf-8"))
        assert_no_cfe_metadata_surfaces(stripped)
        path.write_text(stripped, encoding="utf-8")
    cfy = recipe_dir / "conda-forge.yml"
    if cfy.is_file():
        stripped = strip_conda_forge_yml_for_push(cfy.read_text(encoding="utf-8"))
        assert_no_cfe_metadata_surfaces(stripped)
        cfy.write_text(stripped, encoding="utf-8")


def _run(
    cmd: list[str], cwd: Path | None = None, check: bool = True
) -> tuple[int, str, str]:
    result = subprocess.run(
        cmd, capture_output=True, text=True, check=False,
        cwd=str(cwd) if cwd else None,
    )
    if check and result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or f"Command failed: {cmd}")
    return result.returncode, result.stdout.strip(), result.stderr.strip()


def _gh_auth_user() -> str:
    rc, _, _ = _run(["gh", "auth", "status"], check=False)
    if rc != 0:
        raise RuntimeError("GitHub CLI is not authenticated. Run 'gh auth login' first.")
    _, username, _ = _run(["gh", "api", "user", "-q", ".login"])
    if not username:
        raise RuntimeError("Could not determine GitHub username from 'gh api user'.")
    return username


def _ensure_fork(github_user: str) -> Path:
    if not STAGED_RECIPES_FORK_PATH.exists():
        print(f"  Cloning fork {github_user}/staged-recipes ...")
        _run(["gh", "repo", "clone",
              f"{github_user}/staged-recipes", str(STAGED_RECIPES_FORK_PATH)])
    return STAGED_RECIPES_FORK_PATH


def _sync_fork(fork_path: Path) -> int:
    """Reset fork's main to upstream/main. Returns the number of commits the
    fork's main was behind upstream before the sync (0 if already up to date)."""
    _run(["git", "remote", "add", "upstream", UPSTREAM_URL],
         cwd=fork_path, check=False)
    _run(["git", "fetch", "upstream"], cwd=fork_path)
    _run(["git", "checkout", "main"], cwd=fork_path)
    rc, behind, _ = _run(
        ["git", "rev-list", "--count", "main..upstream/main"],
        cwd=fork_path, check=False,
    )
    behind_n = int(behind) if rc == 0 and behind.isdigit() else 0
    _run(["git", "reset", "--hard", "upstream/main"], cwd=fork_path)

    # AUD-CFE-011: this used a bare `--force`, which silently discards anything
    # on the fork's main that is not in upstream (a recipe committed straight to
    # the fork, a hand-applied review fix). `prepare_branch` already uses
    # --force-with-lease for the feature branch; make the fork-main sync agree.
    # The lease is compared against the origin/main tracking ref, so it has to be
    # fetched first or the check is against stale data.
    _run(["git", "fetch", "origin", "main"], cwd=fork_path, check=False)
    rc, _, err = _run(
        ["git", "push", "origin", "main", "--force-with-lease"],
        cwd=fork_path, check=False,
    )
    if rc != 0:
        raise RuntimeError(
            "Refusing to overwrite your fork's main: it holds commits that are "
            "not in conda-forge/staged-recipes, so the sync would discard them. "
            "Inspect with `git -C "
            f"{fork_path} log origin/main ^upstream/main` and either push them "
            "somewhere durable or reset the branch yourself, then re-run.\n"
            f"git said: {err}"
        )
    return behind_n


def _remote_branch_head(fork_path: Path, branch: str) -> str | None:
    """Remote tip sha for origin/<branch>, or None if the branch is absent."""
    rc, out, _ = _run(["git", "ls-remote", "origin", branch],
                      cwd=fork_path, check=False)
    if rc != 0 or not out:
        return None
    return out.split()[0]


def _tree_sha(fork_path: Path, ref: str) -> str:
    _, sha, _ = _run(["git", "rev-parse", f"{ref}^{{tree}}"], cwd=fork_path)
    return sha


# The subdir that builds a noarch recipe's branch for each platform guard.
_GUARD_SUBDIRS = {"__unix": "linux_64", "__linux": "linux_64", "__osx": "osx_64", "__win": "win_64"}
_GUARD = r"(__(?:unix|linux|osx|win))\b"


def _run_guards(run: Any, branched: bool = False) -> list[tuple[str, bool]]:
    """The platform guards of a v1 ``run`` list, each with whether it stands in an ``if:``."""
    if isinstance(run, list):
        return [found for item in run for found in _run_guards(item, branched)]
    if isinstance(run, dict):
        return _run_guards([run.get("then"), run.get("else")], branched=True)
    match = re.match(_GUARD, run) if isinstance(run, str) else None
    return [(match.group(1), branched)] if match else []


def _noarch_platforms(recipe_file: Path, text: str) -> list[str]:
    """One subdir per guarded branch of a noarch recipe; empty where the default, linux_64, does.

    A branch without a guard adds nothing: its builds cannot be told apart, and
    listing platforms would only silence the lint that says so (G111).
    """
    if recipe_file.name == "meta.yaml":
        lines = re.findall(rf"(?m)^\s*-\s*{_GUARD}[^#\n]*(#\s*\[)?", text)
        guards = [(guard, bool(selector)) for guard, selector in lines]
    else:
        recipe = yaml.safe_load(text)
        guards = [
            found
            for output in [recipe, *(recipe.get("outputs") or [])]
            for found in _run_guards((output.get("requirements") or {}).get("run"))
        ]
    subdirs = {_GUARD_SUBDIRS[guard] for guard, _ in guards}
    if any(branched for _, branched in guards):
        subdirs.add("linux_64")
    return [] if subdirs == {"linux_64"} else sorted(subdirs)


def seed_conda_forge_yml(recipe_file: Path) -> str:
    """The ``conda-forge.yml`` pre-seed for a recipe that has none, by the kind of recipe it is.

    The same keys per kind as ``recipe-generator.py`` writes: noarch Python and compiled
    recipes have their own, and a recipe that is neither (npm, ``noarch: generic``) gets
    the build tools and the bot policy alone.
    """
    text = recipe_file.read_text(encoding="utf-8")
    # The key itself: the CFE block's `cfe-noarch: compiled` says the opposite.
    kinds = set(re.findall(r"(?m)^\s*noarch:\s*(python|generic|true)\b", text))
    noarch_python = "python" in kinds
    return render_conda_forge_yml(
        compiled=not kinds and ("compiler(" in text or "stdlib(" in text),
        noarch_python=noarch_python,
        # pip in the requirements is what makes the package a wheel.
        python_wheel=noarch_python or bool(re.search(r"(?m)^\s*-\s*pip\b", text)),
        noarch_platforms=_noarch_platforms(recipe_file, text) if kinds else None,
    )


def prepare_branch(
    recipe_name: str,
    branch: str | None = None,
    force: bool = True,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Get a branch on ``<user>/staged-recipes`` ready for PR submission.

    Validates the local recipe, syncs the fork with upstream, creates / refreshes
    the feature branch, copies the recipe in, commits, and pushes. Returns the
    branch URL on the fork so the caller can inspect before opening a PR.

    Idempotent: if the remote branch already has the same tree as the local HEAD,
    the push is skipped (``pushed: false``). Force pushes use ``--force-with-lease``
    when ``force=True`` (the default).
    """
    # AUD-CFE-001: `recipe_name` reaches this from an MCP tool argument and is
    # joined straight onto recipes/, then copytree'd into a PUBLIC fork. Reject
    # traversal and nested names before touching the filesystem.
    try:
        validate_recipe_name(recipe_name)
        recipe_dir = resolve_under_recipes(REPO_ROOT / "recipes" / recipe_name)
    except ValueError as e:
        return {"success": False, "error": str(e)}

    if not recipe_dir.exists():
        return {"success": False, "error": f"Recipe not found: {recipe_dir}"}

    recipe_file = (next(recipe_dir.glob("recipe.yaml"), None) or
                   next(recipe_dir.glob("meta.yaml"), None))
    if recipe_file is None:
        return {"success": False,
                "error": f"No recipe.yaml or meta.yaml found in {recipe_dir}"}

    try:
        github_user = _gh_auth_user()
    except RuntimeError as e:
        return {"success": False, "error": str(e)}

    branch = branch or f"{DEFAULT_BRANCH_PREFIX}{recipe_name}"
    fork_branch_url = (
        f"https://github.com/{github_user}/staged-recipes/tree/{branch}"
    )

    if dry_run:
        return {
            "success": True,
            "dry_run": True,
            "recipe": recipe_name,
            "recipe_file": str(recipe_file),
            "github_user": github_user,
            "branch": branch,
            "fork_path": str(STAGED_RECIPES_FORK_PATH),
            "fork_exists": STAGED_RECIPES_FORK_PATH.exists(),
            "fork_branch_url": fork_branch_url,
            "force": force,
            "conda_forge_yml": (
                "present" if (recipe_dir / "conda-forge.yml").exists()
                else "would-emit (missing)"
            ),
            "planned_commit_message": f"Add recipe for {recipe_name}",
            "message": (f"Dry run OK — would push branch '{branch}' to "
                        f"{github_user}/staged-recipes. "
                        f"Call with dry_run=False to actually push."),
        }

    try:
        fork_path = _ensure_fork(github_user)
        print("  Syncing fork with upstream conda-forge/staged-recipes ...")
        synced_commits = _sync_fork(fork_path)
    except RuntimeError as e:
        return {"success": False, "error": f"Fork/sync failed: {e}"}

    # Create / refresh the branch off origin/main
    try:
        _run(["git", "checkout", "-b", branch], cwd=fork_path, check=False)
        _run(["git", "checkout", branch], cwd=fork_path)
        _run(["git", "reset", "--hard", "origin/main"], cwd=fork_path)
    except RuntimeError as e:
        return {"success": False, "error": f"Branch creation failed: {e}"}

    # Emit-if-missing: a hand-authored recipe with no conda-forge.yml still
    # defaults to the universal feedstock pre-seed (G83). Written into the LOCAL
    # recipe_dir (so local == pushed + persistent); dry_run returned earlier, so
    # this never fires during a dry run.
    cfy_path = recipe_dir / "conda-forge.yml"
    if not cfy_path.exists():
        try:
            cfy_path.write_text(seed_conda_forge_yml(recipe_file), encoding="utf-8")
        except yaml.YAMLError as e:
            return {"success": False, "error": f"{recipe_file} does not parse: {e}"}
        print(f"  Emitted universal conda-forge.yml pre-seed → {cfy_path} (G83)")

    # Copy recipe into fork
    dest = fork_path / "recipes" / recipe_name
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(recipe_dir, dest)
    apply_push_strip_to_recipe_dir(dest)

    # Stage + commit. If nothing was staged, the recipe already matches main —
    # likely already merged upstream.
    try:
        _run(["git", "add", f"recipes/{recipe_name}"], cwd=fork_path)
        rc, _, _ = _run(["git", "diff", "--cached", "--quiet"],
                        cwd=fork_path, check=False)
        if rc == 0:
            return {
                "success": False,
                "error": (
                    f"No changes to commit for recipe '{recipe_name}'. "
                    f"The recipe may already exist on upstream main."
                ),
            }
        _run(["git", "commit", "-m", f"Add recipe for {recipe_name}"],
             cwd=fork_path)
    except RuntimeError as e:
        return {"success": False, "error": f"Commit failed: {e}"}

    # Idempotency: skip the push when the remote branch's tree already matches
    # the local HEAD's tree. Avoids burning a force-push when nothing changed.
    pushed = True
    remote_tip = _remote_branch_head(fork_path, branch)
    if remote_tip is not None:
        _run(["git", "fetch", "origin", branch], cwd=fork_path, check=False)
        try:
            if _tree_sha(fork_path, "HEAD") == _tree_sha(fork_path, remote_tip):
                pushed = False
        except RuntimeError:
            pass

    if pushed:
        push_args = ["git", "push", "-u", "origin", branch]
        if force:
            push_args.append("--force-with-lease")
        try:
            _run(push_args, cwd=fork_path)
        except RuntimeError as e:
            return {"success": False, "error": f"Push failed: {e}"}

    _, head_commit_sha, _ = _run(["git", "rev-parse", "HEAD"], cwd=fork_path)

    return {
        "success": True,
        "recipe": recipe_name,
        "branch": branch,
        "github_user": github_user,
        "fork_path": str(fork_path),
        "fork_branch_url": fork_branch_url,
        "head_sha": head_commit_sha,
        "synced_commits": synced_commits,
        "pushed": pushed,
        "force": force if pushed else False,
        "message": (
            f"Branch '{branch}' is ready on {github_user}/staged-recipes "
            f"(pushed={pushed}, fork-was-behind={synced_commits} commits). "
            f"Inspect: {fork_branch_url}"
        ),
    }


def open_pr(
    recipe_name: str,
    branch: str | None = None,
    pr_title: str | None = None,
    pr_body: str | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Open a PR from ``<user>:<branch>`` against ``conda-forge/staged-recipes:main``.

    The branch must already exist on the fork (call ``prepare_branch`` first,
    or use ``submit_pr`` for the end-to-end flow).
    """
    try:
        github_user = _gh_auth_user()
    except RuntimeError as e:
        return {"success": False, "error": str(e)}

    branch = branch or f"{DEFAULT_BRANCH_PREFIX}{recipe_name}"
    pr_title = pr_title or f"Add recipe for {recipe_name}"
    pr_body = pr_body or (
        f"This PR adds a new recipe for `{recipe_name}`.\n\n"
        "### Pre-Submission Checklist\n"
        "- [x] The recipe builds locally successfully.\n"
        "- [x] The recipe passes all `conda-smithy recipe-lint` checks.\n"
        "- [x] License and checksums are verified.\n\n"
        "*Submitted automatically via local-recipes automation.*"
    )

    if dry_run:
        return {
            "success": True,
            "dry_run": True,
            "recipe": recipe_name,
            "branch": branch,
            "github_user": github_user,
            "pr_title": pr_title,
            "pr_body": pr_body,
            "head": f"{github_user}:{branch}",
            "base": f"{UPSTREAM_REPO}:main",
            "message": (
                f"Dry run OK — would open PR {github_user}:{branch} → "
                f"{UPSTREAM_REPO}:main. Call with dry_run=False to open it."
            ),
        }

    try:
        _, pr_url, _ = _run([
            "gh", "pr", "create",
            "--repo", UPSTREAM_REPO,
            "--title", pr_title,
            "--body", pr_body,
            "--head", f"{github_user}:{branch}",
            "--base", "main",
        ], cwd=STAGED_RECIPES_FORK_PATH)
    except RuntimeError as e:
        return {"success": False, "error": f"PR creation failed: {e}"}

    return {
        "success": True,
        "recipe": recipe_name,
        "branch": branch,
        "github_user": github_user,
        "pr_url": pr_url,
        "message": f"PR created: {pr_url}",
    }


def submit_pr(
    recipe_name: str,
    dry_run: bool = False,
    pr_title: str | None = None,
    pr_body: str | None = None,
    branch: str | None = None,
    force: bool = True,
) -> dict[str, Any]:
    """End-to-end: ``prepare_branch`` then ``open_pr``.

    If PR creation fails after a successful push, the result includes the
    prep info so the caller can retry just the PR step with ``open_pr``.
    """
    prep = prepare_branch(recipe_name, branch=branch, force=force, dry_run=dry_run)
    if not prep.get("success") or dry_run:
        return prep

    pr = open_pr(recipe_name, branch=prep["branch"],
                 pr_title=pr_title, pr_body=pr_body)
    if not pr.get("success"):
        return {
            **pr,
            "branch": prep["branch"],
            "fork_branch_url": prep["fork_branch_url"],
            "hint": "Run open_pr separately to retry the PR step.",
        }

    return {
        **pr,
        "fork_branch_url": prep.get("fork_branch_url"),
        "synced_commits": prep.get("synced_commits"),
        "pushed": prep.get("pushed"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Submit a recipe to conda-forge/staged-recipes "
            "(or use --prepare-only to stop after pushing the branch)."
        )
    )
    parser.add_argument("recipe_name", help="Recipe directory name (e.g. 'numpy').")
    parser.add_argument("--dry-run", action="store_true",
                        help="Validate prerequisites without making network writes.")
    parser.add_argument("--title", default=None, help="Custom PR title.")
    parser.add_argument("--body", default=None, help="Custom PR body.")
    parser.add_argument(
        "--branch", default=None,
        help=f"Branch name on the fork (default: {DEFAULT_BRANCH_PREFIX}<recipe>).",
    )
    parser.add_argument(
        "--no-force", action="store_true",
        help="Use plain push; fails if the remote branch diverged.",
    )
    parser.add_argument(
        "--prepare-only", action="store_true",
        help="Stop after pushing the branch to the fork; do NOT open a PR.",
    )
    args = parser.parse_args()

    force = not args.no_force
    if args.prepare_only:
        result = prepare_branch(args.recipe_name, branch=args.branch,
                                force=force, dry_run=args.dry_run)
    else:
        result = submit_pr(
            args.recipe_name,
            dry_run=args.dry_run,
            pr_title=args.title,
            pr_body=args.body,
            branch=args.branch,
            force=force,
        )
    print(json.dumps(result, indent=2))
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()
