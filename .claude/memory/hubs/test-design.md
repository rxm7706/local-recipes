# Writing and debugging tests

Read when: writing a test, or debugging one that fails in only one environment.

## Entries

- [a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t](../feedback/a-mutation-check-run-in-a-dispatch-worktree-is-not-private-t.md) — In a dispatch worktree mutate a copy, never the source: the auto-checkpoint commits whatever is on disk
- [marshal-s-copier-update-test-can-flake-once-in-a-long-while](../feedback/marshal-s-copier-update-test-can-flake-once-in-a-long-while.md) — Re-run a red marshal copier-update test alone; root-cause a recurrence, never retry or swallow the error
- [the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can](../feedback/the-local-pr-preflight-marshal-lane-pyforge-marshal-test-can.md) — A test red only under pr-preflight reads the lane: reproduce with its basetemp and the Guild PATH first
- [give-each-coverage-run-its-own-coverage-file](../feedback/give-each-coverage-run-its-own-coverage-file.md) — Give each concurrent coverage run in a worktree its own COVERAGE_FILE; they share .coverage otherwise
- [make-byte-comparison-tests-report-the-difference](../feedback/make-byte-comparison-tests-report-the-difference.md) — Make a byte-comparison test report what differs, not only which path, so a one-off failure can be traced
- [reproduce-ci-only-failures-in-a-fresh-clone](../feedback/reproduce-ci-only-failures-in-a-fresh-clone.md) — Reproduce a CI-only failure in a git clone --no-local with dev tools stripped from PATH
- [a-ratchet-test-asserts-subset-not-equality](../feedback/a-ratchet-test-asserts-subset-not-equality.md) — Make a test that pins a ratchet assert subset, not equality
- [never-importorskip-a-station-module-in-repo-scripts-tests](../feedback/never-importorskip-a-station-module-in-repo-scripts-tests.md) — Never importorskip a station module in a repo-root scripts test; pyforge-guild lacks atlas and warden
- [build-atlas-wasm-before-its-smoke-test](../feedback/build-atlas-wasm-before-its-smoke-test.md) — Run pyforge-atlas wasm/build.py before atlas's WASM smoke test; it skips until the build exists
- [grep-tests-for-a-literal-before-renaming-it](../feedback/grep-tests-for-a-literal-before-renaming-it.md) — Before renaming an entry point or rewording a message, grep the tests for the old literal
- [run-same-named-test-modules-in-separate-pytest-calls](../feedback/run-same-named-test-modules-in-separate-pytest-calls.md) — Run each station's same-named test module in its own pytest call; one call fails with 'import file mismatch'
- [prove-a-test-can-fail-before-trusting-it](../feedback/prove-a-test-can-fail-before-trusting-it.md) — Prove a new test can fail: mutate the line it guards, and start concurrency runs from state, not a clock
- [a-missing-batch-key-reads-could-not-run](../feedback/a-missing-batch-key-reads-could-not-run.md) — When reading a batch result keyed by name, treat a missing key as could-not-run, never as pass
- [register-a-spec-module-in-sys-modules-before-exec](../feedback/register-a-spec-module-in-sys-modules-before-exec.md) — Set sys.modules[spec.name] before exec_module when loading a module with dataclasses via spec_from_file_location
- [pf-a-regression-test-drives-the-real-mechanism-not-a-stub-of-it](../feedback/pf-a-regression-test-drives-the-real-mechanism-not-a-stub-of-it.md) — A regression test drives the real mechanism (real git, the shipped fixture), never a stub that restates it
