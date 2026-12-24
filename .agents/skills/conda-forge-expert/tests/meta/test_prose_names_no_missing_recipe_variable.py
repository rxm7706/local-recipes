"""The skill's prose and recipes use no recipe variable rattler-build does not define.

`${{ shlib_ext }}` and `${{ executable_ext }}` stood in five reference and guide pages
and fifteen template and example lines until 2026-12-23. rattler-build 0.81.0 defines
neither: the shared-library suffix is `${{ SHLIB_EXT }}`, and there is no variable for
the executable suffix (a bare name under `package_contents.bin` also matches
`name.exe` on Windows). A recipe that carries either fails to render with
`undefined value`.

`CHANGELOG.md` is left out: it records the two names as history.
"""
from __future__ import annotations

import re
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[2]

_MISSING = re.compile(r"\$\{\{\s*(shlib_ext|executable_ext)\s*\}\}")
_READ = ("*.md", "*.yaml", "*.yml")


def offenders(root: Path) -> list[str]:
    found = []
    for pattern in _READ:
        for path in sorted(root.rglob(pattern)):
            if path.name == "CHANGELOG.md" or "tests" in path.relative_to(root).parts:
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if _MISSING.search(line):
                    found.append(f"{path.relative_to(root)}:{number}: {line.strip()}")
    return found


def test_the_scan_reports_a_missing_variable_and_passes_the_real_one(tmp_path: Path):
    (tmp_path / "guide.md").write_text(
        "ok: lib${{ SHLIB_EXT }}\nbad: lib${{ shlib_ext }}\nbad: tool${{executable_ext}}\n",
        encoding="utf-8",
    )
    (tmp_path / "CHANGELOG.md").write_text("history: ${{ shlib_ext }}\n", encoding="utf-8")

    assert offenders(tmp_path) == [
        "guide.md:2: bad: lib${{ shlib_ext }}",
        "guide.md:3: bad: tool${{executable_ext}}",
    ]


def test_the_skill_uses_no_recipe_variable_rattler_build_does_not_define():
    assert offenders(SKILL_DIR) == []
