---
title: "100.14: prove-landed's loop-home gate asks marshal"
type: bugfix
ticket: 14
created: '2026-12-06'
status: done
story: 100-14-prove-landed-s-loop-home-gate-asks-marshal
spec: spec-pyforge-steward
difficulty: 'medium'
review_loop_iteration: 1
followup_review_recommended: false
declared_low_risk: false
surface:
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py'
  - 'src/shared/packages/pyforge-steward/src/pyforge/steward/cli.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_upgrade_native_path_spot_checks.py'
  - 'src/shared/packages/pyforge-steward/tests/unit/test_loop_home_root_follows_the_resolver.py'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/contract.md'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-pyforge-steward/SPEC.md'
  - 'docs/how-to/upgrade-bmad-core.md'
  - 'scripts/.spec-surface-baseline.json'
  - '_bmad-output/projects/pyforge-steward/planning-artifacts/specs/spec-100-14-prove-landed-s-loop-home-gate-asks-marshal.md'
context:
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-steward/archive-v6/epics.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/tickets/epic-loop-homes-resolve-in-one-place-antigravity-and/tickets/story-marshal-preflight-checks-a-loop-home-without-wri-plan.md
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/pyforge-marshal/contract.md
  - docs/dreams/pyforge-steward.md
  - docs/how-to/upgrade-bmad-core.md
warnings: []
deferred: []
---

<intent-contract>

## Intent

**Problem:** After a BMAD core upgrade, `prove-landed` gives one verdict from three gates. For the loop homes it lists the folders under the loop-home root itself and runs `bmad-loop validate` in each (`upgrade.py`, `_list_loop_homes` and `run_loop_home_gate`). Marshal owns the loop homes. It lists them (`marshal homes`), and it has its own verdict on whether a home can run (`marshal preflight`): harness version, multiplexer, adapter, story feed, verify commands, the single checkout of `main`. Steward's gate asks none of that; it runs another station's harness directly, with none of the settings marshal runs it with. On 2026-12-06 the gate read red on all eight homes; the cause was real and was marshal's (marshal Story 136.8), and the operator, told so and asked to confirm that remedy alone, ruled "Also change the gate".

**Approach:** The gate asks marshal. It takes the homes from `marshal homes --format json` and fails a home marshal reports as desynced. For each home it then asks `marshal preflight <slug> --check --format json`, the read-only mode marshal Story 136.9 adds, and passes the home when that reads ok. The relay refresh stays what it was: `bmad-loop init --project <home>` in each home unless `--no-init` is given; it is the duty's one write outside the repository and the reason STEWRD-CAP-13 exists (a core upgrade leaves each home's hook relay stale). `bmad-loop validate` is no longer called. STEWRD-CAP-13's intent and success lines name `bmad-loop validate`, so the capability is amended by a memlog decision and the render the operator approved.

Ledger key: `100-14-prove-landed-s-loop-home-gate-asks-marshal`. Type / Effort / Deps: fix / M / marshal S-136.9. Flag: none (a fix).

### Living CAP citations

- spec-pyforge-steward STEWRD-CAP-13 (post-apply verification gate), amended in its intent and success lines; no AD moves.

## Boundaries & Constraints

**Always:**
- Reach marshal only through its console script and its JSON output; import nothing from `pyforge.marshal`.
- Keep the report's keys, the gate names (`loop-home:<name>`) and the duty's exit codes.
- Keep `--no-init` free of any command that writes in a loop home: with it the gate runs `marshal homes` and `marshal preflight --check` only.
- Say in a failed gate's detail what marshal said: its finding codes, or why marshal could not be asked.
- Write each new test first and show it red against the gate before the change.

**Never:**
- Never run `bmad-loop validate` from the gate, and never run `marshal preflight` without `--check` from it.
- Never run `marshal init`, or `prove-landed` without `--no-init`, from an agent session.
- Never hand-edit `SPEC.md`: the amendment is a memlog decision line and the script render the operator approved for this session.
- Never change the drift-integrity gate, the CFE meta-test gate or the native spot checks.

## Acceptance Criteria

