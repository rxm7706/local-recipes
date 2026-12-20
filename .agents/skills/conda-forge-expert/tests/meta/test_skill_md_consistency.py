"""Meta: SKILL.md, pixi.toml, and scripts/ stay in sync.

Catches doc drift — when a script is renamed/removed but SKILL.md still
references it, or when SKILL.md mentions a tool that doesn't exist.
"""
from __future__ import annotations

from pathlib import Path

import pytest

SKILL_DIR = Path(__file__).resolve().parent.parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"
PROJECT_ROOT = SKILL_DIR.parents[2]  # .agents/skills/<skill> -> repo root
PIXI_TOML = PROJECT_ROOT / "pixi.toml"


@pytest.mark.meta
class TestSkillMdConsistency:
    def test_skill_md_exists(self):
        assert SKILL_MD.exists()

    def test_skill_md_no_dead_rattler_lint_reference(self):
        """Fix #1 retired `rattler-build lint` — SKILL.md should not
        prescribe it as a workflow step (the description in passing is OK)."""
        content = SKILL_MD.read_text()
        # The script no longer uses `rattler-build lint`. SKILL.md may still
        # describe what validate_recipe does conceptually — that's fine.
        # We only fail if SKILL.md instructs to *call* the dead command.
        forbidden = "Run `rattler-build lint`"
        assert forbidden.lower() not in content.lower(), (
            f"SKILL.md still instructs the user to call the retired "
            f"'rattler-build lint' subcommand."
        )

    def test_skill_md_lists_existing_scripts_only(self):
        """Every `<script_name>.py` mentioned in SKILL.md must exist either in
        scripts/ (skill-local), in the project root (e.g. build-locally.py),
        or under tests/ (release-notes / changelog entries legitimately cite
        new test files)."""
        import re

        content = SKILL_MD.read_text()
        scripts_dir = SKILL_DIR / "scripts"
        tests_dir = SKILL_DIR / "tests"
        existing = {p.name for p in scripts_dir.glob("*.py")}
        # Tests and test helpers are referenced from release notes / Version
        # History entries; they are not "scripts" but they are real files in
        # the skill. Include `_*.py` helpers (e.g. `_smithy_maintainer_stub.py`)
        # as well as `test_*.py`.
        existing |= {p.name for p in tests_dir.rglob("*.py")}
        # Repo-root scripts/ — the governance/detector tier (bmad_drift_check.py,
        # spec_surface_check.py, llms_full_check.py, ...). These are real scripts
        # SKILL.md legitimately cites, so they belong here rather than in the
        # `project_level` allowlist below, which is for EXTERNAL and illustrative
        # filenames that have no file in this repo at all.
        existing |= {p.name for p in (PROJECT_ROOT / "scripts").glob("*.py")}
        # Station-package test suites (src/shared/packages/*/tests/**). Same
        # rationale as the repo-root scripts above: these are REAL files in
        # this repo, so they belong here and not in `project_level` (which is
        # explicitly for filenames with no file in this repo at all). A gotcha
        # may legitimately cite a station's own gate as its corroborating
        # signal -- G117 names pyforge-steward's `test_invariants.py` pin-sync
        # check as the one machine-detectable case of a stripped version cap.
        existing |= {
            p.name
            for p in (PROJECT_ROOT / "src" / "shared" / "packages").glob(
                "*/tests/**/test_*.py"
            )
        }
        # Station-package source modules (src/shared/packages/*/src/**). Same
        # rationale: these are REAL files in this repo, not illustrative
        # filenames, so they belong here rather than in `project_level`. A
        # Version History entry may legitimately cite a station's own module
        # -- e.g. the v8.90.3 entry names pyforge-mason's `cfe.py` as the file
        # whose `CFE_IMPORT_FLOOR` the dependency fix satisfies.
        existing |= {
            p.name
            for p in (PROJECT_ROOT / "src" / "shared" / "packages").glob(
                "*/src/**/*.py"
            )
        }

        # Project-level scripts that SKILL.md is allowed to reference
        project_level = {
            "build-locally.py",   # conda-forge/staged-recipes top-level
            "setup.py",
            "script.py",          # rare, generic
            "conda_forge_server.py",  # MCP server, lives at .agents/mcp/
            "post-tool-call.py",      # provenance hook, lives at .claude/hooks/ (AUD-CFE-009)
            # Universal Python conventions — appear in shell-example prose
            # (e.g. `tar tzf <sdist> | grep '__init__.py$'` in G7 gotcha) and
            # in package-path illustrations, not as references to repo scripts.
            "__init__.py",
            # External-file citations — paths inside other packages or wheel
            # layouts that SKILL.md case studies cite by path (PR #33534
            # Windows symlink exclusion; PR #33536 NoarchSelectorsV1 lint
            # tracing). These are not local scripts; they document where a
            # rule or file lives in conda-smithy / inside a recipe's sdist.
            "conftest.py",                # PR #33534 sdist Windows symlink
            "lint_recipe.py",             # conda_smithy/linter v0 path
            "conda_recipe_v1_linter.py",  # conda_smithy/linter v1 path
            "linter.py",                  # G58 GHA staged-recipes linter step
            "variant_algebra.py",         # G21/G22 conda-smithy internal
            "pycbc_build_setup.py",       # G57 couchbase upstream build file
            "cluster.py",                 # G71 cassandra-driver upstream source file (cassandra/cluster.py)
            "build_all.py",               # G82 conda-forge/staged-recipes .ci_support/build_all.py (matrix authority, named in prose)
            "schema.py",                  # G83/cfy audit — conda_smithy/schema.py (config schema, named in prose)
            "_version_helper.py",         # G39 setuptools_scm helper (upstream sdist)
            "validate_pb2.py",            # G88 buf.validate generated stub (upstream namespace file)
            "foo_pb2.py",                 # G88 illustrative protoc-generated stub path
            "_version.py",                # G39/G54 upstream dynamic-version module
            "main.py",                    # G31 case study (llms/main.py imports)
            "build_py_wheel.py",          # G106 reactpy upstream sdist build-hook script (src/build_scripts/)
            "plugin.py",                  # G106 hatch-build-scripts' own plugin source (where clean_artifacts defaults True)
            "plt.py",                     # G122 pwntools upstream source file (pwnlib/elf/plt.py, the #2721 MIPS guard)
            # Illustrative recipe-internal helpers that gotchas recommend
            # authoring/checking-in (named in prose, not skill-local scripts):
            "pin_version.py",             # G39 recipe-dir version-pin helper
            "fix_pyproject_version.py",   # G23 tree-sitter-swift checked-in helper
            "helper.py",                  # G23/G26 generic "checked-in helper"
            "test_mips_guard.py",         # G122 recipes/pwntools recipe-dir test (recipe files are not scanned above)
            # Retired repo-root detectors, cited only in historical Version History
            # entries (a past release's own accurate description of what existed at
            # the time) — Doctor Story 6.9 (2026-08-09) ported the last of them into
            # `pyforge.doctor.sources` and deleted the `scripts/*_check.py` files.
            "spec_surface_check.py",      # v8.79.1 entry — now sources/chain.py::gather_spec_surface
            # Retired skill-local tests, cited only in historical Version History
            # entries. `test_dashboard_renders.py` executed the Guildhall console's
            # inline script; steward 30.2 deleted the Guildhall generator on
            # 2026-08-25 and `dashboard-drift` now lists docs/dashboard/check_render.js
            # in its _RETIRED_CONSOLE_FILES reintroduction gate — so the two gates had
            # become direct contradictions (this test demanded the file exist; the
            # detector demands it stay gone). Test retired in v8.84.2; the v8.81.0
            # entry's mention of it stays as accurate history.
            "test_dashboard_renders.py",
        }

        referenced = set(re.findall(r"\b([A-Za-z_][A-Za-z0-9_-]*\.py)\b", content))

        unknown = referenced - existing - project_level
        assert not unknown, (
            f"SKILL.md references scripts that don't exist in scripts/, "
            f"tests/, or recognised project-level locations: {unknown}"
        )

    def test_pixi_toml_tasks_reference_existing_scripts(self):
        if not PIXI_TOML.exists():
            pytest.skip("pixi.toml not found at expected location")
        content = PIXI_TOML.read_text()
        scripts_dir = SKILL_DIR / "scripts"
        # The wrappers stay in .agents/scripts/; the skill's real folder is .agents/skills/ (steward Story 164.12).
        wrapper_dir = PROJECT_ROOT / ".agents" / "scripts" / "conda-forge-expert"
        existing = {p.name for p in scripts_dir.glob("*.py")}
        existing |= {p.name for p in wrapper_dir.glob("*.py")}

        import re
        # Match either layout:
        #   .agents/skills/conda-forge-expert/scripts/<name>.py   (canonical; .claude/skills/ links to it)
        #   .agents/scripts/conda-forge-expert/<name>.py          (entrypoint wrapper, v6.0.0+)
        referenced = set(re.findall(
            r"(?:skills/conda-forge-expert/scripts|scripts/conda-forge-expert)/([A-Za-z_][A-Za-z0-9_-]*\.py)",
            content,
        ))
        unknown = referenced - existing
        assert not unknown, (
            f"pixi.toml tasks reference scripts that don't exist in either "
            f"the canonical scripts/ dir or the wrapper dir: {unknown}"
        )

    def test_every_user_script_has_a_pixi_task(self):
        """Every user-facing conda-forge-expert script must have a pixi-task
        wrapper. New scripts get added to the wrapper list (or the explicit
        no-task allow-list below if the CLI shape doesn't fit a task)."""
        if not PIXI_TOML.exists():
            pytest.skip("pixi.toml not found at expected location")

        # Scripts that intentionally have no pixi task. Add a NEW entry here
        # only with a written justification.
        no_task_allowlist = {
            # JSON-blob CLI argument doesn't fit the pixi-task metaphor:
            "recipe_editor.py",
            # Internal smoke check, not a user-facing CLI:
            "test-skill.py",
            # MCP-helper scripts: invoked by .agents/mcp/conda_forge_server.py
            # (enrich_from_feedstock / get_feedstock_context / lookup_feedstock)
            # via subprocess; users hit them through the MCP tool, not directly.
            "feedstock_context.py",
            "feedstock_enrich.py",
            "feedstock_lookup.py",
            # FR-155 parity-gate library modules (mason Story 16.3): no
            # __main__/argparse entry point, imported directly by
            # conda_forge_server.py and tests/meta/test_cli_tool_parity.py,
            # never run standalone.
            "mcp_tools.py",
            "mcp_parity.py",
        }

        content = PIXI_TOML.read_text()
        scripts_dir = SKILL_DIR / "scripts"
        # Underscore-prefixed scripts (e.g. _http.py, _sbom.py) are internal
        # helpers — never user-facing, never get pixi tasks.
        all_scripts = {
            p.name for p in scripts_dir.glob("*.py")
            if not p.name.startswith("_")
        }

        import re
        wrapped = set(re.findall(
            r"(?:skills/conda-forge-expert/scripts|scripts/conda-forge-expert)/([A-Za-z_][A-Za-z0-9_-]*\.py)",
            content,
        ))

        unwrapped = all_scripts - wrapped - no_task_allowlist
        assert not unwrapped, (
            "These conda-forge-expert scripts have no pixi-task wrapper "
            "and aren't in the no_task_allowlist. Either add a `[feature."
            "cfe-tasks.tasks.<name>]` entry to pixi.toml, or list them "
            "with a justification in the allow-list inside this test:\n"
            f"  {sorted(unwrapped)}"
        )

    def test_commands_cheatsheet_lists_cfe_test_pixi_tasks(self):
        """Every user-facing `cfe` test task must appear in the
        commands cheatsheet (Story 27.2 / DW-12-2-3)."""
        cheatsheet = (SKILL_DIR / "quickref" / "commands-cheatsheet.md").read_text()
        required = (
            "pixi run -e cfe test",
            "pixi run -e cfe test-ci",
            "pixi run -e cfe test-all",
            "pixi run -e cfe test-coverage",
            "pixi run -e cfe test-recipes",
        )
        missing = [line for line in required if line not in cheatsheet]
        assert not missing, (
            "commands-cheatsheet.md is missing CFE test task lines:\n"
            + "\n".join(f"  {m}" for m in missing)
        )
