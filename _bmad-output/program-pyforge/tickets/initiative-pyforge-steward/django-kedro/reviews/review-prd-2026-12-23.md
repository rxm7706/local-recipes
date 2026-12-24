# Review of prd-django-kedro-2026-12-23

## Verdict

It is not fit to slice into epics as it stands; it can be after fixes. The invariants are sound in form, but the document says more than the corrected Dream allows, leaves two order-setting questions out, and does not say how data gets into or out of an isolated run. The blockers need text and named decisions, not a redesign of the product.

## Blockers

- R-1 [adversarial] 50-51, 148-149, 364, 372-373 — "Keeps every version of every dataset", a record "complete enough to repeat the run and to prove it", "complete from `E01` on" and "gets the same result again" all exceed Dream 39-43 and contradict INV-3 and line 515; before `E04` there is no ledger. Nothing says what watched, repeated and proved mean, or that the record covers only runs started or reported here. Fix: add the Dream's limits paragraph after line 51 and reword the four passages.
- R-2 [adversarial] 121-144, 431, 719-737 — The Dream's hook for runs started elsewhere (Dream 176-178) is absent from scope, "Later", "Never" and the epics, and Dream questions 11 (first customer) and 12 (record or run button first) have no decision row. "Take up `E01` first" presumes the answer to 12. Fix: add two operator rows needed before the Spec, and a place for the reporting hook.
- R-3 [edge-case-hunter] 125, 189-191, 455-460, 730 — A run is built from a commit in an isolated container, and Kedro's project template ignores `data/**`, `conf/local/**` and credential files (read in a cached kedro 1.6.0 package). Nothing says how input files or catalog credentials reach a run, or what becomes of file outputs; a laptop may not write to the store, so first data cannot be loaded. Fix: a decision before `E01` and lines for input sources, secret-to-credential mapping and file outputs.
- R-4 [edge-case-hunter] 538-539, 600-601, 731 — "Latest" is a successful run's version fixed at queue time, so a downstream node would load the previous run's intermediate, or nothing on a first run. A replay that pins an intermediate is then refused its save. Fix: fix versions only for inputs the pipeline does not produce; a run reads back its own writes.
- R-5 [adversarial] 189-191, 207-208, 219-224, 340-341, 353, 525-526 — The run writes to the store in the PostgreSQL that holds service data, yet INV-4 says a hostile project cannot read the database. Project code holding a database credential can bypass dataset-class checks and forge ledger rows; row-level security, one remedy, rules out bulk `COPY`. Fix: add an architect decision before `E01` (write broker, or per-project role with service-stamped ledger rows) and state that INV-14 is enforced outside the run.

## Major

