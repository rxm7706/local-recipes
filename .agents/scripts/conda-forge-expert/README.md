# .agents/scripts/conda-forge-expert/

**Stable public entrypoint layer** for conda-forge-expert tooling.

These files are the surface you call from `pixi run ...`, CI, or directly from the
shell. They are thin subprocess wrappers — no logic lives here.

## Architecture

```
.agents/
├── scripts/
│   └── conda-forge-expert/       ← YOU ARE HERE (stable public CLI entrypoints; steward Story 168.5)
│       ├── *.py                  ← wrapper per script
│       └── README.md
└── skills/
    └── conda-forge-expert/       ← the skill's real folder (steward Story 164.9)
        ├── scripts/              ← canonical implementation (source of truth)
        ├── templates/
        ├── reference/
        ├── guides/
        └── tests/
.claude/
├── skills/
│   └── conda-forge-expert        ← a link to ../../.agents/skills/conda-forge-expert
└── data/
    └── conda-forge-expert/       ← all mutable runtime state (not in git; not a skill, so it did not move)
        ├── conda_forge_atlas.db
        ├── vdb/
        ├── cve/
        └── ...
```

## Rules

- **Add new scripts here** when adding a new pixi task or public CLI.
- **Put all logic in** `.agents/skills/conda-forge-expert/scripts/<name>.py`.
- **Wrappers must stay thin** — one `subprocess.run` call, no logic.
- **A wrapper names the script by its real path**: the repository root (its own file resolved, three
  folders up) and `.agents/skills/conda-forge-expert/scripts/<name>.py`, never through a harness folder's link to it
  (steward Story 164.12; `tests/meta/test_one_data_directory.py` imports every wrapper and holds it there).
- **Internal/private scripts** (`_sbom.py`, `test-skill.py`, `recipe_editor.py`) do NOT get wrappers.

## Wrapper pattern

```python
#!/usr/bin/env python3
import subprocess, sys
from pathlib import Path
_SKILL_SCRIPT = (
    Path(__file__).resolve().parents[3]
    / ".agents" / "skills" / "conda-forge-expert" / "scripts" / "my_script.py"
)
if __name__ == "__main__":
    sys.exit(subprocess.run([sys.executable, str(_SKILL_SCRIPT)] + sys.argv[1:]).returncode)
```

## Adding a new script

1. Write the implementation in `.agents/skills/conda-forge-expert/scripts/my_script.py`
2. Create a wrapper here using the pattern above
3. Add a pixi task in `pixi.toml` pointing to this wrapper path:
   ```toml
   [feature.local-recipes.tasks.my-task]
   cmd = "python .agents/scripts/conda-forge-expert/my_script.py"
   ```
