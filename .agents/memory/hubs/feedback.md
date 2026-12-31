# General feedback

Read when: no topic hub fits.

## Entries

- [pre-existing-findings-fix-now-is-the-default](../feedback/pre-existing-findings-fix-now-is-the-default.md) — Fix a pre-existing finding now unless it is Dream-sized or blocked on a named thing; a DW row is never closure
- [negative-claims-need-the-systems-own-listing](../feedback/negative-claims-need-the-systems-own-listing.md) — Prove "X does not run Y" with the system's own listing (detectors.py --list, pixi task list), never a grep
- [parallel-adversarial-review-validated](../feedback/parallel-adversarial-review-validated.md) — Review every non-trivial diff with two independent adversarial reviewers given only the diff, before patching
- [your-own-prior-claim-is-not-evidence](../feedback/your-own-prior-claim-is-not-evidence.md) — Re-derive your own earlier diagnosis from the source before acting on it, and correct the record when it was wrong
- [check-an-upstream-item-live-before-naming-its-state](../feedback/check-an-upstream-item-live-before-naming-its-state.md) — Read an upstream issue or PR live (kind, state, merged_at, state_reason) before calling it open, filed or trackable
- [derive-enumerations-from-the-filesystem-and-warn](../feedback/derive-enumerations-from-the-filesystem-and-warn.md) — Derive lists of projects, homes or lines from the filesystem and warn when one is missing; never hand-enumerate
- [guard-a-derived-overwrite-on-its-payload](../feedback/guard-a-derived-overwrite-on-its-payload.md) — Before a derived value overwrites a stored one, guard on the payload count, not on the container being non-empty
- [never-pair-pipefail-with-grep-q-on-a-long-producer](../feedback/never-pair-pipefail-with-grep-q-on-a-long-producer.md) — Never branch on producer | grep -q under set -o pipefail; the producer's SIGPIPE turns a match into exit 141
- [reverify-prior-pass-rejections](../feedback/reverify-prior-pass-rejections.md) — In a multi-pass review, test the factual premise of an earlier pass's rejection before inheriting it
- [verify-before-destructive-or-debt-claims](../feedback/verify-before-destructive-or-debt-claims.md) — Before deleting flagged debt or forcing past a safety refusal, read the tool's own source; defer if not conclusive
- [verify-frontmatter-after-edit](../feedback/verify-frontmatter-after-edit.md) — After editing a file with YAML frontmatter, check the block survived; a formatter can collapse it to one token
- [before-recording-that-no-code-uses-a-file-or-folder-search-f](../feedback/before-recording-that-no-code-uses-a-file-or-folder-search-f.md) — To claim nothing uses a folder, search for how code builds the path, not only for the literal path
- [in-a-worktree-isolated-session-switching-the-session-to-anot](../feedback/in-a-worktree-isolated-session-switching-the-session-to-anot.md) — Wait for a background subagent to finish before switching the session's worktree; the guard then refuses its Bash
- [a-ruling-recorded-from-a-relay-quoted-only-keep-story-100-13](../feedback/a-ruling-recorded-from-a-relay-quoted-only-keep-story-100-13.md) — Quote an operator's whole turn when recording or relaying a ruling; a clause cut from a question reads as settled
- [when-you-count-or-diff-an-artifact-this-repository-s-own-cod](../feedback/when-you-count-or-diff-an-artifact-this-repository-s-own-cod.md) — Measure a repo artifact with the parser its consuming code ships, never with a regex written on the spot
- [a-verification-is-only-as-wide-as-its-scope-before-running-a](../feedback/a-verification-is-only-as-wide-as-its-scope-before-running-a.md) — Scope a verification to everything the command writes, not only to the project the task is about
- [before-killing-a-process-that-looks-hung-read-proc-pid-task](../feedback/before-killing-a-process-that-looks-hung-read-proc-pid-task.md) — Before killing a run that looks hung, read its wchan: a Python sleep and a socket wait look alike from outside
- [a-claim-that-a-change-breaks-a-station-verb-needs-the-verb-s](../feedback/a-claim-that-a-change-breaks-a-station-verb-needs-the-verb-s.md) — Before saying a change breaks a command, run the command on main and on the branch, not a dependency probe
- [a-hook-or-a-check-that-tells-a-person-where-another-tool-s-v](../feedback/a-hook-or-a-check-that-tells-a-person-where-another-tool-s-v.md) — A check that explains another tool's state prints that tool's own report, and a Spec states only what was measured
- [a-script-that-wraps-a-tool-which-writes-files-runs-that-tool](../feedback/a-script-that-wraps-a-tool-which-writes-files-runs-that-tool.md) — Run a wrapped file-writing tool in its own empty folder; install only what that run left there
- [a-planning-document-that-is-not-a-dated-review-record-must-n](../feedback/a-planning-document-that-is-not-a-dated-review-record-must-n.md) — Name each product by its Spec-unit slug outside a dated review record
- [doctor-cap-124-mismatch-the-flag-gate-skips-flag-default-env](../feedback/doctor-cap-124-mismatch-the-flag-gate-skips-flag-default-env.md) — Skip env-mismatch only for a permanent tree flag; a Story cleanup starting with permanent does not exempt
- [flag-off-pyforge-steward-derived-registries-keeps-the-oracle](../feedback/flag-off-pyforge-steward-derived-registries-keeps-the-oracle.md) — Flag OFF write_oracle_decision updates the shared oracle-map.md and does not create per-capability files
