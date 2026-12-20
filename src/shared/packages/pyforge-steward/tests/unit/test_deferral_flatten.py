"""Flatten collision names."""

from pathlib import Path

import pytest

from pyforge.steward.provision import (
    CondaInstallBackend,
    _flatten_container_names,
    _flatten_nested_skill_dirs,
)


def test_flatten_container_names_are_separate_from_the_leaves(tmp_path: Path) -> None:
    share = tmp_path / "share"
    workflows = share / "workflows" / "testarch" / "a-skill"
    workflows.mkdir(parents=True)
    backend = CondaInstallBackend(
        installer="bmad-tea-install",
        share_package="bmad-method",
        skill_source_dirs=("workflows",),
        flatten_nested_dirs=("workflows",),
    )
    assert _flatten_container_names(backend, share_root=share) == ("testarch",)


def test_a_repeated_flatten_leaf_is_refused(tmp_path: Path) -> None:
    share = tmp_path / "share"
    for container in ("one", "two"):
        (share / "workflows" / container / "same-skill").mkdir(parents=True)
    backend = CondaInstallBackend(
        installer="bmad-tea-install",
        share_package="bmad-method",
        flatten_nested_dirs=("workflows",),
    )
    dest = tmp_path / "skills"
    (dest / "one" / "same-skill").mkdir(parents=True)
    (dest / "two" / "same-skill").mkdir(parents=True)
    with pytest.raises(RuntimeError, match="more than one flatten container"):
        _flatten_nested_skill_dirs("tea", backend, share_root=share, dest=dest)


def test_a_text_field_returned_as_single_select_is_refused() -> None:
    from types import SimpleNamespace

    from pyforge.steward.sync import SyncConfigError, _refuse_single_select_where_text_is_configured

    config = SimpleNamespace(
        github_link_field_id="F1",
        github_status_field_id="F2",
        github_baseline_field_id="F3",
    )
    with pytest.raises(SyncConfigError, match="field F2 is single-select, expected TEXT"):
        _refuse_single_select_where_text_is_configured(config, {}, {"F2": "Done"})
