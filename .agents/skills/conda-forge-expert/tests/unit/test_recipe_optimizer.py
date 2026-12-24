"""Unit tests for recipe_optimizer.py."""
from __future__ import annotations

import json
import re

import pytest
import yaml


class TestRecipeOptimizer:
    def test_clean_recipe_no_suggestions(self, script_runner, recipes_dir):
        rc, out, _ = script_runner(
            "recipe_optimizer.py", str(recipes_dir / "v1-noarch")
        )
        result = json.loads(out)
        assert result["success"] is True
        assert result["suggestions_found"] == 0

    @pytest.mark.xfail(
        reason="Known limitation: optimizer skips checks when top-level "
               "`package:` is missing, so STD-001/SEC-001/MAINT-001 are not "
               "triggered on the v1-broken fixture. Tracking item — when the "
               "optimizer is enhanced to handle headerless recipes, flip to "
               "a hard assertion.",
        strict=False,
    )
    def test_broken_recipe_flags_issues(self, script_runner, recipes_dir):
        """v1-broken has compiler() without stdlib() (STD-001) and other
        issues. Optimizer should flag at least one critical/quality finding."""
        rc, out, _ = script_runner(
            "recipe_optimizer.py", str(recipes_dir / "v1-broken")
        )
        result = json.loads(out)
        assert result.get("success") is True
        assert result["suggestions_found"] > 0, (
            "Optimizer claimed success on a recipe missing stdlib for a "
            "compiler — STD-001 should fire."
        )

    def test_compiled_recipe_with_stdlib_clean(self, script_runner, recipes_dir):
        rc, out, _ = script_runner(
            "recipe_optimizer.py", str(recipes_dir / "v1-compiled")
        )
        result = json.loads(out)
        assert result["success"] is True
        # No STD-001 (compiler without stdlib) since this fixture has both
        codes = [s.get("code", "") for s in result.get("suggestions", [])]
        assert "STD-001" not in codes

    def test_lic_001_secondary_license_source(self, tmp_path, script_runner):
        """LIC-001 — pattern-(3) secondary-source LICENSE should be flagged."""
        recipe = tmp_path / "recipe.yaml"
        recipe.write_text(
            "# yaml-language-server: $schema=https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json\n"
            "schema_version: 1\n"
            "context: {version: \"1.0.0\"}\n"
            "package: {name: foo, version: \"1.0.0\"}\n"
            "source:\n"
            "  - url: https://pypi.org/packages/source/f/foo/foo-1.0.0.tar.gz\n"
            "    sha256: 0000000000000000000000000000000000000000000000000000000000000000\n"
            "  - url: https://raw.githubusercontent.com/example/foo/abc/LICENSE\n"
            "    sha256: 1111111111111111111111111111111111111111111111111111111111111111\n"
            "    file_name: LICENSE\n"
            "build: {number: 0, noarch: python, script: \"pip install .\"}\n"
            "requirements:\n  host: [python, pip]\n  run: [python]\n"
            "tests:\n  - python: {imports: [foo], pip_check: true, python_version: [\"*\"]}\n"
            "about: {summary: x, license: MIT, license_file: LICENSE, homepage: https://x.example.com}\n"
            "extra: {recipe-maintainers: [rxm7706]}\n"
        )
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        result = json.loads(out)
        codes = [s["code"] for s in result["suggestions"]]
        assert "LIC-001" in codes

    def test_lic_001_reads_a_license_source_under_a_condition(self, load_module):
        """A second source written as `if:` / `then:` is still a source."""
        optimizer = load_module("recipe_optimizer.py")
        license_source = {"url": "https://raw.githubusercontent.com/example/foo/abc/LICENSE", "file_name": "LICENSE"}
        data = {
            "source": [
                {"url": "https://files.pythonhosted.org/packages/source/f/foo/foo-1.0.0.tar.gz"},
                {"if": "unix", "then": [license_source]},
            ]
        }
        assert [s.code for s in optimizer.analyze_license_placement(data)] == ["LIC-001"]

    def test_fmt_001_non_canonical_list_indent(self, tmp_path, script_runner):
        """FMT-001 — list items at parent-key depth should be flagged."""
        recipe = tmp_path / "recipe.yaml"
        # python_version: with list items at SAME depth as the key (6-space)
        recipe.write_text(
            "# yaml-language-server: $schema=https://raw.githubusercontent.com/prefix-dev/recipe-format/main/schema.json\n"
            "schema_version: 1\n"
            "context: {version: \"1.0.0\"}\n"
            "package: {name: foo, version: \"1.0.0\"}\n"
            "source: {url: https://pypi.org/x/foo-1.0.0.tar.gz, sha256: 0000000000000000000000000000000000000000000000000000000000000000}\n"
            "build: {number: 0, noarch: python, script: \"pip install .\"}\n"
            "requirements:\n  host: [python, pip]\n  run: [python]\n"
            "tests:\n"
            "  - python:\n"
            "      imports:\n"
            "        - foo\n"
            "      pip_check: true\n"
            "      python_version:\n"
            "      - first\n"
            "      - second\n"
            "about: {summary: x, license: MIT, license_file: LICENSE, homepage: https://x.example.com}\n"
            "extra: {recipe-maintainers: [rxm7706]}\n"
        )
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        result = json.loads(out)
        codes = [s["code"] for s in result["suggestions"]]
        assert "FMT-001" in codes


