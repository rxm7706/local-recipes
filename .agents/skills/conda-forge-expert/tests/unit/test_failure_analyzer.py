"""Unit tests for failure_analyzer.py."""
from __future__ import annotations

import json

import pytest


class TestFailureAnalyzer:
    def test_unmatched_log_returns_structured_no_match(
        self, script_runner, error_logs_dir
    ):
        rc, out, _ = script_runner(
            "failure_analyzer.py", str(error_logs_dir / "unmatched.log")
        )
        # Exit non-zero per docs ("1 = no match or error")
        result = json.loads(out)
        assert result["success"] is False
        assert "ERROR_LIBRARY contains" in result.get("hint", "") + result.get("error", "")

    def test_first_only_flag_runs(self, script_runner, error_logs_dir):
        """Smoke: --first-only should still produce JSON (no crash)."""
        rc, out, err = script_runner(
            "failure_analyzer.py", "--first-only",
            str(error_logs_dir / "unmatched.log"),
        )
        # Either matched (exit 0) or unmatched (exit 1) — either way, JSON
        try:
            json.loads(out)
        except json.JSONDecodeError:
            raise AssertionError(
                f"failure_analyzer didn't emit JSON. out={out}\nerr={err}"
            )

    def test_stdin_mode(self, script_runner):
        """The '-' logfile arg reads stdin."""
        rc, out, _ = script_runner(
            "failure_analyzer.py", "-",
            input_text="some unstructured text\n",
        )
        # Either match (rc=0) or no-match (rc=1); must produce JSON
        json.loads(out)


# The error block rattler-build 0.81.0 printed for one broken recipe each, run on
# 2026-12-23 (paths shortened). None of them matched a pattern before that day.
_REAL_ERRORS = {
    "checksum": (
        "SHA256_MISMATCH",
        'Error:   × sha256 checksum validation failed for "/work/out/\n  │ src_cache/5e103ad7dc927411_src.txt"\n'
        "  │   expected:\n  │ 0000000000000000000000000000000000000000000000000000000000000000\n",
    ),
    "licence": ("LICENSE_FILE_MISSING", "Error:   × The following license files were not found: LICENSE\n"),
    "template": (
        "RATTLER_TEMPLATE_UNDEFINED",
        "Error:   × Failed to render recipe with variants\n"
        "  ╰─▶ Jinja template error: Template rendering failed: undefined value (in\n"
        "      <string>:1) (template: python ${{ nope }})\n",
    ),
    "unknown field": (
        "RATTLER_YAML_PARSE_ERROR",
        "Error:   × Failed to parse recipe\n  ╰─▶ invalid value for 'build': unknown field 'env'\n",
    ),
    "missing field": (
        "RATTLER_YAML_PARSE_ERROR",
        "Error:   × Failed to parse recipe\n  ╰─▶ missing required field 'version'\n",
    ),
    "bad yaml": (
        "RATTLER_YAML_PARSE_ERROR",
        "Error:   × Failed to parse recipe\n"
        "  ╰─▶ parse error: Failed to parse YAML: 4:10: illegal placement of ':'\n      indicator\n",
    ),
    "bad test": (
        "RATTLER_YAML_PARSE_ERROR",
        "Error:   × Failed to parse recipe\n"
        "  ╰─▶ invalid value for 'test': missing test type field (python, perl, r,\n",
    ),
    "script": ("BUILD_SCRIPT_FAILED", "Script execution failed.\nError:   × Script failed to execute\n"),
    "unknown command": (
        "BUILD_SCRIPT_FAILED",
        "$SRC_DIR/conda_build.sh: line 13: build_lib: command not found\n"
        "Script execution failed.\nError:   × Script failed to execute\n",
    ),
    "solver": (
        "SOLVE_NO_CANDIDATES",
        "Error:   × Failed to resolve dependencies\n"
        "  ╰─▶ Cannot solve the request because of: No candidates were found for does-\n      not-exist *.\n",
    ),
    "windows symlink": (
        "WINDOWS_SYMLINK",
        "Error:   × Package winsym contains symlinks which are not supported on most Windows\n"
        "  │ systems:\n  │   - g\n  │ To allow symlinks, use the --allow-symlinks-on-windows flag.\n",
    ),
    "overlinking": (
        "OVERLINKING",
        'Error:   × linking check error: Overlinking against: libselinux.so.1 (file: "bin/\n  │ myls")\n',
    ),
    "test script": (
        "BUILD_SCRIPT_FAILED",
        "Error:   × Test failed\n  ╰─▶ failed to run test: IO Error: Script failed with status 1\n"
        "      Script execution failed.\n",
    ),
}


