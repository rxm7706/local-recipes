"""Regression guard for `_read_conda_forge_python_floor`'s repo-root resolution.

Rule-2 retro (Story 5.5): the function resolved `repo_root` one level
shallow (`Path(__file__).resolve().parents[3]`, landing on `.claude/`
instead of the monorepo root), so
`repo_root / ".pixi/envs/local-recipes/conda_build_config.yaml"` could
never exist on any real checkout, and the function silently fell back to
the hardcoded default on every call — SEL-004 never actually worked. The
function now resolves through the shared `_paths.get_repo_root()`.
"""
from __future__ import annotations


class TestReadCondaForgePythonFloor:
    def test_reads_the_real_pinning_file_at_the_true_repo_root(
        self, load_module, tmp_path, monkeypatch
    ):
        """Point the shared helper at a fake repo root containing a real
        pinning file one level shallower than the old (buggy) resolution
        would have looked — proves the fixed depth, not just "returns a
        string"."""
        paths = load_module("_paths.py")
        pinning_dir = tmp_path / ".pixi" / "envs" / "local-recipes"
        pinning_dir.mkdir(parents=True)
        (pinning_dir / "conda_build_config.yaml").write_text(
            "python_min:\n  - 3.13\n"
        )
        monkeypatch.setattr(paths, "get_repo_root", lambda: tmp_path)

        optimizer = load_module("recipe_optimizer.py")
        result = optimizer._read_conda_forge_python_floor()
        assert result == "3.13"

    def test_falls_back_to_default_when_pinning_file_absent(
        self, load_module, tmp_path, monkeypatch
    ):
        """The real pinning file's first `python_min` entry happens to equal
        `_DEFAULT_CONDA_FORGE_PYTHON_FLOOR`, so asserting against the default
        alone cannot distinguish "fell back" from "read the real file" — the
        test would pass even if the monkeypatch silently failed to apply.
        Re-point the default at a sentinel so only the fallback path can
        produce it."""
        paths = load_module("_paths.py")
        monkeypatch.setattr(paths, "get_repo_root", lambda: tmp_path)
        optimizer = load_module("recipe_optimizer.py")
        monkeypatch.setattr(
            optimizer, "_DEFAULT_CONDA_FORGE_PYTHON_FLOOR", "0.0-sentinel"
        )
        result = optimizer._read_conda_forge_python_floor()
        assert result == "0.0-sentinel"

    def test_falls_back_to_default_when_repo_root_unresolvable(
        self, load_module, monkeypatch
    ):
        """Regression guard: `get_repo_root()` returning None (a resolution
        failure) must degrade to the documented default, not raise — this is
        the specific resilience `recipe_optimizer.py` had before switching to
        the shared `_paths` helper (a bare `repo_root / "..."` on `None`
        would otherwise raise `TypeError`)."""
        paths = load_module("_paths.py")
        monkeypatch.setattr(paths, "get_repo_root", lambda: None)
        optimizer = load_module("recipe_optimizer.py")
        # Sentinel for the same reason as the test above: the real file's
        # value equals the default, so a plain default-comparison could not
        # fail.
        monkeypatch.setattr(
            optimizer, "_DEFAULT_CONDA_FORGE_PYTHON_FLOOR", "0.0-sentinel"
        )
        result = optimizer._read_conda_forge_python_floor()
        assert result == "0.0-sentinel"


_SENTINEL = "0.0-sentinel"


def _floor_from_pinning(load_module, tmp_path, monkeypatch, pinning_text):
    """Run `_read_conda_forge_python_floor` against a pinning file we wrote.

    The default floor is re-pointed at a sentinel, so a result equal to it can
    only come from the fallback path, never from a coincidentally equal read.
    """
    paths = load_module("_paths.py")
    pinning_dir = tmp_path / ".pixi" / "envs" / "local-recipes"
    pinning_dir.mkdir(parents=True)
    (pinning_dir / "conda_build_config.yaml").write_text(pinning_text)
    monkeypatch.setattr(paths, "get_repo_root", lambda: tmp_path)
    optimizer = load_module("recipe_optimizer.py")
    monkeypatch.setattr(
        optimizer, "_DEFAULT_CONDA_FORGE_PYTHON_FLOOR", _SENTINEL
    )
    return optimizer._read_conda_forge_python_floor()


class TestSelectorGatedPythonMin:
    """DW-5-5-4: conda-forge-pinning writes `python_min:` items behind
    conda-build selectors (`- '3.14'  # [(win and arm64) or riscv64]`). The
    reader must not take a selector-gated item for the floor, because the
    optimizer would then report a platform-specific value as the floor for
    every recipe.
    """

    def test_selector_gated_first_item_is_skipped_for_the_plain_one(
        self, load_module, tmp_path, monkeypatch
    ):
        result = _floor_from_pinning(
            load_module,
            tmp_path,
            monkeypatch,
            "python_min:\n  - 3.9  # [py<310]\n  - 3.12\n",
        )
        assert result == "3.12"

    def test_plain_first_item_is_returned(
        self, load_module, tmp_path, monkeypatch
    ):
        result = _floor_from_pinning(
            load_module,
            tmp_path,
            monkeypatch,
            "python_min:\n  - 3.13\n  - '3.14'  # [win and arm64]\n",
        )
        assert result == "3.13"

    def test_all_items_gated_returns_the_default_floor(
        self, load_module, tmp_path, monkeypatch
    ):
        """The shape of the real pinning file: both items carry a selector, and
        comment lines sit between the key and the first item."""
        result = _floor_from_pinning(
            load_module,
            tmp_path,
            monkeypatch,
            "python_min:\n"
            "  # minimum supported python version per CFEP-25\n"
            "  # bump to next minor version when we drop python versions\n"
            "  - '3.11'             # [not ((win and arm64) or riscv64)]\n"
            "  - '3.14'             # [(win and arm64) or riscv64]\n"
            "is_freethreading:\n"
            "  - false\n",
        )
        assert result == _SENTINEL

    def test_a_gated_list_does_not_read_into_the_next_key(
        self, load_module, tmp_path, monkeypatch
    ):
        """After the last `python_min` item the scan stops; the next key's list
        items must never be taken for the floor."""
        result = _floor_from_pinning(
            load_module,
            tmp_path,
            monkeypatch,
            "python_min:\n  - 3.9  # [py<310]\nnext_key:\n  - 3.12\n",
        )
        assert result == _SENTINEL

    def test_an_indented_python_min_key_is_not_the_top_level_key(
        self, load_module, tmp_path, monkeypatch
    ):
        """Only a column-0 `python_min:` is the pinning's key; a nested one in an
        earlier block must not win."""
        result = _floor_from_pinning(
            load_module,
            tmp_path,
            monkeypatch,
            "other:\n  python_min:\n    - 3.7\npython_min:\n  - 3.12\n",
        )
        assert result == "3.12"
