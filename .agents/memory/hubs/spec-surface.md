# Spec-surface stamps

Read when: a change moves a file a Spec governs, or spec-surface-check reports drift or refuses a stamp.

## Entries

- [a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path](../feedback/a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path.md) — Before a scoped stamp, find every Spec whose baseline hashes the changed path and name the path on each memlog at once
- [a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr](../feedback/a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md) — Name each drifted path in full, repo-relative, in the memlog; a directory or basename reconciles nothing
- [spec-surface-check-py-s-write-baseline-reads-git-ls-files-so](../feedback/spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md) — spec_surface_check.py's --write-baseline reads git ls-files, so new files must be git add'ed BEFORE stamping or the bas…
- [estate-reconcile-stamps-doctor-then-stamp-each-next-governor](../feedback/estate-reconcile-stamps-doctor-then-stamp-each-next-governor.md) — After a pixi.toml edit run steward estate reconcile, then name and stamp each Spec spec-surface still reports drifting
- [check-spec-surface-before-writing-memlog-lines](../feedback/check-spec-surface-before-writing-memlog-lines.md) — Run spec-surface-check before writing memlog lines; a path in no Spec's surface needs no memlog line or stamp
- [run-the-scoped-stamp-through-pixi-and-read-its-diff](../feedback/run-the-scoped-stamp-through-pixi-and-read-its-diff.md) — Run the scoped stamp via pixi run -e pyforge-guild python; a green spec-surface-check does not prove the stamp ran
- [a-stamp-cannot-clear-an-ungoverned-finding](../feedback/a-stamp-cannot-clear-an-ungoverned-finding.md) — Clear an ungoverned spec-surface finding with a surface claim or a per-file allowlist line; a stamp never clears it
- [baseline-ratchet-only-removes](../feedback/baseline-ratchet-only-removes.md) — After re-stamping a detector baseline, justify every added line against origin/main; a ratchet should only shrink
- [stamp-a-crlf-file-from-a-fresh-checkout](../feedback/stamp-a-crlf-file-from-a-fresh-checkout.md) — Before stamping a Spec that governs a .bat file, re-check the file out so its working copy has the CRLF endings CI sees
- [stamp-a-foreign-spec-only-after-three-checks](../feedback/stamp-a-foreign-spec-only-after-three-checks.md) — Stamp another station's Spec to clear a gate only after proving no surface overlap, a first stamp and no pending drift
- [after-a-change-stamps-spec-pyforge-doctor-s-spec-surface-bas](../feedback/after-a-change-stamps-spec-pyforge-doctor-s-spec-surface-bas.md) — A docs regeneration never rewrites docs/map.yaml, so it cannot red spec-surface after a doctor stamp; stamp once, last
- [a-scoped-spec-surface-stamp-on-main-re-records-that-spec-s-f](../feedback/a-scoped-spec-surface-stamp-on-main-re-records-that-spec-s-f.md) — Before stamping a Spec on main, check in-flight dispatch branches for files it governs; their landings will refuse
- [resolving-a-conflict-in-scripts-spec-surface-baseline-json-w](../feedback/resolving-a-conflict-in-scripts-spec-surface-baseline-json-w.md) — After resolving a baseline conflict by taking one side whole, re-stamp each Spec the other side stamped
- [spec-surface-hashes-raw-working-copy-bytes-hashlib-sha1-path](../feedback/spec-surface-hashes-raw-working-copy-bytes-hashlib-sha1-path.md) — Before a spec-surface stamp, match worktree eol to the checkout CI sees
- [backlog-do-later-doctor-story-to-make-spec-surface-hash-the](../project/backlog-do-later-doctor-story-to-make-spec-surface-hash-the.md) — Backlog: spec-surface must hash checkout bytes so local and CI cannot disagree
- [a-scoped-spec-surface-stamp-refuses-the-whole-stamp-exit-1-w](../feedback/a-scoped-spec-surface-stamp-refuses-the-whole-stamp-exit-1-w.md) — When a Spec holds another change's unnamed drift, name your own paths on its memlog and write no stamp
- [scripts-spec-surface-check-py-write-baseline-spec-x-appends](../feedback/scripts-spec-surface-check-py-write-baseline-spec-x-appends.md) — A scoped stamp writes its own memlog reconcile line: never hand-append one; --accept your paths if its memlog is unmoved
- [story-96-2-could-not-edit-docs-governance-guild-roster-json](../feedback/story-96-2-could-not-edit-docs-governance-guild-roster-json.md) — Keep retired flag-exemption grandfather lists on the flag-rule baseline when the roster file is operator-owned
- [story-243-1-moved-verified-dates-on-five-authored-pages-for](../feedback/story-243-1-moved-verified-dates-on-five-authored-pages-for.md) — Stamp every Spec whose baseline hashes a re-verified docs page, including another station
- [after-a-merge-takes-scripts-spec-surface-baseline-json-from](../feedback/after-a-merge-takes-scripts-spec-surface-baseline-json-from.md) — After taking origin/main's spec-surface baseline whole, restamp each Spec whose live Surface-reconcile SHA-1 moved
- [while-pyforge-doctor-narrowed-docs-checks-is-on-scripts-spec](../feedback/while-pyforge-doctor-narrowed-docs-checks-is-on-scripts-spec.md) — WHILE narrowed_docs_checks is on the stamp writes nothing; detectors-ci still runs the read-only verdict
- [a-surface-reconcile-that-lives-only-in-story-slug-bookkeepin](../feedback/a-surface-reconcile-that-lives-only-in-story-slug-bookkeepin.md) — spec_surface_check _spec_lines reads the merged memlog, including per-Story bookkeeping
- [a-co-governor-bookkeeping-write-names-the-writing-story-acro](../feedback/a-co-governor-bookkeeping-write-names-the-writing-story-acro.md) — Co-governor bookkeeping lands under the target initiative named for the writing Story
