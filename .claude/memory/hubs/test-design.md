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
- [depth-shift-applies-only-across-the-moved-boundary](../feedback/depth-shift-applies-only-across-the-moved-boundary.md) — When moving a test tree deeper, bump only path references that escape the moved subtree; ones inside it keep their index
- [never-use-a-flag-that-may-ship-as-a-test-s-invalid-input](../feedback/never-use-a-flag-that-may-ship-as-a-test-s-invalid-input.md) — Never use a plausible future option as a test's invalid input; when it ships the test breaks for an unrelated reason
- [read-boolean-on-bad-tree-pins-openfeature-provider](../feedback/read-boolean-on-bad-tree-pins-openfeature-provider.md) — In tests, monkeypatch pyforge.core.flags.read_boolean; the real reader pins a process-wide flagd provider that leaks
- [replay-an-xdist-worker-s-order-to-find-a-polluter](../feedback/replay-an-xdist-worker-s-order-to-find-a-polluter.md) — Find the test that pollutes an xdist worker by replaying that worker's test order serially from its -v log
- [tea-lens-writes-test-review-md-at-repo-root](../feedback/tea-lens-writes-test-review-md-at-repo-root.md) — Pass --output to tea-test-review or delete its test-review.md; by default it writes the report at the repo root
- [write-a-flag-key-literally-in-its-two-state-test](../feedback/write-a-flag-key-literally-in-its-two-state-test.md) — Write a flag key as a literal next to flag_states in its two-state test; the flag gate reads test files as text
- [a-station-test-that-names-a-tracked-path-in-a-string-constan](../feedback/a-station-test-that-names-a-tracked-path-in-a-string-constan.md) — A path a station test names is a read: list it in both workflow triggers and its job's _paths array
- [a-test-that-starts-its-own-pytest-in-a-subprocess-must-drop](../feedback/a-test-that-starts-its-own-pytest-in-a-subprocess-must-drop.md) — A test that starts its own pytest drops every PYTEST_* variable; the preflight's --basetemp and options leak in
- [a-default-argument-bound-to-a-module-constant-def-f-path-mod](../feedback/a-default-argument-bound-to-a-module-constant-def-f-path-mod.md) — Resolve a module constant inside the function, not as a default argument, or a monkeypatch never reaches it
- [pytest-9-2-0-reads-a-node-s-id-from-id-while-pytest-xdist-3](../feedback/pytest-9-2-0-reads-a-node-s-id-from-id-while-pytest-xdist-3.md) — Never let a test's correctness rest on xdist_group: pytest 9.2.0 ignores pytest-xdist 3.8.0's group
- [a-herald-test-module-that-builds-the-docs-site-calls-pages-a](../feedback/a-herald-test-module-that-builds-the-docs-site-calls-pages-a.md) — Mark a test module that builds or reads docs-site live_tree, or the package half runs it
- [to-hand-each-test-a-copy-of-a-fixture-git-repository-copy-th](../feedback/to-hand-each-test-a-copy-of-a-fixture-git-repository-copy-th.md) — Copy a fixture git repo whole; git clone --local drops its identity, gpgsign and hooksPath
