---
sources:
  - scripts/detectors.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/__init__.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/docs_currency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/status_body_consistency.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/ticket_trace.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/spec_lint.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/id_mint_collision.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/policy_enforcers.py
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/verdict.py
  - docs/reference/judgement-vocabulary.md
  - docs/governance/guild-roster.json
  - .github/workflows/detectors.yml
  - src/shared/packages/pyforge-doctor/src/pyforge/doctor/sources/one_chain.py
  - _bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md
verified: 2027-01-01
---

# How to run and understand Detectors

PyForge's detectors form the core of our CI pipeline (`detectors-ci`) and continuous governance. They are small, offline, deterministic checks that enforce invariants across the codebase.

This guide explains how to run the detector suite locally and how to interpret the results. For architecture rationale, see [The Detector Framework](../explanation/the-detector-framework.md).

The `pyforge doctor` CLI is a separate front door, for pre-flight checks and feedstock prescriptions: see [How to diagnose with doctor](diagnose-with-doctor.md).

## Running the Detectors

The detector registry is `scripts/detectors.py`. While `pyforge.steward.narrowed_gates` is on, discovery skips `platform_ci_test_requirements_check`, `cap_citation_check` and `older_skill_name_check`; the citation and skill-name checks now run through `ad_citation_check` and `canonical_names_check`. A detector whose `pyforge.<owner>.gate.<name>` switch is `off` on `origin/main` (the pull request's base in CI) is listed as skipped and is not run, so a branch cannot turn a detector off only in its own working tree (steward Story 241.3). Run it through its pixi tasks in the `pyforge-guild` environment (the session default), which carries the `pyforge.doctor` sources the registry threads in:

```bash
pixi run -e pyforge-guild detectors          # every detector, repo + runtime scope
pixi run -e pyforge-guild detectors-ci       # the CI-safe subset (--scope repo --jobs auto)
pixi run -e pyforge-guild detectors -- --list   # what the registry discovered
pixi run -e pyforge-guild detectors -- --json   # machine-readable rows
pixi run -e pyforge-guild detectors -- --jobs auto   # run script detectors in parallel
```

In CI (`.github/workflows/detectors.yml`) the repo-scope sweep is blocking (steward Story 241.3): a finding or a detector that could not run fails the Detectors job. Behind `pyforge.steward.gate.detectors_sweep`, off records the skipped sweep and the job passes. Four steps still block on their own, each re-running one check after the sweep with its exit code standing, by an operator ruling: Doctor's `ledger-regression` (behind `pyforge.guild.gate.ledger_regression`: off records the skip and the step exits 0), and, since ruling D1 of 2026-11-29, Doctor's `deferred-work` (a resolution line carries its evidence) and `hunk-survival` (a resolved row's fix survives the branch), which the step runs with `--fail-unevaluable` so that a range it cannot read fails the step instead of passing on a warning (doctor Story 78.2), and Doctor's `burn-down-audit` (a burn-down story reads `done` only with its independent audit written, doctor Story 78.3). [How to run a deferral burn-down](run-a-deferral-burn-down.md) uses the last three. After them the gates below block the same way. The full preflight's receipt stays optional evidence: a green full run still posts `pyforge/preflight-full`, and the Detectors job no longer waits for it.

Two Doctor sources are gates since doctor Stories 84.3 and 84.4 (operator ruling (au) of 2026-12-07, DOCTOR-CAP-107):
`ticket-trace` (v7's coverage trace and the ticket tree's flags, per initiative) and `spec-lint` (v7's specification
linter, per initiative). Each is a row of `detectors-ci` and a blocking step of the Detectors job. The step runs with
`--fail-unevaluable`, so a script or linter that gives no report fails the step instead of passing on a warning; in the
`detectors-ci` row the same missing report stays a warning. Nothing is exempted or baselined: a coverage gap or a lint
finding in any initiative is a failure, which exits `2` from the source's own task and reads `FINDINGS` (exit `1`) in the
`detectors-ci` row. They have no place in `doctor check`'s default run. Run each through its task, `ticket-trace-check`
or `spec-lint-check`.

A third Doctor source, `id-mint-collision` (doctor Story 86.1, DOCTOR-CAP-110, operator ruling (ek) of 2026-12-19), is a
gate of the same shape: a row of `detectors-ci` and a blocking step run with `--fail-unevaluable`. It lists the
capability, requirement, Epic and Story ids your branch adds over its merge base with `origin/main`, then reads the same
ticket files at the tip of every other local and remote-tracking branch that `origin/main` does not contain, that your
branch does not contain, that is not your branch's own upstream (a rewrite leaves its old tip there until the push) and that is newer than 30 days (`--window-days N` changes the window), and fails an id another
branch holds with different text, naming the id, both branches and both texts. An id both branches already hold at their
merge base, inherited from an ancestor `origin/main` does not contain (a stacked branch, a lane of an integration branch),
is no second mint and is not compared. A branch that adds no id reads no other
branch; one that adds an id while no other branch can be read gets `id-mint-collision-unevaluable`, a warning in the
`detectors-ci` row and a failure in the blocking step. The source fetches nothing: the Detectors job fetches the
remote's branch heads in the step before it, and a local run judges the branches your clone last fetched, so `git fetch`
first. When it fails, one of the two branches takes another id before either merges. Run it through its task,
`id-mint-collision-check`.

One more Doctor source is a row of `detectors-ci` and runs in the sweep, `home-path-citations` (doctor Story 86.2,
DOCTOR-CAP-111; operator ruling 2026-12-19 (ek), principle P4). It fails a tracked skill, ticket, document or team
record that cites a file in a home directory (a path that starts `/home/<user>/`, `/Users/<user>/`, `~/` or `$HOME/`
and ends in a file name) or a file of an agent's private memory (a wiki-link such as `[[feedback_<name>]]`, or a link to
a `feedback_`, `project_`, `reference_` or `user_` note that resolves to no tracked file). A folder, a placeholder in
angle brackets and a tool's own file at its fixed place under a hidden home folder (`~/.netrc`, `~/.pixi/config.toml`)
name a place, not a file only one machine has, so they pass, and so does anything under `~/.cache/pyforge-preflight-tmp/`,
the one documented scratch folder. A file deeper in a tool's folder (a note under `~/.claude/projects/`) and a work note
under `~/.cache/<work>/` are citations; `.cache` is not a relaxed root. A skill that `skills-lock.json` installs is the vendor's text and is skipped.
Records that are never rewritten (anything under `archive/`, a memlog, a dated Dream entry, a plan or a result file at `done`) are
counted on the summary row and not judged. A citation is fixed by stating the rule where it was cited, or by naming the
team-memory record that holds it. Run it through its task, `home-path-citations-check`; it exits `2` on a citation.

Another Doctor source is a row of `detectors-ci`, `policy-enforcers` (doctor Story 86.3, DOCTOR-CAP-112; operator
ruling 2026-12-19 (ek), principle P2). It reads each bullet of `AGENTS.md`'s `## Policy` section against the map
`docs/governance/policy-enforcers.toml`, which has one row per bullet keyed by the bullet's own text. A row names the
enforcers that hold the bullet (a `hook` by its `session_denials` id in `docs/governance/guild-roster.json`, a
`detector` by the name `scripts/detectors.py` registers, a `test` by `<file>::<function>`) or says in `prose_only`, with
its reason, that none does; a `gap` note says what the bullet claims that the enforcers do not cover. A `detector` must
run at the merge bar: a `scripts/*_check.py` that declares `scope: runtime`, a source whose registered scope is not
`repo` and a source in `_ADVISORY_SOURCES` fail, because `detectors-ci` runs `repo` scope and counts an advisory
source's FAIL without failing the run. It fails a bullet with no row, a row whose bullet `AGENTS.md` no longer holds (a
reworded bullet moves its row with it), an enforcer that does not exist or does not hold, a row that breaks the schema,
and an `AGENTS.md` with no `- ` bullet under `## Policy` (`policy-section-missing`: the heading renamed or the bullets
restyled). A tree with no readable `AGENTS.md` is `policy-enforcers-unevaluable`, a warning. Run it through its task,
`policy-enforcers-check`; it exits `2` on a failure.

