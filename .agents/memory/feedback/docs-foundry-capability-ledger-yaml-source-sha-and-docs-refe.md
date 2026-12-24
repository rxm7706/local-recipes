---
name: "docs-foundry-capability-ledger-yaml-source-sha-and-docs-refe"
description: "After a branch is rebuilt, check the ledger and roadmap stamps name an ancestor of HEAD"
metadata:
  type: feedback
---

`docs/foundry/capability-ledger.yaml` (`source_sha`) and `docs/reference/roadmap.md` (`tree:`) each carry the commit that was `HEAD` when their generator last wrote them. When a branch is rebuilt, or its commits are replaced before it lands, such a stamp can name a commit that `main` will never hold. Neither `pyforge steward cutover plan --check` nor the roadmap's own check reads the stamp's value.

**Why:** both stamps come from `git rev-parse HEAD` at write time, and each generator writes only when it has something to write: `pyforge steward cutover plan --append` only when it adds a row, the `docs-roadmap` task only when the page's body or its sources changed.

**How to apply:** after a branch is rebuilt, before the push: 1. Read both ids and run `git merge-base --is-ancestor <id> HEAD` for each. 2. Where one is not an ancestor, regenerate that file with `HEAD` at a commit that will reach `main`: cut the new branch from the base, bring the change's tree over, restore the two files from the base, then run `pixi run --frozen -e pyforge-guild pyforge steward cutover plan --append` and `pixi run --frozen -e pyforge-guild docs-roadmap`. 3. For the ledger, keep the diff of the earlier version first: `--append` gives each row it adds the default mode (record `pyforge-steward-cutover-plan-append-writes-each-new-capabili`), so put back every field the change had decided before the commit. 4. Read the diff of each regenerated file: it holds the rows of the change and the stamp, nothing else.

Enforcement: prose — this record
