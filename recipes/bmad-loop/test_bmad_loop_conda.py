"""Recipe test: `bmad-loop` runs the release, then a source copy, then the release again, and sets up a new project. It
reads no network."""

import json
import subprocess
import sys
import tempfile
import venv
from importlib import metadata
from pathlib import Path

import bmad_loop_conda

SOURCE = Path(sys.prefix) / "share" / "bmad-loop" / "source"
RELEASE = metadata.version("bmad-loop")


def run(*command: str, cwd: str | None = None) -> str:
    done = subprocess.run(command, capture_output=True, text=True, cwd=cwd, check=False)
    assert done.returncode == 0, (command, done.stdout, done.stderr)
    return done.stdout.strip()


assert RELEASE in run("bmad-loop", "--version")
assert run("bmad-loop-install", "--status") == f"bmad-loop runs the packaged release, {RELEASE}"

newest = run("bmad-loop-install", "--dry-run")
assert "--no-deps" in newest and newest.count("git+https://github.com/bmad-code-org/bmad-loop.git") == 1
assert "bmad-loop.git@v1.2.3" in run("bmad-loop-install", "--ref", "v1.2.3", "--dry-run")
assert not SOURCE.exists(), "a dry run wrote something"

# A stand-in for the source copy, so that the switch is tested without a download.
venv.create(SOURCE, system_site_packages=True, with_pip=False)
(packages,) = SOURCE.glob("**/site-packages")
(packages / "bmad_loop").mkdir()
(packages / "bmad_loop" / "__init__.py").write_text("")
(packages / "bmad_loop" / "cli.py").write_text(
    "import argparse\nimport sys\n\ndef main():\n    print('source copy', sys.argv[0], sys.argv[1:])\n    return 0\n"
)
said = run("bmad-loop", "run", "--dry-run")
assert said.startswith("source copy") and said.endswith("['run', '--dry-run']"), said
assert str(SOURCE) not in said, f"hooks would name the source copy, which --pinned removes: {said}"
assert run("bmad-loop-install", "--status").startswith("bmad-loop runs the source copy")

# A project's own argparse.py is not the one the program imports.
with tempfile.TemporaryDirectory() as folder:
    (Path(folder) / "argparse.py").write_text("raise SystemExit('the file of the project ran')\n")
    assert run("bmad-loop", cwd=folder).startswith("source copy")

# A new copy that cannot take its place leaves the one that is there.
assert bmad_loop_conda._replace(SOURCE.with_name("source.new")) == 1
assert run("bmad-loop").startswith("source copy")
assert [path.name for path in SOURCE.parent.glob("source*")] == ["source"]

# An update of the environment's Python breaks the copy. The command says so, and does not change to the release unasked.
python = bmad_loop_conda._python(SOURCE)
python.unlink()
done = subprocess.run(["bmad-loop", "--version"], capture_output=True, text=True, check=False)
assert done.returncode == 1 and "bmad-loop-install" in done.stderr and RELEASE not in done.stdout, done
assert "cannot start" in run("bmad-loop-install", "--status")


class Child:
    """A program that needs two more moments after Ctrl-C to save its run."""

    interrupts = 2

    def wait(self) -> int:
        if self.interrupts:
            self.interrupts -= 1
            raise KeyboardInterrupt
        return 5


assert bmad_loop_conda._wait(Child()) == 5

assert run("bmad-loop-install", "--pinned") == f"bmad-loop runs the packaged release, {RELEASE}"
assert not SOURCE.exists()
assert RELEASE in run("bmad-loop", "--version")
print("bmad-loop switches between the release and a source copy")

# A new project: the release lays its hooks, its policy and its own skills, without the network.
with tempfile.TemporaryDirectory() as folder:
    project = Path(folder)
    run("git", "init", "--quiet", folder)
    # claude reads .claude/skills; codex stands for the agents that share .agents/skills.
    assert "init complete" in run("bmad-loop", "init", "--project", folder, "--cli", "claude", "--cli", "codex")
    assert "[stories]" in (project / ".bmad-loop" / "policy.toml").read_text(encoding="utf-8")
    hooks = json.dumps(json.loads((project / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"])
    assert "bmad-loop" in hooks and "source" not in hooks, hooks
    for skill in ("bmad-loop-resolve", "bmad-loop-setup", "bmad-loop-sweep"):
        for target in (".claude", ".agents"):
            text = (project / target / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
            assert f"name: {skill}" in text or f"name: '{skill}'" in text, (target, skill)
    assert "no runs found" in run("bmad-loop", "list", "--project", folder)
assert "generic" in run("bmad-loop", "adapters")
print("bmad-loop sets up a new project")
