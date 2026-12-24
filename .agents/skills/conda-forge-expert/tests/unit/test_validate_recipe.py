"""Unit tests for validate_recipe.py."""
from __future__ import annotations

import subprocess
from pathlib import Path

import pytest


class TestValidateRecipe:
    def test_v1_noarch_passes(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-noarch")
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"
        assert rc == 0

    def test_v0_noarch_passes(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v0-noarch")
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"
        assert "meta.yaml (legacy format) detected" in out
        assert rc == 0

    def test_v1_compiled_passes_with_stdlib(self, script_runner, recipes_dir):
        """Recipe with compiler() and stdlib() should not be flagged."""
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-compiled")
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"

    def test_v1_go_nocgo_passes_without_stdlib(self, script_runner, recipes_dir):
        """CFE retro G101: compiler("go-nocgo") does not link the C stdlib,
        so a recipe using only that compiler must not be flagged for a
        missing stdlib() -- mirrors recipe_optimizer.py's STD-001 exemption."""
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-go-nocgo")
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"
        assert "stdlib" not in out.lower(), f"out={out}"
        assert rc == 0

    def test_broken_recipe_fails(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-broken")
        )
        assert rc != 0, "broken recipe must fail validation"
        # Should report at least one of its known issues
        combined = (out + err).lower()
        assert "package" in combined or "checksum" in combined or "maintainer" in combined

    # ── Regression: fix #1 — conda-smithy lint replaces non-existent rattler-build lint ──

    def test_regression_fix_1_uses_conda_smithy_lint(
        self, script_runner, recipes_dir
    ):
        """validate_recipe.py used to invoke `rattler-build lint` which never
        existed as a subcommand. It now calls `conda-smithy recipe-lint`."""
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-noarch")
        )
        assert "conda-smithy lint:" in out, (
            "Expected validator to report a conda-smithy lint result; "
            "did it regress to the broken rattler-build lint path?\n"
            f"out={out}\nerr={err}"
        )
        # Negative: must NOT show the old "rattler-build lint: not available" string
        assert "rattler-build lint: not available" not in out

    # ── Regression: fix #2 — top-level `recipe:` is accepted for multi-output ──

    def test_regression_fix_2_multi_output_recipe_key(
        self, script_runner, recipes_dir
    ):
        """v1 multi-output recipes use top-level `recipe:` instead of
        `package:`. The validator used to reject this with `Missing package
        section`."""
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-multi-output")
        )
        assert "Missing package section" not in out, (
            "Validator regressed: rejected a multi-output recipe that uses "
            "top-level `recipe:` (rattler-build schema). "
            f"out={out}\nerr={err}"
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"

    # ── Direct module API (faster than subprocess) ──

    def test_run_external_lint_finds_conda_smithy(self, load_module):
        mod = load_module("validate_recipe.py")
        assert hasattr(mod, "run_external_lint")
        # Function must be the new name from fix #1
        assert not hasattr(mod, "run_rattler_lint"), (
            "validate_recipe.py still exposes the old `run_rattler_lint` "
            "function — fix #1 should have renamed it to `run_external_lint`."
        )

    def test_validate_recipe_yaml_accepts_recipe_key(self, load_module, copy_recipe):
        mod = load_module("validate_recipe.py")
        recipe_dir = copy_recipe("v1-multi-output")
        result = mod.validate_recipe_yaml(recipe_dir / "recipe.yaml")
        # The function returns a ValidationResult NamedTuple
        assert "Missing package or recipe section" not in result.errors
        assert "Missing package section" not in result.errors


class TestValidateRecipeBadKeys:
    """Story 22.2 — non-string mapping keys and Python object repr leaks."""

    def test_sentinel_key_nested_in_tests(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-sentinel-key")
        )
        combined = out + err
        assert rc != 0
        assert "tests[1]" in combined
        assert "SentinelType" in combined or "object repr" in combined

    def test_sentinel_key_under_source(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-sentinel-key-source")
        )
        combined = out + err
        assert rc != 0
        assert "source" in combined

    def test_nonstring_int_key_under_extra(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-nonstring-key")
        )
        combined = out + err
        assert rc != 0
        assert "Non-string mapping key 1" in combined
        assert "extra" in combined

    def test_repr_as_whole_value_about_summary(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-repr-value")
        )
        combined = out + err
        assert rc != 0
        assert "about.summary" in combined

    def test_repr_in_prose_description_not_flagged(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-repr-in-prose")
        )
        combined = out + err
        assert "Python object repr" not in combined

    def test_clean_go_nocgo_fixture_unchanged(self, script_runner, recipes_dir):
        rc, out, err = script_runner(
            "validate_recipe.py", str(recipes_dir / "v1-go-nocgo")
        )
        assert "Recipe validation passed" in out, f"out={out}\nerr={err}"
        assert rc == 0

    def test_sentinel_fixture_red_without_tree_walk(self, load_module, copy_recipe, monkeypatch):
        """Mutation guard: disabling the walk must drop the sentinel-key failure."""
        mod = load_module("validate_recipe.py")
        recipe = copy_recipe("v1-sentinel-key") / "recipe.yaml"
        with_walk = mod.validate_recipe_yaml(recipe)
        assert not with_walk.passed
        assert any("tests[1]" in e for e in with_walk.errors)

        monkeypatch.setattr(mod, "_find_bad_keys", lambda tree, path="": [])
        without_walk = mod.validate_recipe_yaml(recipe)
        assert not any("tests[1]" in e for e in without_walk.errors)

    def test_top_level_sentinel_key(self, load_module, tmp_path):
        mod = load_module("validate_recipe.py")
        path = tmp_path / "recipe.yaml"
        path.write_text(
            "schema_version: 1\n"
            '"<foo.Bar object at 0x1>": 1\n'
            "package:\n  name: x\n  version: \"1\"\n"
            "source:\n  url: https://example.com/x.tar.gz\n"
            "  sha256: 0000000000000000000000000000000000000000000000000000000000000000\n",
            encoding="utf-8",
        )
        result = mod.validate_recipe_yaml(path)
        assert any("root" in e for e in result.errors)

    def test_find_bad_keys_bool_and_date_keys(self, load_module):
        mod = load_module("validate_recipe.py")
        tree = {True: "x", "nested": {None: 1}}
        errors = mod._find_bad_keys(tree)
        assert any("Non-string mapping key True" in e for e in errors)
        assert any("Non-string mapping key None" in e for e in errors)


class TestV1SourceAndTestChecks:
    """The validator's own checks, with the external lint pass turned off."""

    _HEAD = (
        "schema_version: 1\n"
        "context:\n  version: 1.0.0\n"
    )
    _ABOUT = (
        "about:\n  license: MIT\n  license_file: LICENSE\n  summary: A demo package\n"
        "extra:\n  recipe-maintainers:\n    - someone\n"
    )

    def _validate(self, load_module, monkeypatch, tmp_path, body):
        mod = load_module("validate_recipe.py")
        monkeypatch.setattr(mod, "run_external_lint", lambda path: ([], [], False))
        recipe = tmp_path / "recipe.yaml"
        recipe.write_text(self._HEAD + body + self._ABOUT, encoding="utf-8")
        return mod.validate_recipe_yaml(recipe)

    def test_sha1_is_not_a_recipe_yaml_checksum(self, load_module, monkeypatch, tmp_path):
        """rattler-build refuses the key: `unknown field 'sha1'`."""
        result = self._validate(
            load_module, monkeypatch, tmp_path,
            "package:\n  name: demo\n  version: 1.0.0\n"
            "source:\n  url: https://example.com/d.tar.gz\n  sha1: abc\n"
            "tests:\n  - script: [demo]\n",
        )
        assert any("sha1 is not a recipe.yaml key" in e for e in result.errors)
        assert any("Missing checksum" in e for e in result.errors)

    def test_a_conditional_source_needs_a_checksum(self, load_module, monkeypatch, tmp_path):
        result = self._validate(
            load_module, monkeypatch, tmp_path,
            "package:\n  name: demo\n  version: 1.0.0\n"
            "source:\n"
            "  - if: win\n    then:\n      - url: https://example.com/w.zip\n"
            "    else:\n      url: https://example.com/u.tar.gz\n"
            "tests:\n  - script: [demo]\n",
        )
        assert sum("Missing checksum" in e for e in result.errors) == 2

    def test_per_output_tests_are_tests(self, load_module, monkeypatch, tmp_path):
        result = self._validate(
            load_module, monkeypatch, tmp_path,
            "recipe:\n  name: demo\n  version: 1.0.0\n"
            "outputs:\n"
            "  - package:\n      name: demo-lib\n    tests:\n      - script: [demo]\n",
        )
        assert not any("No tests section" in w for w in result.warnings)
        assert "1 test(s) defined" in result.info

    def test_no_tests_anywhere_still_warns(self, load_module, monkeypatch, tmp_path):
        result = self._validate(
            load_module, monkeypatch, tmp_path,
            "recipe:\n  name: demo\n  version: 1.0.0\n"
            "outputs:\n  - package:\n      name: demo-lib\n",
        )
        assert any("No tests section" in w for w in result.warnings)


class TestExternalLintOfADualFormatFolder:
    """conda-smithy stops at "contains both `meta.yaml` and `recipe.yaml`" and reports nothing else."""

    @pytest.mark.parametrize(
        ("linted", "other"), [("recipe.yaml", "meta.yaml"), ("meta.yaml", "recipe.yaml")]
    )
    def test_the_other_format_is_not_in_the_linted_folder(
        self, load_module, monkeypatch, tmp_path, linted, other
    ):
        mod = load_module("validate_recipe.py")
        folder = tmp_path / "demo"
        folder.mkdir()
        for name in (linted, other, "build.sh"):
            (folder / name).write_text("x: 1\n", encoding="utf-8")
        seen = {}

        def fake_run(cmd, **kwargs):
            lint_dir = Path(cmd[-1])
            seen["name"] = lint_dir.name
            seen["files"] = sorted(p.name for p in lint_dir.iterdir())
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        monkeypatch.setenv(mod.SMITHY_SPEC_ENV, "conda-smithy==0")
        monkeypatch.setattr(mod.shutil, "which", lambda name: "/bin/pixi")
        monkeypatch.setattr(mod.subprocess, "run", fake_run)
        assert mod.run_external_lint(folder / linted) == ([], [], True)
        assert seen == {"name": "demo", "files": sorted([linted, "build.sh"])}
        assert sorted(p.name for p in folder.iterdir()) == sorted([linted, other, "build.sh"])

    def test_the_copy_keeps_the_config_files_an_in_place_lint_finds(self, load_module, monkeypatch, tmp_path):
        """conda-smithy reads `conda-forge.yml`, `conda_build_config.yaml` and `variants.yaml` from the
        recipe folder, its parent and its grandparent. The copy sits two private folders deep, with the
        real parent's and grandparent's files beside it, so the lint neither loses the repository's own
        files nor picks up one that another user left in the shared temporary folder."""
        mod = load_module("validate_recipe.py")
        root = tmp_path / "repo"
        folder = root / "recipes" / "demo"
        folder.mkdir(parents=True)
        for name in ("recipe.yaml", "meta.yaml"):
            (folder / name).write_text("x: 1\n", encoding="utf-8")
        (root / "conda-forge.yml").write_text("from: grandparent\n", encoding="utf-8")
        (root / "recipes" / "conda_build_config.yaml").write_text("from: parent\n", encoding="utf-8")
        seen = {}

        def fake_run(cmd, **kwargs):
            lint_dir = Path(cmd[-1])
            seen["parent"] = sorted(p.name for p in lint_dir.parent.iterdir())
            seen["grandparent"] = sorted(p.name for p in lint_dir.parent.parent.iterdir())
            seen["cfy"] = (lint_dir.parent.parent / "conda-forge.yml").read_text(encoding="utf-8")
            seen["shared"] = lint_dir.parent.parent == Path(mod.tempfile.gettempdir())
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        monkeypatch.setenv(mod.SMITHY_SPEC_ENV, "conda-smithy==0")
        monkeypatch.setattr(mod.shutil, "which", lambda name: "/bin/pixi")
        monkeypatch.setattr(mod.subprocess, "run", fake_run)

        assert mod.run_external_lint(folder / "recipe.yaml") == ([], [], True)
        assert seen == {
            "parent": ["conda_build_config.yaml", "demo"],
            "grandparent": ["conda-forge.yml", "recipes"],
            "cfy": "from: grandparent\n",
            "shared": False,
        }

    def test_a_copy_that_fails_is_an_error_not_a_missing_linter(self, load_module, monkeypatch, tmp_path):
        mod = load_module("validate_recipe.py")
        folder = tmp_path / "demo"
        folder.mkdir()
        for name in ("recipe.yaml", "meta.yaml"):
            (folder / name).write_text("x: 1\n", encoding="utf-8")

        def refuse(*args, **kwargs):
            raise mod.shutil.Error([("a", "b", "Permission denied")])

        monkeypatch.setenv(mod.SMITHY_SPEC_ENV, "conda-smithy==0")
        monkeypatch.setattr(mod.shutil, "which", lambda name: "/bin/pixi")
        monkeypatch.setattr(mod.shutil, "copytree", refuse)
        monkeypatch.setattr(mod.subprocess, "run", lambda *a, **k: pytest.fail("the lint ran without a copy"))

        errors, warnings, ran = mod.run_external_lint(folder / "recipe.yaml")

        assert ran is True
        assert len(errors) == 1 and "could not copy" in errors[0] and "Permission denied" in errors[0]

    def test_a_single_format_folder_is_linted_in_place(self, load_module, monkeypatch, tmp_path):
        mod = load_module("validate_recipe.py")
        folder = tmp_path / "demo"
        folder.mkdir()
        (folder / "recipe.yaml").write_text("x: 1\n", encoding="utf-8")
        seen = []

        def fake_run(cmd, **kwargs):
            seen.append(cmd[-1])
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        monkeypatch.setenv(mod.SMITHY_SPEC_ENV, "conda-smithy==0")
        monkeypatch.setattr(mod.shutil, "which", lambda name: "/bin/pixi")
        monkeypatch.setattr(mod.subprocess, "run", fake_run)
        mod.run_external_lint(folder / "recipe.yaml")
        assert seen == [str(folder)]


class TestPypiSourceHost:
    """The source host is files.pythonhosted.org; pypi.io and pypi.org/packages are older routes to it."""

    HOST = "https://files.pythonhosted.org/packages/source/"

    @staticmethod
    def _findings(load_module, monkeypatch, tmp_path, name, text):
        mod = load_module("validate_recipe.py")
        monkeypatch.setattr(mod, "run_external_lint", lambda path: ([], [], False))
        recipe = tmp_path / name
        recipe.write_text(text, encoding="utf-8")
        validate = mod.validate_meta_yaml if name == "meta.yaml" else mod.validate_recipe_yaml
        result = validate(recipe)
        return [line for line in result.errors + result.warnings if "pypi" in line.lower()]

    @pytest.mark.parametrize("name", ["recipe.yaml", "meta.yaml"])
    @pytest.mark.parametrize("old", ["https://pypi.io/packages/source/", "https://pypi.org/packages/source/"])
    def test_an_older_host_is_sent_to_the_source_host(self, load_module, monkeypatch, tmp_path, name, old):
        text = f"source:\n  url: {old}d/demo/demo-1.0.tar.gz\n  sha256: {'0' * 64}\n"
        (finding,) = self._findings(load_module, monkeypatch, tmp_path, name, text)
        assert self.HOST in finding
        assert "pypi.org is canonical" not in finding
        assert "Use pypi.org" not in finding

    @pytest.mark.parametrize("name", ["recipe.yaml", "meta.yaml"])
    def test_the_source_host_and_a_project_page_are_not_flagged(self, load_module, monkeypatch, tmp_path, name):
        text = (
            f"source:\n  url: {self.HOST}d/demo/demo-1.0.tar.gz\n  sha256: {'0' * 64}\n"
            "about:\n  homepage: https://pypi.org/project/demo\n"
        )
        assert self._findings(load_module, monkeypatch, tmp_path, name, text) == []