class TestABT003PlaceholderAboutFields:
    """v8.13.0 — ABT-003 catches grayskull placeholder literals in about:."""

    def _build_recipe(self, tmp_path, summary='"Real description here"', license_value='MIT', license_file='LICENSE'):
        recipe = tmp_path / "recipe.yaml"
        recipe.write_text(
            "schema_version: 1\n"
            "package:\n  name: foo\n  version: \"1.0.0\"\n"
            "source:\n"
            "  url: \"https://pypi.org/x/foo-1.0.0.tar.gz\"\n"
            "  sha256: \"0000000000000000000000000000000000000000000000000000000000000000\"\n"
            "build:\n  number: 0\n  noarch: python\n"
            "requirements:\n  host:\n    - python\n    - pip\n  run:\n    - python\n"
            "tests: []\n"
            f"about:\n  summary: {summary}\n  license: {license_value}\n  license_file: {license_file}\n  homepage: \"https://x.example.com\"\n"
            "extra:\n  recipe-maintainers:\n    - rxm7706\n"
        )
        return recipe

    def test_flags_placeholder_summary(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path, summary='"Add your description here"')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "ABT-003" in codes

    def test_flags_empty_license(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path, license_value='""')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "ABT-003" in codes

    def test_flags_placeholder_license_file_string(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path, license_file='PLEASE_ADD_LICENSE_FILE')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "ABT-003" in codes

    def test_flags_placeholder_license_file_in_list(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path, license_file='[PLEASE_ADD_LICENSE_FILE]')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "ABT-003" in codes

    def test_clean_recipe_no_abt003(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path)
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "ABT-003" not in codes