`--jobs N` runs up to N script detectors at once (`auto` is the logical CPU count; the default is 1). Results keep the registry's order either way.

### Filtering by Scope

Detectors are divided into two scopes:
1. `repo`: Runs anywhere, checks only tracked files. These are CI-safe.
2. `runtime`: Checks host state (e.g. `~/.bmad-loops`, `tmux` sessions, the gitignored Tier-3 run records). These cannot run in CI.

To run one scope explicitly:
```bash
pixi run -e pyforge-guild detectors -- --scope repo
pixi run -e pyforge-guild detectors -- --scope runtime
```

Each detector also has its own pixi task (`pixi task list -e pyforge-guild`, every `*-check` entry) — for example `pixi run -e pyforge-guild spec-surface-check` or `docs-map-hygiene-check`.

## Interpreting the Exit Codes

The detector registry adheres strictly to a three-tier exit code system:

| Exit Code | Status | Meaning |
|-----------|--------|---------|
| `0` | **Pass** | Every selected detector ran and passed, ran and measured nothing (`unmeasured`, below), failed only as an `advisory` source (below), or was listed as `skipped` because its gate switch is `off` on `origin/main` (the pull request's base in CI; steward Story 241.3). |
| `1` | **FINDINGS** | At least one detector reported a violation of an invariant. |
| `2` | **UNKNOWN** | At least one detector **could not run** (e.g., timed out, threw an exception, or a dependency like `pyforge.doctor` was unimportable), and no detector reported findings. |

These three codes are the `detectors` domain of the one exit-code declaration, `docs/governance/guild-roster.json`'s
`exit_code_domains`, which `scripts/detectors.py` reads (STEWRD-CAP-184).

:::caution
**Exit code 2 is not a softer 0.** A detector that cannot run reports `unknown`, which is never green. The dashboard status strip will not claim "green" if it could not measure the metric.
:::

### A row that reads `unmeasured`

A Doctor source row reads `unmeasured` (marked `○`) when the source ran but measured nothing: its findings hold no `fail` and every one is a gather failure — a cannot-evaluate `warn` (evidence `unevaluable: true`), a `degrade_on_exception` `warn`, or the atlas sentinel. It is never `pass`, and the text output ends with one line counting the rows that measured nothing and naming them. It is a warning the merge bar does not fail on, so the exit code stays `0` (operator ruling of 2026-11-10; spec-pyforge-doctor AD-15). A row that returned no findings at all still reads `pass`, because a source returns nothing only after it measured.

- **Fix:** run the source alone (its `*-check` task) and read its warning, which says what it could not evaluate (a cannot-evaluate warning names the subject; a `degrade_on_exception` warning names the exception). Restore the subject, or run the source where its subject exists.

### A row that reads `advisory`

A Doctor source named in `_ADVISORY_SOURCES` (`scripts/detectors.py`) that reports a `fail` reads `advisory` (marked `△`), with its count of `fail` findings. Its findings are printed in the output block like a `FINDINGS` row's, and the text output carries one line, above the findings block, naming each advisory row and its count. It does not fail the run, so the exit code stays `0`; a source that cannot run still reads `unknown`. No source is advisory today. `chain-completeness` was the last one: operator ruling (ci) of 2026-12-17, 'Advisory until Epic 84 (Recommended)', kept it advisory until its count of `fail` findings reached zero, and that count is zero now (doctor Story 84.7, DOCTOR-CAP-108), so it fails a run again.

- **Fix:** none is due to clear the run. To bring the count down, run the source alone (`pixi run -e pyforge-guild chain-completeness-check`, which still exits `2` on a `fail`) and cover each capability line it names.

:::caution
**A single Doctor-sourced task uses a different exit domain.** `spec-surface-check`, `story-status-check`, `docs-map-hygiene-check` and the other `python -m pyforge.doctor.sources <name>` tasks project through `pyforge.doctor.verdict.exit_code_for`: any `fail` finding exits `2`, and a `warn` finding never changes the exit code (`0`). So `2` from the registry means "could not run" while `2` from one source means "failed" — read the finding rows, and always read the exit code directly, never through a pipe (a pipe reports the last command's status). The full domain table is in [`judgement-vocabulary.md`](../reference/judgement-vocabulary.md) § *Severity and exit codes*.
:::

## Remediating Common Findings

If the suite exits with `1` (FINDINGS), read the output block at the end of the script's execution.

### Registry Gaps
A registry gap occurs if a script looks like a detector (`scripts/*_check.py`, `docs/dashboard/check_*.py`, or `scripts/ci_surface_gates.py`) but is not wired properly.
- **Fix:** Declare its scope at module level — `DETECTOR = {"scope": "repo"}` or `{"scope": "runtime"}` (`DETECTOR = None` opts a residual mutation-only script out) — and map the script to a pixi task in `pixi.toml` (e.g. `[feature.guild-tasks.tasks.my-detector-check]`) whose `cmd` runs it by its repo-relative path, such as `python scripts/my_detector_check.py`. A task that only mentions the file name, or runs a test file of the same name, does not count.

### Spec Surface Drift (`spec-surface-check`)
This occurs when a governed file is added or modified, but neither the memlog of the Spec's initiative (`_bmad-output/program-pyforge/tickets/initiative-pyforge-<station>/.memlog.md`) nor a per-Story `story-<slug>-bookkeeping.md` file under that initiative recorded the event with a `Surface reconcile` line naming the Spec.
- **Fix:** See [How to reconcile spec surface drift](reconcile-spec-surface.md).

### Chain Sprawl (`chain-sprawl-check`)
This occurs if a new standalone Dream appears in `docs/dreams/`, or a new Spec appears in an initiative ticket's frontmatter (a slug under `owner-dream:` or `surface:` other than the station's own), and the 1:1 "one chain per station" rule is broken without an explicit `fold-exemption`: a key in the Dream's frontmatter, or an entry of the ticket's `fold-exemption:` mapping by Spec slug.
- **Fix:** Either fold the capability into an existing station's Dream and its initiative ticket, or add an exemption if it is truly cross-cutting (e.g., the testing kit). See [One-Chain Station Ops](one-chain-station-ops.md).

### Fold complete (`fold-complete-check`)
An archived Dream under `archive/docs/dreams/` has a paragraph that is not in its station Dream (`docs/dreams/pyforge-<owner>.md`). The check splits the archived body into paragraphs (blank-line separated, frontmatter and heading lines left out, whitespace collapsed, only those longer than 80 characters) and fails naming the file and how many are missing (`fold-complete-incomplete`). An `owner:` that is missing, unparseable, or not a station slug fails (`fold-complete-no-owner`), and so does an owner whose station Dream is absent (`fold-complete-no-station-dream`). Files listed in `docs/governance/fold-complete-baseline.json` are not folds of a station Dream and are never read. The same run raises one warning counting the Dreams in `docs/dreams/` that still read `status: archived`, per station; that is the migration's countdown, never a failure; Dreams whose frontmatter cannot be read (a glued `---title:` opener) have no status to count, so the warning adds "N more have unreadable frontmatter (status unknown)" and still fires when only those remain. A missing or unreadable `docs/governance/fold-complete-baseline.json` raises the single warning `fold-complete-no-baseline` and nothing else is judged. Each passing Dream gets an OK naming it (`fold-complete-ok`), each baselined one an OK saying it was not read (`fold-complete-baselined`).
- **Fix:** paste the satellite's whole body, verbatim, into a dated section of the station Dream, with its headings demoted one level, then `git mv` the file to `archive/docs/dreams/`. Heading depth does not matter to the check. A leftover `Consolidated into` banner counts as a missing paragraph, because the chain standard (`_bmad-output/program-pyforge/tickets/initiative-pyforge-guild/one-chain-per-station/CHAIN-STANDARD.md`) section 7 item 4 says a moved Dream carries none. Never add a path to the baseline to clear a finding. See CHAIN-STANDARD section 11.

### Open questions on a memlog (`status-body-consistency-check`)
The warning `status-body-open-questions` names each `(question)` or `(open)` entry of an initiative's memlog
(the shared `.memlog.md` merged with that initiative's per-Story `story-<slug>-bookkeeping.md` files)
that no later `(decision)` entry closes, while its ticket's `open_questions` lists fewer. A decision closes a question
only when it quotes the question's opening words, in order (its first six words, lengthened while another open
question opens with the same ones; case and the punctuation on each word's ends are ignored). A question that numbers
its items, `(1) ... (2) ...`, is closed item by item: the decision quotes the opening words and names the item's
marker, `(2)`, outside that quote; a marker the question itself opens with, written just before the quote, is the
question's own and closes nothing.
- **Fix:** write the decision that answers the question, quoting its opening words (and the item's marker), through
  `bmad-agent-po`; or, while it stays open, list it in the ticket's `open_questions`. A decision that does not name its
  question leaves the warning standing.

### Docs map hygiene (`docs-map-hygiene-check`)
A page under `docs/tutorials`, `docs/how-to`, `docs/reference` or `docs/explanation` is not linked from `docs/MAP.md` (fail — promoted from warn by Story 30.2, DOCTOR-CAP-84), or the map links a page under `docs/` that does not exist (fail).
- **Fix:** Add the page to the right quadrant table in `docs/MAP.md`, or repoint/remove the dead link.

### Docs currency (`docs-currency-check`)
Five checks over `docs/map.yaml` (the registry) and `docs/MAP.md` (its render): `map-render` (the generated `## Page registry` section is stale against a fresh render of `docs/map.yaml`), `generated-stale` (a `kind: generated` page differs from a `--check` run of its declared `scripts/docs_*.py` generator, declares no `generator:` in `docs/map.yaml`, or declares one outside `scripts/docs_*.py`, which is never run; a generator whose `--check` exits other than 0 or 1, or crashes with a traceback, is reported as could-not-run rather than stale), `authored-unstamped` (a `kind: authored` page whose own frontmatter lacks an ISO-date `verified:` or a non-empty `sources:` list; a page whose currency its own detector owns carries `checked_by: <pixi task>` instead), `authored-page-stale` (a `sources:` entry whose git last-touch is later than `verified:`, does not exist, or has no git history; a source whose last touch is the repository's root commit counts as current, because the 2026-12-20 reset to one commit dates every path to the reset day, or the page body cites a backticked skill/script/path token that no longer resolves), `skill-dir-hygiene` (a stray `README.md` inside a managed `bmad-*`/`pyforge-*`/`skf-*` skill directory). Since 2026-11-17 a check that measured a real defect fails: a stale render, a stale generated page, a `kind: generated` row with no usable `generator:`, an unstamped page, a stale or missing source, a dead reference. A check that could not measure (no `docs/MAP.md`, a generator that cannot run, the map unreadable, git unreadable or a shallow clone) stays a warning, and so does `skill-dir-hygiene`.
- **Fix (map-render):** run `pixi run -e pyforge-guild docs-map-render` to regenerate the section from `docs/map.yaml`.
- **Fix (generated-stale):** rerun the page's generator task (for example `pixi run -e pyforge-guild docs-skills-catalog`); never hand-edit a generated page. A page with no `generator:` gets one: a `scripts/docs_*.py` script that `--check` can run, even when the real generator is a station CLI (`scripts/docs_bmad_estate.py` hands both modes to `scribe catalog bmad-estate`). When the finding says the generator could not run, regenerating in the same environment will not help: run its `--check` by hand and read the output kept in the finding's evidence (for `scripts/docs_bmad_estate.py`, exit 2 means `pyforge.scribe` is not importable there).
- **Fix (authored-unstamped):** verify the page against the tree, then add `sources:` (the specific files it restates, not a hub file such as `pixi.toml`) and `verified:` to its frontmatter.
- **Fix (authored-page-stale):** after confirming the page's claims still hold against the named source's current content, bump its frontmatter `verified:` date; for a dead body reference, fix the token, or — when it is a deliberate historical citation — wrap it in `<!-- governance-currency:ignore-start (reason) --> ... <!-- governance-currency:ignore-end -->`.
- **Fix (skill-dir-hygiene):** remove the stray file; nothing outside the Agent Skills layout belongs in a managed skill directory.
