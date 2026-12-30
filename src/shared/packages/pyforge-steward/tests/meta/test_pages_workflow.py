"""Story 102.1–102.3 and 102.5 (CAP-168): pages.yml trigger, build, and deploy shape."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

import pytest
import yaml

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree

REPO_ROOT = Path(__file__).resolve().parents[6]
PAGES_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "pages.yml"

_EXPECTED_PATHS = {
    "docs/tutorials/**",
    "docs/how-to/**",
    "docs/reference/**",
    "docs/explanation/**",
    "docs/index.md",
    "docs/404.md",
    "docs/map.yaml",
    "docs/dashboard/**",  # tracked `deploy static` boards publish from here (102.4's review kept it)
    "docs/foundry/marketplace/**",  # Story 109.3: the monorepo marketplace mounts at /marketplace/
    "src/shared/packages/pyforge-steward/src/pyforge/steward/marketplace_pages.py",
    "scripts/pages_*.py",
    "src/shared/packages/pyforge-steward/src/pyforge/steward/pages.py",
    # herald Story 43.7's review: the build's flag export, `python -m pyforge.herald.pages_env`
    "src/shared/packages/pyforge-herald/src/pyforge/herald/pages_env.py",
    "docs-site/**",
    "presentations/**",
    ".github/workflows/pages.yml",
}


def _load() -> dict:
    assert PAGES_WORKFLOW.is_file()
    assert not (REPO_ROOT / ".github" / "workflows" / "dashboard.yml").exists()
    assert not (REPO_ROOT / ".github" / "workflows" / "docsite-check.yml").exists()
    return yaml.safe_load(PAGES_WORKFLOW.read_text(encoding="utf-8"))


def test_pages_yml_trigger_shape() -> None:
    document = _load()
    assert document["name"] == "Pages"
    triggers = document.get("on", document.get(True))
    assert isinstance(triggers, dict)
    pull_request = triggers["pull_request"]
    push = triggers["push"]
    assert pull_request in (None, {})
    assert push["branches"] == ["main"]
    # herald Story 77.1: Pages builds on every push to main, so a status-only merge still publishes.
    assert "paths" not in push
    # Story 241.1: the old path list lives on the changes job so pages-summary still reports.
    changes_run = next(
        step["run"]
        for step in document["jobs"]["changes"]["steps"]
        if isinstance(step, dict) and step.get("id") == "filter"
    )
    for path in _EXPECTED_PATHS:
        needle = path.removesuffix("/**")
        assert needle in changes_run, f"changes job no longer lists {path}"
    assert "docs-site" in changes_run
    assert "workflow_dispatch" in triggers
    schedule = triggers["schedule"]
    assert isinstance(schedule, list) and len(schedule) == 1
    cron = schedule[0]["cron"]
    assert cron == "23 */6 * * *"
    assert "17 6 * * 1" not in cron


def test_pages_yml_build_checkout_holds_full_history_and_keeps_the_deck_downloads() -> None:
    """Not sparse (the deck downloads), and the whole history since herald Story 69.2 (HERALD-CAP-67):
    the History pages render every committed version of each gallery poster from git at build time. Every commit and
    tree, no blob up front (``filter: blob:none``): ``git show`` fetches an older poster's blob when the build asks."""
    document = _load()
    checkout = next(
        step
        for step in document["jobs"]["build"]["steps"]
        if isinstance(step, dict) and step.get("uses", "").startswith("actions/checkout@")
    )
    with_block = checkout["with"]
    assert with_block["fetch-depth"] == 0
    assert with_block["filter"] == "blob:none"
    assert "sparse-checkout" not in with_block


def test_pages_yml_build_job_has_no_extra_if_beyond_pause_fragment() -> None:
    document = _load()
    build_if = document["jobs"]["build"].get("if", "")
    assert "PAUSE_PAGES" in build_if
    assert "PAUSE_DASHBOARD" not in build_if
    assert "pull_request" not in build_if


