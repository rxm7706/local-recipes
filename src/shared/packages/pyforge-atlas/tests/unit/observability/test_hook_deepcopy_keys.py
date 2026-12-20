"""A hand-written deepcopy must keep every attribute the constructor set."""

from __future__ import annotations

import copy

import pytest

from pyforge.atlas.admission import RunAdmissionHooks
from pyforge.atlas.observability import AtlasObservabilityHooks
from pyforge.atlas.validation import DataValidationHooks


@pytest.mark.parametrize(
    "hook",
    [AtlasObservabilityHooks(), RunAdmissionHooks(), DataValidationHooks()],
)
def test_deepcopy_keeps_the_same_attribute_names(hook):
    assert set(vars(copy.deepcopy(hook))) == set(vars(hook))
