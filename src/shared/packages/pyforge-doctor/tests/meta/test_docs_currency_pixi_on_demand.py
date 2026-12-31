"""Story 243.2: docs-currency skips stale pixi-derived pages while derived registries are on.

The module names tracked pixi page and generator paths, so it is marked ``live_tree``.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
import yaml

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import docs_currency

pytestmark = pytest.mark.live_tree

_POINTER_PAGE = {
    "path": "tutorials/README.md",
    "quadrant": "tutorials",
    "owner": "fleet",
    "kind": "pointer",
}


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True)
    return result.stdout


def _init_repo(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    _git(repo, "init", "-q", "--initial-branch=main")
    _git(repo, "config", "user.email", "doctor-test@example.com")
    _git(repo, "config", "user.name", "Doctor Test")
    _git(repo, "config", "commit.gpgsign", "false")
    _git(repo, "config", "core.hooksPath", "/dev/null")


def _commit_all(repo: Path, message: str) -> None:
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", message)


def _write_map_yaml(repo: Path, pages: list[dict]) -> None:
    docs = repo / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "map.yaml").write_text(
        yaml.safe_dump({"schema_version": 1, "pages": pages}, sort_keys=False),
        encoding="utf-8",
    )


def _write_map_md(repo: Path, registry_section: str | None) -> None:
    docs = repo / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    body = "# map\n\nsome narrative\n\n## Page registry (generated)\n\n"
    if registry_section is not None:
        body += "<!-- docs-map:registry:begin -->\n" + registry_section + "<!-- docs-map:registry:end -->\n"
    (docs / "MAP.md").write_text(body, encoding="utf-8")


def _write_page(repo: Path, rel: str, body: str) -> None:
    path = repo / "docs" / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")


def _write_generator_script(repo: Path, rel: str, *, exit_code: int) -> Path:
    path = repo / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"import sys\nsys.exit({exit_code})\n", encoding="utf-8")
    return path


def test_on_demand_pixi_pages_skip_generated_stale_when_derived_registries_are_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Story 243.2: while derived registries are on, stale pixi-derived pages are not a docs-currency finding."""
    monkeypatch.setattr(
        "pyforge.doctor.derived_registries.read_boolean",
        lambda key, default=False, **_: True if key == "pyforge.steward.derived_registries" else default,
    )
    _init_repo(tmp_path)
    pages = [
        _POINTER_PAGE,
        {
            "path": "how-to/pixi-tasks.md",
            "quadrant": "how-to",
            "owner": "steward",
            "kind": "generated",
            "generator": "scripts/docs_pixi_tasks.py",
        },
        {
            "path": "reference/environments.md",
            "quadrant": "reference",
            "owner": "steward",
            "kind": "generated",
            "generator": "scripts/docs_environments.py",
        },
    ]
    _write_map_yaml(tmp_path, pages)
    _write_map_md(tmp_path, docs_currency.render_map_registry(pages))
    _write_page(tmp_path, "how-to/pixi-tasks.md", "stale pixi tasks\n")
    _write_page(tmp_path, "reference/environments.md", "stale environments\n")
    _write_generator_script(tmp_path, "scripts/docs_pixi_tasks.py", exit_code=1)
    _write_generator_script(tmp_path, "scripts/docs_environments.py", exit_code=1)
    _commit_all(tmp_path, "seed")

    stale = [f for f in docs_currency.gather(tmp_path) if f.check == "docs-currency-generated-stale"]
    assert stale == []


def test_stale_pixi_pages_still_fail_docs_currency_when_derived_registries_are_off(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        "pyforge.doctor.derived_registries.read_boolean",
        lambda key, default=False, **_: False if key == "pyforge.steward.derived_registries" else default,
    )
    _init_repo(tmp_path)
    pages = [
        _POINTER_PAGE,
        {
            "path": "how-to/pixi-tasks.md",
            "quadrant": "how-to",
            "owner": "steward",
            "kind": "generated",
            "generator": "scripts/docs_pixi_tasks.py",
        },
    ]
    _write_map_yaml(tmp_path, pages)
    _write_map_md(tmp_path, docs_currency.render_map_registry(pages))
    _write_page(tmp_path, "how-to/pixi-tasks.md", "stale pixi tasks\n")
    doctor_script = _write_generator_script(tmp_path, "scripts/docs_pixi_tasks.py", exit_code=1)
    monkeypatch.setattr(
        docs_currency,
        "locate_checkout_script",
        lambda name: (
            doctor_script
            if name == "docs_pixi_tasks.py"
            else (_ for _ in ()).throw(FileNotFoundError(f"scripts/{name} not found"))
        ),
    )
    _commit_all(tmp_path, "seed")

    stale = [f for f in docs_currency.gather(tmp_path) if f.check == "docs-currency-generated-stale"]
    assert len(stale) == 1
    finding = stale[0]
    assert finding.status == DoctorStatus.FAIL
    assert finding.evidence["page"] == "docs/how-to/pixi-tasks.md"
