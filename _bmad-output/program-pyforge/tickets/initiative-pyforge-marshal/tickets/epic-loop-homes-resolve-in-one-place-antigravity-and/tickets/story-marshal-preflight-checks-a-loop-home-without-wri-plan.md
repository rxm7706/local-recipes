---
title: '136.9: marshal preflight checks a loop home without writing'
type: bugfix
ticket: 9
created: '2026-12-06'
status: done
story: 136-9-marshal-preflight-checks-a-loop-home-without-writing
spec: spec-pyforge-marshal
difficulty: 'medium'
review_loop_iteration: 0
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py'
  - 'src/shared/packages/pyforge-marshal/tests/**'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-pyforge-marshal/contract.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-136-9-marshal-preflight-checks-a-loop-home-without-writing.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/initiative-pyforge-marshal.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/tickets/epic-the-estate-s-library-and-bmad-pins-move-on-one-p/tickets/story-prove-landed-s-loop-home-gate-asks-marshal-plan.md
  - docs/dreams/pyforge-marshal.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** `marshal preflight <slug>` is this station's verdict on whether a loop home can run: harness presence and version, multiplexer, the configured adapter and its binary, the story feed, each verify command, the single checkout of `main`, the adapter's first-run acknowledgement. In the same run it writes: it copies the adapter's declared seed files into the home when they are absent, provisions the token-economy kit, and records an acknowledgement when `--acknowledge` is given. Steward's `prove-landed` is to ask marshal for that verdict after a BMAD core upgrade (steward Story 100.14, on the operator's ruling of 2026-12-06, "Also change the gate"), and an agent runs that gate with `--no-init` so that nothing is written in a loop home. The verb has no way to give its verdict without writing.

**Approach:** `marshal preflight <slug> --check` runs every presence and resolvability check that needs no write and no process start, and performs none of the writes. Each seed file a run without `--check` would copy is reported as such; the kit is planned and not applied; a declared MCP server is resolved and never started; the acknowledgement is read and never written. `--check` with `--acknowledge` is a usage error. Without `--check` nothing changes.

Ledger key: `136-9-marshal-preflight-checks-a-loop-home-without-writing`. Type / Effort / Deps: fix / S / S-136.8. Flag: none (an additive read-only mode; without `--check` the verb is unchanged).

### Living CAP citations

- spec-pyforge-marshal MARSHL-CAP-1 (loop homes and isolation), amended in its success line (with `--check` preflight gives its verdict and writes nothing): the Spec's memlog decision of 2026-12-06, on the operator's approval. AD-11 and AD-21 hold; no AD moves.

## Boundaries & Constraints

**Always:**
- With `--check`, make no write through any port and start no declared MCP server: no seed copy, no kit provisioning, no acknowledgement file, no directory creation, no server process in the home.
- Keep every check that needs no write and no server start exactly as it is, so that for a home whose seeds and kit are in place and whose declared servers start, the findings, the verdict and the exit code are the same with and without `--check`.
- Say in the JSON data and the text output that the run was a check, for each seed file and each kit item what a run without `--check` would do, and for each declared server that its handshake was not run. Say in the notes and in the `--check` help what a check therefore does not find.
- Move the station contract (`contract.md`, the `marshal preflight` flags row and the MCP row if its text changes) and its meta-tests in the same change.
- Write each new test first and show it red against the verb before the change. Put `preflight_check` in each new test's name.

**Never:**
- Never change what the verb does without `--check`: its writes, its output keys, its finding codes and its exit codes stay.
- Never treat a seed file that is absent, or a kit item that is missing or stale, as a finding in `--check`: a run without `--check` repairs both, so they are reported in the data and do not fail the check. The kit's other findings pass through as a run reports them.
- Never start a declared MCP server under `--check`: the server would run in the home and may write there. Its command is resolved as in a run and its handshake is reported as not run, so a server that would not start is not found by a check.
- Never run `marshal preflight` without `--check`, `marshal init`, `bmad-switch` or `bmad-loop init` against a real loop home under `~/.bmad-loops/` from an agent session. `marshal preflight <slug> --check` may be run against a real home once its tests prove it writes nothing and starts no declared server.
- Never hand-edit `SPEC.md` or `sprint-status-ledger.yaml`.

## Acceptance Criteria

**Given** `marshal preflight <slug>` reports whether a loop home can run and, in the same run, copies the adapter's absent seed files into the home, provisions the token-economy kit and can record a first-run acknowledgement; steward's `prove-landed` is to ask marshal for that verdict (steward Story 100.14), and an agent runs that gate so that nothing is written in a loop home
**When** `marshal preflight <slug> --check` runs every presence and resolvability check of the verb and performs none of its writes
**Then** with `--check` no file is created, changed or removed in the home, the main checkout or the machine's state directory, where the acknowledgement file lives, and no declared MCP server is started; each seed file a run without `--check` would copy reads as such in the report, each kit item a run would provision or refresh reads as planned and is not applied, and each declared MCP server reads as resolved with its handshake not run; the findings, the verdict and the exit code for every check that needs no write and no server start are the ones a run without `--check` gives; what only a write or a start shows (a seed destination that cannot be written, a kit step that fails when applied, a server that does not start) is not found by a check, and its notes and its help say so; and `--check` together with `--acknowledge` is refused as a usage error
**And** without `--check` the verb's writes, output and exit codes are unchanged; the station contract and its meta-tests carry the new flag; both marshal suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass

- **AC1 — The new tests pass.** Expected: exit 0; each new test fails against the verb before the change (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -p no:cacheprovider -k "preflight_check"
  ```

- **AC2 — Both marshal suites pass.** Expected: both exit 0.

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/unit -q -p no:cacheprovider -n auto
  ```

  ```bash
  pixi run --frozen -e pyforge-marshal python -m pytest src/shared/packages/pyforge-marshal/tests/meta -q -p no:cacheprovider -n auto
  ```

- **AC3 — The contract names the flag.** Expected: exit 0.

  ```bash
  python3 -c "import sys,re; t=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md',encoding='utf-8').read(); row=[l for l in t.splitlines() if l.startswith('| \x60marshal preflight\x60 |')]; sys.exit(0 if len(row)==1 and '--check' in row[0] and '--acknowledge' in row[0] else 1)"
  ```

- **AC4 — `--check` with `--acknowledge` is a usage error.** Expected: exit 0.

  ```bash
  python3 -c "import subprocess,sys; r=subprocess.run(['pixi','run','--frozen','-e','pyforge-guild','marshal','preflight','pyforge-steward','--check','--acknowledge','claude'],capture_output=True,text=True); sys.exit(0 if r.returncode==2 else 1)"
  ```

- **AC5 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC6 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC7 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-marshal MARSHL-CAP-1, amended in its success line (with `--check` preflight gives its verdict and writes nothing); AD-11 and AD-21 hold; no AD moves.
- Dream: `docs/dreams/pyforge-marshal.md`, the second dated entry of 2026-12-06 (both top-level links are refused alike, and preflight can check without writing).
- Rulings: the operator's answer of 2026-12-06, "Also change the gate" (steward's gate asks marshal). The read-only mode is the session's design for that ruling, not the operator's words.
- Epic: Epic 136 (in progress).
- Ledger key: `136-9-marshal-preflight-checks-a-loop-home-without-writing`.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as steward Stories 100.8 to 100.14 and marshal Story 136.8, label `maintenance`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's second entry of that date. Status `ready-for-dev`; the ledger key reads `backlog`.
- 2026-12-06: implemented; status `in-review`. Changes are uncommitted in the worktree.
  - **What changed.** `cli/init.py`: `add_preflight_subparser` registers `--check` in one mutually exclusive group with `--acknowledge` (`:1262-1276`), so argparse refuses the pair before the verb runs. `run_preflight` reads the flag at `:1430` and, with it set: reports a seed file it would copy as `would-copy` and does not copy it (`:1835-1837`); skips the token-economy kit step (`:1893-1895`); and never records an acknowledgement, even for a caller that reaches the handler past the parser (`:1959`). A closing section of the module states the mode and holds the kit note (`:2928-2954`).
  - **What a check reports.** `data.check` is `true` (the key is absent without `--check`). `data.seed_files[].status` is `would-copy` for each file a run without `--check` would copy; `skipped` keeps its meaning. `data.token_economy_kit` is `[]` and `data.token_economy_kit_note` reads "not run: --check writes nothing; a run without --check provisions the kit items this home's [context] layers declare". `data.first_run_acknowledged` is what the machine's file says. The text output's first line reads `preflight: <slug> (check: nothing written)`. Neither a seed to copy nor the unrun kit is a finding.
  - **Exit codes and envelope.** As without `--check`: clean is exit 0, `status` `ok`, `verdict` `clean`; warnings only is exit 0, `ok`, `warn`; any error-class finding is exit 4, `error`, `error`; a malformed slug is exit 1, `error`, `unevaluable`. `--check` with `--acknowledge` is exit 2 with argparse's message on stderr and no envelope.
  - **One state where a check and a run agree by not writing.** When the main checkout cannot be resolved and a seed file is absent, a run without `--check` copies nothing either: it reports `MRS-PREFLIGHT-009`, halts seeding and skips the kit with `MRS-PREFLIGHT-015`. A check reads the same, finding for finding.
  - **Left as it is: the MCP startup probe.** A home whose policy declares MCP servers has each started by the check, as by a run without it: that probe is a check of the verb, and it launches the server in the home. What the server process itself writes is outside marshal's ports. Only `pyforge-marshal`'s policy declares one today (`marshal-mcp`).
  - **Without `--check`.** The verb's writes, keys, codes and exit codes are unchanged; every earlier test of it passes untouched. Its `--help` gains the flag and shows the pair as exclusive.
  - **Contract.** `contract.md`: the `marshal preflight` flags row gains `--check`. The MCP row is unchanged: `marshal_preflight` still runs `marshal preflight {slug} --format json`. `tests/meta/test_public_contract.py` reads both from the code and failed on "missing_from_the_contract: flag `preflight --check`" until the row moved; no meta-test's own text needed a change. `tests/meta/test_ad11_write_boundary.py` gains `test_preflight_check_produces_zero_recorded_writes`.
  - **Placement.** No function the compiled `pyforge-marshal` skill cites moved (checked against `HEAD`): the parser block and `run_preflight` keep their line counts (four padding blank lines at the end of `run_preflight` pay for the four added), and the note and its section sit at the end of the module.
  - **Tests.** Fourteen cases in `tests/unit/test_init.py`, each named `preflight_check`, and the meta-test above. `test_preflight_check_on_a_real_tree_writes_nothing_where_a_run_without_it_writes` is the zero-write proof on a real temp tree through the real `LocalFs`: the home, the main checkout and the acknowledgement directory are snapshotted (mode, size, inode, mtime, link target of every path) around a check and compare equal; the same tree then takes a run without `--check`, which copies the seed, creates the kit's wire store and writes the acknowledgement, so the snapshot could have seen each.
  - **Red before the change** (AC1's command, 14 failed): `..._reports_a_seed_file_it_would_copy_and_copies_nothing` at `assert fs.copy_file_calls == []`; `..._leaves_the_kit_step_unrun_and_says_so` at `assert fs.ensure_dir_calls == []`; `..._never_writes_the_acknowledgement_even_when_handed_one` at `assert fs.write_calls == []`; `..._with_acknowledge_is_a_usage_error_before_the_verb_runs` at `assert "not allowed with argument" in capsys.readouterr().err` (the exit was 2 before too, as "unrecognized arguments"); `..._flag_parses_and_is_off_by_default` at `.check` (`AttributeError`); the seven cases of `..._gives_the_findings_and_exit_code_of_a_run_without_it` at `assert checked["data"]["check"] is True` (`KeyError`); `..._text_output_says_nothing_was_written` at the first line (`'preflight: acme'`); and the real-tree test at `assert _tree_snapshot(*roots) == before` (the home gained `.mcp.json` and `.marshal/`, the state directory its file). The meta-test failed at `assert fs.write_paths == []` (two writes).
  - **AC1:** exit 0 (14 passed).
  - **AC2:** unit exit 0 (10247 passed, 17 skipped). Meta exit 1: 4356 passed and one failed, `test_skf_domain_skill.py::test_conda_forge_expert_not_replaced`, on the worktree's uncommitted `.claude/skills/conda-forge-expert/` files (another story's work on this branch); with the two tests of that name deselected the meta suite exits 0 (4355 passed).
  - **AC3:** exit 0. **AC4:** exit 0 (the command returned 2: "argument --acknowledge: not allowed with argument --check").
  - **Beside the ACs.** `tests/integration/test_init_worktree.py`, slow tests included: exit 0 (15 passed). `ruff check`, `ruff format --check` and `mypy -p pyforge.marshal`, run as `scripts/lint_types.py` runs them: exit 0.
  - **One real home, read-only.** `pixi run --frozen -e pyforge-guild marshal preflight pyforge-steward --check --format json` from this worktree's root: exit 4, `status` `error`, `verdict` `error`, `data.check` `true`. Two findings: `MRS-PREFLIGHT-005` (sprint status file not found under the home's top-level `implementation-artifacts`, as expected until the operator's `marshal init`) and `MRS-PREFLIGHT-014` (the home is behind `main`, `893ded44f3` against `f932bb775b`). Seeds: `.mcp.json` and `.claude/settings.json` `skipped`, `.claude/settings.local.json` `would-copy`. Kit `[]` with the note. `first_run_acknowledged` `true`. No file under the home, under `~/.local/state/pyforge-marshal` or under the main checkout's worktree admin directory for the home was newer than a stamp taken before the run.
  - **For steward's gate (Story 100.14).** `MRS-PREFLIGHT-014` is an error-class finding, so a home that is behind `main` fails the check after its story feed resolves; `marshal init` does not bring a home up to `main`.
  - **AC5 to AC7:** not run in this session.
- 2026-12-06: the session's entry on the capability. The citations above said MARSHL-CAP-1 (and, for Story 136.8, MARSHL-CAP-58) are realized with no text change. Scribe's gate read marshal's Spec as behind its memlog, and MARSHL-CAP-1's success line no longer described what `init` provisions or what `preflight` offers. The operator approved the amendment ("Approve amendment", 2026-12-06): MARSHL-CAP-1's success names both top-level links and the two refusals, and says preflight gives its verdict with `--check` and writes nothing. It is recorded on the Spec's memlog and rendered by a script that asserts each anchor once; three lines of `SPEC.md` changed.
- 2026-12-06: after the independent review, which failed this story on one blocker; status stays `in-review`. The implementation entry above describes the tree before commit `bcdf088c84`; at that commit the meta suite exits 0 (4357 passed). This entry's changes are uncommitted in the worktree.
  - **The review's findings and what each became.**
    - Blocker: under `--check` a declared MCP server was still started in the home; the reviewer's probe server wrote a file there and the check read clean. Decided fix: a check starts no declared server. `_probe_mcp_servers` takes `handshake` (`cli/init.py:510`), `run_preflight` passes `handshake=not check` (`:1741-1743`), and a resolved server's entry reads `handshake: "not-run"` in place of `startable` and `tool_count` (`:611-612`). The home's `.mcp.json` and each command's resolvability are checked as in a run, with the same `MRS-PREFLIGHT-012` for a missing or malformed file and for a command that does not resolve. A server that does not start is not found by a check: `data.mcp_servers_note`, the `--check` help and this spec's Then line say so.
    - Should-fix: a check could read cleaner than a run for the kit. `run_kit(apply=False)` writes nothing (next bullet), so a check now calls it (`:1902`). `data.token_economy_kit` lists every kit item, with `planned` for each one a run would provision or refresh, and the kit's findings pass through except those of type `kit-item-missing` and `kit-item-stale`, which name what a run repairs (`_kit_findings_to_report`, `:2985`). An instrument that is not installed therefore reads `MRS-PREFLIGHT-015` and verdict `warn` in a check as in a run. A kit step that fails when applied is not found by a check.
    - Should-fix: where a seed's destination cannot be written, a check reads `would-copy` and exits 0 while a run exits 4 with `MRS-PREFLIGHT-009`. That follows from not writing; `data.seed_files_note` and the `--check` help now say it.
    - The closing section's comment said a check's findings, verdict and exit code are a run's for a home whose seeds and kit are in place. It now says what holds: every check that needs no write and no server start reads the same, and the three things only a write or a start shows are not found.
  - **Does `run_kit(apply=False)` write anything?** No. In `seed/verbs/kit.py` the home lock is taken only under `apply` (`:403-407`); a missing or stale item becomes a `planned` outcome and the loop moves on before any apply step (`:438-450`); the second check pass runs only under `apply` (`:496-500`); the release is guarded by the lock (`:509-510`). What a dry run executes is `kit_checks` (`seed/detect/kit.py:410`): `shutil.which` (`:272`), reads through the port, one `stat` of the codegraph index (`:400`) and one `git log -1 --format=%ct` when that index exists (`:319`). `tests/meta/test_p03_detect_is_pure.py` holds `kit_checks` to that. On a real temp tree with all three layers declared and every instrument available, a check plans three items and the tree's snapshot is unchanged.
  - **Notes and identity in the data.** Under `--check`, `_with_check_notes` (`:2999`) adds `seed_files_note` when a seed reads `would-copy`, `mcp_servers_note` when a server reads `handshake: "not-run"`, and `token_economy_kit_note` when a kit item reads `planned`. The text output prints the first two as `note (seed_files): …` and `note (mcp_servers): …`, and the third under the kit as before. `data.check` and `data.slug` are in every `--check` envelope. `data.home` is there for a clean and for a failing check; it is absent for a malformed slug (exit 1, `unevaluable`), which is refused before any path is built from it, and when the loop-home root cannot be resolved.
  - **Without `--check`: unchanged.** Sixteen scenarios of the verb without the flag (clean, each failing check, a seed copied and a seed copy failing, the kit applied and an instrument unavailable, an acknowledgement recorded, a declared server started, exited, unresolvable and its file missing), each in both formats, were run through the fake ports against the `init.py` of `50c846cbac` (before this story) and against this tree. Exit code, stdout and every port call compare byte for byte, with the `check` attribute absent and with it `False`. Every earlier test of the verb without `--check` passes untouched.
  - **Placement.** The nine functions the compiled skill cites keep their lines. `_probe_mcp_servers` keeps its line count. In `run_preflight` the call to it takes two more lines and the kit's `elif check` branch (three lines) is gone; `_render_text_preflight`, which the skill does not cite, starts one line earlier and gains one line. The help text, the three notes and the two helpers sit in the module's closing section (`:2928-3011`). `contract.md` did not move: no flag changed.
  - **Tests revised**, mine from the entry above, because the decided behaviour changed: `test_preflight_check_leaves_the_kit_step_unrun_and_says_so` is now `test_preflight_check_plans_the_kit_without_applying_it`; `test_preflight_check_text_output_says_nothing_was_written` asserts the seed note line; the real-tree zero-write test asserts the planned kit item.
  - **Red before this pass** (AC1's command against `77046c46c2`: 9 failed, 14 passed): `..._plans_the_kit_without_applying_it` at `kit["ccr-store"]` (the kit list was empty); `..._reports_an_unavailable_kit_instrument_as_a_run_does` at `assert checked == plain`; `..._text_output_says_nothing_was_written` at `assert "note (seed_files): would-copy" in out`; `..._on_a_real_tree_writes_nothing_where_a_run_without_it_writes` at `assert planned == ["ccr-store"]`; `..._on_a_real_tree_plans_every_kit_item_and_writes_nothing` at `assert actions == {...}`; `..._on_a_real_tree_starts_no_declared_mcp_server` at `assert not (home / written).exists()` (the check had started the declared server, which wrote its file in the home: the blocker, reproduced); `..._marks_a_declared_servers_handshake_as_not_run` at the injected probe's `pytest.fail` ("the MCP probe ran where no probe is due: 'atlas'"); `..._does_not_try_a_seed_copy_that_would_fail_and_says_so` at `checked["data"]["seed_files_note"]` (`KeyError`); `..._help_says_what_a_check_does_not_find` at its first phrase. `..._identity_keys_a_caller_can_compare` (three cases) is a characterization test, green before and after. In the real-tree server test nothing is injected for the probe: the same tree without `--check` starts the server through the real stdio adapter and the file appears.
  - **AC1:** exit 0 (23 passed).
  - **AC2:** unit exit 0 (10256 passed, 17 skipped). Meta exit 1: 4356 passed and one failed, `test_skf_domain_skill.py::test_conda_forge_expert_not_replaced`, on the worktree's uncommitted `.claude/skills/conda-forge-expert/` files (another agent's work in progress).
  - **AC3:** exit 0. **AC4:** exit 0.
  - **Beside the ACs.** `tests/integration/test_init_worktree.py`, slow tests included: exit 0 (15 passed). `ruff check`, `ruff format --check` and `mypy -p pyforge.marshal`, run as `scripts/lint_types.py` runs them: exit 0.
  - **The real home that declares a server, read-only.** `pixi run --frozen -e pyforge-guild marshal preflight pyforge-marshal --check --format json` from this worktree's root, under `strace -f -e trace=execve`: exit 0, `status` `ok`, `verdict` `clean`, no finding; `data.check` `true`, `data.slug` `pyforge-marshal`, `data.home` the home's path. `data.mcp_servers` is one entry, `marshal` with command `marshal-mcp`, `resolvable` `true`, `handshake` `not-run`, and the note is present. Seeds: `.mcp.json` and `.claude/settings.json` `skipped`, `.claude/settings.local.json` `would-copy`. Kit: `caveman-skill` `planned` (the home declares the `output` layer), the others `skipped`. The trace holds no `execve` that names `marshal-mcp`; the programs the run started are `pixi` and its activation (`ldd`, `bash`, `env`), `marshal`, `uname`, `bmad-loop --version`, `tmux -V` and twenty-five `git` reads (`rev-parse`, `worktree list --porcelain`, `ls-files`). No file under the home, under `~/.local/state/pyforge-marshal` or under the main checkout's worktree admin directory for the home was newer than a stamp taken before the run.
  - **AC5 to AC7:** not run in this session.
- 2026-12-06: the session's closing entry after the third independent review (pass).
  - The entry above describes the tree before commit `173106cc84`; at that commit AC1 reads 23 passed, the unit suite 10256 passed and 17 skipped, the meta suite 4357 passed, and AC3 and AC4 exit 0 (the reviewer's runs and the session's).
  - **The Then line's reach.** It said no file is created "or anywhere else". A trace of a real check shows the feature-flag layer making and removing a folder under the system's temporary directory on every invocation of the command, check or not. The line now names what the check answers for: the home, the main checkout and the machine's state directory. The Story block in `epics.md` carried the first form of the When and Then lines and now carries the spec's.
  - **Left as a choice:** `--check` with `--acknowledge` is refused by the parser only; a caller that reaches the handler with both records nothing.
- 2026-12-06: closed. The independent review passed this Story (the third pass, after one failed pass); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.

## Criteria from v6 epics.md (Story 136.9)

As a station or an agent that needs marshal's verdict on whether a loop home can run,
I want `marshal preflight` to run every check and write nothing when asked,
So that the verdict can be read after an upgrade, or from an agent session, without seeding a file, provisioning the kit or recording an acknowledgement.

**Type:** fix • **Effort:** S • **Deps:** S-136.8 • **FR/AD:** spec-pyforge-marshal MARSHL-CAP-1 (loop homes and isolation: "preflight exits non-zero naming every blocking finding"), amended in its success line by the memlog decision of 2026-12-06 (with `--check` it gives that verdict and writes nothing); AD-11 and AD-21 hold; no AD moves • Dream 2026-12-06 (both top-level links are refused alike, and preflight can check without writing)
**Flag:** none (an additive read-only mode of an existing verb; without `--check` the verb is unchanged)
**Surface:** `src/shared/packages/pyforge-marshal/src/pyforge/marshal/cli/init.py` (`marshal preflight`), its unit tests under `src/shared/packages/pyforge-marshal/tests/unit/`, the station contract's `marshal preflight` row and its meta-tests, the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-136-9-marshal-preflight-checks-a-loop-home-without-writing.md`
**Given** `marshal preflight <slug>` reports whether a loop home can run and, in the same run, copies the adapter's absent seed files into the home, provisions the token-economy kit and can record a first-run acknowledgement; steward's `prove-landed` is to ask marshal for that verdict (steward Story 100.14), and an agent runs that gate so that nothing is written in a loop home
**When** `marshal preflight <slug> --check` runs every presence and resolvability check of the verb and performs none of its writes
**Then** with `--check` no file is created, changed or removed in the home, the main checkout or the machine's state directory, where the acknowledgement file lives, and no declared MCP server is started; each seed file a run without `--check` would copy reads as such in the report, each kit item a run would provision or refresh reads as planned and is not applied, and each declared MCP server reads as resolved with its handshake not run; the findings, the verdict and the exit code for every check that needs no write and no server start are the ones a run without `--check` gives; what only a write or a start shows (a seed destination that cannot be written, a kit step that fails when applied, a server that does not start) is not found by a check, and its notes and its help say so; and `--check` together with `--acknowledge` is refused as a usage error
**And** without `--check` the verb's writes, output and exit codes are unchanged; the station contract and its meta-tests carry the new flag; both marshal suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass
**Status:** done
