"""Marshal Story 139.13: the structure-graph benchmark's pinned navigation manifest names files of the converted tree.

``REPRESENTATIVE_NAVIGATION_PATHS`` names three story plans and one Spec companion in marshal's initiative folder
(the plans where the conversion left the v6 story specs, the companion where the fold put the Spec's folder), and the
benchmark's tracked artifact sits in the initiative's ``benchmarks/``. This module reads the real tree, so it runs in
the live-tree half; it hands no root to the code under test.
"""

from __future__ import annotations

from pathlib import Path

import pytest
from pyforge.core import planning_store

from pyforge.marshal.core import structure_graph_dispatch_benchmark as sg_bench

pytestmark = pytest.mark.live_tree

_REPO_ROOT = Path(__file__).resolve().parents[6]


def test_every_navigation_manifest_path_is_a_file_of_the_tree():
    missing = [path for path in sg_bench.REPRESENTATIVE_NAVIGATION_PATHS if not (_REPO_ROOT / path).is_file()]
    assert missing == []


def test_the_tracked_structure_graph_artifact_is_where_the_default_path_points():
    relative = sg_bench.default_artifact_path(Path(), "pyforge-marshal")
    assert relative.parent == planning_store.initiative_dir(Path(), "marshal") / "benchmarks"
    assert (_REPO_ROOT / relative).is_file()
