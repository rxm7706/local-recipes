# Spec-surface stamps

Read when: a change moves a file a Spec governs, or spec-surface-check reports drift or refuses a stamp.

## Entries

- [a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path](../feedback/a-scoped-spec-surface-stamp-on-one-governor-of-a-shared-path.md) — Before a scoped stamp, find every Spec whose baseline hashes the changed path and name the path on each memlog at once
- [a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr](../feedback/a-scoped-spec-surface-stamp-scripts-spec-surface-check-py-wr.md) — Name each drifted path in full, repo-relative, in the memlog; a directory or basename reconciles nothing
- [spec-surface-check-py-s-write-baseline-reads-git-ls-files-so](../feedback/spec-surface-check-py-s-write-baseline-reads-git-ls-files-so.md) — spec_surface_check.py's --write-baseline reads git ls-files, so new files must be git add'ed BEFORE stamping or the bas…
- [estate-reconcile-stamps-doctor-then-stamp-each-next-governor](../feedback/estate-reconcile-stamps-doctor-then-stamp-each-next-governor.md) — After a pixi.toml edit run steward estate reconcile, then name and stamp each Spec spec-surface still reports drifting
- [check-spec-surface-before-writing-memlog-lines](../feedback/check-spec-surface-before-writing-memlog-lines.md) — Run spec-surface-check before writing memlog lines; a path in no Spec's surface needs no memlog line or stamp
- [run-the-scoped-stamp-through-pixi-and-read-its-diff](../feedback/run-the-scoped-stamp-through-pixi-and-read-its-diff.md) — Run the scoped stamp via pixi run -e pyforge-guild python; a green spec-surface-check does not prove the stamp ran
