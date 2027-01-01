"""Recipe test for bmad-manticore, the same checks on unix and Windows: its installer lays every skill for Claude
Code and for the shared .agents folder, and lays it again over itself."""

import json
import os
import subprocess
import tempfile
from pathlib import Path

SHARE = Path(os.environ["CONDA_PREFIX"]) / "share" / "bmad-manticore"
SOURCE = SHARE / "skills"
skills = sorted(entry.name for entry in SOURCE.iterdir() if entry.is_dir())


def run(command: str, cwd: str) -> str:
    # A shell finds the command as a script on unix and as a .bat on Windows.
    done = subprocess.run(command, shell=True, cwd=cwd, capture_output=True, text=True, check=False)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done.stdout


def files(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in folder.rglob("*") if path.is_file()}


assert {"mc-agent", "mc-setup"} <= set(skills), skills
assert (SOURCE / "module.yaml").is_file()
assert (SHARE / "docs" / "user-guide.md").is_file()
manifest = json.loads((SHARE / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
assert manifest["plugins"]

with tempfile.TemporaryDirectory() as project:
    assert "usage" in run("bmad-manticore-install --help", project).lower()
    # With no folder named it lays them for Claude Code.
    for folder, command in (
        (".claude", "bmad-manticore-install"),
        (".agents", "bmad-manticore-install .agents/skills"),
    ):
        for _ in range(2):
            assert f"Installed {len(skills)} skill(s)" in run(command, project)
            for name in skills:
                laid = files(Path(project) / folder / "skills" / name)
                assert laid == files(SOURCE / name), name
                assert f"\nname: {name}\n" in laid["SKILL.md"].decode("utf-8").replace("\r\n", "\n"), name
print(f"bmad-manticore installs {len(skills)} skills")
