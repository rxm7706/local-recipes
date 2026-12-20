---
name: "mint-a-dw-id-before-naming-it-in-the-ledger"
description: "Run deferred-work intake before writing a new DW id anywhere in the ledger; any DW- token there counts as taken"
metadata:
  type: feedback
---

Never write a `DW-<station>-<story>` id into a station's deferred-work ledger (another row's resolution line, a note) before `scripts/deferred_work_intake.py --fix` has minted it. The minter treats every `DW-` token in the tracked ledger or the Tier-3 `deferred-work.md` as taken, so the row it then mints arrives as `-2` and every reference has to be renamed.

**Why:** on 2026-11-05 (steward Story 21.6) a resolution line named the id first and the intake minted the next suffix, costing a cleanup pass. The mechanism: `mint_id_for_entry` collects ids with `_collect_dw_tokens`, which reads both ledger files with the loose `_DW_RE` token match, and `_next_free_suffix` counts a bare id as suffix 1 (`src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/chain.py`).

**How to apply:** run the intake first, then copy the id it prints into the resolution line, the Dream, the Story and the Spec. Mentions in Dream, Story or Spec files do not count; only the two ledger files are read.