def test_pages_yml_deploy_if_conjoins_skip_conditions() -> None:
    document = _load()
    deploy_if = document["jobs"]["deploy"]["if"]
    assert "PAUSE_PAGES" in deploy_if
    assert "pull_request" in deploy_if
    assert "needs.build.outputs.changed" in deploy_if


def test_a_dispatch_bypasses_only_the_pause_switches_of_the_deploy() -> None:
    """Story 102.3's review (AD-4 as amended 2026-10-14): an equal hash performs zero deploys, a
    dispatch included. The dispatch term guards only the pause switches; the job's own condition
    (not a PR, main, a changed tree) is conjoined outside it."""
    deploy_if = " ".join(_load()["jobs"]["deploy"]["if"].split())
    assert deploy_if == (
        "${{ (github.event_name == 'workflow_dispatch' || (vars.PAUSE_ALL_CI != 'true' && "
        "vars.PAUSE_PAGES != 'true')) && (github.event_name != 'pull_request' && "
        "github.ref == 'refs/heads/main' && needs.build.outputs.changed == 'true') }}"
    )


def test_pages_yml_concurrency_and_timeouts() -> None:
    document = _load()
    build = document["jobs"]["build"]
    deploy = document["jobs"]["deploy"]
    assert build["timeout-minutes"] == 20
    assert deploy["timeout-minutes"] == 15
    assert build["concurrency"]["cancel-in-progress"] is True
    assert deploy["concurrency"]["group"] == "pages"
    assert deploy["concurrency"]["cancel-in-progress"] is False


def test_pages_yml_pr_artifact_upload_shape() -> None:
    """The Pages artifact uploads off pull requests; the ``pages-site`` copy uploads for a pull request
    or a changed tree (Story 102.5 and its review: a PR's review copy, and the deploy job's release
    asset; an unchanged tree deploys nothing)."""
    document = _load()
    steps = document["jobs"]["build"]["steps"]
    upload_pages = next(s for s in steps if isinstance(s, dict) and "upload-pages-artifact" in str(s.get("uses", "")))
    upload_site = next(
        s for s in steps if isinstance(s, dict) and s.get("uses", "").startswith("actions/upload-artifact@")
    )
    assert "pull_request" in upload_pages["if"]
    assert upload_pages["if"].strip() == "${{ github.event_name != 'pull_request' }}"
    assert upload_site["if"] == "${{ github.event_name == 'pull_request' || steps.stamp.outputs.changed == 'true' }}"
    assert upload_site["with"]["name"] == "pages-site"


def _leaves(tasks: dict, name: str) -> list[str]:
    """The tasks ``pixi run <name>`` runs that carry a command, in dependency order."""
    task = tasks[name]
    deps = [d if isinstance(d, str) else d["task"] for d in task.get("depends-on", [])]
    return [*(leaf for dep in deps for leaf in _leaves(tasks, dep)), *([name] if "cmd" in task else [])]


def test_pages_yml_runs_docs_site_validate_in_build() -> None:
    """After ``pages-check`` (which ran ``docs-site-install``), the build job runs every leg of ``docs-site-validate``
    with ``--skip-deps``, so CI installs docs-site's npm dependencies once (herald Story 43.7's review); a leg added to
    ``docs-site-validate`` in ``pixi.toml`` and not here fails this test."""
    text = PAGES_WORKFLOW.read_text(encoding="utf-8")
    assert re.search(r"(?m)^  build:", text)
    tasks = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))["feature"]["site"]["tasks"]
    legs = [leg for leg in _leaves(tasks, "docs-site-validate") if leg != "docs-site-install"]
    assert legs == ["docs-site-validate-links", "docs-site-validate-sidebar-order", "docs-site-validate-sidebar"]
    runs = [str(s.get("run", "")) for s in _load()["jobs"]["build"]["steps"] if isinstance(s, dict)]
    check = next(i for i, run in enumerate(runs) if "pixi run --frozen -e site pages-check" in run)
    validate = next(i for i, run in enumerate(runs) if "docs-site-validate" in run)
    assert check < validate
    assert runs[validate].split("\n")[:3] == [f"pixi run --frozen --skip-deps -e site {leg}" for leg in legs]


