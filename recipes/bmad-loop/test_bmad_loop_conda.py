"""Recipe test: `bmad-loop` runs the release, then a source copy, then the release again, and sets up a new project. It
reads no network."""

import json
import subprocess
import sys
import tempfile
import venv
from importlib import metadata
from pathlib import Path

SOURCE = Path(sys.prefix) / "share" / "bmad-loop" / "source"
RELEASE = metadata.version("bmad-loop")


def run(*command: str) -> str:
    done = subprocess.run(command, capture_output=True, text=True)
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
    "import sys\n\ndef main():\n    print('source copy', sys.argv[0], sys.argv[1:])\n    return 0\n"
)
said = run("bmad-loop", "run", "--dry-run")
assert said.startswith("source copy") and said.endswith("['run', '--dry-run']"), said
assert str(SOURCE) not in said, f"hooks would name the source copy, which --pinned removes: {said}"
assert run("bmad-loop-install", "--status").startswith("bmad-loop runs the source copy")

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