**Given** `prove-landed` lists loop homes by reading a directory and judges each with `bmad-loop validate`, a tool of another station's tree, run with none of the settings marshal runs it with; marshal owns the homes, lists them with `marshal homes` and judges whether one can run with `marshal preflight`, which gains a read-only `--check` in marshal Story 136.9; and the operator ruled on 2026-12-06 "Also change the gate"
**When** the gate takes its homes from `marshal homes --format json`, refreshes each home's hook relay with `bmad-loop init` unless `--no-init` is given, and asks `marshal preflight <slug> --check --format json` for each
**Then** a home passes when marshal lists it as not desynced and its preflight check, of that home and no other, reads ok, and fails with marshal's finding codes otherwise; a root given to the duty selects among the homes marshal lists, and a root with none under it is a failed gate that refreshes nothing; with `--no-init` the gate runs no command that writes in a loop home; a machine where `marshal` is not on the path, or where it lists no home, is a failed gate that says so; and the report keeps its keys and its exit codes
**And** `bmad-loop validate` is no longer called; the relay refresh is unchanged; the contract row, the how-to and STEWRD-CAP-13's text say what the gate asks; both steward suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass; and after the operator's `marshal init` runs, `prove-landed --no-init` reads its loop-home gates from marshal

- **AC1 — The gate's tests pass.** Expected: exit 0; each new test fails against the gate before the change (shown red in the Spec Change Log).

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py -q -p no:cacheprovider
  ```

- **AC2 — The gate no longer calls `bmad-loop validate`, and it calls marshal's check.** Expected: exit 0.

  ```bash
  python3 -c "import re,sys; t=open('src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py',encoding='utf-8').read(); sys.exit(0 if not re.search(r'\[[^\]]*\"validate\"', t) and '\"preflight\"' in t and '\"--check\"' in t and '\"homes\"' in t else 1)"
  ```

- **AC3 — STEWRD-CAP-13 and STEWRD-CAP-15 read as amended, and the contract row and the how-to say what the gate asks.** Expected: exit 0.

  ```bash
  python3 -c "import sys; s=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md',encoding='utf-8').read(); c=open('_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/pyforge-steward/contract.md',encoding='utf-8').read(); h=open('docs/how-to/upgrade-bmad-core.md',encoding='utf-8').read(); cap13=s[s.index('- **STEWRD-CAP-13 '):s.index('- **STEWRD-CAP-14 ')]; cap15=s[s.index('- **STEWRD-CAP-15 '):s.index('- **STEWRD-CAP-16 ')]; sys.exit(0 if 'marshal preflight' in cap13 and 'bmad-loop validate' not in cap13 and 'stops the channel-' not in cap15 and 'packaged source' in cap15 and 'marshal preflight' in c and 'marshal preflight' in h else 1)"
  ```

- **AC4 — Both steward suites pass.** Expected: both exit 0.

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/unit -q -p no:cacheprovider -n auto
  ```

  ```bash
  pixi run --frozen -e pyforge-steward python -m pytest src/shared/packages/pyforge-steward/tests/meta -q -p no:cacheprovider -n auto
  ```

- **AC5 — On this machine the gate reads every loop home from marshal, and writes nothing.** Expected: exit 0. It reads the report, which a failed duty prints on stderr, not the duty's exit code: until the operator has run `marshal init` for each home, marshal's check fails each home on its story feed and the duty exits 1.

  ```bash
  python3 -c "import subprocess,sys,json; r=subprocess.run(['pixi','run','--frozen','-e','pyforge-guild','pyforge','steward','upgrade','prove-landed','--no-init','--skip-native-spot-checks','--json'],capture_output=True,text=True); o=r.stdout if '{' in r.stdout else r.stderr; d=json.loads(o[o.index('{'):]); g=[x for x in d['gates'] if x['name'].startswith('loop-home:')]; print(r.returncode,[(x['name'],x['ok'],x['detail'][:70]) for x in g]); sys.exit(0 if len(g)==8 and all('marshal' in x['detail'] and not x['mutated'] for x in g) else 1)"
  ```

- **AC6 — After the operator's `marshal init` runs, the whole verdict is green.** Expected: exit 0 after those runs.

  ```bash
  pixi run --frozen -e pyforge-guild pyforge steward upgrade prove-landed --no-init
  ```