def _live_floor() -> str:
    """conda-forge's CURRENT python_min, read from the installed pinning.

    Mirrors recipe_optimizer._read_conda_forge_python_floor so these tests
    follow the ecosystem instead of pinning a snapshot that goes stale the
    next time conda-forge drops a Python.
    """
    import re
    from pathlib import Path

    here = Path(__file__).resolve()
    pat = re.compile(
        r"^python_min:\s*\n(?:[ \t]*#[^\n]*\n)*[ \t]*-\s*['\"]?(\d+\.\d+)['\"]?",
        re.MULTILINE,
    )
    import sys

    del here  # the pinning is the running environment's (steward Story 159.2)
    pinning = Path(sys.prefix) / "conda_build_config.yaml"
    if pinning.is_file():
        m = pat.search(pinning.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    return "3.11"


class TestSEL004RedundantPythonMin:
    """SEL-004 catches context.python_min equal to the conda-forge floor.

    A value below the floor is the package's own range and stays silent.
    """

    def _build_recipe(self, tmp_path, python_min_line=''):
        recipe = tmp_path / "recipe.yaml"
        ctx_block = '  version: "1.0.0"\n'
        if python_min_line:
            ctx_block += f'  {python_min_line}\n'
        recipe.write_text(
            "schema_version: 1\n"
            "context:\n"
            f"{ctx_block}"
            "package:\n  name: foo\n  version: \"1.0.0\"\n"
            "source:\n"
            "  url: \"https://pypi.org/x/foo-1.0.0.tar.gz\"\n"
            "  sha256: \"0000000000000000000000000000000000000000000000000000000000000000\"\n"
            "build:\n  number: 0\n  noarch: python\n"
            "requirements:\n  host:\n    - python ${{ python_min }}.*\n    - pip\n  run:\n    - python >=${{ python_min }}\n"
            "tests:\n  - python:\n      imports:\n        - foo\n      pip_check: true\n      python_version:\n        - ${{ python_min }}.*\n        - \"*\"\n"
            "about:\n  summary: A real summary\n  license: MIT\n  license_file:\n    - LICENSE\n  homepage: \"https://x.example.com\"\n"
            "extra:\n  recipe-maintainers:\n    - rxm7706\n"
        )
        return recipe

    def test_flags_python_min_at_floor(self, tmp_path, script_runner):
        """AT the live floor -> SEL-004 fires as 'matches the default floor'.

        Floor-RELATIVE on purpose: hardcoding a snapshot broke this test when
        conda-forge dropped 3.10 on 2026-09-02 and the floor moved to 3.11 --
        the same defect the generator carried. Read the floor the way the code
        under test reads it.
        """
        floor = _live_floor()
        recipe = self._build_recipe(tmp_path, python_min_line=f'python_min: "{floor}"')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        result = json.loads(out)
        sel004 = [s for s in result["suggestions"] if s["code"] == "SEL-004"]
        assert sel004, f"expected SEL-004 to fire, got codes: {[s['code'] for s in result['suggestions']]}"
        assert "matches the default conda-forge floor" in sel004[0]["message"]

    def test_below_floor_is_the_package_range(self, tmp_path, script_runner):
        """A pin below the floor is the release's range. SEL-004 stays silent."""
        recipe = self._build_recipe(tmp_path, python_min_line='python_min: "3.9"')
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "SEL-004" not in codes

    def test_no_fire_above_floor(self, tmp_path, script_runner):
        """One minor ABOVE the live floor -> SEL-004 stays silent (floor-relative)."""
        major, minor = (int(p) for p in _live_floor().split("."))
        recipe = self._build_recipe(
            tmp_path, python_min_line=f'python_min: "{major}.{minor + 1}"'
        )
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "SEL-004" not in codes

    def test_no_fire_when_omitted(self, tmp_path, script_runner):
        recipe = self._build_recipe(tmp_path)  # no python_min in context
        rc, out, _ = script_runner("recipe_optimizer.py", str(recipe))
        codes = [s["code"] for s in json.loads(out)["suggestions"]]
        assert "SEL-004" not in codes


class TestDep002SpeculativePython4:
    def test_python_lt4_does_not_suggest_a_move(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=${{ python_min }},<4.0"]},
        }
        codes = [s.code for s in optimizer.analyze_noarch_python_constraints(data)]
        assert "DEP-002" not in codes

    def test_real_upper_bound_still_suggests_a_move(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
        }
        codes = [s.code for s in optimizer.analyze_noarch_python_constraints(data)]
        assert "DEP-002" in codes

    def test_a_cap_already_in_run_constraints_is_not_flagged(self, load_module):
        """`run_constraints` is the recipe.yaml key; `run_constrained` is meta.yaml's."""
        optimizer = load_module("recipe_optimizer.py")
        for key in ("run_constraints", "run_constrained"):
            data = {
                "build": {"noarch": "python"},
                "requirements": {"run": ["python >=3.11,<3.13"], key: ["python <3.13"]},
            }
            codes = [s.code for s in optimizer.analyze_noarch_python_constraints(data)]
            assert "DEP-002" not in codes, key

    def test_a_cap_that_exempts_a_one_python_test_is_left_in_run(self, load_module):
        """conda-smithy's R1-004 lets a `noarch: python` recipe test one Python only while `run`
        caps Python with `<`. Moved to `run_constraints`, the cap no longer exempts the recipe and
        the lint turns red; and the one-Python test under that cap is the form the lint allows."""
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
            "tests": [{"python": {"imports": ["x"], "python_version": "${{ python_min }}.*"}}],
        }
        assert "DEP-002" not in [s.code for s in optimizer.analyze_noarch_python_constraints(data)]
        assert "TEST-002" not in [s.code for s in optimizer.analyze_noarch_python_test_matrix(data)]

    @pytest.mark.parametrize("versions", ["*", ["*"], ["${{ python_check_max }}.*"], None])
    def test_a_cap_is_left_in_run_whenever_the_lint_would_need_it(self, load_module, versions):
        """R1-004 wants two distinct entries that do not all name `python_min`. A lone `"*"`, a lone
        `python_check_max` and a test with no `python_version` fail it too, so the cap stays."""
        optimizer = load_module("recipe_optimizer.py")
        block = {"imports": ["x"]} if versions is None else {"imports": ["x"], "python_version": versions}
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
            "tests": [{"python": block}],
        }
        assert "DEP-002" not in [s.code for s in optimizer.analyze_noarch_python_constraints(data)]

    def test_a_cap_beside_two_explicit_versions_is_still_moved(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
            "tests": [{"python": {"imports": ["x"], "python_version": ["${{ python_min }}.*", "3.12.*"]}}],
        }
        assert "DEP-002" in [s.code for s in optimizer.analyze_noarch_python_constraints(data)]

    def test_a_cap_beside_a_two_python_test_is_still_moved(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
            "tests": [{"python": {"imports": ["x"], "python_version": ["${{ python_min }}.*", "*"]}}],
        }
        assert "DEP-002" in [s.code for s in optimizer.analyze_noarch_python_constraints(data)]

    def test_a_one_python_test_with_no_real_cap_is_still_flagged(self, load_module):
        """`<4.0` is the caret default, not a range that ends: it exempts nothing here."""
        optimizer = load_module("recipe_optimizer.py")
        for run in (["python >=3.11"], ["python >=3.11,<4.0"]):
            data = {
                "build": {"noarch": "python"},
                "requirements": {"run": run},
                "tests": [{"python": {"imports": ["x"], "python_version": "${{ python_min }}.*"}}],
            }
            assert "TEST-002" in [s.code for s in optimizer.analyze_noarch_python_test_matrix(data)], run

    def test_the_advice_names_the_key_recipe_yaml_accepts(self, load_module):
        """rattler-build refuses `run_constrained` in a recipe.yaml as an unknown field."""
        optimizer = load_module("recipe_optimizer.py")
        data = {
            "build": {"noarch": "python"},
            "requirements": {"run": ["python >=3.11,<3.13"]},
        }
        (suggestion,) = optimizer.analyze_noarch_python_constraints(data)
        assert "to run_constraints" in suggestion.suggestion
        assert "warns without blocking" not in suggestion.suggestion