def test_pages_yml_writes_the_fleet_board_input_before_the_build() -> None:
    """Story 102.3 (closes the 102.2 gap herald 42.1's spec assigns to this workflow): a Guild step
    writes the fleet board's input (docs-site/src/content/fleet-status.json since herald Story 43.7) from
    sprint-ledger-query --format json before pages-check, and the build env carries herald's status-pages flag
    (``python -m pyforge.herald.pages_env``, herald Story 43.7)."""
    steps = [s for s in _load()["jobs"]["build"]["steps"] if isinstance(s, dict)]
    runs = [str(s.get("run", "")) for s in steps]
    writer = next(i for i, run in enumerate(runs) if "scripts/pages_fleet_status.py" in run)
    build = next(i for i, run in enumerate(runs) if "pages-check" in run)
    env = next(i for i, run in enumerate(runs) if "pyforge.herald.pages_env" in run)
    assert env < writer < build
    assert "sprint-ledger-query -- --format json --output" in runs[writer]
    assert "--out docs-site/src/content/fleet-status.json" in runs[writer]
    assert 'python -m pyforge.herald.pages_env >> "$GITHUB_ENV"' in runs[env]


def test_pages_yml_writes_the_changes_input_before_the_build() -> None:
    """Story 130.1 (part 1 of DW-steward-43-6-1): a Guild step writes the changes page's input
    (docs-site/src/content/changes.json, gitignored) after the fleet board's and before pages-check, with the commits
    the 30-day window needs: the full-history checkout holds them (herald Story 69.2), and a shallow one is fetched
    whole first. The step passes the script no date: the window and generated_at come from the built commit, so the
    deploy skip of an unmoved tree holds."""
    steps = [s for s in _load()["jobs"]["build"]["steps"] if isinstance(s, dict)]
    runs = [str(s.get("run", "")) for s in steps]
    fleet = next(i for i, run in enumerate(runs) if "scripts/pages_fleet_status.py" in run)
    writer = next(i for i, run in enumerate(runs) if "scripts/pages_changes.py" in run)
    build = next(i for i, run in enumerate(runs) if "pages-check" in run)
    assert fleet < writer < build
    assert writer == fleet + 1
    assert steps[writer]["name"] == "Write the changes page's build input"
    assert "if" not in steps[writer]  # written on every build, as the fleet input is
    lines = [line.strip() for line in runs[writer].splitlines() if line.strip()]
    assert lines == [
        'if [ "$(git rev-parse --is-shallow-repository)" = "true" ]; then',
        'git fetch --no-tags --filter=blob:none --unshallow origin "$(git rev-parse HEAD)"',
        "fi",
        "pixi run --frozen -e pyforge-guild python scripts/pages_changes.py --out docs-site/src/content/changes.json",
    ]
    # no clock: neither `date` nor a relative --since reaches the step, and the script takes no time argument
    assert not re.search(r"\bdate\b|--since|--window-days|--ref", runs[writer])
    ignored = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "docs-site/src/content/changes.json" in ignored
    assert (REPO_ROOT / "scripts" / "pages_changes.py").is_file()


def test_pages_yml_never_fetches_history_without_trees() -> None:
    """The Astro build runs ``git log --name-status`` over the docs (Starlight). On a clone fetched with
    ``--filter=tree:0`` that log fetches every tree lazily: both Pages builds of PR 2378 ran into the job's
    20-minute limit on it (2026-11-22; a clone with trees answers in seconds). No step may leave the checkout
    without its history's trees."""
    text = (REPO_ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
    commands = [line for line in text.splitlines() if not line.lstrip().startswith("#")]
    assert not [line for line in commands if "tree:0" in line], "pages.yml fetches history without trees"
    assert any("--filter=blob:none --unshallow" in line for line in commands)
