---
name: "run-the-repository-s-python-through-its-pixi-environment-pix"
description: "Run repo Python through its pixi env, never a system python3; an older one rejects the repo's Python 3.14 syntax"
metadata:
  type: feedback
---

Run the repository's Python through its pixi environment (pixi run -e pyforge-guild python ...), never through a system python3: a system interpreter older than 3.14 rejects syntax the repository uses, such as PEP 758's unparenthesised except A, B: (`scripts/mint_story.py`, `scripts/flag_inventory.py`).

**Why:** on 2026-09-30 an agent ran repository scripts with a system Python 3.12, reported the PEP 758 lines as repository-wide syntax errors, and filed a work item for them.

**How to apply:** a subagent brief names the environment to run Python in; a SyntaxError on valid-looking code is first checked with python --version.

Enforcement: prose — this record
