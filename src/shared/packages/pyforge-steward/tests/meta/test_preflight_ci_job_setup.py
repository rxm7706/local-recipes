"""steward Story 169.1 (STEWRD-CAP-208): ``preflight.CI_LANE_SETUP`` is what the workflows say.

A lane installs and sets what its CI job installs and sets before it, so a test that skips when an install is missing
does not skip locally where CI would fail it. The table is declared once, in ``preflight.py``; this module derives it
from ``.github/workflows/*.yml`` and fails when the two differ, either way:

* each step whose ``run`` holds ``pixi run [--frozen|--locked] -e <environment> <task>`` of a ``pr-preflight-lanes``
  lane is the lane's step;
* an earlier step of the same job that runs a lane whose task ends ``-install`` is a lane the job runs before it;
* each value of the lane step's own ``env:`` that holds no ``${{ }}`` expression is a variable the job sets for it.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from typing import Any

import pytest
import yaml

from pyforge.steward import preflight

# Reads the workflows and pixi.toml, outside the package.
pytestmark = pytest.mark.live_tree

REPO = Path(__file__).resolve().parents[6]
_PIXI_RUN = re.compile(r"pixi\s+run(?:\s+--(?:frozen|locked))*\s+-e\s+(\S+)\s+([A-Za-z0-9][\w.-]*)")


def derive(
    workflows: list[dict[str, Any]], lanes: set[tuple[str, str]]
) -> dict[tuple[str, str], preflight.CiLaneSetup]:
    table: dict[tuple[str, str], preflight.CiLaneSetup] = {}
    for workflow in workflows:
        for job in (workflow.get("jobs") or {}).values():
            installs: list[tuple[str, str]] = []
            for step in job.get("steps") or []:
                for environment, task in _PIXI_RUN.findall(str(step.get("run", ""))):
                    key = (task, environment)
                    if key not in lanes:
                        continue
                    if task.endswith("-install"):
                        installs.append(key)
                        continue
                    env = tuple(
                        sorted((str(k), str(v)) for k, v in (step.get("env") or {}).items() if "${{" not in str(v))
                    )
                    if installs or env:
                        table[key] = preflight.CiLaneSetup(needs=tuple(installs), env=env)
    return table


def _workflows() -> list[dict[str, Any]]:
    return [
        yaml.safe_load(path.read_text(encoding="utf-8"))
        for path in sorted((REPO / ".github" / "workflows").glob("*.yml"))
    ]


def _lane_keys() -> set[tuple[str, str]]:
    pixi = tomllib.loads((REPO / "pixi.toml").read_text(encoding="utf-8"))
    return {
        (lane.task, lane.environment) for lane in preflight.list_preflight_lanes(pixi, invoking_env="pyforge-guild")
    }


def test_the_table_is_what_the_workflows_say() -> None:
    assert derive(_workflows(), _lane_keys()) == preflight.CI_LANE_SETUP


def test_herald_s_live_lane_installs_docs_site_and_requires_it() -> None:
    """The row the 2026-12-20 gap named: herald's built-site tests skip without the install unless required."""
    setup = preflight.CI_LANE_SETUP[("pyforge-herald-live-test", "pyforge-herald")]
    assert setup.needs == ((preflight.DOCS_SITE_INSTALL_TASK, "site"),)
    assert dict(setup.env) == {"HERALD_DOCS_SITE_REQUIRED": "1"}


def test_the_derivation_reads_an_install_step_and_a_literal_env_and_nothing_else() -> None:
    lanes = {("t-install", "e"), ("t", "e"), ("u", "e")}
    workflow = {
        "jobs": {
            "j": {
                "steps": [
                    {"run": "pixi run --frozen -e e t-install"},
                    {"run": "pixi run --frozen -e e t", "env": {"A": "1", "TMPDIR": "${{ runner.temp }}"}},
                ]
            },
            "k": {"steps": [{"run": "pixi run -e e u"}, {"run": "pixi run -e e not-a-lane", "env": {"B": "2"}}]},
        }
    }
    assert derive([workflow], lanes) == {
        ("t", "e"): preflight.CiLaneSetup(needs=(("t-install", "e"),), env=(("A", "1"),)),
    }