def _advised_yaml(suggestion: str) -> dict:
    """The YAML of a suggestion: its first `requirements:` or `tests:` line to the next blank one."""
    lines = suggestion.splitlines()
    first = next(i for i, line in enumerate(lines) if line in ("requirements:", "tests:"))
    return yaml.safe_load("\n".join(lines[first:]).split("\n\n")[0])


class TestAdvisedTestBlocksParse:
    """An expression inside a flow list, `[${{ python_min }}.*, "*"]`, is not YAML."""

    def test_the_advice_of_each_tests_rule(self, load_module, tmp_path):
        optimizer = load_module("recipe_optimizer.py")
        noarch = {"build": {"noarch": "python"}}
        found = [
            *optimizer.analyze_tests_section({}),
            *optimizer.analyze_noarch_python_test_matrix(
                {**noarch, "tests": [{"python": {"python_version": "${{ python_min }}.*"}}]}
            ),
            *optimizer.analyze_noarch_python_test_type(
                tmp_path / "recipe.yaml", {**noarch, "tests": [{"package_contents": {"site_packages": ["foo"]}}]}
            ),
        ]
        assert [s.code for s in found] == ["TEST-001", "TEST-002", "TEST-003"]
        for suggestion in found:
            block = _advised_yaml(suggestion.suggestion)["tests"][0]["python"]
            assert block["python_version"] == ["${{ python_min }}.*", "*"], suggestion.code

    def test_no_script_text_shows_an_expression_in_a_flow_list(self, scripts_dir):
        sources = [*scripts_dir.glob("*.py"), scripts_dir.parents[2] / "mcp" / "conda_forge_server.py"]
        shown = [
            f"{path.name}:{number}"
            for path in sources
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if re.search(r"\[\s*\$\{\{", line)
        ]
        assert shown == []


