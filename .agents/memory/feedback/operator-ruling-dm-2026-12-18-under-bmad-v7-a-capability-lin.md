---
name: "operator-ruling-dm-2026-12-18-under-bmad-v7-a-capability-lin"
description: "Move a capability line's former text verbatim into its capabilities companion; keep the line one intent clause"
metadata:
  type: feedback
---

Operator ruling (dm), 2026-12-18: under BMAD v7 a capability line on an initiative ticket is one intent clause. Its former text moves byte for byte into <initiative dir>/capabilities-<slug>/capabilities-<slug>.md, under an exact '## <PREFIX>-CAP-n' heading, as one paragraph followed after one blank line by any 'verified:' sub-bullets. The file is listed in the ticket's companions: and References. Doctor's capability readers (capability_ledger, one_chain, capability_effect, through store.capability_companion), scribe recall and the citation check all read the companion, so a moved citation needs no baseline row. Why: spec-lint wants one clause per line, and the detail must survive the rewrite. How to apply: change the line through bmad-agent-po with its decision on the memlog first; never paraphrase the moved text.
