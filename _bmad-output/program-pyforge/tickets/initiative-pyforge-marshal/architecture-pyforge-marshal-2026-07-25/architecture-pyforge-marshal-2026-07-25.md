---
name: pyforge-marshal
type: architecture-spine
purpose: build-substrate
altitude: feature
paradigm: hexagonal (ports & adapters) around a pure decision core, with an out-of-process supervisor sidecar
scope: The `marshal` CLI — loop-home provisioning, run supervision, gate evaluation, landing, fleet status, adapter portability, policy composition, the seed installer, dispatch, and the station's estate faces. Governs everything built from PRD FR-1..FR-191 / NFR-1..NFR-14 (epics.md additionally cites FR-192..FR-195 — registered in the PRD's § 18, architectural record in Part IV).
status: final
created: 2026-07-25
updated: "2026-12-30"   # AMENDED 2026-12-30 (see § Currency reconciliation — 2026-12-30 (parallel-work amendments)). Prior "2026-12-29"   # AMENDED 2026-12-29 (MARSHL-CAP-318, MARSHL-CAP-319, MARSHL-CAP-320; prd->arch cascade for the PRD's gate-flags section of this date; no AD added, amended or removed). Prior "2026-12-29"   # AMENDED 2026-12-29 (MARSHL-CAP-318, MARSHL-CAP-319; prd->arch cascade for the PRD's parallel-work section of this date; no AD added, amended or removed). Prior "2026-12-29"   # AMENDED 2026-12-29 (MARSHL-CAP-316; prd->arch cascade for the PRD's section of this date; no AD added, amended or removed). Prior "2026-12-26"   # RE-STAMPED 2026-12-26 (canonical alignment: the ruled product, store and verb names replace the earlier ones; no requirement, decision or story added, removed or changed in meaning; see § Currency reconciliation — 2026-12-26). Prior "2026-12-25"   # AMENDED 2026-12-25 (MARSHL-CAP-315; prd->arch cascade for the PRD's section of this date; no AD added, amended or removed). Prior "2026-12-24"   # RE-STAMPED 2026-12-24 (behind-code and the PRD's section of this date; markdown-it-py joins the Stack table; AD-37's place amended by marshal bug 139.31). Prior 2026-12-22 (the PRD's section of that date)
# 2026-12-02  # AMENDED 2026-12-02, latest (operator ruling D79, 'Keep trust write too', on the operator's agy 1.5.22 smoke and hook probe of that day; rendered at the Phase 3b close, ruling D83): AD-11 target (e) drops agy 1.1.19's trusted-folder premise (the trust write is kept by ruling D34, D38 and D79, not the condition for the hook to load), its residual risk no longer says a lost entry blocks the agy session on a trust dialog, and dispatch checks the hook through the profile's hook listing (CAP-306); no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30 (the fourth look at af667ccc03, its Medium "136.7: residual races"; fix-now, no ruling): AD-42's dated paragraph says release removes only the file it holds, riding one primitive is not sharing one lock (deploy reconcile-completions moves onto the ledger file land and sprint-ledger-sync lock, DW-marshal-phase3-review-2026-11-30-2), acquire refuses where fcntl does not exist (DW-FU-4-9), and the mixed-version window is accepted residual risk; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30 (the third look at 61b3b08a40, finding T3; operator ruling D50): AD-42 states the advisory lock's release and acquire order, so it admits one holder at a time however many contend (Story 136.7); AD-11 target (e)'s no-loss sentence holds only with Story 136.7 and its residual risk names every unlocked writer; the 2026-11-30 currency section marks D34's "under a loop home" wording superseded; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30, later again (the re-review of the fix commit ee376d331d, finding R4; operator ruling D47): AD-11 target (e) is written under the settings file's advisory lock, re-checked right before the launch, and names the harness's own unlocked writes as accepted residual risk; a prefix is a path-component ancestor; no AD added or removed; see § Currency reconciliation — 2026-11-30. Earlier: AMENDED 2026-11-30, later (the Fable planning review of 5018d3cb6f; operator rulings D37-D40): AD-11 target (e) restated for D38 (exactly the path dispatch_worktree_path() returns, fail closed with MRS-DISP-003), AD-36's identity rule reads a link's SKILL.md name, AD-43's tracked-file clause moves to Story 136.5 (D40) and its user-scoped-write sentence is corrected; no AD added or removed; see § Currency reconciliation — 2026-11-30. Earlier the same day: AMENDED 2026-11-30 (Phase 3: one loop-home root, two new dispatch profiles, and loop homes that live with tracked files; marshal Epic 136): chain-currency cascade (PRD -> arch) for FR-256 (<- spec-pyforge-core:CAP-15) and the FR-41, FR-42, FR-134 and FR-255 amendments; AD-11 (write target (e), operator ruling D34), AD-36 (layout follows the tree's live state) and AD-43 (a tracked .mcp.json is merged and kept clean by skip-worktree) amended in place; lands on AD-19, AD-27, AD-66, AD-67 and AD-68 as written; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior "2026-11-29"   # RE-STAMPED 2026-11-29 (an unattended dispatch waits for a live-verified hook; marshal Epic 135): chain-currency cascade (PRD -> arch) for FR-255 (<- CAP-306); no AD added, amended or removed; see § Currency reconciliation — 2026-11-29. Prior "2026-11-28"   # AMENDED 2026-11-28 (policy composes in the four layers the code folds; marshal Story 133.1): chain-currency cascade (PRD -> arch); AD-16, AD-44 and AD-50's Binds amended in place to the four layers compose() folds; no AD added or removed. Prior "2026-11-26"   # RE-STAMPED 2026-11-26 (the tag rule reaches station source): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior 2026-11-13: RE-STAMPED 2026-11-13 (cutover readiness, marshal Story 116.5, the chain close (CHAIN-STANDARD § 3 step 7)): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-13 (Story 116.5); no AD is added, removed or amended, and no AD id moves. See § Currency reconciliation — 2026-11-13 (Story 116.5). Prior "2026-11-11"   # RE-STAMPED 2026-11-11 (marshal Story 114.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-11 (Story 114.1) and its core-kit section (FR-246..FR-254, the FR-59, FR-126, FR-136 and FR-155 bodies); AD-7 gains one sentence (the seed verb group keeps its own closed exit taxonomy); no AD added or removed. See § Currency reconciliation — 2026-11-11 (Story 114.1). Prior "2026-11-05"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior "2026-11-04"   # RE-STAMPED 2026-11-04 (Story 113.17): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-04 (Story 113.17) (the FR-243 body); no AD added, amended or removed. Earlier the same day: RE-STAMPED 2026-11-04 (Stories 113.15 and 113.16): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16) (the FR-241 body); no AD added, amended or removed. See § Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16). Prior "2026-11-04"   # RE-STAMPED 2026-11-04: chain-currency cascade (prd -> arch) (the PRD's § Currency reconciliation — 2026-11-04); no CAP, FR, AD, epic or story moved. See § Currency reconciliation — 2026-11-04.
# 2026-11-01  # RE-STAMPED 2026-11-01 (Story 113.13): prd->arch cascade for the PRD's § 52 (the FR-245 body); no AD added, amended or removed. See § Currency reconciliation — 2026-11-01 (Story 113.13). Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (Story 113.12): prd->arch cascade for the PRD's § 51 (FR-241, FR-243 bodies); no AD added, amended or removed. See § Currency reconciliation — 2026-11-01 (Story 113.12). Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (Story 113.11): prd->arch cascade for the PRD's § 50 (FR-240, FR-241, FR-242, FR-244 bodies); no AD added, amended or removed. See § Currency reconciliation — 2026-11-01 (Story 113.11). Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (Story 113.10): prd->arch cascade for the PRD's § 49 (the FR-241 body); no AD added, amended or removed. See § Currency reconciliation — 2026-11-01 (Story 113.10). Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (Story 113.8): prd->arch cascade for the PRD's § 48 (FR-240, FR-242, FR-244 bodies); no AD added, amended or removed. See § Currency reconciliation — 2026-11-01 (Story 113.8). Prior "2026-11-01"   # RE-STAMPED 2026-11-01 (EGM challenger, Epic 113): prd->arch cascade for FR-240..FR-245 / CAP-298..CAP-303; no AD added, amended or removed. See § Currency reconciliation — 2026-11-01. Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (CAP-7 retrofit, Epic 110): prd->arch cascade; no decision changes. Prior "2026-10-26"   # RE-STAMPED 2026-10-26 (Story 108.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 108.1); A-04, A-05, P-10 and L-01 amended in place to name the Spec Constraint each implements and the CAPs it bounds (CHAIN-STANDARD § 12); no AD added or removed. See § Currency reconciliation — 2026-10-26 (Story 108.1). Prior "2026-10-25"   # RE-STAMPED 2026-10-25 (Story 106.2): spec->prd->arch cascade for CAP-293..CAP-296 (the PRD's § 46; FR-144..FR-147 cite the restored capabilities); no AD moves. See § Currency reconciliation — 2026-10-25 (Story 106.2). Earlier 2026-10-25: RE-STAMPED 2026-10-25 (Story 106.1): prd->arch cascade for the PRD's § 45 (the seed installer's 62 FRs gain arrows); no AD moves. See § Currency reconciliation — 2026-10-25 (Story 106.1). Earlier 2026-10-25: RE-STAMPED 2026-10-25 (Story 105.1): prd->arch cascade for the PRD's § 44 (FR heading arrows re-mapped to the capabilities that realize them); no AD moves. See § Currency reconciliation — 2026-10-25 (Story 105.1). Earlier 2026-10-25: RE-STAMPED 2026-10-25: prd->arch cascade for the PRD's § 43 (Story 103.1, marshal's own MCP server starts and preflight proves it; doctor Story 30.5's surface reconcile); no AD moves. See § Currency reconciliation — 2026-10-25. Prior "2026-10-22"   # RE-STAMPED 2026-10-22: prd->arch cascade for the spec memlog's 2026-10-15..23 entries (Story 102.1; Stories 87.17 and 87.18, the legacy promoter reads every commit's bytes and lists every legacy ref); no AD moves. See § Currency reconciliation — 2026-10-22. Prior "2026-10-14"   # RE-STAMPED 2026-10-14 (CAP-292): prd->arch cascade for FR-239 / CAP-292 (Epic 100); lands on AD-2, AD-4, AD-5, AD-6, AD-8, AD-15, AD-20, AD-40, AD-41, AD-71 and AD-73 as written, no AD added, amended or removed. Earlier 2026-10-11: RE-STAMPED 2026-10-11 (recall fold): prd->arch cascade for FR-235..FR-238 / CAP-288..CAP-291 (Epic 93); lands on AD-3, AD-4, AD-6, AD-8, AD-32 and AD-74 as written, no AD added, amended or removed. Earlier 2026-10-11: RE-STAMPED 2026-10-11: chain-currency cascade (spec -> PRD -> spine -> epics) after the memlog reconcile of marshal Story 90.1's code revert (its psutil group read held every dispatch live); no CAP/FR/AD/story moved. Prior: RE-STAMPED 2026-10-08: prd->arch cascade after the PRD's section 39 on the behind-code finding (no FR registered); Story 46.9 (CAP-196, per-layer benchmark legs) as built, its refusal-path fix and the removed cli.benchmark mypy override, and Stories 22.18-22.21 checked against every AD. Three divergences recorded (AD-3, AD-4/AD-20, AD-35); AD-4's enforcement sentence corrected in place. No AD added, amended or removed. See section Currency reconciliation 2026-10-08. Earlier 2026-10-07: RE-STAMPED 2026-10-07: prd->arch cascade after the PRD's section 38 (no FR registered); Stories 22.15, 22.16 and 22.17 checked against AD-4, AD-5, AD-8, AD-9, AD-12, AD-15, AD-20 and AD-35. No AD added, amended or removed. See section Currency reconciliation 2026-10-07. Earlier: AMENDED 2026-10-04: prd->arch cascade for FR-234 / CAP-287 (Epic 87, preserved-work refs); AD-81 added; AD-47 and AD-48 amended in place; one-line amendments to AD-11, AD-29, AD-40 and AD-74. Earlier: AMENDED 2026-10-03 (Phase 3): AD-4 dependency direction (core -> ports, DW-FU-2-1-11) and AD-30 payload wording (DW-FU-3-1-3), operator rulings. Earlier: RE-STAMPED 2026-10-03: prd->arch cascade for FR-233 / CAP-286 (Epic 85); lands on AD-4, AD-8 and AD-19 as written, no AD amended. Earlier: RE-STAMPED 2026-10-02: prd->arch cascade for FR-232 / CAP-285 (Epic 84); lands on AD-4, AD-19, AD-20 and AD-34 as written, no AD amended. Earlier: RE-STAMPED 2026-10-01: prd->arch cascade for FR-231 / CAP-284 (Epic 80). Earlier: RE-STAMPED 2026-09-30: chain-currency cascade (spec -> PRD -> arch) for FR-230 / CAP-283 (Epic 78); lands on AD-4 as written, no AD amended. Earlier 2026-09-29: RE-STAMPED 2026-09-29: chain-currency cascade (spec -> PRD -> arch) for FR-229 / CAP-282 (Epic 77); lands on AD-75, AD-20 and AD-21 as written, no AD amended. Earlier 2026-09-28: RE-STAMPED (night): chain-currency cascade (prd -> arch) for Epic 74 (spec-feature-flag-governance CAP-3, CAP-4, CAP-6; no FR). No AD amended; lands on AD-4/AD-5/AD-8/AD-15. See section Currency reconciliation -- 2026-09-28 (night). Earlier: AMENDED (evening, cont. 6): operator rulings on FR-225 / CAP-279 (AD-55 amended in place: the manifest entry's optional required_in, loop-home), FR-227 / CAP-280 widened (lands on AD-29/AD-33) and FR-228 / CAP-281's per-campaign cap (lands on AD-4/AD-5/AD-29/AD-33). See § Currency reconciliation -- 2026-09-28 (operator rulings). Earlier: RE-STAMPED (evening, cont. 5): chain-currency cascade for FR-228 / CAP-281 (Epic 73). No AD amended; lands on AD-4/AD-5/AD-9/AD-29/AD-42/AD-75. Earlier: RE-STAMPED (evening, cont. 4): chain-currency cascade for FR-227 / CAP-280 (Epic 72). No AD amended; lands on AD-9/AD-29/AD-33. Earlier: RE-STAMPED (evening, cont. 3): FR-211 / CAP-265 re-scoped to the hand ledger sync (Story 54.1). No AD amended; lands on AD-33/AD-42. Earlier: RE-STAMPED (evening, cont. 2): chain-currency cascade for FR-226 / spec-pyforge-core CAP-11 (Epic 71). No AD amended; lands on AD-66/AD-68. Earlier: RE-STAMPED (evening, cont.): chain-currency cascade for FR-225 / CAP-279 (Epic 70). No AD amended; lands on AD-54/AD-55/AD-60. Earlier: RE-STAMPED (evening): chain-currency cascade for FR-224 / CAP-278 (Epic 69). No AD amended; lands on AD-8. Earlier: RE-STAMPED (later): chain-currency cascade for FR-223 / CAP-277 (Epic 68). No AD amended; lands on AD-5/AD-6/AD-15/AD-29/AD-33. Earlier: RE-STAMPED: chain-currency cascade (spec -> PRD -> spine) for FR-221 / CAP-275 (Epic 66) and FR-222 / CAP-276 (Epic 67). No AD amended; FR-221 lands on AD-4/AD-5/AD-29/AD-42, FR-222 on AD-5/AD-9/AD-33. Prior 2026-09-27
# 2026-09-27  # RE-STAMPED (late night, cont.): chain-currency cascade for FR-220 / CAP-274 (Epic 65). No AD amended; lands on AD-4/AD-8/AD-15/AD-49. Earlier: RE-STAMPED (late night): chain-currency cascade for FR-219 / CAP-273 (Epic 64). No AD amended; lands on AD-11/AD-75. Earlier: RE-STAMPED (late, cont.): chain-currency cascade for FR-218 / CAP-272 (Epic 62). No AD amended. Earlier: RE-STAMPED (late): chain-currency cascade for FR-217 / CAP-271 (Epic 61). No AD amended. Earlier: RE-STAMPED (night): chain-currency cascade for FR-216 / CAP-270 (Epic 60). No AD amended. Earlier: RE-STAMPED (evening, cont.): chain-currency cascade for FR-215 / CAP-269 (Epic 59). No AD amended. Earlier: RE-STAMPED (evening): chain-currency cascade for FR-214 / CAP-268 (Epic 58). No AD amended. Earlier 2026-09-27: FR-213 / CAP-267 (Epic 57); FR-212 / CAP-266 (Epic 56), lands on AD-4/AD-5/AD-33. Prior 2026-09-26
# 2026-09-26  # RE-STAMPED 2026-09-26: chain-currency cascade (prd -> spine, behind-code) after the 2026-09-26 PRD re-stamp; Stack table row bmad-loop >=0.11.0,<0.13 corrected in place; no AD change. Prior 2026-09-24
# 2026-09-19  # RE-STAMPED: chain-currency cascade (spec -> PRD -> spine) for FR-201..FR-210 / CAP-249..256 + spec-pyforge-core CAP-8..9 (Epics 51, 52). No AD amended; ten FRs land on existing decisions (as-built check below).
# 2026-09-18  # RE-STAMPED: chain-currency cascade (spec -> PRD -> spine) for FR-196..FR-200 / CAP-244..248 (Epic 50). AD-24 amended in place: default merge-subject form gains {slug}. Four FRs land on AD-5/26/28, the harness seam, AD-16 and AD-13 -- no AD added or removed. See § Currency reconciliation — 2026-09-18.
# 2026-09-14  # RE-STAMPED: chain-currency cascade (spec -> PRD -> spine). The PRD gained C-11/C-12 (the declared advisory-in-v1 trust model; no unattended mid-run freeze writer) from the Spec's 2026-09-09 operator answering pass. As-built check appended as § Currency reconciliation — 2026-09-14: both land ON the existing AD-5/AD-26/AD-28/AD-30 journal spine; no AD added, changed or removed.
# 2026-08-10  # Part II binding names re-issued (marshal-seed form; AD-64 rewritten, marker wire format marshal-seed:*, seed_model_version, .marshal/seed-state.yml) — correct-course. Prior: 2026-08-08  # Satellite retired -> "Part II — The seed installer (`marshal seed`)": FR1..FR62 citations renumbered FR-66..FR-127 (61 refs), OQ-1..9 -> Q-17..25 (22 refs). AD-51 amended typer+rich -> argparse on measurement (14 shipped subparsers, zero typer in tree); AD-54's verb collision closed via the `seed` noun group. New Part III, AD-66..AD-72: pyforge-core as an enforced leaf, extraction-retires-the-copy, frozen observable behaviour, the subprocess seam (Marshal is its own first subject), the seed verb group, the Marshal/Steward seam, and epics_role as declared-not-inferred. AD-1..AD-72, no gaps.
# 2026-08-02  # genesis-installer architecture (AD-01..15 -> AD-51..65) consolidated in as a Satellite section (explicit user override); AD-46..48 (durable-runs, FR-61/62/63); AD-49 (fidelity-enforcement Marshal-only slice, FR-64); AD-50 (one-front-door, FR-65); binds/scope FR range corrected FR-58 -> FR-63 -> FR-64 -> FR-65 (was left at FR-58 through the AD-40..45 pass)
mode: headless
binds:
  - FR-1..FR-191  # extended 2026-08-26 from FR-1..FR-65; Part II binds FR-66..FR-127, Part III FR-128..FR-163, Part IV the FR-164..FR-195 record
  - NFR-1..NFR-14
sources:
  - planning-artifacts/prd.md
  - planning-artifacts/briefs/brief-pyforge-marshal-2026-07-25/brief.md
  - planning-artifacts/research/market-agent-orchestration-research-2026-07-25.md
  - planning-artifacts/research/domain-agent-portability-and-governance-research-2026-07-25.md
  - archive/_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-bmad-loop-governance/SPEC.md
  - archive/_bmad-output/projects/pyforge-marshal/planning-artifacts/specs/spec-multi-loop-isolation/SPEC.md
companions: []
title: "2026-12-02  # AMENDED 2026-12-02, latest (operator ruling D79, 'Keep trust write too', on the operator's agy 1.5.22 smoke and hook probe of that day; rendered at the Phase 3b close, ruling D83): AD-11 target (e) drops agy 1.1.19's trusted-folder premise (the trust write is kept by ruling D34, D38 and D79, not the condition for the hook to load), its residual risk no longer says a lost entry blocks the agy session on a trust dialog, and dispatch checks the hook through the profile's hook listing (CAP-306); no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30 (the fourth look at af667ccc03, its Medium \"136.7: residual races\"; fix-now, no ruling): AD-42's dated paragraph says release removes only the file it holds, riding one primitive is not sharing one lock (deploy reconcile-completions moves onto the ledger file land and sprint-ledger-sync lock, DW-marshal-phase3-review-2026-11-30-2), acquire refuses where fcntl does not exist (DW-FU-4-9), and the mixed-version window is accepted residual risk; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30 (the third look at 61b3b08a40, finding T3; operator ruling D50): AD-42 states the advisory lock's release and acquire order, so it admits one holder at a time however many contend (Story 136.7); AD-11 target (e)'s no-loss sentence holds only with Story 136.7 and its residual risk names every unlocked writer; the 2026-11-30 currency section marks D34's \"under a loop home\" wording superseded; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior: AMENDED 2026-11-30, later again (the re-review of the fix commit ee376d331d, finding R4; operator ruling D47): AD-11 target (e) is written under the settings file's advisory lock, re-checked right before the launch, and names the harness's own unlocked writes as accepted residual risk; a prefix is a path-component ancestor; no AD added or removed; see § Currency reconciliation — 2026-11-30. Earlier: AMENDED 2026-11-30, later (the Fable planning review of 5018d3cb6f; operator rulings D37-D40): AD-11 target (e) restated for D38 (exactly the path dispatch_worktree_path() returns, fail closed with MRS-DISP-003), AD-36's identity rule reads a link's SKILL.md name, AD-43's tracked-file clause moves to Story 136.5 (D40) and its user-scoped-write sentence is corrected; no AD added or removed; see § Currency reconciliation — 2026-11-30. Earlier the same day: AMENDED 2026-11-30 (Phase 3: one loop-home root, two new dispatch profiles, and loop homes that live with tracked files; marshal Epic 136): chain-currency cascade (PRD -> arch) for FR-256 (<- spec-pyforge-core:CAP-15) and the FR-41, FR-42, FR-134 and FR-255 amendments; AD-11 (write target (e), operator ruling D34), AD-36 (layout follows the tree's live state) and AD-43 (a tracked .mcp.json is merged and kept clean by skip-worktree) amended in place; lands on AD-19, AD-27, AD-66, AD-67 and AD-68 as written; no AD added or removed; see § Currency reconciliation — 2026-11-30. Prior \"2026-11-29\"   # RE-STAMPED 2026-11-29 (an unattended dispatch waits for a live-verified hook; marshal Epic 135): chain-currency cascade (PRD -> arch) for FR-255 (<- CAP-306); no AD added, amended or removed; see § Currency reconciliation — 2026-11-29. Prior \"2026-11-28\"   # AMENDED 2026-11-28 (policy composes in the four layers the code folds; marshal Story 133.1): chain-currency cascade (PRD -> arch); AD-16, AD-44 and AD-50's Binds amended in place to the four layers compose() folds; no AD added or removed. Prior \"2026-11-26\"   # RE-STAMPED 2026-11-26 (the tag rule reaches station source): chain-currency cascade (PRD -> arch); no AD added, amended or removed. Prior 2026-11-13: RE-STAMPED 2026-11-13 (cutover readiness, marshal Story 116.5, the chain close (CHAIN-STANDARD § 3 step 7)): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-13 (Story 116.5); no AD is added, removed or amended, and no AD id moves. See § Currency reconciliation — 2026-11-13 (Story 116.5). Prior \"2026-11-11\"   # RE-STAMPED 2026-11-11 (marshal Story 114.1): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-11 (Story 114.1) and its core-kit section (FR-246..FR-254, the FR-59, FR-126, FR-136 and FR-155 bodies); AD-7 gains one sentence (the seed verb group keeps its own closed exit taxonomy); no AD added or removed. See § Currency reconciliation — 2026-11-11 (Story 114.1). Prior \"2026-11-05\"   # RE-STAMPED 2026-11-05 (EGM audit, marshal Story 113.18): chain-currency cascade (PRD -> arch); no CAP, FR or AD is minted. Prior \"2026-11-04\"   # RE-STAMPED 2026-11-04 (Story 113.17): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-04 (Story 113.17) (the FR-243 body); no AD added, amended or removed. Earlier the same day: RE-STAMPED 2026-11-04 (Stories 113.15 and 113.16): prd->arch cascade for the PRD's § Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16) (the FR-241 body); no AD added, amended or removed. See § Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16). Prior \"2026-11-04\"   # RE-STAMPED 2026-11-04: chain-currency cascade (prd -> arch) (the PRD's § Currency reconciliation — 2026-11-04); no CAP, FR, AD, epic or story moved. See § Currency reconciliation — 2026-11-04."
---

# Architecture Spine — pyforge-marshal

## Design Paradigm

**Hexagonal (ports and adapters) around a pure decision core, with the supervisor as an out-of-process sidecar.**

Everything Marshal *decides* — which policy value wins, whether a gate passed, whether a surface violated a freeze, what a supervisor should do about an idle session, what state the fleet is in — is a pure function over plain data, with no I/O and no clock. Everything Marshal *touches* — the harness, git, the filesystem, processes, terminal multiplexer panes, the forge API, notifications — sits behind a port with exactly one adapter per environment.

This buys the property the product sells: **decisions are reproducible and testable without a running agent**. A gate verdict is a value computed from exit codes and path sets; a supervisor action is a value computed from an observation record and a clock reading that were both passed in.

The supervisor is deliberately *not* a thread inside the run — it is a separate process watching from outside, because the thing that governs a session cannot live inside the session it governs (AD-9).

```mermaid
graph TD
  subgraph CLI["cli/ — argument parsing, exit codes, rendering"]
    C1[init] --> C2[factory loop]
    C2 --> C3[gate evaluate]
    C3 --> C4[deploy]
    C4 --> C5[status]
    C5 --> C6[adapters]
  end
  subgraph CORE["core/ — pure decision core (no I/O, no clock, no subprocess)"]
    P[policy] --> G[gate]
    G --> S[supervise]
    S --> J[journal model]
    J --> M[model — value types]
  end
  subgraph PORTS["ports/ — protocols only"]
    HP[HarnessPort]
    VP[VcsPort]
    PP[ProcessPort]
    OP[SessionObserverPort]
    FP[FsPort]
    KP[ClockPort]
    NP[NotifyPort]
    RP[ForgePort]
  end
  subgraph ADAPTERS["adapters/ — the only impure code"]
    HA[harness_bmadloop]
    VA[vcs_git]
    PA[process_posix]
    OA[observer_mux]
    FA[fs_local]
    KA[clock_system]
    NA[notify_file_desktop]
    RA[forge_gh]
  end
  CLI --> CORE
  CLI --> PORTS
  CORE -.->|value types only| PORTS
  PORTS --> ADAPTERS
  HA -->|"the ONLY caller"| BL[["bmad-loop (external, pinned)"]]
```

**Dependency direction is one-way and absolute:** `cli → core`, `cli → ports`, `ports ← adapters`, **`adapters → core`**. `core` imports nothing from `adapters`, `ports`, or `cli`. `adapters` never import each other.

> **`core → ports` is authorized for I/O-free Protocols and value types (amended 2026-10-03, operator ruling on DW-FU-2-1-11).** Nine imports across seven `core/` modules already take a port's Protocol or value type; the AD-4 import-linter contract keeps `ports/` itself free of I/O, so the edge carries no I/O into `core`. `core` still never imports `adapters` or `cli`.

> **`adapters → core` is authorized, deliberately (F-16, amended 2026-07-30).** AD-34 requires pane-derived content to be redacted **at capture**, before it enters `core` — and the single redactor lives in `core/egress.py`. `adapters/observer_mux.py` must therefore import `core`. The earlier declaration enumerated the allowed edges without this one, so an import-linter contract written literally from it would have rejected the import AD-34 mandates, and the only alternative was a second redactor — which falsifies AD-34's one-redactor premise and reintroduces the AD-18 leak at a new site. The edge is safe because it is one-way: `core` still imports nothing, which is the property AD-4 actually protects. The shipped contract (`pyproject.toml`, `[tool.importlinter]`) already forbids only `core → adapters`; this sentence now says what the code does.

---

## Invariants & Rules

### AD-1 — Marshal is harness, never skill `[ADOPTED]`

- **Binds:** all
- **Prevents:** the governor becoming a thing the governed agent can author or influence.
- **Rule:** no module in `pyforge.marshal` makes a model call, loads a skill, or reads agent-authored prose as instruction. Marshal consumes only structured artifacts (specs, feeds, journals, exit codes, path sets). A test asserts no LLM-client dependency is importable from the package.

### AD-2 — Wrap, do not absorb `[ADOPTED — PRD §5]`

- **Binds:** all
- **Prevents:** Marshal becoming the fork-owner of somebody else's dev/verify/review/commit engine, and forfeiting upstream velocity.
- **Rule:** `bmad-loop` is a declared runtime dependency, never vendored, never patched in place. Marshal owns provisioning, supervision, gates-as-objects, landing, status, and portability — not the engine.

### AD-3 — Exactly one harness seam

- **Binds:** FR-52, FR-9, FR-10, FR-17, FR-43, FR-57
- **Prevents:** harness coupling leaking across the codebase, which would turn the §5.4 fork fallback from a bounded swap into a rewrite.
- **Rule:** `adapters/harness_bmadloop.py` is the only module permitted to invoke the harness binary, import its package, read its policy file, or parse its output. Everything else depends on `ports.HarnessPort`. An import-linter contract (import-linter `>=2.13`, conda-forge-available — *provisioned and shipped since Story 1.1; the contract lives in the member `pyproject.toml` `[tool.importlinter]`, corrected 2026-08-26 from "not yet provisioned in `pixi.toml`"*) fails the build on any other reference to the harness name.

### AD-4 — Pure core, impure edge

- **Binds:** all
- **Prevents:** two builders splitting decision logic — one putting a subprocess call inside a verdict function, another mocking a filesystem to test a comparison.
- **Rule:** `core/**` performs no I/O, spawns no process, reads no clock, and touches no environment variable. Every input arrives as a value; every output is a value. The import-linter contract `AD-4: core is pure` (the package `pyproject.toml`, its shape pinned by `tests/meta/test_ad3_ad4_import_linter.py`) forbids `core/**` to import `subprocess`, `os`, `time` or `pyforge.marshal.adapters`; it cannot see a `pathlib` read or a `datetime.now()` call, so those parts of the rule are held by review, not by a test. *(Corrected 2026-10-08: the line read "A test asserts `core/**` imports nothing from `os`, `subprocess`, `pathlib` I/O methods, `time`, or `adapters`." No test checks `pathlib` I/O; the 2026-10-08 truth-up found file reads and clock reads in `core/` that the contract cannot catch — § Currency reconciliation — 2026-10-08.)*

### AD-5 — The journal is the single source of run truth

- **Binds:** FR-18, FR-25, FR-36, FR-37, FR-39, NFR-8
- **Prevents:** two consumers deriving run state from different places and disagreeing — the failure that let a sibling project's sprint ledger drift to 26/32 against an actual 32/32.
- **Rule:** every observable run fact (story transition, gate verdict, escalation, deferral, budget consumption, supervisor action, policy decision) is a journal entry. `status`, `deploy`, and any external consumer derive from the journal; none derives from harness internals, and none maintains a parallel state file. Where a derived surface (sprint feed, console data) disagrees with the journal or with git, the disagreement is **reported**, never silently reconciled.

### AD-6 — Write-before-act

- **Binds:** FR-12, FR-13, FR-15, FR-27, FR-30, FR-32, NFR-8
- **Prevents:** a crash or kill leaving an action that happened with no record, or a record of an action that did not.
- **Rule:** any irreversible or externally-visible action (stopping a session, merging, promoting a spec, opening a PR, removing a worktree) appends an `intent` journal entry **before** the action and an `outcome` entry after. A lone `intent` on replay means "verify manually"; it never auto-retries.

### AD-7 — One owner of the verdict→exit-code projection

- **Binds:** FR-19, FR-26, NFR-3, NFR-12
- **Prevents:** two commands mapping the same verdict to different exit codes, or a caller inventing a code.
- **Rule:** `core/verdict.py` is the sole owner of the verdict lattice and its projection to process exit codes. No other module constructs an exit code. A meta-test asserts every CLI exit path routes through it. Ordering, strongest first: `error > gate-failed > scope-violation > unevaluable > warn > clean`. *(Amended 2026-11-10, CAP-13 / FR-126, Story 115.3:)* the seed verb group keeps its own closed exit taxonomy, `SEED_EXIT_CODES` in `seed/errors.py` (1 conformance, 2 usage, 3 precondition, 4 never-write, 5 state invalid, 10 internal), which `cli/main.py` admits only for `marshal seed ...`, while every other verb keeps this module's `GUARDED_EXIT_CODES`.

