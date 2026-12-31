"""Story 27.1: structural oracle for the in-place Starlight docs shelf."""

from __future__ import annotations

import hashlib
import re
import tomllib
from pathlib import Path

import pytest

# Story 52.1 (STEWRD-CAP-175): this module reads the live tree outside its package, so it runs in the
# station's live-tree half (pyforge-<station>-live-test) and fires on what it reads, not on every edit of the package.
pytestmark = pytest.mark.live_tree


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (
            candidate / "src" / "shared" / "packages" / "pyforge-herald"
        ).is_dir():
            return candidate
    raise AssertionError("could not locate repo root")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def _parse_readme_checksums(readme: str) -> dict[str, str]:
    table: dict[str, str] = {}
    for line in readme.splitlines():
        match = re.match(r"^\| `([^`]+)` \| `([a-f0-9]{64})` \|", line)
        if match:
            table[match.group(1)] = match.group(2)
    return table


def test_docs_site_symlink_targets_repo_docs() -> None:
    root = _repo_root()
    link = root / "docs-site" / "src" / "content" / "docs"
    assert link.is_symlink()
    target = link.resolve()
    assert target == (root / "docs").resolve()
    assert (target / "map.yaml").is_file()


def test_the_site_environment_takes_the_estate_nodejs() -> None:
    """Steward Story 149.2: nodejs is declared once, in the node feature, and the site environment composes it; the
    site feature no longer carries a copy of the pin to keep in step with the python feature's."""
    root = _repo_root()
    pixi = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    assert "nodejs" not in pixi["feature"]["site"]["dependencies"]
    assert "nodejs" not in pixi["feature"]["python"]["dependencies"]
    site = pixi["environments"]["site"]
    # A table since `site` joined the `estate` solve-group (steward Story 159.5); a bare feature list before.
    assert "node" in (site["features"] if isinstance(site, dict) else site)


def test_docs_site_pixi_tasks() -> None:
    root = _repo_root()
    pixi = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    tasks = pixi["feature"]["site"]["tasks"]
    install = tasks["docs-site-install"]
    build = tasks["docs-site-build"]
    assert install["cmd"] == "node scripts/docs-site-install.mts"
    assert install["cwd"] == "docs-site"
    assert build["cmd"] == "npm run build"
    assert build["cwd"] == "docs-site"
    # Story 43.7: the sidebar is computed at build from docs/map.yaml (src/lib/site-nav.ts); no generator task.
    # Steward Story 107.1: a site task names its environment on its dependencies, so pixi finds them from any -e.
    assert build["depends-on"] == [{"task": "docs-site-install", "environment": "site"}]
    assert "docs-site-sidebar" not in tasks


def test_nvmrc_names_the_estate_nodejs() -> None:
    """Steward Story 149.2: pixi.toml declares the estate's one nodejs in its node feature, and .nvmrc names it."""
    root = _repo_root()
    nvmrc = (root / "docs-site" / ".nvmrc").read_text(encoding="utf-8").strip()
    pixi = tomllib.loads((root / "pixi.toml").read_text(encoding="utf-8"))
    pin: str = pixi["feature"]["node"]["dependencies"]["nodejs"]
    assert pin.endswith(".*")
    assert nvmrc == pin.removesuffix(".*")


def test_landing_and_404_pages_exist() -> None:
    root = _repo_root()
    assert (root / "docs" / "index.md").is_file()
    assert (root / "docs" / "404.md").is_file()


def test_vendored_files_match_readme_sha256() -> None:
    root = _repo_root()
    readme = (root / "docs-site" / "README.md").read_text(encoding="utf-8")
    expected = _parse_readme_checksums(readme)
    assert expected, "docs-site/README.md must list vendored sha256 rows"
    for rel, want in expected.items():
        path = root / "docs-site" / rel
        assert path.is_file(), rel
        assert _sha256(path) == want, rel


def test_gitignore_excludes_docs_site_artifacts() -> None:
    root = _repo_root()
    ignore = (root / ".gitignore").read_text(encoding="utf-8")
    for line in (
        "docs-site/node_modules/",
        "docs-site/build/",
        "docs-site/.astro/",
        "docs-site/public/",
        "docs-site/src/content/fleet-status.json",
    ):
        assert line in ignore
