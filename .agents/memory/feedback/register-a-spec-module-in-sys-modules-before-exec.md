---
name: "register-a-spec-module-in-sys-modules-before-exec"
description: "Set sys.modules[spec.name] before exec_module when loading a module with dataclasses via spec_from_file_location"
metadata:
  type: feedback
---

On Python 3.14 a dataclass in a module loaded with `importlib.util.spec_from_file_location` fails ('NoneType' object has no attribute '__dict__') unless the loader sets `sys.modules[spec.name] = module` before `spec.loader.exec_module(module)`. Load an origin/main copy under a dotted name inside the real package (`pyforge.doctor.sources._board_old`) so its relative imports resolve.

**Why:** PR #2415 (2026-11-27), when pyforge-marshal had locked 3.15 and passed on its behaviour; PR #2436 (2026-11-27).

**How to apply:** Use the same three-line loader everywhere a script is loaded by path.

**Source:** archive/.claude/memory/feedback/traps-met-declaring-the-estate-s-python-once-and-moving-pixi.md item (1), archive/.claude/memory/feedback/traps-met-making-the-chain-currency-sweep-scan-the-fleet-onc.md item (2)