### AD-8 — Unevaluable is failure

- **Binds:** FR-19, FR-22, FR-26, NFR-3
- **Prevents:** a missing verify command, an unreadable spec, or a crashed check silently reading as success — the false-green class this product exists to prevent.
- **Rule:** any check that cannot reach a definite pass produces `unevaluable`, which projects to a non-zero exit and blocks progression. There is no code path from "could not determine" to "clean".

### AD-9 — The supervisor observes from outside and never trusts self-report

- **Binds:** FR-11, FR-12, FR-13, NFR-4, NFR-5
- **Prevents:** a stalled, wedged, or misbehaving session being its own witness — and a supervisor that a session can disable, mislead, or starve.
- **Rule:** the supervisor is a separate OS process, parented to neither the agent session nor the invoking shell. Its inputs are externally observable only: multiplexer pane content, file modification times, process liveness, and adapter-reported usage read from files the session wrote. It never asks the session how it is doing. Supervisor liveness is itself journaled; a dead supervisor is a reported condition, not silence.

### AD-10 — Policy is composed once, materialized, and immutable for the run

- **Binds:** FR-49, FR-50, FR-51, FR-53, FR-54, FR-10, FR-48
- **Prevents:** two components resolving different effective values because one re-read a layer mid-run, and the hand-edited-shared-file pattern the current stack depends on.
- **Rule:** composition happens once at `init`/`loop`, producing an immutable `EffectivePolicy` value that is materialized into the loop home and journaled with a content hash. Every consumer reads the materialized artifact. A mid-run change requires a new composition and lands as an explicit journal decision entry carrying the old and new hashes. **No Marshal code edits a shared repo-level file to express project-specific configuration — **except a file declared a derived artifact under AD-12 and rendered from the canonical content-addressed policy** (today: `.bmad-loop/policy.toml`, per AD-35). A rendered artifact is not a hand-edit: its source is governed, it is reproducible from that source, and it is untracked so it cannot bleed across projects (amended 2026-07-25, F-1).**

### AD-11 — The loop home is the unit of isolation, and the write boundary

- **Binds:** FR-1, FR-2, FR-3, FR-4, FR-6, FR-7, FR-255 (target (e), amended 2026-11-30), C-3, C-4
- **Prevents:** cross-project state bleed, and Marshal mutating shared files that other projects or the operator own.
- **Rule:** Marshal writes only to (a) the loop home, (b) the canonical Tier-3 store reached through the home's backlink, (c) explicitly-named promotion targets under the active project's tracked planning artifacts — **the real path `_bmad-output/projects/<slug>/planning-artifacts/…`, never the gitignored `_bmad-output/planning-artifacts/…` symlink** — and (d) the single declared machine-scoped path for host-and-adapter facts (AD-37).

  **The promotion target is the real path, named (F-26, amended 2026-07-30).** In a loop home there are two paths that both look like "the tracked specs archive": the gitignored **symlink** `_bmad-output/planning-artifacts/specs/` and the real `_bmad-output/projects/<slug>/planning-artifacts/specs/`. Writing through the symlink and then running `git add` on that path fails (`pathspec … is beyond a symbolic link`) or no-ops on the ignore rule — **promotion silently produces nothing, and AD-29's reachability predicate then correctly reports the spec unpromoted forever.** This repository has a documented near-miss on exactly this pair. Marshal resolves the real path itself and never writes a promotion through the symlink. It never writes outside those four, never checks out `main` in a second tree, and never edits another project's artifacts or any shared repo-level file. Active-project marker and planning symlinks are per-home and must always agree; disagreement is a blocking finding.

  **Preserved-work refs are a declared write target (amended 2026-10-04, AD-81).** Beside the four targets above, Marshal writes annotated tags under `refs/tags/preserve/` and `refs/tags/archive/` in the shared repository, and pushes them to `origin` one refspec per tag through AD-81's content gate. It writes no other ref outside the loop home's own branches.

  **A harness's workspace trust is a declared write target, target (e) (amended 2026-11-30, operator ruling D34, Story 136.2; restated the same day by ruling D38; its premise corrected 2026-12-02 by ruling D79).** Beside the four targets above, Marshal writes one user-scoped entry: exactly the resolved path `dispatch_worktree_path()` returns for this run's dispatch worktree (`<primary>/.worktrees/dispatch-<slug>-<key>`; no dispatch worktree lies under a loop home, so D34's first wording could never fire), added once to the trust list a dispatch profile declares (`[workspace_trust]`, such as agy's `trustedWorkspaces`), a write marshal keeps by ruling (D34, D38; kept by D79 on 2026-12-02), not the condition for the session hook to load: agy 1.5.22 in print mode loads `.agents/hooks.json` in a folder it does not trust, with no trust dialog and no trust write (the operator's smoke and hook probe of 2026-12-02). Dispatch checks the hook before the launch through the profile's hook listing (MARSHL-CAP-306). The write is atomic, keeps the previous file, never changes or removes an existing entry, and is journaled in that dispatch run's journal, as `seed-claude-consent` does for Claude (the operator decision of 2026-07-31). It never trusts `~`, a loop-home root, the primary checkout or a prefix (a path-component ancestor of the run's worktree, never a string prefix), and it writes no other user setting of any harness; the user-scoped MCP registry of AD-43 stays unwritten. It fails closed: when the profile declares the table and the run's worktree is not in the list after the write, the dispatch refuses with `MRS-DISP-003`, the reason named, before any launch.

  **Target (e) is written under a lock and re-checked before launch (amended 2026-11-30, the re-review of `ee376d331d`, finding R4, ruling D47; Story 136.2; amended again the same day, the third look at `61b3b08a40`, finding T3, ruling D50: the no-loss sentence holds only with Story 136.7, and the residual risk names every unlocked writer).** The step runs after the run's intent is journaled and before the launch. It holds `FsPort.acquire_advisory_lock` on the settings file (AD-42's primitive; its sidecar `<file>.lock` beside the settings file is part of target (e) and is removed on release) across the read, the write and the read-back. With that primitive as Story 136.7 corrects it (AD-42: one holder at a time however many contend), two marshal dispatches cannot lose each other's entry through read-modify-rename; before 136.7 the primitive could admit two holders when three contended, so Story 136.2 depends on 136.7. The step reads the list once more right before the launch, and a missing entry then refuses the run with `MRS-DISP-003` too. **Residual risk, accepted:** the lock serializes only writers that take it. Any writer that takes no lock can still drop the entry: the harness itself (agy rewrites its own settings file by read-modify-rename), another tool, or a hand edit. The re-check turns a loss before it into a refusal. A loss between the re-check and the session's own read of the file is not caught. Under agy 1.5.22's print mode it changes nothing the run depends on, since agy runs and loads the workspace hooks in a folder it does not trust (ruling D79). A harness that did block on a trust dialog would block until its own timeout or the supervisor's ceiling.

### AD-12 — Canonical versus derived, declared not inferred

- **Binds:** FR-41, FR-42, FR-30, FR-33, AD-5
- **Prevents:** an edit landing in a generated copy and being destroyed on the next regeneration — or worse, a generated copy being treated as the source.
- **Rule:** every duplicated artifact declares one canonical location; derived copies are regenerable and never edited in place. Canonical: the skill source tree, the tracked story-spec archive, the journal, git history. Derived: projected adapter skill trees, sprint feeds, console data, status output. Regenerating a derived artifact from canonical must be a no-op when nothing changed.

### AD-13 — Promote before teardown

- **Binds:** FR-30, FR-31, FR-6, SM-3
- **Prevents:** the exact failure that destroyed 13 of 31 story specs outright and reduced 8 more to zero-byte husks.
- **Rule:** a story's spec is promoted from run scratch into the tracked archive **before** any code path may remove that story's worktree. Teardown checks promotion state and refuses when a merged story is unpromoted. Promotion validates non-empty, parseable content; a zero-byte or truncated source is reported as a paper-trail gap and never promoted over a good copy.

### AD-14 — One response envelope for every command

- **Binds:** FR-37, FR-40, NFR-12, FR-54, FR-45
- **Prevents:** each command inventing its own JSON shape, forcing consumers to special-case per command.
- **Rule:** every command emits the same envelope — `{schema_version, command, status, verdict, data, data_version, findings[], assumptions[]}` — where `findings[]` entries carry `{code, severity, message, path?}`. (`data_version` added 2026-07-30, **F-21**: AD-39, the Consistency Conventions table and the shipped `core/model.py` envelope all carried it while this rule text did not — two normative envelope definitions in one `final` document.) Human rendering is a pure projection of the envelope; no human-only information exists. `schema_version` bumps only on a breaking change; additive fields do not bump it.

### AD-15 — Findings are coded, never free-text-only

- **Binds:** FR-4, FR-5, FR-22, FR-29, FR-39, FR-42, FR-46, FR-53
- **Prevents:** callers and tests matching on prose that changes, and two modules reporting the same condition under different names.
- **Rule:** every failure or warning carries a stable machine code from one central registry (`core/findings.py`), plus a human message. Codes are never reused or renumbered. A test asserts every emitted code is registered.

### AD-16 — Configuration values carry provenance

- **Binds:** FR-49, FR-53, FR-54, FR-48
- **Prevents:** an operator being unable to answer "why is this value what it is?" across four layers — the debugging cost that makes layered config a liability.
- **Rule:** `EffectivePolicy` stores, per key, the winning layer and the raw value it came from. `marshal config` prints key, effective value, and winning layer. Precedence is fixed: **Marshal defaults → repo-wide defaults (`_bmad-output/policy-defaults.toml`) → project policy → invocation flags**, last wins; there is no fifth layer and no per-key override of the order *(amended 2026-11-28, Story 133.1: the repo-wide defaults layer `compose()` folds, reported as `layer=repo_defaults`)*.

### AD-17 — Allowlist only

- **Binds:** C-5, FR-19, FR-20, NFR-2
- **Prevents:** relying on a denylist that shell quoting, base64, or a subshell defeats — a failure mode a major vendor deprecated its own denylist over.
- **Rule:** any command surface Marshal governs (verify commands, hygiene rules, promotion targets) is expressed as an explicit allowlist in policy. Marshal never expresses a control as "everything except". Anything not allowlisted is `unevaluable` (AD-8), not permitted.

### AD-18 — Redaction at the boundary, once `[SUPERSEDED BY AD-34]`

> **Superseded 2026-07-30 (F-20).** Do not build from this rule. Its enumeration — "the only three places bytes leave Marshal" — is **false**: notifications carry escalation reasons derived from pane content, and PR bodies and commit messages are named in NFR-11 as places no credential may appear. None of the three is in the list, and this rule forbids call-site redaction, so a builder reading AD-18 in isolation ships the leak. **AD-34 replaces it in full.** The text is retained only so that citations to AD-18 elsewhere resolve.

- **Binds:** NFR-11, FR-43, FR-18, FR-25, FR-28
- **Prevents:** each call site remembering to redact, and one that forgets leaking a token into a permanent record.
- **Rule (SUPERSEDED — see AD-34):** a single redactor is applied inside the journal writer, the record writer, and the envelope serializer — ~~the only three places bytes leave Marshal~~. No call site redacts. Redaction covers configured secret-shaped patterns and policy-declared secret keys, and is tested against a fixture of known token shapes.

### AD-19 — Adapter behaviour comes from the profile, never from code branching

- **Binds:** FR-41, FR-43, FR-44, FR-47, FR-48, FR-7
- **Prevents:** per-adapter `if` statements accumulating across the codebase and diverging from the harness's own profile definitions.
- **Rule:** everything adapter-specific — binary name, skill-tree path, seed files, first-run requirement, bypass semantics — is read from the harness's declarative profile (packaged profile TOML, overlaid by project-local profile TOML) plus Marshal's probe record. Marshal contains **no** `if adapter == "..."` branch. An unknown adapter is handled generically or reported `unevaluable`; it is never a crash. Note that harness 0.9.0 changed `probe-adapter --json` and `diagnose --json` to emit pure JSON documents (breaking versus 0.8.x) and introduced schema-versioned JSON on several read commands; the probe-record parser targets the 0.9.x shape, which is exactly what the `<0.10` bound (AD-3) and the NFR-9 contract tests protect. *(Updated 2026-08-26: the supported range moved to `>=0.11.0,<0.12` and the parsers moved with it — Epic 25 pinned the 0.11 shapes against the installed package (enum mirrors, `STATUS_SCHEMA_VERSION`, `TERMINAL_PHASES` incl. `awaiting-operator`) so the next era bump fails the pin tests instead of misparsing; see AD-78.)*

### AD-20 — Time, process, and environment are injected

- **Binds:** FR-12, FR-13, FR-14, NFR-14, AD-4
- **Prevents:** supervisor logic that can only be tested by waiting, which in practice means it is not tested.
- **Rule:** the decision core receives clock readings, process states, and observation samples as values through `ClockPort`, `ProcessPort`, `SessionObserverPort`. Idle detection, budget enforcement, and escalation decisions are pure functions over a sample sequence. Every supervisor behaviour has a test that runs in milliseconds against a synthetic sample sequence.

### AD-21 — Mutating commands reconcile, then act

- **Binds:** FR-1, FR-7, FR-34, FR-41, NFR-7
- **Prevents:** re-running a partially-failed command from duplicating work or destroying converged state.
- **Rule:** every mutating command computes desired state, compares it to actual, and applies only the delta, reporting per step `done | skipped | failed`. Running a mutating command twice against a converged system produces zero changes and exit 0.

  **An unclosed `intent` does not break this property (F-17, amended 2026-07-30).** AD-28 says a lone `intent` with no external evidence "stays open and is reported". Combined with AD-31's max-over-findings fold, reporting it as an `error` would make **every** subsequent `deploy` non-zero — breaking this rule's exit-0 clause, FR-34 and NFR-7, permanently and by design. An open intent therefore classifies **`warn`**, not `error`: it is surfaced on every run, it never blocks, and it is explicitly exempt from the convergence property's exit-0 clause. Escalating it is an operator decision (`marshal audit`), never an automatic red. AD-28 resolved *who acts*; this resolves *what the verdict is*.

### AD-22 — Detached is the default execution mode

- **Binds:** FR-9, FR-17, NFR-6
- **Prevents:** the foreground-timeout class of failure that killed a run mid-review in production, recurring because someone forgot a flag.
- **Rule:** run and resume detach the harness process from the invoking shell's session and lifetime, and return a run identifier. Foreground execution exists only behind an explicit flag documented as unsafe for resumes. Nothing in Marshal blocks on a run's completion.

### AD-23 — Story identity is one format, everywhere

- **Binds:** FR-10, FR-16, FR-22, FR-30, FR-32, FR-37
- **Prevents:** the loop, the journal, the spec archive, the merge subject, and the dashboard each keying stories differently — a real hazard given a documented incident where the loop's parser silently ignored letter suffixes and halved the actionable feed.
- **Rule:** the canonical story key is `<epic>.<seq>` **with an optional ordered suffix** — `<epic>` and `<seq>` numeric, the suffix a lowercase alphabetic ordinal (`6.1a`, `6.1b`). One function normalizes any external form to it and one function renders each external form from it (filename slug, branch segment, merge subject, feed key). No module string-formats a story key inline. Non-conforming input is a registered finding, never a silent coercion.

  **Normalization PRESERVES the suffix (F-12, amended 2026-07-30).** The earlier rule said "purely numeric on both parts", which contradicted AD-38 head-on and could not round-trip a key **the pinned harness itself accepts** (`bmad-loop run --story` documents "E-S / E.S (split suffix ok, e.g. 2-6a)"). AD-38 said suffixes are "normalized on read" without saying normalized *to what*: dropping the suffix collides `6.1a` and `6.1b` into one key across the journal, the spec archive, the merge subject and the feed — **silently merging two stories, which is strictly worse than the incident AD-23 exists to prevent.** Normalization canonicalizes separator and case only; the suffix is carried through every form.

### AD-24 — The merge-subject form is configuration with one owner

- **Binds:** FR-27, FR-32, FR-33
- **Prevents:** an exact string that a downstream dashboard's status detection depends on being duplicated across the code that writes it and the code that verifies it.
- **Rule:** the merge-subject template lives in policy; one module renders it and the same module parses it. Deploy verifies conformance using the parser, not a second regex. *(Amended 2026-09-18, FR-199 / MARSHL-CAP-247:)* the **default** form is `Merge {slug}/{key} into main` — a subject names its station, because eight ledgers share one integer story grammar and a station-less subject classifies for every station whose ledger knows the key; live history stays attributed through the SHA/recovery allowlist, never re-parsed.

### AD-25 — Marshal owns run identity

- **Binds:** FR-9, FR-18, FR-19, FR-36, FR-43, AD-5, AD-6
- **Prevents:** two loop homes sharing the canonical Tier-3 store colliding on a harness-minted run id and appending to one journal — braiding two projects' stories into a single run that AD-5 then makes authoritative. Also prevents the `intent`-before-run-id ordering gap in AD-6.
- **Rule:** Marshal mints the run id at `intent` time, before any spawn — globally unique, of the form `<slug>-<utc-compact>-<random>`, **sortable chronologically within a slug** (not across the fleet — see below). The harness's identifier is recorded as a foreign correlation field `harness_run_id` on the run's first `outcome` entry and is **never** used as a key, a path segment, or a grouping field. Run directories are created with `mkdir`, which is exclusive by definition; a collision is a hard finding, never an append. Non-run invocations (standalone `gate evaluate`, `adapters probe`) mint into a separate `sessions/` namespace and are excluded from fleet-state folds by construction, not by filtering — **except that a session-namespace record binds to a `run_id` when one is supplied (see below).**

  **Sortability is per-slug, not fleet-wide (F-30, amended 2026-07-30).** The earlier rule claimed the id was "lexicographically sortable" without qualification. It sorts by slug first, so a fleet-wide chronological sort by run id does not work — and `status` (FR-36) is a fleet view. Consumers needing fleet chronology sort on the record's `ts`, never on the id. The slug-first shape is kept deliberately: it makes a run directory listing group by project, which is the common operator case.

  **`mkdir`, not `O_EXCL` (F-31, amended 2026-07-30).** `O_EXCL` is an `open(2)` flag; directories are created with `mkdir(2)`, which already fails `EEXIST`. The earlier wording was a literal instruction to a builder and epics S-3.1 copied it verbatim.

  **Session-namespace gate records bind to a run when one exists (F-25, amended 2026-07-30).** FR-25 requires every gate evaluation to produce a record "referenced from the journal and retrievable per story", and FR-27's review-cap landing path re-runs the full gate before a manual merge — where that verdict is the **sole** evidence for C-1/FR-26. Excluding the whole `sessions/` namespace from the fold by construction made **SM-1 ("zero false greens", target 100%) unprovable from the run journal for exactly the stories landed by hand**, which is the population where it matters most. Resolution: a session-namespace record carries an optional `run_id`. When present, the run's fold **includes** that record as gate evidence; when absent, the record stays excluded, as AD-25 intends for genuinely run-less invocations. Exclusion is still by construction — on the presence of the binding field, not on a filter over content.

### AD-26 — Accumulating run state has exactly one producer: the journal fold

