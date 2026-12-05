# Chain and planning detectors

Read when: writing a memlog line, minting a CAP, Epic or Story, or rendering a SPEC.md.

## Entries

- [a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu](../feedback/a-pr-from-a-parallel-agent-that-adds-a-station-capability-mu.md) — A PR that adds a station capability carries the whole Dream-to-code chain before it merges
- [a-what-still-needs-decomposing-sweep-cannot-trust-the-planni](../feedback/a-what-still-needs-decomposing-sweep-cannot-trust-the-planni.md) — Find undecomposed Dream seeds by grep, not by the planning detectors; check dispatchability with drain --plan
- [check-origin-main-s-highest-epic-number-on-the-owning-statio](../feedback/check-origin-main-s-highest-epic-number-on-the-owning-statio.md) — Check origin/main's highest epic number on the station before minting an Epic and before each merge of main
- [word-bookkeeping-memlog-lines-as-surface-reconcile](../feedback/word-bookkeeping-memlog-lines-as-surface-reconcile.md) — Start bookkeeping memlog lines 'Surface reconcile'; any other line is a decision: re-render SPEC.md, re-stamp the chain
- [regenerate-the-tea-matrix-after-each-story-edit](../feedback/regenerate-the-tea-matrix-after-each-story-edit.md) — After minting a Story or editing a story spec, run _bmad/scripts/bmad_tea_playwright.py --project pyforge-<station>
- [spec-md-renders-need-operator-approval-in-session](../feedback/spec-md-renders-need-operator-approval-in-session.md) — Prepare a SPEC.md render with a --check mode and ask the operator once; the classifier denies unapproved renders
- [agents-record-memlog-entries-as-their-own](../feedback/agents-record-memlog-entries-as-their-own.md) — Record a memlog entry as the agent's own and quote the operator's ruling in its text; an agent's --by user is refused
- [double-apostrophes-in-single-quoted-yaml-titles](../feedback/double-apostrophes-in-single-quoted-yaml-titles.md) — Double an apostrophe inside a single-quoted story-spec YAML title; flag-gate misreports the invalid YAML
- [a-pyproject-edit-needs-a-station-retro](../feedback/a-pyproject-edit-needs-a-station-retro.md) — Budget a station retro whenever a package pyproject.toml moves; chain-currency dates the code stage by it
- [grep-the-chain-for-every-renamed-literal](../feedback/grep-the-chain-for-every-renamed-literal.md) — Before claiming no capability text moves, grep SPEC.md, the PRD and the spine for every renamed literal
- [keep-chain-keys-out-of-the-feed-until-the-chain-merges](../feedback/keep-chain-keys-out-of-the-feed-until-the-chain-merges.md) — Keep a chain's new story keys out of the Tier-3 feed until the chain PR merges
- [verify-the-detector-not-just-the-artifact](../feedback/verify-the-detector-not-just-the-artifact.md) — A detector's output is a claim, not evidence; when it contradicts a hand-grounded doc, check the detector first
- [a-fix-forward-story-joins-its-done-epic](../feedback/a-fix-forward-story-joins-its-done-epic.md) — Add a fix-forward Story to the epic it belongs to even when that epic is done; never default to a new epic
- [add-story-to-existing-epic-no-skill-fits](../feedback/add-story-to-existing-epic-no-skill-fits.md) — Never run bmad-create-epics-and-stories on a populated epics.md; its step 1 copies the template over the file
- [cap-block-under-constraints-breaks-ad-citation](../feedback/cap-block-under-constraints-breaks-ad-citation.md) — After a SPEC.md render, check each CAP definition sits inside ## Capabilities; one below it reads as undefined
- [chain-currency-cost-is-stages-not-diff-size](../feedback/chain-currency-cost-is-stages-not-diff-size.md) — Price a change that touches many stations by the chain stages it dates forward per station, not by its diff size
- [deferred-work-promote-verbatim-id-needs-rename](../feedback/deferred-work-promote-verbatim-id-needs-rename.md) — Hand-promote a Tier-3 entry with a generic DW-<n> id under a station-scoped id; deferred_work_promote keeps it as is
- [dream-trim-waits-for-spec](../feedback/dream-trim-waits-for-spec.md) — Before trimming a planning doc flagged too long, read its own Realization log; trim a Dream only after its Spec exists
- [estate-env-capabilities-belong-to-steward](../feedback/estate-env-capabilities-belong-to-steward.md) — Route a capability on the estate's pixi.toml, environments or libraries whole to Steward; never split it
- [flag-gate-verification-paths-repo-root](../feedback/flag-gate-verification-paths-repo-root.md) — Name a flagged story spec's Verification test files from the repo root; run flag_gate_check --spec after setting done
- [folded-dream-paragraphs-stay-verbatim](../feedback/folded-dream-paragraphs-stay-verbatim.md) — Never edit a folded Dream section in place; amend it with a separate dated addendum paragraph after the block
- [historical-prose-keeps-original-names](../feedback/historical-prose-keeps-original-names.md) — On a rename or delete, repoint every live pointer but leave dated records naming the old artifact as written
- [mint-a-dw-id-before-naming-it-in-the-ledger](../feedback/mint-a-dw-id-before-naming-it-in-the-ledger.md) — Run deferred-work intake before writing a new DW id anywhere in the ledger; any DW- token there counts as taken
- [parallel-mint-agents-brief](../feedback/parallel-mint-agents-brief.md) — A parallel chain-mint brief pre-assigns CAP and Epic numbers, an owner per shared file and each shared helper's home
- [verify-bmad-ownership-against-current-docs](../feedback/verify-bmad-ownership-against-current-docs.md) — Before moving a BMAD artifact that looks misfiled, check the current Dream, Spec and script docs; frontmatter goes stale
- [a-story-spec-s-deferred-entry-fails-detectors-ci-s-deferred](../feedback/a-story-spec-s-deferred-entry-fails-detectors-ci-s-deferred.md) — Ingest a story spec's deferred entry with deferred_work_intake --fix; editing its summary orphans the twin
- [when-an-amendment-changes-a-story-s-scope-change-its-title-i](../feedback/when-an-amendment-changes-a-story-s-scope-change-its-title-i.md) — Retitle a story without re-keying it; its ledger key may keep the minted slug
