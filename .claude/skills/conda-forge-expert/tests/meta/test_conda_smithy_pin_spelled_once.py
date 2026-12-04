"""The conda-smithy the recipe lint runs is spelled in one place (steward Story 159.3, spec-pyforge-steward CAP-188).

conda-smithy cannot join an environment (its 3.x line caps `py-rattler`; the CalVer line needs the `conda` package;
`sbom-conda-smithy-co-solve`), so the lint reaches it through `pixi exec --spec <pin>`. The pin lives in pixi.toml's
`[feature.cfe-tasks.activation.env]` as `CFE_CONDA_SMITHY_SPEC`, exported to every environment that has the
factory's tasks (`cfe` and the foundry unions); `validate_recipe.run_external_lint`, the `lint` task and the stub tests
read it from there. A second spelling of a CalVer conda-smithy version in code or configuration is how two lint legs
would drift apart, so this test fails on one. Prose (`.md`) and archives are not read.
"""

from __future__ import annotations

import re
import subprocess
import tomllib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[5]
#: A CalVer conda-smithy version spelled as a requirement (`conda-smithy==2026.12.2`, `conda-smithy>=2026.6.14`).
_CALVER_SPEC = re.compile(r"conda-smithy\s*(?:==|>=|<=|~=|!=|>|<)\s*20\d\d\.\d")
_READ_SUFFIXES = frozenset({".py", ".toml", ".yml", ".yaml", ".json", ".sh", ".cfg", ".ini"})
_NOT_READ = ("archive/", "_bmad-output/", ".bmad-loop/")
#: Generated from pixi.toml, so they repeat its spelling: the lock and `pixi project export conda-environment -e build`.
_GENERATED = frozenset({"pixi.lock", "environment.yaml"})
#: This test plants a second spelling on purpose (`test_the_guard_sees_a_second_spelling`).
_SELF = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()


def _spellings() -> list[str]:
    tracked = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "ls-files", "-z"], capture_output=True, check=True, timeout=120
    ).stdout.decode("utf-8")
    found: list[str] = []
    for rel in sorted(name for name in tracked.split("\0") if name):
        if rel.startswith(_NOT_READ) or Path(rel).suffix not in _READ_SUFFIXES or rel in _GENERATED or rel == _SELF:
            continue
        try:
            text = (REPO_ROOT / rel).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if "conda-smithy" not in text:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if line.lstrip().startswith("#"):
                continue  # a comment that names a version is prose, not a spelling the lint reads
            if _CALVER_SPEC.search(line):
                found.append(f"{rel}:{number}")
    return found


def test_the_lint_pin_is_spelled_once_in_pixi_toml() -> None:
    manifest = tomllib.loads((REPO_ROOT / "pixi.toml").read_text(encoding="utf-8"))
    spec = manifest["feature"]["cfe-tasks"]["activation"]["env"]["CFE_CONDA_SMITHY_SPEC"]
    assert "CFE_CONDA_SMITHY_SPEC" not in manifest.get("activation", {}).get("env", {}), (
        "the pin lives with the tasks that run the linter, not in the default feature (which `no-default-feature`"
        " environments such as pyforge-foundry-full never compose)"
    )
    assert re.fullmatch(r"conda-smithy==20\d\d\.\d+\.\d+", spec), spec
    spellings = _spellings()
    assert len(spellings) == 1 and spellings[0].startswith("pixi.toml:"), (
        "the conda-smithy the lint runs is spelled once, as pixi.toml's [feature.cfe-tasks.activation.env] CFE_CONDA_SMITHY_SPEC; "
        f"read it from there instead of spelling it again: {spellings}"
    )


def test_the_guard_sees_a_second_spelling(tmp_path: Path) -> None:
    sample = 'cmd = "pixi exec --spec conda-smithy>=2026.6.14 conda-smithy recipe-lint ."\n'
    assert _CALVER_SPEC.search(sample)
    assert not _CALVER_SPEC.search('conda-smithy = ">=3.44.6,<4"  # the conda-smithy env, a 3.x dependency\n')
    assert not _CALVER_SPEC.search('spec = os.environ["CFE_CONDA_SMITHY_SPEC"]\n')
