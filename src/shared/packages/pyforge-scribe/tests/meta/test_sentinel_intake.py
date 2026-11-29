"""Story 40.1 / spec-pyforge-scribe CAP-37 -- the Sentinel text is in the intake archive, and only the text.

The ancestor Sentinel effort's build spec, decks, superseded drafts and design-token tools lived only in the
Claude Design project "LLM Knowledge Bases", which closes on 2026-12-14. An operator exception to
CHAIN-STANDARD section 11 (2026-11-28) lands their 23 text files under ``archive/docs/intake/sentinel/``; the
26 PNG images do not land. The repository is public, so no landed file may carry a home-directory path or an
e-mail-like string, and the intake README must say the files are here, not that they stay at the source.

``intake_findings(intake_root)`` returns one finding per fault, each naming the path:

* a listed file is absent;
* an image file is present;
* a file is present that is neither listed nor one of the intake's own three (``README.md``, ``COMMIT_MSG.txt``,
  ``PR_BODY.md``): nothing beyond the 23 files lands (on a checkout, the files present are the tracked ones);
* a landed file carries a home-directory path (``/home/<name>``, ``/Users/<name>``) or an e-mail-like string;
* the README says a file is "left at the source" or to "pull on activation".

The credential half of the story's privacy gate is a command, ``pyforge steward keys audit --secrets
archive/docs/intake/sentinel``, not a test dependency: this module imports no steward code. Fixture trees below
plant each fault beside a clean twin; the live tree is held to the same function.
"""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path

import pytest

# This module reads archive/docs/intake/sentinel/ at the repository root, outside the package, so it runs in the
# station's live-tree half and fires on what it reads.
pytestmark = pytest.mark.live_tree

INTAKE = Path("archive") / "docs" / "intake" / "sentinel"

#: The 23 text files of the Design project, at their project-relative paths (CAP-37).
LANDED_FILES: tuple[str, ...] = (
    "Sentinel-Build-Spec-vlatest.md",
    "Sentinel-Engineering-Deck-v2026-04-19-2.html",
    "Sentinel-Stakeholder-Deck-v2026-04-19-2.html",
    "archive/2026-04-19/ARCHIVE_INDEX.md",
    "archive/2026-04-19/Sentinel-Build-Spec-v2026-04-19-1.md",
    "archive/2026-04-19/Sentinel-License-Airgap-Audit-v2026-04-19-1.md",
    "archive/2026-04-19/Sentinel-WASM-Airgap-Install-v2026-04-19-1.md",
    "archive/2026-04-19/Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md",
    "archive/2026-04-19/Sentinel-WASM-Analysis-v2026-04-19-1.md",
    "archive/Sentinel-Build-Spec-Addendum-v1.1.md",
    "archive/Sentinel-Build-Spec.md",
    "archive/Sentinel-Spec-v2.0-Review.md",
    "scripts/commit_v2.1.sh",
    "scripts/figma-variables-to-tokens.mjs",
    "scripts/merge-tokens.mjs",
    "scripts/potx-to-tokens.py",
    "scripts/tokens-to-figma-variables.mjs",
    "scripts/tokens-to-potx.py",
    "tokens/README.md",
    "tokens/tokens.figma.json",
    "tokens/tokens.json",
    "tokens/tokens.light.json",
    "tokens/tokens.pptx.json",
)

#: The intake's own files, which were tracked before the 23 landed; with LANDED_FILES, every file the intake holds.
INTAKE_OWN_FILES: tuple[str, ...] = ("README.md", "COMMIT_MSG.txt", "PR_BODY.md")