- **Binds:** FR-22, FR-16, FR-24, FR-51, AD-5, AD-10
- **Prevents:** the frozen-surface set having two legal homes. Policy is immutable for the run (AD-10), so a policy-sourced frozen set cannot contain a freeze declared *during* the run — and a gate reading it would pass a change to a file frozen mid-run. That is a false green on the product's core invariant, produced by code obeying every other AD.
- **Rule:** any value that changes during a run — frozen surfaces, attempt counts, deferrals, acknowledged escalations, effective gate mode — is produced **solely** by `core/journal`'s fold over registered entry kinds. Policy may seed an initial value; it is never the live value. Every `EffectivePolicy` field is tagged `static` or `seed`; reading a `seed` field outside `core/journal.fold` is a meta-test failure, **except through `EffectivePolicy.seed_view()`** — an explicit accessor for display and validation only (`marshal config`/FR-54 must print every effective key; FR-53 must validate every key, both in preflight, outside any fold). The meta-test whitelists that accessor and nothing else, so "read for display" never becomes "read as the live value."

  **Standalone evaluation folds the session journal (F-3, resolved 2026-07-25).** AD-25 puts non-run invocations in the `sessions/` namespace; the earlier rule made the live frozen set *solely* a product of the run journal fold. A standalone `marshal gate evaluate --scope-check` therefore had **no** journal to fold, and AD-17 + AD-8 turned "no frozen set" into permanently `unevaluable` — non-zero forever. That killed **UJ-2** (the operator checking scope *before* approving, with no run in flight) and broke FR-19's "exit 0 = pass" contract.

  Resolution: a standalone evaluation folds **the policy seed alone**, and says so in its output. It is a complete, legitimate answer to a bounded question — *"is this change within the surface the project declared?"* — and it exits 0 when the answer is yes. It carries an explicit `scope: policy-seed-only` marker and a `mid-run freezes not visible` note, so its answer is never mistaken for a run-scoped verdict. When a run **is** in flight and its id is supplied, the same command folds that run's journal and answers the run-scoped question instead.

  This is the one place a `seed` field is legitimately the live value — because with no run, there is no accumulation to have missed. *(Consequence for the PRD: FR-50's "frozen surfaces come from the project layer" means the **initial** set.)*

### AD-27 — An allowlist may only be narrowed by the party it constrains

- **Binds:** FR-22, FR-24, FR-50, AD-1, AD-17
- **Prevents:** the governed agent authoring the allowlist it is judged against. Per-story specs are machine-drafted; under gate mode `per-epic` or `none` no human reads the declared surface, so an agent could widen `surface:` — or remove a freeze — and pass its own scope check while satisfying AD-1 and AD-17 verbatim.
- **Rule:** a story-spec-declared surface is admissible only as a **subset** of the policy-declared surface for its epic; `core/gate` computes the effective surface as `policy_surface ∩ spec_surface` and a meta-test asserts no other combinator is used. Any declared path outside the policy surface is a hard finding, never an expansion. Freeze declarations, freeze removals, and gate-mode changes are **never** sourced from an agent-writable artifact — they enter through policy, or through an operator-attributed journal entry, under the trust model declared below.

  **Marshal's trust model is tamper-evident, not tamper-proof (F-4, resolved 2026-07-25).** This is a *declaration*, not a mitigation, and it is stated here because the earlier rule implied a guarantee Marshal cannot deliver.

  The governed agent session runs **inside** Marshal's trust boundary: C-10 states plainly that a worktree is not a sandbox, process isolation is Deferred, and Marshal defines no authentication primitive. The session therefore holds the operator's own shell, can invoke the `marshal` CLI, and can append to the run journal directly. An "operator-attributed" entry is consequently **attributable, not authenticated** — an agent that wanted to forge one could. Claiming otherwise would satisfy AD-27 to the letter while leaving the hole it exists to close fully open.

  What Marshal *does* guarantee, and what the design must therefore deliver:

  1. **Append-only, never rewritten** (AD-30). A forged entry can be added; existing entries cannot be altered or removed without detection.
  2. **Every widening is a recorded event.** Freeze removals and gate-mode changes emit `observation` entries naming the actor, the prior value, and the new one. A widening that left no entry is itself a hard finding at fold time.
  3. **Attribution is evidence, not authorization.** `approver` is a claim recorded for audit. No code path grants privilege because the field is present.
  4. **Detection is after the fact.** `marshal audit` surfaces every widening in a run for operator review. Marshal detects tampering; it does not prevent it.

  **Precondition for anything stronger:** process isolation (currently Deferred). Only once the governed session runs outside the operator's credential scope can an approval channel be authenticated rather than merely attributed. Until then, any FR that assumes *prevention* is mis-specified, and this rule is the ceiling.

  **Mid-run freezes in unattended modes (F-5, resolved 2026-07-25).** AD-26 requires freezes declared *during* a run to accumulate through the journal; AD-27 restricts who may declare them. In gate mode `none` (the L4 rung, UJ-1's overnight wave) and `per-epic` (§7.3's production ceiling) **no operator is present**, so the earlier pairing described a mechanism with no writer in either production mode.

  Resolution: a **story may declare a freeze, because a freeze is a NARROWING.** AD-27's principle is that an allowlist may only be narrowed by the party it constrains — and freezing a file removes it from the writable surface, constraining the agent further. The asymmetry is the rule:

  | Operation | Effect on the agent's surface | Who may declare |
  |---|---|---|
  | **Freeze declaration** | narrows | the story spec, in any gate mode — recorded as an `observation` |
  | **Freeze removal** | widens | policy, or an operator-attributed entry (per the trust model above) |
  | **Gate-mode change** | widens | policy, or an operator-attributed entry |

  This makes UJ-2's opening ("Story 6.1 amended a schema and froze three files") reachable again in every gate mode, without reopening the hole AD-27 closes: the agent can only ever tighten its own constraints.

### AD-28 — Every journal entry is addressable; reconciliation closes, never re-performs

- **Binds:** FR-18, FR-34, AD-5, AD-6, AD-21
- **Prevents:** two components pairing `intent`/`outcome` by heuristic (most-recent-unmatched versus ordinal) and disagreeing about which intents are orphaned — with the supervisor and the CLI both appending, they will. Also resolves the head-on AD-6 × AD-21 collision: AD-21 says re-run and converge to 0; AD-6 says a lone intent never auto-retries.
- **Rule:** every entry carries a **composite id `(writer_id, counter)`** — `writer_id` is unique per appending process (supervisor, CLI invocation), `counter` is monotonic **within that writer**. Every `phase: outcome` carries a mandatory `intent_id` referencing a composite id. Pairing is by `intent_id` **only**; no positional or heuristic pairing exists.

  **Why composite (F-6, resolved 2026-07-25).** The earlier rule required an id "unique, monotonic **per run**". AD-30 mandates a lock-free protocol — one `os.write()` on `O_APPEND`, no coordination primitive — with **two concurrent writers by design**. Two independent processes cannot mint a unique monotonic per-run integer without shared state, a lock, or a read-modify-write; AD-30 forecloses all three. The invariant was unachievable, and a concurrency test asserting "zero malformed lines" would have passed while it was violated — testing atomicity, not uniqueness.

  **Total order is therefore `(ts, writer_id, counter)`**, not `(seq, ts)`: `ts` first (millisecond precision, AD-30), `writer_id` as a deterministic tie-break, `counter` last. This is a total order without cross-writer coordination. It is **not** a causal order, and no consumer may infer causality from adjacency.

  **A supervisor closing a CLI-minted intent** must locate that `intent_id` by folding the journal, then append. That read-then-append is **not** atomic. It is safe because closure is idempotent: a duplicate `reconciliation` outcome for an already-closed intent is a no-op, and the fold takes the earliest. No lock is required, and none is permitted.

  **`phase` is three-valued: `intent | outcome | observation`.** The earlier two-valued set forced gate verdicts, story transitions, budget samples, supervisor liveness, AD-10's policy-decision entry and AD-26's freeze declarations into `outcome`, which then required a mandatory `intent_id` that does not exist for any of them. `observation` records something true without claiming an action was attempted, and carries **no** `intent_id`. A lone `intent` is closed exclusively by a `reconciliation` outcome carrying observed external evidence (commit sha, worktree absence, PR number) and the reconciling command; absent evidence it stays open and is reported. **Precedence: AD-21 may observe and close an open intent; it may never re-perform the action without evidence the action did not occur.**

### AD-29 — Promotion is complete only when durable off the disposable ref

- **Binds:** FR-6, FR-30, FR-31, SM-3, AD-12, AD-13
- **Prevents:** the motivating incident recurring with AD-13 fully satisfied. A spec copied into the tracked path and merely staged — or committed only on `loop/<slug>` — dies with the branch at teardown, and C-4 forbids the second checkout that would rescue it.
- **Rule:** a story spec is `promoted` only when its bytes exist at the canonical archive path in a commit **reachable from a ref that survives the loop home**. That ref may be **local** — durability is a reachability property, not a network one. Three routes satisfy it: pushed to the remote; merged to the integration branch; or reachable from the **declared durable local ref**, a per-repository ref that teardown is forbidden to delete. Marshal commits promotions itself, in a dedicated commit containing **only** promotion paths — it never commits a pre-existing index. Teardown's refusal predicate is reachability computed at teardown time, never a journal flag. A forced teardown over an unreachable promotion requires the operator to name the story keys being abandoned.

  **Durability must not require the network (F-14, amended 2026-07-30).** The earlier predicate named only "pushed to the remote, or merged to the integration branch", and C-4 forbids the second `main` checkout that would make the local merge possible — so in practice the only route was a **network push**, which NFR-2's offline exception list ("PR creation, the agent's own model calls") does not enumerate. Three consequences followed: NFR-2's list was factually incomplete; an offline operator could not complete **SM-3**; and worst, because the teardown predicate is reachability computed *at teardown time*, computing it against a remote needs a fetch — so **an offline operator's every teardown refuses and must be forced with story keys named as abandoned.** That is precisely how a destructive-refusal gate gets trained away. Admitting a declared durable local ref keeps NFR-2 intact, keeps SM-3 reachable offline, and keeps the refusal meaningful: it now fires only on work that is genuinely unreachable, not on work that is merely unpushed.

  **The declared durable local ref is `refs/tags/preserve/` (amended 2026-10-04, AD-81, review B2).** The third route was unimplemented (`cli/deploy.py` said no code named a mechanism for it). It is now any annotated tag under `refs/tags/preserve/` (or `refs/tags/archive/`): refs are shared across worktrees, survive the loop home, and no marshal deleter touches `refs/tags/**`. The same predicate governs every working copy AD-81 names, not only spec promotions: an unpushed preserve is debt, never a refusal.

### AD-30 — One serialized append protocol

- **Binds:** FR-18, NFR-8, AD-5, AD-6
- **Prevents:** a long-lived buffered supervisor writer interleaving a partial line with a short-lived CLI append, producing malformed JSONL in the artifact AD-5 declares the only source of truth — where AD-8 then turns one corrupt byte into a permanently red fleet view. Also prevents a buffered `intent` lost to a kill, which inverts AD-6 into "action happened, no record."
- **Rule:** every append is a single `os.write()` of one complete newline-terminated line to a descriptor opened `O_APPEND|O_CREAT`, followed by `fsync` for `phase: intent`. No buffered stream is held open across appends. A line whose payload exceeds 4 KiB stores that payload in a sidecar blob under the run directory and carries a reference *(amended 2026-10-03, operator ruling on DW-FU-3-1-3: the threshold measures the payload, as the acceptance criterion and `core/journal.py` do)*. Total order is **`(ts, writer_id, counter)`** per AD-28 — **not** a global monotonic integer, which two uncoordinated writers cannot mint (see AD-28). *(Corrected 2026-07-30: this rule said `(seq, writer_id, counter)` while AD-28 said `(ts, writer_id, counter)` and the Consistency Conventions table said `(seq, ts)` — three normative orderings for one artifact. `seq` was the pre-F-6 global integer and no longer exists; every reference to it is removed.)* The fold is resilient but **never silently green**: an unparseable line is quarantined and surfaced as a registered finding, and the records it could have carried become **scoped `unevaluable`**.

  **Scoped unevaluability (F-2, resolved 2026-07-25).** The earlier rule said a corrupt line "never makes the surrounding run state unevaluable." That legislated a false green into the one artifact the product exists to protect: if the lost line was the `outcome` recording a gate failure, an escalation, or a freeze declaration, the fold omitted it and the run read clean — against NFR-3 and AD-8, and self-contradicting AD-31's max-over-findings fold. Correct expression: a quarantined line makes **its own story key and decision domain** `unevaluable`; records provably unaffected by it stay evaluable. When the quarantined line's `story` or `kind` cannot be recovered, the scope widens to the whole run — unknown blast radius is not a reason to narrow it. One corrupt byte still does not red the fleet; it reds exactly what it might have changed.

  A reference to a **missing sidecar blob** is the same class and takes the same treatment: `unevaluable` for that record, never "quarantine and continue."

  Marshal's journal is **tamper-evident, not tamper-proof** — see AD-27.

### AD-31 — The lattice is closed and its admission criteria have one owner

- **Binds:** FR-19, FR-26, FR-43, FR-44, FR-45, SM-6, AD-7, AD-8
- **Prevents:** the same machine state — an absent adapter binary — reading as `warn`/exit 0 in one command and `unevaluable`/non-zero in another, which makes a "portability proven" matrix row true and false at once and makes SM-6 gameable.
- **Rule:** `core/verdict.py` owns not only the projection but a total classification `classify(finding_code) -> lattice_member`; no module assigns a verdict directly. A command's verdict is the maximum over its emitted findings plus a command-declared floor. The lattice gains no members. **The context lives in the code, never in a second argument.** "Adapter not installed on this host" is **two distinct registered codes**, not one code classified two ways: `MRS-ADP-nnn-probe` classifies `warn` and is emitted only by read-only reporting surfaces declared in the registry (`adapters probe`, `adapters matrix`); `MRS-ADP-nnn-required` classifies `unevaluable` and is emitted everywhere a run depends on the adapter. *(Amended 2026-07-30, **F-10**: the earlier text declared `classify(finding_code)` total over the code alone and then, one sentence later, required the same code to classify differently per command surface — which is `classify(finding_code, command_context)`. A builder implementing the declared signature could not satisfy the declared behaviour, and the shipped `core/verdict.py:classify(code: str)` implements exactly the declared signature. Splitting the code keeps `classify` total and keeps the emitting site — which is what actually knows the context — responsible for saying which condition it observed.)* The conformance matrix distinguishes `not-attempted` (no claim made) from `unavailable` (attempted, host lacks it) from `fail`; **SM-6 counts only `pass`.**

### AD-32 — Session-authored data is evidence, never a control input

- **Binds:** FR-12, FR-13, C-6, NFR-4, AD-8, AD-9
- **Prevents:** AD-9's usage-file carve-out silently defeating the token ceiling. A wedged session stops writing its usage file, so consumption appears frozen, the ceiling never approaches, and the "approaching a ceiling" warning never fires — the ceiling is defeated by the exact failure the supervisor exists to catch.
- **Rule:** session-written usage files are recorded for reporting and cost attribution only. **Every enforcement ceiling's *stop condition* must be reachable from externally-observed quantities alone** (wall clock, process liveness, output modification time). A usage sample older than the idle threshold is classified **`stale-evidence`** — a registered, non-blocking finding — and the wall-clock ceiling becomes the binding constraint. No ceiling exists that can only be evaluated from session-written data.

  **"At least one" was letter-satisfiable (F-23, amended 2026-07-30).** The earlier wording required every ceiling to be "expressed over **at least one** externally-observed quantity". A builder pairs the existing session-authored token ceiling with a wall-clock ceiling, satisfies "at least one" — and **the token ceiling remains exactly as defeatable as before**, because a wedged session that stops writing its usage file still never approaches it. The intent was never *accompaniment*; it is that no binding constraint may rest solely on session-authored data. The stop condition itself must be externally reachable.

  **A stale sample is not `unevaluable` (F-24, amended 2026-07-30).** AD-8 makes `unevaluable` **blocking** ("projects to a non-zero exit and blocks progression") and AD-31 folds it into the command verdict as the maximum — so labelling the intended *graceful degradation* `unevaluable` made it a run halt, and it fired on the ordinary idle case that FR-12's ladder is simultaneously handling with a nudge. Two mechanisms firing on one condition with opposite intentions. `stale-evidence` is its own non-blocking classification: it is reported, it shifts the binding constraint to wall clock, and it does not red the run.

### AD-33 — Truth is partitioned by domain

- **Binds:** FR-33, FR-39, AD-5, AD-12
- **Prevents:** `deploy` writing a sprint feed from the journal that `status` immediately flags as drifted against git — with both AD-5 and AD-12 forbidding silent reconciliation, the system would converge on permanent, unactionable red, and AD-12's own no-op property would be unprovable.
- **Rule:** **git is the sole authority for repository facts** (merged / not merged, tree revision, branch existence, commit subject). **The journal is the sole authority for process facts** (transitions, verdicts as evaluated, escalations, consumption, supervisor actions). No derived artifact sources a repository fact from the journal or a process fact from git. Every derived artifact declares, per field, its canonical domain, and regeneration reads only from that domain. A journal claim about a repository fact is stored as `claimed_*` and is only ever an input to a reconciliation finding, never to a rendered value.

### AD-34 — Redaction is a port-boundary property

- **Binds:** NFR-11, FR-15, FR-28, FR-43, AD-4, AD-18
- **Prevents:** AD-18's three-point enumeration being falsified by the topology it sits next to. Notifications carry escalation reasons derived from pane content; PR bodies and commit messages are named in NFR-11 as places no credential may appear. Neither is one of AD-18's three points, and AD-18 forbids call-site redaction — so a literal-compliance builder ships the leak.
- **Rule:** every port whose implementation emits bytes to a **durable or third-party sink** — notification, forge, VCS commit and PR text, and any persisted-record write — is a declared **egress port**. **Process spawn is explicitly carved out**: `HarnessPort` and `ProcessPort` pass argv and an environment to a child process and are **not** egress ports. *(Amended 2026-07-30, **F-15**: the earlier criterion was "emits bytes outside the process", which captures both — they spawn a child with argv and an environment. But an agent session **requires** its credentials in that environment. Classify them egress and they accept only `Redacted` payloads, so every run fails to authenticate; classify them out and the stated criterion is false, the registry's build-failing completeness check is meaningless, and NFR-11 acquires an undocumented exemption. The carve-out is justified: a child process is inside Marshal's trust boundary (AD-27) and its argv/environment are not durable — what the child then **writes** is governed by that child's own egress. Credentials still never reach a durable or third-party sink.)* All egress routes through one serializer that applies the single redactor; egress ports accept only pre-serialized redacted payloads (a `Redacted` wrapper type), and a meta-test asserts no egress adapter accepts a bare string. The egress-port set lives in one code registry; adding a port without classifying it fails the build. **Pane-derived content is redacted at capture**, before it enters `core`, because `core` cannot redact (AD-4). AD-18 is subsumed by this rule.

### AD-35 — Materialized policy is content-addressed and write-once per run

- **Binds:** FR-1, FR-49, FR-53, FR-54, AD-10, AD-21
- **Prevents:** an idempotent `init` re-run with different flags rewriting the materialized policy while a live supervisor still holds the value it loaded at spawn — so `marshal config` prints one threshold and the supervisor enforces another, silently.
- **Rule:** the materialized policy artifact is named by its content hash and never overwritten. A run pins its policy hash at spawn and every consumer resolves through that hash. Recomposition against a home with a live run either refuses or writes a new artifact, and the supervisor reports `policy-superseded` rather than switching. A per-home **`current` pointer file** names the live hash; it is the only mutable part, it is rewritten atomically, and `marshal config` resolves through it. Without it, two artifacts on disk and no live run leave FR-54 and AD-21's convergence check with no defined answer.

  **`.bmad-loop/policy.toml` is a DERIVED artifact (F-1, resolved 2026-07-25).** The harness pins the path: `bmad-loop 0.9.0` hard-codes `POLICY_FILE = .bmad-loop/policy.toml` and exposes no policy-path flag on `run`. *(Still true at 0.11.x, and the render moved with the era: Story 25.4 re-targeted the template to bmad-loop 0.11.0 — 28-key closed vocabulary, `[operator]` section — and re-rendered all 8 loop homes with `bmad-loop validate` exit 0, zero warnings, per home.)* A content-addressed, never-overwritten artifact therefore cannot be what the harness consumes, and three rules collided head-on: AD-35 forbade the fixed name, AD-10's closing sentence forbade Marshal editing a shared repo-level file, and FR-51's tier-batching *required* rewriting `[adapter.dev].model` between batches. No story owned the conveyance.

  Resolution, in four parts:

  1. **`.bmad-loop/policy.toml` is declared a derived artifact under AD-12**, rendered by `adapters/harness_bmadloop.py` from the canonical content-addressed `EffectivePolicy`. The canonical artifact stays content-addressed and write-once; the rendered file is a projection of it, exactly as AD-12 governs every other derived artifact.
  2. **AD-10's closing sentence is amended** (see AD-10) to except a declared derived artifact rendered from the canonical policy. Marshal still never hand-edits a shared file to express project configuration — it *renders* one, from a source that is itself governed.
  3. **The rendered file must never ride a loop commit to `main`.** It is `.gitignore`d, and a meta-test asserts it is untracked. This closes a **live cross-project bleed**: loop homes publish with `git push origin HEAD:main`, the file is currently git-tracked, and a hand-edited copy in one loop home lands on every other project — the precise failure AD-11 exists to prevent, observed dirty in `loop-pyforge-herald` at review time.
  4. **Repo-wide defaults move to the canonical source.** Any setting intended for every project (e.g. the standing independent-review policy) is expressed in the tracked canonical policy that Marshal composes from, never by editing the rendered file.

### AD-36 — Projection mechanism is declared, and its detector must be non-trivial

- **Binds:** FR-7, FR-41, FR-42, AD-12, AD-19
- **Prevents:** a symlink projection making drift detection structurally always-clean — a permanent false green — while a copy-based seeding path in a different epic makes drift real, with AD-19 silent on platform branching.
- **Rule:** the projection mechanism per (adapter, platform) is declared in **one** table with one owner; no module branches on platform outside it. The drift detector's check is mechanism-specific and required to be non-trivial: **a link projection asserts link-target identity** — a falsifiable check that can genuinely fail — and emits no content-drift finding at all. Reporting `clean` for a check that cannot fail is a meta-test failure.

  **`not-applicable` is removed (F-11, amended 2026-07-30).** The earlier rule required a link projection to report `not-applicable` for content drift, and AD-31 states "**the lattice gains no members**" — so `classify()` had to map it to an existing member, and **both plausible mappings broke something**: mapping to `clean` is the structural false green this very rule forbids one sentence later; mapping to `unevaluable` makes FR-42's preflight drift check **block every symlink-projected run permanently** (AD-8: "blocks progression") — on the default mechanism, on the default platform. The correct answer is the one this rule already half-stated: **link-target identity is itself falsifiable**, so a link projection has a real, non-trivial check to run and needs no non-participating result kind. The lattice stays closed. Epics S-6.2 must drop `not-applicable` with it.

  **Layout follows the tree's live state (amended 2026-11-30, Story 136.4).** A tree path that is absent or a symlink is projected as one directory symlink. A real directory that holds at least one skill's link, such as a curated set the repository tracks, is completed with one link per missing skill beside the existing ones and is never replaced. An entry is skill `N`'s link when it resolves to `<canonical>/N`, or to a directory inside the canonical tree whose `SKILL.md` names `N` (a tracked link may point below a versioned skill directory). The projection records and removes only the links it created. The drift check confirms, per skill, that the skill's entry is such a link, so it can still fail. Layout is decided in one pure function from live state, never by platform, so the mechanism table keeps one row per platform.

### AD-37 — Machine-scoped artifacts have a fourth, enumerated write target; ephemeral homes are exempt from promotion

- **Binds:** FR-44, FR-45, AD-11, AD-13, C-3
- **Prevents:** two contradictions at once — a conformance matrix that is a *machine and adapter* fact having no legal home under AD-11's three targets (producing N divergent per-project matrices, each claiming portability, against FR-45's "the only place Marshal makes a portability claim"); and AD-13 requiring promotion from a throwaway conformance home that FR-44 requires to leave no residue.
- **Rule:** AD-11's write boundary gains exactly one further target: a **single declared machine-scoped path** for **probe records** — raw, per-host, per-adapter observations. It is enumerated, not open-ended. **The conformance matrix is NOT there: it is a tracked artifact, keyed by host**, at `conformance/matrix/<hostname>.md` in the station's initiative folder of the planning store. *(Amended 2026-12-24, marshal bug 139.31: the place was `planning-artifacts/conformance/matrix/<hostname>.md` in the project's folder, which is the store BMAD v6 used. The move to v7 took that store away, a run made the folder again, and STEWRD-CAP-197 says that no workflow, task, script, config, test, skill or persona file names a path of it (DW-steward-165-9-7). The snapshots of `adapters models --write` go to `model-lists/` in the same folder, beside the matrix. Neither command reads or moves a file in the old place: a matrix or a snapshot written there before this change stays where it is, and the next `adapters models` run does not compare with it. `guild` names the guild's initiative. A slug that is neither a station's nor `guild` has no initiative: there `adapters matrix` and `adapters models --write` write no file and end in a finding.)* Separately, a loop home provisioned `ephemeral: true` — a flag only `adapters conform` may set — is exempt from **AD-29's** promotion-reachability predicate and produces no promotable artifact by construction.

  **The matrix is tracked, per host (F-7, amended 2026-07-30 — operator decision).** Routing the matrix to a machine-scoped path outside git contradicted three things at once: **FR-45** ("accumulate into a dated, **tracked** artifact"), **NFR-8** (self-owned durable evidence), and **a sentence in this document's own Operational envelope** that was never updated ("The tracked spec archive and the conformance matrix live in tracked planning artifacts"). Epics S-6.4/S-6.6 had propagated the machine-scoped form. The consequences of that reading were severe for an artifact **SM-6 measures the product on**: not in any clone, not reviewable in a PR, readable only by the operator of one machine — while FR-45 designates it "the only place Marshal makes a portability claim". The premise was also overstated: AD-11 target (c) accommodates it unchanged once the file is keyed by hostname. N machines still produce N files, but the divergence is now **visible in git** rather than invisible outside it. Raw probe records stay machine-scoped — they are transient host facts, not a claim.

  **The ephemeral exemption cites AD-29, not AD-13 (F-29, amended 2026-07-30).** AD-29 **superseded** AD-13's predicate ("Teardown's refusal predicate is reachability computed at teardown time, never a journal flag"), so exempting a home from *AD-13's* predicate exempted it from a rule that no longer governs. Vacuous today — an ephemeral home has no promotions, so reachability passes trivially — but a live trip-wire the moment the smoke story produces any tracked artifact. Epics S-6.5 carries the same stale citation and must be corrected with it.

### AD-38 — A resolved feed reports its own completeness

- **Binds:** FR-10, FR-16, AD-8, AD-23
- **Prevents:** AD-23's numeric-only key reproducing the incident it cites. This ecosystem's own history contains suffixed story keys; making non-conforming input "a registered finding" silently drops those stories from the resolved feed — halving the actionable feed exactly as the parser bug did, now by design.
- **Rule:** the canonical key admits an optional ordered suffix, **preserved** through normalization (AD-23). **And**, independently of that: every feed resolution reports `resolved N of M` and produces a non-zero verdict when `N < M`, naming each unresolved key. **`M` is the count of non-empty story records in the raw source, counted BEFORE key parsing** — never the count of keys the parser produced.

  **Why `M` must be pre-parse (F-13, amended 2026-07-30).** The earlier rule left `M` undefined, which made the whole guarantee vacuous: if `M` is whatever the parser yielded, then a parser that silently drops suffixed keys reports a triumphant "**resolved 18 of 18**" — **exactly reproducing the documented incident that halved the actionable feed, now with a completeness guarantee stamped on it.** Counting the raw records first is what makes "a silently shortened feed is impossible" a true statement rather than an aspiration: the drop shows up as `N < M` precisely because `M` was measured before the code that drops things ran.

### AD-39 — The envelope's fields have defined relationships and independent versions

- **Binds:** FR-37, FR-40, FR-45, NFR-12, AD-14, AD-31
- **Prevents:** `status: ok` coexisting with a `severity: error` finding, and one command's payload change breaking every other consumer's version check.
- **Rule:** `status` is a pure function of `verdict` (per AD-31's fold over findings); it is never set independently. `schema_version` governs the **envelope keys only**; the command-specific `data` payload carries its own `data_version` from a registry, bumped independently. A meta-test asserts that `status ≡ f(verdict)` and that **no finding's severity exceeds what the envelope's verdict permits** — an `error`-severity finding cannot appear in an `ok` envelope.

  **Severity is presentational WITHIN a bound (F-22, amended 2026-07-30).** The earlier meta-test asserted `status`, `verdict` and "the **maximum finding severity**" were "mutually consistent", while the Consistency Conventions table said "**severity is presentational**; the lattice member comes from `classify(code)`". Read as equality the two collide: a code classified `unevaluable` is free to carry severity `warn` for readability, and the meta-test then fails on correct output. Read as *monotone* consistency they agree, and that is what the shipped test already checks (`tests/meta/test_ad39_envelope_consistency.py::test_ok_status_with_error_severity_finding_raises`): severity may vary freely below the ceiling the verdict sets, and may never exceed it. The conventions row is amended to say so.

### Accepted exception to epic independence (recorded 2026-08-01, readiness gate)

Story 2.3 (frozen-surface scope check) depends on Story 3.2 (the journal
fold), making Epic 2 unable to complete independently of Epic 3 in the
strict sense. This is a **deliberate, adjudicated exception** (finding F-9,
2026-07-30), not an oversight: splitting S-3.2's journal fold to give Epic 2
its own copy of run-state derivation was considered and rejected, because it
would give the fold two homes. The epic boundary here is a value boundary —
what ships and why — not a scheduling barrier on story order. Epic 1 already
demonstrated this interleaved-delivery shape works operationally (10/10
shipped stories, not all strictly independent of later epics' groundwork).

### 2026-08-01 amendment set — AD-40…AD-45

*Six additive decisions carrying the 2026-07-31 operator rulings (Spec CAP-9 + four constraints; PRD FR-59/FR-60) into the architecture. Numbering continues; nothing above is renumbered or weakened.*

### AD-40 — Landing is a policy-governed surface in the supervisor's domain

- **Binds:** FR-59, FR-60, CAP-9; extends AD-7 (exit domain), AD-8 (refusal shape), FR-8's teardown semantics
- **Prevents:** the last mile remaining the one stage with no supervisor, no journal, and no verdict — and landing rules living as memorized habits (the five-PRs-hand-driven session; #170 merging a real detector break).
- **Rule:** landing rules (required checks, merge strategy, labels, branch retirement, resync, repo-specific triggers) are **policy keys** composed with per-key provenance like every governed value. `marshal land` executes them idempotently and re-entrantly — a half-landed story converges on re-run — and refuses exactly as teardown does: named findings in the common envelope, no merge on a red required check, no silent force. Every landing appends a journal verdict (checks required/passed, what merged, under whose authority). The engine keeps dev/verify/review/commit; landing wraps *around* it. *(Amended 2026-10-04:)* landing never deletes an operational branch (`loop/*`), and a journaled `branch_retired` is a post-merge remote fact, never the request; see AD-47 as amended.

### AD-41 — Marshal sequences on verdicts it never authors

- **Binds:** the 2026-07-31 doctrine ruling; extends AD-33 (truth partitioned by domain); scopes the "not the orchestrator" non-goal
- **Prevents:** Marshal becoming the judge of another station's domain — and the opposite failure, a factory whose inter-station order is enforced by nobody.
- **Rule:** inter-station gating is implemented as **reads of durable, schema-validated verdict artifacts, pinned to the tree revision they judged** — never as invocation of the judging station, never as re-derivation of its verdict. A verdict older than the revision under evaluation is *unevaluable*, not *pass* (AD-31 lattice). The composed route-verb surface (`marshal check` / `run` / `land` as one front door) is `spec-one-front-door`'s contract; this AD provides only the read discipline it will build on.

### AD-42 — Shared writes serialize at the integration boundary; derived surfaces regenerate, never merge

- **Binds:** the Q-10 resolution; extends AD-11 (loop home as write boundary), AD-37; C-3/C-4
- **Prevents:** the "Tier-2 mutex engine" misdesign — and the real hazard it obscured: semantic lost-update through textually-clean merges of regenerated artifacts.
- **Rule:** three distinct mechanisms, none a global lock. (1) Tracked planning artifacts are per-worktree copies; publication serializes through git's push/batch-PR boundary. (2) **Regenerated surfaces (sprint feed, console) are re-derived on `main` after landing** — a deploy-ordering rule: append-only inputs merge, derived outputs regenerate; `marshal deploy`/`land` never merges a regenerated file from a home. (3) Appends to the genuinely shared canonical Tier-3 store take an **advisory file lock** through the `FsPort`. The journal's two-writer protocol remains Open Question F-6's remedy and is not solved here.

  **The advisory lock admits one holder at a time, however many contend (amended 2026-11-30, the third look at `61b3b08a40`, finding T3, operator ruling D50; Story 136.7; amended again the same day after the fourth look at `af667ccc03`, its Medium "136.7: residual races": release removes only the file it holds, one ledger's writers take one lock, and the mixed-version window is residual risk).** `FsPort.acquire_advisory_lock` takes `flock` on a sidecar `<path>.lock`, and release removes the sidecar so no lock file is left in a tracked directory. Release unlinks the sidecar while it still holds the lock, and only when the sidecar path still names the file it holds, then unlocks, then closes. Acquire, once `flock` succeeds, checks that the descriptor it holds is still the file at the sidecar path (same device and inode); when the path is gone or names another file, it closes the descriptor and starts again within the same timeout. The path's file changes only when its holder releases it, and that holder unlinks before it unlocks, so a caller that holds the file still at the path is the only holder, and a waiter that locked a file already unlinked starts again. The primitive first shipped (Story 4.9) unlocked and closed before it unlinked, so a waiter on the old file and a caller that opened a fresh one could both hold it when three contended (`DW-marshal-phase3-review-2026-11-30-1`). Every marshal lock rides this one primitive: deploy promote's lock on the tracked `specs/`, the ledger rewrite of `deploy reconcile-completions`, land's deferred-work and sprint-ledger writes (and `sprint-ledger-sync`'s), the adapters probe and smoke records, the fleet drain's cycle lock, finalize's deferred-work write, the seed kit, and AD-11's target (e). Riding one primitive is not sharing one lock: callers exclude each other only when they lock the same path. The writers of one project's `sprint-status-ledger.yaml` (land, `sprint-ledger-sync` and the reconcile) all lock the ledger file. Before Story 136.7 the reconcile locked the ledger's directory, a different sidecar, so it never excluded the other two (`DW-marshal-phase3-review-2026-11-30-2`). It stays advisory: it serializes only callers of the primitive that name the same path. Where `fcntl` does not exist (win32), acquire refuses with `FsError` and the module still imports (`DW-FU-4-9`); there is no second lock implementation. **Residual risk, accepted: the mixed-version window.** A process started before Story 136.7 lands (a running drain, a dispatch supervisor, a session in a worktree on an older branch) still unlocks before it unlinks by path, so it can remove a new holder's sidecar. A third caller then holds a fresh file. The release check keeps a new-code releaser from spreading that loss, but it cannot stop the old one. The shared stores make it reachable across worktrees: the fleet cycle lock in the shared `implementation-artifacts/` store, and the probe and smoke records in the machine state directory. The window closes once every process that takes a marshal lock has restarted on the landed code.

### AD-43 — The tool surface is policy-declared and home-rendered

- **Binds:** the Q-11 resolution; extends AD-37 (enumerated write targets), the Story-1.7 adapter-seed pattern, FR-5's preflight findings
- **Prevents:** a loop home reproducible in every respect except which tools the agent can call — and any Marshal write into user-scoped configuration.
- **Rule:** the project's MCP tool surface is declared in the **project policy layer**; `marshal init` renders it into the loop home (project-scoped `.mcp.json`, seed-not-overwrite semantics identical to adapter seeds); preflight probes resolvability and names blocking findings. The user-scoped registry (`~/.claude.json`) is never read as authority and never written. Scheduling: the portability surface (Epic 6 adjacency), post-MVP.

  When the repository tracks `.mcp.json` (amended 2026-11-30, Story 136.5; the tracked file lands with steward Story 158.4, operator ruling D40), the render adds each declared server the tracked file lacks and changes no existing entry, and records what it added. It then marks the file skip-worktree in that home's own index, so the home stays clean and nothing stages it. Refresh restores it before a fast-forward and re-merges it after, refusing a difference it did not write. An untracked file keeps seed-not-overwrite. The tracked file never lists `marshal`; only a loop home's merged copy does. A bmad-loop isolation worktree checks out the tracked file without `marshal`, and a session there reaches marshal through its CLI (the planner's call of 2026-11-30). Marshal writes no user-scoped MCP configuration. Beside AD-11's machine-scoped path (d), its one write into a user setting of another tool is AD-11's target (e), a harness's exact-path workspace trust (operator rulings D34 and D38, 2026-11-30); the MCP registry is not among them.

### AD-44 — Site configuration materializes at install time into the defaults layer

- **Binds:** the Q-13 residue; preserves AD-35 and the four-layer composition of FR-49/CAP-7 *(amended 2026-11-28, Story 133.1)*
- **Prevents:** a fifth runtime policy layer — the one thing the composition constraint forbids — arriving disguised as an "enterprise requirement".
- **Rule:** air-gapped/site-wide configuration enters by **install-time materialization into the Marshal-defaults layer** (the installer's job — Epics 10–12), leaving runtime composition exactly four layers with unchanged provenance semantics. Internal tooling mounts through existing seams: MCP servers via AD-43's tool surface, proprietary agent CLIs via declarative adapter profiles (FR-41/52). No plugin-registry subsystem exists. IDE surfaces remain excluded (§8 non-goal, reaffirmed).

### AD-45 — Escalation knowledge flows by pull

- **Binds:** the Q-12 resolution; extends AD-5/AD-6 (journal-first), FR-15/FR-17; respects C-3
- **Prevents:** Marshal writing into another station's artifacts to "share knowledge" — the exact cross-boundary write C-3 exists to stop.
- **Rule:** a resume against a resolved escalation records a **reference to the resolving decision/artifact** in the run journal (an FR-17 consequence). Ingestion into team memory is the knowledge station's read of journals from its own side of the boundary; no push path exists. The journal entry must therefore be ingestion-sufficient: story key, reason, resolution reference, resolver attribution as the trust model defines it (F-4 caveat carried, not resolved).

### 2026-08-01 amendment set — AD-46…AD-48 (durable-runs)

*Three additive decisions carrying `docs/dreams/durable-runs.md` / `spec-durable-runs` into the architecture (PRD FR-61/FR-62/FR-63). Numbering continues; nothing above is renumbered or weakened.*

### AD-46 — Durability is stage-bound, not interval-bound

- **Binds:** FR-61; extends AD-22 (detached default), the supervisor's domain (AD-25, AD-40)
- **Prevents:** worst-case data loss scaling with an arbitrary timer interval instead of the run's own structure — and a durability watcher nobody remembers to start.
- **Rule:** the supervisor pushes affected station and per-story branches at three fixed stage boundaries — after the dev commit, after the review verdict, after the merge — rather than on a wall-clock interval. An interval-push watcher remains only as the floor for whatever the stage hooks miss, and is wired into fleet launch by default rather than a separate manual invocation. Push is read-only against working trees and remotes: never a force-push, never a rewrite.

### AD-47 — Branch retirement is proof-gated, not schedule-gated

- **Binds:** FR-63, and **[2026-10-04]** FR-59 and FR-234 / AD-81; extends AD-27 (allowlist narrows only), FR-8's teardown refusal semantics
- **Prevents:** a retirement sweep silently deleting a branch on a heuristic diff — three-dot mismeasures squash-merges, two-dot mismeasures branches the base has since moved past, both tried and both wrong in the Dream's own authoring session. **[2026-10-04]** Also a retirement that removes reachability (8 of the 30 branches retired on 2026-10-04 left commits reachable from nothing), and two retirement paths disagreeing about an operational branch.
- **Rule:** a branch retires only when three independently-provable facts hold: content reachable in the integration branch **by patch-id**, its run concluded, its story `done` with a recorded merge sha. **[2026-10-04]** When deleting the branch would make commits unreachable — its tip is not an ancestor of `refs/remotes/origin/main` and no other durable ref contains it — retirement first writes an annotated `refs/tags/archive/heads/<branch>` twin (AD-81), then deletes; a squash-proven branch therefore gets a twin and an ancestor branch does not. One criterion serves this sweep, the sweeper's `--retire` and FR-59's landing. `loop/*` is a **structural** exclusion, never policy-configurable; **[2026-10-04]** so is all of `refs/tags/**` (tags are never candidates, which subsumes the old "`rescue/*` tags" clause: those tags are still the only reachability for many commits `git gc` would otherwise collect), and so is every entry of the declared protected list (AD-81's union with the code floor). Dry-run by default; a proposed retirement with unproven evidence is refused, never defaulted to delete. Shares its evidence machinery with FR-61's opposite question (what must be saved) but is a distinct sweep from FR-59's per-landing retirement (AD-40) — the two must never disagree on a branch's fate. **[2026-10-04]** The structural exclusion binds FR-59 too: a landing never deletes a `loop/*` head, and only `marshal teardown` removes one, under AD-81's preserve precondition, so the two paths cannot disagree on a station branch.

### AD-48 — Durability is a first-class fleet-status dimension

- **Binds:** FR-62, and **[2026-10-04]** FR-234 / AD-81; extends AD-38 (a resolved feed reports its own completeness), AD-39 (envelope field relationships)
- **Prevents:** "is the fleet's work saved?" ever again requiring a command outside `marshal status`. **[2026-10-04]** Also a status that reads clean because its detector could not look.
- **Rule:** the fleet-status envelope carries an unpushed-work finding per row, **read from** the same evidence the unpushed-work detector already computes, never re-implemented against git directly. **[2026-10-04]** It also carries a per-row **preserve-debt** finding — local-only `preserve/` tags, unpromoted engine scratch refs, and patches or tarballs with no tag — each a registered finding code (AD-15). An unpushed ref that matches no row is reported fleet-wide, never discarded. A detector that cannot observe is could-not-observe in the envelope, never zero findings. A row with unpushed content **[2026-10-04]** or preserve debt is never reported clean — the same refusal `marshal status` already applies to an unowned Dream row.

### 2026-08-01 amendment — AD-49 (fidelity-enforcement, Marshal-only slice)

*One additive decision. `spec-fidelity-enforcement` (`docs/dreams/fidelity-enforcement.md`) was decomposed Marshal-only per operator scoping: Doctor's and Scribe's capabilities (install-the-judge; the actor-attributed event record) are named cross-project follow-ups, not touched here. Of Marshal's own 7 attributed capabilities, 6 are repo-level detector tooling or already covered by FR-30 (see the PRD memlog for the full per-capability rationale) — only one is a new architecture decision.*

### AD-49 — A gate's verdict is invalid against an untraceable spec

- **Binds:** FR-64; extends AD-26 (never false-green), AD-31 (the lattice is closed and its admission criteria have one owner)
- **Prevents:** a story's tracked spec silently losing its evidentiary force — a verify command narrowed or removed after the spec was tracked, with the gate still reporting green because it never re-checks *what* it is running against *why*.
- **Rule:** gate evaluation resolves the story's tracked `specs/spec-<key>.md` and confirms the verify commands executed are the ones named by its Success signal. A mismatch is a registered finding, not a warning folded into an otherwise-green verdict — it participates in the same closed lattice as every other admission criterion (AD-31), so an untraceable or mismatched binding cannot itself be waived to green.

### 2026-08-01 amendment — AD-50 (one-front-door, FR-65 slice)

*One additive decision. `spec-one-front-door` decomposed with 2 of its 5 capabilities convergent with existing FRs (CAP-1 ~ FR-9..11, CAP-4 = FR-59/60 — no architecture change), CAP-5 folded as a consequence of FR-65 rather than a separate decision, and CAP-2's residual folded into FR-65. Only CAP-3 (the detector registry as a verb) plus the "context resolved once" discipline it must demonstrate first required a new AD. Verb naming (Q-15) and the route-versus-contain boundary per skill (Q-16) remain open — this AD does not resolve either.*

### AD-50 — Context resolves once per invocation, at the front door

- **Binds:** FR-65; extends AD-16 (defaults → repo-wide defaults → project → flags precedence *(amended 2026-11-28, Story 133.1)*), AD-35 (materialized policy), the single-harness-seam constraint
- **Prevents:** each routed verb (`check` first, `run`/`status`/`land` by the same discipline) independently re-deriving active project, loop home, composed policy, or in-scope story — the class of bug where two routed calls in one invocation silently disagree about which project they are acting on.
- **Rule:** the CLI entry point resolves project/loop-home/policy/story context exactly once per invocation, before dispatching to any verb; a routed call receives that resolution, it never re-derives it. `marshal check`'s dispatch into `scripts/detectors.py`'s registry is the first concrete site this is tested against — a route through the existing seam (wrap-never-absorb applies to detector tooling as it does to the engine), never a reimplementation of the registry inside the `marshal` package.

---

## Consistency Conventions

| Concern | Convention |
| --- | --- |
| **Package / module naming** | dist `pyforge-marshal`; import root `pyforge.marshal`; console script `marshal`. Modules are lowercase, singular nouns for domains (`policy`, `gate`, `journal`), `<domain>_<impl>` for adapters (`harness_bmadloop`, `vcs_git`). |
| **Command naming** | verb-first, matching the crew charter: `init`, `factory loop`, `gate evaluate`, `deploy`, `status`, `adapters <sub>`, `config`. Subcommands are verbs (`adapters sync|probe|conform|matrix|check`). |
| **Value types** | frozen dataclasses in `core/model.py`. No dicts cross a module boundary inside `core`. Ports exchange these types, never raw JSON. |
| **Identifiers** | story key `<epic>.<seq>` with an optional ordered suffix, normalized on read (AD-23, AD-38). **Run id is minted by Marshal** (AD-25); the harness's id is a foreign correlation field, never a key. Loop-home slug is the BMAD project slug. Adapter name is the profile's `name`. |
| **Dates & times** | UTC, ISO-8601 with explicit `Z`. **Millisecond precision in journal records** (AD-28/AD-30 order by `(ts, writer_id, counter)`); second precision elsewhere. Durations in whole seconds. Local time appears only in human rendering. |
| **Findings** | `{code, severity ∈ error\|warn\|info, message, path?}`; codes are `MRS-<AREA>-<NNN>` from the central registry (AD-15). Severity is presentational **within the bound the verdict sets** — free to vary below it, never above it (AD-39, F-22); the lattice member comes from `classify(code)` (AD-31). |
| **Envelope** | `{schema_version, command, status, verdict, data, data_version, findings[], assumptions[]}` for every command (AD-14, AD-39). |
| **Journal entries** | one JSON object per line, append-only, `{id, ts, run_id, story?, kind, phase ∈ intent\|outcome\|observation, intent_id?, payload}` where `id` is the composite `(writer_id, counter)` — `intent_id` mandatory on every `outcome`, absent on every `observation` (AD-28). *(Corrected 2026-07-30: this row still carried the pre-F-6 `seq` field and the two-valued `phase` that F-6's resolution replaced — a builder reading the conventions table would have shipped exactly the shape AD-28 exists to fix.)* Written per AD-30's physical protocol. Never rewritten, never truncated, never reordered. |
| **Errors** | one exception hierarchy rooted at `MarshalError`; every raise carries a registered finding code. Adapters translate foreign failures (subprocess, git, HTTP) into `MarshalError` at the port boundary — foreign exception types never escape an adapter. |
| **Logging vs journal** | the journal is the record and is structured; human logging is diagnostic only and never the source of a decision or a downstream fact. |
| **Config** | project policy is TOML, read with the stdlib parser and written with a comment-preserving writer; invocation flags are the last layer (AD-16). Env vars configure *nothing* except `BMAD_ACTIVE_PROJECT` passthrough. |
| **Paths** | absolute internally, repo-relative in persisted records so a record stays valid across checkouts; forward slashes in all serialized forms. |
| **Tests** | `tests/unit` (pure core), `tests/contract` (port contracts + harness observable surface, NFR-9), `tests/meta` (architecture invariants: AD-3 seam, AD-4 purity, AD-7 exit-code ownership, AD-15 code registry), `tests/integration` (real worktrees, marked slow). `contract` deliberately departs from the sibling's `conformance` naming — it holds port and upstream-surface contracts, not product conformance fixtures. |
| **Exit codes** | owned solely by `core/verdict.py` (AD-7); `0` clean, non-zero per lattice, `130` on interrupt. |

---

## Stack

Seed — verified against this repository's own environment and package metadata on 2026-07-25; the code owns this once it exists.

| Name | Version | Note |
| --- | --- | --- |
| Python | `>=3.12` | matches the sibling `pyforge-warden` floor. Note the other sibling `pyforge-atlas` requires `>=3.14`, and the `local-recipes` / `pyforge-*` pixi envs run `python 3.14.*` |
| hatchling | `>=1.30` | build backend, matching the harness's own build-system floor. The sibling packages declare `hatchling` unversioned; the repo's pixi envs use `>=1.31.0` (current release) |
| bmad-loop | `>=0.11.0,<0.14` | **run dependency, never vendored** (AD-2, AD-3). *(Range widened 2026-09-26 and again 2026-12-06 — see § Currency reconciliation — 2026-09-26 and § Currency reconciliation — 2026-12-06.)* Verified: MIT, `noarch: python`, entry point `bmad-loop`, packaged in this repo at `recipes/bmad-loop/`. *(Row re-verified 2026-08-26 — the seed read `>=0.9.0,<0.10` against 0.9.0 (2026-07-21) and predicted the one-minor window would need bumping; it did, twice. The shipped `pyproject.toml` pins `>=0.11.0,<0.12` and `marshal --version` resolves 0.11.1. Epic 25 / `spec-bmad-611-era-alignment` carried the 0.10/0.11 era into policy render, status parsing, and installed-package vocabulary pin tests — see AD-78.)* |
| PyYAML | `>=6.0` | sprint feeds and BMAD artifacts. The **only** unconditional upstream harness dependency |
| tomlkit | `>=0.13,!=0.13.3,<1` | comment-preserving policy writes. Upstream carries it in the optional `[tui]` extra, not core; it is present in-environment only because this repo's recipe flattens extras for `noarch`. The `<0.13.3` cap that once matched dagster-dg-core's was lifted on 2026-12-04 (steward Story 162.1); the estate resolves 0.15.x |
| psutil | `>=7.2.2` | supervisor process liveness. **Not** an upstream harness core dep on linux/osx (upstream marks it `sys_platform == 'win32'` plus a `non-linux` extra); unconditional here only via the same recipe flattening. Treat as new resolution surface on the stated install targets |
| jsonschema | `>=4.25` | envelope and journal schema validation. Genuinely new resolution surface: not a harness dep, absent from the root `pixi.toml`. The sibling `pyforge-warden` declares it unversioned, so there is no sibling floor to match; floor chosen against the current release |
| markdown-it-py | `>=4.2,<5` | *(added 2026-12-24, marshal Story 142.5)* the land gate finds a result file's `## Review` section with it, so a heading or a verdict in a code block or a comment does not count. Sole import site `core/dispatch_harness_done.py`. MIT, `noarch: python`; the estate already resolved it before marshal asked for it |
| tmux | `>=3.7b` | required by the harness's default multiplexer backend; not a direct Marshal dependency. Matches this repo's own pin. The harness declares no floor — it only reports the detected version |
| git | `>=2.35` | worktree operations `[ASSUMPTION: floor not independently verified; linked worktrees have existed since git 2.5, so any modern git suffices]` |
| import-linter | `>=2.13` | enforces the AD-3 seam and AD-4 purity contracts in CI. Available on conda-forge; **not yet in `pixi.toml`** — provisioning it is part of Epic 1 |

**Dependency policy.** Marshal's own direct dependencies stay within this set. Of the five Python entries, only **PyYAML** is an unconditional upstream harness dependency; `tomlkit` and `psutil` are upstream *optional extras* that resolve in-environment only because this repo's `recipes/bmad-loop/recipe.yaml` flattens them into unconditional `noarch` run deps — a local packaging decision that recipe itself marks provisional. `jsonschema` is entirely new surface. Marshal therefore adds a small but real resolution surface, and **must declare PyYAML, tomlkit, psutil and jsonschema as its own direct dependencies rather than inheriting them**. New dependencies require conda-forge availability and a stated reason — a deliberate posture given a documented 2026 supply-chain compromise of a popular gateway package. Only the harness carries an upper bound (AD-3 declares the supported range; FR-57 enforces it at runtime).

**As-built delta (2026-08-26).** The shipped `pyproject.toml` carries three direct dependencies the seed table predates, each entering through a decision recorded in this document or Part IV: **`pyforge-core`** (the shared floor, AD-66 — verdict lattice, atomic write, report envelope, landing evidence, hooks), **`copier >=9.17,<10`** (the seed engine, AD-52/A-04/P-02 — sole import site `seed/engine/copier.py`, proven by meta-test), and **`packaging >=24.0`** (version-range parsing for FR-57's runtime range enforcement). `copier` retains its own upper bound alongside the harness's — both are wrapped engines behind a single seam, and the same bounded-swap argument applies.

**As-built delta (2026-12-24).** The package also declares **`mcp >=2.2.0`**, the official MCP SDK behind `marshal-mcp` (Story 103.1), which neither the table nor the delta above names, and **`markdown-it-py >=4.2,<5`**, which the table now carries. The table's Python row is the seed's floor: the package asks `requires-python >=3.14`.

---

## Structural Seed

### Source tree

```text
src/shared/packages/pyforge-marshal/
  pyproject.toml
  pixi.toml      # member manifest — pixi-build-python conda build + task defs (sibling convention)
  README.md
  src/pyforge/marshal/
    __init__.py
    cli/            # argparse tree, envelope rendering, exit-code emission only
    core/           # PURE — no I/O, no clock, no subprocess
      model.py      #   frozen value types shared by everything
      findings.py   #   the finding-code registry (AD-15)
      verdict.py    #   the lattice + exit-code projection, sole owner (AD-7)
      policy.py     #   layered composition -> EffectivePolicy (AD-10, AD-16)
      gate.py       #   verify aggregation, scope check, doc-only classification
      supervise.py  #   idle/budget/escalation decisions over sample sequences (AD-20)
      journal.py    #   entry model + fold: entries -> run state (AD-5)
      identity.py   #   story-key normalize/render, merge-subject render/parse (AD-23, AD-24)
      status.py     #   fleet-state derivation + ledger-vs-git reconciliation (AD-33)
      conformance.py#   adapter matrix model (AD-31 states, AD-37 location)
      egress.py     #   the single redacting serializer every egress port routes through (AD-34)
    ports/          # Protocol definitions only, no implementations
                    # each port declares egress: true|false; egress ports take Redacted payloads
    adapters/       # the only impure code; one adapter per port
      harness_bmadloop.py   # THE ONLY harness caller (AD-3)
      vcs_git.py
      process_posix.py
      observer_mux.py
      fs_local.py
      clock_system.py
      notify_file_desktop.py
      forge_gh.py
    supervisor/     # the sidecar entry point (own process, AD-9)
    schemas/        # versioned JSON schemas for envelope, journal, matrix
  tests/{unit,contract,meta,integration}   # `contract` is a deliberate departure from the
                                           # sibling's `conformance` — it holds PORT contracts
                                           # + the harness observable-surface tests (NFR-9),
                                           # not product conformance fixtures

```

### Runtime topology

```mermaid
graph LR
  OP([operator]) -->|marshal factory loop| CLI[marshal CLI]
  CLI -->|detached spawn| SUP[marshal supervisor<br/>separate process]
  CLI -->|via HarnessPort| BL[bmad-loop run]
  BL -->|spawns| MUX[multiplexer session]
  MUX --> AG[agent CLI session]
  SUP -.->|observes: pane, mtime, liveness| MUX
  SUP -.->|observes| BL
  SUP -->|append| JR[(run journal)]
  CLI -->|append| JR
  ST[marshal status] -->|read| JR
  DP[marshal deploy] -->|read| JR
  DP -->|promote| TA[(tracked spec archive)]
  DP -->|via ForgePort| GH[[forge API]]
  AG -->|writes| WT[(loop-home worktree)]
  BL -->|merge| WT
```

The supervisor's **inputs** are observation-only — it never asks the session how it is doing (AD-9). Its writes are the journal **plus one declared, enumerated set of control actions**: nudge (`send-keys`), stop-and-retry (kill and respawn), and defer. *(Corrected 2026-07-30, **F-28**: this read "no channel into the agent session … its sole write is the journal", which FR-12 falsifies — the FR requires the supervisor to nudge, then stop-and-retry, then defer, and epics S-3.5 carries it verbatim. A nudge **is** a write into the session. The property that matters, and that AD-9 actually protects, is that no supervisor **decision** is informed by session self-report; the control set is closed and enumerated, not absent.)*

### Operational envelope

- **Deployment.** A conda package and a wheel; no service, no daemon beyond the per-run supervisor, no control plane, no network listener. Installation targets linux-64 and osx-arm64 (NFR-13); Windows is WSL-first — the harness's 0.9.0 native ConPTY backend is experimental and is not a supported Marshal target at seed.
- **Environments.** One machine, N loop homes. There is no staging or production distinction — the loop home *is* the environment, and its isolation (AD-11) is the boundary.
- **State on disk.** Journals and gate records live under the loop home's run directory, backed by the canonical Tier-3 store through the home's backlink, so they survive worktree teardown (NFR-8). The tracked spec archive and the conformance matrix live in tracked planning artifacts.
- **Failure domain.** A supervisor crash degrades to an unsupervised run (journaled, reported by `status`), never to a corrupted one. A Marshal crash mid-command leaves a lone `intent` entry (AD-6), which is a reported condition requiring human verification, never an automatic retry.
- **Network.** Outbound only, and only for forge operations; everything else is local (NFR-2). Marshal opens no port.
- **Concurrency.** N supervisors and N harness runs coexist; they share nothing except the canonical Tier-3 store, and each writes only its own run directory within it. Live evidence: **nine** loop homes provisioned concurrently (verified 2026-07-30; the figure read "seven" when authored and was **four** at review time — F-32).

---

## Capability → Architecture Map

| Capability / FR group | Lives in | Governed by |
| --- | --- | --- |
| Loop homes & isolation (FR-1..FR-8) | `cli/init`, `adapters/vcs_git`, `adapters/fs_local` | AD-11, AD-21, AD-15 |
| Run supervision (FR-9..FR-18) | `supervisor/`, `core/supervise`, `core/journal`, `adapters/{process_posix,observer_mux,notify_*}` | AD-9, AD-20, AD-5, AD-6, AD-22 |
| Gates & verification (FR-19..FR-27) | `core/gate`, `core/verdict`, `cli/gate` | AD-4, AD-7, AD-8, AD-17 |
| Landing & paper trail (FR-28..FR-35) | `cli/deploy`, `core/identity`, `adapters/{vcs_git,forge_gh}` | AD-13, AD-24, AD-6, AD-12 |
| PR lifecycle — landing rules as policy (FR-59, FR-60 · CAP-9, added 2026-08-01) | `cli/land`, `core/landing`, `core/policy`, `adapters/forge_gh` | AD-40, AD-42, AD-8, AD-6 |
| Tool-surface rendering (Q-11 resolution, post-MVP) | `cli/init` seed step, `core/policy` | AD-43, AD-37 |
| Inter-station verdict reads (doctrine, pre-`one-front-door`) | `core/verdict` readers (future) | AD-41, AD-31, AD-33 |
| Fleet visibility (FR-36..FR-40) | `core/status`, `core/journal`, `cli/status` | AD-5, AD-14, AD-12 |
| Adapter portability (FR-41..FR-48) | `core/conformance`, `cli/adapters`, `adapters/harness_bmadloop` | AD-19, AD-12, AD-3 |
| Policy composition (FR-49..FR-54) | `core/policy`, `cli/config` | AD-10, AD-16, AD-3 |
| Packaging & distribution (FR-55..FR-58) | `pyproject.toml` + member `pixi.toml` (pixi-build-python wrapping the hatchling wheel — the sibling path; neither sibling ships through `recipes/`) | AD-2, AD-3 |
| Never-false-green (NFR-3) | `core/verdict`, `core/gate` | AD-7, AD-8, AD-26, AD-27, AD-31 |
| Supervisor independence (NFR-4, NFR-5) | `supervisor/`, `core/supervise` | AD-9, AD-20, AD-32 |
| Secret hygiene (NFR-11) | `core/egress` + every declared egress port | AD-34 (subsumes AD-18) |
| Harness contract tests (NFR-9) | `tests/contract` | AD-3 |
| Run identity & journal integrity (FR-18, NFR-8) | `core/journal`, journal writer | AD-25, AD-28, AD-30 |
| Truth partitioning (FR-33, FR-39) | `core/status`, `cli/deploy` | AD-33, AD-12 |

---

## Deferred

- **ACP as the adapter contract.** The harness owns driving; adapting Marshal to speak ACP directly would cross AD-2 and AD-3. Deferred behind PRD Q-6's trigger. AD-3's single seam is precisely what keeps this a bounded change when the trigger fires.
- **Process and network sandboxing.** A worktree isolates the filesystem and branch, not the process or network. Ownership sits with the provisioning station, not here. Marshal's `ProcessPort` is shaped so a sandboxing adapter can be substituted without touching `core`.
- **PR lifecycle beyond open/update** (CI watching, auto-merge). `ForgePort` is deliberately minimal so this can grow without reshaping `deploy`.
- **Fleet-level resource budgeting** across concurrent runs. Per-run ceilings are decided (AD-20); a cross-run arbiter would need shared mutable state, which nothing in this spine currently has, and would be the first thing to break AD-11's write boundary. It gets its own decision when it arrives.
- **OpenTelemetry `gen_ai.*` emission.** Deferred on evidence (conventions moved repositories in June 2026 and remain Development-stability with live attribute renames). The journal carries equivalent information in a self-owned format; an exporter is an adapter, not a core change.
- **Windows-native operation.** *Not* blocked upstream: harness 0.9.0 — the pinned version — already ships an experimental native-Windows ConPTY multiplexer backend, auto-selected when its prerequisites are present and selectable via a policy key. Deferred here on **maturity, not availability**. Nothing in this spine assumes POSIX outside `adapters/process_posix` and `adapters/observer_mux`, which is where a Windows adapter would land.
- **Persistence backend for journals.** Line-delimited JSON files under the run directory is the seed decision. If fleet queries outgrow it, the read side is already isolated behind `core/journal`'s fold.
- **Multi-machine / multi-operator operation.** Out of scope entirely; the spine assumes one machine and one operator, and AD-11's write boundary encodes that assumption.
- **Story difficulty declaration source** (PRD Q-8) — whether difficulty lives in story-spec frontmatter or the epics document. `core/policy` reads it through one accessor so the source can be settled during Epic 1 without reshaping tiering.
- **Conformance smoke story content** (PRD Q-9) — the artifact, not the mechanism. `core/conformance` fixes the result shape; the story's content is settled when it is authored.


---

## Part II — The seed installer (`marshal seed`)

**Integrated 2026-08-08.** This was a satellite — *"Satellite: Genesis Installer
Architecture"* — from its 2026-08-02 consolidation until now. It is no longer a separate
sub-product: its decisions are Marshal's own, its requirements cite Marshal's own FR
sequence, and the name `genesis` is retired. *(Naming re-issued 2026-08-10, correct-course:
every BINDING name is the marshal-seed form — package `pyforge.marshal.seed` inside the
existing `pyforge-marshal` member, CLI `marshal seed <verb>`, state `.marshal/seed-state.yml`,
templates as package data. Narrative prose in this Part may still call the capability
"Genesis", its satellite-era name; that word binds nothing.)* The original standalone document remains at
`archive/_bmad-output/projects/pyforge-marshal/planning-artifacts/architecture/architecture-genesis-installer-2026-07-25/architecture.md`.

**Namespaces, after integration.** `AD-01`..`AD-15` were already renumbered `AD-51`..`AD-65`
in the 2026-08-02 pass, continuing this document's own sequence past `AD-50` — unchanged
today. Completed 2026-08-08: the requirement citations below, which were still the
satellite's bare-digit `FR1`..`FR62`, now read **`FR-66`..`FR-127`** (61 references
rewritten), and the open questions each `AD-5x` resolves, formerly `OQ-1`..`OQ-9`, now read
**`Q-17`..`Q-25`** (22 references) — continuing this document's own `Q-1`..`Q-16` rather than
sitting beside it as a second sequence. The remaining local namespaces — `A-01`..`A-05`
(architectural style), `L-01`..`L-10` (locked decisions), `P-01`..`P-12` (patterns) — collide
with no prefix this document uses and are left exactly as authored.

**Two decisions this section previously deferred are now made** — see AD-51 and AD-54 below.
Both were flagged in `spec-pyforge-marshal` as `⚠ CONTRADICTION … not resolved here` and are
resolved as of 2026-08-08.

**Verb surface.** Every command here is `marshal seed <verb>`. `marshal init` (loop home, by
slug) and `marshal check` (detector registry, this repo) are different, shipped commands and
are not touched.

| genesis-installer original | renumbered here |
|---|---|
| `AD-01` | `AD-51` |
| `AD-02` | `AD-52` |
| `AD-03` | `AD-53` |
| `AD-04` | `AD-54` |
| `AD-05` | `AD-55` |
| `AD-06` | `AD-56` |
| `AD-07` | `AD-57` |
| `AD-08` | `AD-58` |
| `AD-09` | `AD-59` |
| `AD-10` | `AD-60` |
| `AD-11` | `AD-61` |
| `AD-12` | `AD-62` |
| `AD-13` | `AD-63` |
| `AD-14` | `AD-64` |
| `AD-15` | `AD-65` |

**Original frontmatter** (`architecture/architecture-genesis-installer-2026-07-25/architecture.md`):

```yaml
title: "Architecture Decision Document — pyforge-genesis (Genesis)"
status: "final"
created: "2026-07-25"
updated: "2026-07-25"
project_slug: "pyforge-genesis"
altitude: "product / initiative"
inputs:
  - "planning-artifacts/prd.md (FR-66–FR-127, NFR-R/A/P/C/S/M/O, Q-17..Q-25)"
  - "planning-artifacts/product-brief-pyforge-genesis.md"
  - "planning-artifacts/research/domain-research-scaffolder-landscape.md"
  - "planning-artifacts/research/technical-research-installer-implementation.md"
  - "{project-root}/src/shared/packages/pyforge-warden/{pyproject,pixi}.toml (packaging exemplar)"
  - "{project-root}/scripts/bmad_drift_check.py (detector reuse assessment)"
  - "{project-root}/pixi.toml (workspace root)"
```

**Part II body — the seed installer (integrated; formerly the pyforge-genesis satellite — binding names re-issued 2026-08-10 to the marshal-seed form)**

### 1. Context

#### Product in one paragraph

Genesis installs this repo's operating model into other repositories and keeps it
current. Four verbs — `init` (greenfield), `adopt` (brownfield), `check` (conformance,
CI-shaped), `update` (take a later model version). The model is declared as **data** (a
manifest), materialized by **Copier** (wrapped through its public API only), and kept
correct by two engines Copier does not have: a **managed-region** engine that replaces
marker-delimited spans inside repo-owned files, and a **conformance** engine that
classifies and reports drift. Distribution *(re-issued 2026-08-10, correct-course — operator decision: the seed installer
lives INSIDE `pyforge-marshal`)*: the `pyforge.marshal.seed` subpackage of the existing
`pyforge-marshal` workspace member; CLI surface `marshal seed <verb>` on the shipped
argparse tree (AD-70); no separate package, no second binary.

#### Locked technical decisions (carried from brief + PRD — do not re-discover)

| # | Decision | Source |
|---|---|---|
| L-01 | Wrap **Copier `>=9.17,<10`** as a conda run-dependency; public `run_copy`/`run_update`/`run_recopy` only — implements Spec Constraint "Copier is a dependency, not a framework" with A-04, for CAP-14, CAP-15 and CAP-12 | brief § Technical Approach; FR-120 (← MARSHL-CAP-14, MARSHL-CAP-15 since 2026-10-26), NFR-C2 |
| L-02 | Model templates ship **in-package**; `--template` overrides | FR-118, FR-119, NFR-A1 |
| L-03 | Five artifact classes: `referenced`, `copied-managed`, `copied-seeded`, `generated-derived`, `hybrid-managed-region` | PRD § Extraction Manifest; FR-67 |
| L-04 | **Two version numbers** — CLI semver and model semver — both in state | FR-70, FR-102, FR-125 |
| L-05 | Managed regions are replaced by **pure span substitution**, never three-way merge | FR-109, NFR-R3 |
| L-06 | `adopt` and `update` are **dry-run by default**, two-phase (plan → apply) | FR-79, FR-94 |
| L-07 | **Never-write path set** enforced at the lowest write primitive | FR-71, FR-100, NFR-R4 |
| L-08 | pixi workspace member cloning `pyforge-warden`'s shape; lean env, `no-default-feature = true` | brief § Technical Approach; NFR-C4 |
| L-09 | Python `>=3.12` | NFR-C1 |
| L-10 | Genesis **installs** the multi-project machinery; **Marshal operates it**. Marshal owns the source of `bmad-switch` / `bmad-loop-worktree`; Genesis owns delivery and never forks them | PRD § Boundaries |

#### Environment state (what already exists in this repo)

- Root `pixi.toml`: `preview = ["pixi-build"]`, `requires-pixi = ">=0.72.2"`, no
  `[workspace] members` key (members are path dependencies — settled, do not relitigate).
- Two existing pyforge workspace members (`pyforge-warden`, `pyforge-atlas`) with lean
  `no-default-feature` environments; both use `packages = ["src/pyforge"]`.
- `copier` v9.17.0 is on conda-forge (`noarch: python`, MIT) — consumed, not authored.
- `typer >=0.27.0`, `rich >=14.3.4`, `jinja2 >=3.1.6`, `jsonschema`, `pyyaml` all already
  pinned in the workspace.
- `scripts/bmad_drift_check.py` (662 lines) exists but is ~85% `local-recipes`-specific
  probes (`skill_version`, `mcp_tool_count`, `phase_count`, `recipe_split`, `gotcha_max`).
  Only `Finding`/severity, `check_coverage`, `check_tier_alignment`, `check_archive_hygiene`
  generalize. See AD-54.

---

### 2. Architectural Style & Top-Level Decisions

#### A-01 — Pipeline architecture: `resolve → detect → plan → apply`

Every mutating verb is the same four-stage pipeline over a different input. This is the
single most important structural invariant: it forces dry-run, idempotence, and the
plan artifact to be properties of the *architecture* rather than features bolted onto
each verb.

```mermaid
flowchart LR
  M[Manifest<br/>in-package data] --> R[resolve]
  T[Target repo] --> R
  S[State file] --> R
  R --> D[detect<br/>classify each artifact]
  D --> P[plan<br/>Action list, no writes]
  P -->|--apply / --run| A[apply<br/>guarded writes]
  P -->|default| O[emit plan, exit 0]
  A --> W[write state]
```

| Verb | resolve | detect | plan | apply |
|---|---|---|---|---|
| `init` | manifest + slug + agents | trivial (empty target) | full create list | yes |
| `adopt` | manifest + repo + state | full classification | create/insert/skip list | on `--apply` |
| `check` | manifest + repo + state | full classification | findings list | **never** |
| `update` | manifest + repo + state + migrations | classification + version delta | migration + rewrite list | on `--run` |

`check` is `adopt`'s detect+plan stages with writes structurally unreachable — not a
separate implementation. That is why FR-88 (check never writes) is cheap to guarantee.

#### A-02 — Manifest as data, engine as mechanism

The model is a declarative manifest; the engine knows only the five classes. Adding a
model artifact must never require editing engine code (NFR-M1). The engine has no
knowledge of `AGENTS.md`, `bmad-switch`, or tiers — only of classes, paths, regions, and
anchors.

#### A-03 — Layered, with a hard write boundary at the bottom

```mermaid
flowchart TD
  CLI[cli — argument parsing, output rendering] --> ORCH[orchestrator — the four verbs]
  ORCH --> DET[detect]
  ORCH --> PLAN[plan]
  ORCH --> APPLY[apply]
  DET --> MAN[manifest]
  DET --> STATE[state]
  DET --> REGION[regions]
  APPLY --> COPIER[engine/copier — the only Copier import site]
  APPLY --> REGION
  APPLY --> STATE
  COPIER --> FS[fs — THE ONLY WRITE PRIMITIVE]
  REGION --> FS
  STATE --> FS
  FS -.->|guard| GUARD[never-write guard]
```

**Every byte written to the target repo passes through `pyforge.marshal.seed.fs`.** The
never-write guard lives there, not at call sites, so no future code path can bypass it
(NFR-R4). This is the invariant that makes SC-08 provable rather than aspirational.

#### A-04 — Copier is a dependency, not a framework

*Implements Spec Constraint **"Copier is a dependency, not a framework"** for CAP-14 (`seed init`), CAP-15 (`seed update`) and CAP-12 (`seed adopt`, which renders whole-file classes through `engine.materialize`); since 2026-10-26 FR-101, FR-120 and FR-121 cite those capabilities and this decision carries the Constraint (CHAIN-STANDARD §12).* Exactly one module (`engine/copier.py`) imports `copier`. Everything above it speaks a
Genesis-internal `MaterializeRequest` type. Consequences: Copier can be swapped or
version-bumped behind one seam; the public-API-only rule (FR-120) is enforceable by a
single import-site test; and Copier's absence in a degraded environment fails in one
place with one message.

#### A-05 — Two clocks: CLI version and model version

*Implements Spec Constraint **"Two clocks"** for CAP-297 (`seed version` reports both clocks; minted from this Constraint on 2026-10-26) and CAP-17 (the state file records both versions); since 2026-10-26 FR-125 cites those capabilities and this decision carries the Constraint.* `seed_model_version` moves with releases; `model_version` moves with the operating model.
Migrations are keyed to `model_version` only. A repo can be current on the model and
behind on the CLI, or vice versa, and both states are legible (FR-92, FR-125).

---

### 3. Pattern Decisions (conflict-prevention rules)

These bind independently-built stories. Violations are bugs, and each has a test.

| # | Rule | Prevents |
|---|---|---|
| **P-01** | All target-repo writes go through `fs.write()` / `fs.replace_span()` / `fs.remove()`. No module calls `open(..., "w")`, `Path.write_text`, `shutil`, or `os.remove` on a target path. | never-write-guard bypass |
| **P-02** | Only `engine/copier.py` imports `copier`. | engine lock-in; API-surface creep |
| **P-03** | Detect is **pure**: given (manifest, repo tree, state) it returns a classification with no I/O side effects and no writes. | untestable detect; accidental writes in `check` |
| **P-04** | `Plan` is a serializable dataclass. Apply consumes only a `Plan` — never re-derives state. | plan/apply divergence; unreviewable applies |
| **P-05** | Every `Action` in a `Plan` names its artifact id, class, current state, target state, and rationale. | opaque plans |
| **P-06** | Managed-region substitution never parses markdown semantically — it is byte-span replacement between markers. | merge corruption (NFR-R3) |
| **P-07** | Hash guards are checked in **detect**, never in apply. Apply trusts the plan. | TOCTOU; double-checking drift |
| **P-08** | State is written **last**, after all file writes succeed, in one atomic replace. | state/repo desync (the `bmad-switch` marker lesson, applied) |
| **P-09** | No network I/O anywhere in the package except behind an explicit `--template <url>`. | air-gap violation (NFR-A1) |
| **P-10** | Every finding type is a member of one enum with a documented remedy string — implements the Spec Constraint of that name for CAP-13 (typed, stable findings, documented exits); since 2026-10-26 FR-126 cites CAP-13 and this pattern carries the Constraint. | ad-hoc error strings; undocumented failures |
| **P-11** | Manifest entries are addressed by stable **artifact id**, never by path (paths are per-repo). | manifest churn breaking state |
| **P-12** | Migrations are pure functions `(repo, state) -> Plan`; they never write directly. | unreviewable migrations; bypassing the guard |

---

### 4. Project Structure

#### Directory layout

```
src/shared/packages/pyforge-marshal/          # EXISTING member — SEED OVERLAY ONLY shown below
# (the member's shipped core/ adapters/ ports/ schemas/ supervisor/ cli/ and tests/contract/
#  trees are omitted here — this diagram adds only what the seed stories create)
├── src/pyforge/marshal/cli/seed.py     # the `seed` noun group on the shipped argparse tree (AD-70, AD-51-as-amended)
├── src/pyforge/marshal/seed/
│   ├── __init__.py
│   ├── errors.py                   # exit-code taxonomy (FR-126)
│   ├── fs.py                       # THE write primitive + never-write guard
│   ├── model/
│   │   ├── manifest.py             # load + validate the manifest
│   │   ├── artifact.py             # Artifact, ArtifactClass
│   │   └── version.py              # model semver, ranges
│   ├── state/
│   │   ├── schema.json             # JSON Schema for .marshal/seed-state.yml
│   │   └── store.py                # read/validate/write (atomic)
│   ├── regions/
│   │   ├── markers.py              # per-format marker registry (FR-110)
│   │   ├── parse.py                # find spans; reject nesting (FR-113)
│   │   └── apply.py                # span substitution (FR-109)
│   ├── detect/
│   │   ├── inventory.py            # walk repo, classify artifacts (FR-80)
│   │   ├── hashes.py               # managed content hashing (FR-106)
│   │   └── findings.py             # Finding + severity + remedy (FR-90, P-10)
│   ├── plan/
│   │   ├── types.py                # Plan, Action (serializable) (FR-82, P-04)
│   │   └── build.py                # detect result -> Plan
│   ├── apply/
│   │   └── run.py                  # Plan -> guarded writes
│   ├── engine/
│   │   └── copier.py               # THE ONLY copier import (P-02)
│   ├── derive/
│   │   ├── adapters.py             # agent-adapter fan-out (FR-114–FR-117)
│   │   └── projects_index.py       # PROJECTS.md rows (FR: generated-derived)
│   ├── migrate/
│   │   ├── registry.py             # ordered, applied-once (FR-96)
│   │   └── m_*.py                  # one module per model-version step
│   ├── verbs/
│   │   ├── init.py  adopt.py  check.py  update.py  explain.py  version.py
│   └── templates/                  # in-package model templates (L-02)
│       ├── manifest.yaml           # THE MODEL, as data (AD-55)
│       └── files/…
└── tests/
    ├── unit/                       # regions, manifest, state, findings
    ├── integration/                # init/adopt/check/update on temp repos
    ├── oracle/                     # test_local_recipes_empty_plan.py (SC-02)
    └── meta/                       # P-01/P-02 import-site guards, version-range sync
```

#### Module dependency rules

- `cli` → `verbs` → (`detect`, `plan`, `apply`, `migrate`) → (`model`, `state`, `regions`,
  `engine`, `derive`) → `fs`.
- No upward imports. `fs` imports nothing from the package except `errors`.
- `detect` may not import `apply` or `engine`.
- `templates/` is data, never imported as code.

---

### 5. Key Architectural Decisions

Each resolves a PRD open question or fixes a non-obvious invariant.

#### AD-51 — CLI: **argparse, one tree, one binary** (resolves Q-17) — *amended 2026-08-08*

**Binds:** every CLI surface. **Prevents:** two verbs rendering plans differently; hand-rolled
table/diff formatting; **two parsing frameworks inside one binary.**
**Rule:** the seed verbs render through the **same argparse tree** every shipped Marshal
command already uses. No module outside `cli/` performs presentation, so `--json` output and
library use stay presentation-free — the constraint this AD always carried, and the part that
actually mattered.

**Superseded rule (2026-08-02 → 2026-08-08):** *"`cli.py` uses typer for parsing and rich for
rendering; no other module imports rich or typer… Warden's argparse minimalism is not adopted:
Genesis's value is a reviewable plan, and plan rendering is the product's main human surface."*

**Why it changed.** The installer's verbs fold into the `marshal` binary (2026-07-31 operator
decision), so one framework must win, and `spec-pyforge-marshal` flagged the collision as an
unresolved contradiction. Decided on measurement, 2026-08-08: the shipped tree has **14
argparse subparsers** (`config init homes preflight teardown gate factory deploy land retire
status check adapters upstream`) across ~34.2k LOC and 50 done stories, and **zero occurrences
of `typer` anywhere under `src/`**. The superseded rule proposed migrating a shipped 50-story
CLI to suit 36 unbuilt ones. Its own stated rationale — plan rendering as the main human
surface — is a *rendering* requirement, not a framework one, and is already met: human output
is a pure projection of the machine-readable envelope (NFR-12), which is a stronger guarantee
than `rich` would give. `rich` is not adopted; the plan renderer is an envelope projection.

#### AD-52 — State: **one Genesis-owned file at `.marshal/seed-state.yml`** (resolves Q-18)

**Binds:** all state access. **Prevents:** state/answers divergence; hand-edited state.
**Rule:** Genesis owns `.marshal/seed-state.yml` (git-tracked, FR-107, schema-validated, FR-104).
Copier's answers file is configured by the in-package template to live at
`.marshal/.copier-answers.yml` and is **treated as opaque and tool-owned** — Genesis reads it
never and writes it only via Copier (FR-105). Answers are re-supplied programmatically from
Genesis state on every Copier call (`data=`), so Genesis state is the single source of truth
and the answers file is a Copier implementation detail. If the answers-file relocation proves
unsupported (assumption 5), it stays at the repo root and the rule is otherwise unchanged.

#### AD-53 — Marker syntax and the format registry (resolves Q-19)

**Binds:** every hybrid artifact. **Prevents:** per-file ad-hoc markers; unparseable regions.
**Rule:** One canonical marker grammar, rendered per comment syntax:

```
<open> marshal-seed:begin region=<name> model-version=<semver> sha=<8-hex> <close>
<open> marshal-seed:end region=<name> <close>
```

Registry v1 covers three comment styles — `html` (`<!-- … -->`) for `.md`; `hash` (`# …`)
for `.gitignore`, `.toml`, `.yml`, `.yaml`, shell; `slashstar` (`/* … */`) reserved,
unused in V1. Format is chosen by file extension, declared per artifact in the manifest,
never sniffed. Nested or overlapping regions are a hard error (FR-113). `sha` covers the
region **body only**, so the marker line itself is not self-referential.

#### AD-54 — `marshal seed check` **re-implements** the generic subset; does not extract or vendor `bmad_drift_check.py` (resolves Q-20) — *verb settled 2026-08-08*

> **Verb collision closed.** This AD and Marshal's shipped `marshal check` (FR-65/AD-50) were
> flagged as contradictory because both were about to be spelled `check` in one binary. They
> are not the same verb and never needed reconciling: `marshal check` asks *"does **this** repo
> pass its own detector registry?"* and routes to `scripts/detectors.py`; this one asks *"does
> an **installed, external** repo still conform to the model it adopted?"* and re-implements a
> generic subset. The installer's lives under the `seed` group, so both keep their meaning and
> neither is renamed. The rule below is unchanged in substance.

**Binds:** the detect/findings layer. **Prevents:** coupling `local-recipes` to a Genesis
release; importing 662 lines of repo-specific probes.
**Rule:** Genesis implements its own `detect/findings.py`, **borrowing the proven design**
(the `Finding(severity, type, path, message)` shape; the HARD / DRIFT / INFO severity ladder;
the coverage check that HARD-fails any unclassified artifact; `--json` and integrity-only
modes). It does **not** import, vendor, or extract the script. Rationale from a live read:
roughly 85% of that file (`skill_version`, `schema_version`, `mcp_tool_count`, `phase_count`,
`phase_ids`, `gotcha_max`, `recipe_split`, spec-status, baseline fingerprinting) is
`local-recipes` factory-specific and meaningless in another repo; only `Finding`,
`check_coverage`, `check_tier_alignment`, and `check_archive_hygiene` generalize. The two
detectors coexist: `bmad-drift-check` stays the factory's own detector; `marshal seed check` is
the model's. **Convergence is a V1.x question, not a V1 dependency** — this removes
assumption 3 from the critical path.

#### AD-55 — Manifest is **one YAML file** with per-entry class (resolves Q-21)

**Binds:** the model declaration. **Prevents:** class-file drift; partial coverage.
**Rule:** `templates/manifest.yaml`, one document, entries keyed by stable **artifact id**
(P-11). Each entry: `id`, `class`, `path` (jinja-templated on slug), `format` (for hybrid),
`regions[]` with `anchor`, `since` / `until` model-version bounds, `applies_to` (`init` /
`adopt` / both), an optional `required_in` (`loop-home`: the artifact is owed only in a provisioned
loop home, never on a primary checkout; absent: every checked repository — *amended in place
2026-09-28, operator ruling, FR-225 / MARSHL-CAP-279; `bmad-loop-policy` carries it*), and `rationale`
(surfaced by `marshal seed explain`, FR-127). One file keeps
coverage (FR-69) a single-pass check and makes the manifest reviewable as a diff — which
matters, because **the manifest is the product's actual contract**.

#### AD-56 — Anchor semantics: declared anchor, append fallback, never mid-file guessing (resolves Q-22)

**Binds:** region insertion into pre-existing files. **Prevents:** corrupting an unfamiliar
`CLAUDE.md`.
**Rule:** Each hybrid region declares an ordered `anchor` list of literal line-prefix
matchers (e.g. `["## The tiers", "# CLAUDE.md", "<top>"]`). Insertion goes after the first
match; if none matches, the region is **appended at end of file** with a preceding blank
line. Genesis never infers structure, never inserts inside a fenced code block (spans inside
``` fences are skipped when matching), and always reports the chosen anchor in the plan so
the human reviewing the plan can veto placement.

#### AD-57 — The plan artifact: `.marshal/plan.json`, **gitignored by default** (resolves Q-23)

**Binds:** the plan lifecycle. **Prevents:** stale plans applied against a changed repo;
plan-file churn in git.
**Rule:** Plans are written to `.marshal/plan.json` and gitignored by the model's own
`.gitignore` region. A plan records a `repo_fingerprint` (git HEAD + dirty flag + hashes of
the artifacts it names); `apply` **refuses** a plan whose fingerprint no longer matches
(P-04's teeth). `--plan-out <path>` writes elsewhere for PR review; `--plan <path>` applies a
specific plan file. Nx commits `migrations.json`; Genesis does not, because the plan is
derived and cheap to regenerate while a committed stale plan is a hazard.

#### AD-58 — `marshal seed eject` is **not built in V1, but state must not preclude it** (resolves Q-24)

**Binds:** the state schema. **Prevents:** a lock-in design that cannot be undone later.
**Rule:** State records, for every managed artifact, enough to remove Genesis's claim
cleanly: `id`, `path`, `class`, `body_sha`, and `inserted_region_span` where applicable.
That is sufficient for a future `eject` to strip markers and forget the artifacts without
touching content. No eject verb ships in V1.

#### AD-59 — Legacy conventions: **preserve + record + optional advisory**, never migrate (resolves Q-25)

**Binds:** brownfield detect. **Prevents:** deleting a live legacy tier.
**Rule:** A manifest entry may declare `legacy_of: <artifact-id>`. When detect finds it,
the artifact is classified `present-legacy`, recorded in `state.legacy[]`, and **never
written to**. `check` may emit an **INFO** finding naming the successor (e.g. `docs/specs/`
→ Tier 2), never a HARD or DRIFT. Genesis provides no automated Tier-1→Tier-2 migration in
V1: the legacy content is the team's work product and falls inside the never-write set.

#### AD-60 — Idempotence is defined as **plan-emptiness**, and is the universal test shape

**Binds:** every verb. **Prevents:** subtly non-convergent applies.
**Rule:** A verb is idempotent iff running detect+plan immediately after a successful apply
yields a plan with zero actions. Every integration test asserts this. It also makes SC-02
(the `local-recipes` oracle) and SC-03 (adopt twice) the *same assertion* applied to
different repos — one mechanism, two proofs.

#### AD-61 — The never-write guard is a **path-set matcher inside `fs`**, evaluated per write, with manifest-declared exceptions subtracted at construction

**Binds:** `fs`. **Prevents:** any path bypassing FR-71.
**Rule:** `fs` holds an immutable `NeverWrite` set (loaded from the manifest at
orchestrator construction, then frozen). Every write resolves its path to an absolute,
symlink-resolved form and matches it against the set **before** opening anything. A match
raises `NeverWriteViolation` (a hard error, distinct exit code). A meta-test enumerates the
package's AST for write calls outside `fs` (P-01) so the guard cannot be routed around.
Symlink resolution matters concretely here: `_bmad-output/planning-artifacts` is a symlink
into `projects/<slug>/planning-artifacts`, so an unresolved match would miss it.

**Corrected 2026-08-21 (real defect, found live by Story 10.7's own implementation work):**
the extraction manifest's own `never_write` rationale (`extraction-manifest.md`) always named
specific per-artifact exceptions — `docs/dreams/*.md` *except the one seed at `init`*
(`starter-dream`/`dreams-readme`), `**/planning-artifacts/**` *except the seeded
`_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/specs/README.md` at `init`* (`specs-readme`) — but this rule as originally written carried no
mechanism to express them, so the guard's own set construction must additionally SUBTRACT the
resolved path of every manifest entry whose `class` is `copied-managed`/`copied-seeded` and
whose `applies_to` matches the running verb, before freezing the set — legacy paths (AD-59)
still win over a manifest exception if both apply to the same path. Without this, `marshal
seed init` refuses unconditionally on its very first write (100% reproduction, since neither
exception artifact exists yet in a fresh target), and `marshal seed adopt --apply` refuses
identically against any target repo missing either file. Fix: Story 10.8.

#### AD-62 — Migrations are **plan-producing pure functions**, ordered by model semver

**Binds:** `migrate/`. **Prevents:** migrations writing outside the guard; double-application.
**Rule:** Each migration is `def migrate(repo: RepoView, state: State) -> Plan` registered
with `from_version` / `to_version`. The runner selects the ordered chain from
`state.model_version` to the bundled model version, composes their plans, and hands the
result to the same `apply` path as every other verb (P-12). Applied migrations are appended
to `state.migrations_applied[]` and never re-run. A migration touching a `copied-seeded`
artifact emits an **offer** action which apply skips unless `--include-seeded` is passed
(FR-97).

#### AD-63 — Adapter fan-out renders from **one contract document**, per-agent

**Binds:** `derive/adapters.py`. **Prevents:** four drifting copies of the tier table.
**Rule:** The neutral contract (tiers table, portability contract, Dream-first workflow) is
one jinja-rendered source in `templates/`. Each adapter is `(target_path, format, wrapper
template)`. `CLAUDE.md` and `AGENTS.md` receive it as a **managed region** (FR-117); Cursor,
Gemini, and Copilot files are **whole-file generated-derived** because inspection confirms
they are already nothing but per-tool framing around that same table. Adding a fifth agent is
a manifest entry plus a wrapper template — no engine change (NFR-M1).

#### AD-64 — No new package: the seed installer ships inside `pyforge-marshal` (re-issued 2026-08-10)

**Binds:** packaging stories (S-7.1, S-12.1). **Prevents:** a second binary, a second
workspace member for single-consumer code, and the retired `genesis` name surviving in
packaging metadata.
**Rule:** the seed installer is the `pyforge.marshal.seed` subpackage of the EXISTING
`pyforge-marshal` workspace member — no new member `pixi.toml`, no new `pyproject.toml`, no
new console script (`marshal seed <verb>` renders through the shipped argparse tree per
AD-70/AD-51-as-amended). Model templates ship as `pyforge-marshal` package data
(`pyforge/marshal/seed/templates/`, importlib.resources — realizes FR-118). New
dependencies (`copier`, if S-7.6's spike adopts it) enter `[feature.pyforge-marshal]` in
root `pixi.toml`; any root-`pixi.toml` change fires the repo's two always-on PR gates
(`maintenance` label + regenerated `environment.yaml`) and stales `library-llms-full.md` —
all three are acceptance criteria on the wiring story (S-12.1), not follow-ups. *(The
original AD-64 — a separate `pyforge-genesis` member cloning `pyforge-warden`'s packaging —
is superseded; Part II's preamble had already retired the name while this rule still
mandated it, the contradiction the 2026-08-10 audit flagged.)*

#### AD-65 — Offline by construction, proven by counter

**Binds:** the whole package. **Prevents:** a silent egress regression.
**Rule:** No module imports `requests`, `httpx`, or `urllib.request` (meta-test enforced).
The only network path is Copier's git fetch, reachable only when `--template <url>` is
given. An egress-counter test (warden's established pattern) asserts zero network calls
across `init`, `adopt --dry-run`, `adopt --apply`, and `check`.

---

### 6. Validation — Coverage Matrix

#### FRs covered

| FR | Covered by |
|---|---|
| FR-66–FR-71 | AD-55 (one manifest), A-02, AD-61 (never-write set), P-11 |
| FR-72–FR-78 | `verbs/init.py` on the A-01 pipeline; AD-55 `applies_to`; AD-64 |
| FR-79–FR-87 | A-01 (dry-run default, plan artifact), AD-57, AD-59, AD-60, P-03, P-07 |
| FR-88–FR-93 | A-01 (`check` = detect+plan, writes unreachable), AD-54, P-10 |
| FR-94–FR-101 | AD-62, AD-61, A-05, P-12; FR-101 → `engine/copier.py` `run_recopy` |
| FR-102–FR-107 | AD-52, AD-58, `state/schema.json`, P-08 |
| FR-108–FR-113 | AD-53, AD-56, P-06, `regions/` |
| FR-114–FR-117 | AD-63 |
| FR-118–FR-122 | L-02, A-04, P-02, AD-64 |
| FR-123–FR-127 | AD-51 (`--json`/`--quiet` presentation-free), `errors.py` exit taxonomy, AD-55 `rationale` → `explain` |

#### NFRs covered

| NFR | Covered by |
|---|---|
| NFR-R1 (no partial state) | P-08 (state written last, atomically); AD-57 fingerprint refusal |
| NFR-R2 (git is undo) | clean-worktree precondition in `verbs/`; FR-85 |
| NFR-R3 (no conflict markers) | P-06, AD-53 — span substitution cannot produce them |
| NFR-R4 (guard at primitive) | AD-61, P-01 + AST meta-test |
| NFR-A1/A2 (air-gap) | AD-65, P-09, L-02 |
| NFR-P1/P2/P3 | P-03 (pure detect ⇒ single tree walk, cacheable); no network |
| NFR-C1–C4 | AD-64, L-09; `packages = ["src/pyforge"]` namespace share |
| NFR-S1 (no untrusted exec) | `--unsafe` gate at `engine/copier.py`, the single import site |
| NFR-S2 (no credentials) | AD-65 (no network stack to authenticate to) |
| NFR-S3 (template path validation) | AD-61 — templates write through `fs` like everything else |
| NFR-M1 (manifest is truth) | A-02, AD-55, AD-63 |
| NFR-M2 (oracle in CI) | AD-60 — SC-02 and SC-03 are one assertion shape |
| NFR-M3 (remedy per finding) | P-10 |
| NFR-O1 (machine-readable) | AD-51 (presentation isolated), AD-57 (`plan.json`) |

#### Pattern coverage

P-01/P-02 have AST meta-tests. P-03/P-04/P-07/P-08/P-12 are enforced by type signatures
(pure functions returning `Plan`; apply accepting only `Plan`). P-05/P-11 are schema-enforced.
P-06/P-10 are unit-tested. P-09 is covered by AD-65's egress counter.

---

### 7. Architecture Phase Outputs

#### Component summary (for story breakdown)

| Component | Risk | Notes |
|---|---|---|
| `regions/` (markers, parse, apply) | **highest** | the one genuinely bespoke algorithm; build first, test hardest |
| `fs` + never-write guard | high | small but load-bearing; everything else assumes it |
| `model/manifest.py` + `templates/manifest.yaml` | high | the manifest *is* the product's contract |
| `detect/` | medium | pure; heavily unit-testable |
| `plan/` + `apply/` | medium | mostly plumbing once detect and fs exist |
| `engine/copier.py` | medium | thin; risk is Copier API assumptions (spike it) |
| `state/` | low | schema + atomic write |
| `derive/adapters.py` | low | jinja rendering |
| `migrate/` | medium | needs one real migration to prove the chain (SC-07) |
| `verbs/` + `cli.py` | low | composition |
| packaging | low | clone warden |

#### Build order (dependency-forced)

1. `fs` + guard → 2. `model` + manifest → 3. `regions` → 4. `detect` →
5. `plan` → 6. `engine/copier` → 7. `apply` → 8. `state` →
9. `verbs: check` → 10. `verbs: adopt` → 11. `verbs: init` → 12. `derive` →
13. `migrate` + `verbs: update` → 14. packaging + oracle CI.

`check` before `adopt` before `init` is deliberate: `check` needs no writes, `adopt` adds
writes, `init` is `adopt` against an empty target. Each verb is the previous plus one
capability, so the risky machinery is exercised earliest.

#### Spike-0 (gates story breakdown) — Copier API fit

Before Epic 2 hardens, prove on a throwaway template:
- `run_copy(..., pretend=True)` produces no writes and a usable report;
- `skip_if_exists` preserves a pre-existing file while creating its siblings;
- `data=` fully suppresses prompting with `defaults=True`;
- the answers-file path is template-configurable (AD-52's fallback trigger);
- `run_update` with `vcs_ref` orders correctly against PEP 440 tags.

**Pass criterion:** all five hold on Copier 9.17. Any failure changes AD-52 or promotes a
bespoke materializer, so this gates rather than accompanies the build.

#### Deliberately deferred (not decided here)

- Composable feature modules (adopt a subset of the model) — V1.x; the manifest's
  `applies_to` field is shaped to allow a future `groups[]` without a schema break.
- `check --fix` — V1.x; requires a fixable/unfixable distinction per finding type.
- `marshal seed eject` — V1.x; state is shaped for it (AD-58).
- Publishing the model as a separately versioned artifact — V2; `--template` is the seam.
- Windows parity beyond `init`/`check` — best-effort (NFR-C3).
- Convergence of `marshal seed check` and `bmad-drift-check` — explicitly out of V1 (AD-54).

---

### 8. Risks & Mitigations

| # | Risk | Mitigation in this architecture |
|---|---|---|
| AR-1 | Region engine corrupts a file | P-06 byte-span substitution; AD-56 conservative anchoring; AD-53 nesting rejection; region unit tests are the largest test group |
| AR-2 | Copier API assumptions wrong | A-04 single import site; Spike-0 gates the build; NFR-C2 range pin + sync test |
| AR-3 | Manifest and reality diverge | AD-60 + SC-02 oracle in Genesis's own CI (NFR-M2) — drift in `local-recipes` fails Genesis's build |
| AR-4 | A write escapes the guard | AD-61 symlink-resolved matching + P-01 AST meta-test |
| AR-5 | Stale plan applied to a changed repo | AD-57 `repo_fingerprint` refusal |
| AR-6 | State/repo desync | P-08 state written last, atomically — the `bmad-switch` marker lesson encoded |
| AR-7 | Genesis and Marshal both claim `bmad-switch` | L-10: Marshal owns source, Genesis owns delivery; Genesis never forks. Needs Marshal's PRD to agree (PRD assumption 8) |
| AR-8 | In-package templates couple model releases to package releases | accepted; `--template` (FR-119) is the escape valve and the V2 seam |

---

### 9. Architecture Phase Completion

**Resolved:** Q-17 → AD-51 · Q-18 → AD-52 · Q-19 → AD-53 · Q-20 → AD-54 · Q-21 → AD-55 ·
Q-22 → AD-56 · Q-23 → AD-57 · Q-24 → AD-58 · Q-25 → AD-59. All nine PRD open questions are
closed.

**Notably, AD-54 removes PRD assumption 3** (`bmad_drift_check.py` reuse) from the critical
path — the assessment was performed against the live 662-line script and the answer is
re-implement-the-generic-subset, so no spike is owed on it.

**Remaining risk concentrated in one place:** the managed-region engine (AR-1) and Copier's
API fit (AR-2). Spike-0 addresses the second before story breakdown hardens; the first is
mitigated by build order (regions are component 3 of 14) and by being the most heavily
tested unit in the package.

**Ready for `bmad-create-epics-and-stories`.**

---

## Part III — The shared floor and the station seam (added 2026-08-08)

Decisions for the capabilities absorbed into the PRD as § 16 and § 17. These continue this
document's own `AD-` sequence past `AD-65`.

#### AD-66 — `pyforge-core` is a **leaf**, enforced structurally (binds FR-157)

**Binds:** every station package. **Prevents:** the shared floor becoming the cross-station
coupling the architecture has refused for eight stations.
**Rule:** `pyforge-core` is pure stdlib and imports **no** `pyforge.<station>` module. This is
not a convention — a meta-test enumerates its imports and fails the build on any station
import, the same sole-ownership pattern marshal and warden already use. Stations depend on it;
it depends on nothing in the fleet. If a primitive needs a station's type, the extraction was
wrong and the primitive stays where it is.
**Why a leaf is not the coupling:** the two existing cross-station edges (doctor→warden,
atlas→warden) are supplied at the pixi *feature* level precisely so standalone conda installs
stay optional. `pyforge-core` is different in kind — mandatory and universal — which is
exactly why it must carry no station knowledge. A leaf every station shares adds no edges
*between* stations.

#### AD-67 — Extraction retires the copy in the same story (binds FR-158..FR-162)

**Binds:** every extraction story. **Prevents:** a second live path; a "shipped" claim over
unchanged runtime behaviour.
**Rule:** a story that extracts a primitive **removes every copy it replaces in that same
story**. No deprecation window, no parallel implementation, no follow-up ticket.
**Grounding, from this repo's own record:** the Atlas Kedro migration merged ~29k LOC and was
marked `shipped` while the 8,902-LOC legacy module remained the live runtime, because the
rebuild had no migration step. An extraction that leaves copies standing has changed nothing
and claimed something.
**Order** follows the measured census, heaviest and most mechanical first: atomic write (20
copies) → verdict lattice (5) → report envelope (3) → roster (pending Q-26) → exception root
→ subprocess guard. Subprocess is **last on purpose**: it is the only entry that is a design
reconciliation rather than a de-duplication.

#### AD-68 — Observable behaviour is frozen across every extraction (binds FR-159..FR-161)

**Binds:** the extraction stories. **Prevents:** a refactor silently changing a contract other
things already depend on.
**Rule:** exit codes, report payloads and exception-catch semantics are contracts. Each
extraction proves preservation **by test**, not by review: the same inputs yield the same
process exit codes; a captured real report from each station validates unchanged against the
composed schema; and re-parenting an exception changes no existing `except` clause's behaviour
— asserted explicitly, because re-parenting can silently *widen* a catch and a widened catch
is invisible in review.

#### AD-69 — The subprocess seam is one guard, and Marshal is its first subject (binds FR-162)

**Binds:** every subprocess invocation in the fleet. **Prevents:** ungated process execution;
and, specifically, this station grading itself lightly.
**Rule:** one guard in `pyforge-core`, chosen deliberately between doctor's
`cli_bridge.run_cli_json` (AD-5, sole-site meta-test) and marshal's `ProcessPort` /
`process_posix`, with the rationale recorded rather than decided by copy count. **Marshal's own
7 importing modules route through it** — measured 2026-08-08, that is the widest ungated
subprocess surface in the fleet. Steward's deliberate raw-`CalledProcessError` propagation is
folded in or recorded as a tested opt-out, never silently overridden. Warden's existing seam
(`engines.py`, one importing module, already annotated *"the sole seam"*) is confirmed
conforming, not "fixed."
**Correction on the record:** the 2026-08-08 unification research named warden as the outlier
with *"~20 modules importing subprocess with no sole-site guard"* and called fixing it *"the
one item worth doing even if nothing else is."* That counted **mentions, not imports**. Warden
has one. Marshal has seven. The station that owns this decision is the one at fault, which is
why it is written here rather than quietly corrected.

#### AD-70 — The seed installer renders through the shipped argparse tree (binds FR-66..FR-127)

**Binds:** the `marshal seed` verb group. **Prevents:** two parsers in one binary; a second
rendering path.
**Rule:** `marshal seed <verb>` is a noun-group subparser on the same tree as the 14 shipped
subcommands (AD-51) *(a dated measurement — 18 as of 2026-08-26, `seed`/`refresh`/`chain`/`planning`
having since joined the same tree)*, matching the shape `config` / `gate` / `factory` / `deploy` / `adapters` /
`upstream` already use. Plan rendering is an envelope projection (NFR-12), not a second
presentation stack. `marshal init` and `marshal check` keep their shipped meanings; the
installer's same-named verbs live under `seed` and are therefore not collisions (AD-54).

#### AD-71 — The Marshal↔Steward seam: build line versus estate (binds FR-136..FR-139)

**Binds:** every capability touching provisioning, deployment or credentials. **Prevents:** two
stations owning one pipeline with the hand-off owned by neither.
**Rule:** Marshal owns the factory's own machinery; Steward owns the platform beneath it. The
test is *is this the build line, or the ground it stands on?* Concretely:
- **Loop homes are the build line.** `steward provision --runner bmad-loop` retires in favour
  of `marshal init` — Steward's own **AD-5** already calls this "Marshal-owned machinery," and
  it wraps the *legacy* `scripts/bmad-loop-worktree` while `marshal init` (10 shipped stories)
  is a strict superset.
- **The ledger is a contract, not a shared mutable.** Marshal produces
  `sprint-status-ledger.yaml` and is accountable for its currency; Steward publishes what it
  says and never derives status. Neither writes into the other's half.
- **Terminal states are monotonic.** Any write moving a story key out of `done` is refused and
  named. Shipped 2026-08-08 in `scripts/promote_sprint_status.py` after a stale feed silently
  destroyed six `done` keys and reported success.
- **Setup routes by kind:** judgment stays with the owning station, install mechanics go to
  Steward, the front door is Marshal's.

#### AD-72 — `epics.md` is the single canonical story source per station (binds FR-148..FR-152)

**Binds:** the chain-completeness checks. **Prevents:** two live epics documents feeding one
ledger; a merge that injects phantom stories.
**Rule:** each station has exactly one epics document whose stories map 1:1 to its ledger
story keys. Role is **declared, not inferred**, via `epics_role: canonical | derived |
historical` — `status:` cannot carry this, since it already means generation-workflow state
and is provably blind to the distinction (marshal's live installer epics and mason's
historical presenton epics are both `status: complete`). Consequence: the merge rule is
mechanical — *merge iff a station has more than one `canonical`* — and a `historical` document
is never merged. Measured 2026-08-08: Marshal was the only station with two `canonical`
documents; `epics-regenerable-factory.md` (shipped Dream, 0 stories in the current format) and
mason's `epics-presenton-pixi-image.md` (archived Dream, 30 stories, 0 ledger keys) are
`historical` and merging them would have injected 15 phantom epics and 30 phantom stories
respectively.

---

## Part IV — The post-08-10 decision record (re-derived 2026-08-26)

**Why this Part exists.** The PRD moved twice after this document's last touch — 2026-08-11
(FR-181) and 2026-08-14 (FR-182..FR-191) — and its § 18 (2026-08-26) registers FR-192..FR-195
from the 2026-08-15/08-21 epic additions; the Spec's memlog carries era-alignment motion
through 2026-08-22. Marshal is the one station whose PRD outran its architecture, so this
Part is a re-derivation, not a stamp: every decision below **already shipped** — made in a
story spec under `planning-artifacts/specs/` and enforced in the tree — and is promoted here
into the spine so the architecture once again governs everything the PRD binds. Numbering
continues; nothing above is renumbered or weakened. Where a story spec and this Part differ
in detail, the story spec is the contract (repo convention, 2026-07-25); this Part carries
the invariant.

### AD-73 — Landing evidence is one grammar with two consumers

- **Binds:** FR-191, FR-186; extends AD-24 (merge-subject single owner), AD-33 (truth by domain)
- **Prevents:** each consumer (marshal `status --reconcile-ledger`, doctor's marshal source,
  the board) growing its own regex over commit subjects — the drift that made a legitimate
  hand-landing invisible and a squash-merge blind.
- **Rule:** the landing-evidence grammar lives once, in **`pyforge.core.landing_evidence`**;
  marshal (`core/promotion.py`, `core/status.py`, `cli/status.py`) and doctor
  (`pyforge.doctor.sources.marshal`) both consume it and neither re-implements it (Stories
  20.8–20.10). `marshal land` renders subjects the same module parses (AD-24 carried to the
  shared floor). Evidence classes are enumerated; an unrecognized landing path is a reported
  finding, never a silent non-landing.

### AD-74 — Upstream drift is contained loudly at the seam, never fixed in place

- **Binds:** FR-188, FR-189, FR-190; extends AD-2 (wrap, never absorb), AD-3 (one seam), AD-8
- **Prevents:** a wrapped engine's bug silently destroying or hiding work — the
  stuck-orchestrator baseline-drift class (5 hits in one 2026-08-14 session) and the
  intent-gap revert that discards a real attempt.
- **Rule:** upstream defects in the pinned harness are handled by **detect → preserve →
  defer-loud → file upstream**, never by patching the dependency in place (AD-2 stands even
  when upstream is wrong). Shipped shape (Epic 20): a baseline-drift defer is detected at the
  seam and can never pass silently (20.1/20.2, `baseline-drift-check`); an intent-gap halt
  parks an `attempt-preserve/*` ref or `changes.patch` **before** any revert, a missing
  preserve is its own watchdog finding (20.4/20.5), and the verify-scope primitive plus both
  guards hard-fail on drift (20.6/20.7); a cross-project write resolves to the slug the
  caller asked for (FR-190, closing the `bmad-switch` scope hole); the upstream filing is
  gated and recorded on the FR-58 register (20.3). Work an upstream defect touched is
  recoverable by construction, and the recovery is visible, not archaeological.
  *(Amended 2026-10-04:)* since AD-81 the preserve step means a `refs/tags/preserve/` tag; the
  patch file and the engine's `attempt-preserve/*` scratch ref are conveniences, not the record.

### AD-75 — Dispatch is a governed verb, not a session's discipline

- **Binds:** FR-193 (Epic 22, `spec-marshal-single-story-dispatch` CAP-1..6); extends AD-22
  (detached default), AD-33 (git owns repository facts), AD-9
- **Prevents:** the single-story dispatch method living as operator memory (the 2026-08-21
  origin session), and a landing accepted on an agent's self-report.
- **Rule:** `marshal factory dispatch` launches **one** governed, isolated, detached
  `bmad-build-auto` story session per invocation. Completion is judged from **git and
  process facts** — never the session's claim — and a zombie is never re-dispatched (22.2);
  **verification is the product: no landing on a self-report** (22.3); a verified story
  lands through the existing landing machinery, classified marshal-native (22.4); **one
  story in flight per station**, stations in parallel, overlap loud (22.5); the dispatched
  run survives its operator, with `dispatch-attach`/`dispatch-resume` recovering
  supervision and the journal carrying the timing signal (22.6). Shared primitives live in
  `pyforge.core.dispatch`; the 2026-08-25 fleet drain-bind campaign ran on these verbs as
  product.

### AD-76 — Wall-clock is a fallback velocity dimension, never blended

- **Binds:** FR-194 (Epic 23); extends AD-33, AD-38 (a feed reports its own completeness)
- **Prevents:** hand-driven work being invisible to velocity, and the opposite corruption —
  wall-clock estimates averaged into measured active-compute numbers.
- **Rule:** where no run journal exists, story duration derives from promoted-spec revision
  fields as a **wall-clock fallback** (23.1); fallback values are never blended with
  active-compute measurements in any aggregate (23.2); every coverage caption partitions its
  population by the true reason a dimension is present or absent (23.3).

### AD-77 — Liveness is one documented primitive

- **Binds:** FR-195 (Epic 24), FR-181; extends AD-9 (external observation), AD-48
- **Prevents:** the liveness footgun — operators greping `engine.pid` or `bmad-loop run`
  strings, each with a documented false-negative mode (the fleet landing-pass trap).
- **Rule:** Marshal owns the missing liveness primitive (24.1); the operator answer is
  **one documented command** (24.2); an UNSUPERVISED row carries a cheap, documented
  double-check before any re-spin (24.3), and a dead supervisor sidecar never hides a live
  engine (FR-181, Story 5.8's fallback signal). No consumer infers liveness from pid files
  or process-name greps.

### AD-78 — The harness era is pinned by installed-package vocabulary tests

- **Binds:** NFR-9, FR-57; Epic 25 (`spec-bmad-611-era-alignment` CAP-1..5); extends AD-19,
  AD-35's F-1 render path
- **Prevents:** the vendored policy template and status parsers silently rotting on a
  harness minor bump — the exact watch item the 2026-08-08 technical research flagged for
  `<0.10`, which then happened (0.10 and 0.11 shipped inside two weeks).
- **Rule:** every vocabulary Marshal shares with the harness is **asserted against the
  installed package, not against literals**: policy-knob enums mirror
  `bmad_loop`'s own `REVIEW_ON_TIMEOUT_MODES`/`REVIEW_ON_STATUS_CONTRADICTION_MODES`
  frozensets (25.4); the terminal-phase set mirrors `TERMINAL_PHASES` exactly —
  `{done, deferred, escalated, awaiting-operator}` — with `awaiting-operator` a sixth fleet
  state whose remedy text has one spelling (25.5); `STATUS_SCHEMA_VERSION` and the
  `state.json` round-trip keys are pin-tested. The policy render targets the pinned era
  (28-key closed vocabulary, `[operator]` section) and every rendered home passes
  `bmad-loop validate` with zero warnings. A future era bump therefore fails loud in the
  pin tests before any parser misreads — the first shipped slice of the NFR-9 contract
  layer, and the model for the rest of it.

### AD-79 — Marshal's loop runner is a `pyforge.core.hooks` plugin

- **Binds:** Story 26.1; extends AD-66 (the leaf), AD-3 (one seam)
- **Prevents:** a second, marshal-private hook mechanism appearing beside the shared one.
- **Rule:** today's loop runner registers as the **default plugin on the shared
  `pyforge.core.hooks` entry-point group** (`bmad-loop =
  pyforge.marshal.adapters.harness_bmadloop:BmadLoopHarness` in `pyproject.toml`). No
  parallel `pyforge.marshal.hooks` group may be added; the harness seam stays AD-3's single
  module, now discoverable through the floor's plugin surface.

### AD-80 — The station's estate faces: portal, MCP face, and a superseded console

- **Binds:** FR-153..FR-156, Epic 27; the Unifying Strategy pack
  (`spec-pyforge-unifying-strategy`, operator rulings 2026-08-24); extends AD-43, AD-71
- **Prevents:** Marshal growing host-side services of its own, and two consoles both
  claiming the front door.
- **Rule:** Marshal's estate faces are (a) its **station portal** — one of eight on the
  Canopy host, one session, chrome from `django-pyforge`, first slice = loop homes (Story
  27.2); (b) its **MCP face on the host ASGI** (`POST /stations/marshal/mcp`) — never a
  repo-root process farm; the local per-home render stays AD-43's `.mcp.json` +
  `marshal-mcp` PATH-relative entry point (Epic 18: capabilities as named typed tools,
  CLI⇄tool parity and coverage as gated numbers); and (c) its **skill and persona** (Story
  27.1: `.claude/skills/pyforge-marshal`, `bmad-agent-marshal`; persona grammar
  `pyforge marshal …`, distinct from the `marshal` binary). The **static Guildhall console
  is superseded by the strategy's CAP-2 Lane 1 front door** (decided 2026-08-24, live
  2026-08-26): parity is proven before the old build path is removed,
  `spec-factory-console` is corrected to "superseded by CAP-2", and the console's residual
  backlog stays Marshal's. The host never imports `pyforge.*` source; the ledger contract
  (AD-71) is unchanged; and — recorded verbatim from the strategy — *never: Marshal stores
  SLAs*.

### AD-81 — Preserved work is an annotated tag; a name is not durability

*Added 2026-10-04 (FR-234, Epic 87), after the preserved-work-refs research and its independent review; operator
ruling of the same day.*

- **Binds:** FR-234 / MARSHL-CAP-287, with steward's FR-38 / `spec-pyforge-steward:STEWRD-CAP-165` as co-governor; extends AD-29 (durability is
  reachability — this AD names its declared durable local ref), AD-46 (stage-bound push), AD-47 (retirement), AD-48
  (durability in status) and AD-74 (detect → preserve → defer-loud); declares a write target beside AD-11's four;
  mirrors the shape of `spec-one-chain-per-station` CHNSTN-CAP-11's `archive/<original path>` for refs.
- **Prevents:** a "preserved" commit that exists only on one disk, or only under a name; a preserve under a prefix
  whose owner prunes it; a retirement or cleanup that leaves commits reachable from nothing; a printed remedy that
  mints unreviewed tags into a public, append-only namespace; the 2026-10-04 shape — 464 branches deleted in one hour,
  98 tips orphaned, 83 of them under no protected name.
- **Rule:**
  - **The record.** Work outlives its working copy only as a commit reachable from an annotated tag
    `refs/tags/preserve/<project-slug>/<N.M>/<producer>-<sha8>` (or `refs/tags/preserve/unbound/<producer>-<sha8>`).
    The name carries no date: the tagger date is in the tag object, and a tag is not a date (AGENTS.md § Dates). A
    working copy is a branch, worktree, run directory, patch file or tarball.
  - **One module.** `pyforge.core.preserve_refs` (stdlib-only, importable by path) renders and parses every preserve
    and archive name, writes the snapshot and the tag, runs the content gate and pushes. Every consumer imports it,
    as with AD-73; marshal owns the verb. The producer vocabulary is closed (`bmad-loop`, `intent-gap`, `dispatch`,
    `build`, `sweep`, `workspace`, `dangling`, `hand`), and the trailers carry provenance, `machine|human` included.
  - **The durability predicate, three cases.** (a) Removing a local working copy needs its unique content reachable
    from a `refs/tags/preserve/` or `refs/tags/archive/` tag; a **local** tag suffices, because refs are shared across
    worktrees and survive the loop home, so `refs/tags/preserve/` is AD-29's declared durable local ref. (b) An
    unpushed preserve is preserve debt, reported per AD-48, never a refusal. (c) Deleting a ref on `origin` needs the
    content on `origin`: an ancestor of `refs/remotes/origin/main`, or a tag `git ls-remote` lists. Content is
    **unique** when deleting would make commits unreachable — the tip is not an ancestor of `refs/remotes/origin/main`
    and no other durable ref contains it. Patch-id and tree equivalence decide whether content *landed*, never whether
    its bytes may go.
  - **The gate before origin.** No preserve or archive tag reaches `origin` without the content gate: it refuses a
    commit descending from a purge-listed sha or carrying a purge-listed path (a tracked governance list), a blob the
    secret scan flags, and a file over the size cap; a refused tag stays local and is reported. Content that was only
    ever local reaches `origin` only after the operator reviews it row by row. A push names one refspec per tag, never
    `--tags`, and steward's pre-push gate skips only a push it can prove is tag-only (`spec-pyforge-steward:STEWRD-CAP-156` as amended).
  - **Volume.** A preserve for a story whose tree equals an existing preserve's tree is a no-op; per-run and per-story
    caps keep a runaway producer's tags local with a HARD finding.
  - **Append-only, with derived retirement.** `preserve/` tags are never moved or deleted. A preserve retires by derived
    state: `landed` when its commit is an ancestor of `origin/main`, `retired` when the tracked retirement ledger lists
    it. A branch retires by an annotated `refs/tags/archive/heads/<branch>` twin (`Archive-From`, `Archive-Reason`,
    `Archive-Evidence`), written only when deleting the branch would orphan commits; the branch is deleted after the
    twin exists where the deletion happens (locally, or on `origin` by `ls-remote`). The legacy 45 `archive/*` and 698
    `rescue/*` tags are frozen as they are.
  - **Purge.** Deleting a `preserve/` or `archive/` tag is a purge: an operator act by explicit name, after a manifest
    is committed, needing a deliberate ruleset change. Its secret-incident fast path (a temporary ruleset edit, the
    delete, a GitHub cache purge request) is never slowed by that weight.
  - **Upstream scratch.** `attempt-preserve/*` and `refs/attempt-preserve-dirty/*` keep bmad-loop's names (AD-2).
    Marshal promotes them on the journaled event and by a reconcile scan (AD-21), resolves each target with
    `git rev-parse` of the ref, never from a journal line (AD-9), renders `preserve_keep = 0`, never pushes them, and
    retires local scratch only once its preserve exists.
  - **One list, a code floor.** The protected list is declared once, in steward's roster, as full refnames with a kind
    and a scope. Each consumer unions it with its own code floor (marshal's: `refs/heads/main`, `refs/heads/loop/` and
    all of `refs/tags/`), so the roster can only add (AD-27, AD-47). Marshal's in-code deleters receive the list through
    the policy layer with provenance (AD-10, AD-16), never by opening the roster; the repo's scripts and the session
    hook read the roster directly.
  - **The enforcement ceiling.** The server ruleset cannot tell an agent from the operator (AD-27's trust model: agents
    hold the operator's credentials), so it protects only the declared prefixes, with no bypass actor. Every other
    branch and tag deletion is guarded by the session hook's reachability denial and by the guarded tools; harnesses
    with no hook deny surface (Gemini CLI, Copilot CLI, Devin) and cloud agents are guarded by the rulesets alone. That
    is the realistic ceiling, stated rather than hidden.
  - **"On origin" is a remote fact.** A reader takes a ref to be on `origin` from `git ls-remote` or an explicit fetch
    refspec, never from local tag presence: a plain fetch does not follow a tag that points off the fetched branches.

### Coverage-map extension (FR-164..FR-195)

Continues the Part I table; each row names where the decision lives and what governs it.

| FR range | Shipped as | Governed by |
| --- | --- | --- |
| Surface-drift reconciliation (FR-164..FR-169, FR-174) | Epic 13; `scripts/spec_surface_check.py` scoped stamps, `[drift-blind]`/`[drift-presumed]` | AD-15's coded-finding discipline at instrument granularity; PRD § 16.9 |
| Durability signal repairs (FR-170, FR-171) | Stories 4.10/4.14-era; tip-based unpushed measurement | AD-46..AD-48 (no new invariant — signal fixes) |
| PR-lifecycle hardening (FR-172, FR-173, FR-180) | `marshal land` in-flight refusal, post-landing home currency, stale-home spin refusal | AD-40, AD-21 |
| Loop-seam containment (FR-175..FR-178) | deferred-work→ledger, safety-net reporting, one pusher, loop-agent git-state guard | AD-11, AD-42, AD-74 |
| Board completeness (FR-179) | "how much is left" derivation | AD-38, AD-33 |
| Supervisor fallback (FR-181) | Story 5.8 | AD-77 (with AD-9/AD-48) |
| Adaptive tiering + clamp (FR-182..FR-184) | Stories 3.11–3.13 | AD-10/AD-16 (policy chain); AD-31 (loud advisory) |
| Review depth + hand-finish visibility (FR-185, FR-186) | Stories 2.8, 5.9 | AD-31; AD-73 |
| Detectable merge subject (FR-187) | Story 5.10 | AD-24, AD-73 |
| Loop work-preservation + landing grammar (FR-188..FR-191) | Epic 20 | AD-74, AD-73 |
| Chain regeneration, full CAP set (FR-192) | Epic 21 → `marshal planning`, removed with its modules by Story 139.22 on 2026-12-12 (first slice FR-148..152 / Epic 17 → `marshal chain`); the audit half, FR-150, stays as doctor's `chain-completeness --layers` source | AD-72; PRD § 18.1's recorded overlap |
| Single-story dispatch (FR-193, Epic-22 sense) | Epic 22 → `marshal factory dispatch` | AD-75 |
| Hand-driven velocity (FR-194) | Epic 23 | AD-76 |
| Liveness (FR-195) | Epic 24 | AD-77 |

---

## Currency reconciliation — 2026-08-26

This pass cleared the `prd (2026-08-14) newer than arch (2026-08-10)` staleness finding by
re-deriving the spine against the 08-14 PRD (plus its § 18 registrations), the Spec's
2026-08-22 era-alignment motion, the 2026-08-24/26 Unifying Strategy pack, and the as-built
tree (`src/shared/packages/pyforge-marshal/`: 129 src modules / ~63.1k LOC, 149 test files /
~83.6k LOC; 18 top-level subcommands; 165/165 story keys done across Epics 1–27). Concrete
deltas:

1. **Part IV added (AD-73..AD-80)** — the shipped post-08-10 decisions promoted into the
   spine: landing-evidence grammar (FR-191), upstream-drift containment (FR-188..190),
   the dispatch verb (Epic 22), wall-clock velocity (Epic 23), liveness (Epic 24), the
   installed-package era pin (Epic 25), the core hook plugin (26.1), and the estate faces
   incl. the CAP-2 console supersession (Epic 27 + strategy pack). Plus the FR-164..FR-195
   coverage-map extension.
2. **Frontmatter re-bound** from FR-1..FR-65 to FR-1..FR-191 (with the § 18-registered
   FR-192..FR-195 noted), matching the PRD's actual surface.
3. **Stack corrected in place**: bmad-loop `>=0.9.0,<0.10` → **`>=0.11.0,<0.12`** (0.11.1
   resolved); as-built dependency delta recorded (`pyforge-core`, `copier >=9.17,<10`,
   `packaging >=24.0`); AD-3's "import-linter not yet provisioned" corrected (shipped since
   Story 1.1, `[tool.importlinter]` in the member `pyproject.toml`).
4. **Dated harness-shape notes** added at AD-19 (0.11 parsers pin-tested) and AD-35/F-1
   (policy render targets 0.11.0; all 8 homes validate clean); AD-70's subcommand count
   annotated (14 → 18).
5. **Not changed, deliberately**: the Structural Seed and Part II/III bodies stay as the
   dated design record — the code owns the live shape, per the Stack section's own preamble
   — and `epics.md` is untouched (within the audit's grace window; the FR-193
   double-assignment and FR-148..152/FR-192 overlap are recorded in the PRD's § 18 for the
   next INV-A pass, not repaired here).


## Deferred-work verification state — reconciled 2026-09-08

The fleet's tracked deferred-work backlog now reads **100% verified within 30 days on all
eight stations** (marshal: 442 entries). Before the 2026-09-08 sweep steward sat at 61% and
the other seven at 92–98%; 183 entries had never been re-checked against live code since
authoring.

Marshal's own 19 never-verified entries were verified in that pass — three resolutions and
two code fixes: `cli/config.py`'s stale "9 keys" numeral removed in favour of naming
`_UNSETTABLE_KEYS` as the authority (a literal that had gone stale three times), and
`sources/chain.py`'s `_KNOWN_FIELD_KEYS` extended with `note`.

Two marshal entries got **worse** since authoring and carry corrected numbers, not stale
ones: `architecture-bmad-infra.md` still claims 94 skill directories against a live 129, and
the generator's Story Coverage Matrix now reads 394 "none observed" of 404 rows (was 207 of
208).

`spec-deferred-work-resolution-sweep`'s CAP-2/CAP-3/CAP-6 were measured during the sweep and
found inert against these ledgers — see that Spec's `sweep-tooling-effectiveness-2026-09-08.md`.

## Currency reconciliation — 2026-09-14

*Chain-currency sweep cascade: the PRD re-dated 2026-09-14 after folding
`spec-pyforge-marshal`'s 2026-09-09 operator answering pass, which fires the `prd→arch`
edge. This section is the as-built check: does the spine above still describe the
package after that PRD change.*

**The PRD's two new constraints land ON this spine, not beside it — that is why no AD
moves.**

- **C-11 (the declared, advisory-in-v1 trust model).** The escape hatch is an
  operator-attributed journal entry admitted at the **call surface only**
  (`core/journal.py:159`). Architecturally this is a statement *about* AD-5 ("the
  journal is the single source of run truth") and AD-28 ("every journal entry is
  addressable"), not a new decision: the journal already records who claimed what, and
  this spine has never claimed it verifies the claim. The reason it cannot is already
  an AD-adjacent constraint here — a worktree isolates filesystem and branch, not
  process or network, and process isolation is Steward's provisioning territory. The
  honest architectural statement is therefore: **attribution is an audit record, and
  its unforgeability is deferred behind isolation this spine deliberately does not
  own.** Recording that in the PRD rather than minting an AD is the right home — it is
  a product-visible property, not a structural choice.
- **C-12 (no unattended mid-run freeze writer).** `KIND_FREEZE_DECLARED` /
  `KIND_FREEZE_REMOVED` are existing journal kinds (`core/journal.py:152-163`) under
  AD-26's single-producer fold. The constraint says no *unattended* writer exists for
  them, which is a policy statement over an already-architected entry kind. AD-26 is
  untouched.

**The composite-id protocol is re-confirmed, not re-opened.** The Spec's own
2026-09-09 disposition pass recorded F-6 as RESOLVED exactly as this spine already
specifies it — `(writer_id, counter)` per AD-28, total order `(ts, writer_id,
counter)`, physical append protocol AD-30. The resolution cites `core/journal.py:13`
and `:201`; the spine's text and the code agree. No correction needed.

**F-1, F-2 and F-3 likewise closed against decisions already drawn here**: the harness
policy render (`marshal config --write-harness-policy`), quarantine scoped to the
offending `(story, kind)` domain rather than the run — which is precisely the
"resilient but never silently green" clause AD-30 already carries — and `cli/gate.py`'s
explicit `scope: policy-seed-only` for a standalone evaluation. Three findings, three
existing ADs; none reopened.

**No content change required beyond this note.** `updated:` bumped to record that the
cascade ran.

## Currency reconciliation — 2026-09-18

*Chain-currency sweep cascade: the PRD re-dated 2026-09-18 after registering FR-196..FR-200
from `spec-pyforge-marshal` MARSHL-CAP-244..248 (Epic 50 — the landing self-drives), which fires the
`prd→arch` edge. This section is the as-built check against the five FRs.*

**One AD is amended in place; four FRs land on existing decisions.**

- **AD-24 amended (FR-199 / MARSHL-CAP-247).** The rule stands — the merge-subject form is
  configuration with one owner, rendered and parsed by the same module — but its *default
  form* changes: `Merge {slug}/{key} into main`, with `{slug}` a second validated
  placeholder beside `{key}`. Measured reason: the bare `Merge {key} into main` carries no
  station token, so on 2026-09-18 atlas's seven `Merge 23-N into main` merges classified as
  herald's 23.1/23.2/23.5/23.6 already merged (three doctor dispatches completed in one
  second that morning), and Story 35.1's `known_keys` corroboration cannot help when the
  key exists in both ledgers — eight stations share one integer story grammar by
  construction. The un-scoped `Story N.M:` direct-commit shape in `pyforge.core.
  landing_evidence` is likewise demoted to *needs branch or station corroboration*
  (steward's `Story 48.2:` poisons marshal 48.2 today; Epic 50 skipped 48 and 49 for it).
  AD-33 (truth partitioned by domain) is untouched: git stays the sole authority for
  merged facts; the parser stops inventing a station for a subject that names none, and
  live history is grandfathered through the SHA/recovery allowlist, never re-attributed.
  Herald's PR #1458 station override (`Merge pyforge-herald/{key} into main`) is the new
  default's first live instance.
- **FR-196 (MARSHL-CAP-244) lands on AD-5/AD-26/AD-28 (the journal is run truth; single producer;
  addressable entries).** The campaign supervisor's "in flight" question is answered from
  the dispatch supervisor's own journal — `dispatch-completion` not yet written — never
  from a wall-clock grace; the external witness the Invariants already require. A
  self-refusal of the already-merged kind is an *advance* reason in the campaign's own
  classification table, beside the harness-done reason that already exists.
- **FR-197 (MARSHL-CAP-245) lands on the harness seam (AD-9 family).** `_QUOTA_MARKERS` becomes a
  per-harness table in `core/harness_session.py` — still the one module that interprets a
  harness's own text; no second reader.
- **FR-198 (MARSHL-CAP-246) lands on AD-16 (fixed precedence: defaults → project policy →
  invocation flags, last wins).** Story 28.11's "tier-map harness leads the walk" was a
  policy-layer rule silently outranking a flag-layer one — an inversion of AD-16, not a
  decision of its own. The flag leads; the tier map contributes the model only for the
  harness actually chosen; without a flag the walk is byte-identical.
- **FR-200 (MARSHL-CAP-248) lands on AD-13 (promote before teardown) as a parser tolerance.**
  `is_valid_spec_text` / `parse_declared_surface` skip a leading `<!-- … -->` block; the
  durability predicate is unchanged.

**Content changed:** AD-24's default form (amended in place above, dated). `updated:`
bumped. No AD added or removed.

## Currency reconciliation — 2026-09-19

*Chain-currency sweep cascade: the PRD re-dated 2026-09-19 after registering FR-201..FR-210
from `spec-pyforge-marshal` MARSHL-CAP-249..256 (Epic 51 — the landing self-drives, second round) and
`spec-pyforge-core` CORE-CAP-8..9 (Epic 52 — the shared floor is a PR gate), which fires the
`prd→arch` edge. This section is the as-built check against the ten FRs.*

**No AD is amended; every FR lands on an existing decision.**

- **FR-201 (MARSHL-CAP-249) lands on AD-8 (unevaluable is failure) and AD-33 (truth partitioned by
  domain).** The branch tip was never the thing being merged; verifying it and calling the
  merge green was a false-green by construction (50.4 vs doctor 27.5, `1a5895317f`). Marshal
  *materialises* the tree git would produce (`merge-tree --write-tree`) and re-runs the station's
  own `verify_commands` against it — git stays the sole authority for the merge result, marshal
  never performs the merge, and no second verdict owner appears (AD-7). A branch already at
  `origin/main` verifies once: the re-run is conditional on baseline lag, not a second gate.
- **FR-202 (MARSHL-CAP-250) lands on AD-11 (the loop home is the write boundary) and AD-13/AD-29
  (promote before teardown, durable off the disposable ref).** The dispatch worktree *is* the
  session's write boundary, so the promotion scan's discovery must include it — finalize reading
  only the primary's `implementation-artifacts/` was reading the wrong home. The durability
  predicate is unchanged; the source set grows by one. The REFUSED landing result carrying
  `pr_number` / `marshal_native` is AD-5/AD-6 (write-before-act: the PR was opened, so the
  journal must say so even when land is then refused).
- **FR-203 (MARSHL-CAP-251) lands on AD-21 (mutating commands reconcile, then act) and AD-42 (derived
  surfaces regenerate on `main`, never merge from homes).** The promoted ledger lives on
  `origin/main` by AD-42; the campaign reading a stale primary copy was reading a derived surface
  from the wrong place. Fast-forwarding the primary only when it is a clean `main` is AD-11's
  write boundary applied to a checkout marshal does not own (the 2026-09-13 shared-checkout
  ruling); the fallback read from `origin/main` needs no write at all.
- **FR-204 (MARSHL-CAP-252) lands on AD-9 (the supervisor observes from outside) and AD-32
  (session-authored data is evidence, never a control input).** `status: blocked` in the
  worktree spec is session-authored — it cannot *decide* anything, but it is evidence the
  supervisor must read before it lands an empty branch; the externally observable fact (zero diff
  against baseline) corroborates it. `has_git_progress` stops treating a revert-plus-status-flip as
  progress — the same "not its own witness" rule as AD-9.
- **FR-205 (MARSHL-CAP-253) lands on AD-8 and AD-15 (findings are coded).** "Catalogued under no
  provider" is an unevaluable model identity and must be a finding, not silence; the predicate
  excludes the harness's own default/alias ids so the finding stays meaningful (AD-15's
  documented-remedy rule, no noise).
- **FR-206 (MARSHL-CAP-254) lands on AD-5 (the journal is the single source of run truth).** Which
  engine drives a station is a journal fact — the most recent journal write wins — not a
  property of which process list reports a live row. One pure function over two timestamps (AD-4).
- **FR-207 (MARSHL-CAP-255) lands on AD-73 (landing evidence is one grammar with two consumers) and
  AD-23 (story identity is one format).** The grammar was station-scoped by FR-199 / AD-24's
  amendment; it now becomes intent-scoped too: a key mentioned inside a branch name is not the
  landing shape marshal mints (`dispatch/<slug>/<key>`, the slug-templated subject). Both
  consumers (marshal's `promotion.py`, doctor's `sources/marshal.py`) read the one grammar in
  `pyforge.core.landing_evidence`, which is why the story hand-verifies doctor's and core's suites
  beside marshal's. Live history is never re-attributed (AD-33).
- **FR-208 (MARSHL-CAP-256) lands on AD-13 as the same parser tolerance FR-200 introduced**, extended
  to the whitespace/BOM prefix and to the one remaining banner-blind sibling on the promoted-spec
  path (`spec_low_risk.py`, reached through `cli/gate.py`). No second parser.
- **FR-209 / FR-210 (spec-pyforge-core CORE-CAP-9 / CORE-CAP-8) land on AD-3's family rule for the shared
  floor — one primitive, one home — as it was decomposed in Epic 14.** CAP-7's sole-ownership
  meta-tests were the enforcement; they enforced nothing because no lane ran them. The lane runs
  the pixi task, never an enumerated file list (the enumeration is how they were lost), and the
  six violations are cleared before the lane exists so the gate is born green.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-20 (fleet consistency pass)

*Operator ruling 2026-09-20: every station's PRD, spine and epics are re-stamped in the same pass,
grace period or not, so the whole chain reads current for the foundry cutover. Trigger: the
station Spec's `.memlog.md` gained a 2026-09-20 event — the fleet consistency pass reconciled every
tracked story spec's frontmatter against the sprint ledger, matched each "Ledger status" line,
reconstructed missing Auto Run Results from `main`'s landing commits, fixed invalid frontmatter,
and let `sprint-ledger-sync` roll the epic keys up (`spec→prd→arch` cascade). Bookkeeping only:
no requirement, decision, story or AD changes in this spine. `updated:` bumped to record that the
check ran.*

## Currency reconciliation — 2026-09-24

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-211 / MARSHL-CAP-265 (Epic 54, the
landing's ledger promotion repairs its own feed drift). The fix is an internal refinement of
`dispatch_land_finalize`'s existing promotion step — a retry that auto-repairs unrelated Tier-3
feed drift from the tracked twin before giving up — with no new port, adapter, or decision
boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-26

`prd→arch` edge after the PRD re-stamp of 2026-09-26, plus `behind-code` (the harness range
widening landed in marshal's tree the same day).

**Content changed:** the Stack table's `bmad-loop` row now reads `>=0.11.0,<0.13` — a pin value
corrected in place, exactly as the 2026-08-26 reconcile moved it from `<0.10` to `<0.12`. AD-2 /
AD-3 (bmad-loop is a run dependency, never vendored; the range is declared, pre-1.0, minor-capped)
are unchanged in substance: the cap is still one minor above the verified release, and the
verification that justifies moving it (the lazily-imported module set still resolves; suite green
on the new release) is the procedure AD-19 already implies. No AD added, amended or removed.
`updated:` bumped.

## Currency reconciliation — 2026-09-27

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-212 / MARSHL-CAP-266 (Epic 56, a landing
refusal whose story has since landed is reported as superseded). The fix lands on AD-5 and AD-33 as
written: the journal's refusal stays the process fact, `main`'s corroborated merge history stays
the repository fact, and `marshal status` reports both side by side instead of reconciling one into
the other. The decision is a pure function in `core/dispatch_landing.py` (AD-4); the one `main` read
reuses the status sweep's existing cached read, so no new port, adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (later)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-213 / MARSHL-CAP-267 (Epic 57, a loop-home
refresh sends its proven fast-forward past the pre-push preflight). `VcsPort.push` gains a
keyword-only `proven_on_main_sha` — additive, defaulting to today's behaviour. The decision (a
fast-forward to `refs/remotes/origin/main` that `refresh` performed itself) stays in
`cli/refresh.py`; the `GitVcs` adapter re-checks the sha against that full refname, pushes exactly
it, and carries the journaled opt-out to the one `git push` process (Story 57.1 review 2: a short
name can be shadowed by a local ref, and a branch re-read at push time can have moved). No new
port, adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (evening)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-214 / MARSHL-CAP-268 (Epic 58, the landing
heal sees every merge conflict). The fix is inside the `GitVcs` adapter's
`merge_tree_conflict_paths` — the modern `--write-tree --name-only -z` form in place of the legacy
three-arg one; the heal's orchestration in `dispatch_land_heal.py` (outside `core/`, AD-4) and its
pure classification in `core/dispatch_landing.py` are unchanged. No new port, adapter or decision
boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (evening, cont.)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-215 / MARSHL-CAP-269 (Epic 59, the ledger
union heal merges the base). `VcsPort` gains one additive method, `merge_ref_resolving` (a real
merge of a ref into a worktree's branch, resolving only named paths with given text and aborting on
any other conflict), implemented by `GitVcs`. The heal's orchestration stays in
`dispatch_land_heal.py` (outside `core/`, AD-4); the union's text is a pure
`core/chain_regen.render_ledger_statuses`; the mechanical-path rule in `core/dispatch_landing.py`
takes the landing project's ledger path. No new adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (night)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-216 / MARSHL-CAP-270 (Epic 60, every
remote-tracking read names the full ref). A pure `core/refs.py` (`remote_tracking_ref`,
`ORIGIN_MAIN`) is the one source; `adapters/vcs_git.py` reads it as an adapter may read `core/`
(AD-4 holds: `core/` still imports no adapter). No new port, adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (late)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-217 / MARSHL-CAP-271 (Epic 61, every
local-branch read names the full ref). `core/refs.py` gains `local_branch_ref` beside
`remote_tracking_ref`; `core/policy.py`'s `landing_base_branch` validator stays pure (no git
call). AD-4 holds. No new port, adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (late, cont.)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-218 / MARSHL-CAP-272 (Epic 62, the
shared test kit's branch guards diff against the remote). `pyforge-testing-kit` gains a module
constant and changes default arguments; the kit stays a leaf with no station import. No new port,
adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-27 (late night)

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-219 / MARSHL-CAP-273 (Epic 64, a dispatch
carries its own scope, never the shared marker). The fix lands on AD-11 as written — "active-project
marker and planning symlinks are per-home and must always agree; disagreement is a blocking finding",
and Marshal never edits a shared repo-level file — with the dispatch worktree as the dispatch engine's
home (AD-75): the worktree gets its own marker and links, `verify_scope` (FR-190's one primitive)
checks them there, and the primary checkout's shared marker is neither read nor written. The seeding
writes go through `FsPort` (AD-11's observable write boundary). No new port, adapter or decision
boundary.*

*Extended the same night for FR-220 / MARSHL-CAP-274 (Epic 65, a drain can be asked what it would dispatch
before it launches anything). The plan is one more reader over the existing edge: the per-station
queue computation is extracted from `execute_fleet_cycle` into one read-only planner both call, and
the statically decidable predicates (spec binding, prose parks, inert overrides) are pure functions
in a new `core/dispatch_prelaunch.py` (AD-4). A station whose inputs cannot be read is UNEVALUABLE,
never a clean plan (AD-8); the plan's findings are coded in a new `MRS-DRAINPLAN` namespace (AD-15).
`dispatch_once`'s pre-launch `MRS-DISP-050` evaluates, before a session, the same
`gate.check_spec_binding` AD-49 already requires of the post-session gate, against the same spec
and the same guard-appended commands. No new port, adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-28

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-221 / MARSHL-CAP-275 (Epic 66, a follow-up
review a landed story recommends is carried into the deferred-work ledger) and FR-222 / MARSHL-CAP-276
(Epic 67, a landed dispatch reads completed even when the primary checkout cannot be
fast-forwarded).*

*FR-221 lands on AD-4, AD-5, AD-29 and AD-42 as written. Selecting and rendering the
`DW-FRR-<story>` row is a pure function in `core/deferred_work.py`, beside Story 4.13's loop twin
(AD-4). Finalize names the promoted id in its own journaled observation (AD-5). The row is published
onto `origin/main` through `commit_paths_onto_remote_tip` and never left only in the primary
checkout's working tree (AD-29), under the advisory lock the intake step already takes on the shared
tracked ledger (AD-42).*

*FR-222 lands on AD-5, AD-9 and AD-33 as written. The supervisor resolves its post-land verdict from
the landing outcome it journaled itself (AD-5): a fact of its own action, never anything the session
reports (AD-9). The repository facts it records beside it (`story_merged_on_main`, `branch_merged`)
keep git as their authority and are recorded as read (AD-33); only the process verdict changes
source. No new port, adapter or decision boundary.*

*Extended later the same day for FR-223 / MARSHL-CAP-277 (Epic 68, a landing's ledger promotion reaches
origin/main, and a failed one is never silent). It lands on AD-5, AD-6, AD-15, AD-29 and AD-33 as
written. The promotion's INTENT gets its OUTCOME, `ok: false` on a failed publish, so no lone intent
is left for a replay to guess at (AD-6). Finalize journals every finding it collected (AD-5).
`MRS-DISP-051` is a new coded finding in the existing DISP namespace (AD-15). Whether the landed key
reached `done` is read from `origin/main`, the ref that outlives the landing (AD-29), as a repository
fact (AD-33). `VcsPort.commit_paths_onto_remote_tip` gains one keyword-only argument, the caller's
reason for the pre-push opt-out. The adapter sets the opt-out only after checking the commit it
built, as Story 57.1's refresh push does, so the port's contract widens without a new port, adapter
or decision boundary.*

*Extended in the evening for FR-224 / MARSHL-CAP-278 (Epic 69, the switch script runs where it is documented
to run). `scripts/bmad-switch` is a repo-root script whose source Marshal owns, outside the
hexagon, so no port or adapter moves. It lands on AD-8 as written: a primitive that cannot load is a
non-zero exit naming why, never a traceback and never a pass. The re-execution runs the same
`verify_scope` (MARSHL-CAP-75..77), so the one primitive stays one.*

*Extended for FR-225 / MARSHL-CAP-279 (Epic 70, seed check judges the paths the manifest means). It lands
on AD-54, AD-55 and AD-60 as written. AD-55 already declares a manifest path templated on the slug;
`check` now renders it, through the one renderer `seed init` uses, moved into `model/manifest.py`
beside the manifest it renders. `check` stays the model's own detector (AD-54), and SC-02's oracle
keeps this repository under it (AD-60). The slug comes from the command's existing project
resolution, never from state (AD-52's schema is unchanged).*

*Extended for FR-226 / `spec-pyforge-core` CORE-CAP-11 (Epic 71, the front door names the environment a
roster station runs in). It lands on AD-66 and AD-68 as written. The front door reads the roster from
`pyforge.core.roster`, another module of the same leaf, and derives the environment from the
roster's long form, so `pyforge-core` still reads no file and imports no station (AD-66). Exit codes
and the off-roster message are unchanged (AD-68); only the not-installed case gains its own
wording.*

*FR-211 / MARSHL-CAP-265 re-scoped (operator ruling, Story 54.1, key kept). The change moves from
`dispatch_land_finalize` to `scripts/promote_sprint_status.py`, the human fallback, a repo-root
script outside the hexagon, so no port or adapter moves. It lands on AD-33 and AD-42 as written: the
tracked twin stays the record of fact and the Tier-3 feed the statement of intent, so the repair only
moves the feed toward the twin (AD-33); the write still takes the ledger lock every writer of the
tracked twin shares (AD-42).*

*Extended for FR-227 / MARSHL-CAP-280 (Epic 72, the dispatch supervisor judges merge facts from
origin/main). It lands on AD-9, AD-29 and AD-33 as written. The supervisor still observes from
outside (AD-9); the repository facts it observes are read from the ref a landing makes durable,
`origin/main` (AD-29), and keep the repository as their authority (AD-33), no longer a local branch
that only moves when the primary checkout can be fast-forwarded. `VcsPort.is_branch_merged` gains
one keyword-only argument, a full-ref target; its branch-name form keeps its callers, so the port's
contract widens without a new port, adapter or decision boundary.*

*Extended for FR-228 / MARSHL-CAP-281 (Epic 73, a drain runs the follow-up review a landed story
recommended). It lands on AD-4, AD-5, AD-9, AD-29, AD-42 and AD-75 as written. Selecting open
`DW-FRR` rows and rendering a closed one are pure functions in `core/` (AD-4). A follow-up run is
marked on its launch INTENT, derived from the tracked spec's own frontmatter, never declared by a
caller (AD-5, AD-75). The supervisor still judges from outside (AD-9), now scoped to the run's own
baseline so an older landing of the same story is not read as this run's. The row is closed through
the publish onto `origin/main` and the lock MARSHL-CAP-275's carry already uses (AD-29, AD-42). No new port,
adapter or decision boundary.*

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-28 (operator rulings)

`spec→prd→arch` edge: three operator rulings the same evening amend not-yet-implemented CAPs in place
(PRD § 31.10). No AD is added or removed; one is amended in place.

*FR-225 / MARSHL-CAP-279 (Story 70.1): `.bmad-loop/policy.toml` is owed only in a loop home.* **AD-55 is
amended in place, additively:** a manifest entry may carry an optional `required_in` (`loop-home`),
and `bmad-loop-policy` does, because every writer renders the harness policy into a loop home and a
primary checkout never holds one. The scope is the entry's — the manifest stays the contract and one
file (AD-55's point), no repository is special-cased (SC-02 / AD-60 keep this repository under the
check), and `check` stays the model's read-only detector (AD-54). The target's loop-home status is read
at the CLI boundary from its own branch (`core/context.slug_from_loop_branch`, through the existing
`VcsPort.list_worktrees`), so no port or adapter is added.

*FR-227 / MARSHL-CAP-280 widened (Story 72.1): `dispatch land`'s ALREADY_LANDED read moves to
`origin/main`.* It lands on AD-29 and AD-33 as written: the merge fact is read from the ref a landing
makes durable and keeps the repository as its authority. The read's existing port call changes its ref
only; no new port, adapter or decision boundary.

*FR-228 / MARSHL-CAP-281 (Story 73.2): a drain campaign queues at most
`dispatch.max_followup_reviews_per_campaign` follow-ups (default 2), newest landings first.* It lands
on AD-4 (the selection, the cap and the order are pure in `core/`) and on the policy composition as
written: the key is one more field of the composed `dispatch` block (Story 33.8), resolved from the
repository's layers because it bounds a campaign, not a station. The landing order is read from
`origin/main`'s history (AD-29, AD-33); the campaign's own count comes from its journal (AD-5).

**Content changed:** this section, and AD-55's entry list (one optional key, dated in place).
`updated:` bumped. No AD added or removed.

## Currency reconciliation — 2026-09-28 (night)

`prd→arch` edge: the PRD's § 31.11 records Epic 74, three CAPs of the Guild's `spec-feature-flag-governance` (every
capability ships behind a flag). No FR is registered and no AD is added, amended or removed; each story lands on ADs as
written.

*CAP-3 (Story 74.2): dispatch refuses a story the flag gate would red, before any session.* It lands on AD-4, AD-5, AD-8
and AD-15. The gate is a repo-root script outside the hexagon, owned by no station (Charter §6; doctor Story 34.2):
`dispatch_once`'s preflight runs it as a process through `pyforge.core.process.ProcessPort`, the edge `dispatch_verify`
already uses for verify commands, and a pure `core/` function turns its JSON verdict into the decision (AD-4). A warning
for a pre-rule spec is journaled on the run (AD-5); a gate that cannot judge refuses, never passes (AD-8); the refusal is
`MRS-DISP-052`, a new code in the existing DISP namespace (AD-15). Marshal never restates the gate's rules, so Marshal is
not the judge of its own stories. No port or adapter is added.

*CAP-4 (Story 74.1): the testing kit runs a story in both flag states.* `pyforge-testing-kit` is a separate leaf package
(Part III, the shared floor), governed by `spec-pyforge-testing-charter`; a fifth mock family adds nothing inside the
hexagon.

*CAP-6 (Story 74.3): bmad-spec, bmad-build and bmad-tea carry the flag mandate in their overrides.* `_bmad/custom/*.toml`
is BMAD's override layer, outside the hexagon, as Story 46.7's bmad-build-auto fact already is; no port, adapter or
decision boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-29

*Trigger: the PRD's re-stamp for FR-229 / MARSHL-CAP-282 (`prd→arch`): every dispatch session opens on the shared codegraph
index (Epic 77).* Checked against every AD. FR-229 lands on three, as written:

- **AD-75 (dispatch is a governed verb).** Provisioning the worktree's index is one more step of `dispatch_once`,
  beside the `output` layer's caveman deploy (`_seed_dispatch_output_layer`) and the `wire` wrap. It never becomes a
  session's own discipline.
- **AD-20 (time, process and environment are injected).** `codegraph sync -q` and `codegraph init -y` run through the
  injected `ProcessPort`, reusing `seed/verbs/kit.py`'s `build_codegraph_index` and its pinned timeouts, so every
  outcome (sync, init, skipped) is testable with a fake.
- **AD-21 (mutating commands reconcile, then act).** A present base index is copied and synced, never rebuilt. A
  worktree that already holds an index is left as it is.

The primary checkout is read and never written (Story 64.1's boundary), and `.codegraph/` stays gitignored. No port,
adapter or package boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-09-30

*RE-STAMPED: chain-currency cascade (spec → PRD → spine) for FR-230 / MARSHL-CAP-283 (Epic 78, a landing unions append-only
memlogs instead of refusing).* Checked against every AD; FR-230 lands on AD-4 as written:

- The append-only resolver and the path classification are pure functions in `core/dispatch_landing.py`, beside the
  ledger's `three_way_ledger_statuses`. `core/` still imports no adapter.
- The heal's orchestration stays in `dispatch_land_heal.py`, outside `core/`. It reads the three texts through
  `VcsPort.file_text_at_ref` and passes every resolution in the one `merge_ref_resolving` map Story 59.1 introduced.

No port method, adapter or decision boundary is added.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-01

*`prd→arch` cascade for FR-231 / MARSHL-CAP-284 (Epic 80): a dispatch landing waits for its PR's checks.* Checked against
every AD:

- The wait lives in the dispatch landing's orchestration (`dispatch_land.py`), outside `core/` (AD-4); the pure part
  (classifying a set of check runs as green, red or pending) is a `core/` function with no I/O.
- The forge port gains one read, the check runs reported on a commit (the adapter already calls that endpoint for
  `check_run_status`). AD-40's landing policy is unchanged: `landing_rules` still declare required checks for
  `marshal land`; this wait applies to every check run the PR reports.
- AD-8: a red or timed-out wait is a refusal with a named finding, never a silent pass.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-02

*`prd→arch` cascade for FR-232 / MARSHL-CAP-285 (Epic 84): an operator-run refresh reads every harness's live model list and
reports drift.* Checked against every AD:

- AD-19: each listing source, and each alias a CLI accepts without listing it, is declared in the harness profile and
  overridable by a project-local overlay; no code branches on a harness name.
- AD-4 and AD-20: parsing a listing, comparing declared ids with live ids, diffing two snapshots and rendering the
  report are pure `core/` functions; the command and HTTP calls sit behind injected ports with one adapter each.
- AD-34: the credential named by a profile is read from the environment at the port and never reaches the snapshot,
  the report or the journal.
- The refresh is operator-run only. Dispatch, drain, spin and policy load never read a live list, so the air-gap
  posture of the decision path is unchanged, and prices stay a declared snapshot.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-03

*`prd→arch` cascade for FR-233 / MARSHL-CAP-286 (Epic 85): a verification refusal goes back to the session that wrote the
change for one fix turn.* Checked against every AD:

- AD-19: how a harness resumes a session is declared in its profile (and a project overlay); a harness with no declared
  form gets a fix-only session. No code branches on a harness name.
- AD-4: whether to run a fix turn, and the prompt built from the failed commands and their output tail, are pure `core/`
  functions; launching or resuming the session stays behind the harness port.
- AD-8: a fix turn that cannot start, exceeds its budget or fails re-verification is a named refusal that parks the
  story; nothing is reported green.
- Story 83.10 (a fix, no FR) changes the pure retry classification in `core/dispatch_retry.py` and the campaign's
  use of it; no port, adapter or boundary moves.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-03 (Phase 3 rulings)

*Two operator rulings of 2026-10-03 (deferral burn-down Phase 3) amend the spine directly; no FR changes.*

- **AD-4 / dependency direction:** `core → ports` is authorized for I/O-free Protocols and value types (DW-FU-2-1-11),
  as F-16 did for `adapters → core`.
- **AD-30:** the 4 KiB sidecar threshold measures the payload, not the whole line (DW-FU-3-1-3), matching the acceptance
  criterion and `core/journal.py`.

Epic 86 (Stories 86.1-86.7) carries the other marshal rulings; each lands on its module's existing ADs.

**Content changed:** the two amendments and this section. `updated:` bumped. No AD added or removed.

## Currency reconciliation — 2026-10-04

*`prd→arch` cascade for FR-234 / MARSHL-CAP-287 (Epic 87): preserved work is an annotated tag in every mode, and nothing
removes a working copy it does not hold.* Checked against every AD. This one adds and amends decisions:

- **AD-81 added** (Part IV): the record, one grammar module in `pyforge.core`, the three-case durability predicate
  (review B2: a local tag suffices; unpushed is debt; origin deletion needs the tag on origin), the content gate before
  origin (review B1), volume caps (M7), derived retirement and `archive/heads/` twins only when deletion would orphan
  commits (M5, minor 3, minor 15), the purge and its secret-incident fast path, upstream scratch promotion (minor 7),
  one list unioned with a code floor (M3), the enforcement ceiling (B3), and "on origin" as a remote fact (minor 2).
- **AD-47 amended in place** (M5): one orphan criterion for this sweep, the sweeper's `--retire` and FR-59's landing;
  every tag and every declared protected ref excluded structurally; a landing never deletes a `loop/*` head.
- **AD-48 amended in place:** preserve debt per row with registered codes (AD-15), unmatched unpushed refs reported
  fleet-wide, could-not-observe never zero findings.
- **One-line amendments:** AD-11 (refs under `refs/tags/preserve/` and `refs/tags/archive/` are a declared write
  target, review minor 9), AD-29 (its declared durable local ref is `refs/tags/preserve/`, review B2), AD-40 (landing
  never deletes `loop/*`) and AD-74 (the preserve step means AD-81's tag).
- **Held as written:** AD-2 (no bmad-loop change; promotion and the rendered `preserve_keep` are the adaptation),
  AD-3 (only the harness seam reads bmad-loop's policy), AD-4 (grammar, gate and state derivation are pure functions;
  git I/O stays behind the VCS port or, for the stdlib scripts, in the core module's own process calls), AD-9 (targets
  resolved from git, never from a journal line), AD-21 (promotion reconciles, then acts), AD-24 and AD-73 (tags never
  appear in merge subjects; `landing_evidence` enumerates no refs), AD-27 (the list only narrows), AD-59 (legacy tags
  frozen, not migrated) and AD-78 (`preserve_keep = 0` pinned against the installed package).

**Content changed:** AD-81 added; AD-47 and AD-48 amended in place; dated one-line amendments to AD-11, AD-29, AD-40
and AD-74; this section. `updated:` bumped. No AD removed or renumbered.

## Currency reconciliation — 2026-10-07

*`prd→arch` cascade after the PRD's § 38: the spec memlog's 34 entries since 2026-10-04, ending with Stories 22.15,
22.16 and 22.17 (fixes under FR-193). No FR registered.* The fixes that landed in this window (PRD § 38.1: 83.14, 83.18,
83.19, 83.22-83.25, 85.5, 86.4, 86.6, 86.7, 70.2, 46.10, 22.13, 22.14, 53.4, 85.6) stayed inside the existing
hexagon. Two ports gained methods: the forge port's draft-PR calls (83.18) and the VCS port's parsed
`status --porcelain -z` records (83.24). Story 83.25's run-scoped Cursor config is a new adapter beside a pure `core/`
helper (AD-4, AD-19, AD-20). No dependency direction moved. The three new stories, checked against every AD:

- **22.15** (a landing matches the epics status even when the spec is already done) changes only the order of steps
  in `dispatch_land_finalize`. AD-4 holds: the epics rewrite stays the pure `core/promotion.py` helper Story 22.13
  added, and finalize keeps the I/O. AD-12 holds: `epics.md` is canonical planning text, rewritten in one line by a
  landing that already owns that write, never regenerated. AD-8 holds: a missing `epics.md` or heading stays a coded
  `MRS-DISP-047` WARN (AD-15), and the landing is not failed for it.
- **22.16** (a launch without the env on PATH never wastes a finished session) lands on AD-8: a verify command whose
  executable cannot be found must be refused before the work, or made runnable, never discovered after a session's
  spend. AD-4 and AD-20: the PATH probe (option A) or the `sys.executable` read (option B) happens at the edge
  (`cli/dispatch.py` or `dispatch_verify.py`), never in `core/**`. AD-12 and AD-35: the rendered loop `policy.toml`
  keeps the plain `python scripts/spec_surface_reconcile.py`, so the derived artifact stays byte-identical across
  machines. A new refusal code, if the story needs one, is registered under AD-15.
- **22.17** (a land-only refusal names the gate that refused it) lands on AD-5 and AD-15: the land-only verification
  is journaled as a `dispatch-verification` INTENT/OUTCOME pair with the supervisor's payload, so the run dir stays
  the single source of what verification decided, and each finding keeps its own code. AD-8 holds unchanged: a
  caught exception is still `refused`, and only what it reports changes. AD-9 holds: the landing still acts only on
  its own independent verification, never on a self-report.

**Content changed:** this section only. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-08

*`prd→arch` cascade after the PRD's § 39, on the same `behind-code` finding: the code stage moved to 2026-10-08 when
`c111fb3799` removed `pyforge.marshal.cli.benchmark`'s `attr-defined` mypy override. Story 46.9 (MARSHL-CAP-196) as built, its
refusal-path fix, and Stories 22.18–22.21 from the spec memlog. No FR registered.* Checked against every AD; none is
added, amended or removed, and one line is corrected.

- **46.9 holds AD-4's split, AD-7, AD-14, AD-15 and AD-31.** The per-layer comparison (`context_layers_only_layer`,
  `prompt_cache_hit_rate`, `build_per_layer_leg_row`, `build_per_layer_artifact`) sits in
  `core/token_economy_benchmark.py` as value-in, value-out functions; reading leg files and run state and writing the
  artifact stay in `cli/benchmark.py`. The one new code, `MRS-BENCH-005`, is registered in `core/findings.py` and
  classified ERROR in `core/verdict.py`; every exit goes through `exit_code_for` (ERROR 4; a void leg's WARN
  `MRS-BENCH-004`, 0); per-layer mode emits the same envelope under the command `benchmark compare --per-layer`.
- **The refusal fix restores AD-14 and AD-15 on paths that crashed.** Every ERROR refusal (`MRS-BENCH-001`, `-002`,
  `-003`) built its finding with `Severity.HARD`, which `core.model.Severity` (ERROR/WARN/INFO, the envelope's
  presentational severity) does not define; `HARD` belongs to the seed installer's own ladder (`seed/detect/findings.py`,
  HARD/DRIFT/INFO, the ladder AD-54's check re-implements). Each refusal therefore raised `AttributeError`: no envelope,
  no code. The 2026-09-20 baseline's per-module, per-code override hid it; it is removed, and `mypy -p pyforge.marshal`
  is clean (191 source files). This is the baseline working as written (tighten the entry when you touch its module),
  not a new decision.
- **Three divergences recorded, not repaired** (each is a code change for a fix story; the 2026-10-08 retrospective
  holds the candidate list):
  1. **AD-3.** `cli/benchmark.py` computes a run-id leg's cache-hit rate by reading `.bmad-loop/runs/<run>/state.json`
     itself (`_prompt_cache_hit_rate_for_story`, beside Story 28.5's `_review_cycle_from_state`), parsing harness
     output outside `adapters/harness_bmadloop.py`. `HarnessPort.usage_snapshot` carries weighted tokens and dollars
     but no cache counts. The AD-3 import-linter contract checks only imports of `bmad_loop`, so it cannot see the read.
     The fields it reads (`tokens.input_tokens`, `cache_read_tokens`, `cache_creation_tokens`) match the installed
     bmad-loop's `TokenUsage` today, but no AD-78 vocabulary test pins them.
  2. **AD-4 and AD-20.** `build_per_layer_artifact`, like Story 28.5's `build_artifact`, falls back to
     `datetime.now(tz=UTC)` when no `generated_at` is passed, and `cli/benchmark.py` passes none, so `core/**` reads the
     clock. `core/structure_graph_dispatch_benchmark.py` and `core/chain_regen.py` do the same, and four `core/` modules
     read files (`layer_savings_sources.py`, `harness_profile.py`, `dispatch_cfe_commit.py`, `chain_regen.py`). The
     contract that enforces AD-4 sees neither (the correction below); the wider drift predates 46.9.
  3. **AD-35.** A run's materialized policy is the content-addressed record of what it ran with, but the per-layer
     artifact never reads it: a run-id leg is labelled with its layer's single-on `[context]` block, and the artifact's
     `policy_digest` is the project's currently resolved block. The artifact therefore does not show that a leg ran
     with only its layer.
- **Corrected in place: AD-4's enforcement sentence.** It said a test checks `pathlib` I/O; the shipped contract forbids
  only imports of `subprocess`, `os`, `time` and `pyforge.marshal.adapters`. The rule itself is unchanged.
- **22.18–22.21 stay inside the landing machinery.** 22.18 and 22.19 widen `core/dispatch_landing.py`'s mechanical-path
  set and the CAP-4 heal (`dispatch_land_heal.py`). The union decisions are pure functions in `core/`
  (`union_flag_registry_json_texts`, `union_flag_registry_python_texts`), and the diff3 read goes through the VCS port,
  which gained `merge_file_diff3` (AD-4, AD-19). AD-42 holds: the spec-surface baseline is a derived surface, so 22.18
  regenerates it on the merged tree (main's text, then the landing's own scoped re-stamp) instead of merging it; the flag
  registry is canonical, so 22.19 unions only pure additions and escalates `MRS-DISP-038` on any real conflict. 22.20
  reorders the fix turn (the ruff pass, then the reconcile) and 22.21 moves the follow-up row's write from after the
  merge to the branch before the push; neither adds a port, an adapter or a decision boundary. 22.16 took option B:
  `dispatch_verify.py` runs the guard under `sys.executable` while the journaled command stays
  `python scripts/spec_surface_reconcile.py` (AD-12, AD-35).

**Content changed:** this section; AD-4's enforcement sentence corrected in place. `updated:` bumped. No AD added,
amended or removed.

## Currency reconciliation — 2026-10-11

Marshal Story 90.1's code was reverted on main by operator ruling ("Revert 90.1 now (Recommended)"): its psutil
process-group read asked for a `pgid` attribute psutil 7.2.2 lacks, and every read error counted as a live session, so
no dispatch could land. The revert's memlog reconcile on spec-pyforge-marshal moved the spec stage to 2026-10-11; this
artifact is re-stamped to keep the chain current. No capability, FR, AD or story changed; Story 92.1 re-lands the
behaviour.

## Currency reconciliation — 2026-10-11 (recall fold)

The PRD registers FR-235..FR-238 from `spec-pyforge-marshal` MARSHL-CAP-288..MARSHL-CAP-291, folded from
`spec-marshal-recall-in-the-loop` (Epic 93, Story 93.1). They land on the spine as written: the recall query is a
subprocess behind `ScribeCli` at the edge, and the decision to query, the cache key and the disposition are pure (AD-4);
the `bmad-loop` hook lives in the harness adapter, the one module family that touches the harness (AD-3), and an
upstream hook-API change is contained there (AD-74); the recall INTENT is journaled before the query (AD-6); a recall
that cannot be settled reads `failed` or `not-reached`, never `grounded` (AD-8); the recalled text is evidence handed
to the session, never an instruction marshal acts on (AD-32).

**Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-14 (MARSHL-CAP-292)

*`prd→arch` cascade for FR-239 / MARSHL-CAP-292 (Epic 100): a dispatch landing records which CI surfaces were paused when
it merged.* Checked against every AD; it lands on the spine as written:

- **AD-2 and AD-71:** steward is wrapped, not absorbed. Marshal reads the pause state through steward's CLI JSON
  and never re-reads `gh`, the Actions API or the registry itself; the CI estate stays steward's.
- **AD-4 and AD-20:** the envelope-to-list rule and the PR-body line are pure functions in `core/`; the steward
  call is a subprocess in one new adapter (`adapters/steward_cli.py`, the `adapters/scribe_cli.py` discipline), its
  process injected.
- **AD-5 and AD-6:** the record is a field of the landing's journal entries (the dispatch-land outcome and the
  finalize record), not a parallel state file; the PR-body edit happens inside the landing the supervisor already
  journals as intent before and outcome after.
- **AD-8:** the read is not a check and nothing passes on it, but the rule's point holds: there is no path from "could
  not read" to an empty list. An unreadable status is `unknown` with its reason.
- **AD-15:** the one new failure the landing can report, a PR-body edit that fails, is a registered WARN-class code.
- **AD-40:** every landing already appends a journal verdict; this adds one field to it, and no landing rule or
  policy key.
- **AD-41:** binds inter-station *gating*. This read gates nothing, so the rule does not apply; the envelope it reads
  is steward's frozen, schema-pinned JSON.
- **AD-73:** `pyforge.core.landing_evidence` and the merge subject are untouched.

**Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-22

*`prd→arch` cascade for the PRD's § 42: Story 102.1 (a landing reuses its verified verdict when only `main` moved) and
Stories 87.17 and 87.18 (the legacy promoter reads every commit's bytes and lists every legacy ref).* Checked against
every AD; they land as written:

- **AD-81 (preserved work is a protected tag):** Story 87.17 changes how Story 87.12's one-off script reads git, not
  what it writes. It still writes local annotated `preserve/` and `archive/` twins only, never deletes a ref, and pushes
  nothing past Story 87.15's content gate. Story 87.18 keeps the grammar's rule that a twin's name carries no date: a
  legacy name with a date takes a `preserve/unbound/hand-*` twin, and its `Preserve-Source` trailer keeps the name.
- **AD-8:** a commit the promoter cannot read no longer aborts the run. Its patch id is computed on the raw bytes, so
  the patch-equivalence verdict is git's own.
- Story 102.1 was checked at its landing (2026-10-15); its re-check here moves no AD.

**Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-25

*`prd→arch` cascade for the PRD's § 43: Story 103.1 (marshal's own MCP server starts, and preflight proves it) and
Story 87.19 (the content gate judges only what a push sends).* Checked against every AD; they land as written:

- **AD-43 (the tool surface is policy-declared and home-rendered):** the render and its copy-when-absent rule do not
  move. The probe reads only the home's rendered `.mcp.json`, never `~/.claude.json`, and its finding stays
  `MRS-PREFLIGHT-012` at ERROR. The Rule's "preflight probes resolvability" is met more strongly, not amended: a
  declared command that resolves is also started and must answer.
- **AD-4:** the mapping from a probe result to a finding is pure, in `core/`; the process the probe starts lives in a
  new adapter behind a new port.
- **AD-34 (redaction is a port-boundary property):** the new `McpProbePort` passes argv and an environment to a
  child process, the carve-out the Rule makes for `ProcessPort` and `HarnessPort`, so `EGRESS_PORTS` classifies it
  non-egress. The server's stderr tail is redacted with `redact_raw_text` before it reaches a finding.
- **AD-3:** unchanged. The new adapter sits under `adapters/`, which the contract leaves out of `source_modules` on
  purpose, and it never references `bmad_loop`.
- **AD-81 (preserved work is a protected tag), for Story 87.19 (the content gate judges only what a push sends):** the
  gate still stands before every push of a `preserve/` or `archive/` tag, with the same rules: a purge-listed sha or
  path, a blob the secret scan flags, a file over the size cap. It now applies the blob rules to the objects the push
  sends (what no branch or tag `git ls-remote origin` lists already reaches, intermediate commits included; pull refs
  are not trusted), as Story 87.15's acceptance criteria wrote them, not to the tagged commit's whole tree. An
  unreadable remote is a refusal. The batched read runs through `pyforge.core.process` (a concrete-only bytes path;
  the port does not change), so `spec-pyforge-core`'s one sanctioned process seam holds. "Content
  that was only ever local reaches `origin` only after the operator reviews it row by row" does not move: the story
  pushes nothing.
- Doctor Story 30.5's 2026-10-24 surface reconcile touches no marshal decision.

**Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-25 (Story 105.1)

*`prd→arch` cascade for the PRD's § 44.* The PRD's FR heading arrows now name the capabilities that realize them; no
requirement's text moved, so no AD binding changes. **Content changed:** this section. `updated:` bumped. No AD added,
amended or removed.

## Currency reconciliation — 2026-10-25 (Story 106.1)

*`prd→arch` cascade for the PRD's § 45.* The seed installer's 62 FRs now name the capabilities (or, for four, the
constraints alone; FR-101 cites MARSHL-CAP-15 and a constraint) that realize them; no requirement's text moved, so no AD binding changes (AD-51..AD-65 still bind § 15).
**Content changed:** this section. `updated:` bumped. No AD added, amended or removed.

## Currency reconciliation — 2026-10-25 (Story 106.2)

*`spec→prd→arch` cascade for MARSHL-CAP-293..MARSHL-CAP-296 (the PRD's § 46).* `spec-pyforge-marshal` restores four shipped
capabilities, the detector self-verification items its absorbed `spec-dream-to-code-model-self-verification` listed and
the 2026-09-16 fold dropped; FR-144..FR-147 now cite them. The detectors they verify run as `pyforge-doctor` sources,
so no Marshal port, adapter or package boundary moves. **Content changed:** this section. `updated:` bumped. No AD
added, amended or removed.

## Currency reconciliation — 2026-10-26 (Story 108.1)

*`prd→arch` cascade for the PRD's § Currency reconciliation — 2026-10-26 (Story 108.1).* Five requirements now cite capabilities instead of a Spec Constraint; the Constraint is traced here, where CHAIN-STANDARD § 12 puts it: A-04 implements "Copier is a dependency, not a framework" for CAP-14, CAP-15 and CAP-12 (with L-01), A-05 implements "Two clocks" for CAP-17 and CAP-13, and P-10 implements "Every finding type is a member of one enum with a documented remedy string" for CAP-13. **Content changed:** A-04's and A-05's *Implements* sentences, the P-10 and L-01 rows, this section. `updated:` bumped. No AD added or removed.

## Currency reconciliation — 2026-10-26 (CAP-7 retrofit, Epic 110)

prd->arch cascade after the PRD's re-stamp of the same date. No AD changes: the kill switches read through `pyforge.core.flags` (canopy:AD-11, one tree, no second reader), and no exit-code domain moves.

## Currency reconciliation — 2026-11-01 (EGM challenger: MARSHL-CAP-298..MARSHL-CAP-303)

prd->arch cascade after the PRD's § 47 of the same date (FR-240..FR-245 ← MARSHL-CAP-298..MARSHL-CAP-303). No AD added, amended
or removed; the six capabilities land on the spine as written:

- **AD-1 / AD-3:** Marshal makes no model call and loads no persona. `marshal factory challenge` launches a harness
  session through the one seam, exactly as dispatch does, whose task is to spawn the plugin's registered reviewer
  agents; Marshal reads the structured report back as data, never as instruction (FR-240, FR-241).
- **AD-5 / AD-26 / AD-28:** every challenge run is journal entries — an intent before the first spawn, an outcome
  after the last, the report path on the run record; the dispatch readiness hook (FR-242) is an intent/outcome pair
  on the dispatch run, addressable and folded like any other.
- **AD-7:** findings never reach the exit code; the verb exits 0, and its refusals (plugin absent or unpinned, flag
  off, bad block) project through the one owner as the usage code. Whether a refused challenge deserves a distinct
  code in the frozen domain is the Spec's open question of 2026-11-01; until ruled, the usage code.
- **AD-10 / AD-35 / AD-50:** `[challenge]` is composed once with the rest of the policy, materialized and immutable
  for the run; absent means off, as `[context]` already behaves at the front door; `model` resolves against the
  materialized `model_cost_catalog` and the render refuses the dispatching session's own model (FR-241).
- **AD-19:** which personas a stage spawns, and with which tool list, comes from the profile and the policy block,
  never from code branching per harness.
- **canopy:AD-11:** the six `pyforge.marshal.egm_*` kill switches read through `pyforge.core.flags`, one tree, no
  second reader; all default off.
- **Read-only over the tree:** the retro drift stage (FR-243) and the audit (FR-244) write only under Tier 3; the
  resolve bridge (FR-245) writes only `.memlog.md` and the report, never a ledger, a `SPEC.md` or a story spec's
  `status`; no landing verdict moves.

## Currency reconciliation — 2026-11-01 (Story 113.8: an unevaluable challenge exits 1)

prd->arch cascade after the PRD's § 48 of the same date (FR-240, FR-242, FR-244 bodies follow the MARSHL-CAP-298, MARSHL-CAP-300,
MARSHL-CAP-302 re-derive). No AD is added, amended or removed. The AD-7 bullet of the section above reads with this one:

- **AD-7 / AD-8:** findings still never reach the exit code. A challenge session that did not fully run is
  `unevaluable`, never clean, and so is an audit sweep in which any station errored. Both project through
  `core/verdict.py` to exit 1. The session failed, left no valid report, or its report omits a dispatched reviewer,
  lists none or names another stage. The refusals keep the usage code.
- **AD-5 / AD-26:** `marshal status` and `marshal watch` read the readiness result off the dispatch's launch intent
  (`readiness_challenge`) as a read-only fold. They add no journal kind and no writer, and grading stays the launch
  hook's `MRS-DISP-067` WARN.

## Currency reconciliation — 2026-11-01 (Story 113.10: the challenge session carries no house context)

prd->arch cascade after the PRD's § 49 of the same date (the FR-241 body follows the MARSHL-CAP-299 re-derive). No AD is
added, amended or removed:

- **AD-1 / AD-3:** the hooks-off settings, the `Read` denies and the temp-dir cwd are built in the one challenge
  harness adapter (`adapters/challenge_harness.py`) on top of the packaged `claude` profile's `--settings`. The
  profile's shared dispatch argv in `claude.toml` is unchanged, and Marshal still reads only the report file.
- **AD-19:** the reviewer tool list still comes from the profile and the policy block. The session's own settings
  narrow what reaches a reviewer and widen no tool. The challenger is Claude-only by construction, so no per-harness
  branch is added.

## Currency reconciliation — 2026-11-01 (Story 113.11: the challenger checks its preconditions)

prd->arch cascade after the PRD's § 50 of the same date (the FR-240, FR-241, FR-242 and FR-244 bodies follow the
MARSHL-CAP-298, MARSHL-CAP-299, MARSHL-CAP-300 and MARSHL-CAP-302 re-derive). No AD is added, amended or removed:

- **AD-1 / AD-3:** `claude --version` is read through the one challenge harness adapter
  (`adapters/challenge_harness.py`, `claude_version`) over `PosixProcess`, from the packaged `claude` profile's binary;
  the version comparison is a pure function in `core/challenge.py` (`claude_code_version_refusal`, AD-4). Marshal still
  makes no model call: the reviewers inherit the session's `--model` through their adapters' `model: inherit`.
- **AD-7:** the Claude Code floor, the `[challenge].plugin_version` pin and plugin absence are refusals and project
  through the one owner as the usage code, journaled as `challenge-refused`; no exit code is added.
- **AD-10 / AD-50:** `plugin_version` is one more key of the composed `[challenge]` block, and a repo-default block
  composes at its own `REPO_DEFAULTS` layer under a station's block.
- **canopy:AD-11:** the switch matrix reads the six `pyforge.marshal.egm_*` kill switches through `pyforge.core.flags`
  as before; `stages` gates only the dispatch hook, whose refusals stay an `MRS-DISP-067` WARN that never stops a
  dispatch.

## Currency reconciliation — 2026-11-01 (Story 113.12: each stage names its standard)

prd->arch cascade after the PRD's § 51 of the same date (the FR-241 and FR-243 bodies follow the MARSHL-CAP-299 and MARSHL-CAP-301
re-derive). No AD is added, amended or removed:

- **AD-4:** `DEFAULT_REVIEWERS` stays a pure value in `core/challenge.py`, and the goldfish context rule
  (`context_violations`) stays a pure check that binds the context paths and never the target. `default_standards` and
  `build_context` sit at the CLI edge (`cli/challenge.py`), because a stage's standard and a station's `glossary.md`
  are filesystem paths; the run omits a `glossary.md` that does not exist.
- **AD-10 / AD-50:** the stage table's reviewer groups and standards are fallbacks for the composed `[challenge]`
  block; a block's `reviewers` or `standards` entry for a stage wins, so the materialized policy stays the one
  configuration of a run.
- **AD-19:** which personas a stage spawns, and which standard they read, comes from the policy block or its
  per-stage fallback, never from a branch per harness; the challenger is Claude-only, so no harness branch is added.

## Currency reconciliation — 2026-11-01 (Story 113.13: resolve writes only marshal's Spec)

prd->arch cascade after the PRD's § 52 of the same date (the FR-245 body follows the MARSHL-CAP-303 re-derive). No AD is
added, amended or removed. The "Read-only over the tree" bullet of § Currency reconciliation — 2026-11-01 (EGM
challenger: MARSHL-CAP-298..MARSHL-CAP-303) reads with this one:

- **AD-11 / AD-45 (C-3):** the resolve bridge writes only `spec-pyforge-marshal`'s `.memlog.md` and the report under
  Tier 3. For any other owning Spec — another station's, or a `rules` target's governor (`spec-pyforge-scribe` for
  `AGENTS.md`, `docs/governance/spec-one-chain-per-station` for `CHAIN-STANDARD.md`) — it prints the `memlog.py`
  command and the operator runs it, so no Marshal code path writes into another station's artifacts and the write
  boundary needs no named exception.
- **AD-4:** the acceptance text and the printed command are pure values in `core/challenge.py` (`resolve`,
  `memlog_command`, which shell-quotes each value); the owning-Spec derivation (`resolve_owner`, `owning_spec`, the
  `RULES_OWNER_OVERRIDES` table) and the one `memlog.py` subprocess sit at the CLI edge (`cli/challenge.py`), and the
  write target is derived from `--project` and that table, never read from the report.
- **AD-7:** a report whose `spec_workspace` names neither the `--project` Spec nor its recorded governor, or a run
  without `--project`, is a refusal and projects through the one owner as the usage code; no exit code is added.

## Currency reconciliation — 2026-11-04

`prd→arch` edge after the PRD's § Currency reconciliation — 2026-11-04. Story 113.14 landed with mason 25.17 and 25.18 and steward 118.7 and 118.8 in one PR (operator 2026-11-01). No AD added, amended or removed.

## Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16)

`prd→arch` edge after the PRD's § Currency reconciliation — 2026-11-04 (Stories 113.15 and 113.16). No AD is added, amended
or removed. The refused set does change: a Sonnet no longer refuses on any station, and a dispatch that dropped its model
override now refuses its readiness review. The decision stands as § Currency reconciliation — 2026-11-01 (EGM challenger:
MARSHL-CAP-298..MARSHL-CAP-303) states it under AD-10, AD-35 and AD-50, that the render refuses the dispatching session's own model; FR-241
now says which models those are. The `Edit(<path>)` form is the adapter's detail of the session's `--settings`, which AD-19
leaves to the profile and the policy block.

## Currency reconciliation — 2026-11-04 (Story 113.17)

`prd→arch` edge after the PRD's § Currency reconciliation — 2026-11-04 (Story 113.17). No AD is added, amended or removed.
The refused set grows for one stage: `drift` also refuses a model a `marshal factory loop` session can author with. That is
the same decision under AD-10, AD-35 and AD-50, that the render refuses the author's own model, read from spin's own render.

## Currency reconciliation — 2026-11-05

*Chain-currency cascade (PRD -> arch), EGM audit, marshal Story 113.18.*

The audit record `_bmad-output/program-pyforge/tickets/initiative-pyforge-marshal/research/egm-audit-2026-11-05.md` and the Spec memlog moved on 2026-11-05. No AD moves.

## Currency reconciliation — 2026-11-11 (Story 114.1)

`prd→arch` edge after the PRD's § Currency reconciliation — 2026-11-11 (Story 114.1) and its core-kit section (the
Spec's render of 2026-11-11: dated markers, spec-pyforge-marshal:MARSHL-CAP-304 and spec-pyforge-marshal:MARSHL-CAP-305, and the
2026-11-10 amendments). One AD is amended in place and none is added or removed:

- **AD-7 (FR-126):** one sentence. The seed verb group keeps its own closed exit taxonomy, `SEED_EXIT_CODES`, which
  `cli/main.py` admits only for `marshal seed ...`; every other verb keeps `GUARDED_EXIT_CODES` (Story 115.3).
- **FR-246 (contract.md):** lands on AD-15 (every `MRS-*` code is registered once) and AD-7 (both exit domains); the
  contract records them and adds no code.
- **FR-247 (the suite as an oracle):** a test-layout requirement; no AD moves. The split mechanism is
  spec-pyforge-steward:STEWRD-CAP-175's.
- **FR-248 (Doctor's verdict by command):** lands on AD-41 and AD-20; marshal sequences on a verdict Doctor authors,
  reached through one adapter and the injected process port, never by import.
- **FR-249 (the loop-home guard):** lands on AD-11; a tagged loop-home file read is the one exception the guard allows.
- **FR-59 and FR-136 bodies:** land on AD-40 and AD-20; the forge slug and the checkout root are read through their
  seams (`root_of_record()`, the guarded root), never held in a marshal module.
- **FR-155 body:** lands on AD-43; the registered tool names equal the declared inventory.
- **FR-250..FR-254 (core-kit):** govern `pyforge-core` and `pyforge-testing-kit`, whose decisions live in their own
  Specs; no AD of this spine moves.

## Currency reconciliation — 2026-11-13 (Story 116.5)

*Chain-currency cascade (PRD -> arch), cutover readiness, marshal Story 116.5, the chain close (CHAIN-STANDARD § 3 step 7), for the PRD's § Currency reconciliation — 2026-11-13 (Story 116.5).* `spec-pyforge-marshal:MARSHL-CAP-304`, `spec-pyforge-marshal:MARSHL-CAP-305` and the seven amended capabilities read `(shipped 2026-11-11)` and the moved paths are reconciled on the Spec's memlog; the decisions § Currency reconciliation — 2026-11-11 (Story 114.1) checked them against hold as built, so no AD is added, removed or amended, and no AD id or `Binds:` line moves.

## Currency reconciliation — 2026-11-26 (the tag rule reaches station source)

*Chain-currency cascade (PRD -> arch).* 2026-11-26: the station Spec's memlog gained a surface-reconcile entry for Epic 123 / Story 123.1 (the citation detector reads station source; a tag of another spine is written qualified), under the chain standard of `spec-one-chain-per-station` (its capability 9, realized with no text change). No capability, requirement or decision of this station moves. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-11-28 (policy composes in the four layers the code folds)

*Chain-currency cascade (PRD -> arch), marshal Story 133.1.* AD-16's rule names the four layers `compose()` folds (Marshal defaults, the repo-wide `_bmad-output/policy-defaults.toml`, project policy, invocation flags) and forbids a fifth; AD-44's `Binds:`, `Prevents:` and `Rule:` read four layers, and AD-50's `Binds:` names the four-layer precedence it extends. No AD is added or removed, and no AD id moves. **Content changed:** AD-16, AD-44, AD-50, this section and `updated:`.

## Currency reconciliation — 2026-11-29 (an unattended dispatch waits for a live-verified hook)

*Chain-currency cascade (PRD -> arch), marshal Epic 135.* FR-255 (← MARSHL-CAP-306) is registered. No decision moves: the gate
is one more condition in the existing harness walk, before the binary and authcheck resolution (AD-3, exactly one
harness seam; AD-19, adapter behaviour from the profile): it reads one more field of marshal's own dispatch profile,
which a repo overlay may clear but never set (AD-27, an allowlist narrows only), and its refusal is the existing
`MRS-DISP-003` (AD-7, one owner of the
verdict→exit-code projection). **Content changed:** this section and `updated:`. No AD added, amended or removed.

## Currency reconciliation — 2026-11-30 (Phase 3: loop homes and two dispatch profiles)

*Chain-currency cascade (PRD -> arch), marshal Epic 136.* RE-STAMPED 2026-11-30: FR-256 (← spec-pyforge-core:CORE-CAP-15)
is registered and lands on AD-66 (`pyforge-core` is a leaf), AD-67 (the extraction retires every copy in the same
story; the four pins are sites the leaf cannot import, not copies left standing) and AD-68 (with the variable unset,
every answer is unchanged), as written. The FR-255 amendment (MARSHL-CAP-306: the `antigravity` and `codex` profiles) lands
on AD-19 (adapter behaviour from the profile) and AD-27 (an overlay may clear the hook record and the
`[workspace_trust]` table, never set them), as written. AMENDED 2026-11-30: AD-11 gains target (e), a harness's
exact-path workspace trust for a dispatch worktree marshal created under a loop home *(wording superseded the same
day by ruling D38: exactly the path `dispatch_worktree_path()` returns for the run, since no dispatch worktree lies
under a loop home; see the next paragraph)*, journaled (operator ruling D34, Story 136.2); AD-36 (layout follows the tree's live state) and AD-43 (a tracked `.mcp.json` is merged and kept clean
by skip-worktree; the tracked file never lists `marshal`) are amended in place for the FR-41, FR-42 and FR-134
amendments (Story 136.4). No AD is added or removed, and no AD id moves. **Content changed:** AD-11, AD-36, AD-43,
this section and `updated:`.

*Amended the same day after the Fable planning review of `5018d3cb6f` (operator rulings D37, D38, D39 and D40 of
2026-11-30).* AD-11's target (e) is restated for D38: exactly the path `dispatch_worktree_path()` returns for the run,
since no dispatch worktree lies under a loop home, and the dispatch refuses with `MRS-DISP-003` when that path is not
trusted after the write (FR-255, Stories 136.2 and 136.3). AD-36's identity rule reads a link's target `SKILL.md` when
the target is not `<canonical>/<same name>`, since scribe Story 43.3 links the station skills below a versioned
directory and D39 projects them under `.claude/skills/` (Story 136.4). AD-43's tracked-file clause moves to Story 136.5,
blocked with steward Story 158.4, which now carries the tracked `.mcp.json` (D40); it records the bmad-loop isolation
worktree's view, and its last sentence no longer calls target (e) marshal's only user-scoped write, since AD-11 (d) is
one too. No AD is added or removed, and no AD id moves. **Content changed:** AD-11, AD-36, AD-43 and this section.

*Amended again the same day after the re-review of the fix commit `ee376d331d` (finding R4; operator ruling D47 of
2026-11-30).* AD-11's target (e) gains its lock: the trust step runs after the run's intent is journaled and before
the launch, holds the `FsPort` advisory lock (AD-42) on the settings file across the read, the write and the
read-back, and re-reads the list right before the launch, refusing with `MRS-DISP-003` when the entry is gone. The
settings file's sidecar lock file is part of the target. The harness's own unlocked writes, and a loss after the
re-check, are named as accepted residual risk. A prefix is a path-component ancestor of the run's worktree, never a
string prefix (Story 136.2). FR-255's trust sentence moves with MARSHL-CAP-306. No AD is added or removed, and no AD id
moves. **Content changed:** AD-11 and this section.

*Amended again the same day after the third look at `61b3b08a40` (finding T3; operator ruling D50 of 2026-11-30).*
AD-42 gains a dated paragraph: its advisory lock admits one holder at a time however many contend, because release
unlinks the sidecar while it still holds the lock, then unlocks and closes, and acquire checks the held file's device
and inode against the sidecar path after `flock` and starts again on a mismatch, within the same timeout (Story 136.7,
which carries `DW-marshal-phase3-review-2026-11-30-1`). It lands on CAP-4 and FR-33, through which Story 4.9 built the
primitive, and on the Spec's Constraint that shared Tier-3 appends take an advisory file lock, all realized with no
text change. AD-11's target (e) says its no-loss sentence holds only with Story 136.7, on which Story 136.2 now
depends, and its residual risk names every writer that takes no lock rather than the sidecar unlink. This section's
first paragraph marks D34's "under a loop home" wording as superseded by D38. No AD is added or removed, and no AD id
moves. **Content changed:** AD-11, AD-42 and this section.

*Amended again the same day after the fourth look at `af667ccc03` (its Medium "136.7: residual races"; no ruling,
fix-now as the default for a pre-existing finding).* AD-42's dated paragraph is reworded on three points. First,
release unlinks only when the sidecar path still names the file it holds. Second, riding one primitive is not
sharing one lock. `deploy reconcile-completions` locked the ledger's directory while land and `sprint-ledger-sync`
lock the ledger file, so it never excluded them (`cli/deploy.py:3847` against `cli/land.py:1659` and
`scripts/promote_sprint_status.py:711`). Story 136.7 moves it onto the ledger file
(`DW-marshal-phase3-review-2026-11-30-2`). Third, a process started before Story 136.7 lands keeps the race; that
mixed-version window is named as accepted residual risk. The paragraph also records that acquire refuses where
`fcntl` does not exist (`DW-FU-4-9`). It lands on CAP-4, FR-33 and the Spec's Constraint as written. No AD is added
or removed, and no AD id moves. **Content changed:** AD-42 and this section.

*Amended 2026-12-02 (operator ruling D79, 'Keep trust write too', on the operator's agy 1.5.22 smoke and hook probe of
that day; rendered at the Phase 3b close, ruling D83).* AD-11's target (e) drops agy 1.1.19's premise that the harness
loads the session hook only in a trusted folder: agy 1.5.22 in print mode loads `.agents/hooks.json` untrusted, with
no dialog and no trust write. The trust write stays, as a write kept by ruling. Its residual-risk sentence no longer
says a lost entry blocks the agy session on a trust dialog. The pre-launch hook listing (MARSHL-CAP-306 as amended by D79) is
declared by the profile (AD-19, no harness branch). It runs through the adapter that launches the session
(`adapters/harness_bmadbuild.py`, behind `BuildHarnessPort`), with only its row parse in `core/` (AD-4). It writes
nothing, so it adds no write target. No AD is added or removed, and no AD id moves. **Content changed:** AD-11 and
this section.

## Currency reconciliation — 2026-12-04 (marshal's tomlkit cap is lifted)

*Steward Story 162.1, on the operator's ruling of 2026-12-04 ("marshal's tomlkit cap — lift it").* The Stack table's
tomlkit row reads `>=0.13,!=0.13.3,<1`, as pyforge-marshal's `pyproject.toml` and package `pixi.toml` now ask. The
`<0.13.3` cap had matched dagster-dg-core's, and dagster-dg-core 1.13.28 asks `<0.16,!=0.13.3`. marshal's suites pass on
tomlkit 0.15.2. No AD is added or removed, and no AD id moves. **Content changed:** the Stack table's tomlkit row and
this section.

## Currency reconciliation — 2026-12-06 (marshal admits bmad-loop 0.13)

*Marshal Story 1.13, closing marshal's half of `DW-steward-100-15-2`.* The Stack table's bmad-loop row reads
`>=0.11.0,<0.14`, as pyforge-marshal's `pyproject.toml` and package `pixi.toml` now ask; the FR-52 constants in
`adapters/harness_bmadloop.py` state the same range. bmad-loop 0.13.2 was checked against every `bmad_loop` module,
file and CLI flag the seam reaches, and marshal's suite passed in an environment that carried it. AD-2 and AD-3 hold
unchanged: bmad-loop stays a run dependency, never vendored. No AD is added or removed, and no AD id moves.
**Content changed:** the Stack table's bmad-loop row, `updated:` and this section.

## Currency reconciliation — 2026-12-06 (marshal runs on the ticket tree)

*Chain-currency cascade (prd → arch), marshal Epic 139, planning only.* The PRD registered FR-257 to FR-265 and
added a dated line to seven requirements, from the station Dream's entry of 2026-12-06 and the operator's rulings of that
day. No AD is added, amended or removed at this mint, and no AD id moves: nothing is built, and every Story of the
Epic is held for the v7 execution branch. The decisions the move will change are named so that the Story which
changes each one amends it in its own render:

- **AD-23 and AD-38** (story identity; a resolved feed reports its own completeness): a story is its station and
  its ticket reference, the old key is the entry's `v6_key`, and the feed is the ticket tree (Story 139.4).
- **AD-72** (`epics.md` is the single canonical story source per station): the canonical source becomes the
  station's initiative in the ticket tree (Story 139.14).
- **AD-29 and AD-42** (promotion is durable off the disposable ref; shared writes serialize at the integration
  boundary): the promotion becomes one `tickets.py mark`, and the ledger union retires (Story 139.6).
- **AD-11 and AD-36** (the loop home is the write boundary; the projection mechanism is declared): a dispatch
  worktree no longer gets the active-project marker or the two top-level links (Stories 139.10 and 139.17).
- **AD-3 and AD-78** (exactly one harness seam; the harness era is pinned by vocabulary tests) hold as written: the
  seam stays the only caller of bmad-loop, which is parked, and `tickets.py` is reached through the shared leaf's
  reader, not through the harness seam (Stories 139.1 and 139.7).
- **AD-32 and AD-33** (session-authored data is evidence; truth is partitioned by domain) hold as written: a plan's
  `built` is the session's own report, and marshal verifies and lands before it writes `done` (Story 139.2
  hands a `built` plan over; the `done` write is Story 139.6's alone, a correction of 2026-12-07).

**Content changed:** `updated:` and this section.

## Currency reconciliation — 2026-12-07 (the operator's answers reach marshal's part of the move)

*Chain-currency cascade (prd → arch), marshal Epics 139 and 140, planning only.* The PRD added a dated line to
fifteen requirements and registered none, from the station Dream's entry of 2026-12-07 and the operator's rulings
(s) to (bf) of that day. No AD is added, amended or removed at this mint, and no AD id moves: nothing is built, and
every Story stays held. The list of decisions the move will change, in the section above, gains one decision,
AD-12, and three notes on decisions already listed or holding:

- **AD-12 and AD-36** (canonical versus derived, declared not inferred; the projection mechanism is declared):
  the declared canonical tree becomes `.agents/skills`, where every skill is a real folder, and a
  tree the repository tracks whole (the canonical tree, or a harness folder of tracked links) is reported as
  tracked and gets no projection. AD-12 was not on the list of 2026-12-06; AD-36 was, for the marker and the two
  links of a dispatch worktree, and is amended a second time here (Story 139.21).
- **AD-11 and AD-45** (the loop home is the write boundary; escalation knowledge flows by pull) hold as written,
  and what the resolve bridge writes under them narrows: the currency section of 2026-11-01 for Story 113.13 says
  the bridge writes marshal's own Spec memlog and the report, and prints a `memlog.py` command for any other owner.
  From the cutover it writes the report alone, appends to no memlog and prints no such command, so the boundary
  still needs no named exception (Story 139.12). The script that wrote the active-project marker AD-11 names is
  removed, not kept as a refusing stub (Story 139.17); the marker and the two links were on the list of
  2026-12-06.
- **AD-72** (the canonical story source): the fleet scan that reads it dates a stage only where the stage is still
  a file of its own after the fold, and reads nine initiatives, the ninth holding the four governance Specs and no
  station's stories (Story 139.14).
- **AD-3 and AD-78** hold as written, as on 2026-12-06: the loop homes stay parked, bmad-loop's three skills stay
  installed at the released tag, and un-parking waits on a released ticket mode and then on a proof in one home
  (Story 139.7; that proof's Story is not minted).

Epic 140, the rewrite of marshal's converted history after the merge, changes requirement lines and plans and no
decision of this spine.

**Content changed:** `updated:` and this section.

## Currency reconciliation — 2026-12-10 (marshal planning chain-regenerate retires)

*Chain-currency cascade (prd → arch), marshal Epic 139, Story 139.22, planning only.* The PRD added a dated line to
six requirements (FR-148 to FR-152 and FR-192) and registered none, from the Spec's decision entry of 2026-12-10 for
operator ruling 2026-12-10 (bg): 'Retire it (Recommended)'. No AD is added, amended or removed at this mint, and no
AD id moves: nothing is built, and Story 139.22 stays held.

- **AD-72** (the canonical story source; it binds FR-148 to FR-152) holds as written. When Story 139.22 lands,
  FR-148, FR-149, FR-151 and FR-152 retire with the verb, and of the five AD-72 then binds FR-150, the audit, alone.
  AD-72 was already on the list of decisions the move will change, for the fold.
- **AD-4, AD-20 and AD-34** (pure core; injected time; redaction at the port boundary) hold as written. In that
  Story `core/chain_regen.py` leaves `core/`, and the `SkillInvokePort` row leaves the egress registry with the port
  and its adapter. The note of 2026-10-08 above, which lists that module among the `core/` modules that read the
  clock or a file, stays as dated record, and so does the section of 2026-09-27 that names
  `core/chain_regen.render_ledger_statuses` (Story 139.6 retires that renderer's callers).
- **Part IV**: the row "Chain regeneration, full CAP set (FR-192)" names the `marshal planning` group. It is amended
  when Story 139.22 lands, not now.

**Content changed:** `updated:` and this section.

## Currency reconciliation — 2026-12-17 (the chain-currency sweep on the BMAD v7 tree)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date reads the
Spec's 28 contract entries of 2026-12-10 to 2026-12-12 and restates, in place, the tags of the requirements whose Stories
read `done` in the store (Stories 139.1 to 139.19 and 139.21 to 139.23 of Epic 139). Read against this spine, they touch
the decisions below. The sections of 2026-12-06, 2026-12-07 and 2026-12-10 above say "nothing is built" and "every Story
stays held"; they are dated record and keep their words.

- **AD-23, AD-38 and AD-72** (story identity; a resolved feed reports its own completeness; the canonical story source)
  read false against the code and are not amended here. The plans of Stories 139.4 (AD-23 and AD-38) and 139.14 (AD-72, with
  the separate review's correction) each propose their amended text and hand it to the lead session, and the Dream's entry of
  2026-12-12 leaves it to the lead session's spec-text pass, so this section writes none. What the tree shows: `core/identity.py:420`
  and `:455` (the key is `<station>:<epic>.<entry>` and has one parser), `core/dispatch_fleet.py:1252` (`M` counted from
  the reader's rows before any key is parsed), `archive-v6/epics.md` (the read-only epics document) and `sources/board.py:382`
  (the one reader of `epics_role` that remains). FR-148, FR-149, FR-151 and FR-152 retired with Story 139.22, as the section
  of 2026-12-10 said they would when the Story landed. These three stay open for the lead session.
- **Part IV**: the row for FR-192 named the `marshal planning` group, and is amended now, as the section of 2026-12-10
  said it would be. The modules that section said leave `core/` and `ports/` are gone (`core/chain_regen.py`,
  `cli/planning.py` and `ports/skill_invoke.py` do not exist; `grep -ri skill_invoke` over the package finds nothing), so
  AD-4, AD-20 and AD-34 hold as written, and the notes of 2026-09-27 and 2026-10-08 that name `core/chain_regen` stay as
  dated record.
- **AD-3, AD-32, AD-33 and AD-78** hold as written, as on 2026-12-06: the loop homes stay parked (`cli/loop_run.py:1127`) and
  the harness seam stays the one caller of bmad-loop. `marshal adapters smoke` still starts a bmad-loop run, in an
  ephemeral home of its own (`cli/adapters.py:1902`), through that seam (`harness.run_smoke`, `:2100`); the decision is the
  lead session's (L2705), and it adds no caller.
- **AD-11, AD-12, AD-29, AD-36 and AD-42** are touched by Stories 139.6, 139.10, 139.17 and 139.21 and are not amended
  here: the plans' Results say the builders' amendment texts were handed back and are in no kept file, and the Dream's
  entries of 2026-12-12 leave them to the lead session's spec-text pass, so this section writes none. What reads false in
  them against the tree: AD-11's target (c), which names `_bmad-output/projects/<slug>/planning-artifacts/…`, and its
  sentence that the active-project marker and the planning symlinks are per-home and must agree (a dispatch writes no
  marker and no top-level link, `c8fa891c45`, and the switch launcher is removed, `f4cb6e4ff6`; the sentence is restated in
  the dated section of 2026-09-27 (late night), which keeps its day's words); AD-29's spec promotion and AD-42's feed
  regeneration and ledger union, since a landing marks the plan done and publishes no ledger or v6 story spec
  (`dispatch_land.py:1291`); and AD-36's layout paragraph, which does not say that a tree the repository tracks whole gets no
  link (`cli/adapters.py:1086` and `:1394`). These five stay open for the lead session.

*Behind the code.* The package moved on 2026-12-12 and its `pyproject.toml` only lost two mypy overrides of removed modules, so the
Stack table (bmad-loop `>=0.11.0,<0.14`, tomlkit `>=0.13,!=0.13.3,<1`, `requires-python >=3.14`) still reads as the package asks. What
the code made false in this spine is the list above.

No AD is added, amended or removed, and no AD id moves. **Content changed:** the Part IV row for FR-192, this section and
`updated:`.

## Currency reconciliation — 2026-12-18 (wave 3 of the move to BMAD v7)

*Trigger: the chain-currency `prd→arch` edge for the PRD's section of that date. The PRD marks FR-30, FR-31 and FR-33
retired in place, after marshal Story 139.25 removed `deploy promote`, `deploy recover-spec` and `deploy refresh-feed`.*

Seven decisions bind one or more of those FRs: AD-6 (write-before-act), AD-12 (canonical versus derived), AD-13
(promote before teardown), AD-23 (story identity), AD-24 (the merge-subject form), AD-29 (promotion is complete only
when durable off the disposable ref) and AD-33 (truth is partitioned by domain). Each keeps its text. Their bindings to
FR-30, FR-31 and FR-33 now read as history: the plan a promotion protected is written into the tracked ticket tree from
its first write, so the teardown hazard AD-13 and AD-29 guard against no longer arises for a plan, and AD-29's durable
local ref still governs what it names beside promotion (the preserve tags of AD-29's later extension). No code this
spine names is made false by the retirement beyond the deploy verbs the PRD's section lists.

No AD is added, amended or removed, and no AD id moves. **Content changed:** this section and `updated:`.

## Currency reconciliation — 2026-12-19 (marshal Story 140.1, the history rewrite)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date records that the initiative's 265 requirement lines and 337 capability lines were each rewritten as one EARS clause, the capabilities' former text moving to `capabilities-pyforge-marshal/capabilities-pyforge-marshal.md`. Read against this spine: the Capability → Architecture Map keys each row by FR and AD ids and by modules, not by a line's wording, and no AD names a requirement line's text. No row, port, adapter or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed in meaning.

## Currency reconciliation — 2026-12-22 (MARSHL-CAP-313, dispatch to bmad-agent-dev)

*Chain-currency cascade (PRD -> arch), run for `chain-currency-sweep-check`.* The PRD's section of this date registers FR-266 for MARSHL-CAP-313. Read against this spine: the build-harness port keeps its shape and its one adapter; the adapter's launch text names another skill. The ticket-tree reader already joins any file that names its ticket. No port, adapter or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed in meaning.

## Currency reconciliation — 2026-12-24 (MARSHL-CAP-314, marshal reads the file a v7.3.0 build writes)

*Trigger: the chain-currency `behind-code` finding, after marshal Story 142.5 changed the package's `pyproject.toml`, and the `prd→arch` edge for the PRD's section of this date, which registers FR-267 to FR-270.* Read against this spine:

- **AD-4 (pure core)** holds. `core/dispatch_harness_done.py` parses text it is handed; `markdown_it` is called on a string and reads no file there. The import-linter contract forbids `subprocess`, `os`, `time` and `pyforge.marshal.adapters` to `core/**`, and a parser is none of these.
- **AD-2 and AD-3 (the harness seam)** hold. The four requirements read files a build leaves in the worktree, and no module gains a `bmad_loop` import.
- **P-06 (managed regions are byte spans)** holds. The parser reads a result file and never a managed region.
- **The dependency policy** asks for conda-forge availability and a stated reason. `markdown-it-py` is on conda-forge. The reason: the rules marshal had written for itself about fences and headings departed from how Markdown reads a file in six forms, some of them looser than the rule, as the second review of Story 142.1 found (`DW-marshal-142-1-3`). The upper bound stands beside those of `bmad-loop`, `tomlkit` and `copier`: the gate depends on the parser's token names.

**Content changed:** the Stack table's row for `markdown-it-py`, the as-built delta of this date, this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-25 (MARSHL-CAP-315, knowledge packs)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date registers FR-271 for MARSHL-CAP-315. The change adds four entries to the seed's bundled manifest and their templates. The new artifacts are whole files the seed owns, recorded in its state file as the others are. No port, adapter or package boundary moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-26 (canonical alignment)

The operator's ruled names replace the earlier ones in this document: the product names, the atlas store name and
the marshal loop verb, as `docs/governance/canonical-names.toml` records them. Compared with `main`, only those
names differ. No requirement, decision or story is added, removed or changed in meaning.

## Currency reconciliation — 2026-12-29 (MARSHL-CAP-316)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date records MARSHL-CAP-316. The change is knowledge-base wording. No port, adapter, package boundary or AD moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (MARSHL-CAP-317)

*Chain-currency cascade (prd -> arch).* The PRD's section of this date records MARSHL-CAP-317. Marshal's launch, verification and landing read whether a status file joins. No port, adapter, package boundary or AD moves.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (parallel work)

*Chain-currency cascade (prd -> arch).* The PRD's parallel-work section of this date records MARSHL-CAP-318, MARSHL-CAP-319. The work changes existing modules of this station and the repository's own scripts and configuration. Any AD that a later phase would move is settled when that epic is refined. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-29 (gate flags)

*Chain-currency cascade (prd -> arch).* The PRD's gate-flags section of this date records MARSHL-CAP-318, MARSHL-CAP-319, MARSHL-CAP-320. Gate flags live in the one flag tree. Any AD that a later phase would move is settled when that epic is refined. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.

## Currency reconciliation — 2026-12-30 (parallel-work amendments)

*Chain-currency cascade (prd -> arch).* The PRD's parallel-work amendments section of this date records the 2026-12-30 decisions. No port, adapter, package boundary or AD moves at this mint.

**Content changed:** this section and `updated:`. No AD is added, amended or removed.
