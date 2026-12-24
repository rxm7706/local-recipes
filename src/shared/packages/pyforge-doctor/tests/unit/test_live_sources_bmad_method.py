"""Story 58.2 (DOCTOR-CAP-97) -- the live-tree half of ``test_sources_bmad_method.py``.

The GitHub fallback is proven here on the repository's own ``recipes/<name>/recipe.yaml`` (story 41.4, DW-FU-15-1-2);
every test that builds its own tree stays in the package half (``test_sources_bmad_method.py``). ``urlopen`` is
replaced, so nothing here reaches the network.
"""

from __future__ import annotations

import io
import json
import tomllib
from pathlib import Path

import pytest

from pyforge.doctor.models import DoctorStatus
from pyforge.doctor.sources import bmad_method

# Story 117.4 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


# --- story 41.4: the real recipes' GitHub mapping (DW-FU-15-1-2) ---------------

#: The npm-invisible suite packages the GitHub fallback exists for, with the
#: owner/repo each real recipe must map to.
_LIVE_GITHUB_MAPPED = {
    "bmad-loop": "bmad-code-org/bmad-loop",
    "bmad-builder": "bmad-code-org/bmad-builder",
    "bmad-creative-intelligence-suite": "bmad-code-org/bmad-module-creative-intelligence-suite",
    "bmad-method-test-architecture-enterprise": "bmad-code-org/bmad-method-test-architecture-enterprise",
    "bmad-method-wds-expansion": "bmad-code-org/bmad-method-wds-expansion",
    "bmad-eval-quality": "bmad-code-org/bmad-eval-quality",
}


@pytest.mark.parametrize(("package", "owner_repo"), sorted(_LIVE_GITHUB_MAPPED.items()))
def test_the_real_recipe_resolves_through_the_github_fallback(
    monkeypatch: pytest.MonkeyPatch, package: str, owner_repo: str
) -> None:
    repo_root = Path(__file__).resolve().parents[6]
    recipe = repo_root / "recipes" / package / "recipe.yaml"
    # The live half runs only where the tree exists: an absent recipe is a failure, never a silent skip.
    assert recipe.is_file(), f"{recipe} is missing: the live-tree half needs the repository's own recipes"
    seen: list[str] = []

    def _urlopen(url: str, timeout: float | None = None) -> io.BytesIO:
        seen.append(url)
        return io.BytesIO(json.dumps({"tag_name": "v9.9.9"}).encode())

    monkeypatch.setattr(bmad_method.urllib.request, "urlopen", _urlopen)

    assert bmad_method._github_owner_repo(repo_root, package) == owner_repo
    assert bmad_method._resolve_upstream_latest(package, repo_root, timeout=1.0) == (9, 9, 9)
    assert seen == [f"https://api.github.com/repos/{owner_repo}/releases/latest"]


# --- doctor Story 83.9: the check reads this tree's lock, not the v6 manifest ----


def test_the_check_on_this_tree_reads_the_skills_lock_and_names_no_manifest_yaml(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Story 83.9 And: on the execution branch the check names no manifest.yaml and is not a gather failure; the
    # installed version it compares is the oldest ref the tracked lock holds a BMAD-METHOD skill at. The network is
    # refused, so the upstream half degrades silently.
    repo_root = Path(__file__).resolve().parents[6]
    lock = json.loads((repo_root / "skills-lock.json").read_text(encoding="utf-8"))["skills"]
    refs = {entry["ref"] for entry in lock.values() if entry["source"] == "bmad-code-org/BMAD-METHOD"}
    assert refs, "the tracked lock names no BMAD-METHOD skill"

    def _refuse(*args: object, **kwargs: object):
        raise OSError("network refused in the live-tree half")

    monkeypatch.setattr(bmad_method.urllib.request, "urlopen", _refuse)

    for offline in (True, False):
        findings = bmad_method.gather(repo_root, offline=offline)
        assert not [f.message for f in findings if "manifest.yaml" in f.message]
        assert not [f.check for f in findings if "exception" in f.evidence or f.evidence.get("unevaluable")]
        drift = next(f for f in findings if f.check == "bmad-method-version-drift")
        assert set(drift.evidence["locked_refs"].values()) <= refs
        assert (
            drift.evidence["installed"]
            == min((tuple(int(part) for part in ref.lstrip("v").split(".")), ref.lstrip("v")) for ref in refs)[1]
        )


# --- steward Story 173.1: Skill Forge is compared with upstream at its module-set row's tag -------------------------


def test_skill_forge_on_this_tree_is_compared_with_upstream_at_its_row_s_ref(monkeypatch: pytest.MonkeyPatch) -> None:
    # The version expected is the module set's row, the one read is the lock's, and neither is written here. Upstream
    # answers one major above the row for Skill Forge and nothing for any other member, so the one comparison made is
    # Skill Forge's.
    repo_root = Path(__file__).resolve().parents[6]
    package = "bmad-module-skill-forge"
    module_set = tomllib.loads((repo_root / "docs/governance/bmad-module-set.toml").read_text(encoding="utf-8"))
    (row,) = [row for row in module_set["source"] if row["repo"] == f"armelhbobdad/{package}"]
    version = row["ref"].removeprefix("v")
    newer = (int(version.split(".")[0]) + 1, 0, 0)
    asked: list[str] = []

    def _latest(name: str, target: Path, *, timeout: float | None = None) -> tuple[int, int, int] | None:
        asked.append(name)
        return newer if name == package else None

    def _refuse(*args: object, **kwargs: object):
        raise OSError("network refused in the live-tree half")

    monkeypatch.setattr(bmad_method, "_resolve_upstream_latest", _latest)
    monkeypatch.setattr(bmad_method.urllib.request, "urlopen", _refuse)

    lock = bmad_method._read_skills_lock(repo_root)
    installed = bmad_method._installed_suite_versions(repo_root, (package,), lock)
    assert installed[package][1] == version

    findings = bmad_method.gather(repo_root)
    assert package in asked
    drift = [f for f in findings if f.check == "bmad-suite-upstream-drift"]
    assert [(f.status, f.evidence["package"], f.evidence["installed"]) for f in drift] == [
        (DoctorStatus.WARN, package, version)
    ]