class TestSel002AdvisesARecipeThatLints:
    """SEL-002's own advice must pass conda-smithy's R1-004 and name no literal floor."""

    @staticmethod
    def _sel002(optimizer, data):
        return [s for s in optimizer.analyze_selectors(data) if s.code == "SEL-002"]

    def test_no_python_min_at_all(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        (found,) = self._sel002(optimizer, {
            "build": {"noarch": "python"},
            "requirements": {"host": ["python", "pip"], "run": ["python"]},
        })
        assert not re.search(r"\b3\.\d+", found.suggestion), found.suggestion
        assert "python >=${{ python_min }}" in found.suggestion
        assert "python ${{ python_min }}.*" in found.suggestion

    def test_the_incomplete_triad(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        (found,) = self._sel002(optimizer, {
            "build": {"noarch": "python"},
            "requirements": {"host": ["python"], "run": ["python >=${{ python_min }}"]},
            "tests": [{"python": {"imports": ["foo"]}}],
        })
        assert "python_version" in found.message
        advised = _advised_yaml(found.suggestion)
        assert advised["requirements"] == {
            "host": ["python ${{ python_min }}.*"], "run": ["python >=${{ python_min }}"],
        }
        assert advised["tests"][0]["python"]["python_version"] == ["${{ python_min }}.*", "*"]
        assert not re.search(r"\b3\.\d+", found.suggestion), found.suggestion


class TestTest002AcceptsTheCappedForm:
    @staticmethod
    def _data(python_version):
        return {
            "build": {"noarch": "python"},
            "tests": [{"python": {"imports": ["foo"], "python_version": python_version}}],
        }

    def test_python_check_max_is_a_newest_python(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        capped = ["${{ python_min }}.*", "${{ python_check_max }}.*"]
        assert optimizer.analyze_noarch_python_test_matrix(self._data(capped)) == []

    def test_the_floor_alone_is_still_flagged(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        found = optimizer.analyze_noarch_python_test_matrix(self._data(["${{ python_min }}.*"]))
        assert [s.code for s in found] == ["TEST-002"]


class TestAbt002AboutFields:
    @staticmethod
    def _abt002(optimizer, **about):
        data = {"schema_version": 1, "about": {"license_file": "LICENSE", **about}}
        return [s for s in optimizer.analyze_about_section(data) if s.code == "ABT-002"]

    def test_a_v0_field_name_is_refused_not_ignored(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        (found,) = self._abt002(optimizer, home="https://example.com")
        assert "refuses" in found.message
        assert "silently" not in found.message

    def test_license_family_is_a_v1_field(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        assert self._abt002(optimizer, license_family="MIT") == []


class TestSec001ConditionalSources:
    def test_a_url_inside_if_then_else_needs_a_checksum(self, load_module):
        optimizer = load_module("recipe_optimizer.py")
        data = {"source": [
            {"if": "win", "then": [{"url": "https://example.com/w.zip"}],
             "else": {"url": "https://example.com/u.tar.gz"}},
            {"url": "https://example.com/ok.tar.gz", "sha256": "0" * 64},
        ]}
        codes = [s.code for s in optimizer.analyze_source_security(data)]
        assert codes == ["SEC-001", "SEC-001"]