- R-6 [adversarial] 514-518, 553, 585-586, 643-644 — Hidden later dependencies: `E04` delivers and tests grants that `E05` makes; `E06` shows OKR-4, which needs `E07`; `E10` compares runs (`E07`) but lists only `E09`; `E01` needs local accounts (564) and an administrator that no earlier line creates. Fix: move or restate these, and correct each "Needs".
- R-7 [adversarial] 130, 228-230, 364-389 — The API with console parity, the audit-event record and the dataset pages are in scope or journeys but no epic delivers them. Fix: give each an owning epic and a done-when.
- R-8 [adversarial] 121-149, 441-472 — `E01` to `E08` is about three releases, and `E01` alone spans accounts, git, environment builds, isolation, limits, secrets, egress and logs, with no estimate. The offered cut drops replay and proof, against lines 121-122. Fix: name releases (`E01`-`E03`, `E04`-`E06`, `E07`-`E08`) and split `E01`.
- R-9 [adversarial] 452, 681-682, 736 — "The person's own right" needs a per-person git-host credential that no noun, seam or epic holds; nor is it said what later fetches use, or which URLs are refused (server-side request forgery, `file://`). Fix: decide in `E01`; move the git-host decision before it.
- R-10 [edge-case-hunter] 557-558, 567-569 — E05.5 cannot be met as written: OpenID Connect gives claims at sign-in or refresh, not on change, and tokens outlive a removed person. Fix: state a session and token re-check interval, or require provisioning push.
- R-11 [edge-case-hunter] 540-541, 600-601, 697, 731 — A replay is an ordinary successful run, so its old outputs become "latest", can evict newer versions, refresh views and overwrite targets outside the store. Fix: exclude replays from latest, retention and views; confirm before outside writes.
- R-12 [edge-case-hunter] 309-312, 453-454, 636, 731 — Approval precedes queuing, but commit and "latest" inputs are fixed at queuing, so the approver approves unresolved inputs; E09.1 omits them. Fix: fix all four at request; void on any change.
- R-13 [edge-case-hunter] 279, 525-527, 546-547 — A generator node calls `save` once per chunk. One transaction per save leaves a partial version when a later chunk fails, and there is no pending state. Fix: add one, committed at node end.
- R-14 [verification-gap] 533-539, 600-601, 727 — Dataset hooks carry no run id, supplying Kedro's needs the experimental service session, and `catalog.load(version=)` is silently ignored by non-versioned datasets. A replay could read latest and still "match". Fix: name how run id and pins reach the store; test replay after a newer version exists.
- R-15 [verification-gap] 93, 528-535, 604-605, 748 — "Digest" is undefined (row order, index, float form, NaN versus null, backend), and the round-trip line omits values, row order and index. `jsonb` also rejects NaN. Fix: define both in `E04`.
- R-16 [verification-gap] 95, 612-618 — An unsigned manifest does not catch a deliberate edit, since the editor recomputes it; a database administrator can also edit audit rows. The bundle holds no comparison, so it cannot answer OKR-6's "what changed". Fix: sign the bundle or say it detects accidents only; state the administrator limit; include the comparison.
- R-17 [adversarial] 241-242 — A flag off makes a capability "absent", so turning off `E05` or `E09` removes permission or approval checks on existing projects. Fix: a flag off shall refuse the dependent action, never skip the check.
- R-18 [edge-case-hunter] 222-224, 554-556 — INV-14 implies a grant allows overwrite and prune; `E05` grants reading only. Fix: refuse cross-project overwrite and prune always.
- R-19 [edge-case-hunter] 466-467, 490 — Egress is open unless an administrator lists hosts, and Kedro-Viz serves project-controlled pages to a signed-in browser. Fix: deny egress by default; serve Kedro-Viz from a separate origin without console cookies, or as a static build.
- R-20 [adversarial] 264, 501-509 — Form values become Kedro runtime parameters, which configuration can interpolate into dataset type or path, so a "runner" may choose what code loads; Kedro is still hardening this, and 1.4 predates the 1.7 logging allowlist. Fix: a line barring parameters from catalog types and credentials; reconsider the floor.
- R-21 [adversarial] 275, 729 — "One pattern" needs a product dataset package, and hooks, inside every project's lock. No epic builds, publishes or versions it, and injected packages would falsify "names every package". Fix: make the client package a named deliverable with a compatibility rule.
- R-22 [edge-case-hunter] 685-699, 707-712 — Reporting tools read PostgreSQL directly, and materialized views cannot filter rows per reader; no line says who gets read rights or how revocation reaches them (INV-7 covers only the service). `E15`'s "`E04` checks pass unchanged" cannot hold for line 525 (files and ledger rows share no transaction) and ignores views. Fix: add a reader-role rule; restate both for Parquet.
- R-23 [adversarial] 79, 461-462 — The reference load of 20 runs at once does not fit the one-machine reference: the default allows 4, and at default limits 20 runs may claim 40 processors and 80 GB. OKR-7 and OKR-8 cannot be measured as written. Fix: lower the load or define a light load-test run.
- R-24 [verification-gap] 452-699 — No numbered line names its own check. EARS holds except 472 and 548 (measurement notes) and second sentences at 588 and 618. Neither an epic's "Done when" nor an invariant check reaches: 452, 457, 463, 466, 468, 470, 483, 485, 486, 488, 490, 504, 506, 508, 509, 523, 525, 527, 535, 536, 538, 540, 542, 544, 546, 562, 564, 565, 566, 568, 580, 581, 584, 585, 587, 602, 603, 619, 620, 621, 622, 625, 636, 637, 653, 655, 657, 668, 669, 681, 682, 683, 696, 699. All 21 invariants are EARS with a check. Fix: say each epic's document must add one check per line, or add them.
- R-25 [adversarial] 146-150, 741-747 — Stress-test objections. Answered or deferred by name: trust boundary, four-in-one, JSONB limits, Django version, security reporting. Partly: Kedro fills the gap, second maintainer ("before version 1.0", no gate). Ignored: customer interviews, "every run", "receipt" wording, fingerprints of outside inputs, tamper evidence, stop rules, a published statement of what isolation does not protect, personal-data deletion beside a lasting record, the spikes as work before this document is final (two survive as later checks, 196-197 and 488-489; replay with the package cache deleted appears nowhere). Fix: one row each in the decision table.
- R-26 [adversarial] 655-657, 645-646 — No line says how an agent authenticates, is named, is revoked or is switched on per project, yet the record must name it. The tasks extension has five states against eleven run states. Fix: add identity, opt-in and state-mapping lines.
- R-27 [adversarial] 571-588, 607-625 — Missing for operators, security and maintainers: behaviour when the database, git host or identity provider is down; disk limits for kept environments and unbounded retention; a restore check; TLS; encryption of stored secrets; API rate limits and versioning; time zones and clock sync; product documentation and a supported-Kedro test matrix. Fix: add lines to `E01`, `E06` and `E08` or name them as later.
- R-28 [adversarial] 238-240 — No accessibility rule covers a text alternative for the node graph or announcing live log and state changes, and the check never uses a screen reader. Fix: add both and a screen-reader walk.
- R-29 [adversarial] 119, 263, 413-427 — Rulings weakened: "modern UI / intuitive" has no requirement, UX design step or front-end decision; "marketable" has no positioning; the constraint "no file, credential or commit" loses "credential" and has no check; "PostgreSQL below 18" is unstated for a team's own server. Fix: a UX row in the decision table, a delivery invariant, a supported-server row.
- R-30 [adversarial] outside the reviewed file: `docs/dreams/django-kedro.md`, linked from line 37 — a wording point on how the Dream refers to the earlier private proof of the idea; answered before the first push.