IMAGE_SUFFIXES = frozenset({".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".bmp", ".ico", ".tif", ".tiff"})

#: The two patterns of the story's AC2 grep.
HOME_PATH = re.compile(r"/home/[A-Za-z0-9_.-]+|/Users/[A-Za-z0-9_.-]+")
EMAIL_LIKE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

#: README wording that says a repatriated file is still at the source (case-insensitive, whitespace collapsed).
README_STALE_PHRASES = ("left at the source", "pull on activation")


def _repo_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in here.parents:
        if (candidate / "pixi.toml").is_file() and (candidate / ".claude" / "skills").is_dir():
            return candidate
    raise AssertionError("could not locate repo root (pixi.toml + .claude/skills)")


def intake_findings(intake_root: Path) -> list[str]:
    """One finding per fault under ``intake_root``, each naming the path (relative to it) that carries the fault."""
    findings = [f"{rel}: listed file is absent" for rel in LANDED_FILES if not (intake_root / rel).is_file()]

    present = sorted(p for p in intake_root.rglob("*") if p.is_file()) if intake_root.is_dir() else []
    allowed = frozenset((*LANDED_FILES, *INTAKE_OWN_FILES))
    for path in present:
        rel = path.relative_to(intake_root).as_posix()
        if path.suffix.lower() in IMAGE_SUFFIXES:
            findings.append(f"{rel}: image file is present; no image lands")
            continue
        if rel not in allowed:
            findings.append(f"{rel}: unlisted file is present; only the 23 listed files and the intake's own land")
        text = path.read_text(encoding="utf-8", errors="replace")
        for number, line in enumerate(text.splitlines(), start=1):
            if HOME_PATH.search(line):
                findings.append(f"{rel}:{number}: carries a home-directory path")
            if EMAIL_LIKE.search(line):
                findings.append(f"{rel}:{number}: carries an e-mail-like string")

    readme = intake_root / "README.md"
    if readme.is_file():
        collapsed = " ".join(readme.read_text(encoding="utf-8", errors="replace").split()).casefold()
        findings += [
            f"README.md: says a file is left at the source ({phrase!r})"
            for phrase in README_STALE_PHRASES
            if phrase in collapsed
        ]
    else:
        findings.append("README.md: the intake README is absent")
    return findings


def _write(root: Path, rel: str, text: str = "evidence\n") -> None:
    target = root / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


def _clean_tree(root: Path) -> Path:
    """A tree holding the 23 listed files and a README that says what is here."""
    for rel in LANDED_FILES:
        _write(root, rel)
    _write(root, "README.md", "# Sentinel\n\n## Repatriated here\n\nAll 23 files, and no image.\n")
    _write(root, "COMMIT_MSG.txt")
    _write(root, "PR_BODY.md")
    return root


def test_manifest_lists_the_23_text_files_once_and_no_image() -> None:
    assert len(LANDED_FILES) == 23
    assert len(set(LANDED_FILES)) == 23
    assert not [rel for rel in LANDED_FILES if Path(rel).suffix.lower() in IMAGE_SUFFIXES]
    # The 23 and the intake's own three are the 26 files the story's AC1 counts with `git ls-files`.
    assert not set(INTAKE_OWN_FILES) & set(LANDED_FILES)
    assert len(LANDED_FILES) + len(INTAKE_OWN_FILES) == 26


def test_the_live_intake_archive_holds_the_sentinel_text() -> None:
    findings = intake_findings(_repo_root() / INTAKE)
    assert not findings, "archive/docs/intake/sentinel/ breaks spec-pyforge-scribe CAP-37:\n  " + "\n  ".join(findings)


def test_a_clean_twin_has_no_finding(tmp_path: Path) -> None:
    assert intake_findings(_clean_tree(tmp_path)) == []


def _remove_listed_file(root: Path) -> str:
    (root / LANDED_FILES[3]).unlink()
    return LANDED_FILES[3]


def _add_image(root: Path) -> str:
    _write(root, "screenshots/shot.png")
    return "screenshots/shot.png"


def _add_unlisted_file(root: Path) -> str:
    _write(root, "notes/extra-draft.md", "# A draft the manifest does not list\n")
    return "notes/extra-draft.md"


def _add_unlisted_file_beside_a_listed_one(root: Path) -> str:
    _write(root, "scripts/commit_v2.2.sh", "#!/bin/sh\n")
    return "scripts/commit_v2.2.sh"


def _add_upper_case_image(root: Path) -> str:
    _write(root, "uploads/Infographic.PNG")
    return "uploads/Infographic.PNG"


def _plant_home_path(root: Path) -> str:
    _write(root, LANDED_FILES[12], "#!/bin/sh\ncd /home/someone/work\n")
    return LANDED_FILES[12]


def _plant_users_path(root: Path) -> str:
    _write(root, LANDED_FILES[1], "<p>saved at /Users/someone/Desktop</p>\n")
    return LANDED_FILES[1]


def _plant_email(root: Path) -> str:
    _write(root, LANDED_FILES[0], "# Spec\n\nContact someone@example.com for access.\n")
    return LANDED_FILES[0]


def _plant_email_in_the_readme(root: Path) -> str:
    _write(root, "README.md", "# Sentinel\n\n## Repatriated here\n\nAsk someone@example.com.\n")
    return "README.md"


def _readme_left_at_the_source(root: Path) -> str:
    _write(root, "README.md", "# Sentinel\n\n## Deliberately LEFT at\nthe source (pull later)\n")
    return "README.md"


def _readme_pull_on_activation(root: Path) -> str:
    _write(root, "README.md", "# Sentinel\n\nThe build spec stays in Design: pull on activation.\n")
    return "README.md"


@pytest.mark.parametrize(
    ("plant", "expected"),
    [
        pytest.param(_remove_listed_file, "listed file is absent", id="a-listed-file-is-absent"),
        pytest.param(_add_image, "image file is present", id="an-image-is-present"),
        pytest.param(_add_upper_case_image, "image file is present", id="an-upper-case-image-is-present"),
        pytest.param(_add_unlisted_file, "unlisted file is present", id="an-unlisted-file-is-present"),
        pytest.param(
            _add_unlisted_file_beside_a_listed_one, "unlisted file is present", id="an-unlisted-script-is-present"
        ),
        pytest.param(_plant_home_path, "home-directory path", id="a-home-path-in-a-script"),
        pytest.param(_plant_users_path, "home-directory path", id="a-users-path-in-a-deck"),
        pytest.param(_plant_email, "e-mail-like string", id="an-email-in-the-build-spec"),
        pytest.param(_plant_email_in_the_readme, "e-mail-like string", id="an-email-in-the-readme"),
        pytest.param(_readme_left_at_the_source, "left at the source", id="the-readme-says-left-at-the-source"),
        pytest.param(_readme_pull_on_activation, "pull on activation", id="the-readme-says-pull-on-activation"),
    ],
)
def test_each_fault_is_named_by_path_beside_its_clean_twin(
    tmp_path: Path, plant: Callable[[Path], str], expected: str
) -> None:
    clean = _clean_tree(tmp_path / "clean")
    assert intake_findings(clean) == []

    faulty = _clean_tree(tmp_path / "faulty")
    path = plant(faulty)
    findings = intake_findings(faulty)

    assert len(findings) == 1, findings
    assert findings[0].startswith(path), findings
    assert expected in findings[0], findings


def test_a_public_repository_owner_in_a_url_is_not_a_finding(tmp_path: Path) -> None:
    root = _clean_tree(tmp_path)
    _write(
        root, LANDED_FILES[10], "Source: [`example/unity-data-stack`](https://github.com/example/unity-data-stack)\n"
    )
    assert intake_findings(root) == []


def test_a_missing_intake_root_names_every_listed_file_and_the_readme(tmp_path: Path) -> None:
    findings = intake_findings(tmp_path / "nothing-here")
    assert len(findings) == len(LANDED_FILES) + 1
    assert all(rel in " ".join(findings) for rel in LANDED_FILES)
    assert any(finding.startswith("README.md") for finding in findings)
