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
