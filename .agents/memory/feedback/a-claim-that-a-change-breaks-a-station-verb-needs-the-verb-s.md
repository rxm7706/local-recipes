---
name: "a-claim-that-a-change-breaks-a-station-verb-needs-the-verb-s"
description: "Before saying a change breaks a command, run the command on main and on the branch, not a dependency probe"
metadata:
  type: feedback
---

A claim that a change breaks a station verb needs the verb's own output from both trees. A function-level probe of a library the verb calls shows what the library would do, not what the verb does: the verb may already refuse for another reason, or may never reach that code.

**Why:** on 2026-12-23 a session reported that removing the bmad-build-auto skill 'stops marshal factory spin', from a probe of bmad_loop.install.resolve_dev_primitive. The verb had been parked since 2026-12-07 (MARSHL-CAP-309) and already refused with MRS-SPIN-019. The operator ruled on a blocker that was not one. The same session then missed a real break, steward provision --list-modules reading the method module as partial, until a reviewer ran that verb on both trees.

**How to apply:** run the verb in the primary checkout (read-only) and in the worktree, and quote both outputs. Grep the station for an existing park, flag or refusal on the verb before proposing a new one. When a removal is the change, list the verbs that read the removed thing and run each.

Enforcement: prose — this record
