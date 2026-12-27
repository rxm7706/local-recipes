---
id: 1
type: story
title: "a proof run asks a pack's questions with and without the pack"
parent: epic-a-pack-is-shown-to-help-or-not
covers: [SCRIBE-CAP-50, SCRIBE-REQ-37]
after: ["50.2", "52.3", "67.2"]
refined: true
hitl: true
risk: medium
flag-exempt: no-new-user-surface   # the repository runs an installed command on itself; a session starts only on the operator's ask
surface: ["docs/governance/pyforge-knowledge-packs.toml", "docs/governance/knowledge-proofs.toml", "docs/reference/knowledge/**", "src/shared/packages/pyforge-marshal/tests/meta/test_policy_globs_follow_the_store.py", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-plan.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/**/*-result.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/.memlog.md", "_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/.memlog.md", "scripts/.spec-surface-baseline.json"]
---

# a proof run asks a pack's questions with and without the pack

## Description

The estate runs the installed product's proof on the operator's ask and keeps the rows in its proofs file, and the generated catalog shows each pack's last proof. This repository writes no proof script. A person gives the ask and reads the result.

## Requirements

- **SCRIBE-CAP-50 — proof:** WHEN the operator asks, the estate shall run `pyforge-knowledge-packs prove` on the pack with that ask and its config.
- **SCRIBE-CAP-50 — proofs file:** The config's `proofs-file` setting shall name `docs/governance/knowledge-proofs.toml`.
- **SCRIBE-CAP-50 — rows kept:** The estate shall keep each proof row, tracked, in that file.
- **SCRIBE-CAP-50 — tools:** Each session that the proof run starts shall have the tools that read and search files, and no other.
- **SCRIBE-CAP-50 — transcripts:** WHERE the product starts no session of a harness, the run shall be graded from transcripts a person captures.
- **SCRIBE-CAP-50 — no ask:** IF the operator has given no ask, THEN the Story shall start no session.
- **SCRIBE-CAP-50 — catalog:** WHEN a row is added, the estate shall regenerate the knowledge pages.

## Invariants & Boundaries

- A person does part of this work: the operator gives the ask for a run and reads its result.
- The Story's own proof starts no session. It grades recorded transcripts.
- The scratch copies, the grading, the results file outside the tree and the mark for no gain are the product's.
- Must not change: a pack, on the strength of a proof. The catalog marks; the operator decides.
- Builds after Story 52.3, which fills the catalog that shows the proof.

## Verification

| Case / ID | Input / Condition | Expected Observable Output | Check Method |
| --- | --- | --- | --- |
| grading | recorded transcripts of a pack that helps and of one that does not, in a scratch copy | a row each with two scores; no session starts | `pyforge-knowledge-packs prove --grade`, read from its output |
| catalog | the same copy | the catalog shows the last proof of each pack and marks the second | the installed `pages` command on the copy |
| settings | the config as landed | it names the proofs file | a search in the Story's proof |
| no session | the Story's run | no harness process starts | the Story's proof |

Verify: on recorded transcripts `pyforge-knowledge-packs prove --grade` writes a row in a scratch copy with no session; the catalog generated from that copy shows the row and marks a pack with no gain; the config names the proofs file; a real run is the operator's ask

## References

- parent — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/tickets/epic-a-pack-is-shown-to-help-or-not/epic-a-pack-is-shown-to-help-or-not.md
- capability — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/capabilities-pyforge-scribe/capabilities-pyforge-scribe.md, SCRIBE-CAP-50
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/architecture-pyforge-scribe-2026-07-25/architecture-pyforge-scribe-2026-07-25.md, AD-10
- dream — docs/dreams/pyforge-scribe.md, 2026-12-25
- prd — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/prd-pyforge-knowledge-packs-2026-12-25/prd-pyforge-knowledge-packs-2026-12-25.md, section "What the first plan becomes"
- architecture — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/arch-spine-pyforge-knowledge-packs-2026-12-25/arch-spine-pyforge-knowledge-packs-2026-12-25.md, pyforge-knowledge-packs:AD-4 and pyforge-knowledge-packs:AD-5
- design — _bmad-output/program-pyforge/tickets/initiative-pyforge-scribe/pyforge-knowledge-packs/ux-system-pyforge-knowledge-packs-2026-12-25/ux-system-pyforge-knowledge-packs.md, section "Commands"

## Notes

- Assumption: the proofs file's path is the lead's design (scribe:AD-10).
- A real run is `pyforge-knowledge-packs prove PACK --harness NAME --scratch DIR --ask TEXT`, one harness at a time.
- Unknown: is release Prove of pyforge-knowledge-packs published and locked in the estate's environment (scribe Story 67.2 publishes it)? The run is the product's. The lead removes this line, and the question on the entry, once it has.
- scribe:AD-10 still describes this repository's own tooling, which is not built. Where it differs from the PRD's section, the section is the later text. Shrinking AD-10 is scribe's architect's.
- The PRD's section calls this rewrite proposed. The operator has not approved it, so this Story reads `refined: false`.