# What rattler-build 0.81.0 printed on 2026-12-23 for an `if:` or `skip:` it could not use. A syntax
# error stops the parse, so the parse pattern names it as well.
_SELECTOR = "RATTLER_SELECTOR_SYNTAX_ERROR"
_SELECTOR_ERRORS = {
    "unknown name": (
        [_SELECTOR],
        "Error:   × Failed to render recipe with variants\n"
        "  ╰─▶ Jinja template error: undefined variable in condition 'windoze'\n",
    ),
    "v0 form": (
        [_SELECTOR],
        "Error:   × Failed to render recipe with variants\n"
        "  ╰─▶ Jinja template error: Failed to evaluate condition 'py<310': undefined\n"
        "      value (in <expression>:1)\n",
    ),
    "if syntax": (
        ["RATTLER_YAML_PARSE_ERROR", _SELECTOR],
        "Error:   × Failed to parse recipe\n"
        "  ╰─▶ Jinja template error: Failed to parse if: Failed to parse Jinja\n"
        "      expression: syntax error: unexpected end of input, expected expression\n"
        "      (in <expression>:1)\n",
    ),
    "skip syntax": (
        ["RATTLER_YAML_PARSE_ERROR", _SELECTOR],
        "Error:   × Failed to parse recipe\n"
        "  ╰─▶ Jinja template error: invalid `skip` expression: Failed to parse Jinja\n"
        "      expression: syntax error: unexpected input after expression (in\n      <expression>:1)\n",
    ),
}


class TestRealRattlerBuildErrors:
    @pytest.mark.parametrize("case", _REAL_ERRORS)
    def test_the_error_is_classified(self, load_module, case):
        expected, log = _REAL_ERRORS[case]
        found = [m["error_class"] for m in load_module("failure_analyzer.py").analyze_log(log)]
        assert found == [expected]

    @pytest.mark.parametrize("case", _SELECTOR_ERRORS)
    def test_a_selector_error_is_classified(self, load_module, case):
        expected, log = _SELECTOR_ERRORS[case]
        found = load_module("failure_analyzer.py").analyze_log(log)
        assert [m["error_class"] for m in found] == expected
        assert "match(python" in found[-1]["suggestion"]["comment"]

    def test_the_symlink_error_is_found_when_a_long_name_wraps_the_line(self, load_module):
        log = (
            "Error:   × Package a-package-with-a-rather-long-name contains symlinks which are not\n"
            "  │ supported on most Windows systems:\n  │   - g\n"
        )
        found = [m["error_class"] for m in load_module("failure_analyzer.py").analyze_log(log)]
        assert found == ["WINDOWS_SYMLINK"]


class TestAdviceIsTrueForTheInstalledRattlerBuild:
    @staticmethod
    def _texts(mod):
        return {
            p.name: " ".join([p.diagnosis, *(str(v) for v in p.suggestion.values())])
            for p in mod.ERROR_LIBRARY
        }

    def test_strings_rattler_build_never_prints_have_no_pattern(self, load_module):
        names = set(self._texts(load_module("failure_analyzer.py")))
        assert not names & {
            "RATTLER_VIRTUAL_PACKAGE_IN_RUN",
            "RATTLER_ENV_VAR_NOT_AVAILABLE",
            "RATTLER_STRICT_ISOLATION_GENERIC",
        }

    def test_no_text_says_that_isolation_blocks_the_network(self, load_module):
        """Only `--sandbox` does, and it is off by default."""
        texts = self._texts(load_module("failure_analyzer.py"))
        assert "--sandbox" in texts["NETWORK_ACCESS_BLOCKED"]
        for name, text in texts.items():
            assert "isolation mode blocks" not in text, name
            assert "Never run 'pip" not in text, name

    def test_no_text_puts_a_version_on_the_osx_virtual_package(self, load_module):
        """conda-forge's lint refuses it; the way is `c_stdlib_version`."""
        texts = self._texts(load_module("failure_analyzer.py"))
        assert "c_stdlib_version" in texts["MACOS_DEPLOYMENT_TARGET_TOO_LOW"]
        for name, text in texts.items():
            assert "__osx >=" not in text, name
            if name != "RATTLER_YAML_PARSE_ERROR":  # it names both as the mistake
                assert "run_constrained" not in text, name
                assert "build.env" not in text, name
