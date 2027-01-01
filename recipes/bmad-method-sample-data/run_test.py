"""Recipe test for bmad-method-sample-data, the same checks on unix and Windows."""

import subprocess
import tempfile
from pathlib import Path

CLEAN = "sample-initiatives/initiative-clean-field-ops"


def run(command: str, cwd: str, code: int = 0) -> str:
    # A shell finds the command as a script on unix and as a .bat on Windows.
    done = subprocess.run(command, shell=True, cwd=cwd, capture_output=True, text=True, check=False)
    assert done.returncode == code, (command, done.returncode, done.stdout, done.stderr)
    return done.stdout


def files(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in folder.rglob("*") if path.is_file()}


with tempfile.TemporaryDirectory() as project:
    data = Path(run("bmad-sample-data path", project).strip())
    sections = run("bmad-sample-data list", project).split()
    assert {"companies/", "greenfield-prompts/", "sample-initiatives/"} <= set(sections), sections
    assert not [name for name in sections if name.startswith(("build_env", "conda_build", "."))], sections
    assert not [path for path in files(data) if path.endswith(".pyc")]
    assert f"{CLEAN}/" in run("bmad-sample-data list sample-initiatives", project).split()

    run(f"bmad-sample-data copy {CLEAN}", project)
    copied = files(Path(project) / "_bmad-output" / "initiative-clean-field-ops")
    assert "tickets/tickets.toml" in copied
    assert copied == files(data / CLEAN)
    run(f"bmad-sample-data copy {CLEAN}", project, code=1)
    run("bmad-sample-data copy index.md input.md", project)
    assert (Path(project) / "input.md").read_bytes() == (data / "index.md").read_bytes()
    run("bmad-sample-data copy ../sample_data.py", project, code=1)
    run("bmad-sample-data copy .", project, code=1)
    run("bmad-sample-data copy index.md input.md/index.md", project, code=1)
    assert sorted(path.name for path in Path(project).iterdir()) == ["_bmad-output", "input.md"]
print(f"bmad-sample-data copies a sample; the package holds {len(files(data))} files")