- **AC7 — No governed path is left unreconciled.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild spec-surface-check
  ```

- **AC8 — The repo-scope detectors pass.** Expected: exit 0.

  ```bash
  pixi run -e pyforge-guild detectors-ci
  ```

- **AC9 — The full local gate passes.** Expected: exit 0.

  ```bash
  PYFORGE_PREFLIGHT_SCOPE=full pixi run -e pyforge-guild pr-preflight
  ```

</intent-contract>

## Binding

- Capabilities: spec-pyforge-steward STEWRD-CAP-13, amended; no AD moves.
- Dream: `docs/dreams/pyforge-steward.md`, the third entry dated 2026-12-06, its second bullet.
- Rulings: the operator's answer of 2026-12-06, told that the loop-home fix had been moved into `marshal init` with steward's gate unchanged and asked to confirm: "Also change the gate". The same day, on a Spec sentence this change disproved: "Amend now (Recommended)"; the render of STEWRD-CAP-13 uses the route that answer approved.
- The session's design, not the operator's words: the gate calls marshal's read-only `preflight --check` in both modes and keeps the relay refresh; a home marshal passes with warnings passes the gate, which counts them and says the home is not clean, where the old gate failed a home on any warning; a root given to the duty selects among the homes marshal lists; and STEWRD-CAP-13's text was amended by the route the operator had approved for STEWRD-CAP-15's sentence, an extension the operator then confirmed ("Confirm (Recommended)", 2026-12-06).
- Epic: Epic 100, done; this Story joins it, and the ledger roll-up reopens and closes the epic key.
- Ledger key: `100-14-prove-landed-s-loop-home-gate-asks-marshal`.
- Closes: `DW-steward-100-9`, with marshal Story 136.8 and the operator's `marshal init` runs.
- Landing: branch `bmad-v7-addendum-2026-12-06`, the same PR as Stories 100.8 to 100.13, label `maintenance`.

## Verification

**Commands:** the Acceptance Criteria above, each read from its exit code.

## Spec Change Log

- 2026-12-06: minted on branch `bmad-v7-addendum-2026-12-06` from the station Dream's third entry of that date, on the operator's ruling "Also change the gate". Status `ready-for-dev`; the ledger key reads `backlog`.
- 2026-12-06: implemented.
  - **Red first.** The eighteen new cases were written before the code; the test module then failed at import (`cannot import name 'MarshalLoopHome'`), so none ran. After the change the module's 29 cases pass.
  - **The code** (`src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py`). `list_marshal_loop_homes` runs `marshal homes --format json` from the repository and returns the homes sorted by slug, or the reason none could be listed; a root given to the duty reaches marshal as `BMAD_LOOP_HOME_ROOT`, and no root is passed when none is given. `run_loop_home_gate` fails a home marshal lists as desynced without running anything in it, runs the relay refresh unless told not to, then runs `marshal preflight <slug> --check --format json` and passes the home when the exit code is 0 and the envelope's status is `ok`; a failed home's detail carries marshal's finding codes and messages. A spawn failure, an unreadable answer and a zero exit with a status that is not `ok` are each a failed gate that says so. `bmad-loop validate` is no longer called anywhere in the module.
  - **What marshal's envelope gives** (marshal Story 136.9's log): clean is exit 0 with status `ok`; warnings alone are exit 0 with status `ok` and verdict `warn`; any error-class finding is exit 4 with status `error`. The gate follows marshal's verdict: it counts the warnings and does not fail on them, where the old gate failed a home on any warning of `bmad-loop validate`.
  - **Older tests whose arrangement moved.** Every test that drives the report with an injected home runner now also injects the homes, as marshal would list the fixture's folders (`test_upgrade_prove_landed.py`, `test_upgrade_native_path_spot_checks.py`); their assertions are unchanged. One test's assertions changed with the behaviour: `test_prove_landed_report_loop_home_follows_the_resolver` asserted that the report visits the folders under the resolver's root; the report no longer reads folders, so it now asserts that the report asks marshal with no root of its own and names the resolver's root when marshal lists no home. `_list_loop_homes` stays in the module: `estate realize` reads it.
  - **The capability, the contract and the how-to.** STEWRD-CAP-13's intent and success are rendered as the memlog decision of this date gives them; the contract's `prove-landed` row and its row of commands the station shells name the two marshal commands; the how-to's step 4 says what the gate asks.
  - **Green.** AC1 exit 0 (29 passed); AC2 exit 0; AC3 exit 0; AC4's unit suite exit 0 (4,364 passed, 5 skipped), its meta suite read after the commit that holds the conda-forge-expert change; AC5 exit 0 on this machine: eight loop-home gates, each read from marshal, none mutated, and no file under the loop-home root newer than a stamp taken before the run.
  - **AC5's command corrected.** It read the report from stdout; a failed duty prints it on stderr.
  - **Two things the first real run showed.** Each home's check fails on two findings, not one: `MRS-PREFLIGHT-005`, the story feed that marshal Story 136.8 repairs once the operator runs `marshal init`, and `MRS-PREFLIGHT-014`, the home is behind `main`. So AC6 needs the operator's `marshal init` for each home and a `marshal refresh`. And marshal's check starts the MCP servers a home's policy declares, as a run without `--check` does; what such a server writes is outside marshal's ports and was not measured.
  - Status `in-review`. AC6 waits for the operator; AC7 to AC9 are read after the reconcile.
- 2026-12-06: the operator's runs, read from the session's terminal: `marshal init` for each of the eight homes, each printing `symlink: done` and every other step `skipped`; then `marshal refresh`, which fast-forwarded all eight homes to `origin/main` (`f932bb775ba5`), pushed each `loop/<slug>` branch and rendered each policy. **AC6 exit 0:** `prove-landed --no-init` reads verdict PASS, 8/8 homes clean, each loop-home gate "marshal preflight --check: clean", the drift-integrity and CFE gates ok, and seven of seven advisory spot checks ok. `DW-steward-100-9` is resolved.
- 2026-12-06: the independent review at `35f03c18df`: fail, two blockers. The session checked each finding before acting on it.
  - **Blocker: a guard that runs on every pull request was red.** `tests/scripts/test_loop_home_has_one_resolver.py` allows the name of the loop-home root variable in the resolver and the pins alone; the gate's lister held it as a dictionary key. Reproduced (1 failed, 8 passed), and exit 0 after the fix (9 passed).
  - **Blocker: a root given to the duty selected nothing.** The entry above says "a root given to the duty reaches marshal as `BMAD_LOOP_HOME_ROOT`". It did reach `marshal homes`, which does not read it: that verb lists every `loop/*` worktree of the repository. So `prove-landed --loops-home <an empty folder>` judged the eight real homes and passed, and without `--no-init` it would have refreshed the relays in homes the caller had not named. Now the lister hands marshal no environment of its own and applies the root itself: only the listed homes under it are judged, and a root with none under it is a failed gate that says how many marshal lists elsewhere. And since `marshal preflight` resolves a home from the slug and its own root, a clean answer passes a home only when it carries `data.check` true, names that project and names that home's path. On this machine: with an empty root the duty exits 1 and reads "marshal lists no loop home under … (it lists 8 elsewhere)"; with the real root named it exits 0, 8/8 clean.
  - **Unpinned properties, now pinned.** Four mutations, each on the module and then reverted, each killed: the relay refresh hard-coded on (one test fails), the exit code ignored (one), the root not applied (three), the answer not compared with the home (five). Two of the new tests drive the report through the real lister and the real gate over a recorded runner, so `--no-init` is followed from the report to the command.
  - **"Red first", said precisely.** The first entry's red was a failed import, which shows the module's new names were absent and not that each test fails. For this round the tests were rewritten first and run against the gate as committed: 23 failed and 16 passed, by the committed test file against the module at `77046c46c2` (the session's own run, made before two of the tests were finished, read 25). Most failed on the runner's changed signature; those that fail for the behaviour alone are the named-root cases, the answer-identity cases and the warnings case.
  - **Counts.** The first entry said eighteen new cases; the module then collected 29 against 12 before the Story, so seventeen. It collects 39 now.
  - **The verb's own help described the old gate.** `cli.py`'s help for `prove-landed`, `--loops-home` and `--no-init` (and for the `verify` alias) now says what the gate asks; so does the comment on the trap constant in `upgrade.py`.
  - **Warnings.** A home marshal passes with warnings passes the gate. That was only in this log; it is now in the Binding, the Dream and the memlog as the session's design. Such a home's line reads "ok with warnings" and no longer "clean"; the test's fixture pairs a warning with verdict `warn`, as marshal emits it.
  - **STEWRD-CAP-13's render.** The Dream had it under "Ruled". The operator's "Amend now (Recommended)" covered STEWRD-CAP-15's sentence; using that route for STEWRD-CAP-13 was the session's extension, now said so in the Dream, the Binding and the memlog, and put to the operator. The memlog also carries the rendered sentences verbatim, since its decision lines paraphrased them.
  - **Green.** AC1 exit 0 (39 passed); AC2 and AC3 exit 0; AC4's unit suite exit 0 (4,377 passed, 5 skipped). AC5, AC6 and the meta suite are re-read after marshal Story 136.9's change to `--check` is in.
- 2026-12-06: the independent review's fifth pass at `9a9ece7249`: pass, with minor findings, each fixed, tests first.
  - **The gate read the status and the exit code and never the verdict.** An answer with exit 0, status `ok` and a verdict other than `clean` or `warn` passed as "ok with warnings". Marshal does not pair them; such an answer is now a failed gate. Four cases failed before the change.
  - **A missing project name passed.** The log above says a clean answer must name the project; a `data.slug` that was absent passed. It is now required.
  - **The flag selected; the resolver's override did not.** With the loop-home root overridden in the environment and no flag, the gate listed every home, refreshed their relays unless told not to, and then failed them, since marshal's check resolves a home under the overridden root. The report now selects by the flag's root, else by the override the resolver reads (`pyforge.core.loop_home.loop_home_root_override`), so the homes judged and refreshed are the ones under it. `test_the_resolvers_override_selects_as_the_flag_does_and_refreshes_nothing_elsewhere` failed before the change.
  - **The headline called a home with warnings clean.** It reads `8/8 clean`, or `8/8 ok (2 with warnings)`.
  - **Two mutants survived**, and are now killed: containment by string prefix (a root named `here` no longer selects a home under `here-too`), and the wording for a `warn` verdict with no finding listed. Both tests are guards: the code was right and unpinned.
  - **Count.** The log's figure for this round's red is corrected above.
  - **Green.** AC1 exit 0; the unit suite exits 0 (4,389 passed, 5 skipped); the one-resolver guard exits 0.
- 2026-12-06: closed. The independent review passed this Story (the fifth pass, after one failed pass); its findings and what each became are in the entries above. Status `done`; the ledger key reads `done`. The repo-scope detectors and the full local `pr-preflight` are read on the branch's head commit before the push.
- 2026-12-06: the independent review's narrow check of commit `9403ca6a29`: pass, with minor findings.
  - **A home passed on a `warn` verdict with no finding listed read clean in the headline.** The gate's result now counts one warning for such a home, so the headline reads `1/1 ok (1 with warnings)`. Red first: `test_gate_says_a_warn_verdict_is_not_clean_even_with_no_finding_listed` failed on `assert 0 == 1`.
  - **Not changed: an `ok` answer that lists a finding labelled `error`.** In marshal a finding's `severity` is presentational and the verdict comes from the finding's code (`src/shared/packages/pyforge-marshal/src/pyforge/marshal/core/model.py:68-72`), so the gate follows the verdict and never reads the label. `test_gate_reads_marshals_verdict_and_never_a_findings_own_severity` pins that; it is a guard and has no red form.
  - **Two records lagged the operator's confirmation.** This spec's binding and the station Dream's entry said the operator "is asked to confirm" the STEWRD-CAP-13 render. Both now quote the confirmation, as the Spec's memlog and its render note already did.
- 2026-12-06: the full local `pr-preflight` at `16c64739b5` passed every lane but `preflight-prove-rows`, which exited 2. The lane proves a `fixed` row at the commit that wrote its `fixed:` line, and this branch wrote the lines in record commits after the commits that fixed the code, so the lane read a record commit as the fix (`ba46c08744`) and could not judge the row. The operator, shown this, ruled "Already fixed (Recommended)": the row reads `already fixed`, naming the Story and its commit, and the by-hand fail-first run the how-to describes (`docs/how-to/run-a-deferral-burn-down.md`, step 2) is recorded here.
  - **`DW-steward-100-9`, by hand.** The row's cause was marshal's, and marshal's test proves it: on a scratch copy of marshal's package at commit `50c846cbac`, with `cli/init.py` as the commit's parent held it, `tests/unit/test_init.py::test_top_level_implementation_link_is_created_relative_on_fresh_provision` exits 1 on `assert None == PosixPath('projects/acme/implementation-artifacts')`, and with the file as the commit holds it exits 0 (marshal Story 136.8's change log has the run). This Story's own node, `test_gate_asks_marshal_preflight_check_and_never_bmad_loop_validate`, cannot run on the code without this Story: its module imports `MarshalLoopHome`, which this Story adds (the entry of this date that begins "implemented" recorded that import failure as the red run). The row's last evidence is the run itself: `prove-landed --no-init` exits 0 with 8/8 homes clean at `16c64739b5`.

## Criteria from v6 epics.md (Story 100.14)

As the operator who reads one verdict after a BMAD core upgrade,
I want the loop-home part of that verdict to come from the station that owns the loop homes,
So that the gate lists the homes marshal lists and judges each by marshal's own check, and writes nothing there when I ask it not to.

**Type:** fix • **Effort:** M • **Deps:** marshal S-136.9 • **FR/AD:** spec-pyforge-steward STEWRD-CAP-13 (post-apply verification gate), amended in its intent and success lines by the memlog decision of 2026-12-06; no AD moves • Dream 2026-12-06 (the third entry of that date, its second bullet)
**Flag:** none (a fix, spec-feature-flag-governance Q1: the gate reached into another station's tree with a tool of its own choosing)
**Surface:** `src/shared/packages/pyforge-steward/src/pyforge/steward/upgrade.py` (the loop-home gate and the report that names it), `src/shared/packages/pyforge-steward/tests/unit/test_upgrade_prove_landed.py`, the station contract's `prove-landed` row and its meta-tests, `docs/how-to/upgrade-bmad-core.md`, `_bmad-output/program-pyforge/tickets/initiative-pyforge-steward/initiative-pyforge-steward.md` (STEWRD-CAP-13 and STEWRD-CAP-15, by the approved render only), the memlog of each Spec the baseline names and `scripts/.spec-surface-baseline.json`
**Spec:** `planning-artifacts/specs/spec-100-14-prove-landed-s-loop-home-gate-asks-marshal.md`
**Given** `prove-landed` lists loop homes by reading a directory and judges each with `bmad-loop validate`, a tool of another station's tree, run with none of the settings marshal runs it with; marshal owns the homes, lists them with `marshal homes` and judges whether one can run with `marshal preflight`, which gains a read-only `--check` in marshal Story 136.9; and the operator ruled on 2026-12-06 "Also change the gate"
**When** the gate takes its homes from `marshal homes --format json`, refreshes each home's hook relay with `bmad-loop init` unless `--no-init` is given, and asks `marshal preflight <slug> --check --format json` for each
**Then** a home passes when marshal lists it as not desynced and its preflight check, of that home and no other, reads ok, and fails with marshal's finding codes otherwise; a root given to the duty selects among the homes marshal lists, and a root with none under it is a failed gate that refreshes nothing; with `--no-init` the gate runs no command that writes in a loop home; a machine where `marshal` is not on the path, or where it lists no home, is a failed gate that says so; and the report keeps its keys and its exit codes
**And** `bmad-loop validate` is no longer called; the relay refresh is unchanged; the contract row, the how-to and STEWRD-CAP-13's text say what the gate asks; both steward suites, `spec-surface-check`, `detectors-ci` and the full local `pr-preflight` pass; and after the operator's `marshal init` runs, `prove-landed --no-init` reads its loop-home gates from marshal
**Status:** done