## Minor

- R-31 [edge-case-hunter] 195-197, 305-328 — INV-6 cannot hold while the host is down, and there is no `queued` to `failed` move for a failed environment build, nor a voided approval. Fix: "once the service is up"; add the states.
- R-32 [edge-case-hunter] 209-210, 637 — An agent driving a browser passes INV-10, and "requester" is ambiguous for agent requests. Fix: re-authenticate to approve; requester includes the named person.
- R-33 [adversarial] 279, 536-541 — Loading and retention rest on tags that no epic lets anyone set. Fix: add tags to the run form and API.
- R-34 [prose] 382, 461, 230 — The journey sets a per-project memory limit that E01.6 lacks, and the administrator's rights without a grant conflict with INV-7. Fix: define the administrator role and per-project limits.
- R-35 [adversarial] 57-58, 86, 93, 103, 745 — "Why now" omits that Airflow and Argo give sign-in and roles free (Dream 60-63); star counts do not yield bands of 3, 10, 40; 95% on a deterministic set accepts defects; OKR-9's ten tasks are undefined. Fix: add the sentence, state the basis, list the tasks.
- R-36 [prose] 144, 757-770 — Partial pipeline runs are "Later" at 144 but an added non-goal at 758-759 (not in "Never"); the assumptions omit INV-5, 6, 7, 9, 11, 13 and 16 as additions to the Dream. Fix: align both.
- R-37 [prose] 716, 732-736 — The rows are not in order of need: merging public code on every merge needs licence and rights before `E01`, and this public document precedes both. Fix: re-date the rows.
- R-38 [structure] 40-42, 259-266, 438-439 — Whether numbered lines bind is unclear ("saved for"), and "Supported versions" sits under "Invariants". Fix: say they are requirements each epic must carry; move the table to Scope.
- R-39 [prose] 36, 107-108, 263, 521, 733 — "Tickets (the Spec)", the OKR-1 counter-metric, "estate", "foundry" and "correct that specification" cannot be followed by a public reader. Fix: define or rewrite each.
- R-40 [adversarial] 14, 734 — Public text refers to notes that are not public, and says the right to build is unconfirmed. No person, concept path, commit, or feedstock or staged-recipes link appears in this document. Fix: drop line 14; word 734 without the organisation.

## What is strong

- All 21 invariants are testable rules with a named check.
- The corrections to the storage design (empty versions, ledger outliving data, grants) are real gains.
- Bands and limits are openly marked as proposals, and "Never" keeps scope tight.

## Questions only the operator can answer

1. Who is the first customer, and does the record or the run button ship first?
2. Is project code trusted?
3. Must the first release run projects whose inputs are local files?
4. Do the stress test's stop rules and a second-maintainer gate hold?
5. Answered before the first push: how the Dream refers to the earlier private proof of the idea.
6. How is personal data deleted beside an append-only record (with counsel)?
